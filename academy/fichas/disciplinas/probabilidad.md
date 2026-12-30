---
titulo: "Probabilidad: azar, eventos y distribuciones"
slug: probabilidad
tipo: disciplina
disciplina: Matemáticas
tema: Espacios muestrales, probabilidad condicional, Bayes, variables aleatorias y distribuciones
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-29
resumen: Cómo se modela matemáticamente la incertidumbre: espacio muestral, reglas de probabilidad, independencia, probabilidad condicional, teorema de Bayes, variables aleatorias, esperanza, varianza y las distribuciones binomial y normal.
prerrequisitos:
  - Manejar fracciones, porcentajes y proporciones
  - Conocer la idea de conjunto y de experimento
fundamentos:
  - Un modelo de probabilidad asigna números entre 0 y 1 a los eventos de un espacio muestral
  - La probabilidad condicional actualiza creencias con información nueva
  - El teorema de Bayes relaciona probabilidad condicional en ambos sentidos
  - Una variable aleatoria resume un resultado numérico y tiene esperanza y varianza
  - Las distribuciones binomial y normal describen situaciones frecuentes y tienen supuestos
relaciones:
  - prerrequisito:razones-y-fracciones-equivalentes
  - relacionado_con:estadistica-descriptiva-e-inferencial
  - relacionado_con:practica-probabilidad-y-estadistica
  - relacionado_con:inteligencia-artificial-fundamentos
  - relacionado_con:complejidad-algoritmica
fuentes:
  - OpenStax — «Introductory Statistics 2e» — https://openstax.org/books/introductory-statistics-2e/pages/1-introduction
  - MIT OpenCourseWare — «18.05 Introduction to Probability and Statistics» — https://ocw.mit.edu/search/?q=18.05
  - NIST/SEMATECH — «e-Handbook of Statistical Methods» — https://www.itl.nist.gov/div898/handbook/
limites:
  - Es una introducción: no desarrolla cálculo de probabilidades continuas con integrales ni demostraciones formales de convergencia.
  - No cubre cadenas de Markov, procesos estocásticos ni estadística bayesiana avanzada.
  - Las distribuciones se presentan con intuición y fórmulas básicas; los supuestos de cada modelo importan y se resumen.
  - No enseña a usar software estadístico especializado.
---

## Para qué sirve la probabilidad

El azar no es solo ruido: es una forma de describir la incertidumbre con reglas. La probabilidad permite responder preguntas como «¿qué tan probable es que dos personas en un grupo compartan cumpleaños?», «si una prueba diagnóstica da positivo, ¿qué probabilidad hay de tener la enfermedad?» o «¿cuántos errores esperamos en un lote de producción?». También es la base de la estadística, del aprendizaje automático y de muchos algoritmos aleatorizados.

## Espacio muestral y eventos

Un **experimento aleatorio** es un proceso cuyo resultado no se conoce de antemano: lanzar un dado, elegir una persona al azar, medir el tiempo de respuesta de un servidor. El **espacio muestral** es el conjunto de resultados posibles. Un **evento** es un subconjunto del espacio muestral.

La probabilidad asigna a cada evento un número entre 0 y 1 con tres reglas: el evento seguro tiene probabilidad 1, la probabilidad de la unión de eventos disjuntos es la suma de sus probabilidades y la probabilidad del complemento es 1 menos la del evento. En espacios finitos equiprobables, la probabilidad es casos favorables entre casos posibles. Cuando los resultados no son igualmente probables —un dado cargado, una moneda con sesgo— hace falta asignar probabilidades con datos o supuestos.

## Probabilidad condicional e independencia

La **probabilidad condicional** P(A | B) es la probabilidad de A sabiendo que ocurrió B:

```text
P(A | B) = P(A ∩ B) / P(B)
```

Dos eventos son **independientes** si P(A | B) = P(A), es decir, saber que ocurrió B no cambia la probabilidad de A. La independencia es una hipótesis que se comprueba o se asume; no debe confundirse con eventos mutuamente excluyentes (que no pueden ocurrir a la vez). Confundir «no se pueden dar juntos» con «uno no afecta al otro» es un error frecuente.

## Teorema de Bayes

Bayes permite invertir una condicional:

```text
P(A | B) = P(B | A) · P(A) / P(B)
```

Ejemplo clásico: una enfermedad poco frecuente (1 de cada 1000 personas) y una prueba con 99 % de sensibilidad y 5 % de falsos positivos. Aunque la prueba parezca buena, un positivo puede tener una probabilidad sorprendentemente baja de ser verdadero porque la enfermedad es rara. Ese razonamiento es clave para leer pruebas médicas, filtros de spam, diagnósticos de fallos y evaluaciones de modelos.

## Variables aleatorias y sus medidas

Una **variable aleatoria** asigna un número a cada resultado. Puede ser discreta (número de caras al lanzar monedas) o continua (tiempo de espera, estatura). La **esperanza** es el promedio ponderado de los valores; la **varianza** mide cuánto se dispersan respecto a la esperanza, y su raíz cuadrada es la desviación estándar.

| Distribución | Modela | Parámetros | Ejemplo |
|---|---|---|---|
| Bernoulli | Un sí/no con probabilidad p | p | Una moneda, una pieza defectuosa |
| Binomial | Número de éxitos en n intentos independientes | n, p | Aciertos en 10 preguntas |
| Normal | Suma de muchos efectos pequeños | media, desviación | Estaturas, errores de medición |
| Poisson | Conteo de eventos raros en un intervalo | λ | Llegadas por minuto, fallos por mes |

La **distribución binomial** aparece cuando hay n ensayos independientes con la misma probabilidad de éxito. La **distribución normal** es la curva de campana: muchos fenómenos se aproximan a ella cuando son resultado de muchas causas pequeñas, y su forma queda descrita por la media y la desviación estándar (regla empírica: ~68 % a una desviación, ~95 % a dos). No todo es normal: ingresos, tiempos de espera y tamaños de archivo suelen ser asimétricos.

## Ley de los grandes números y simulación

La **ley de los grandes números** dice que, al repetir un experimento independiente muchas veces, la frecuencia relativa observada tiende a acercarse a la probabilidad teórica. Eso no significa que las rachas no existan: con 1000 lanzamientos puede haber varias caras seguidas. La simulación por computadora permite estimar probabilidades y ver la variabilidad muestral sin fórmulas complicadas; la [Práctica — probabilidad y estadística](practica-probabilidad-y-estadistica.html) lo hace con dados y monedas.

## Lo que esta ficha no resuelve

- No es un curso de cálculo de probabilidades ni cubre variables continuas con integrales.
- No desarrolla cadenas de Markov, procesos estocásticos ni métodos bayesianos avanzados.
- No reemplaza la estadística inferencial: aquí se presentan las herramientas, no el procedimiento completo de estimación y pruebas.
- Las fórmulas de distribuciones se usan con supuestos; esta ficha no los demuestra.

## Preguntas para seguir explorando

- Si lanzas dos dados, ¿la suma 7 es más probable que la suma 2? ¿Por qué?
- ¿Por qué un resultado positivo en una prueba rara puede ser falso positivo con alta probabilidad?
- ¿Qué diferencia hay entre esperanza y valor más probable?
- ¿Por qué la distribución normal no sirve para modelar todos los datos?
