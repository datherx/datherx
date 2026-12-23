---
titulo: "Proyecto de Nivel 3 — servicio local de eventos con bitácora encadenada"
slug: proyecto-nivel-3
tipo: practica
disciplina: Informática
tema: Proyecto integrador: HTTP local, SQLite, validación, permisos, concurrencia y auditoría con hashes
nivel: profundo
estado: verificado
fecha_revision: 2026-12-22
resumen: Proyecto integrador del Nivel 3 para construir en una VM un servicio HTTP local en Python que guarda eventos de seguridad en SQLite, valida entradas con límites estrictos, atiende peticiones concurrentes con un candado, escribe una bitácora JSONL encadenada con SHA-256 y detecta manipulación con --verificar-bitacora.
prerrequisitos:
  - Haber leído Sistemas operativos, Redes TCP/IP, HTTP y web estática, Bases de datos relacionales, Concurrencia y paralelismo y Seguridad en sistemas
  - Haber completado las prácticas de SQL, red local y servicio local, o demostrar lo equivalente
  - Escribir Python con la biblioteca estándar, usar sqlite3 y probar con subprocess
  - Tener Python 3 y Git en una VM o contenedor de práctica
fundamentos:
  - Un servicio HTTP local valida método, ruta, cabeceras, tamaño y cuerpo antes de tocar el estado
  - SQLite con restricciones CHECK y llaves internas protege la integridad de los eventos
  - Un candado que cubre la escritura en base y bitácora evita intercalados entre hilos
  - Una cadena de hashes con hash_previo detecta ediciones en la bitácora al recalcularla
  - Los permisos restrictivos, escuchar solo en 127.0.0.1 y no registrar secretos reducen el riesgo
  - Las pruebas deben cubrir errores, concurrencia, permisos y manipulación de la bitácora
relaciones:
  - parte_de:informatica-mapa
  - prerrequisito:redes-tcp-ip
  - prerrequisito:http-y-web-estatica
  - prerrequisito:bases-de-datos-relacionales
  - prerrequisito:concurrencia-y-paralelismo
  - prerrequisito:seguridad-en-sistemas
  - prerrequisito:arranque-de-un-sistema
  - prerrequisito:terminal-y-archivos
  - prerrequisito:control-de-versiones
  - aplicacion_de:practica-sql
  - aplicacion_de:practica-red-local
  - aplicacion_de:practica-servicio-local
  - relacionado_con:proyecto-nivel-2
  - relacionado_con:proyecto-integrador-informatica
fuentes:
  - Python Software Foundation — «http.server — HTTP servers» — https://docs.python.org/es/3/library/http.server.html
  - Python Software Foundation — «sqlite3 — DB-API 2.0 interface for SQLite databases» — https://docs.python.org/es/3/library/sqlite3.html
  - Python Software Foundation — «threading — Thread-based parallelism» — https://docs.python.org/es/3/library/threading.html
  - Python Software Foundation — «hashlib — Secure hashes and message digests» — https://docs.python.org/es/3/library/hashlib.html
  - Python Software Foundation — «json — JSON encoder and decoder» — https://docs.python.org/es/3/library/json.html
  - Python Software Foundation — «argparse — Parser for command-line options, arguments and subcommands» — https://docs.python.org/es/3/library/argparse.html
  - SQLite — «CREATE TABLE» — https://www.sqlite.org/lang_createtable.html
  - SQLite — «Transactions» — https://www.sqlite.org/lang_transaction.html
  - SQLite — «Foreign Key Support» — https://www.sqlite.org/foreignkeys.html
  - IETF — RFC 9110, «HTTP Semantics» — https://www.rfc-editor.org/rfc/rfc9110
  - OWASP — «OWASP Top 10» — https://owasp.org/www-project-top-ten/
  - Chacon y Straub — Pro Git (2.ª edición), «Guardando cambios en el Repositorio» — https://git-scm.com/book/es/v2/Fundamentos-de-Git-Guardando-cambios-en-el-Repositorio
limites:
  - Proyecto de bajo riesgo: se hace en una VM, contenedor o carpeta temporal con datos inventados; no usa datos personales, no se publica en internet y no se conecta a servicios externos.
  - El servicio escucha solo en 127.0.0.1 y no tiene autenticación ni TLS; no está destinado a exponerse a una red compartida ni a producción.
  - La cadena de hashes detecta ediciones, inserciones o borrados intermedios si el atacante no recalcula toda la cadena, pero no impide que alguien con permiso de escritura borre el archivo completo o lo reescriba; la integridad fuerte requiere copia externa o firmas con llaves fuera del sistema.
  - SQLite y el archivo JSONL son locales a una máquina; no hay respaldos automáticos, replicación ni coordinación entre varios nodos.
  - La autoevaluación con rúbrica no es una calificación oficial ni certifica competencia profesional; requiere revisión por una persona competente y todavía no se ha aplicado a estudiantes.
---

## El proyecto

Construir `bitacora.py`, un servicio HTTP local en Python (solo biblioteca estándar) que registra **eventos de seguridad inventados** en una base SQLite y escribe cada petición atendida en una bitácora JSONL encadenada con SHA-256. El servicio debe:

- Atender `GET /salud`, `GET /eventos?limite=N` y `POST /eventos` en `127.0.0.1`.
- Validar estrictamente el método, la cabecera `Content-Type`, el tamaño del cuerpo y los campos del evento.
- Guardar los eventos en `bitacora.db` (tabla `eventos` con restricciones `CHECK`) y registrar cada petición en `acceso.log` como una línea JSON con `hash_previo` y `hash`.
- Proteger las escrituras con un candado para que varias peticiones simultáneas no corrompan la base ni la cadena.
- Usar permisos `700` en el directorio y `600` en los archivos.
- Ofrecer `--verificar-bitacora RUTA` para revisar la cadena y devolver código `0` si es válida o `1` si detecta manipulación.
- Pasar `pruebas_bitacora.py` con al menos 19 comprobaciones, que cubran errores, concurrencia, permisos y alteración de la bitácora.

El objetivo es integrar el Nivel 3: procesos y sockets, HTTP, SQLite, concurrencia, permisos, mínimo privilegio, validación de entradas, auditoría y documentación. No basta con que responda el caso feliz: debe rechazar entradas inválidas sin cambiar el estado y detectar manipulación de la bitácora.

## Materiales y entorno

- Una VM o contenedor desechable con Python 3 y Git instalados.
- Terminal y editor de texto.
- Datos inventados: usuarios como `ana`, `luis_2`, `user_0` y detalles sin información personal real.
- **Nivel de riesgo: bajo.** Trabaja en `/tmp/proyecto-nivel3`, sin `sudo`, sin datos reales y sin publicar en internet.

Prepara el espacio:

```sh
python3 --version
git --version
mkdir -p /tmp/proyecto-nivel3
cd /tmp/proyecto-nivel3
pwd
git init -b main
git config user.name "Estudiante Prueba"
git config user.email "estudiante@example.invalid"
```

La identidad de ejemplo es inventada y local al repositorio porque usas `git config` sin `--global`. Si `pwd` no muestra `/tmp/proyecto-nivel3`, detente y revisa. No publiques el repositorio.

## Requisitos funcionales

### Línea de comandos

```sh
python3 bitacora.py --directorio DATOS --puerto 8787
python3 bitacora.py --directorio DATOS --puerto 0
python3 bitacora.py --verificar-bitacora DATOS/acceso.log
```

- `--directorio` es la carpeta donde vivirán `bitacora.db` y `acceso.log` (por defecto `datos`).
- `--puerto` va de `0` a `65535`; `0` pide al sistema un puerto libre. Por defecto `8765`. El servicio escucha **siempre** en `127.0.0.1`.
- Al iniciar, imprime en salida estándar `Servicio en http://127.0.0.1:PUERTO` (con el puerto real) y vacía el búfer para que un script pueda leer la línea y saber a qué puerto conectarse. Después atiende peticiones hasta `Ctrl+C` o terminación.
- Si el directorio de bitácora existente está corrupto, no arranca, muestra un error claro en error estándar y devuelve código `1`.
- `--verificar-bitacora RUTA` imprime `OK: cadena válida con N líneas` y devuelve `0` si la cadena es válida; si no, imprime un mensaje que empieza con `ERROR:` (incluyendo el número de línea cuando aplica) y devuelve `1`. Si el archivo no existe, también devuelve `1`.

### Rutas y métodos

| Método y ruta | Comportamiento | Código |
|---|---|---:|
| `GET /salud` | Devuelve `{"estado": "ok"}` | `200` |
| `GET /eventos?limite=N` | Devuelve `{"total": TOTAL, "eventos": [...]}` con los eventos más recientes primero (`ORDER BY id DESC LIMIT ?`); `N` entero de 1 a 100; por defecto 20 | `200` |
| `GET /eventos` con `limite` inválido | `{"error": "..."}` | `400` |
| `POST /eventos` con evento válido | Guarda el evento y devuelve el registro con `id` y `creado_en` | `201` |
| Ruta desconocida | `{"error": "ruta no encontrada"}` | `404` |
| Método no permitido en ruta conocida | Error JSON y cabecera `Allow` con los métodos permitidos: `GET` para `/salud`, `GET, POST` para `/eventos` | `405` |
| `POST /eventos` sin `Content-Length` | Error JSON | `411` |
| `POST /eventos` con `Content-Type` que no sea `application/json` (se acepta `; charset=utf-8`) | Error JSON | `415` |
| `POST /eventos` con cuerpo mayor a 4096 bytes | Error JSON, sin leer el cuerpo como evento | `413` |
| `POST /eventos` con JSON inválido, campos incorrectos o valores inválidos | Error JSON descriptivo en español | `400` |

Todas las respuestas son JSON UTF-8 con `Content-Type: application/json; charset=utf-8`, `Content-Length` y `Cache-Control: no-store`. Los errores no deben incluir trazas ni detalles internos.

### Validación del evento

El cuerpo de `POST /eventos` debe ser un objeto JSON con **exactamente** los campos `tipo`, `usuario` y `detalle` (ni faltantes ni extra):

- `tipo`: una cadena igual a `acceso`, `alerta` o `cambio`.
- `usuario`: cadena de 1 a 32 caracteres que cumpla `^[a-z0-9_-]+$` (solo minúsculas, dígitos, guion y guion bajo).
- `detalle`: cadena que, tras quitar espacios al inicio y al final, tenga de 1 a 200 caracteres y no contenga caracteres de control (códigos menores a 32 o 127). Guarda la versión sin espacios extremos.
- El JSON debe ser UTF-8 válido y el cuerpo total no puede superar 4096 bytes.
- Cualquier otro campo o tipo se rechaza con `400`, sin insertar nada en la base ni en la bitácora de eventos (la petición rechazada sí queda registrada en `acceso.log` con su código de estado).

Respuesta de ejemplo para un `POST` válido (el `id` y `creado_en` varían):

```json
{"id": 1, "tipo": "acceso", "usuario": "ana", "detalle": "inicio de turno", "creado_en": "2026-12-23T02:11:03Z"}
```

`creado_en` y las marcas de tiempo son UTC en formato ISO 8601 con segundos y sufijo `Z`.

## Almacenamiento y bitácora

### Base SQLite

`bitacora.db` se crea si no existe y contiene una tabla `eventos` con al menos:

- `id INTEGER PRIMARY KEY AUTOINCREMENT`
- `tipo TEXT NOT NULL CHECK (tipo IN ('acceso', 'alerta', 'cambio'))`
- `usuario TEXT NOT NULL CHECK (length(usuario) BETWEEN 1 AND 32)`
- `detalle TEXT NOT NULL CHECK (length(detalle) BETWEEN 1 AND 200)`
- `creado_en TEXT NOT NULL`

La carpeta de datos se crea si no existe y se ajusta a modo `700`; `bitacora.db` y `acceso.log` se ajustan a modo `600`. Cada conexión a SQLite debe abrirse y cerrarse de forma segura, y las inserciones se hacen dentro de una transacción (`with conexion:` o equivalente).

### Bitácora encadenada

`acceso.log` es un archivo JSONL: una línea JSON por cada petición HTTP atendida (incluidas las que terminan en error), con permiso `600`. Cada línea contiene:

```json
{"ts":"...","metodo":"POST","ruta":"/eventos","estado":201,"usuario":"ana","hash_previo":"...","hash":"..."}
```

- `ts`: UTC ISO 8601 con segundos y `Z`.
- `metodo`, `ruta` (sin consulta), `estado`, `usuario` (`null` si la petición no trae un usuario válido o es un error).
- `hash_previo`: hash de la línea anterior; para la primera línea son 64 ceros.
- `hash`: SHA-256 hexadecimal de la cadena `hash_previo + "\n" + canonico`, donde `canonico` es el JSON de `{"estado", "metodo", "ruta", "ts", "usuario"}` con claves ordenadas, sin espacios (`separators=(",", ":")`) y UTF-8. En Python:

```python
def _hash_registro(previo, base):
    canonico = json.dumps(base, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256((previo + "\n" + canonico).encode("utf-8")).hexdigest()
```

- La escritura de cada línea se protege con un candado junto con la escritura de la base, se vacía el búfer (`flush`) y se sincroniza con `os.fsync`. Al reiniciar con una bitácora válida, la cadena continúa desde el último hash.
- `--verificar-bitacora` lee todas las líneas, comprueba que `hash_previo` coincide con el hash anterior, que están los cinco campos y que `hash` coincide con el recálculo. Cualquier JSON inválido, campo faltante o hash distinto devuelve `ERROR: línea N: ...`.

## Contrato de clases y funciones

El módulo `bitacora.py` debe poder importarse sin arrancar el servidor y definir:

| Elemento | Comportamiento |
|---|---|
| `ErrorValidacion(ValueError)` | excepción para errores de datos de entrada que se responden con `400` |
| `validar_evento(datos)` | valida el objeto JSON y devuelve un diccionario con `tipo`, `usuario` y `detalle` normalizados, o lanza `ErrorValidacion` |
| `Almacen(ruta)` | gestiona la base SQLite; crea la carpeta, la tabla y ajusta permisos `600`; métodos `guardar(evento, creado_en)` y `listar(limite=20)` que devuelve `(total, eventos)` |
| `verificar_bitacora(ruta)` | devuelve `(valido, numero_linea, mensaje)`; `valido` es booleano |
| `BitacoraHash(ruta)` | carga o crea la bitácora, verifica su validez al abrir y tiene `registrar(metodo, ruta, estado, usuario)`; usa `threading.Lock` para proteger la escritura |
| `Servicio(ThreadingHTTPServer)` | configura `directorio`, `almacen`, `bitacora` y un `threading.Lock`; `daemon_threads = True` y `allow_reuse_address = True` |
| `crear_servidor(directorio, puerto=8765)` | crea el servidor en `127.0.0.1` y valida el puerto |
| `main(argv=None)` | interpreta argumentos, maneja `--verificar-bitacora` o arranca el servidor y devuelve el código de salida |

Puedes separar el código en varios módulos si lo documentas, pero `pruebas_bitacora.py` debe poder ejecutar `bitacora.py` como script y pasar sin cambios en su interfaz pública.

## Ejemplos verificables

En una terminal dentro de `/tmp/proyecto-nivel3`:

```sh
python3 bitacora.py --directorio datos --puerto 8787
```

En otra terminal:

```sh
curl -sS -i http://127.0.0.1:8787/salud
curl -sS -i -X POST http://127.0.0.1:8787/eventos \
  -H 'Content-Type: application/json' \
  -d '{"tipo":"acceso","usuario":"ana","detalle":"inicio de turno"}'
curl -sS 'http://127.0.0.1:8787/eventos?limite=1'
curl -sS -o /dev/null -w '404=%{http_code} ' http://127.0.0.1:8787/no
curl -sS -o /dev/null -w '405=%{http_code} ' -X DELETE http://127.0.0.1:8787/eventos
curl -sS -o /dev/null -w '415=%{http_code} ' -X POST http://127.0.0.1:8787/eventos -H 'Content-Type: text/plain' -d 'x'
curl -sS -o /dev/null -w '400=%{http_code} ' -X POST http://127.0.0.1:8787/eventos -H 'Content-Type: application/json' -d '{"tipo":"malo","usuario":"ana","detalle":"x"}'
stat -c '%a %n' datos datos/bitacora.db datos/acceso.log
python3 bitacora.py --verificar-bitacora datos/acceso.log
```

Resultados verificados en la implementación de referencia (el puerto, las fechas y los hashes cambian en cada ejecución):

- `GET /salud` responde `HTTP/1.0 200 OK` con `Content-Type: application/json; charset=utf-8` y cuerpo `{"estado": "ok"}`.
- `POST /eventos` responde `HTTP/1.0 201 Created` con un JSON como el mostrado arriba; el segundo evento válido recibe `id: 2`.
- `GET /eventos?limite=1` devuelve `{"total": 2, "eventos": [{"id": 2, ...}]}`.
- Los códigos comprobados son `404=404`, `405=405`, `415=415`, `400=400` y `413=413` con un cuerpo de 5000 bytes.
- `stat` muestra `700 datos`, `600 datos/bitacora.db` y `600 datos/acceso.log`.
- Con diez `POST /eventos` concurrentes desde diez hilos, todos responden `201` con identificadores únicos `1` a `10`; el listado tiene `total: 10` y `len(eventos) == 10`; la bitácora queda con 11 líneas (los 10 POST y una consulta `GET /eventos`) y `--verificar-bitacora` responde `OK: cadena válida con 11 líneas` con código `0`.
- Si se cambia un `"estado":201` por `"estado":200` en la línea 4 de esa bitácora, `--verificar-bitacora` responde `ERROR: línea 4: hash no coincide` y código `1`.

## Pruebas base

Crea `pruebas_bitacora.py` con este contenido. Está probado contra la implementación de referencia y pasa completo con `python3 pruebas_bitacora.py`:

```python
import concurrent.futures
import json
import pathlib
import stat
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request

SERVICIO = str(pathlib.Path(__file__).with_name("bitacora.py"))


def peticion(base, metodo, ruta, cuerpo=None, cabeceras=None):
    datos = None
    headers = dict(cabeceras or {})
    if cuerpo is not None:
        if isinstance(cuerpo, (dict, list)):
            datos = json.dumps(cuerpo).encode("utf-8")
            headers.setdefault("Content-Type", "application/json")
        elif isinstance(cuerpo, str):
            datos = cuerpo.encode("utf-8")
        else:
            datos = cuerpo
    req = urllib.request.Request(base + ruta, data=datos, method=metodo, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8")), dict(resp.headers)
    except urllib.error.HTTPError as error:
        return error.code, json.loads(error.read().decode("utf-8")), dict(error.headers)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        directorio = pathlib.Path(tmp) / "datos"
        proceso = subprocess.Popen(
            [sys.executable, SERVICIO, "--directorio", str(directorio), "--puerto", "0"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
        )
        try:
            linea = proceso.stdout.readline().strip()
            assert linea.startswith("Servicio en http://127.0.0.1:"), linea
            base = linea.split("Servicio en ", 1)[1]
            print("1. servicio iniciado en", base)

            estado, cuerpo, _ = peticion(base, "GET", "/salud")
            assert estado == 200 and cuerpo == {"estado": "ok"}
            print("2. /salud responde 200")

            estado, cuerpo, _ = peticion(base, "GET", "/no-existe")
            assert estado == 404 and "error" in cuerpo
            print("3. ruta desconocida da 404")

            evento = {"tipo": "acceso", "usuario": "ana", "detalle": "inicio de turno"}
            estado, cuerpo, _ = peticion(base, "POST", "/eventos", evento)
            assert estado == 201 and cuerpo["id"] == 1 and cuerpo["usuario"] == "ana"
            print("4. POST válido crea evento 201")

            estado, cuerpo, _ = peticion(
                base, "POST", "/eventos",
                {"tipo": "alerta", "usuario": "luis_2", "detalle": "3 intentos fallidos"},
                {"Content-Type": "application/json; charset=utf-8"},
            )
            assert estado == 201 and cuerpo["id"] == 2
            print("5. Content-Type con charset también se acepta")

            estado, _, _ = peticion(base, "POST", "/eventos", "x", {"Content-Type": "text/plain"})
            assert estado == 415
            print("6. Content-Type incorrecto da 415")

            estado, _, _ = peticion(base, "POST", "/eventos", "{no es json", {"Content-Type": "application/json"})
            assert estado == 400
            print("7. JSON inválido da 400")

            estado, _, _ = peticion(base, "POST", "/eventos", {"tipo": "malo", "usuario": "ana", "detalle": "x"})
            assert estado == 400
            print("8. tipo inválido da 400")

            estado, _, _ = peticion(base, "POST", "/eventos", {**evento, "extra": 1})
            assert estado == 400
            print("9. campo extra da 400")

            estado, _, _ = peticion(base, "POST", "/eventos", {"tipo": "acceso", "usuario": "Ana;rm", "detalle": "x"})
            assert estado == 400
            print("10. usuario inválido da 400")

            estado, _, _ = peticion(
                base, "POST", "/eventos", b"a" * 5000,
                {"Content-Type": "application/json"},
            )
            assert estado == 413
            print("11. cuerpo mayor a 4096 bytes da 413")

            estado, cuerpo, _ = peticion(base, "GET", "/eventos?limite=1")
            assert estado == 200 and cuerpo["total"] == 2 and len(cuerpo["eventos"]) == 1
            assert cuerpo["eventos"][0]["id"] == 2
            print("12. listado con límite devuelve el más reciente")

            estado, _, _ = peticion(base, "GET", "/eventos?limite=0")
            assert estado == 400
            print("13. límite inválido da 400")

            estado, _, cabeceras = peticion(base, "DELETE", "/eventos")
            assert estado == 405 and cabeceras.get("Allow") == "GET, POST"
            print("14. método no permitido da 405 con Allow")

            estado, _, cabeceras = peticion(base, "POST", "/salud", {"x": 1})
            assert estado == 405 and cabeceras.get("Allow") == "GET"
            print("15. POST a /salud da 405")

            estado, cuerpo, _ = peticion(base, "GET", "/eventos?limite=100")
            ids_antes = {e["id"] for e in cuerpo["eventos"]}

            def enviar(i):
                return peticion(base, "POST", "/eventos", {
                    "tipo": "cambio", "usuario": f"user_{i}", "detalle": f"prueba {i}",
                })

            with concurrent.futures.ThreadPoolExecutor(max_workers=10) as grupo:
                resultados = list(grupo.map(enviar, range(10)))
            assert all(estado == 201 for estado, _, _ in resultados)
            ids_nuevos = {cuerpo["id"] for _, cuerpo, _ in resultados}
            assert len(ids_nuevos) == 10 and not (ids_nuevos & ids_antes)

            estado, cuerpo, _ = peticion(base, "GET", "/eventos?limite=100")
            assert estado == 200 and cuerpo["total"] == 12 and len(cuerpo["eventos"]) == 12
            print("16. diez POST concurrentes se guardan sin perder eventos")
        finally:
            proceso.terminate()
            proceso.wait(timeout=5)

        modo_directorio = stat.S_IMODE(directorio.stat().st_mode)
        modo_db = stat.S_IMODE((directorio / "bitacora.db").stat().st_mode)
        modo_log = stat.S_IMODE((directorio / "acceso.log").stat().st_mode)
        assert (modo_directorio, modo_db, modo_log) == (0o700, 0o600, 0o600)
        print("17. permisos 700 en carpeta y 600 en archivos")

        ruta_log = directorio / "acceso.log"
        resultado = subprocess.run(
            [sys.executable, SERVICIO, "--verificar-bitacora", str(ruta_log)],
            capture_output=True, text=True, check=False,
        )
        assert resultado.returncode == 0 and resultado.stdout.startswith("OK:"), resultado
        print("18. cadena de hashes válida")

        lineas = ruta_log.read_text(encoding="utf-8").splitlines()
        assert len(lineas) == 26  # cada petición atendida deja una línea en la bitácora
        for i, texto in enumerate(lineas):
            if '"estado":201' in texto:
                lineas[i] = texto.replace('"estado":201', '"estado":200', 1)
                break
        else:
            raise AssertionError("no se encontró una línea con estado 201")
        ruta_log.write_text("\n".join(lineas) + "\n", encoding="utf-8")
        resultado = subprocess.run(
            [sys.executable, SERVICIO, "--verificar-bitacora", str(ruta_log)],
            capture_output=True, text=True, check=False,
        )
        assert resultado.returncode == 1 and "ERROR:" in resultado.stdout and "línea" in resultado.stdout
        print("19. alterar una línea rompe la cadena y se detecta")

    print("Pruebas de bitácora: OK")


if __name__ == "__main__":
    main()
```

Al ejecutarlo con la implementación correcta termina imprimiendo:

```text
1. servicio iniciado en http://127.0.0.1:...
...
19. alterar una línea rompe la cadena y se detecta
Pruebas de bitácora: OK
```

El número de puerto cambia en cada ejecución porque se pide `--puerto 0`. Si una prueba falla, revisa primero el contrato correspondiente (por ejemplo, `Allow` exacto o la forma de la respuesta de `/eventos`).

## Entregables

1. `bitacora.py` con la implementación completa y la guarda `if __name__ == "__main__":`.
2. `pruebas_bitacora.py` que pase completo, ampliado con al menos 4 comprobaciones propias: por ejemplo, falta de `Content-Length` (`411`), detalle con caracteres de control, `detalle` de 201 caracteres, arranque con bitácora corrupta y persistencia del contador de IDs tras reiniciar.
3. `README.md` con qué hace el servicio, requisitos, cómo arrancarlo, ejemplos reales de `curl` y `--verificar-bitacora`, cómo correr las pruebas, esquema de la base, formato de la bitácora y límites.
4. `entrega.md` con la evidencia: salida de las pruebas, ejecuciones de consola, análisis breve de amenazas y mitigaciones, autoevaluación con la rúbrica y una explicación de cómo el candado y la cadena de hashes evitan o detectan problemas.
5. Repositorio Git local con al menos 6 commits significativos, un `.gitignore` que excluya `datos/`, `__pycache__/`, `*.pyc` y archivos temporales, y una rama de mejora fusionada en `main`.
6. Evidencia de limpieza: el proceso detenido, sin archivos temporales fuera de tu carpeta y con el puerto libre.

## Fases de trabajo

### Fase 1: validación y pruebas de datos

Empieza por `validar_evento` y `ErrorValidacion`. Prueba casos válidos e inválidos antes de levantar el servidor:

```python
from bitacora import ErrorValidacion, validar_evento

assert validar_evento({"tipo": "acceso", "usuario": "ana", "detalle": "  hola  "}) == {
    "tipo": "acceso", "usuario": "ana", "detalle": "hola",
}
for malo in (
    {"tipo": "otro", "usuario": "ana", "detalle": "x"},
    {"tipo": "acceso", "usuario": "Ana", "detalle": "x"},
    {"tipo": "acceso", "usuario": "ana;rm", "detalle": "x"},
    {"tipo": "acceso", "usuario": "ana", "detalle": "   "},
    {"tipo": "acceso", "usuario": "ana", "detalle": "x" * 201},
    {"tipo": "acceso", "usuario": "ana", "detalle": "x", "extra": 1},
    ["no", "es", "objeto"],
):
    try:
        validar_evento(malo)
    except ErrorValidacion:
        pass
    else:
        raise AssertionError(f"evento inválido aceptado: {malo!r}")

print("Validación de eventos: OK")
```

Haz un commit inicial con `.gitignore`, `pruebas_bitacora.py` y la especificación o `README.md` en borrador.

### Fase 2: almacén SQLite con permisos

Implementa `Almacen` y `BitacoraHash`. Comprueba que:

- La carpeta de datos se crea con modo `700` y los archivos quedan en `600`.
- `guardar` inserta dentro de una transacción y devuelve el registro con `id`, `tipo`, `usuario`, `detalle` y `creado_en`.
- `listar(limite)` devuelve el total y los eventos ordenados del más reciente al más antiguo.
- Insertar un tipo inválido directamente con SQL es rechazado por el `CHECK`.
- `verificar_bitacora` acepta una bitácora recién creada y rechaza una alterada; el mensaje incluye el número de línea.

### Fase 3: servidor HTTP y errores

Implementa `Servicio`, `Manejador` y `crear_servidor`. Revisa el orden de las comprobaciones en `POST /eventos`:

1. Ruta conocida (si no, `404`).
2. Método permitido (si no, `405` con `Allow`).
3. `Content-Type` JSON (si no, `415`).
4. `Content-Length` presente y entero no negativo (si no, `411` o `400`).
5. Tamaño máximo de 4096 bytes (si no, `413`, sin leer como evento).
6. Leer el cuerpo y decodificar UTF-8/JSON (si falla, `400`).
7. `validar_evento` (si falla, `400`).
8. Guardar con el candado y responder `201`.

Todas las respuestas, también los errores, registran una línea en `acceso.log`. Prueba a mano con `curl -i` al menos un `200`, un `201`, un `400`, un `404`, un `405`, un `413` y un `415`.

### Fase 4: bitácora encadenada y concurrencia

Asegúrate de que:

- La primera línea use `hash_previo` de 64 ceros.
- Cada línea encadene con el hash de la anterior y el cálculo coincida con `_hash_registro`.
- Al reiniciar el servicio con la misma carpeta, la cadena continúe desde el último hash.
- Si la bitácora está corrupta al arrancar, el servicio no inicie y devuelva código `1`.
- El candado cubra la escritura en SQLite y la escritura de la línea de bitácora, de modo que dos hilos no intercalen IDs ni hashes.
- Las diez peticiones concurrentes de `pruebas_bitacora.py` terminen todas en `201` con IDs únicos.

Amplía con tus propias pruebas: `--puerto` fuera de rango devuelve error; `--verificar-bitacora` de un archivo inexistente devuelve `1`; un evento con `detalle` de 200 caracteres se acepta y de 201 se rechaza; un carácter de control como `\u0007` se rechaza; una bitácora corrupta impide arrancar.

### Fase 5: README, rama de mejora y cierre

1. Crea una rama `mejora`, por ejemplo para añadir `GET /eventos?tipo=acceso` o para que `--verificar-bitacora` imprima la línea exacta del primer fallo. Agrega su prueba, haz commit y fusiónala en `main` con `git merge mejora`.
2. Escribe el `README.md` con ejemplos reales, no inventados.
3. Revisa `git status`, `git log --oneline --graph --decorate` y que no haya archivos con datos reales ni credenciales.
4. Completa `entrega.md` con la evidencia, la autoevaluación y el análisis de amenazas y límites.
5. Ejecuta una última vez `python3 pruebas_bitacora.py` y las pruebas propias.

## Rúbrica de autoevaluación

| Criterio | Puntos |
|---|---:|
| Rutas, métodos, códigos y cabeceras correctos, incluidos `Allow`, `Content-Length` y JSON UTF-8 | 20 |
| Validación estricta de campos, tipos, longitudes, caracteres de control y tamaño máximo | 15 |
| SQLite con esquema y `CHECK`, transacciones, IDs persistentes y `--verificar-bitacora` | 20 |
| Bitácora JSONL encadenada con `hash_previo` y `hash`, `fsync`, verificación de manipulación y arranque con bitácora corrupta | 15 |
| Concurrencia: candado correcto y diez POST simultáneos sin pérdida ni IDs duplicados | 10 |
| Permisos `700`/`600`, escucha en `127.0.0.1`, sin secretos ni datos personales | 10 |
| README, `entrega.md`, pruebas propias, Git con 6 commits y rama fusionada | 10 |
| **Total** | **100** |

Se considera terminado con 70 o más puntos, todas las pruebas en verde y la limpieza verificada. Si no puedes marcar un criterio con evidencia, no te des los puntos; anota qué falta.

## Definición de terminado

- [ ] `python3 pruebas_bitacora.py` pasa completo en la VM y termina con `Pruebas de bitácora: OK`.
- [ ] Las cuatro comprobaciones propias adicionales están implementadas y pasan.
- [ ] Los códigos `200`, `201`, `400`, `404`, `405`, `411`, `413` y `415` están comprobados a mano y en pruebas.
- [ ] `stat` muestra `700` en el directorio y `600` en `bitacora.db` y `acceso.log`.
- [ ] Diez POST concurrentes producen diez eventos con IDs únicos y la cadena de hashes queda válida.
- [ ] Alterar una línea de la bitácora hace que `--verificar-bitacora` devuelva `1` con el número de línea.
- [ ] Arrancar con una bitácora corrupta falla con código `1` y mensaje claro.
- [ ] Reiniciar el servicio conserva los eventos y continúa la cadena de hashes.
- [ ] El README permite a otra persona ejecutar el proyecto sin preguntarte.
- [ ] Hay al menos 6 commits con mensajes claros y una rama fusionada; `git status` está limpio o solo con archivos ignorados.
- [ ] Se documentan amenazas consideradas, mitigaciones y límites del servicio.
- [ ] No se usaron datos reales, no se usó `sudo` y no se publicó nada en internet.
- [ ] La autoevaluación tiene evidencia y reconoce lo que falta.

## Cómo guardar y limpiar

Detén el servicio con `Ctrl+C` o termina su proceso. Conserva el proyecto dentro de la VM o copia la carpeta si quieres seguir mejorándolo. Si trabajaste en `/tmp/proyecto-nivel3`, comprueba la ruta antes de borrar:

```sh
cd /tmp
pwd
ls -d /tmp/proyecto-nivel3
ss -ltn | grep -E '8765|8787' || echo "puertos libres"
```

Solo si la ruta es exactamente `/tmp/proyecto-nivel3`, ya guardaste tus evidencias y no hay servicios tuyos escuchando en esos puertos, puedes eliminarla con `rm -rf /tmp/proyecto-nivel3`. Si tienes dudas, no borres.

## Límites y honestidad

- Este proyecto demuestra comprensión práctica de HTTP local, SQLite, validación, concurrencia con candado, permisos, mínimo privilegio y auditoría con cadena de hashes; no demuestra por sí solo nivel profesional ni sustituye una revisión competente.
- El servicio solo escucha en `127.0.0.1` y no tiene autenticación, autorización, TLS ni límites de tasa. Exponerlo a una red compartida sin esas medidas sería un error.
- La cadena de hashes sirve para detectar manipulación accidental o de alguien que no recalcula toda la cadena; no impide que quien tenga permiso de escritura borre el archivo entero, lo trunque o reescriba la cadena completa. Para una garantía mayor se necesitan copias externas, firmas con llave fuera del sistema o un servicio de auditoría separado.
- La base SQLite y la bitácora no se respaldan automáticamente y no están preparadas para varios procesos servidores ni para varias máquinas.
- La rúbrica es de autoevaluación. Todavía no hay revisión externa ni prueba con estudiantes; queda pendiente y se declara.
- Si usas ayuda de otra persona o de una herramienta, decláralo en `entrega.md` y asegúrate de poder explicar cada línea que entregas.

## Preguntas para seguir explorando

- ¿Cuántas peticiones concurrentes resiste el servicio? ¿Dónde está el cuello de botella y qué cambiarías para aumentarlo?
- ¿Qué añadirías para que `GET /eventos` filtrara por tipo o usuario sin romper la validación ni la paginación?
- ¿Cómo migrarías la bitácora a un formato con sellado de tiempo verificable o firma digital, y qué llaves usarías?
- ¿Qué cambios harían falta para exponer el servicio a otra máquina de forma responsable (autenticación, TLS, registro de clientes, límite de tasa)?
- ¿Cómo comprobarías que el candado realmente protege la base y la bitácora si quitaras el candado en una copia? ¿Qué errores o pruebas fallarían de forma intermitente?

Al terminar, actualiza tu avance en [Mi aprendizaje](mi-aprendizaje.html) y revisa el mapa de [Informática](informatica-mapa.html) para ver qué queda de la revisión pendiente. Cuando superes el Nivel 3, el siguiente paso es el [Proyecto integrador de Informática](proyecto-integrador-informatica.html), que reúne toda la ruta.
