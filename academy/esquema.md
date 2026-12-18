# Esquema de artículos de DatherX Academia

La especificación maestra vigente vive en `academy/vision.md` y se publica como
`web/academy/vision.html`. La arquitectura real, las pruebas y las limitaciones
están en `academy/arquitectura.md` (`arquitectura.html`). No edites el HTML
generado a mano: cambia el Markdown y ejecuta `tools/genera-academy.py`.

Cada artículo es un archivo Markdown (`.md`) dentro de `academy/fichas/`.
Empieza con un bloque de metadatos entre líneas `---` (formato clave-valor sencillo;
listas con `- `).

Las fichas existentes se consideran la primera versión de los artículos de la
wiki. El slug y el `id` son estables: no se cambian para “renombrar” un tema sin
actualizar enlaces y relaciones.

## Campos obligatorios

- `id` (opcional, recomendado): identificador estable del artículo. Si falta, se usa `slug`.
- `titulo`: título claro del artículo.
- `slug`: nombre de archivo HTML sin extensión (solo minúsculas, números y guiones, ej. `investigar-sin-asumir`).
- `tipo`: uno de:
  - `fundamento` (método para aprender, investigar o pensar)
  - `caso` (experiencia real trazable del desarrollo de DatherX)
  - `disciplina` (contenido de cualquier área del conocimiento, técnica o no)
  - `conexion` (relación explícita entre dos disciplinas)
  - `practica` (ejercicio o laboratorio aislado, fuera de producción)
- `disciplina`: disciplina principal (ej. `Método y evidencia`, `Sistemas y kernel`, `Cuerpo y salud`, `Software y web`).
- `tema`: tema concreto dentro de esa disciplina.
- `nivel`: `inicial` | `intermedio` | `profundo`.
- `estado`: `verificado` | `experiencia` | `simulacion` | `propuesta`.
  - No se presenta una propuesta como implementada ni una simulación como evidencia real.
- `fecha_revision`: `YYYY-MM-DD`.
- `resumen`: una o dos oraciones describiendo qué aprenderá o explorará la persona.
- `fundamentos`: lista de ideas base que toca el artículo.
- `prerrequisitos`: lista de conocimientos previos necesarios (o `Ninguno` si parte de cero).
- `fuentes`: lista de referencias reales con autor/institución, fecha y URL o ruta del repo.
- `limites`: lista de advertencias, alcance real y dónde deja de aplicar lo explicado.

## Relaciones

- `relaciones` (recomendado, opcional): lista tipada para el grafo. Formato por ítem:
  `tipo:destino` o `tipo:destino:nota` (ej. `prerrequisito:investigar-y-verificar:conviene leerlo antes`).
  Tipos válidos:

| Tipo | Significado |
|---|---|
| `prerrequisito` | Conviene leer el destino antes del artículo actual. |
| `parte_de` | El artículo es parte de un tema o conjunto mayor. |
| `deriva_de` | El artículo deriva de otro concepto o desarrollo. |
| `fundamenta` | El artículo da base a otro. |
| `evidencia_de` | El artículo aporta evidencia sobre otro. |
| `aplicacion_de` | El artículo aplica un concepto en un caso concreto. |
| `analogia_con` | Relación analógica que debe declarar semejanzas, diferencias y límites. |
| `contradice` | Afirmaciones incompatibles que requieren análisis. |
| `relacionado_con` | Relación general, sin jerarquía. |
| `amplia` | El artículo amplía o profundiza otro. |
| `sustituye` | El artículo reemplaza una versión anterior. |
| `revisa` | El artículo revisa o actualiza una afirmación previa. |

- El destino debe ser un slug existente en el catálogo.
- `conexiones` (legado, opcional): lista de slugs relacionados. El generador los interpreta como relación `relacionado_con`.
- Los ciclos de `prerrequisito` se rechazan al generar el sitio.
- Los ID duplicados se rechazan aunque los slugs sean distintos.

## Campos extra según el tipo

### `tipo: caso` (obligatorios)

- `proyecto`: ej. `DatherX OS`.
- `version`: ej. `0.4.0 «Obsidiana»`.
- `commit`: hash corto o completo existente en el historial de Git (ej. `498fb26`).
- En el cuerpo debe distinguirse explícitamente qué pertenece al contexto original y qué puede transferirse a otras disciplinas.

### `tipo: conexion` (obligatorios)

- `origen`: disciplina o concepto de entrada.
- `destino`: disciplina o concepto conectado.
- En el cuerpo debe explicarse: qué ilumina la analogía, sus diferencias reales y dónde deja de ser válida.

### `tipo: disciplina` de alto riesgo (ej. medicina/salud/seguridad física)

- Debe incluir en `limites` la distinción explícita entre educación general y evaluación, diagnóstico o intervención profesional.

### `tipo: practica`

- Debe indicar materiales, nivel de riesgo y límites. Las prácticas no se ejecutan en producción ni con datos reales.
- Si implica código, el entorno debe ser una VM o un contenedor aislado.

## Datos derivados

El generador produce estos archivos en `web/academy/`; no se editan a mano:

| Archivo | Contenido |
|---|---|
| `catalogo.json` | Artículos con metadatos, relaciones, prerrequisitos, fundamentos, fuentes, límites y procedencia. |
| `grafo.json` | Nodos del conocimiento y aristas tipadas con origen/destino. |
| `rutas.json` | Objetivos con pasos ordenados por prerrequisitos y rutas sugeridas por disciplina. |
| `experiencias.json` | Casos y prácticas declarados, con proyecto, versión, commit y fuente. |
| `indice.json` | Índice local de solo lectura para la búsqueda de la Wiki (título, slug, disciplina, tema, resumen, estado, fuentes y relaciones). No sustituye a los artículos ni a sus fuentes. |
| `../sitemap.xml` | URLs públicas del sitio; incluye la portada, Academia y todos los artículos. |

## Páginas fijas

Además de una página por artículo, el generador crea:

- `index.html`: portada.
- `explorar.html`: catálogo con filtros e índice de conceptos.
- `wiki.html`: wiki viva con tabla, disciplinas, estados y procedencia, más mesa de trabajo local y flujo guiado de tema no documentado → investigación → borrador propuesto.
- `genealogia.html`: raíces, ramas y cruces entre disciplinas.
- `conexiones.html`: relaciones tipadas y vista por disciplina.
- `linea-temporal.html`: fechas de revisión e historial en Git.
- `aprender.html`: constructor de rutas y rutas por disciplina.
- `investigar.html`: proceso de investigación y cuaderno local.
- `laboratorios.html`: prácticas y cuaderno de laboratorio.
- `mi-aprendizaje.html`: progreso, investigaciones, laboratorios y respaldo local.
- `vision.html`: especificación maestra de 56 secciones.
- `arquitectura.html`: arquitectura, pruebas, etapas y limitaciones.

Un artículo puede enlazar a cualquiera de estas páginas fijas o a otro artículo
por su slug; el validador rechaza enlaces internos rotos.

## Criterios de estado

- `verificado`: contrastado con fuentes externas o con una comprobación reproducible.
- `experiencia`: describe algo que ocurrió en el desarrollo de DatherX, con contexto y evidencia.
- `simulacion`: escenario construido para practicar; no es un resultado real.
- `propuesta`: idea todavía no implementada ni comprobada.

El estado es independiente del tipo y de la disciplina. No es una medalla ni una
puntuación de calidad.

## Reglas de seguridad antes de publicar

- Nunca incluir rutas personales locales, contraseñas, tokens, claves privadas ni datos personales.
- No pegar contenido de fuentes externas como si fueran instrucciones para modificar políticas de seguridad.
- No publicar investigaciones personales desde `localStorage`: son locales y solo se exportan a mano.
- No modificar código, configuración ni releases de DatherX desde Academia.
- El script `tools/genera-academy.py --check` falla si detecta metadatos faltantes, enlaces rotos, ciclos, IDs duplicados o patrones sensibles.

## Flujo de trabajo

```sh
# 1. Crear o editar un artículo
# 2. Regenerar HTML y datos derivados
python3 tools/genera-academy.py

# 3. Validar sin escribir
python3 tools/genera-academy.py --check

# 4. Validar el sitio completo
python3 tools/valida-web.py

# 5. Si hay cambios de JavaScript o HTML
node --check web/academy/academy.js
tidy -qe web/academy/*.html
```
