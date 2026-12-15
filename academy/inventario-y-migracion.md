# Inventario y plan de migración (Etapa 1)

Fecha: 2026-12-14  
Base: inspección real del worktree `datherx-academy` (rama `academy`, commit `533e037` al momento de este inventario).  
Spec de referencia: `academy/especificacion-maestra.md`. Visión pública: `academy/vision.md`.

## 1. Estado actual (verificado)

### Contenido
- 15 fichas Markdown en `academy/fichas/**/*.md` (fundamento, caso, disciplina, conexion, practica).
- 15 páginas HTML de fichas generadas en `web/academy/` + `index.html` + `vision.html` = 17 HTML.
- `web/academy/catalogo.json` (7786 bytes, 15 entradas).
- `web/sitemap.xml` incluye portada, Academy y fichas.
- Documentos de autoría: `academy/esquema.md`, `academy/plantilla.md`, `academy/vision.md`, `academy/especificacion-maestra.md`.

### Metadatos reales en frontmatter (19 claves observadas)
`commit, conexiones, destino, disciplina, estado, fecha_revision, fuentes, fundamentos, limites, nivel, origen, prerrequisitos, proyecto, resumen, slug, tema, tipo, titulo, version`.

Obligatorias hoy (según generador): `titulo, slug, tipo, disciplina, tema, nivel, estado, fecha_revision, resumen, prerrequisitos, fundamentos, fuentes, limites`. `caso` exige además `proyecto, version, commit`; `conexion` exige `origen, destino`.

### Generador y validación
- `tools/genera-academy.py` (1082 líneas, solo librería estándar Python). Genera HTML de fichas, portada, visión, `catalogo.json`, `sitemap.xml`.
- Valida: metadatos obligatorios, slugs, tipos/niveles/estados, fecha, commit real (`git cat-file`), enlaces internos `.html`, rutas absolutas prohibidas, patrones sensibles (`/home/shadow`, tokens, contraseñas), sincronía con `--check`.
- No valida URLs externas (limitación conocida).

### Interfaz y comportamiento cliente
- `web/academy/academy.css` (estilos, paleta DatherX).
- `web/academy/academy.js` (268 líneas): menú, copia, cuaderno personal en `localStorage` (`STORAGE_KEY`), exportar/importar JSON, filtros del explorador. Sin backend, sin cookies, sin analítica.
- Funciona sin JS para lectura (JS = mejora progresiva).

### Publicación / automatización
- GitHub Actions: `academy-check.yml` (valida en cambios de academy/tools/web/sitemap), `pages.yml` (valida con `needs` y luego despliega `web/**` a GitHub Pages), `build-iso.yml` (distro, separado).
- Publicación actual: `git push origin academy:main` (fast-forward) desde worktree `~/Proyectos/datherx-academy`.
- Sitio: `https://datherx.github.io/datherx/academy/`.

### Dependencias y restricciones reales
- Runtime: Python 3 stdlib para generar; navegador estático para leer; GitHub Pages para servir.
- Sin backend, sin base de datos, sin cuentas, sin proveedores IA, sin costos.
- El repo también contiene `distro/`, `web/` principal de DatherX OS y `kernel/`; Academy convive en el mismo repo/sitio.

## 2. Qué se conserva (no romper)

- Contenido y significado de las 15 fichas existentes.
- Slugs/URLs públicas ya publicadas (`/academy/<slug>.html`), `catalogo.json`, `sitemap.xml`.
- Identidad visual DatherX (ónix/oro/hueso/gris), navegación y vínculo con sitio principal.
- Compatibilidad GitHub Pages (salida estática en `web/`).
- Funcionamiento sin JS obligatorio, sin cuentas, sin IA obligatoria.
- Validación `--check` y candado de Pages.
- Trazabilidad: fuentes, commits de casos, fechas de revisión, límites.

## 3. Brechas frente a la especificación maestra

| Área spec | Estado hoy | Brecha |
|---|---|---|
| Grafo de conocimiento tipado | solo `conexiones` (lista de slugs) | faltan tipos de relación, dirección, procedencia, nodos no-ficha |
| Genealogía / conexiones / línea temporal | no hay vistas | faltan vistas sobre el mismo modelo |
| IDs estables de artículo | slug = identificador implícito | falta `id` estable desacoplado del título |
| Versionado/historial visible | git existe, no se expone | falta vista temporal / historial por artículo |
| Prerrequisitos como grafo | texto libre en lista | no son relaciones tipadas verificables |
| Motor de rutas algorítmico | una ficha “ruta” manual | falta planificación por prerrequisitos/nivel/objetivo |
| Evaluación de comprensión | preguntas abiertas en fichas | falta modelo de ejercicios/evidencia (local) |
| Árbol personal | cuaderno local básico | falta progreso/rutas/estado personal estructurado |
| Ingesta de experiencias DatherX | casos manuales | falta pipeline incremental de fuentes autorizadas |
| Investigación externa automatizada | manual | falta módulo opcional, con controles |
| Estados de publicación del pipeline | publicado/no publicado | faltan estados capturado/procesado/verificado/etc. |
| Pruebas automatizadas del generador | `--check` estructural | faltan pruebas unitarias de transformaciones |

## 4. Estrategia de migración (sin pérdida de contenido)

### Principio
Migrar por **extensión compatible**: añadir campos/opciones nuevas; mantener campos actuales funcionando; no renombrar slugs; no borrar fichas.

### Fase A — Modelo de datos compatible (primero)
- Añadir `id` estable (por defecto = `slug` existente) y campo opcional `relaciones`:
  - `relaciones: [{tipo, destino, nota?}]` con tipos iniciales de la spec (prerrequisito, fundamenta, evidencia_de, aplicacion_de, analogia_con, contradice, relacionado_con, amplia, deriva_de, parte_de, sustituye, revisa).
- Mantener `conexiones` como alias legado; el generador lo lee y emite relaciones `relacionado_con` en el grafo.
- Validar tipos de relación y destinos existentes en `--check`.
- Emitir `web/academy/grafo.json` (nodos + aristas + metadatos) además de `catalogo.json`.

### Fase B — Vistas sobre el grafo (estático primero)
- Página `conexiones`/`grafo` que lee `grafo.json` (JS opcional); sin JS muestra lista agrupada por tipo/disciplinas.
- Vista temporal mínima basada en `fecha_revision` + historial git (generada en build).

### Fase C — Aprendizaje algorítmico local
- Normalizar prerrequisitos a relaciones `prerrequisito` donde sea claro; mantener texto donde no.
- Generador de rutas sugeridas (algoritmo sobre grafo: topológico por prerrequisitos, filtro por disciplina/nivel).
- Cuaderno personal ampliado (estado local, export/import JSON) sin cuentas.

### Fase D — Ingesta y calidad (incremental)
- Registro de fuentes/evidencias como datos versionados.
- Pipeline de propuestas (capturado→procesado→pendiente verificación) como archivos/borradores, no publicación directa.
- Pruebas del generador (casos de frontmatter, enlaces, grafo).

## 5. Riesgos y controles

- **Riesgo:** romper URLs. **Control:** slugs inmutables; `--check` compara slugs esperados.
- **Riesgo:** duplicar modelo (catalogo vs grafo). **Control:** grafo derivado de las mismas fichas; catalogo se mantiene por compatibilidad.
- **Riesgo:** meter JS obligatorio. **Control:** lectura y enlaces base en HTML; JS solo mejora.
- **Riesgo:** scope grande. **Control:** commits pequeños por fase, cada uno con `--check` y Pages verde.
- **Riesgo:** afirmar capacidades no implementadas. **Control:** doc de limitaciones actualizado por etapa.

## 6. Definición de hecho para la Fase A

- [ ] `grafo.json` generado con 15 nodos y aristas derivadas de `conexiones`.
- [ ] `--check` falla si una relación apunta a slug inexistente o tipo inválido.
- [ ] Fichas existentes sin cambios de contenido obligatorios.
- [ ] `catalogo.json`, HTML y sitemap siguen iguales en significado.
- [ ] Pages verde.
