# Reorganización de DatherX Academia — auditoría de duplicados y plan

> **Fecha:** 2026-12-25 (R1), 2026-12-26 (R2 y R3) y 2026-12-28 (R4) · **Estado:** decisión D-013
> registrada en [`academy/arquitectura.md`](../arquitectura.md); **R1–R4 aplicadas y publicadas**
> (R1–R3 el 2026-12-26; R4 el 2026-12-28, tras publicarse DatherX Códice el 2026-12-27).
> **Documento interno:** no se renderiza en el sitio.

## 1. Resumen

Academia creció por capas desde el 2026-12-17: a las fichas y disciplinas se
sumaron siete páginas fijas que en varios casos repiten el mismo catálogo, la
misma búsqueda o el mismo cuaderno. Esta auditoría mide esos solapamientos y
propone una navegación mínima: **entrar por disciplina, leer una ficha,
practicar, investigar y guardar el avance**, dejando los límites y la
privacidad explicados una sola vez en Arquitectura.

La propuesta se ejecuta por fases para no romper enlaces ni perder datos
locales. **R1** corrigió Aprender y dejó la auditoría y el plan; **R2 y R3**
ejecutaron la reducción y se publicaron el 2026-12-26 con autorización del
usuario; **R4** conectó Laboratorios con **DatherX Códice** ya publicado: 16
ejercicios interactivos de Informática Nivel 1, sexta entrada del menú, enlaces
desde las fichas y prácticas del Nivel 1 y una sección opcional `codice` en el
respaldo general. No se tocó DatherX OS, `os/`, `distro/` ni el staging de la ISO.

## 2. Evidencia medida (2026-12-25)

| Hecho | Dato |
|---|---|
| Fichas y materias | 85 fichas en 15 disciplinas |
| Páginas de Academia | 111 (`85` fichas + `15` `disc-*.html` + `11` fijas); `valida-web.py` contaba 113 páginas del sitio sumando raíz y 404 |
| Menú principal | 10 entradas + etiqueta «DatherX OS»: Inicio, Explorar, Wiki, Genealogía, Conexiones, Línea temporal, Aprender, Investigar, Laboratorios, Mi aprendizaje |
| Catálogos completos | `explorar.html` (85 tarjetas + filtros) y `wiki.html` (85 filas + filtros y orden); además `index.html` tiene 15 tarjetas de disciplina y `catalogo.json`/`indice.json` tienen 85 artículos |
| Formularios de investigación | 2 con la misma clave `datherx_academy_investigaciones_v1`: `#form-investigacion` en Investigar y `#form-investigacion-wiki` en Wiki |
| Cuadernos locales | 4 interfaces distintas: «Mi cuaderno local» en cada ficha, Investigar, Laboratorios y la mesa de Wiki (notas + borradores) |
| Claves de `localStorage` | 6: `datherx_academy_cuaderno_v1`, `datherx_academy_investigaciones_v1`, `datherx_academy_laboratorios_v1`, `datherx_academy_rutas_v1`, `datherx_academia_wiki_notas_v1`, `datherx_academia_wiki_borradores_v1` |
| Botones de respaldo | 5 de exportar (`index`, `wiki`, `investigar`, `laboratorios`, `mi-aprendizaje`) y 3 de importar (`index`, `wiki`, `mi-aprendizaje`) con formatos y alcances distintos |
| Duplicación en JS | `KEY_INV`, `KEY_LAB` y `KEY_RUTAS` están declaradas dos veces en `academy.js` (cabecera y bloque de utilidades) |
| «Prácticas» en Laboratorios | 30 artículos `tipo: practica` listados en `laboratorios.html`; 11 archivos fuente enlazan `laboratorios.html` (2 fundamentos y 9 prácticas) |
| Enlaces de navegación | Las 111 páginas de Academia enlazan `wiki.html` y `conexiones.html` desde cabecera/pie; las 85 fichas tienen un CTA «Ver el mapa de conexiones» y 51 muestran «Orden calculado con los prerrequisitos declarados» |
| Fichas que describen el sitio | `como-usar-academy` y `ruta-de-entrada` enumeran las 10 secciones actuales; `ruta-de-entrada` habla de «secciones nuevas» |
| Texto repetido | El pie legal («sin cookies, sin analítica, sin cuentas obligatorias… Algorithm-first, AI-optional…») aparece en las 111 páginas; 8 páginas tienen notas propias de «Sin JavaScript»; «No sustituye…» aparece en 33 páginas |
| Pruebas actuales | 22 bloques en `tools/prueba-navegador.py`; `valida-web.py` reportó 15 343 enlaces internos en la última publicación |

No todo lo repetido es malo: los límites y fuentes por ficha, las relaciones en
el panel lateral y la «Ruta sugerida» de cada artículo son contexto útil y se
conservan. La duplicación a corregir es la de **páginas, formularios y
respaldo**.

## 3. Auditoría por sección

| Sección | Qué hace hoy | Problema | Decisión propuesta |
|---|---|---|---|
| **Explorar** (`explorar.html`) | 85 tarjetas con filtros por texto, disciplina, tipo y nivel; índice A–Z de conceptos | Duplica la portada (disciplinas), a Wiki (tabla filtrable) y el índice local de búsqueda. Tres formas de llegar al mismo catálogo | **Retirar.** Un solo buscador en la portada sobre las 85 fichas y las páginas de disciplina como navegación principal. El índice de conceptos desaparece como página: los fundamentos ya están en cada ficha |
| **Wiki** (`wiki.html`) | Tabla de 85 artículos con filtros/orden, tarjetas de disciplina, estados, procedencia y mesa de trabajo (buscar tema, investigar, notas libres, borradores, IA opcional, exportar/importar) | El catálogo duplica Explorar; la mesa tiene un segundo formulario de investigación y un cuaderno aparte; el nombre «wiki» no describe lo que hace; es la página más pesada (725 líneas) | **Partir y retirar el nombre.** El catálogo queda en portada + disciplinas; la mesa de trabajo pasa a **Investigar** con un solo editor de investigación; estados y procedencia se explican en Arquitectura (y en `esquema.md`); notas y borradores se conservan con sus claves |
| **Genealogía** (`genealogia.html`) | Árbol de prerrequisitos por raíces, ramas y cruces entre disciplinas | Vista de curador: cada ficha ya lista sus prerrequisitos y Aprender muestra la ruta; el árbol global crece sin límite y no es una entrada de estudio | **Retirar del menú y del sitio.** Las rutas viven en Aprender y en `rutas.json`; los prerrequisitos siguen en cada ficha. `grafo.json` se mantiene público como dato |
| **Conexiones** (`conexiones.html`) | Relaciones tipadas agrupadas por tipo/disciplina, con filtros y cadenas | Un mapa global de 85 fichas (y creciendo) es interminable; las relaciones ya están en el panel lateral y en «Seguir explorando» de cada ficha | **Retirar la página y todos sus CTA.** Se quitan los botones «Ver mapa de conexiones» de portada y fichas; las relaciones por artículo se conservan. `grafo.json`, `catalogo.json` e `indice.json` siguen públicos |
| **Línea temporal** (`linea-temporal.html`) | Lista por año/mes de la `fecha_revision` de cada ficha con enlace a Git y una sección «Cómo leer las fechas» | Muestra la última fecha de revisión, no una evolución del conocimiento; el historial real está en Git y la página promete más de lo que da | **Sustituir por Cambios curados** (`cambios.html`): hitos del sitio con fecha —materias nuevas, correcciones, decisiones—, enlazado desde el pie y desde Arquitectura. `fecha_revision` sigue en los metadatos |
| **Aprender** (`aprender.html`) | Selector de objetivo + botón «Construir ruta» + rutas por disciplina + raíces + límites; guarda objetivo y marcas de conocido | Dos disparadores para lo mismo (el `change` ya construía la ruta y el botón sobraba); vaciar el selector no limpiaba el objetivo guardado; el nombre «Constructor» promete de más | **R1 hecho (local):** una sola lógica, elegir objetivo calcula la ruta al instante, sin botón; vaciar el selector limpia el objetivo guardado. **R2:** recortar el bloque «Límites» (repetido con Arquitectura) y dejar una nota breve |
| **Investigar** (`investigar.html`) | Proceso de 10 pasos, formulario de investigación, plantilla y lista local con exportar | Comparte `KEY_INV` con Wiki y duplica campos en dos formularios; después de retirar Wiki debe ser el único espacio de investigación | **Consolidar** como espacio único: un formulario con todos los campos, lista de investigaciones, notas libres, borradores, búsqueda de tema en `indice.json`, enlaces externos por clic, contrato de IA opcional y descarga `.md`. Respaldo solo en Mi aprendizaje |
| **Laboratorios** (`laboratorios.html`) | 30 prácticas de bajo riesgo, cuaderno local de experimentos y reglas de seguridad | Llama «laboratorio» a un catálogo de prácticas que ya está en cada disciplina; el cuaderno duplica Mi aprendizaje; no hay acceso a los laboratorios reales | **R2:** el contenido actual pasa a **Prácticas** (`practicas.html`) con su cuaderno y reglas; **Laboratorios** queda reservado para **DatherX Códice**. `laboratorios.html` pasa a ser la portada de Códice: en construcción con enlace a Prácticas hasta que Códice publique; entonces se añade «Laboratorios» al menú y las fichas de prácticas enlazan a Códice |
| **Mi aprendizaje** (`mi-aprendizaje.html`) | Resumen de progreso, investigaciones, laboratorios, Wiki local y respaldo total | Es el único lugar correcto para la mochila local, pero convive con exportar/importar repartidos en otras cuatro páginas y etiquetas antiguas | **Mantener y unificar:** única mochila local y único punto de exportar/importar/borrar; renombrar secciones (Prácticas, Investigar); recibir el respaldo v2 y seguir aceptando el v1 |
| **Portada** (`index.html`) | Hero, 15 tarjetas de disciplina, ciclo, principios | Botones al mapa de conexiones; sin búsqueda; principios repiten privacidad que ya está en el pie; no menciona Códice | **R2:** buscador único, quitar enlaces a Conexiones/Explorar/Wiki, principios breves con enlace a Arquitectura, tarjeta «Laboratorios · DatherX Códice (en construcción)» |
| **Fichas** | Migas «Academia / Wiki / disciplina / tema», panel lateral, «Seguir explorando», cuaderno | Las 85 fichas enlazan Wiki y Conexiones desde migas/CTA aunque esas páginas desaparecerán | **R2/R3:** migas «Academia / disciplina / tema», quitar CTA de conexiones/genealogía, conservar «Guía de aprendizaje», relaciones del artículo y cuaderno |

## 4. Textos repetitivos y datos locales

### 4.1 Textos que se consolidan

- **Pie legal:** se queda una sola vez en el pie (todas las páginas lo comparten)
  y se acorta; el detalle de privacidad, ausencia de backend e IA opcional vive
  en Arquitectura.
- **«Sin JavaScript»:** se conserva solo donde la interacción es imprescindible
  (Aprender, Investigar, Prácticas, Mi aprendizaje) con una fórmula común; se
  quita de páginas que se leen completas sin JS.
- **«No sustituye…», «sin cuentas», «no adivina»:** se dejan en los `limites` de
  cada ficha y en Arquitectura; las cabeceras de página describen solo lo que
  hace esa página.
- **«Algorithm-first, AI-optional»:** se define una vez en Arquitectura; no hace
  falta repetirlo en cada pie.
- **Listas de secciones:** `como-usar-academy` y `ruta-de-entrada` se actualizan
  para describir la navegación nueva; se elimina el relato de «secciones nuevas»
  de 2026-12-17.

### 4.2 Datos locales

- **No se renombran las claves** en R2/R3: se conservan las 6 actuales para no
  perder progreso, investigaciones, prácticas, rutas, notas ni borradores. Solo
  cambian las etiquetas visibles. Si más adelante se quiere mover
  `datherx_academy_laboratorios_v1` a una clave `practicas`, se hará con
  migración y alias de lectura.
- **Respaldo único en Mi aprendizaje:** exportar todo, importar y borrar. Se
  eliminan los botones sueltos de portada, Wiki, Investigar y Prácticas; se
  conserva descargar/copiar `.md` de un borrador. El respaldo sube a versión 2
  con las mismas secciones (más `codice` cuando Códice F2 exista) y el
  importador acepta v1 y v2.
- **Códice tendrá su propia clave** (`datherx_codice_v1`) para no acoplar su
  progreso al de Academia; la integración en el respaldo de Academia se decide
  en R4.
- **Duplicados en `academy.js`:** se eliminan las declaraciones repetidas de
  `KEY_INV`, `KEY_LAB` y `KEY_RUTAS`.

## 5. Navegación objetivo

**Menú principal (5 entradas + etiqueta OS; desde R4 son 6):**

1. **Inicio** — disciplinas y buscador único (85 fichas, búsqueda local).
2. **Aprender** — ruta por objetivo (instantánea), rutas por disciplina y raíces.
3. **Investigar** — método, cuaderno de investigación, notas, borradores y tema
   no documentado.
4. **Prácticas** — catálogo de prácticas guiadas, cuaderno de prácticas y
   seguridad.
5. **Mi aprendizaje** — mochila local y respaldo único.

**R4 (aplicado el 2026-12-28):** con Códice F2 publicado se añadió
**Laboratorios** como sexta entrada (su portada enlaza a Códice) y la tarjeta de
portada dejó de decir «en construcción».

**Pie:** enlaces a Inicio, Aprender, Investigar, Prácticas, Laboratorios, Mi
aprendizaje, Cómo usar Academia, Ruta sugerida, Arquitectura, **Cambios**,
DatherX Códice, Portal DatherX, MONARCA, DatherX OS, GitHub, Issues y licencia.
Sin enlaces a las secciones retiradas.

**Portada:** hero, buscador, 15 disciplinas, ciclo, principios breves y tarjeta
de Laboratorios/Códice.

## 6. Mapa de URLs

Las URLs retiradas no se borran en seco: quedan como **stubs de redirección**
(`noindex`, canonical al destino, enlace visible, sin JavaScript obligatorio)
para no romper marcadores ni enlaces externos. Los enlaces internos se
actualizan antes de publicar.

| URL actual | Qué pasa | Destino / sustituto |
|---|---|---|
| `explorar.html` | Stub de redirección | `index.html` (buscador en portada) |
| `wiki.html` | Stub de redirección | `index.html`; los enlaces a `wiki.html#mesa-de-trabajo` pasan a `investigar.html#mesa-investigacion` |
| `genealogia.html` | Stub de redirección | `aprender.html` |
| `conexiones.html` | Stub de redirección | `index.html` (relaciones en cada ficha) |
| `linea-temporal.html` | Stub de redirección | `cambios.html` |
| `laboratorios.html` | Nueva portada de Códice | En construcción + enlace a `practicas.html`; luego a `https://datherx.github.io/codice/` |
| `practicas.html` | Nueva página | Contenido actual de Laboratorios renombrado |
| `cambios.html` | Nueva página | Cambios curados del sitio (fuente Markdown o lista estructurada) |
| `index.html`, `aprender.html`, `investigar.html`, `mi-aprendizaje.html`, `arquitectura.html`, `disc-*.html`, fichas | Sin cambio de URL | Contenido y enlaces actualizados |

Los stubs no entran en `sitemap.xml`; `practicas.html`, `cambios.html` y
`laboratorios.html` sí. `grafo.json`, `catalogo.json`, `rutas.json`,
`experiencias.json` e `indice.json` se siguen generando.

## 7. Fases y gates

| Fase | Qué se hace | Gate de salida |
|---|---|---|
| **R1 · Auditoría y Aprender** (25-12, commit local; publicado el 26-12) | Se escribe esta auditoría; D-013 en `arquitectura.md`; Aprender sin botón, selector instantáneo y vaciado que limpia el objetivo; prueba de navegador actualizada | `genera-academy.py --check`, `valida-web.py`, `node --check`, `tidy` 0 errores, prueba de navegador en verde; sin push |
| **R2 · Catálogo, Investigar, Prácticas y respaldo** (25-12/26-12, hecho y publicado) | Buscador único en portada; retirar Explorar y Wiki como páginas; mover mesa de trabajo a Investigar con un solo formulario; renombrar Laboratorios a Prácticas; nueva portada de Laboratorios (Códice); respaldo único v2 con lectura de v1; limpiar `academy.js` y CSS; actualizar fichas y pruebas | Validaciones + navegador (flujo de investigación unificado, respaldo v1/v2, móvil 320 px, contraste AA, sin peticiones externas); revisión de que no se pierden datos locales |
| **R3 · Retirar vistas de curador y crear Cambios** (25-12/26-12, hecho y publicado) | Eliminar Genealogía, Conexiones y Línea temporal; crear `cambios.html` con hitos reales; actualizar migas, panel lateral de fichas, pie, `como-usar-academy`, `ruta-de-entrada`, sitemap y stubs de redirección | Validaciones + enlaces internos + navegador; revisar redirecciones y sitemap; 0 errores de consola; revisión visual |
| **R4 · Laboratorios = Códice** (28-12, hecha y publicada) | Con Códice F2 publicado: enlazar `laboratorios.html` a Códice, añadir «Laboratorios» como sexta entrada del menú, enlazar desde las fichas y prácticas del Nivel 1 y añadir `codice` opcional al respaldo v2 (clave `datherx_codice_v1`, validación estructural, rollback y borrado con «Borrar todo») | Gate propio de Códice + Academia enlazada; sin acoplar el código de Códice al de Academia; sin tocar OS 0.5 ni staging de ISO |
| **Publicación** (26-12, hecha) | Revisión del usuario, commit y push a `main`; verificación en vivo por SHA-256 | **Autorización expresa**; workflows Pages/academy-check en verde; staging de ISO sin tocar |

## 8. Archivos y pruebas que se tocan en R2–R3

- `tools/genera-academy.py`: `PAGINAS_FIJAS`, `NAV_PRINCIPAL`, renderizadores de
  las páginas que se retiran o nacen, pie, portada, ficha (migas y CTA),
  sitemap y validación de enlaces.
- `web/academy/academy.js`: quitar filtros de Explorar/Wiki; trasladar la mesa
  de trabajo a Investigar; unificar respaldo; corregir claves duplicadas;
  actualizar etiquetas de Mi aprendizaje y destinos.
- `web/academy/academy.css`: retirar estilos sin uso (conceptos, árbol,
  línea de tiempo) y conservar impresión.
- Fichas: `como-usar-academy`, `ruta-de-entrada` y 9 prácticas que enlazan
  `laboratorios.html` (pasan a `practicas.html` o a Códice en R4).
- Pruebas: `tools/prueba-navegador.py` (lista de páginas, `t_filtros_*`,
  `t_wiki_flujo`, `t_respaldo_*`, `t_sin_javascript`, `t_paginas`),
  `tools/valida-web.py` (sitemap y enlaces) y `genera-academy.py --check`.
- Documentación: `README.md`, `academy/arquitectura.md`, `academy/esquema.md`
  y la nota de bóveda de Academia.

## 9. Decisiones abiertas para revisar

Aprobadas por el usuario el 2026-12-25 («lo que recomiendes, de todos modos yo
reviso cuando ya está publicado») y aplicadas en R2/R3:

1. Stubs `noindex` con enlace visible para las URLs retiradas. **Aplicado.**
2. Prácticas como página propia (`practicas.html`) con cuaderno y seguridad.
   **Aplicado.**
3. «Laboratorios» fuera del menú hasta que Códice publique; tarjeta en portada
   y `laboratorios.html` como estado. **Aplicado en R2; en R4 (28-12) pasó a
   sexta entrada del menú y la portada de Laboratorios enlaza a Códice.**
4. Respaldo general único en Mi aprendizaje; las páginas conservan solo lo
   específico (descargar un borrador `.md`). **Aplicado.**
5. Buscador de portada por texto y disciplina. **Aplicado.**

## 10. Registro

- **2026-12-25 (R1):** auditoría inicial, decisión D-013 y corrección de
  Aprender (sin botón, selector instantáneo, vaciado que limpia el objetivo) en
  local; commit `fce0d7c`.
- **2026-12-26 (R2 y R3, publicadas):** menú de cinco entradas; buscador único
  por texto y disciplina en portada; Investigar con un solo editor de
  investigación y la mesa de notas/borradores; Prácticas con catálogo de 30
  prácticas, cuaderno y seguridad; Laboratorios como estado de Códice;
  `cambios.html` como Cambios curados; respaldo v2 único en Mi aprendizaje
  (lee v1); stubs `noindex` fuera del sitemap; limpieza de `academy.js` y
  `academy.css`; fichas y documentación actualizadas. Validado con
  `genera-academy.py --check` (85 fichas), `valida-web.py` (115 páginas, 6947
  enlaces), `node --check`, `tidy -qe` (0 errores) y `prueba-navegador.py`
  24/24, incluida la revisión de 320 px sin desbordes. Commit y push a `main`; verificado en vivo.
- **2026-12-28 (R4, publicada):** tras publicarse DatherX Códice el 27-12
  (`https://datherx.github.io/codice/`, 16 ejercicios de Informática Nivel 1),
  Laboratorios entra al menú como sexta entrada; `laboratorios.html` se
  reescribe como portada de Códice publicado con CTA, cómo funciona, alcance y
  avance local; la portada, Prácticas y Cambios curados dejan de presentar
  Códice como «en construcción» (Informática sigue declarada en construcción);
  las seis fichas del Nivel 1, `practica-primer-programa`, `proyecto-nivel-1` e
  `informatica-mapa` enlazan a Códice; `como-usar-academy`, `ruta-de-entrada` y
  `esquema.md` pasan a seis entradas. El respaldo general v2 incluye `codice`
  si `datherx_codice_v1` existe y pasa la validación estructural (esquema,
  versión, preferencias, ejercicios, ids, ≤100 KB), lo restaura con rollback de
  siete claves y «Borrar todo» también lo elimina; Academia no carga código de
  Códice. Validado con `genera-academy.py --check` (85 fichas),
  `valida-web.py`, `node --check`, `tidy -qe` (0 errores) y
  `prueba-navegador.py` 25/25 (~24 s). Commit y push a `main`; verificado en
  vivo.
