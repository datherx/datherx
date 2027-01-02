---
titulo: Cómo se construyó Academia sin backend
slug: academy-sin-backend
tipo: caso
disciplina: Informática
tema: Sitios estáticos y mejora progresiva
nivel: intermedio
estado: experiencia
fecha_revision: 2027-01-01
proyecto: DatherX Academia
version: primera versión pública
commit: 8552e16
resumen: Qué decisiones permitieron publicar Academia como sitio estático, sin cuentas ni base de datos, y cómo se comprueba que el contenido y el HTML siguen sincronizados.
prerrequisitos:
  - Saber que una página web se descarga como archivos HTML, CSS y JavaScript
  - No se requiere servidor propio ni experiencia con bases de datos
fundamentos:
  - Contenido versionable separado de la presentación
  - Generación estática a partir de Markdown
  - Validación automática antes de publicar
  - Mejora progresiva: primero HTML, después JavaScript
  - Independencia de servicios obligatorios y de IA
relaciones:
  - evidencia_de:investigar-y-verificar
  - relacionado_con:recurso-compartido-arranque
fuentes:
  - DatherX (2026-12-13) — Commit 8552e16 — https://github.com/datherx/datherx/commit/8552e16
  - Archivo en el repositorio — tools/genera-academy.py
  - Archivo en el repositorio — academy/esquema.md
  - Registro de publicación — https://github.com/datherx/datherx/actions/runs/49191182521
limites:
  - Describe únicamente la primera versión publicada. No existen buscador con índice, cuentas, base de datos, comentarios ni IA integrada.
  - Las cifras y funciones corresponden al 2026-12-13 y pueden cambiar con las siguientes fichas.
  - El cuaderno personal vive en el navegador; si se borran los datos del sitio, se pierde.
  - GitHub Pages solo entrega archivos estáticos: no ejecuta código del servidor ni procesos en segundo plano.
---

## Qué pertenece a DatherX y qué puedes llevarte

- **Contexto original:** publicar Academia dentro de la web de DatherX usando GitHub Pages, sin backend y sin cuentas.
- **Idea transferable:** separar el contenido de su presentación, generar archivos estáticos y comprobar automáticamente que lo publicado coincide con la fuente.

## El problema

Academia necesitaba publicar fichas, casos y referencias verificables, pero no quería arrastrar infraestructura desde el primer día. Tampoco podía depender de una IA, de una base de datos remota ni de un servicio que hubiera que mantener aparte.

Al mismo tiempo, la web de DatherX ya se publicaba como sitio estático en GitHub Pages. Añadir un servidor solo para Academia habría creado dos sistemas que mantener, dos formas de autenticación y un costo innecesario para una primera versión.

## La decisión

En lugar de construir una plataforma grande, se eligió una cadena sencilla:

| Capa | Qué se usa | Qué evita |
|---|---|---|
| Contenido | Markdown con metadatos en `academy/fichas/` | Editar HTML a mano y perder la fuente |
| Generación | `tools/genera-academy.py`, solo librería estándar de Python | Dependencias, servidores y bases de datos |
| Presentación | HTML y CSS estáticos en `web/academia/` | Depender de JavaScript para leer |
| Mejora | JavaScript opcional para filtros, copiar y cuaderno local | Funciones que dependen de un servidor remoto |
| Publicación | GitHub Pages sobre archivos ya generados | Un backend que haya que operar |

El generador lee cada ficha, valida sus metadatos y produce el HTML, un `catalogo.json` y la entrada correspondiente en `sitemap.xml`. El HTML generado se guarda en el repositorio, porque GitHub Pages sirve archivos, no ejecuta el generador en cada visita.

Ese guardado tiene un riesgo evidente: si alguien cambia una ficha y olvida regenerar, la web queda desactualizada. Para eso existe la comprobación.

## Cómo se comprueba

El comando principal es:

```sh
python3 tools/genera-academy.py --check
```

Ese modo no escribe nada: compara lo que debería generarse con lo que está guardado y falla si encuentra diferencias. También revisa:

- Campos obligatorios, tipos, niveles, estados y fechas.
- Que los commits citados en los casos existan de verdad en el historial.
- Que las conexiones entre fichas apunten a slugs existentes.
- Que no haya rutas personales, tokens ni contraseñas.
- Que no queden páginas HTML huérfanas en `web/academia/`.

La primera publicación llevó seis fichas. Esta es la séptima. El flujo de GitHub Actions `academy-check` repite la validación cuando cambian las fichas, el generador o el HTML de Academia, con el historial completo del repositorio para poder comprobar los commits citados.

## Por qué no hay backend (todavía)

Un backend tendría sentido si Academia necesitara cuentas, sincronización entre dispositivos, búsqueda sobre miles de fichas o contenido que cambia sin volver a publicar. Nada de eso era necesario para la primera versión.

La decisión tiene límites claros:

- **No hay cuentas ni progreso en la nube.** El cuaderno es local y se puede exportar, pero no se sincroniza solo.
- **No hay búsqueda de texto completo en el servidor.** Los filtros actuales trabajan sobre las tarjetas ya cargadas.
- **No hay actualización automática de fuentes externas.** Cada ficha declara su fecha de revisión y sus límites.
- **No hay IA integrada.** Academia se lee y se usa sin ella.

Si alguna de esas necesidades aparece de verdad, se puede evaluar una solución. Agregarla antes de tener la necesidad sería construir una promesa, no una capacidad.

## La misma idea fuera de la informática

Piensa en un catálogo impreso de una biblioteca:

- Un catálogo impreso puede leerse sin electricidad, sin servidor y sin conexión a internet.
- Es barato de reproducir y fácil de archivar.
- Pero no se actualiza solo cuando llega un libro nuevo: alguien tiene que reimprimirlo.

Un catálogo en línea con base de datos se actualiza al instante, pero necesita servidor, respaldo, permisos y alguien que lo mantenga. Ninguno de los dos es mejor en abstracto: depende de cuánto cambie la información, quién la use y qué recursos haya.

Academia eligió el catálogo reproducible para empezar. La comparación se rompe si se usa para afirmar que un sitio estático «siempre es mejor»: para ventas en tiempo real, mensajería o datos médicos críticos, un sistema estático no alcanza.

## Cómo comprobar lo aprendido

1. Abre Academia y desactiva JavaScript en el navegador. Comprueba que las fichas siguen leyéndose y que solo desaparecen los filtros y el cuaderno.
2. Toma una nota breve y conviértela en HTML sin backend, a mano o con un script pequeño. Ábrela en el navegador y revisa que sus enlaces funcionen.
3. Explica por qué guardar el HTML generado ayuda a GitHub Pages y qué riesgo crea. Después, explica cómo lo resuelve `--check`.

## Preguntas para seguir explorando

- ¿En qué momento un sitio estático deja de ser suficiente para un proyecto real?
- Si hubiera 500 fichas, ¿cómo buscarías sin backend y sin enviar tus búsquedas a un servidor?
- ¿Qué datos no deberías guardar nunca en el almacenamiento local de un navegador?
- ¿Qué diferencia hay entre validar que el HTML esté sincronizado y validar que el contenido sea correcto?
