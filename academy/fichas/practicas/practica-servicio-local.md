---
titulo: "Práctica — servicio local con /salud, /contador y unidad de systemd"
slug: practica-servicio-local
tipo: practica
disciplina: Informática
tema: Servicio HTTP local, estado en archivo, permisos y unidad systemd de usuario
nivel: profundo
estado: verificado
fecha_revision: 2026-12-22
resumen: Práctica guiada para construir un servicio HTTP mínimo en Python que expone /salud y /contador, persiste el estado en un archivo con permisos restrictivos, lo ejecuta como unidad de systemd de usuario dentro de una VM y lo verifica con curl, ss y journalctl.
prerrequisitos:
  - Haber leído Arranque de un sistema y HTTP y web estática
  - Haber leído Seguridad en sistemas o aplicar permisos y mínimo privilegio
  - Tener Python 3, curl y systemd en una VM o contenedor desechable con sesión de usuario
fundamentos:
  - Un servicio HTTP local escucha en una dirección y puerto y responde según la ruta
  - El estado del servicio sobrevive al reinicio si se guarda en un archivo con permisos restrictivos
  - Una unidad .service declara comando, directorio de trabajo y política de reinicio
  - systemctl --user gestiona servicios del usuario sin privilegios de root
  - journalctl --user permite revisar la salida y los errores del servicio
relaciones:
  - prerrequisito:arranque-de-un-sistema
  - prerrequisito:http-y-web-estatica
  - prerrequisito:seguridad-en-sistemas
  - aplicacion_de:arranque-de-un-sistema
  - aplicacion_de:seguridad-en-sistemas
  - parte_de:informatica-mapa
  - relacionado_con:practica-red-local
  - relacionado_con:proyecto-nivel-3
fuentes:
  - Python Software Foundation — «http.server — HTTP servers» — https://docs.python.org/es/3/library/http.server.html
  - Python Software Foundation — «pathlib — Object-oriented filesystem paths» — https://docs.python.org/es/3/library/pathlib.html
  - systemd — «systemd.service» — https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html
  - systemd — «systemd.exec» — https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html
  - systemd — «systemd.unit» — https://www.freedesktop.org/software/systemd/man/latest/systemd.unit.html
  - Linux man-pages — systemctl(1) — https://man7.org/linux/man-pages/man1/systemctl.1.html
  - Linux man-pages — journalctl(1) — https://man7.org/linux/man-pages/man1/journalctl.1.html
  - ArchWiki — «systemd/User» — https://wiki.archlinux.org/title/Systemd/User
limites:
  - Práctica de bajo riesgo: se ejecuta dentro de una VM desechable con tu usuario normal; no modifica unidades del sistema ni usa sudo.
  - La unidad de ejemplo se verificó sintácticamente con systemd-analyze verify; la prueba con systemctl --user y journalctl la haces tú dentro de la VM.
  - El servicio es de un solo hilo y no está pensado para producción ni para exponerse fuera de 127.0.0.1; la concurrencia y las pruebas se amplían en el Proyecto de Nivel 3.
  - La ruta /usr/bin/python3 depende de tu sistema; compruébala con command -v python3 y ajusta ExecStart si hace falta.
---

## Qué vas a construir

Un servicio local `servicio.py` en Python que expone dos rutas:

- `GET /salud` devuelve `{"estado": "ok"}` para saber si el servicio está vivo.
- `GET /contador` incrementa un contador y lo devuelve como `{"contador": N}`; el valor se guarda en `datos/contador.json` para que sobreviva a un reinicio.
- Cualquier otra ruta devuelve `404` con `{"error": "ruta no encontrada"}`.

Después crearás una unidad `practica-servicio.service` en `~/.config/systemd/user/`, la habilitarás con `systemctl --user`, comprobarás las respuestas con `curl`, revisarás el puerto con `ss` y los registros con `journalctl --user`. Al final la detendrás y limpiarás.

La práctica aplica [Arranque de un sistema](arranque-de-un-sistema.html), [HTTP y web estática](http-y-web-estatica.html) y [Seguridad en sistemas](seguridad-en-sistemas.html).

## Materiales y entorno

- Una VM Linux desechable con systemd, Python 3 y `curl`.
- Una sesión de usuario normal (sin `sudo`); no uses el sistema anfitrión.
- **Nivel de riesgo: bajo.** El servicio escucha solo en `127.0.0.1` y la unidad es de usuario, no del sistema.

Prepara la carpeta dentro de tu VM:

```sh
python3 --version
command -v python3
systemctl --user --version | head -1
mkdir -p /tmp/practica-servicio
cd /tmp/practica-servicio
pwd
```

Si `pwd` no muestra `/tmp/practica-servicio`, detente y revisa. Anota la ruta que devuelve `command -v python3`; en muchas distribuciones es `/usr/bin/python3`, que es la que usaremos en la unidad de ejemplo.

## Procedimiento

### Paso 1: escribir servicio.py

Crea `servicio.py` dentro de `/tmp/practica-servicio`:

```python
#!/usr/bin/env python3
"""Servicio local mínimo: /salud y /contador con estado en un archivo."""
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

BASE = Path(sys.argv[1])
BASE.mkdir(parents=True, exist_ok=True)
os.chmod(BASE, 0o700)
ESTADO = BASE / "contador.json"


def leer_contador():
    if not ESTADO.exists():
        return 0
    return int(json.loads(ESTADO.read_text(encoding="utf-8"))["contador"])


def guardar_contador(valor):
    ESTADO.write_text(json.dumps({"contador": valor}), encoding="utf-8")
    os.chmod(ESTADO, 0o600)


class Manejador(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/salud":
            self.responder(200, {"estado": "ok"})
        elif self.path == "/contador":
            valor = leer_contador() + 1
            guardar_contador(valor)
            self.responder(200, {"contador": valor})
        else:
            self.responder(404, {"error": "ruta no encontrada"})

    def responder(self, estado, carga):
        cuerpo = json.dumps(carga).encode("utf-8")
        self.send_response(estado)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)


if __name__ == "__main__":
    puerto = int(sys.argv[2]) if len(sys.argv) > 2 else 8766
    HTTPServer(("127.0.0.1", puerto), Manejador).serve_forever()
```

Observa las decisiones de seguridad y diseño:

- `BASE.mkdir(...)` y `os.chmod(BASE, 0o700)` dejan la carpeta de datos solo para tu usuario.
- `guardar_contador` escribe el JSON y fuerza modo `600`; si el archivo ya existía con permisos más abiertos, `chmod` los restringe.
- El servidor usa `HTTPServer` (un solo hilo) y escucha en `127.0.0.1`. Es suficiente para esta práctica; en el proyecto del nivel se usa `ThreadingHTTPServer` con un candado.
- La ruta se compara con `self.path == "/salud"`; si añades parámetros como `/contador?x=1`, esta comparación dará `404`. En el proyecto se usa `urlparse`.
- No se imprime nada en `do_GET`, pero `BaseHTTPRequestHandler` escribe una línea de registro por petición en error estándar; `journalctl` la capturará.

### Paso 2: probarlo a mano antes de systemd

Ejecuta el servicio en una terminal:

```sh
python3 /tmp/practica-servicio/servicio.py /tmp/practica-servicio/datos 8766
```

En otra terminal de la VM:

```sh
curl -sS http://127.0.0.1:8766/salud
curl -sS http://127.0.0.1:8766/contador
curl -sS http://127.0.0.1:8766/contador
curl -sS -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8766/no
```

La salida debe ser:

```text
{"estado": "ok"}
{"contador": 1}
{"contador": 2}
404
```

Comprueba permisos y estado:

```sh
stat -c '%a %n' /tmp/practica-servicio/datos /tmp/practica-servicio/datos/contador.json
cat /tmp/practica-servicio/datos/contador.json
ss -ltn | grep 8766
```

Debe mostrar modo `700` para `datos`, modo `600` para `contador.json`, el contenido `{"contador": 2}` y una línea `LISTEN ... 127.0.0.1:8766`. Detén el proceso con `Ctrl+C` en la primera terminal.

Prueba la persistencia: vuelve a arrancarlo y pide `/contador`; debe responder `{"contador": 3}` porque leyó el archivo. Después detenlo de nuevo.

### Paso 3: crear la unidad de systemd de usuario

Crea la carpeta de unidades de usuario si no existe y copia `servicio.py` a una ruta estable dentro de tu VM. Para esta práctica usaremos `/tmp/practica-servicio` como `WorkingDirectory`; en un servicio real conviene una carpeta permanente bajo tu `$HOME`, porque `/tmp` puede limpiarse al reiniciar.

```sh
mkdir -p ~/.config/systemd/user
```

Crea `~/.config/systemd/user/practica-servicio.service` con este contenido (ajusta `ExecStart` si tu Python no está en `/usr/bin/python3`):

```ini
[Unit]
Description=Servicio de práctica local (DatherX Academia)

[Service]
Type=simple
WorkingDirectory=/tmp/practica-servicio
ExecStart=/usr/bin/python3 /tmp/practica-servicio/servicio.py /tmp/practica-servicio/datos 8766
Restart=on-failure
NoNewPrivileges=yes

[Install]
WantedBy=default.target
```

Explicación de las claves:

- `[Unit] Description`: texto para `systemctl status`.
- `Type=simple`: el proceso se queda en primer plano (no se daemoniza por su cuenta); systemd lo considera iniciado al lanzarlo.
- `WorkingDirectory`: directorio inicial del proceso.
- `ExecStart`: comando con rutas absolutas y argumentos separados por espacios.
- `Restart=on-failure`: si termina con error, systemd intenta reiniciarlo.
- `NoNewPrivileges=yes`: impide que el proceso gane privilegios adicionales (por ejemplo con binarios setuid).
- `WantedBy=default.target`: al habilitar la unidad, se crea un enlace para que arranque con el target por defecto del usuario.

Puedes validar la sintaxis sin arrancar nada con:

```sh
systemd-analyze --user verify ~/.config/systemd/user/practica-servicio.service
```

Si tu versión de systemd no acepta `--user` en `verify` o se queja de la ruta, prueba `systemd-analyze verify ~/.config/systemd/user/practica-servicio.service`; un aviso por la ruta de la unidad no siempre es un error de sintaxis. La unidad de ejemplo se comprobó con `systemd-analyze verify` sin errores en una máquina Linux con systemd.

### Paso 4: habilitar, arrancar y observar

Dentro de la VM:

```sh
systemctl --user daemon-reload
systemctl --user enable --now practica-servicio.service
systemctl --user status practica-servicio.service --no-pager
```

`daemon-reload` hace que systemd lea el archivo nuevo o modificado; `enable --now` habilita el arranque con tu sesión y lo inicia en el momento. En `status` debes ver `Active: active (running)` y el comando lanzado. Comprueba el servicio:

```sh
curl -sS http://127.0.0.1:8766/salud
curl -sS http://127.0.0.1:8766/contador
ss -ltn | grep 8766
journalctl --user -u practica-servicio.service -n 20 --no-pager
```

`journalctl --user` muestra la salida de la unidad; deberías ver las líneas de registro de las peticiones `GET /salud HTTP/1.0" 200` y `GET /contador HTTP/1.0" 200`. Si el servicio no arranca, revisa `status` y `journalctl` antes de cambiar nada: los errores típicos son ruta incorrecta de Python, carpeta inexistente o puerto ocupado.

Prueba a reiniciar la unidad y verifica que el contador continúa:

```sh
systemctl --user restart practica-servicio.service
curl -sS http://127.0.0.1:8766/contador
```

El valor debe seguir aumentando, no volver a 1. Detén el servicio:

```sh
systemctl --user stop practica-servicio.service
curl -sS http://127.0.0.1:8766/salud || echo "servicio detenido"
ss -ltn | grep 8766 || echo "puerto libre"
```

### Paso 5: limpiar la unidad y los archivos

Después de guardar tus evidencias, deshabilita la unidad y elimínala:

```sh
systemctl --user disable practica-servicio.service
rm -f ~/.config/systemd/user/practica-servicio.service
systemctl --user daemon-reload
systemctl --user reset-failed practica-servicio.service 2>/dev/null || true
```

Sal de la carpeta y borra solo la tuya tras comprobar la ruta:

```sh
cd /tmp
pwd
ls -d /tmp/practica-servicio
rm -rf /tmp/practica-servicio
[ -d /tmp/practica-servicio ] && echo "Aún existe" || echo "Limpieza OK"
```

Comprueba que `systemctl --user list-unit-files | grep practica-servicio` no devuelve nada y que `ss -ltn | grep 8766` tampoco. Si tu VM es desechable, puedes apagarla sin más; si no, deja el entorno limpio.

## Evidencia que debes guardar

1. `servicio.py` y la salida de `/salud`, `/contador` dos veces y el `404` de la ruta inexistente.
2. La salida de `stat` con permisos `700` y `600`, y de `ss -ltn` mostrando `127.0.0.1:8766`.
3. El contenido de `practica-servicio.service` y la salida de `systemctl --user status` con `active (running)`.
4. Al menos 10 líneas de `journalctl --user -u practica-servicio.service` tras varias peticiones.
5. La prueba de persistencia tras `systemctl --user restart` y la comprobación de que el puerto queda libre al detenerlo.
6. La salida de limpieza de la unidad y de la carpeta temporal.

Puedes guardar el registro en [Laboratorios](laboratorios.html) o en [Mi aprendizaje](mi-aprendizaje.html); esos datos quedan solo en tu navegador.

## Cómo se evalúa

| Criterio | Puntos |
|---|---:|
| `servicio.py` responde `/salud`, incrementa `/contador` y devuelve `404` en otra ruta | 25 |
| Persistencia del contador en archivo con permisos `700`/`600` y comprobación tras reinicio | 20 |
| Unidad de usuario válida, habilitada con `systemctl --user` y con `Restart=on-failure` y `NoNewPrivileges=yes` | 20 |
| Verificación con `ss`, `status` y `journalctl --user` | 15 |
| Limpieza completa de unidad, carpeta y puerto | 10 |
| Explicación de por qué el servicio escucha en `127.0.0.1` y no como root | 10 |

La rúbrica es de autoevaluación; no es una calificación oficial. Continúa con el [Proyecto de Nivel 3](proyecto-nivel-3.html), donde el servicio crece con SQLite, validación estricta, concurrencia y una bitácora encadenada con hashes.
