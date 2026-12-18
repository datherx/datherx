# Arquitectura de DatherX Academia

Arquitectura real, modelo de datos, pipeline, seguridad, pruebas y limitaciones conocidas

Documento de mantenimiento. Describe lo que existe y lo que falta; no es una promesa de funciones futuras.

## 1. Alcance y principios

DatherX Academia es un sistema estático de conocimiento, aprendizaje e investigación publicado dentro del sitio de DatherX en GitHub Pages. Esta arquitectura sigue la especificación maestra de `academy/vision.md` (56 secciones) con una regla práctica: **primero se implementa y se prueba lo que funciona sin backend, sin cuentas y sin IA obligatoria**.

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
| `academy/vision.md` | Especificación maestra vigente. Se publica como `vision.html`. |
| `academy/historial/vision-2026-12-13.md` | Visión anterior de 27 secciones, conservada como historial. |
| `academy/arquitectura.md` | Este documento; fuente de `arquitectura.html`. |
| `academy/esquema.md` | Campos obligatorios, tipos de relación y reglas de seguridad. |
| `academy/plantilla.md` | Plantilla para crear un artículo nuevo. |
| `tools/genera-academy.py` | Valida fichas y documentos; genera HTML, datos derivados y sitemap. Solo biblioteca estándar de Python. |
| `tools/valida-web.py` | Valida enlaces internos, anclas, sitemap, canonical, descripciones, JSON-LD y FAQ del sitio. |
| `tools/sincroniza-academy-iso.py` | Copia `web/academy` y recursos al staging de la ISO. No versiona la copia. |
| `web/academy/` | Salida generada y recursos estáticos (`academy.css`, `academy.js`, imágenes). |
| `web/sitemap.xml` | Sitemap del sitio; incluye la portada, Academia y todos los artículos. |
| `.github/workflows/pages.yml` | Ejecuta validaciones y publica `web/` en GitHub Pages al hacer push a `main`. |
| `.github/workflows/academy-check.yml` | Vuelve a validar Academia en pushes y pull requests. |

Inventario de funciones de la interfaz:

- Portada (`index.html`), `explorar.html`, `wiki.html`, `genealogia.html`, `conexiones.html`, `linea-temporal.html`, `aprender.html`, `investigar.html`, `laboratorios.html`, `mi-aprendizaje.html`, `vision.html`, `arquitectura.html` y una página por artículo.
- Datos derivados: `catalogo.json`, `grafo.json`, `rutas.json` y `experiencias.json`.
- **Wiki** (`wiki.html`): tabla completa filtrable y ordenable, disciplinas, estados, procedencia y mesa de trabajo local para notas libres y borradores de artículo con vista previa Markdown. La marca visible del sitio es «DatherX Academia»; se conservan slugs, URLs y claves internas `datherx_academy_*`.
- Cuadernos locales en `localStorage` para progreso por artículo, investigaciones, laboratorios, rutas, notas libres (`datherx_academia_wiki_notas_v1`) y borradores de artículo (`datherx_academia_wiki_borradores_v1`).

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
  catalogo.json · grafo.json · rutas.json · experiencias.json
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
| Estado personal | `localStorage` | Cuaderno, investigaciones, laboratorios, rutas marcadas, notas libres y borradores de la Wiki. |

No existen tablas separadas para genealogía, conexiones y línea temporal: las tres vistas leen las mismas fichas y relaciones. Esto evita inconsistencias entre vistas.

### Estados del conocimiento

`verificado`, `experiencia`, `simulacion` y `propuesta` son independientes del tipo de artículo y de la disciplina. Un estado describe el nivel de confianza, no una jerarquía de valor. Las relaciones `contradice` se conservan como declaraciones explícitas; el generador no resuelve contradicciones por su cuenta.

## 5. Pipeline de generación

1. **Cargar** todas las fichas de `academy/fichas/**/*.md` y parsear su frontmatter.
2. **Validar** campos obligatorios, tipos, fechas, slugs, IDs únicos, enlaces internos, relaciones, commits de casos, ciclos de prerrequisitos y patrones sensibles.
3. **Validar documentos** `vision.md` y `arquitectura.md`.
4. **Derivar** catálogo, grafo, rutas, experiencias y árbol genealógico.
5. **Renderizar** las páginas fijas y una página por artículo.
6. **Generar** el sitemap conservando las URLs existentes del sitio.
7. **Escribir** en `web/academy/` o comparar en modo `--check`.
8. **Validar la web** con `tools/valida-web.py`.
9. **Publicar** al integrar en `main`; Pages ejecuta las validaciones antes de desplegar.
10. **Sincronizar ISO** con `tools/sincroniza-academy-iso.py` antes de construir una imagen.

El pipeline es idempotente: ejecutar el generador dos veces con las mismas fuentes produce los mismos archivos. En modo `--check` no escribe y falla si falta regenerar o si hay HTML huérfano.

## 6. Seguridad por diseño

- **Detección de secretos y rutas locales.** `PATRONES_SENSIBLES` rechaza rutas personales, tokens de GitHub, contraseñas de prueba y rutas de montaje locales en fichas y documentos.
- **Enlaces internos validados.** Las fichas solo pueden enlazar a slugs existentes o a páginas fijas conocidas. Los enlaces externos se abren con `rel="noopener noreferrer"`.
- **Contenido externo no confiable.** Las fuentes se citan como texto; el generador no ejecuta instrucciones ni código de fuentes externas. Las fichas no pueden modificar políticas de seguridad.
- **Sin ejecución arbitraria.** Los laboratorios son prácticas de bajo riesgo; las que implican código se hacen en VM o contenedor aislado. Academia no expone un ejecutor de código.
- **Aislamiento de datos personales.** El cuaderno, las investigaciones, los laboratorios, las rutas, las notas libres y los borradores de la Wiki viven en `localStorage`; no se envían al sitio ni se publican. La exportación es manual y la mesa de trabajo no publica nada por sí sola.
- **Separación DatherX/Academia.** Academia consume el historial y la documentación; no escribe en `distro/`, releases, configuración de producción ni infraestructura.
- **Reversibilidad.** Todo cambio de contenido queda en Git y puede revertirse. Los datos derivados se regeneran; no hay estado oculto.

## 7. Pruebas y validaciones

| Comando | Qué comprueba |
|---|---|
| `python3 tools/genera-academy.py --check` | Fichas, metadatos, relaciones, ciclos, IDs, seguridad, páginas fijas, JSON derivados, sitemap y HTML sincronizado. |
| `python3 tools/valida-web.py` | Enlaces internos, anclas, sitemap, canonical, descripciones, JSON-LD y FAQ del sitio. |
| `tidy -qe web/academy/*.html` | Errores de marcado HTML. |
| `node --check web/academy/academy.js` | Sintaxis del JavaScript. |
| `python3 tools/sincroniza-academy-iso.py --check` | Staging de Academia para la ISO sincronizado. |

Pruebas funcionales que se hacen a mano después de cada entrega:

- Abrir la portada, `explorar.html`, `wiki.html`, `genealogia.html`, `conexiones.html`, `linea-temporal.html`, `aprender.html`, `investigar.html`, `laboratorios.html`, `mi-aprendizaje.html`, `vision.html` y `arquitectura.html`.
- Probar filtros en Explorar y Wiki; construir una ruta en Aprender; guardar una investigación y un laboratorio; exportar e importar en Mi aprendizaje.
- En la Wiki: crear y editar una nota libre, usarla en un borrador, comprobar la vista previa Markdown, guardar y editar el borrador, y ver el conteo y la lista en Mi aprendizaje.
- Revisar que el sitio siga siendo legible con JavaScript desactivado.
- Comprobar enlace de «Cómo usar Academia» y navegación desde la portada.

Prueba de humo automatizada con Firefox headless (2026-12-17, sobre `http://127.0.0.1`): **47 de 47 comprobaciones correctas**. Cubrió filtros y orden de la Wiki, creación/edición de notas y borradores, generación de Markdown con frontmatter y validación de relaciones, marcas locales en Explorar, constructor de rutas con casillas de conocidos, alta y edición/cancelación en Investigar y Laboratorios, estadísticas y lista de la Wiki en Mi aprendizaje, y carga sin errores de las vistas nuevas.

Escenarios de la especificación (sección 50):

| Escenario | Estado | Evidencia |
|---|---|---|
| A. Comenzar desde cero | Parcial | Rutas topológicas y raíces calculadas. No hay evaluación inicial de conocimientos. |
| B. Aprendizaje interdisciplinario | Parcial | Conexiones y analogías con límites declarados. La transferencia automática desde experiencias no existe todavía. |
| C. Tema no documentado | Parcial | Página de investigación con plantilla y estados; no busca ni contrasta fuentes automáticamente. |
| D. Conocimiento contradictorio | Parcial | Tipo de relación `contradice` y estados; no hay flujo de resolución. |
| E. Nueva experiencia de DatherX | Parcial | `experiencias.json` derivado de casos con commit verificado; no hay captura incremental automática. |
| F. Ausencia de IA | Cumplido | No hay dependencia de IA en el núcleo. |
| G. Error de automatización | Parcial | Validaciones y modo `--check`; no hay cola de trabajos persistente. |

## 8. Etapas de construcción

| Etapa | Estado | Qué hay | Qué falta |
|---|---|---|---|
| 1. Consolidación | Cumplida | Fichas migradas a artículos, IDs estables, búsqueda, navegación, página por artículo, validaciones. | Revisión de estilo y ampliación de contenido. |
| 2. Modelo de conocimiento | Cumplida en lo esencial | Grafo, relaciones tipadas, genealogía, conexiones, línea temporal, datos derivados. | Visualizaciones más ricas y filtros del grafo. |
| 3. Guía adaptativa | Parcial | Rutas por prerrequisitos, constructor de rutas, marcas de «ya lo sé», cuaderno personal. | Evaluación de comprensión, adaptación según ejercicios y detección de lagunas. |
| 4. Transferencia de experiencias | Parcial | Catálogo de casos y prácticas, conexiones interdisciplinarias, ejemplos por plantilla. | Captura incremental desde repositorios y generación algorítmica de ejemplos. |
| 5. Investigación y automatización | Inicial | Registro local de investigaciones, estados y fuentes; mesa de trabajo de la Wiki con notas libres y borradores convertibles a plantilla; validaciones reproducibles. | Búsqueda externa, contraste de fuentes, pipeline de propuestas y publicación supervisada. |
| 6. Consolidación | Parcial | Pruebas automáticas, documentación, accesibilidad básica y respaldo local. | Pruebas con personas reales, auditoría de accesibilidad y rendimiento a mayor escala. |

## 9. Limitaciones conocidas

- **No hay búsqueda externa automática.** Investigar ayuda a ordenar una investigación hecha por la persona; no consulta internet ni valida fuentes por sí solo.
- **No hay IA.** No se generan explicaciones, analogías ni resúmenes automáticos. Las plantillas y los ejemplos son selección y composición de contenido declarado.
- **No hay evaluación de comprensión.** El progreso es una marca personal (`consultado`, `explicado`, `ejercitado`, `verificado`), no una medición automática.
- **No hay captura incremental desde DatherX.** Las experiencias son fichas `caso` con commit verificado; el pipeline no lee commits nuevos por sí solo.
- **No hay backend ni sincronización.** El estado personal vive en un navegador. Exportar/importar es manual.
- **Búsqueda local limitada.** Los filtros recorren el DOM; no hay índice invertido ni búsqueda difusa. Buscar en la Wiki no incluye notas locales ni consulta internet.
- **Mesa de trabajo Wiki local.** Las notas y borradores viven solo en el navegador; el borrador se copia o descarga como `.md`, pero no se valida ni se publica desde la página (el paso siguiente es `genera-academy.py --check` y un cambio por Git). No rellena contenido automáticamente.
- **Contenido pequeño.** El catálogo es todavía una muestra; no cubre todas las disciplinas ni reemplaza fuentes especializadas.
- **Disciplinas de alto riesgo.** Medicina, química, ingeniería, derecho o seguridad requieren fuentes profesionales y supervisión. Academia solo ofrece educación general y límites explícitos.
- **Accesibilidad y rendimiento.** Hay navegación por teclado, contraste y alternativas textuales básicas; falta auditoría formal con lectores de pantalla y pruebas en dispositivos de gama baja.
- **ISO 0.4.x.** La copia sin conexión se integra en la ISO actual basada en Debian. El reinicio de DatherX OS sobre LFS es una decisión posterior y no cambia esta arquitectura web.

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
3. Si cambias una relación o un prerrequisito, revisa `genealogia.html`, `conexiones.html`, `rutas.json` y los artículos que dependen de él.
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

## 12. Criterios de aceptación

| Criterio de la especificación | Estado | Nota |
|---|---|---|
| Explorar conocimientos y disciplinas | Cumplido | `explorar.html`, `wiki.html` y portada. |
| Comenzar desde cero | Parcial | Raíces y rutas; falta evaluación inicial. |
| Conservar y presentar artículos | Cumplido | Markdown fuente y páginas por artículo. |
| Navegar por el grafo | Cumplido | `conexiones.html`, `genealogia.html`, `grafo.json`. |
| Representar genealogías | Cumplido | Raíces, ramas y cruces desde prerrequisitos declarados. |
| Mostrar conexiones entre disciplinas | Cumplido | Conexiones tipadas y cruces. |
| Conservar procedencia y referencias | Cumplido | Fuentes, enlace a Markdown e historial de Git. |
| Explorar la evolución temporal | Cumplido | `linea-temporal.html` y enlaces a Git. |
| Ofrecer rutas de aprendizaje | Cumplido | `aprender.html` y `rutas.json`. |
| Identificar prerrequisitos | Cumplido | Cálculo topológico y validación de ciclos. |
| Evaluar comprensión | Pendiente | Solo marcas personales; no hay evaluación automática. |
| Mantener árboles personales | Parcial | Progreso por disciplina en `mi-aprendizaje.html`. |
| Ejemplos adaptativos | Parcial | Plantillas, prácticas y conexiones; sin generación automática. |
| Aprovechar experiencias de DatherX | Parcial | `experiencias.json` con casos y commits. |
| Investigar fuentes externas | Parcial | Registro y método; sin búsqueda automática. |
| Distinguir verificado de propuesta | Cumplido | Estados visibles y validados. |
| Conservar historial | Cumplido | Git, fuentes y fechas de revisión. |
| Funcionar sin IA obligatoria | Cumplido | Sin dependencias de IA. |
| Funcionar sin OpenCode | Cumplido | Generador Python estándar y HTML estático. |
| No modificar DatherX automáticamente | Cumplido | Integración de solo lectura. |
| Mantener controles de seguridad | Cumplido | Patrones sensibles, validaciones y separación de datos. |

## 13. Registro de cambios de esta documentación

- **2026-12-17.** Se documenta la arquitectura tras añadir las secciones Explorar, Wiki, Genealogía, Línea temporal, Aprender, Investigar, Laboratorios y Mi aprendizaje, los datos derivados `rutas.json` y `experiencias.json`, la validación de ciclos e IDs duplicados y el cuaderno local ampliado a investigaciones y laboratorios.
- **2026-12-17.** Se añade la mesa de trabajo de la Wiki (notas libres, borradores con vista previa Markdown, importación desde Investigar, exportación JSON), filtros y orden de la tabla Wiki con marcas locales, cancelación de edición en Investigar y Laboratorios, panel de la Wiki en Mi aprendizaje, y el renombrado visible a «DatherX Academia». Validado con 23 fichas, 37 páginas, 2293 enlaces internos, 47/47 pruebas de humo en Firefox headless y staging de la ISO sincronizado.
