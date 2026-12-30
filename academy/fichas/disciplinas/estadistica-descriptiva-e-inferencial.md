---
titulo: "Estadística descriptiva e inferencial: resumir datos y decidir con incertidumbre"
slug: estadistica-descriptiva-e-inferencial
tipo: disciplina
disciplina: Matemáticas
tema: Población, muestra, medidas de resumen, estimación, intervalos de confianza y pruebas de hipótesis
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-29
resumen: Cómo resumir un conjunto de datos sin engañar, cómo se distingue una población de una muestra, qué significa estimar con intervalos de confianza y cómo interpretar una prueba de hipótesis sin caer en errores comunes.
prerrequisitos:
  - Haber leído Probabilidad
  - Saber calcular porcentajes y promedios
fundamentos:
  - La estadística descriptiva resume datos; la inferencial generaliza con incertidumbre
  - Una muestra sesgada no se arregla con más datos
  - Media, mediana y desviación estándar describen centro y dispersión
  - Un intervalo de confianza expresa una gama plausible de valores del parámetro
  - El p-valor no es la probabilidad de que la hipótesis sea cierta
relaciones:
  - prerrequisito:probabilidad
  - relacionado_con:practica-probabilidad-y-estadistica
  - relacionado_con:investigar-y-verificar
  - relacionado_con:inteligencia-artificial-fundamentos
  - relacionado_con:datos-y-ciclo-de-vida
  - relacionado_con:metodos-de-investigacion-cuantitativos-y-cualitativos
fuentes:
  - OpenStax — «Introductory Statistics 2e» — https://openstax.org/books/introductory-statistics-2e/pages/1-introduction
  - OpenIntro — «OpenIntro Statistics» — https://www.openintro.org/book/os/
  - NIST/SEMATECH — «e-Handbook of Statistical Methods» — https://www.itl.nist.gov/div898/handbook/
  - American Statistical Association — «Statement on Statistical Significance and P-Values» — https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf
limites:
  - Es una introducción: no cubre ANOVA, regresión múltiple ni series de tiempo.
  - No demuestra teoremas de inferencia ni la distribución de los estimadores.
  - No enseña a usar R, Python estadístico ni SPSS; los conceptos se pueden aplicar con cualquier herramienta.
  - No basta para analizar un estudio real sin revisar su diseño y sus datos.
---

## Describir antes de inferir

La **estadística descriptiva** organiza y resume los datos observados: cuántos hay, cómo se distribuyen, dónde está el centro y cuánto varían. La **estadística inferencial** va más allá: a partir de una **muestra** hace afirmaciones sobre una **población** con un nivel de incertidumbre. La primera es casi siempre un paso previo de la segunda; mirar los datos antes de calcular pruebas evita errores.

## Población, muestra y muestreo

La **población** es el conjunto completo que interesa (todos los estudiantes de una universidad, todas las piezas producidas hoy); la **muestra** es el subconjunto que se mide. Una muestra **representativa** reproduce las características relevantes de la población. El **muestreo aleatorio simple** da a cada miembro la misma probabilidad de ser elegido; el **estratificado** divide en grupos y muestrea dentro de cada uno; el **por conglomerados** elige grupos completos; el **de conveniencia** toma a quien esté disponible y suele ser sesgado.

Un sesgo de selección no se corrige aumentando el tamaño de la muestra: una encuesta en línea entre seguidores de una cuenta no representa a toda la ciudad, aunque tenga 100 000 respuestas. El **sesgo de no respuesta** y el **sesgo de pregunta** también deforman los resultados.

## Medidas de tendencia central y dispersión

La **media** suma y divide entre n; la **mediana** es el valor central al ordenar; la **moda** es el valor más frecuente. La media es sensible a valores extremos; la mediana es robusta. Si una empresa reporta «salario promedio» pero hay un director con sueldo enorme, la mediana describe mejor al trabajador típico.

La **varianza** promedia las desviaciones al cuadrado respecto a la media; la **desviación estándar** es su raíz y queda en las mismas unidades que los datos. Los **cuartiles** dividen los datos en cuatro partes y el **rango intercuartílico** mide la dispersión central. Dos grupos pueden tener la misma media y ser muy distintos: uno con calificaciones 8,8,8 y otro con 10,8,6.

| Medida | Qué responde | Sensible a extremos |
|---|---|---|
| Media | Centro aritmético | Sí |
| Mediana | Valor central | Poco |
| Desviación estándar | Dispersión típica | Sí |
| Rango intercuartílico | Dispersión del 50 % central | Poco |

## Visualización y resúmenes honestos

Un histograma, un diagrama de caja o un gráfico de dispersión muestran lo que un promedio oculta: distribuciones bimodales, valores atípicos, relaciones no lineales. Un eje vertical truncado puede exagerar diferencias pequeñas; un gráfico de pastel con demasiadas categorías confunde. La regla es simple: el gráfico debe mostrar la variación real y declarar sus escalas.

## Estimación e intervalos de confianza

Un **estimador puntual** es un número calculado con la muestra (por ejemplo, la media muestral) que estima un parámetro poblacional. Como la muestra varía, el estimador también varía: su **error estándar** mide esa variabilidad. Un **intervalo de confianza** al 95 % da un rango de valores plausibles para el parámetro, calculado con un método que acierta en el 95 % de las muestras si se repite el procedimiento. No significa que el parámetro tenga 95 % de probabilidad de estar en ese rango concreto: el parámetro es fijo y el intervalo es aleatorio.

Un intervalo amplio indica poca precisión; reducirlo requiere más datos, menos variabilidad o aceptar menos confianza. El tamaño del efecto —cuánto cambia, no solo si es detectable— suele importar más que la significancia.

## Pruebas de hipótesis y p-valor

En una prueba de hipótesis se plantea una **hipótesis nula** (por ejemplo, no hay diferencia entre dos tratamientos) y una alternativa. El **p-valor** es la probabilidad de observar un resultado tan extremo o más que el obtenido si la hipótesis nula fuera cierta. Un p-valor pequeño sugiere que los datos serían raros bajo la nula, pero no mide el tamaño del efecto ni la probabilidad de que la hipótesis sea verdadera. El umbral de 0.05 es una convención, no una ley natural.

Errores frecuentes: comparar muchos grupos y elegir el significativo, confundir significancia estadística con relevancia práctica, y presentar correlación como causalidad. Para afirmar causalidad hace falta un diseño adecuado (experimento aleatorizado, controles, instrumentos) o evidencia convergente. La **replicación** y la transparencia sobre cuántas pruebas se hicieron son parte del método.

## Lo que esta ficha no resuelve

- No cubre modelos de regresión, ANOVA, series de tiempo ni aprendizaje estadístico.
- No es un manual de software ni de diseño experimental completo.
- No permite auditar por sí sola un estudio publicado: hay que revisar muestreo, mediciones y análisis.
- No sustituye la consulta con una persona especialista en estadística cuando el estudio es complejo.

## Preguntas para seguir explorando

- ¿Por qué un promedio de ingresos puede dar una imagen falsa de la población?
- ¿Qué significa exactamente un intervalo de confianza del 95 %?
- Si un estudio no encuentra diferencia significativa, ¿prueba que no hay efecto?
- ¿Cómo distinguirías una correlación de una relación causal en un ejemplo cotidiano?
