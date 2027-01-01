---
titulo: "Funciones y cambio: modelar relaciones con tablas, gráficas y fórmulas"
slug: funciones-y-cambio
tipo: disciplina
disciplina: Matemáticas
tema: Funciones, tasa de cambio y modelos lineales y exponenciales
nivel: inicial
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo reconocer una función en una tabla, una gráfica o una fórmula, cómo calcular e interpretar su tasa de cambio y cómo distinguir el crecimiento lineal del exponencial para modelar situaciones cotidianas.
prerrequisitos:
  - Manejar razones, fracciones y porcentajes
  - Leer coordenadas en una gráfica
fundamentos:
  - Una función asigna a cada entrada una sola salida y puede representarse con tabla, gráfica, fórmula o palabras
  - La tasa de cambio promedio compara cuánto cambia la salida por cada unidad de la entrada
  - En un modelo lineal la tasa de cambio es constante; en uno exponencial cambia un factor constante
  - Las variables, unidades y dominio delimitan qué significa una respuesta
  - Un modelo es una simplificación: sirve dentro de ciertos rangos y deja de aplicarse fuera de ellos
relaciones:
  - prerrequisito:razones-y-fracciones-equivalentes
  - relacionado_con:probabilidad
  - relacionado_con:estadistica-descriptiva-e-inferencial
  - relacionado_con:movimiento-fuerzas-y-energia
  - relacionado_con:oferta-demanda-y-mercados
  - fundamenta:practica-funciones-y-crecimiento
fuentes:
  - OpenStax — «Prealgebra 2e» (2020) — «5.6 Ratios and Rate» — https://openstax.org/books/prealgebra-2e/pages/5-6-ratios-and-rate
  - OpenStax — «Introductory Statistics 2e» — «1 Introduction» — https://openstax.org/books/introductory-statistics-2e/pages/1-introduction
  - OpenIntro — «OpenIntro Statistics» — https://www.openintro.org/book/os/
  - Python Software Foundation — «statistics — Funciones estadísticas» — https://docs.python.org/es/3/library/statistics.html
limites:
  - Es una introducción algebraica y de modelado; no sustituye un curso de cálculo ni de funciones especializadas.
  - Los modelos lineales y exponenciales son aproximaciones: no toda relación real es lineal ni exponencial, y fuera del rango observado la extrapolación es arriesgada.
  - Los ejemplos son ilustrativos; para decisiones financieras, sanitarias o ambientales se requiere verificar datos, supuestos y asesoría competente.
---

## Qué vas a encontrar aquí

Muchas preguntas empiezan con «¿cómo cambia una cantidad cuando cambia otra?»: cuánto crece un ahorro al mes, cómo aumenta la temperatura de un líquido, cuánto cuesta un viaje según los kilómetros recorridos o cómo cambia una población con los años. Las **funciones** son la herramienta matemática para describir esas relaciones.

En esta ficha verás cómo representar una función con una tabla, una gráfica o una fórmula, cómo medir su tasa de cambio y cómo distinguir dos patrones que aparecen constantemente: el crecimiento lineal y el exponencial.

## Qué es una función

Una **función** relaciona una entrada con una salida de modo que a cada entrada le corresponde **una sola** salida. La entrada se llama variable independiente (a menudo `x`) y la salida, variable dependiente (a menudo `y`). Si para el mismo valor de entrada aparecen dos salidas distintas, la relación no es una función.

Una función puede presentarse de varias formas:

| Representación | Ejemplo: costo de un viaje | Ventaja | Cuidado |
|---|---|---|---|
| Palabras | «Cada kilómetro cuesta $8 más una tarifa base de $20» | Se entiende el contexto | Menos precisa para calcular |
| Tabla | km: 0, 1, 2, 5 → costo: 20, 28, 36, 60 | Muestra datos concretos | Solo contiene los valores listados |
| Gráfica | Puntos alineados que suben 8 por cada km | Muestra tendencia y valores intermedios | La escala puede engañar |
| Fórmula | `C(k) = 20 + 8k` | Permite calcular cualquier valor | Hay que interpretar el dominio |

La notación `C(k)` se lee «C de k»: el valor de la función `C` cuando la entrada es `k`. No es una multiplicación.

## Dominio, rango y unidades

El **dominio** es el conjunto de entradas con sentido; el **rango** o imagen, el conjunto de salidas posibles. En el ejemplo del viaje, si solo se cobran kilómetros enteros y el viaje máximo es de 50 km, el dominio razonable es `0 ≤ k ≤ 50` (o los enteros de ese intervalo). Un dominio matemático más amplio no siempre tiene sentido físico: no se puede recorrer «−3 km» ni cobrar una distancia mayor a la ruta real.

Las unidades son parte de la respuesta. La tasa de cambio del viaje es `8 pesos por kilómetro`, no solo «8». Si se cambia de pesos a dólares o de kilómetros a millas, cambia el número y también la interpretación.

## Tasa de cambio promedio

La **tasa de cambio promedio** de una función entre dos entradas `x₁` y `x₂` es:

`Δy / Δx = (y₂ − y₁) / (x₂ − x₁)`

Es el cambio en la salida dividido entre el cambio en la entrada. Con la tabla del viaje:

- Entre 0 y 2 km: `(36 − 20) / (2 − 0) = 16 / 2 = 8` pesos por km.
- Entre 2 y 5 km: `(60 − 36) / (5 − 2) = 24 / 3 = 8` pesos por km.

La tasa es constante: cada kilómetro adicional cuesta lo mismo. Eso define a una **función lineal**, cuya forma general es `y = m x + b`, donde `m` es la pendiente (tasa de cambio) y `b` es el valor inicial (intersección con el eje vertical). En la gráfica, `m` es el desplazamiento vertical por cada unidad que avanzamos a la derecha.

Si la tasa no es constante, la función no es lineal. Puede ser cuadrática, exponencial o de otra forma, y la tasa promedio entre dos puntos será solo una descripción parcial de lo que ocurre entre ellos.

## Crecimiento lineal y crecimiento exponencial

Comparemos dos procesos:

| Tiempo | Proceso lineal: suma $100 al mes | Proceso exponencial: crece 10 % al mes |
|---:|---:|---:|
| 0 | $0 | $100 |
| 1 | $100 | $110 |
| 2 | $200 | $121 |
| 3 | $300 | $133.10 |
| 6 | $600 | $177.16 |
| 12 | $1,200 | $313.84 |

En el proceso lineal, **se suma la misma cantidad** en cada paso: diferencia constante, tasa de cambio constante. En el exponencial, **se multiplica por el mismo factor** en cada paso: cada mes es 1.10 veces el anterior. La fórmula es `y = a · b^x`, donde `a` es el valor inicial y `b > 1` es el factor de crecimiento por unidad de tiempo (si `0 < b < 1`, decae).

El porcentaje se convierte en factor así: un aumento de 10 % equivale a multiplicar por `1 + 0.10 = 1.10`; una disminución de 5 % equivale a multiplicar por `1 − 0.05 = 0.95`. Un error común es sumar el porcentaje al total cada periodo; eso sería lineal, no exponencial.

A corto plazo, una exponencial puede parecer lenta y luego dispararse. A largo plazo, ninguna tasa lineal fija compite con una tasa porcentual positiva constante. Por eso conviene preguntar siempre: ¿me están sumando una cantidad fija o multiplicando por un factor?

## Construir e interpretar un modelo

Para modelar un fenómeno:

1. **Identifica variables y unidades:** ¿qué cambia con qué? Por ejemplo, tiempo en meses y saldo en pesos.
2. **Decide el patrón con datos:** ¿las diferencias son constantes (lineal) o los cocientes son constantes (exponencial)?
3. **Estima parámetros:** valor inicial y tasa o factor. Con dos puntos de una línea, calcula la pendiente; con dos puntos de una exponencial, divide los valores para estimar el factor por periodo.
4. **Escribe la fórmula y compruébala** con un valor conocido.
5. **Declara el dominio y los límites:** ¿hasta cuándo tiene sentido el modelo? ¿Qué supone (que la tasa no cambia, que no hay topes, que no hay factores externos)?

La [Práctica — funciones y crecimiento](practica-funciones-y-crecimiento.html) te pide hacer exactamente este recorrido con dos situaciones inventadas.

## Gráficas que engañan

Una gráfica es útil, pero puede distorsionar:

- **Eje vertical truncado:** si empieza en 95 en vez de 0, un cambio de 96 a 98 parece enorme.
- **Escalas distintas:** una gráfica con escala logarítmica es válida si se anuncia; sin aviso, puede confundir.
- **Pocos puntos:** unir dos puntos con una recta no demuestra que la relación sea lineal.
- **Extrapolar:** prolongar la línea más allá de los datos observados supone que el patrón continúa, algo que a veces falla (una población no crece sin límite indefinidamente).

Antes de aceptar una conclusión, mira los ejes, las unidades, el número de datos y si la gráfica muestra lo que el texto afirma.

## Cómo comprobar lo aprendido

- Con `y = 20 + 8k`, calcula el costo de 7 km e interpreta qué significan `20`, `8` y el resultado.
- Con los datos `(1, 3), (2, 6), (3, 12), (4, 24)`, decide si el patrón es lineal o exponencial, justifica con diferencias y cocientes, y escribe una fórmula posible.
- Un teléfono cuesta $8,000 y se deprecia 15 % anual. Escribe la fórmula y calcula el valor después de dos años.
- Explica con un ejemplo por qué una tasa de cambio promedio no describe necesariamente lo que ocurre entre los extremos.

## Preguntas para seguir explorando

- ¿Qué otras funciones conoces fuera de las lineales y exponenciales (cuadráticas, logarítmicas, periódicas)?
- ¿Cómo se relaciona la pendiente con el concepto de derivada que se estudia en cálculo?
- ¿Por qué los modelos de población suelen incorporar un límite máximo?

## Lo que esta ficha no resuelve

- No enseña a ajustar modelos estadísticos ni a calcular intervalos de confianza; para eso están [Probabilidad](probabilidad.html) y [Estadística descriptiva e inferencial](estadistica-descriptiva-e-inferencial.html).
- No cubre funciones trigonométricas, logarítmicas ni cálculo diferencial; las menciona como continuación.
- No valida datos reales ni emite recomendaciones financieras o sanitarias: los modelos deben alimentarse de datos verificados y revisarse con especialistas cuando las decisiones importan.
