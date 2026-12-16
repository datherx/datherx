---
titulo: Cómo usar Academy sin perderte
slug: como-usar-academy
tipo: fundamento
disciplina: Método y evidencia
tema: Uso de Academy
nivel: inicial
estado: verificado
fecha_revision: 2026-12-15
resumen: Una guía breve para entrar a Academy desde cualquier interés, leer una ficha con criterio y comprobar tu avance sin depender de un orden obligatorio.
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
  - Especificación fundacional de DatherX Academy (secciones 21 y 22) — https://github.com/datherx/datherx
  - Archivo en el repositorio — academy/esquema.md
  - Archivo en el repositorio — academy/vision.md
limites:
  - No es un curso con certificación ni una ruta obligatoria.
  - No crea cuentas ni sincroniza tu progreso entre dispositivos.
  - No sustituye educación formal, atención médica, asesoría legal ni práctica profesional supervisada.
  - Las fichas pueden cambiar; revisa siempre su fecha de revisión y sus fuentes.
---

## No hay un orden obligatorio

Academy no te pide empezar por informática ni terminar todas las fichas. Puedes entrar por donde tengas una pregunta real:

- **Por interés:** busca una disciplina o un tema que ya te llame la atención.
- **Por caso:** empieza por un problema real de DatherX y sigue las conexiones hacia otras áreas.
- **Por práctica:** empieza por un ejercicio corto y aprende lo que necesites para completarlo.

Ninguna de esas entradas es «la correcta». Si una ruta no te sirve, puedes cambiarla.

## Cómo leer una ficha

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

Si activas JavaScript, cada ficha muestra un cuaderno para anotar tu estado de aprendizaje y tus preguntas. Se guarda **solo en tu navegador**, no en un servidor.

- No hay cuentas ni inicio de sesión.
- No se sincroniza entre dispositivos.
- Puedes exportarlo como JSON e importarlo en otro navegador.
- Si borras los datos del sitio, se pierde. Exporta si quieres conservarlo.

Si prefieres no usarlo, la ficha se lee igual. Nada del contenido depende de JavaScript.

## Atajos para moverte por Academy

- **Índice en cada ficha:** si una ficha tiene varias secciones, al inicio aparece «En esta ficha» para saltar a cualquiera. Al hacer scroll, la sección visible se resalta si JavaScript está activo.
- **Seguir explorando:** al final de cada ficha se reúnen sus relaciones declaradas, el acceso a las demás fichas de su disciplina, el mapa de conexiones y esta guía.
- **Conexiones de la ficha:** el panel lateral muestra tanto las relaciones que la ficha declara como las fichas que enlazan hacia ella.
- **Buscar en la portada:** el campo de búsqueda filtra fichas, temas y disciplinas en tu navegador. Si JavaScript está activo, pulsa `/` para enfocar la búsqueda y `Esc` para limpiarla.
- **Mapa de conexiones:** `conexiones.html` agrupa relaciones por tipo, por disciplina, cadenas de prerrequisitos y línea temporal; los filtros por tipo y texto también funcionan sin conexión.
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

Academy se corrige con evidencia. Si una fuente no existe, una fecha no coincide o una explicación te parece incompleta, abre un issue en el repositorio de DatherX con:

- El nombre o enlace de la ficha.
- La parte exacta que quieres corregir.
- La fuente o comprobación que sostiene tu corrección.

No incluyas datos personales, contraseñas ni información privada.

## Lo que Academy no decide por ti

Academy no elige tu profesión, tu proyecto ni qué significa tener éxito. Tampoco convierte el recorrido de quien construye DatherX en una regla para ti.

Puedes usar una ficha para aprender algo y terminar construyendo algo que no tenga ninguna relación con DatherX. Eso no es desviarse: es el punto.

## Cómo comprobar lo aprendido

Haz este ejercicio con un tema que quieras aprender esta semana:

1. Escribe qué quieres entender y por qué.
2. Busca una ficha de Academy o una fuente confiable que lo aborde.
3. Anota un límite de esa fuente y una pregunta que todavía no responda.
4. Diseña una comprobación pequeña que puedas hacer sin arriesgar nada real.

Si puedes completar esos cuatro pasos, ya estás usando Academy como entorno de investigación, no solo como lista de lecturas.
