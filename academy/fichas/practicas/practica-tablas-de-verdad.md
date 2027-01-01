---
titulo: "Práctica — tablas de verdad y validez deductiva"
slug: practica-tablas-de-verdad
tipo: practica
disciplina: Filosofía
tema: Tablas de verdad, conectivas, tautología, contradicción y prueba de validez
nivel: inicial
estado: verificado
fecha_revision: 2026-12-30
resumen: Construir tablas de verdad para expresiones con negación, conjunción, disyunción y condicional, y usarlas para comprobar si un argumento deductivo es válido.
prerrequisitos:
  - Reconocer premisas y conclusión
  - Saber completar una tabla de filas y columnas
fundamentos:
  - Cada conectiva tiene una regla de verdad precisa que se puede tabular
  - Una tabla de verdad con `n` proposiciones simples tiene `2^n` filas
  - Un argumento es válido si no existe fila donde todas las premisas sean verdaderas y la conclusión falsa
  - Tautología, contradicción y contingencia se distinguen por el resultado de su columna final
relaciones:
  - aplicacion_de:logica-formal-y-validez
  - relacionado_con:filosofia-argumentos-y-etica
  - relacionado_con:practica-analizar-un-argumento
  - relacionado_con:matematica-discreta-demostraciones-y-conteo
fuentes:
  - OpenStax — «Introduction to Philosophy» (2022) — «5.1 Philosophical Methods for Discovering Truth» — https://openstax.org/books/introduction-philosophy/pages/5-1-philosophical-methods-for-discovering-truth
  - OpenStax — «Introduction to Philosophy» (2022) — «5.2 Logical Statements» — https://openstax.org/books/introduction-philosophy/pages/5-2-logical-statements
  - OpenStax — «Introduction to Philosophy» (2022) — «5.4 Types of Inferences» — https://openstax.org/books/introduction-philosophy/pages/5-4-types-of-inferences
  - Stanford Encyclopedia of Philosophy — «Classical Logic» (revisión 2024) — https://plato.stanford.edu/entries/logic-classical/
limites:
  - Es un ejercicio de lógica proposicional; no cubre cuantificadores, lógica de predicados ni demostraciones por reglas de inferencia.
  - Las tablas crecen rápido: con más de tres o cuatro proposiciones simples conviene usar otro método o software.
  - Comprobar validez no dice si las premisas son verdaderas en el mundo; eso requiere evidencia aparte.
  - Riesgo bajo: lápiz, papel y calculadora u hoja de cálculo opcionales.
---

## Qué vas a hacer

Vas a convertir argumentos en fórmulas, construir sus tablas de verdad y decidir si son **válidos**. El objetivo es que dejes de confiar solo en la intuición («suena lógico») y puedas mostrar con un procedimiento por qué una inferencia se sostiene o falla.

## Materiales

- Papel cuadriculado o una hoja de cálculo.
- Lápiz y goma, o editor de texto.
- La ficha [Lógica formal y validez](logica-formal-y-validez.html) para consultar las reglas de las conectivas.
- **Riesgo bajo.** No requiere materiales peligrosos.

## Recordatorio de conectivas

| Conectiva | Se lee | Regla |
|---|---|---|
| `¬ P` | no `P` | invierte el valor de `P` |
| `P ∧ Q` | `P` y `Q` | verdadera solo si ambas son V |
| `P ∨ Q` | `P` o `Q` | falsa solo si ambas son F |
| `P → Q` | si `P`, entonces `Q` | falsa solo si `P` es V y `Q` es F |
| `P ↔ Q` | `P` si y solo si `Q` | verdadera si ambas tienen el mismo valor |

## Paso a paso

### 1. Traduce y numera

Ejemplo: «Si llueve, la calle se moja. No llueve. Por tanto, la calle no se moja.» Sea `P` = «llueve» y `Q` = «la calle se moja». Premisa 1: `P → Q`. Premisa 2: `¬ P`. Conclusión: `¬ Q`.

### 2. Construye la tabla

Con dos proposiciones hay `2^2 = 4` filas:

| `P` | `Q` | Premisa 1: `P → Q` | Premisa 2: `¬ P` | Conclusión: `¬ Q` |
|---|---|---|---|---|
| V | V | V | F | F |
| V | F | F | F | V |
| F | V | V | V | F |
| F | F | V | V | V |

### 3. Busca el contraejemplo

Mira solo las filas donde **todas las premisas** son verdaderas. En la tabla, la fila 3 y la fila 4 tienen P1 y P2 verdaderas. En la fila 3 la conclusión `¬ Q` es falsa. Por tanto, **hay contraejemplo**: el argumento no es válido. Es la falacia de negar el antecedente.

### 4. Clasifica expresiones

- **Tautología:** columna final con solo V, por ejemplo `P ∨ ¬ P`.
- **Contradicción:** columna final con solo F, por ejemplo `P ∧ ¬ P`.
- **Contingencia:** mezcla de V y F, por ejemplo `P ∧ Q`.

### 5. Ahora te toca a ti

Construye las tablas de los siguientes argumentos y decide si son válidos:

1. `P → Q`, `Q → R`, por tanto `P → R`.
2. `P ∨ Q`, `¬ P`, por tanto `Q`.
3. `P → Q`, `Q`, por tanto `P`.
4. `P ↔ Q`, `P`, por tanto `Q`.
5. `¬(P ∧ Q)`, `P`, por tanto `¬ Q`.

## Preguntas de análisis

1. ¿Por qué un argumento con premisas falsas puede ser válido?
2. ¿Cuál es la diferencia entre «no es válido» y «la conclusión es falsa»?
3. ¿Cómo sabrías que una fórmula es una tautología sin construir toda la tabla?
4. ¿Qué límites tiene la tabla de verdad para evaluar el lenguaje natural?

## Criterios de autoevaluación

| Criterio | Logrado | Por mejorar |
|---|---|---|
| Traduje correctamente las frases a conectivas | | |
| Construí todas las filas necesarias | | |
| Marqué las filas con todas las premisas verdaderas | | |
| Justifiqué validez o contraejemplo con una fila concreta | | |
| Reconocí tautología, contradicción y contingencia | | |

## Límites de esta práctica

- No sustituye un curso de lógica; es una primera práctica de tablas de verdad.
- La lógica proposicional simplifica el lenguaje natural: la traducción de «o», «si» o «porque» puede ser discutible y requiere justificación.
