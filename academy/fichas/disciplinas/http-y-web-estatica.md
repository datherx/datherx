---
titulo: "HTTP y web estática: peticiones, respuestas, HTML/CSS/JS y publicación"
slug: http-y-web-estatica
tipo: disciplina
disciplina: Informática
tema: Protocolo HTTP, sitio estático y publicación segura
nivel: profundo
estado: verificado
fecha_revision: 2026-12-22
resumen: Cómo funciona una petición HTTP, qué significan métodos, estados, encabezados y tipos MIME, cómo se compone un sitio estático con HTML, CSS y JavaScript, y cómo servirlo y publicarlo sin filtrar secretos.
prerrequisitos:
  - Entender TCP/IP, direcciones y puertos a nivel básico
  - Manejar la terminal, rutas y archivos
  - Poder editar un archivo de texto y ejecutar comandos en una carpeta temporal
fundamentos:
  - HTTP es un protocolo de petición y respuesta con métodos, rutas, encabezados y códigos de estado
  - Un sitio estático entrega archivos HTML, CSS, JavaScript y recursos sin lógica de servidor propia
  - El código HTML, CSS y JavaScript se ejecuta en el navegador y es visible para cualquier visitante
  - El tipo MIME y las rutas relativas determinan cómo el navegador interpreta y enlaza los recursos
  - Publicar en un hosting estático exige probar antes, cuidar enlaces y no incluir secretos ni datos personales
relaciones:
  - prerrequisito:redes-tcp-ip
  - prerrequisito:terminal-y-archivos
  - parte_de:informatica-mapa
  - relacionado_con:seguridad-en-sistemas
  - relacionado_con:practica-servicio-local
  - relacionado_con:proyecto-nivel-3
  - relacionado_con:academy-sin-backend
fuentes:
  - IETF — RFC 9110, «HTTP Semantics» — https://www.rfc-editor.org/rfc/rfc9110
  - IETF — RFC 9112, «HTTP/1.1» — https://www.rfc-editor.org/rfc/rfc9112
  - MDN Web Docs — «Descripción general de HTTP» — https://developer.mozilla.org/es/docs/Web/HTTP/Overview
  - MDN Web Docs — «Métodos de petición HTTP» — https://developer.mozilla.org/es/docs/Web/HTTP/Methods
  - MDN Web Docs — «Códigos de estado de respuesta HTTP» — https://developer.mozilla.org/es/docs/Web/HTTP/Status
  - MDN Web Docs — «Tipos MIME» — https://developer.mozilla.org/es/docs/Web/HTTP/Basics_of_HTTP/MIME_types
  - MDN Web Docs — «¿Cómo funciona la Web?» — https://developer.mozilla.org/es/docs/Learn/Getting_started_with_the_web/How_the_Web_works
  - MDN Web Docs — «HTML» — https://developer.mozilla.org/es/docs/Web/HTML
  - MDN Web Docs — «CSS» — https://developer.mozilla.org/es/docs/Web/CSS
  - MDN Web Docs — «JavaScript» — https://developer.mozilla.org/es/docs/Web/JavaScript
  - Documentación de GitHub — «¿Qué es GitHub Pages?» — https://docs.github.com/es/pages/getting-started-with-github-pages/what-is-github-pages
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Specialized Platform Development — https://csed.acm.org/specialized-platform-development/
limites:
  - No se estudian aplicaciones con backend, sesiones, bases de datos remotas, autenticación ni frameworks de JavaScript.
  - La accesibilidad web se presenta como principio y se profundiza en el Nivel 4; aquí solo se aplican bases como idioma, estructura y texto alternativo.
  - La publicación se explica con hosting estático (como GitHub Pages) sin ejecutar despliegues reales ni pedir credenciales.
  - Las cabeceras exactas que muestra `http.server` cambian entre versiones de Python y sistemas; el ejemplo se centra en el código de estado y el tipo de contenido.
---

## Objetivo de aprendizaje

Al terminar podrás leer una petición y una respuesta HTTP, distinguir métodos y familias de códigos de estado, explicar qué es un tipo MIME, crear un sitio estático mínimo con HTML, CSS y JavaScript, servirlo en `127.0.0.1` y comprobarlo con `curl`, y enumerar qué revisar antes de publicarlo sin filtrar información.

## Qué es HTTP

**HTTP** (HyperText Transfer Protocol) es un protocolo de texto (aunque puede transportar binarios) donde un cliente envía una **petición** y un servidor devuelve una **respuesta**. Se ejecuta normalmente sobre TCP (HTTP/1.1 y HTTP/2) o sobre QUIC (HTTP/3); en un navegador casi siempre va dentro de TLS, es decir, HTTPS.

Una petición cruda se ve así:

```http
GET /index.html HTTP/1.1
Host: ejemplo.invalid
User-Agent: navegador-demo/1.0
Accept: text/html
```

La primera línea contiene el **método**, la **ruta del recurso** y la versión del protocolo. Después vienen los **encabezados**, que describen al cliente, el formato aceptado u otras preferencias. Una respuesta se parece a esto:

```http
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
Content-Length: 172
Cache-Control: no-cache

<!doctype html>
<html lang="es">...</html>
```

La primera línea tiene la versión, el **código de estado** y una frase descriptiva; los encabezados describen el contenido y la línea en blanco separa encabezados y cuerpo.

### Métodos

Los métodos indican la acción deseada:

| Método | Uso habitual | Seguridad e idempotencia |
|---|---|---|
| `GET` | Leer un recurso | Seguro y idempotente: no debería cambiar el estado |
| `POST` | Crear un recurso o enviar datos | No seguro ni necesariamente idempotente |
| `PUT` | Reemplazar un recurso existente | Idempotente, pero no seguro |
| `PATCH` | Modificar parcialmente | Depende del diseño |
| `DELETE` | Eliminar un recurso | Idempotente, no seguro |

**Idempotente** significa que repetir la misma solicitud tiene el mismo efecto final que hacerla una vez. Un `GET` repetido no debería crear pedidos duplicados; un `POST` repetido sí podría hacerlo.

### Códigos de estado

Los códigos se agrupan por su primer dígito:

- **1xx:** información provisional.
- **2xx:** éxito (`200 OK`, `201 Created`, `204 No Content`).
- **3xx:** redirección o recurso movido (`301 Moved Permanently`, `304 Not Modified`).
- **4xx:** error del cliente (`400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `405 Method Not Allowed`, `409 Conflict`, `413 Payload Too Large`, `415 Unsupported Media Type`).
- **5xx:** error del servidor (`500 Internal Server Error`, `503 Service Unavailable`).

Una regla útil: un `404` dice que el recurso no se encontró; un `500` dice que el servidor falló procesando una petición que sí llegó. No los confundas al diseñar pruebas ni al reportar errores.

### Tipos MIME y URL

El encabezado `Content-Type` usa un **tipo MIME** para que el navegador sepa cómo interpretar el cuerpo: `text/html`, `text/css`, `application/javascript`, `application/json`, `image/png`, `image/svg+xml`, etc. Si sirves un archivo con extensión o tipo incorrecto, el navegador puede descargarlo como texto en lugar de ejecutarlo o mostrar el estilo.

Una **URL** se compone de esquema (`https`), host (`ejemplo.org`), puerto opcional, ruta (`/docs/index.html`), consulta (`?v=2`) y fragmento (`#seccion`). El fragmento se procesa en el navegador y no se envía al servidor. La ruta distingue mayúsculas de minúsculas en la mayoría de servidores Linux: `Index.html` y `index.html` son recursos distintos.

## Sitio estático

Un sitio **estático** es un conjunto de archivos que el servidor entrega tal cual: HTML, CSS, JavaScript, imágenes, fuentes y documentos. No hay una aplicación en el servidor que consulte una base de datos o genere respuestas por petición. Sirve para portafolios, documentación, blogs sin comentarios, catálogos y páginas de proyectos; cuando necesitas guardar datos de usuarios o autenticación real, hace falta un backend o un servicio externo.

Los tres lenguajes del navegador tienen papeles distintos:

- **HTML** define la estructura y el significado del contenido: encabezados, párrafos, enlaces, listas, formularios, imágenes con texto alternativo.
- **CSS** define la presentación: colores, tipografía, espaciado, diseño adaptable a pantallas.
- **JavaScript** añade comportamiento en el navegador: validación visual, filtros, animaciones, interacción; puede ser opcional si el sitio funciona sin él (mejora progresiva).

Un archivo mínimo `sitio/index.html` puede ser:

```html
<!doctype html>
<html lang="es">
<meta charset="utf-8">
<title>Hola web estática</title>
<h1>Hola, web estática.</h1>
<p>Este archivo se sirve tal cual, sin backend.</p>
```

Fíjate en `lang="es"` (idioma para lectores de pantalla y buscadores) y en `meta charset="utf-8"` (codificación para que los acentos se vean bien). En un sitio real, `<!doctype html>`, `<html>`, `<head>` y `<body>` se ordenan siguiendo la estructura HTML completa; los validadores ayudan a detectar etiquetas mal cerradas.

### Servir el sitio en local

Desde la carpeta que contiene `sitio/`, ejecuta en una terminal de tu VM:

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory sitio
```

Abre otra terminal y pide la página con `curl`:

```sh
curl -i http://127.0.0.1:8765/
```

Una salida típica de Python 3.14 es:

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

Los encabezados `Server`, `Date` y `Last-Modified` cambian; lo que quieres comprobar es `200 OK`, `Content-type: text/html` y el contenido. Si pides una ruta inexistente:

```sh
curl -sS -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8765/no-existe
```

devuelve `404`. Para comprobar solo código y tipo de contenido de la portada:

```sh
curl -sS -o /dev/null -w '%{http_code} %{content_type}\n' http://127.0.0.1:8765/
```

devuelve `200 text/html`. Recuerda `--bind 127.0.0.1` para que el servidor de prueba no quede expuesto a la red local. Cuando termines, detén el servidor con `Ctrl+C` en su terminal.

## Publicar de forma segura

Un hosting estático como GitHub Pages publica una carpeta o un repositorio y sirve los archivos por HTTPS. Antes de publicar, revisa:

1. **Enlaces relativos:** usa rutas como `assets/logo.svg` o `../index.html` en lugar de rutas que empiecen en `/` si el sitio vivirá en un subdirectorio. Una ruta absoluta `/css/estilos.css` apunta a la raíz del dominio y puede romperse si el proyecto se sirve bajo un prefijo.
2. **Sin secretos en el cliente:** todo lo que llega al navegador (HTML, CSS, JavaScript, JSON, comentarios, archivos del repositorio) es visible para cualquiera. Nunca pongas tokens, contraseñas, direcciones privadas ni claves de API en el frontend.
3. **Pruebas locales:** comprueba que la portada, los enlaces internos, las imágenes y la página 404 funcionan antes de subir. El caso [Academia sin backend](academy-sin-backend.html) documenta cómo se sostiene un sitio estático completo sin cuentas ni base de datos.
4. **Contenido y licencias:** verifica que tienes derecho a usar imágenes, fuentes y textos; incluye avisos de licencia cuando correspondan y no publiques datos personales de terceros.
5. **HTTPS y cabeceras:** el hosting debe servir HTTPS para evitar que otros lean o modifiquen el tráfico. Si configuras encabezados como `Content-Security-Policy`, puedes reducir el impacto de scripts ajenos; no es obligatorio para un sitio pequeño, pero conviene conocerlos.
6. **Cookies y rastreo:** un sitio estático puede usar JavaScript para almacenar datos en el navegador (`localStorage`) o cookies, pero esas decisiones deben ser transparentes y mínimas. No prometas privacidad si incluyes rastreadores de terceros.

HTTP/HTTPS protege el canal, no la lógica del cliente: si una regla de negocio está solo en JavaScript, el visitante puede saltarla. Los formularios que envían datos a un servicio de terceros también deben revisarse para no filtrar información.

## Errores frecuentes

- **Confundir un `404` con un `500`.** El primero suele ser una ruta mal escrita; el segundo un fallo del servidor al procesar una petición válida.
- **Usar rutas absolutas desde la raíz del dominio.** Funcionan en un dominio propio, pero rompen enlaces cuando el sitio se publica en un subdirectorio; usa rutas relativas o configura una base correcta.
- **Dejar un servidor de prueba escuchando en `0.0.0.0`.** `python3 -m http.server` sin `--bind` puede escuchar en todas las interfaces; limita a `127.0.0.1` mientras practicas.
- **Poner credenciales en JavaScript o en un archivo `.env` servido como estático.** Todo lo que se sirve es público; retira los secretos y rota los que hayas expuesto.
- **Depender de una ruta con mayúsculas distintas.** En Linux `Logo.png` y `logo.png` no son lo mismo; un enlace roto puede pasar inadvertido en tu máquina si el sistema no distingue mayúsculas.
- **Olvidar el tipo de contenido correcto.** Un CSS servido como `text/plain` no aplica estilos; revisa la extensión y el encabezado `Content-Type`.
- **Cachear sin control.** Un navegador o proxy puede guardar una versión vieja; para archivos estáticos se usan nombres con versión o hashes y cabeceras de caché adecuadas.
- **Pensar que el código del cliente es invisible.** Cualquiera puede ver el código fuente, los archivos estáticos y las peticiones de red que hace la página.

## Cómo comprobar lo aprendido

1. Ejecuta el sitio mínimo en `127.0.0.1:8765` y pide `/` con `curl -i`. Observa al menos la línea de estado, `Content-type` y `Content-Length`; después pide `/no-existe` y comprueba el código `404`.
2. Clasifica los siguientes códigos: `200`, `201`, `301`, `404`, `405`, `500`. ¿Cuál indica que el método no está permitido en la ruta? Respuesta esperada: `405`.
3. Agrega un enlace a `acerca.html` en `index.html`, crea la página y comprueba que los enlaces relativos funcionan aunque el sitio se sirva desde una subruta. Si usas GitHub Pages, ensaya la estructura en una carpeta dentro de otro subdirectorio para detectar rutas absolutas.
4. Explica por qué un sitio estático no puede guardar de forma segura una clave de API. Respuesta esperada: todo el código y los archivos que recibe el navegador son visibles para el usuario y cualquiera puede extraerla; además no puedes impedir que llame a la API directamente.
5. ¿Qué significa que `GET` sea idempotente y por qué importa que un clic «no» cree dos compras? Respuesta esperada: repetir un `GET` no debe cambiar el estado; las operaciones que crean recursos necesitan `POST` o claves de idempotencia para evitar duplicados.
6. ¿Qué dos encabezados revisarías si acentos se ven mal o el CSS no se aplica? Respuesta esperada: `Content-Type` con `charset=utf-8` para HTML y `text/css` para la hoja de estilos.

Practica enviar y recibir peticiones HTTP en [Práctica — red local](practica-red-local.html) y construye un servicio local con endpoints en [Práctica — servicio local](practica-servicio-local.html). La protección del sitio la completarás con [Seguridad en sistemas](seguridad-en-sistemas.html).

## Preguntas para seguir explorando

- ¿Qué cambia entre HTTP/1.1, HTTP/2 y HTTP/3 en la forma de transportar varias peticiones?
- ¿Para qué sirve una cabecera `Cache-Control` y cómo afecta a que los usuarios vean una versión nueva de un sitio?
- ¿Cuándo conviene generar HTML estático con una herramienta de plantillas y cuándo escribir a mano?
- ¿Qué riesgos tiene cargar JavaScript desde un dominio de terceros dentro de una página propia?
