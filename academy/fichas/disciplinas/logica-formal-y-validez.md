---
titulo: "Lógica formal y validez: proposiciones, conectivas y deducción"
slug: logica-formal-y-validez
tipo: disciplina
disciplina: Filosofía
tema: Lógica proposicional, conectivas, tablas de verdad, validez, solidez y reglas de inferencia
nivel: inicial
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo se representa un argumento con proposiciones y conectivas, cómo las tablas de verdad permiten probar validez deductiva y por qué validez y verdad de las premisas son cosas distintas.
prerrequisitos:
  - Identificar premisas y conclusión en un argumento
  - Manejar la diferencia entre una afirmación verdadera y una inferencia correcta
fundamentos:
  - La lógica proposicional estudia cómo se combinan proposiciones mediante conectivas como negación, conjunción, disyunción y condicional
  - Un argumento deductivo es válido si es imposible que sus premisas sean verdaderas y su conclusión falsa
  - La validez depende de la forma del argumento, no del contenido de sus frases
  - Un argumento sólido es válido y además tiene premisas verdaderas
  - La lógica formal no decide por sí sola qué premisas son verdaderas en el mundo
relaciones:
  - prerrequisito:filosofia-argumentos-y-etica
  - relacionado_con:practica-analizar-un-argumento
  - relacionado_con:matematica-discreta-demostraciones-y-conteo
  - fundamenta:practica-tablas-de-verdad
  - relacionado_con:epistemologia-conocimiento-y-justificacion
  - relacionado_con:lenguajes-y-compilacion
fuentes:
  - OpenStax — «Introduction to Philosophy» (2022) — «5.1 Philosophical Methods for Discovering Truth» — https://openstax.org/books/introduction-philosophy/pages/5-1-philosophical-methods-for-discovering-truth
  - OpenStax — «Introduction to Philosophy» (2022) — «5.2 Logical Statements» — https://openstax.org/books/introduction-philosophy/pages/5-2-logical-statements
  - OpenStax — «Introduction to Philosophy» (2022) — «5.3 Arguments» — https://openstax.org/books/introduction-philosophy/pages/5-3-arguments
  - OpenStax — «Introduction to Philosophy» (2022) — «5.4 Types of Inferences» — https://openstax.org/books/introduction-philosophy/pages/5-4-types-of-inferences
  - Stanford Encyclopedia of Philosophy — «Classical Logic» (revisión 2024) — https://plato.stanford.edu/entries/logic-classical/
limites:
  - Es una introducción a la lógica proposicional; no cubre lógica de predicados, silogística, lógica modal, lógica intuicionista ni teoría de la demostración.
  - Las tablas de verdad funcionan para argumentos proposicionales finitos; los argumentos con cuantificadores o dominios infinitos requieren otros métodos.
  - Un argumento válido con premisas falsas no establece una conclusión verdadera en el mundo real: la validez no sustituye la investigación empírica.
  - La lógica formal modela la inferencia deductiva; no explica por sí sola la argumentación cotidiana, la retórica ni la fuerza de los argumentos inductivos.
---

## Qué vas a encontrar aquí

En [Filosofía: argumentos, evidencia y ética](filosofia-argumentos-y-etica.html) aprendiste a reconstruir un argumento y a detectar falacias informales. Esta ficha da un paso más: presenta una **herramienta formal** para saber si una conclusión se sigue de las premisas por su sola forma. Esa herramienta es la lógica proposicional, base de la matemática, de la programación y de la filosofía analítica.

## Proposiciones y conectivas

Una **proposición** es una oración que afirma algo y de la que tiene sentido preguntar si es verdadera o falsa. «México está en América» es una proposición; «cierra la puerta» no lo es. Usamos letras como `P`, `Q`, `R` para representarlas y conectivas para combinarlas:

| Símbolo | Nombre | Se lee | Verdadera cuando… |
|---|---|---|---|
| `¬ P` | Negación | no `P` | `P` es falsa |
| `P ∧ Q` | Conjunción | `P` y `Q` | ambas son verdaderas |
| `P ∨ Q` | Disyunción | `P` o `Q` | al menos una es verdadera |
| `P → Q` | Condicional | si `P`, entonces `Q` | `P` es falsa o `Q` es verdadera |
| `P ↔ Q` | Bicondicional | `P` si y solo si `Q` | ambas tienen el mismo valor |

El condicional `P → Q` es el que más confunde: no afirma que `P` sea verdadera, ni que exista una relación causal entre `P` y `Q`. Solo es falso cuando el antecedente `P` es verdadero y el consecuente `Q` es falso.

## Validez y solidez

Un argumento deductivo es **válido** si es imposible que todas sus premisas sean verdaderas y la conclusión sea falsa. Esta definición tiene dos consecuencias importantes:

1. La validez es una propiedad de la **forma** del argumento. «Todos los humanos son mortales; Sócrates es humano; luego Sócrates es mortal» y «Todos los gatos son reptiles; Micho es un gato; luego Micho es un reptil» tienen la misma forma válida, aunque las premisas de la segunda sean falsas.
2. La **verdad** de las premisas es independiente de la validez. Un argumento **sólido** es válido y además tiene premisas verdaderas.

Reglas de inferencia básicas:

- **Modus ponens:** `P → Q`, `P`, por tanto `Q`.
- **Modus tollens:** `P → Q`, `¬ Q`, por tanto `¬ P`.
- **Silogismo hipotético:** `P → Q`, `Q → R`, por tanto `P → R`.
- **Contraposición:** de `P → Q` se sigue `¬ Q → ¬ P`.

Dos errores frecuentes: **afirmar el consecuente** (`P → Q`, `Q`, por tanto `P`) y **negar el antecedente** (`P → Q`, `¬ P`, por tanto `¬ Q`). Ninguno es válido; se pueden comprobar con una tabla de verdad.

## Tablas de verdad y método

Una tabla de verdad enumera los valores posibles de las proposiciones simples y calcula el valor de la expresión compuesta. Para un argumento, se prueba la **validez** así: se escriben todas las filas en que las premisas son verdaderas y se comprueba que en ninguna de ellas la conclusión sea falsa. Si no hay contraejemplo, el argumento es válido.

Ejemplo con modus ponens:

| `P` | `Q` | `P → Q` | Premisa `P` | Conclusión `Q` |
|---|---|---|---|---|
| V | V | V | V | V |
| V | F | F | V | F |
| F | V | V | F | V |
| F | F | V | F | F |

La única fila con todas las premisas verdaderas es la primera, y ahí `Q` es verdadera. Por eso la forma es válida. El paso a paso de este método está en [Práctica — tablas de verdad](practica-tablas-de-verdad.html), y su relación con las demostraciones matemáticas aparece en [Matemática discreta: demostraciones y conteo](matematica-discreta-demostraciones-y-conteo.html).

## Límites de la lógica formal

La lógica proposicional no distingue la estructura interna de las oraciones: «todo número par es divisible entre 2» y «algún número par es divisible entre 2» se tratarían como proposiciones simples si no añadimos cuantificadores. Para eso existe la lógica de predicados, que está fuera de esta ficha. Además, la validez no sirve para decidir si un argumento inductivo es fuerte ni para evaluar la verdad de las premisas: para eso hacen falta evidencia, observación y [epistemología](epistemologia-conocimiento-y-justificacion.html).
