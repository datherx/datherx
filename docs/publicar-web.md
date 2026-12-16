# Publicar la web y aparecer en Google

La web vive en GitHub Pages: cada push que toque `web/**` la publica sola.
No hace falta servidor ni pagar nada.

## Lo que ya está puesto en el sitio

- `robots.txt` abierto a todos los buscadores y apuntando al `sitemap.xml`.
- `sitemap.xml` con la página principal y fecha de última edición (actualizarla
  cada vez que se publique algo importante).
- Título y descripción en español, `lang="es-MX"`, enlace canónico.
- Datos estructurados `SoftwareApplication` y `FAQPage` (Google puede mostrar
  precio, versión y preguntas directamente en el resultado).
- Tarjetas para compartir en WhatsApp/Telegram/X (`og:*`) y en X (`twitter:*`).
- Descarga directa de la ISO, torrent y SHA-256 visibles.

## Pasos que sólo puede hacer el dueño (una vez)

1. Entrar a <https://search.google.com/search-console> con la cuenta de Google.
2. **Agregar propiedad** → *Prefijo de URL* →
   `https://datherx.github.io/datherx/`.
3. Verificar con **Etiqueta HTML**: Google da una línea como
   `<meta name="google-site-verification" content="ABCD...">`.
   Esa línea va en el `<head>` de `web/index.html`, se hace push y se le da
   *Verificar* en Search Console.
4. En **Sitemaps**, escribir `sitemap.xml` y enviarlo.
5. En **Inspección de URL**, pegar la dirección del sitio y pedir
   **Solicitar indexación**.

Google tarda entre unos días y algunas semanas. No hay forma de acelerarlo
pagando (ni conviene); lo que sí ayuda es que otras páginas enlacen al sitio
(por ejemplo, la ficha de Archive.org y el README de GitHub ya lo hacen).

## Bing y otros

- <https://www.bing.com/webmasters> permite importar la propiedad desde Google
  Search Console sin volver a verificar.
- DuckDuckGo y Yahoo usan sobre todo Bing.

## Cada vez que se publique una versión

1. Actualizar `web/index.html` (SHA-256, tamaño, fecha y ficha de versión).
2. Actualizar `web/SHA256SUMS-<versión>.txt`.
3. Actualizar la fecha en `web/sitemap.xml`.
4. Push a `web/**` y, si se quiere, pedir indexación de nuevo en Search Console
   (basta con la portada).
