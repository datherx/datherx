---
titulo: "Práctica — red local en loopback: sockets TCP y HTTP estático"
slug: practica-red-local
tipo: practica
disciplina: Informática
tema: Sockets TCP en Python, servidor HTTP estático, puertos y diagnóstico en loopback
nivel: profundo
estado: verificado
fecha_revision: 2026-12-22
resumen: Práctica guiada para crear un servidor y cliente TCP mínimos en 127.0.0.1, servir un sitio estático con python3 -m http.server, comprobar estados HTTP con curl, observar puertos con ss y resolver localhost sin salir de una VM aislada.
prerrequisitos:
  - Haber leído Redes TCP/IP
  - Haber leído HTTP y web estática
  - Tener Python 3, curl, ip y ss en una VM, contenedor o entorno de práctica
fundamentos:
  - Los sockets TCP permiten intercambiar bytes entre dos procesos en la misma máquina usando loopback
  - Un servidor TCP escucha en una IP y un puerto; accept devuelve un socket para cada cliente
  - python3 -m http.server sirve archivos estáticos y responde 200 o 404 según la ruta
  - curl permite comprobar códigos HTTP y tipos de contenido sin navegador
  - ss muestra qué procesos escuchan en cada dirección y puerto
relaciones:
  - prerrequisito:redes-tcp-ip
  - prerrequisito:http-y-web-estatica
  - aplicacion_de:redes-tcp-ip
  - aplicacion_de:http-y-web-estatica
  - parte_de:informatica-mapa
  - relacionado_con:practica-servicio-local
  - relacionado_con:proyecto-nivel-3
fuentes:
  - Python Software Foundation — «socket — Low-level networking interface» — https://docs.python.org/es/3/library/socket.html
  - Python Software Foundation — «Socket Programming HOWTO» — https://docs.python.org/es/3/howto/sockets.html
  - Python Software Foundation — «http.server — HTTP servers» — https://docs.python.org/es/3/library/http.server.html
  - Python Software Foundation — «ipaddress — IPv4/IPv6 manipulation library» — https://docs.python.org/es/3/library/ipaddress.html
  - Linux man-pages — ss(8) — https://man7.org/linux/man-pages/man8/ss.8.html
  - Linux man-pages — ip(8) — https://man7.org/linux/man-pages/man8/ip.8.html
  - IETF — RFC 9110, «HTTP Semantics» — https://www.rfc-editor.org/rfc/rfc9110
  - ArchWiki — «Network configuration» — https://wiki.archlinux.org/title/Network_configuration
limites:
  - Práctica de bajo riesgo: todo se ejecuta en loopback dentro de una VM o carpeta temporal; no se escanea ni se contacta ninguna red ni dispositivo ajeno.
  - No se practican DNS externo, enrutamiento, Wi-Fi, TLS, HTTP/2 ni servidores web de producción.
  - Las salidas exactas de ip, ss, curl y http.server cambian según la versión y el sistema; se explica qué mirar en cada una.
  - python3 -m http.server es solo para desarrollo y pruebas locales; no está pensado para exponerse en una red.
---

## Qué vas a construir

Tres piezas pequeñas en una carpeta temporal:

1. Un programa `eco_tcp.py` que crea un servidor TCP en `127.0.0.1`, acepta una conexión y devuelve el texto recibido en mayúsculas, mientras un cliente en el mismo programa envía `hola red`.
2. Un sitio estático mínimo `sitio/index.html` servido con `python3 -m http.server` y comprobado con `curl` (código `200`, tipo `text/html`, código `404` en una ruta inexistente).
3. La observación del puerto en escucha con `ss -ltn` y de la resolución de `localhost` con `getent hosts localhost` e `ip -brief addr`.

Esta práctica aplica [Redes TCP/IP](redes-tcp-ip.html) y [HTTP y web estática](http-y-web-estatica.html).

## Materiales y entorno

- Una VM, contenedor o entorno desechable con Python 3, `curl`, `ip` y `ss`.
- Terminal y editor de texto.
- **Nivel de riesgo: bajo.** No uses `sudo`, no escuches en `0.0.0.0` y no consultes direcciones fuera de `127.0.0.1`.

Prepara la carpeta:

```sh
python3 --version
mkdir -p /tmp/practica-red-local
cd /tmp/practica-red-local
pwd
```

Si `pwd` no muestra `/tmp/practica-red-local`, detente y revisa. Trabaja solo dentro de esa carpeta.

## Procedimiento

### Paso 1: servidor y cliente TCP en loopback

Crea `eco_tcp.py`:

```python
import socket
import threading


def atender(servidor):
    conexion, _ = servidor.accept()
    with conexion:
        datos = conexion.recv(1024)
        conexion.sendall(datos.upper())


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind(("127.0.0.1", 0))
    servidor.listen(1)
    puerto = servidor.getsockname()[1]
    hilo = threading.Thread(target=atender, args=(servidor,))
    hilo.start()
    with socket.create_connection(("127.0.0.1", puerto)) as cliente:
        cliente.sendall(b"hola red\n")
        print(cliente.recv(1024).decode().strip())
    hilo.join()
```

Ejecuta `python3 eco_tcp.py`. La salida verificada es:

```text
HOLA RED
```

Puntos clave:

- `bind(("127.0.0.1", 0))` escucha solo en loopback y pide al sistema un puerto libre; `getsockname()[1]` lo devuelve.
- `listen(1)` marca el socket como pasivo, listo para aceptar.
- `accept()` devuelve un socket nuevo para la conexión; el servidor sigue disponible para más clientes.
- `recv(1024)` devuelve los bytes disponibles, no necesariamente todo el mensaje; en un protocolo real necesitas delimitadores o longitudes.
- Hay un hilo para el servidor porque si el mismo hilo hiciera `accept()` y `connect()` se bloquearía esperándose a sí mismo.

Cambia el mensaje por `hola datherx` y comprueba que imprime `HOLA DATHERX`. Vuelve al mensaje original o guarda tu variante como evidencia.

### Paso 2: sitio estático mínimo

Crea la carpeta `sitio` y dentro `index.html`:

```sh
mkdir -p sitio
```

```html
<!doctype html>
<html lang="es">
<meta charset="utf-8">
<title>Hola web estática</title>
<h1>Hola, web estática.</h1>
<p>Este archivo se sirve tal cual, sin backend.</p>
```

Con ese contenido exacto y salto de línea final, el archivo ocupa 172 bytes. Sirve el sitio desde la carpeta que contiene `sitio/`:

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory sitio
```

Deja esa terminal abierta. En otra terminal de la misma VM, pide la portada:

```sh
curl -i http://127.0.0.1:8765/
```

La salida típica en Python 3.14 es:

```http
HTTP/1.0 200 OK
Server: SimpleHTTP/0.6 Python/3.14.10
Date: ...
Content-type: text/html
Content-Length: 172
Last-Modified: ...

<!doctype html>
<html lang="es">
...
```

Los valores de `Date`, `Server` y `Last-Modified` cambian; lo relevante es `200 OK`, `Content-type: text/html` y el contenido de tu página. Comprueba una ruta inexistente y los valores resumidos:

```sh
curl -sS -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8765/no-existe
curl -sS -o /dev/null -w '%{http_code} %{content_type}\n' http://127.0.0.1:8765/
```

La salida debe ser:

```text
404
200 text/html
```

Observa que `--bind 127.0.0.1` evita exponer el servidor a la red local. Cuando termines, vuelve a la terminal del servidor y detenlo con `Ctrl+C`. Si lo dejaste en segundo plano desde una terminal, puedes usar la misma terminal; no hace falta `kill` si usaste `Ctrl+C`.

### Paso 3: ver el puerto en escucha con ss

Mientras el servidor HTTP sigue activo, ejecuta en la otra terminal:

```sh
ss -ltn
```

Busca una línea parecida a:

```text
LISTEN 0      5          127.0.0.1:8765       0.0.0.0:*
```

Las columnas muestran estado (`LISTEN`), cola, dirección local (`127.0.0.1:8765`) y dirección remota (`0.0.0.0:*`, nadie conectado porque `-l` lista solo sockets en escucha). Con `sudo ss -ltnp` podrías ver el proceso, pero en esta práctica no hace falta `sudo`: elige el puerto porque tú lo fijaste en el comando. `ss -ltn` es más limpio que `ifconfig` y es la herramienta recomendada en sistemas Linux actuales.

Prueba también `ss -ltn 'sport = :8765'` si tu versión lo admite, o filtra con `grep 8765` para confirmar el puerto exacto.

### Paso 4: interfaces y resolución local

Ejecuta:

```sh
ip -brief addr
getent hosts localhost
cat /etc/hosts
```

En una VM con red verás `lo` con `127.0.0.1/8` y `::1/128`, y quizá otra interfaz como `eth0` o `ens3`. `localhost` suele resolver a `::1` y/o `127.0.0.1`; `/etc/hosts` contiene las entradas locales que se consultan antes de DNS. `getent hosts` usa la misma configuración NSS que las aplicaciones, por eso es más representativo que hacer `ping` a ciegas.

Los dominios terminados en `.invalid` están reservados por la RFC 2606 para ejemplos que no deben resolverse. Prueba:

```sh
getent hosts servicio.example.invalid
echo "código de salida: $?"
```

Debe fallar la resolución (código distinto de 0). Eso no significa que tu red esté rota: el dominio no existe a propósito. Si la VM no tiene red externa, `lo` sigue disponible para todo lo anterior y para las prácticas.

### Paso 5: experimentar con HTTP y códigos

Con el servidor estático activo, prueba:

```sh
curl -sS -i http://127.0.0.1:8765/no-existe
```

Debe devolver `HTTP/1.0 404 File not found` y un cuerpo HTML de error. Observa la diferencia entre un `404` (el servidor funcionó, pero la ruta no existe) y un fallo de conexión (`Could not connect to server` cuando el servidor está apagado). Prueba a detener el servidor y repetir `curl` para ver el error de conexión rechazada; después vuelve a iniciarlo si quieres seguir.

### Paso 6: limpiar

Detén cualquier servidor que siga activo con `Ctrl+C` o cerrando su terminal. Sal de la carpeta y borra solo la tuya después de comprobar la ruta:

```sh
cd /tmp
pwd
ls -d /tmp/practica-red-local
rm -rf /tmp/practica-red-local
[ -d /tmp/practica-red-local ] && echo "Aún existe" || echo "Limpieza OK"
```

Si `pwd` no es `/tmp` o la ruta no coincide exactamente, no borres nada. Comprueba también que `ss -ltn` ya no muestra los puertos 8765 que abriste.

## Evidencia que debes guardar

1. `eco_tcp.py` y la salida `HOLA RED` (o tu variante) con el mensaje usado.
2. `sitio/index.html`, la salida de `curl -i` con `200 OK` y `Content-type: text/html`, y los códigos `200` y `404` de las pruebas resumidas.
3. La línea de `ss -ltn` que muestra el puerto `8765` escuchando en `127.0.0.1`.
4. La salida de `ip -brief addr` y `getent hosts localhost`, y el fallo de resolución de un nombre `.invalid`.
5. Una explicación breve de por qué el servidor escucha en `127.0.0.1` y no en `0.0.0.0` en esta práctica.

Puedes guardar el registro en [Laboratorios](laboratorios.html) o en [Mi aprendizaje](mi-aprendizaje.html); esos datos quedan solo en tu navegador.

## Cómo se evalúa

| Criterio | Puntos |
|---|---:|
| `eco_tcp.py` funciona y devuelve el mensaje en mayúsculas | 25 |
| Sitio estático servido con `--bind 127.0.0.1` y códigos `200`/`404` comprobados | 25 |
| Puerto observado con `ss` y explicación de `LISTEN` | 15 |
| Interfaz `lo` y resolución de `localhost` documentadas | 15 |
| Explicación de `127.0.0.1` frente a `0.0.0.0` y del comportamiento de `recv` | 10 |
| Evidencia completa y limpieza verificada | 10 |

La rúbrica es de autoevaluación; no es una calificación oficial. Para dar el siguiente paso, convierte lo aprendido en un servicio con estado en [Práctica — servicio local](practica-servicio-local.html) y en el [Proyecto de Nivel 3](proyecto-nivel-3.html).
