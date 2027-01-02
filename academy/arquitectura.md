# Arquitectura de DatherX Academia

Arquitectura real, modelo de datos, pipeline, seguridad, pruebas y limitaciones conocidas

Documento de mantenimiento. Describe lo que existe y lo que falta; no es una promesa de funciones futuras.

## 1. Alcance y principios

DatherX Academia es un sistema estático de conocimiento, aprendizaje e investigación publicado en <https://datherx.github.io/datherx/academia/> dentro del sitio de DatherX en GitHub Pages. Esta arquitectura sigue la especificación de diseño interna `academy/vision.md` (56 secciones, ya no publicada como página del sitio) con una regla práctica: **primero se implementa y se prueba lo que funciona sin backend, sin cuentas y sin IA obligatoria**.

Principios aplicados:

- **Algorithm-first, AI-optional.** El núcleo usa reglas, orden topológico, metadatos y búsqueda local. No hay modelos de IA en la ruta de ejecución.
- **Estático primero.** El contenido se lee como HTML generado. JavaScript solo añade filtros, cuadernos locales y exportación.
- **Sin backend ni rastreo.** No hay servidor propio, base de datos, cookies, analítica ni cuentas.
- **Contenido versionado.** La fuente es Markdown con metadatos; el HTML y los JSON derivados se regeneran.
- **Trazabilidad.** Cada artículo enlaza a su archivo fuente y a su historial en Git; cada `caso` declara proyecto, versión y commit verificado.
- **No modificar DatherX automáticamente.** Academia lee y documenta experiencias autorizadas; no escribe código, configuración ni releases de DatherX OS.

## 2. Inventario del repositorio

| Ruta | Responsabilidad |
|---|---|
| `academy/fichas/**/*.md` | Fuente de los artículos: contenido, metadatos, relaciones, fuentes y límites. |
| `academy/vision.md` | Especificación maestra de diseño; documento interno, no publicado como página del sitio desde 2026-12-23. |
| `academy/historial/vision-2026-12-13.md` | Visión anterior de 27 secciones, conservada como historial. |
| `academy/arquitectura.md` | Este documento; mantenimiento interno, sin página pública desde el 2027-01-01. |
| `academy/diseno/informatica.md` y `academy/diseno/auditoria-cs2023.md` | Documentos internos de diseño y auditoría de la disciplina piloto de Informática; no se renderizan en el sitio. |
| `academy/diseno/reorganizacion.md` | Auditoría de duplicados y plan por fases de la navegación D-013; documento interno. |
| `academy/esquema.md` | Campos obligatorios, tipos de relación y reglas de seguridad. |
| `academy/plantilla.md` | Plantilla para crear un artículo nuevo. |
| `tools/genera-academy.py` | Valida fichas y documentos; genera HTML, datos derivados y sitemap. Solo biblioteca estándar de Python. |
| `tools/valida-web.py` | Valida enlaces internos, anclas, sitemap, canonical, descripciones, JSON-LD y FAQ del sitio. |
| `tools/sincroniza-academy-iso.py` | Copia `web/academia` (como `academy/` y alias `academia`), `web/assets`, `web/index.html` y sumas al staging de la ISO. No versiona la copia. |
| `web/academia/` | Salida generada y recursos estáticos (`academy.css`, `academy.js`), incluida la 404 propia (`404.html`). |
| `web/academy/` | Redirecciones HTML `noindex` de la ruta antigua `/datherx/academy/` a `/datherx/academia/` (conservan ruta, consulta y ancla con JavaScript). No incluye `arquitectura.html` ni `404.html`. |
| `web/404.html` | 404 nativa del sitio (`datherx/datherx`): conserva la de DatherX OS y delega por prefijo `/datherx/academia` y `/datherx/academy` a la 404 propia de Academia mediante `fetch` y reemplazo del DOM, sin cambiar la URL ni el estado HTTP 404. |
| `web/sitemap.xml` | Sitemap del sitio; incluye la portada, Academia y todos los artículos. |
| `.github/workflows/pages.yml` | Ejecuta validaciones y publica `web/` en GitHub Pages al hacer push a `main`. |
| `.github/workflows/academy-check.yml` | Vuelve a validar Academia en pushes y pull requests. |

Inventario de funciones de la interfaz:

- Páginas fijas: portada (`index.html`), `aprender.html`, `investigar.html`, `practicas.html`, `laboratorios.html`, `mi-aprendizaje.html` y `cambios.html`; una página por artículo (193) y una página por disciplina (`disc-<slug>.html`, 15) con sus fichas agrupadas por tipo. La portada integra un buscador local por texto y disciplina sobre las 193 fichas y las 15 tarjetas de disciplina. En total, 220 páginas HTML públicas en `web/academia/`.
- Stubs de redirección (`noindex, follow`, canonical al destino, enlace visible y fuera del sitemap) para las URLs retiradas por D-013: `explorar.html` → `index.html`, `wiki.html` → `index.html` (con salto a `investigar.html#mesa-investigacion` si trae hash), `genealogia.html` → `aprender.html`, `conexiones.html` → `index.html` y `linea-temporal.html` → `cambios.html`.
- Datos derivados: `catalogo.json`, `grafo.json`, `rutas.json`, `experiencias.json`, `indice.json`, `indice-busqueda.json` e `indice-wiki.json` (JSON compacto; los tres últimos se cargan bajo demanda desde el mismo sitio).
- Redirecciones de la ruta antigua: 220 páginas `noindex, follow` en `web/academy/` con canonical al destino nuevo, meta refresh, enlace visible y JavaScript que conserva consulta y ancla. Los cinco stubs retirados por D-013 también tienen su redirección desde la ruta vieja; `arquitectura.html` no tiene redirección y devuelve 404.
- **404 propia:** `web/academia/404.html` (`noindex`, sin canonical ni scripts) con identidad de Academia y rutas absolutas; se sirve directo con HTTP 200 y, en rutas inexistentes bajo `/datherx/academia*` o `/datherx/academy*`, `web/404.html` la inyecta tras el `fetch` conservando URL, consulta, ancla y estado 404. Sin JavaScript se muestra la 404 de DatherX OS. La 404 de Academia no se redirige desde la ruta antigua.
- **Inicio** (`index.html`): buscador único por texto y disciplina sobre `indice-busqueda.json` con carga diferida (`#indice-busqueda` es el marcador con `data-src`), tarjetas de disciplina, ciclo de aprendizaje, tarjeta de Laboratorios · DatherX Códice (ya publicado) y principios breves. La búsqueda en el índice no equivale a verificación.
- **Investigar** (`investigar.html`): proceso de 10 pasos, búsqueda de tema en el índice local reducido (`indice-wiki.json`, carga diferida; `#indice-wiki` es el marcador con `data-src`), mesa de trabajo única con un solo editor de investigación (validación de estados, fuentes y datos sensibles), notas libres, borradores de artículo con vista previa Markdown, descarga `.md` y contrato opcional de IA. Los enlaces de búsqueda externa solo se abren por clic del usuario.
- **Prácticas** (`practicas.html`): catálogo de las 61 prácticas, cuaderno local de prácticas y reglas de seguridad.
- **Laboratorios** (`laboratorios.html`): portada de **DatherX Códice** ya publicado, sexta entrada del menú desde el 2026-12-28; enlaza a <https://datherx.github.io/codice/>, describe los 16 ejercicios de Informática Nivel 1, el sandbox y la clave local `datherx_codice_v1`. Academia no carga código de Códice ni viceversa.
- **Mi aprendizaje** (`mi-aprendizaje.html`): única mochila local y único punto de respaldo general (exportar, importar y borrar) en versión 2, compatible con respaldos v1; incluye, si existe y es válido, el avance de Códice (`datherx_codice_v1`).
- Cuadernos locales en `localStorage` para progreso por artículo, investigaciones (`datherx_academy_investigaciones_v1`), prácticas (`datherx_academy_laboratorios_v1`), rutas (`datherx_academy_rutas_v1`), notas libres (`datherx_academia_wiki_notas_v1`) y borradores de artículo (`datherx_academia_wiki_borradores_v1`). Las investigaciones creadas desde la mesa conservan `origen: 'wiki'` por compatibilidad.

## 3. Arquitectura por capas

```
Contenido fuente (Markdown + frontmatter)
        │
        ▼
Validación (genera-academy.py)
  metadatos · enlaces · relaciones · commits · seguridad · ciclos · IDs
        │
        ▼
Generación estática
  HTML por artículo y página fija
  catalogo.json · grafo.json · rutas.json · experiencias.json · indice.json
  indice-busqueda.json · indice-wiki.json
  sitemap.xml
        │
        ├──► GitHub Pages (web/)
        └──► copia sin conexión para la ISO (tools/sincroniza-academy-iso.py)
        │
        ▼
Interfaz en el navegador
  HTML semántico + CSS
  academia.js (mejora progresiva, sin dependencias externas)
  localStorage (estado individual)
```

La separación es deliberada: el contenido no depende de JavaScript; los datos derivados no se editan a mano; el navegador solo añade funciones sobre HTML ya renderizado.

### Componentes del generador

- `parse_frontmatter` y `validar_ficha`: leen el bloque `---` y comprueban campos, tipos, fechas, relaciones, commits y patrones sensibles.
- `normalizar_relaciones`: unifica `relaciones` tipadas y el campo legado `conexiones` en una lista `{tipo, destino, nota?}`.
- `calcular_requiere`, `detectar_ciclos`, `ruta_hasta`, `construir_rutas`: orientan las relaciones `prerrequisito`, rechazan ciclos y producen rutas topológicas deterministas.
- `render_*`: construyen las páginas sin usar plantillas externas ni dependencias.
- `construir_experiencias`: deriva el catálogo de experiencias y prácticas declaradas.
- `construir_indice`, `construir_indice_portada` y `construir_indice_wiki`: derivan `indice.json` (completo, público), `indice-busqueda.json` (campos de portada, 193 fichas) e `indice-wiki.json` (índice reducido para Investigar). El generador los escribe compactos y el navegador los pide al mismo origen solo cuando se usa el buscador o el constructor de rutas; no hay peticiones externas ni backend.
- `actualizar_sitemap`: conserva las URLs del sitio que no son de Academia y añade las de Academia.

## 4. Modelo de datos

### Article (ficha)

Campos obligatorios definidos en `academy/esquema.md`: `titulo`, `slug`, `tipo`, `disciplina`, `tema`, `nivel`, `estado`, `fecha_revision`, `resumen`, `prerrequisitos`, `fundamentos`, `fuentes`, `limites`.

Campos opcionales relevantes: `id` (identificador estable; si falta se usa `slug`), `relaciones` (lista tipada), `conexiones` (legado), y campos específicos por tipo (`proyecto`, `version`, `commit` para `caso`; `origen`, `destino` para `conexion`).

### Relation

Cada relación tiene `tipo` y `destino` (slug). Tipos válidos: `prerrequisito`, `parte_de`, `deriva_de`, `fundamenta`, `evidencia_de`, `aplicacion_de`, `analogia_con`, `contradice`, `relacionado_con`, `amplia`, `sustituye`, `revisa`. El destino debe existir en el catálogo. Una relación puede incluir una nota breve.

### Entidades derivadas

| Entidad | Dónde vive | Contenido |
|---|---|---|
| Catálogo de artículos | `catalogo.json` | Metadatos, relaciones, prerrequisitos, fundamentos, fuentes, límites y procedencia. |
| Grafo | `grafo.json` | Nodos con conceptos y aristas tipadas con origen/destino. |
| Rutas | `rutas.json` | Objetivos con pasos ordenados y rutas sugeridas por disciplina. |
| Experiencias | `experiencias.json` | Casos y prácticas declarados, con commit, fuente y relaciones. |
| Índice local | `indice.json`, `indice-busqueda.json`, `indice-wiki.json` | `indice.json` conserva todos los campos derivados de las fichas; `indice-busqueda.json` alimenta el buscador de portada y `indice-wiki.json` la búsqueda de temas de Investigar, ambos con carga diferida. |
| Estado personal | `localStorage` | Cuaderno, investigaciones, prácticas, rutas marcadas, notas libres y borradores de artículo. |

El editor único de Investigar guarda en `datherx_academy_investigaciones_v1` (`KEY_INV`) con los campos del método de 10 pasos; conserva `origen: 'wiki'` en las investigaciones de la mesa para no romper datos previos. Los estados de investigación (`descubierto`, `investigado`, `contrastado`, `verificado`, `publicado`) se validan en el cliente: salir de `descubierto` exige fuentes, `contrastado` o superior exige al menos dos fuentes distintas (se rechazan líneas duplicadas y URLs repetidas), y si hay dos o más URLs con el mismo dominio se rechaza la independencia; `verificado` o `publicado` exige conclusiones. Un borrador generado desde una investigación siempre nace en estado `propuesta`, nunca en `verificado`.

Las relaciones viven en las mismas fichas y se exportan en `grafo.json`; las vistas Genealogía, Conexiones y Línea temporal se retiraron en D-013, pero sus datos siguen disponibles en `grafo.json`, `rutas.json` y las páginas de disciplina.

### Estados del conocimiento

`verificado`, `experiencia`, `simulacion` y `propuesta` son independientes del tipo de artículo y de la disciplina. Un estado describe el nivel de confianza, no una jerarquía de valor. Las relaciones `contradice` se conservan como declaraciones explícitas; el generador no resuelve contradicciones por su cuenta.

## 5. Pipeline de generación

1. **Cargar** todas las fichas de `academy/fichas/**/*.md` y parsear su frontmatter.
2. **Validar** campos obligatorios, tipos, fechas, slugs, IDs únicos, enlaces internos, relaciones, commits de casos, ciclos de prerrequisitos y patrones sensibles.
3. **Derivar** catálogo, grafo, rutas, experiencias e índice local.
4. **Renderizar** las páginas fijas y una página por artículo y disciplina.
5. **Generar** las redirecciones de `web/academy/` y el sitemap conservando las URLs existentes del sitio.
6. **Escribir** en `web/academia/` y `web/academy/` o comparar en modo `--check`.
7. **Validar la web** con `tools/valida-web.py`.
8. **Publicar** al integrar en `main`; Pages ejecuta las validaciones antes de desplegar.
9. **Sincronizar ISO** con `tools/sincroniza-academy-iso.py` antes de construir una imagen.

El pipeline es idempotente: ejecutar el generador dos veces con las mismas fuentes produce los mismos archivos. En modo `--check` no escribe y falla si falta regenerar o si hay HTML huérfano.

## 6. Seguridad por diseño

- **Detección de secretos y rutas locales.** `PATRONES_SENSIBLES` rechaza rutas personales, tokens de GitHub, posibles credenciales con nombres de edición o asignaciones de tipo clave y valor y rutas de montaje locales en fichas y documentos; no se guardan literales de credenciales en el código.
- **Enlaces validados y sin ejecución arbitraria.** Las fichas solo pueden enlazar a slugs existentes o a páginas fijas conocidas; el generador y `tools/valida-web.py` aplican una allowlist de esquemas (`http`, `https`, rutas relativas y anclas; `mailto` solo en enlaces y `data:` solo en imágenes) y rechazan `javascript:`, `vbscript:`, `file:` y variantes. Los enlaces externos se abren con `rel="noopener noreferrer"`.
- **Contenido externo no confiable.** Las fuentes se citan como texto; el generador no ejecuta instrucciones ni código de fuentes externas. Las fichas no pueden modificar políticas de seguridad.
- **Sin ejecución arbitraria.** Los laboratorios son prácticas de bajo riesgo; las que implican código se hacen en VM o contenedor aislado. Academia no expone un ejecutor de código.
- **Aislamiento de datos personales.** El cuaderno, las investigaciones, las prácticas, las rutas, las notas libres, los borradores de artículo y, en su propia clave `datherx_codice_v1`, el avance de Códice viven en `localStorage`; no se envían al sitio ni se publican. La exportación es manual y la mesa de trabajo no publica nada por sí sola. La importación de respaldo valida versión (1 o 2), tamaño máximo (2 MiB), tipos, campos permitidos, fechas y slugs, y escribe de forma transaccional con rollback si falla. La sección opcional `codice` se valida estructuralmente (esquema `datherx_codice_v1`, versión 1, `preferencias.reducirMovimiento`, ejercicios con `estado`/`respuesta`/`pistas`, ≤200 entradas y ≤100 KB) y se escribe tal cual en `datherx_codice_v1`; «Borrar todo» también la elimina.
- **IA opcional e intercambiable.** El núcleo no incluye proveedor ni hace peticiones a servicios de IA. Investigar expone un contrato (`window.DatherxAcademia.registrarProveedorIA`) para que un módulo externo se registre; el botón solo se envía si se marca la casilla de consentimiento y la petición contiene únicamente pregunta, campo, fundamentos, fuentes, conclusiones y preguntas abiertas, filtrados con `PATRONES_SENSIBLES`. La respuesta solo puede rellenar campos de borrador en estado `propuesta`. Un proveedor nunca es aprobador de sus propias afirmaciones ni se guardan claves en el repositorio.
- **Cabeceras HTTP y proveedor real.** `web/_headers` tiene sintaxis de Cloudflare Pages y una CSP compatible con los scripts y estilos inline actuales, pero GitHub Pages ignora ese archivo: en producción (GitHub Pages) no se envían CSP, `X-Content-Type-Options`, `Referrer-Policy` ni `Permissions-Policy`. No se debe declarar el sitio con esas cabeceras activas mientras siga en GitHub Pages.
- **Separación DatherX/Academia.** Academia consume el historial y la documentación; no escribe en `distro/`, releases, configuración de producción ni infraestructura.
- **Reversibilidad.** Todo cambio de contenido queda en Git y puede revertirse. Los datos derivados se regeneran; no hay estado oculto.

## 7. Pruebas y validaciones

| Comando | Qué comprueba |
|---|---|
| `python3 tools/genera-academy.py --check` | Fichas, metadatos, fechas reales, relaciones, ciclos, IDs, seguridad, páginas fijas, JSON derivados, sitemap y HTML sincronizado. |
| `python3 tools/valida-web.py` | Enlaces internos, anclas, esquemas de URL permitidos, sitemap, canonical, descripciones, JSON-LD y FAQ del sitio. |
| `tidy -qe web/academia/*.html web/academy/*.html` | Errores de marcado HTML. |
| `node --check web/academia/academy.js` | Sintaxis del JavaScript. |
| `python3 tools/sincroniza-academy-iso.py --check` | Staging de Academia para la ISO sincronizado (no se ejecuta mientras el staging de la ISO 0.4.0 permanezca congelado). |

Pruebas funcionales que se hacen a mano después de cada entrega:

- Abrir la portada, `aprender.html`, `investigar.html`, `practicas.html`, `laboratorios.html`, `cambios.html`, `mi-aprendizaje.html`, los cinco stubs retirados y algunas redirecciones desde `/datherx/academy/` con consulta y ancla.
- Probar el buscador de portada por texto y disciplina; elegir un objetivo en Aprender; guardar una investigación y una práctica; exportar e importar en Mi aprendizaje.
- En Investigar: crear y editar una nota libre, usarla en un borrador, comprobar la vista previa Markdown, guardar y editar el borrador, y ver el conteo y la lista en Mi aprendizaje.
- En Investigar: buscar un tema sin resultados en el índice local, crear una investigación, comprobar que se rechazan estados sin fuentes suficientes y datos sensibles, guardarla y convertirla en borrador en estado `propuesta`.
- Revisar que el sitio siga siendo legible con JavaScript desactivado.
- Comprobar enlace de «Cómo usar Academia» y navegación desde la portada.

Pruebas de humo automatizadas con Firefox headless (2027-01-01, sobre `http://127.0.0.1`): **27 de 27 comprobaciones correctas** con 223 páginas (las 220 públicas de `web/academia/`, la 404 propia, la portada y la 404 del sitio), 0 errores de consola y 0 peticiones HTTP inesperadas; incluye la 404 propia en rutas directas, anidadas y de la ruta antigua, con HTTP 404, URL/consulta/ancla intactas, 200 para `404.html` directo y la 404 de OS intacta; incluye redirecciones de la ruta antigua con ruta, consulta y ancla; incluyen la portada con 193 fichas y 61 prácticas, las páginas de disciplina actualizadas (8 en cada materia no informática, 11 en Matemáticas y 78 en Informática) y el buscador sobre el catálogo nuevo; incluyen menú de seis entradas, Laboratorios enlazando a Códice, 320 px sin desbordes, contraste WCAG AA, respaldo v1/v2 con `codice` válido, rechazo de estados inválidos de Códice, rollback de siete claves, exportación con Códice y omisión de estados inválidos. Antes, el 2026-12-17: **47 de 47 comprobaciones correctas** en filtros y orden de la Wiki, creación/edición de notas y borradores, generación de Markdown con frontmatter y validación de relaciones, marcas locales en Explorar, constructor de rutas con casillas de conocidos, alta y edición/cancelación en Investigar y Laboratorios, estadísticas y lista de la Wiki en Mi aprendizaje, y carga sin errores de las vistas nuevas. La misma fecha, **52 de 52** en el flujo nuevo: búsqueda en el índice local con y sin resultados, botón «Investigar este tema» desde el filtro vacío, creación de investigación, validación de estados/fuentes/conclusiones y bloqueo de datos sensibles, guardado compartido con Investigar, pegado desde portapapeles simulado, conversión a borrador `propuesta` sin contenido inventado, enlaces externos solo por clic, proveedor de IA falso con filtrado previo y estado forzado a `propuesta`, y compatibilidad de Investigar con los campos nuevos.

Escenarios de la especificación (sección 50):

| Escenario | Estado | Evidencia |
|---|---|---|
| A. Comenzar desde cero | Parcial | Rutas topológicas y raíces calculadas. No hay evaluación inicial de conocimientos. |
| B. Aprendizaje interdisciplinario | Parcial | Conexiones y analogías con límites declarados. La transferencia automática desde experiencias no existe todavía. |
| C. Tema no documentado | Parcial | Búsqueda en el índice local y flujo guiado tema → investigación → borrador `propuesta`, con validación de estados, fuentes y datos sensibles, portapapeles y enlaces externos solo por clic. No busca ni contrasta fuentes automáticamente. |
| D. Conocimiento contradictorio | Parcial | Tipo de relación `contradice` y estados; no hay flujo de resolución. |
| E. Nueva experiencia de DatherX | Parcial | `experiencias.json` derivado de casos con commit verificado; no hay captura incremental automática. |
| F. Ausencia de IA | Cumplido | No hay dependencia de IA en el núcleo. |
| G. Error de automatización | Parcial | Validaciones y modo `--check`; no hay cola de trabajos persistente. |

## 8. Etapas de construcción

| Etapa | Estado | Qué hay | Qué falta |
|---|---|---|---|
| 1. Consolidación | Cumplida | Fichas migradas a artículos, IDs estables, búsqueda, navegación, página por artículo, validaciones. | Revisión de estilo y ampliación de contenido. |
| 2. Modelo de conocimiento | Cumplida en lo esencial | Grafo, relaciones tipadas y datos derivados; las vistas Genealogía, Conexiones y Línea temporal se retiraron en D-013 y sus datos siguen en `grafo.json` y `cambios.html`. | Visualizaciones más ricas y filtros del grafo. |
| 3. Guía adaptativa | Parcial | Rutas por prerrequisitos, selector de objetivo, marcas de «ya lo sé», cuaderno personal. | Evaluación de comprensión, adaptación según ejercicios y detección de lagunas. |
| 4. Transferencia de experiencias | Parcial | Catálogo de casos y prácticas, conexiones interdisciplinarias, ejemplos por plantilla. | Captura incremental desde repositorios y generación algorítmica de ejemplos. |
| 5. Investigación y automatización | Inicial | Registro local de investigaciones, estados y fuentes; mesa única en Investigar con índice local, portapapeles, enlaces de búsqueda externa, conversión a borrador `propuesta` y contrato opcional de IA con filtrado de datos sensibles; validaciones reproducibles. | Ingesta automática de fuentes, proveedor de IA real, contraste de fuentes y revisión por PR automatizada. |
| 6. Consolidación | Parcial | Pruebas automáticas, documentación, accesibilidad básica y respaldo local. | Pruebas con personas reales, auditoría de accesibilidad y rendimiento a mayor escala. |

## 9. Limitaciones conocidas

- **No hay búsqueda externa automática.** Investigar ofrece enlaces a búsquedas externas que solo se abren por clic del usuario y ayuda a ordenar una investigación hecha por la persona. Academia no consulta internet ni valida fuentes por sí solo.
- **No hay proveedor de IA incluido.** Investigar implementa un contrato opcional e intercambiable (`window.DatherxAcademia.registrarProveedorIA`) para que un módulo externo proponga borradores; sin proveedor registrado el botón está oculto y la mesa funciona completa. Cualquier propuesta queda en estado `propuesta`, se filtra antes de enviar, exige consentimiento explícito y nunca se considera verificada.
- **Cabeceras de seguridad no activas en GitHub Pages.** `web/_headers` no lo lee GitHub Pages y no se puede configurar CSP ni cabeceras equivalentes en ese proveedor; la verificación en vivo mostró ausencia de CSP, `X-Content-Type-Options`, `Referrer-Policy` y `Permissions-Policy`. Mover el sitio a Cloudflare Pages (o a un proxy que aplique cabeceras) sería necesario para activarlas.
- **No hay evaluación de comprensión.** El progreso es una marca personal (`consultado`, `explicado`, `ejercitado`, `verificado`), no una medición automática.
- **No hay captura incremental desde DatherX.** Las experiencias son fichas `caso` con commit verificado; el pipeline no lee commits nuevos por sí solo.
- **No hay backend ni sincronización.** El estado personal vive en un navegador. Exportar/importar es manual.
- **Búsqueda local limitada.** El buscador de portada y la búsqueda de tema en Investigar recorren `indice-busqueda.json` e `indice-wiki.json` (derivados de `indice.json`) por coincidencia de subcadena normalizada; no hay índice invertido ni búsqueda difusa. Buscar no incluye notas locales ni consulta internet.
- **Mesa de trabajo de Investigar local.** Las notas, las investigaciones, los borradores y las propuestas de IA viven solo en el navegador; el borrador se copia o descarga como `.md`, pero no se valida ni se publica desde la página (el paso siguiente es `genera-academy.py --check` y un cambio por Git). Convertir una investigación en borrador no inventa contenido: deja el cuerpo vacío para completarlo con la plantilla.
- **Contenido pequeño.** El catálogo es todavía una muestra; no cubre todas las disciplinas ni reemplaza fuentes especializadas.
- **Disciplinas de alto riesgo.** Medicina, química, ingeniería, derecho o seguridad requieren fuentes profesionales y supervisión. Academia solo ofrece educación general y límites explícitos.
- **Accesibilidad y rendimiento.** Hay navegación por teclado, contraste y alternativas textuales básicas; falta auditoría formal con lectores de pantalla y pruebas en dispositivos de gama baja.
- **ISO 0.4.x.** La copia sin conexión se integra en la ISO actual basada en Debian y su staging quedó con la versión anterior a la reorganización D-013; no se sincroniza mientras la ISO 0.4.0 siga congelada. El reinicio de DatherX OS sobre LFS es una decisión posterior y no cambia esta arquitectura web.

## 10. Mantenimiento

### Añadir un artículo

1. Copia `academy/plantilla.md` a la carpeta de disciplina correspondiente dentro de `academy/fichas/`.
2. Llena todos los campos obligatorios; declara `relaciones` tipadas con slugs existentes.
3. Ejecuta `python3 tools/genera-academy.py` y revisa los errores.
4. Ejecuta `python3 tools/genera-academy.py --check` y `python3 tools/valida-web.py`.
5. Si hay navegador disponible, prueba la página nueva y los filtros.
6. Haz commit en una rama y abre un pull request; Pages valida antes de publicar.

### Corregir un artículo

1. Edita el Markdown fuente, no el HTML generado.
2. Actualiza `fecha_revision` y, si aplica, fuentes, límites o estado.
3. Si cambias una relación o un prerrequisito, revisa `grafo.json`, `rutas.json`, `aprender.html`, la ficha del destino y los artículos que dependen de él.
4. Regenera, valida y publica.

### Recuperar ante un fallo

- Si el generador falla, corrige el error indicado; no edites los archivos derivados a mano.
- Si una publicación deja un enlace roto, revierte el commit en `main` o corrige la fuente y vuelve a generar.
- Si se pierde el estado local, importa el respaldo JSON exportado antes. Sin respaldo no hay forma de recuperarlo desde el sitio.
- Si una experiencia de DatherX cita un commit inexistente, `--check` falla antes de publicar.

### Añadir una página fija

1. Define el renderizador en `tools/genera-academy.py`.
2. Agrega la ruta a `PAGINAS_FIJAS`, `NAV_PRINCIPAL` y `actualizar_sitemap`.
3. Añade estilos en `academy.css` y, si necesita comportamiento, lógica en `academy.js`.
4. Regenera, valida y prueba con y sin JavaScript.

## 11. Decisiones arquitectónicas registradas

- **D-001. Estático primero.** Se descarta backend para mantener GitHub Pages, coste cero y lectura sin cuentas.
- **D-002. Slugs estables.** El slug es la URL pública; el `id` es el identificador lógico. Cambiar un slug rompe enlaces, así que se evita.
- **D-003. Prerrequisitos explícitos.** Solo se usan relaciones `prerrequisito` declaradas; no se infieren conocimientos ni se usan modelos de lenguaje.
- **D-004. Un solo modelo de conocimiento.** Genealogía, conexiones y línea temporal se derivan de las mismas fichas; no hay bases paralelas.
- **D-005. Estado personal local.** El cuaderno vive en `localStorage` con exportación JSON; no hay cuentas ni sincronización.
- **D-006. Visión anterior archivada.** La especificación de 27 secciones se conserva en `academy/historial/` para no perder trazabilidad.
- **D-007. Academia no toca DatherX OS.** La integración es de lectura y documentación; las propuestas educativas no modifican producción.
- **D-008. Reinicio de DatherX OS fuera de esta capa.** El paso a LFS y el nuevo propósito del sistema operativo se planifican aparte; Academia web sigue siendo el núcleo de conocimiento.
- **D-009. Índice derivado (actualizada el 2026-12-29).** La búsqueda usa datos derivados de las fichas y generados en compilación. Desde la optimización del 2026-12-29 ya no se incrustan en el HTML: `index.html` e `investigar.html` conservan los marcadores `#indice-busqueda` e `#indice-wiki` con `data-src` y `academy.js` pide `indice-busqueda.json` o `indice-wiki.json` al mismo origen (también `rutas.json` para Aprender), con respaldo si el HTML ya trae datos. No hay backend ni peticiones externas; una coincidencia local no es verificación y los enlaces externos solo se generan como botones que el usuario decide abrir.
- **D-010. IA opcional por contrato e intercambiable.** El núcleo no carga ni llama a ninguna IA. Un proveedor externo se registra en tiempo de ejecución, recibe solo los seis campos consentidos de la investigación sanitizada (pregunta, campo, fundamentos, fuentes, conclusiones y preguntas abiertas) tras marcar la casilla de consentimiento y su respuesta se aplica como borrador en estado `propuesta`; no se guardan claves ni se permite que el proveedor valide sus propias afirmaciones.
- **D-011. Investigaciones compartidas entre Wiki e Investigar.** Las investigaciones de la mesa usan una sola clave `datherx_academy_investigaciones_v1` con `origen: 'wiki'`; tras D-013 el editor vive solo en Investigar, pero se conserva el campo para no romper datos previos.
- **D-012. Visión como documento interno.** La página pública `vision.html` y su entrada «Visión (56)» se retiran del sitio el 2026-12-23. El texto fuente `academy/vision.md` se conserva en el repositorio como documento de diseño interno, sin ruta pública ni entrada en el sitemap. Desde el 2027-01-01 tampoco se publica `arquitectura.html`.
- **D-014. Ruta `/datherx/academia/` y documentación técnica interna.** El 2027-01-01 la ruta pública pasa de `/datherx/academy/` a `/datherx/academia/`; cada página nueva tiene una redirección `noindex` en `web/academy/` que conserva ruta, consulta y ancla. Se retira del sitio toda referencia pública a la documentación de arquitectura (`arquitectura.html`, enlaces, renderizador y sitemap), que queda como `academy/arquitectura.md` interno. La materia escolar Arquitectura y sus fichas se conservan. `tools/sincroniza-academy-iso.py` mantiene `web/academy/` como carpeta histórica en la ISO y añade el alias `academia` para los enlaces del index raíz.
- **D-013. Navegación mínima y responsabilidades separadas (decidida el 2026-12-25; ejecución por fases).** La navegación principal se reduce a Inicio, Aprender, Investigar, Prácticas y Mi aprendizaje; Laboratorios se reserva para DatherX Códice y se añade al menú cuando Códice esté publicado. Explorar, Wiki, Genealogía, Conexiones y Línea temporal dejan de ser secciones propias: el catálogo y la búsqueda se integran en la portada y las páginas de disciplina; la mesa de trabajo de Wiki pasa a Investigar con un solo editor de investigación; las relaciones viven en cada ficha y en las rutas de Aprender, con `grafo.json`, `catalogo.json` e `indice.json` como datos públicos; `linea-temporal.html` se sustituye por una página de Cambios curados; el contenido actual de Laboratorios pasa a Prácticas. Las claves de `localStorage` se conservan y el respaldo se unifica en Mi aprendizaje. La auditoría medida, el mapa de URLs y el plan por fases están en `academy/diseno/reorganizacion.md`; las URLs retiradas quedan como stubs de redirección `noindex`. R1 se aplicó en local el 2026-12-25; R2 y R3 se aplicaron y publicaron el 2026-12-26; R4 se aplicó y publicó el 2026-12-28, con la navegación final de seis entradas (Inicio, Aprender, Investigar, Prácticas, Laboratorios y Mi aprendizaje) y Laboratorios enlazando a DatherX Códice publicado.

## 12. Criterios de aceptación

| Criterio de la especificación | Estado | Nota |
|---|---|---|
| Explorar conocimientos y disciplinas | Cumplido | Buscador local y 15 páginas de disciplina en la portada; mesa de Investigar. |
| Comenzar desde cero | Parcial | Raíces y rutas; falta evaluación inicial. |
| Conservar y presentar artículos | Cumplido | Markdown fuente y páginas por artículo. |
| Navegar por el grafo | Cumplido | Relaciones en cada ficha, `grafo.json` y rutas de Aprender (vistas de genealogía y conexiones retiradas en D-013). |
| Representar genealogías | Parcial | Datos de raíces, ramas y cruces en `grafo.json` y `aprender.html`; la vista dedicada se retiró en D-013. |
| Mostrar conexiones entre disciplinas | Cumplido | Conexiones tipadas en fichas, `grafo.json` y páginas de disciplina. |
| Conservar procedencia y referencias | Cumplido | Fuentes, enlace a Markdown e historial de Git. |
| Explorar la evolución temporal | Parcial | `cambios.html` (hitos curados), `fecha_revision` y enlaces a Git por ficha. |
| Ofrecer rutas de aprendizaje | Cumplido | `aprender.html` y `rutas.json`. |
| Identificar prerrequisitos | Cumplido | Cálculo topológico y validación de ciclos. |
| Evaluar comprensión | Pendiente | Solo marcas personales; no hay evaluación automática. |
| Mantener árboles personales | Parcial | Progreso por disciplina en `mi-aprendizaje.html`. |
| Ejemplos adaptativos | Parcial | Plantillas, prácticas y conexiones; sin generación automática. |
| Aprovechar experiencias de DatherX | Parcial | `experiencias.json` con casos y commits. |
| Investigar fuentes externas | Parcial | Flujo tema → investigación → propuesta, índice local y enlaces de búsqueda externa por clic; sin ingesta automática. |
| Distinguir verificado de propuesta | Cumplido | Estados visibles y validados. |
| Conservar historial | Cumplido | Git, fuentes y fechas de revisión. |
| Funcionar sin IA obligatoria | Cumplido | Sin dependencias de IA. |
| Funcionar sin OpenCode | Cumplido | Generador Python estándar y HTML estático. |
| No modificar DatherX automáticamente | Cumplido | Integración de solo lectura. |
| Mantener controles de seguridad | Cumplido | Patrones sensibles, validaciones y separación de datos. |

## 13. Registro de cambios de esta documentación

- **2026-12-17.** Se documenta la arquitectura tras añadir las secciones Explorar, Wiki, Genealogía, Línea temporal, Aprender, Investigar, Laboratorios y Mi aprendizaje, los datos derivados `rutas.json` y `experiencias.json`, la validación de ciclos e IDs duplicados y el cuaderno local ampliado a investigaciones y laboratorios.
- **2026-12-17.** Se añade el flujo guiado de tema no documentado en la Wiki (índice local `indice.json` embebido, investigación con los pasos del método y estados validados, portapapeles, enlaces de búsqueda externa solo por clic, conversión a borrador `propuesta` e integración con Investigar mediante `KEY_INV`), el contrato opcional de IA con filtrado previo de datos sensibles y estado forzado a `propuesta`, y la ampliación de campos de Investigar. Validado con 23 fichas, 37 páginas, 2295 enlaces internos, 0 errores de `tidy`, 52/52 pruebas de humo en Firefox headless y staging de la ISO sincronizado (59 archivos, 1613 KB).
- **2026-12-22 (local, sin publicar).** Se escribe el Bloque A del piloto de Informática: 1 ficha mapa (`informatica-mapa`, estado `propuesta`), 8 fichas de disciplina del Nivel 1, 2 prácticas y 1 proyecto integrador (`proyecto-nivel-1`), con diseño en `academy/diseno/informatica.md`. Las 5 fichas previas de Informática se conservan como casos y conexión. Validado con 35 fichas, 49 páginas, 3765 enlaces internos, 0 errores de `tidy`, 22/22 pruebas de navegador y código de ejemplo probado en entorno temporal; sin push ni publicación. El Bloque A se commiteó después en local (`138a5d2`); los niveles 2 a 4 seguían en diseño en ese momento.
- **2026-12-22 (local, sin publicar).** Se escribe el Bloque B del piloto de Informática: 8 fichas de disciplina del Nivel 2 (`complejidad-algoritmica`, `recursion`, `busqueda-y-ordenamiento`, `listas-pilas-y-colas`, `arboles-y-grafos`, `tablas-hash`, `memoria-y-punteros-en-c`, `paradigmas-de-programacion`), 2 prácticas (`practica-complejidad`, `practica-estructuras`) y el proyecto `proyecto-nivel-2` (almacén por línea de comandos con tabla hash propia con encadenamiento, pila de deshacer, validación, pruebas, README e historial Git). Se actualizan `informatica-mapa` (niveles 1 y 2 con primera versión escrita; 28 fichas de Informática en local) y `academy/diseno/informatica.md`. Validado con 46 fichas, 60 páginas, 5826 enlaces internos, 0 errores de `tidy`, 22/22 pruebas de navegador y ejemplos de Python y C probados en entorno temporal (C con GCC 16.2.1, `-Wall -Wextra -Werror` y AddressSanitizer). El Bloque B se commitea en local aparte, sin push ni publicación; los niveles 3 y 4 siguen en diseño y pendientes de revisión competente y prueba con estudiantes.
- **2026-12-22 (local, sin publicar).** Se escribe el Bloque C del piloto de Informática: 10 fichas de disciplina del Nivel 3 (`arquitectura-de-computadoras`, `sistemas-operativos-procesos`, `memoria-virtual-y-sistemas-de-archivos`, `arranque-de-un-sistema`, `redes-tcp-ip`, `http-y-web-estatica`, `bases-de-datos-relacionales`, `concurrencia-y-paralelismo`, `seguridad-en-sistemas`, `lenguajes-y-compilacion`), 3 prácticas (`practica-sql`, `practica-red-local`, `practica-servicio-local`) y el proyecto `proyecto-nivel-3` (servicio local de eventos con SQLite, validación estricta, concurrencia con candado, bitácora JSONL encadenada con SHA-256 y verificación de manipulación). Se actualizan `informatica-mapa` (niveles 1, 2 y 3 con primera versión escrita; 42 fichas de Informática en local) y `academy/diseno/informatica.md`. Validado con 60 fichas, 74 páginas, 9906 enlaces internos, 0 errores de `tidy`, 22/22 pruebas de navegador y ejemplos, servicio y pruebas del proyecto probados en entorno temporal. El Bloque C se commitea en local aparte, sin push ni publicación; el nivel 4 sigue en diseño y pendiente de revisión competente y prueba con estudiantes.
- **2026-12-22 (local, sin publicar).** Se escribe el Bloque D del piloto de Informática: 8 fichas de disciplina del Nivel 4 (`ingenieria-de-software`, `pruebas-de-software`, `documentacion-y-colaboracion`, `compilacion-despliegue-y-ci`, `hci-y-accesibilidad`, `inteligencia-artificial-fundamentos`, `graficos-e-interaccion`, `etica-licencias-y-profesion`), 2 prácticas (`practica-pruebas-unitarias` y `practica-accesibilidad-web`) y el proyecto `proyecto-integrador-informatica` (sistema local de talleres y reservas en CLI o web local con requisitos, diseño, SQLite, pruebas, documentación, CI, accesibilidad, licencia y presentación). Se actualizan `informatica-mapa` (niveles 1 a 4 con primera versión escrita; 53 fichas de Informática y 71 fichas totales en local), `proyecto-nivel-3` y `academy/diseno/informatica.md`. La disciplina sigue «en construcción»: falta auditoría de cobertura CS2023, revisión por persona competente y prueba con estudiantes, además de autorización expresa para publicar. Validado con 71 fichas, 85 páginas, 13713 enlaces internos, 0 errores de `tidy` y ejemplos de las prácticas probados en entorno temporal; sin push ni publicación.
- **2026-12-23 (publicado, commit `b96aebd`).** Se retira del sitio la página `vision.html` y la entrada «Visión (56)» de la navegación (decisión D-012): se eliminan su renderizador y su entrada en `PAGINAS_FIJAS`, `NAV_PRINCIPAL`, pie, portada, sitemap y el enlace desde `arquitectura.html`; las fichas que la mencionaban se actualizan y `academy/vision.md` queda como documento interno. Se añaden cuatro materias nuevas —Historia, Filosofía, Arquitectura y Economía— con una ficha de disciplina y una práctica cada una (79 fichas y 12 materias); se actualizan `DISCIPLINAS_INFO`, `prueba-navegador.py` (12 tarjetas y páginas de disciplina), `informatica-mapa` y `auditoria-cs2023`.
- **2026-12-23.** Segunda tanda de materias: se añaden Astronomía (`astronomia-escala-cielo-y-observacion`, `practica-fases-de-la-luna-y-orientacion`), Psicología (`psicologia-conducta-pensamiento-y-metodo`, `practica-memoria-de-trabajo-y-atencion`) y Lengua y Literatura (`lengua-y-literatura-lenguaje-texto-e-interpretacion`, `practica-comentar-un-texto-breve`), cada una con una ficha de disciplina y una práctica en estado `verificado`, con fuentes de OpenStax, NASA, APA, OMS, Noba, RAE, FundéuRAE y el Centro Virtual Cervantes. El sitio pasa a **85 fichas y 15 materias** (15 páginas `disc-*.html`); se actualizan `DISCIPLINAS_INFO` (órdenes 13–15), `prueba-navegador.py` (15 tarjetas y páginas nuevas), `informatica-mapa` y `auditoria-cs2023`. Validado con `genera-academy.py --check` OK (85 fichas), `valida-web.py` OK (113 páginas, 15343 enlaces internos), `node --check` OK, `tidy -qe` 0 errores y `prueba-navegador.py` 22/22. No se tocó DatherX OS, `os/`, `distro/` ni el staging de ISO.
- **2026-12-23 (publicado).** Rediseño de la portada: las tarjetas de disciplina muestran solo nombre, definición y enlace «Ver disciplina»; el clic lleva a una página propia `disc-<slug>.html` (8 páginas generadas por `pagina_disciplina`/`render_disciplina`), con las fichas de la materia agrupadas por tipo, subnavegación, migas, canonical y marcas locales. Se retiran la lista de fichas y el buscador de la portada (la búsqueda queda en Explorar, Wiki y Conexiones); se actualizan `academy.css`, `academy.js`, `PAGINAS_FIJAS`, validación de enlaces y `sitemap.xml`. Se publica el piloto de Informática (71 fichas en 8 materias; 53 de Informática) con la disciplina aún «en construcción». Se añade la auditoría CS2023 de escritorio `academy/diseno/auditoria-cs2023.md`: 85 KUs CS Core → 3 Cubierta, 70 Parcial, 12 Ausente; 77 KUs fuera del CS Core; veredicto: no cumple «Informática completa». Validado con `genera-academy.py --check` OK (71 fichas), `valida-web.py` OK (93 páginas, 14019 enlaces internos), `node --check` OK, `tidy -qe` 0 errores, `prueba-navegador.py` 22/22 (incluida la nueva prueba de tarjetas y páginas de disciplina) y revisión de contraste y móvil. No se tocó DatherX OS, `os/`, `distro/` ni el staging de ISO.
- **2026-12-25 (local, sin publicar).** Auditoría de duplicados, decisión D-013 y corrección de Aprender (fase R1). Se registra en `academy/diseno/reorganizacion.md` la evidencia medida (85 fichas, 15 materias, 11 páginas fijas, 10 entradas de menú, 2 formularios de investigación con la misma clave, 4 cuadernos locales, 6 claves de `localStorage`, 5 botones de exportar y 3 de importar) y el plan por fases R1–R4 con mapa de URLs, stubs `noindex`, conservación de claves locales y respaldo único en Mi aprendizaje. En Aprender se elimina el botón «Construir ruta» y el `change` del selector queda como único disparador; elegir un artículo calcula la ruta al instante, elegir la opción vacía limpia el objetivo guardado y el estado de `localStorage` se normaliza si no es un objeto válido. Se actualizan el renderizador, `academy.js` y `prueba-navegador.py` (la prueba de Aprender verifica que no hay botón, que vaciar el selector limpia el objetivo y que la ruta persiste al recargar). Validado con `genera-academy.py --check` OK (85 fichas), `valida-web.py` OK (113 páginas, 15343 enlaces internos), `node --check` OK, `tidy -qe` 0 errores y `prueba-navegador.py` 22/22 (~24 s). Sin push ni publicación; no se tocó DatherX OS, `os/`, `distro/` ni el staging de la ISO.
- **2026-12-28 (R4, publicada).** Con DatherX Códice publicado el 2026-12-27 (`https://datherx.github.io/codice/`, 16 ejercicios de Informática Nivel 1, Brython 3.15.1 aislado, clave `datherx_codice_v1`), Laboratorios entra al menú principal como sexta entrada y `laboratorios.html` pasa a ser su portada publicada con enlace a Códice, explicación del sandbox, alcance y avance local. La portada, Prácticas y Cambios curados dejan de presentar Códice «en construcción» (Informática sigue en construcción), y las seis fichas del Nivel 1, `practica-primer-programa`, `proyecto-nivel-1` e `informatica-mapa` enlazan a Códice. `academy.js` añade la sección opcional `codice` al respaldo v2 (validación estructural, exportación solo si el estado local es válido, importación con rollback de siete claves, borrado con «Borrar todo»), sin cargar código de Códice. Se actualizan `como-usar-academy`, `ruta-de-entrada`, `esquema.md`, pruebas y documentación. Validado con `genera-academy.py --check` (85 fichas), `valida-web.py`, `node --check`, `tidy -qe` (0 errores) y `prueba-navegador.py` 25/25 (~24 s); sin tocar DatherX OS, `os/`, `distro/` ni el staging de la ISO.
- **2026-12-26 (R2 y R3, publicadas).** Se ejecuta la reorganización D-013: el menú queda en Inicio, Aprender, Investigar, Prácticas y Mi aprendizaje; la portada integra el buscador por texto y disciplina sobre las 85 fichas y la tarjeta de Laboratorios · DatherX Códice; Investigar reúne un único editor de investigación, la mesa de notas y borradores, la búsqueda de tema y el contrato de IA; Prácticas recibe el catálogo de 30 prácticas, su cuaderno y las reglas de seguridad; Laboratorios queda como portada de Códice en construcción; Cambios curados (`cambios.html`) sustituye a Línea temporal; Mi aprendizaje concentra el respaldo general v2 (lee v1); Explorar, Wiki, Genealogía, Conexiones y Línea temporal quedan como stubs `noindex` fuera del sitemap. Se actualizan `tools/genera-academy.py`, `tools/valida-web.py`, `tools/prueba-navegador.py`, `academy.js` y `academy.css` (sin CSS muerto), las fichas `como-usar-academy`, `ruta-de-entrada` y las 9 prácticas que enlazaban Laboratorios, el sitemap y la documentación. Validado con `genera-academy.py --check` OK (85 fichas), `valida-web.py` OK (115 páginas, 6947 enlaces internos), `node --check` OK, `tidy -qe` 0 errores y `prueba-navegador.py` 24/24 (~23 s), incluida la revisión de 320 px sin desbordes; sin tocar DatherX OS, `os/`, `distro/` ni el staging de la ISO.
- **2026-12-29 (publicada el mismo día, commit `a8f3226`).** Segunda pasada de contenido: se añaden 30 fichas verificadas —9 de Informática (`representacion-del-conocimiento-y-razonamiento`, `modelos-formales-de-computo`, `entrada-salida-y-buses`, `datos-y-ciclo-de-vida`, `programacion-paralela`, `historia-de-la-computacion`, `computacion-sostenible`, `delitos-informaticos-y-marco-legal`, `fiabilidad-y-tolerancia-a-fallos`), 3 de Matemáticas (`probabilidad`, `estadistica-descriptiva-e-inferencial`, `algebra-lineal-para-computacion`), 12 fichas de disciplina (una por cada materia restante) y 6 prácticas (`practica-automatizacion-shell`, `practica-probabilidad-y-estadistica`, `practica-logica-digital`, `practica-criptografia-modular`, `practica-paralelismo-con-hilos`, `practica-ritmo-con-percusion-corporal`)—. El sitio pasa a **115 fichas, 36 prácticas y 15 materias** (Informática 66 artículos); se actualizan `DISCIPLINAS_INFO`, el hito 2026-12-29 de `render_cambios`, `prueba-navegador.py`, `informatica-mapa`, `academy/diseno/informatica.md` y `academy/diseno/auditoria-cs2023.md`. La auditoría CS2023 de escritorio pasa a **17 Cubierta, 68 Parcial y 0 Ausente** (antes 3/70/12); Matemáticas cubre MSF-Probability, MSF-Statistics y MSF-Linear y Filosofía apoya SEP-Ethical-Analysis. Informática sigue «en construcción»: no se declara completa. Publicada el 2026-12-29 (Pages `52656337429` y academy-check `52656337348` en success); no se toca DatherX OS, `os/`, `distro/` ni el staging de la ISO.
- **2026-12-29 (optimización de las webs).** Se convierten las fuentes locales a WOFF2 (6 archivos, ~1,0 MB → ~353 KB) con `@font-face` y preloads actualizados; `web/assets/wallpaper-oscuro.png` se sirve como WebP con respaldo PNG (94,8 KB → 11,5 KB) y `og.png` se optimiza; los JSON derivados se escriben compactos y los índices pesados salen del HTML: `index.html` baja de ~192 KB a ~29 KB, `investigar.html` de ~628 KB a ~33 KB y `aprender.html` de ~229 KB a ~57 KB. `academy.js` carga `indice-busqueda.json`, `indice-wiki.json` (reducido, ~323 KB) y `rutas.json` al mismo origen con carga diferida/precarga en segundo plano, manteniendo el respaldo de datos incrustados y el funcionamiento sin JavaScript. Sin cambios de diseño ni de claves locales. Validado con `genera-academy.py --check`, `valida-web.py`, `node --check`, `tidy -qe` (0 errores) y `prueba-navegador.py` 25/25.
- **2026-12-30 (tercera pasada, publicada).** Se añaden 13 fichas verificadas —12 de Informática (`estructuras-de-datos-avanzadas`, `paradigmas-algoritmicos`, `complejidad-computacional-p-np`, `agentes-y-busqueda-en-ia`, `circuitos-secuenciales-y-diseno-digital`, `rendimiento-y-evaluacion-de-sistemas`, `criptografia-moderna-y-criptoanalisis`, `diseno-y-evaluacion-de-interaccion`, `computacion-distribuida-y-nube`, `depuracion-y-herramientas-de-desarrollo`, `privacidad-tecnologia-y-libertades-civiles` y `sistemas-moviles-embebidos-y-robotica`) y 1 de Matemáticas (`matematica-discreta-demostraciones-y-conteo`)— y se amplían 26 fichas de Informática. El sitio pasa a **128 fichas, 36 prácticas y 15 materias** (Informática 78 artículos: 55 de disciplina, 13 prácticas, 4 proyectos, 4 casos, 1 conexión y el mapa). La auditoría CS2023 de escritorio pasa a **85 Cubierta, 0 Parcial y 0 Ausente** (antes 17/68/0), con 77 KUs fuera del CS Core; la cobertura es temática y de escritorio, sin prácticas nuevas para todos los temas. Informática sigue «en construcción»: faltan revisión competente y prueba con estudiantes. Se actualizan `DISCIPLINAS_INFO`, el hito 2026-12-30 de `render_cambios`, `prueba-navegador.py`, `informatica-mapa`, `academy/diseno/informatica.md`, `academy/diseno/auditoria-cs2023.md` y `README.md`. Validado con `genera-academy.py --check`, `valida-web.py`, `node --check`, `tidy -qe` (0 errores) y `prueba-navegador.py` 25/25; sin tocar DatherX OS, `os/`, `distro/` ni el staging de la ISO.

- **2027-01-01 (nivelación de contenido).** Se añaden 65 fichas verificadas (40 de disciplina y 25 prácticas) para llevar a 8 fichas todas las materias no informáticas, con Matemáticas en 11. El catálogo pasa a **193 fichas, 61 prácticas y 15 materias** (Informática 78). Se actualizan `DISCIPLINAS_INFO`, el hito 2027-01-01 de `render_cambios`, `prueba-navegador.py` (contadores 193/61 y páginas de disciplina de 8), `README.md`, `academy/diseno/auditoria-cs2023.md` y esta documentación. Se retira el enlace «Arquitectura y limitaciones» de la columna «Academia y DatherX» del pie generado; la página `arquitectura.html` y sus demás enlaces se conservan. Validado con `genera-academy.py --check`, `valida-web.py`, `node --check`, `tidy -qe` (0 errores) y `prueba-navegador.py` 25/25; sin tocar DatherX OS, `os/`, `distro/` ni el staging de la ISO.
- **2027-01-01 (ruta nueva y retiro de la página de arquitectura).** DatherX Academia pasa de `/datherx/academy/` a `/datherx/academia/`; se mueven `academy.css`, `academy.js` y la salida generada a `web/academia/` y se generan 220 redirecciones `noindex` en `web/academy/` (sin redirección para `arquitectura.html`, que devuelve 404). Se elimina del sitio público la página `arquitectura.html` y todas sus referencias (renderizador, `PAGINAS_FIJAS`, enlaces en pie, Aprender, Cambios, portada, sitemap, fichas y documentación pública); la materia escolar Arquitectura se conserva intacta. Se actualizan `tools/valida-web.py` (canonical `/datherx/academia/`, validación de redirecciones y ausencia de `arquitectura.html`), `tools/prueba-navegador.py` (26/26, con redirecciones y consulta/ancla), `web/index.html`, `tools/sincroniza-academy-iso.py`, `README.md`, `academy/esquema.md` y fichas relacionadas. Validado con `genera-academy.py --check` (193 fichas), `valida-web.py` (442 páginas, 220 redirecciones, 14 558 enlaces internos), `node --check`, `tidy -qe` (0 errores) y `prueba-navegador.py` 26/26; sin tocar DatherX OS, `os/`, `distro/` ni el staging de la ISO.
- **2027-01-01 (404 propia de Academia).** Se añade `render_404()` en `tools/genera-academy.py` para generar `web/academia/404.html` con identidad de Academia, `noindex`, sin canonical ni scripts y rutas absolutas; se excluye de las redirecciones de `web/academy/`. `web/404.html` de DatherX OS conserva su contenido y suma un script que, en rutas inexistentes bajo `/datherx/academia*` o `/datherx/academy*`, pide `/datherx/academia/404.html` y reemplaza el DOM (cabecera, `body`, título y atributos de `html`) sin tocar URL ni estado 404. Los estilos viven en `academia.css` (`body.pagina-404`, `.error-404*`). `tools/valida-web.py` exige `noindex`, prohíbe canonical en las 404 y prohíbe `web/academy/404.html`; `tools/prueba-navegador.py` emula la 404 de GitHub Pages y suma la prueba `t_404` (5 rutas de Academia, directo 200, OS intacta, móvil 500 px, 404 sin JavaScript) y añade la 404 a contraste y móvil 320 px. Validado con `genera-academy.py --check` (193 fichas), `valida-web.py` (443 páginas, 220 redirecciones, 14 573 enlaces internos), `node --check`, `tidy -qe` (0 errores) y `prueba-navegador.py` 27/27; sin tocar DatherX OS, `os/`, `distro/` ni el staging de la ISO.
