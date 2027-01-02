---
titulo: Cómo usar Academia sin perderte
slug: como-usar-academy
tipo: fundamento
disciplina: Metodología de la investigación
tema: Uso de Academia
nivel: inicial
estado: verificado
fecha_revision: 2027-01-01
resumen: Una guía breve para entrar a Academia desde cualquier interés, usar sus secciones sin perderte, leer un artículo con criterio y comprobar tu avance sin depender de un orden obligatorio.
prerrequisitos:
  - Ninguno (puedes empezar por cualquier ficha)
fundamentos:
  - Empezar por un interés real, no por un orden impuesto
  - Leer el estado, las fuentes y los límites de cada ficha
  - Distinguir consultar de comprender y de verificar
  - Usar el cuaderno local solo si te sirve
relaciones:
  - prerrequisito:investigar-y-verificar
  - relacionado_con:laboratorio-aislado-verificacion
  - relacionado_con:ruta-de-entrada
fuentes:
  - Especificación fundacional de DatherX Academia (secciones 21 y 22) — https://github.com/datherx/datherx
  - Archivo en el repositorio — academy/esquema.md
  - Archivo en el repositorio — academy/vision.md
limites:
  - No es un curso con certificación ni una ruta obligatoria.
  - No crea cuentas ni sincroniza tu progreso entre dispositivos.
  - No sustituye educación formal, atención médica, asesoría legal ni práctica profesional supervisada.
  - Las fichas pueden cambiar; revisa siempre su fecha de revisión y sus fuentes.
---

## No hay un orden obligatorio

Academia no te pide empezar por informática ni terminar todas las fichas. Puedes entrar por donde tengas una pregunta real:

- **Por interés:** busca una disciplina o un tema que ya te llame la atención.
- **Por caso:** empieza por un problema real de DatherX y sigue las conexiones hacia otras áreas.
- **Por práctica:** empieza por un ejercicio corto y aprende lo que necesites para completarlo.

Ninguna de esas entradas es «la correcta». Si una ruta no te sirve, puedes cambiarla.

## Las secciones de Academia

Academia se organiza en seis entradas principales y varias páginas de apoyo. Todas leen los mismos artículos y relaciones.

- **Inicio (`index.html`):** portada con buscador por texto y disciplina, tarjetas por disciplina, ciclo de aprendizaje y estado general.
- **Aprender (`aprender.html`):** constructor de rutas por prerrequisitos y rutas sugeridas por disciplina.
- **Investigar (`investigar.html`):** proceso de diez pasos y mesa de investigación con editor de fuentes y estados, notas libres, borradores de artículo y apoyo opcional de IA.
- **Prácticas (`practicas.html`):** prácticas de bajo riesgo con su cuaderno local y reglas de seguridad.
- **Laboratorios (`laboratorios.html`):** portada de **DatherX Códice**, ya publicado: 16 ejercicios interactivos de Informática Nivel 1 que se ejecutan en el navegador, en <https://datherx.github.io/codice/>. La web publicada necesita internet para abrirse; para usarlo sin conexión, descarga el repositorio y ejecuta `./serve.sh`.
- **Mi aprendizaje (`mi-aprendizaje.html`):** resumen de tu progreso, investigaciones, prácticas, notas, borradores y el respaldo general en JSON, que incluye también el avance de Códice si existe.
- **Cambios curados (`cambios.html`):** hitos del sitio con fecha, sin fechas automáticas ni listado por artículo.

Las direcciones antiguas de Explorar, Wiki, Genealogía, Conexiones y Línea temporal se conservan solo como avisos con enlace, porque esas tareas ahora viven en Inicio, Aprender, Investigar y Cambios curados. Los datos públicos del catálogo siguen en `catalogo.json`, `grafo.json`, `rutas.json`, `indice.json` y `experiencias.json`.

## Leer sin conexión

La web publicada de Academia necesita internet para abrirse la primera vez. Durante la lectura no hace peticiones externas, y sin JavaScript las fichas siguen siendo legibles. Para usar Academia sin conexión tienes dos caminos:

- **Copia incluida en DatherX OS 0.4.0:** la ISO «Obsidiana» trae Academia para leer sin red desde el menú Aprende.
- **Copia local del repositorio:** descarga `datherx/datherx` y sirve la carpeta `web/` con un servidor local, por ejemplo `cd web && python3 -m http.server 8000`, y abre `http://127.0.0.1:8000/academia/`. Ese servidor usa solo Python 3 y no necesita internet; abrir los HTML con `file://` deja sin cargar las funciones que leen JSON.

Códice, el laboratorio interactivo, se explica en [Laboratorios](laboratorios.html): su web publicada también necesita internet para abrirse y su copia local se sirve con `./serve.sh`.

## Cómo leer un artículo

Cada ficha muestra cuatro insignias:

| Insignia | Qué te dice |
|---|---|
| **Tipo** | Si es un fundamento, un caso, una disciplina, una conexión o una práctica |
| **Disciplina** | El área principal desde la que se aborda el tema |
| **Nivel** | Inicial, intermedio o profundo |
| **Estado** | Qué tan comprobado está lo que estás leyendo |

El panel lateral contiene lo que suele omitirse en un tutorial apresurado:

- **Límites y alcance:** qué no cubre la ficha y dónde deja de aplicar.
- **Prerrequisitos:** lo que conviene saber antes, o «Ninguno» si partes de cero.
- **Fundamentos:** las ideas base que se trabajan.
- **Fuentes y evidencia:** de dónde sale lo que se afirma.
- **Fichas relacionadas:** conexiones explícitas con otros temas.

Si algo no tiene fuente o límite, trátalo como una pregunta pendiente, no como un hecho cerrado.

## Qué significan los estados

- **Verificado:** el contenido se contrastó con fuentes externas o con una comprobación reproducible.
- **Experiencia registrada:** describe algo que ocurrió en el desarrollo de DatherX, con evidencia y contexto.
- **Simulación:** es un escenario construido para practicar; no es un resultado real.
- **Propuesta:** es una idea todavía no implementada ni comprobada.

Confundir una propuesta con una función terminada es uno de los errores más fáciles de cometer. El estado está a la vista para evitarlo.

## El cuaderno local es opcional

Si activas JavaScript, cada artículo muestra un cuaderno para anotar tu estado de aprendizaje y tus preguntas. Investigar y Prácticas añaden cuadernos propios, Aprender guarda qué artículos ya marcas como conocidos y DatherX Códice guarda su avance en una clave aparte (`datherx_codice_v1`), con exportación e importación propias dentro de su app. Todo se guarda **solo en tu navegador**, no en un servidor.

- No hay cuentas ni inicio de sesión.
- No se sincroniza entre dispositivos.
- Puedes exportar un respaldo JSON e importarlo en otro navegador desde `mi-aprendizaje.html#respaldo`.
- Si borras los datos del sitio, se pierde. Exporta si quieres conservarlo.

Si prefieres no usarlo, el contenido se lee igual. Nada del contenido depende de JavaScript.

## Atajos para moverte por Academia

- **Índice en cada artículo:** si tiene varias secciones, al inicio aparece «En este artículo» para saltar a cualquiera. Al hacer scroll, la sección visible se resalta si JavaScript está activo.
- **Seguir explorando:** al final de cada artículo se reúnen sus relaciones declaradas, el acceso a los demás artículos de su disciplina y esta guía.
- **Relaciones del artículo:** el panel lateral muestra tanto las relaciones que el artículo declara como los artículos que enlazan hacia él.
- **Buscar en Inicio:** el buscador filtra por texto y disciplina en tu navegador; también puedes usar el atajo `/` para enfocarlo.
- **Rutas de aprendizaje:** en Aprender eliges un artículo y ves el orden de prerrequisitos. Cada paso se puede marcar como conocido; la marca se guarda localmente.
- **Investigar y Prácticas:** puedes guardar investigaciones, notas, borradores y registros de prácticas con sus fuentes, condiciones y conclusiones. No se envían a internet.
- **Laboratorios (DatherX Códice):** sus 16 ejercicios de Informática Nivel 1 se abren en una app publicada aparte que conserva su propio avance local y su propia exportación JSON. Desde Academia puedes ver cómo funciona en `laboratorios.html`.
- **Mi aprendizaje:** `mi-aprendizaje.html` reúne tu progreso, investigaciones, prácticas, rutas, notas y borradores, y es el único punto para exportar o importar el respaldo JSON; el respaldo incluye, si existe, el avance de Códice.
- **Imprimir o guardar PDF:** las páginas tienen un estilo de impresión claro y legible. Usa el botón «Imprimir o guardar PDF» (si JavaScript está activo) o la función de impresión de tu navegador.

## Una primera sesión de 30 minutos

1. Elige una ficha por interés, no por obligación.
2. Lee primero los límites y las fuentes; después el cuerpo.
3. Haz la sección «Cómo comprobar lo aprendido» sin mirar la respuesta.
4. Anota una duda concreta que te haya quedado.
5. Decide si quieres profundizar, cambiar de tema o dejar una nota para después.

No necesitas terminar la ficha para que la sesión cuente. Aprender también es reconocer qué te falta y dónde buscarlo.

## Cómo saber si avanzaste

Estos estados no son lo mismo:

1. **Información consultada:** leíste o escuchaste una idea.
2. **Concepto explicado:** puedes decirlo con tus palabras, sin copiar.
3. **Ejercicio realizado:** lo aplicaste en un caso concreto.
4. **Resultado verificado:** comprobaste con evidencia qué pasó y dónde falla.

Leer una ficha te deja en el primer estado. No es poco, pero no es lo mismo que comprender o poder hacerlo.

## Si algo falta o está mal

Academia se corrige con evidencia. Si una fuente no existe, una fecha no coincide o una explicación te parece incompleta, abre un issue en el repositorio de DatherX con:

- El nombre o enlace de la ficha.
- La parte exacta que quieres corregir.
- La fuente o comprobación que sostiene tu corrección.

No incluyas datos personales, contraseñas ni información privada.

## Lo que Academia no decide por ti

Academia no elige tu profesión, tu proyecto ni qué significa tener éxito. Tampoco convierte el recorrido de quien construye DatherX en una regla para ti.

Puedes usar una ficha para aprender algo y terminar construyendo algo que no tenga ninguna relación con DatherX. Eso no es desviarse: es el punto.

## Cómo comprobar lo aprendido

Haz este ejercicio con un tema que quieras aprender esta semana:

1. Escribe qué quieres entender y por qué.
2. Busca una ficha de Academia o una fuente confiable que lo aborde.
3. Anota un límite de esa fuente y una pregunta que todavía no responda.
4. Diseña una comprobación pequeña que puedas hacer sin arriesgar nada real.

Si puedes completar esos cuatro pasos, ya estás usando Academia como entorno de investigación, no solo como lista de lecturas.
