---
titulo: "Álgebra lineal para computación: vectores, matrices y transformaciones"
slug: algebra-lineal-para-computacion
tipo: disciplina
disciplina: Matemáticas
tema: Vectores, matrices, sistemas Ax=b, transformaciones lineales, valores propios y aplicaciones
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-29
resumen: Qué son los vectores y matrices, cómo se resuelven sistemas de ecuaciones lineales, qué significa interpretar Ax=b geométricamente y cómo el álgebra lineal sostiene gráficos, búsqueda, aprendizaje automático y procesamiento de datos.
prerrequisitos:
  - Manejar operaciones aritméticas y ecuaciones lineales sencillas
  - Conocer la idea de función
fundamentos:
  - Un vector es una lista ordenada de números con operaciones de suma y escala
  - Una matriz representa una transformación lineal y un sistema de ecuaciones
  - Resolver Ax=b es encontrar los vectores que la transformación lleva a b
  - La independencia, el rango y el determinante describen la información de una matriz
  - Valores propios, SVD y productos matriciales aparecen en gráficos y aprendizaje automático
relaciones:
  - relacionado_con:graficos-e-interaccion
  - relacionado_con:inteligencia-artificial-fundamentos
  - relacionado_con:probabilidad
  - relacionado_con:arboles-y-grafos
  - relacionado_con:programacion-paralela
  - relacionado_con:razones-y-fracciones-equivalentes
fuentes:
  - MIT OpenCourseWare — «18.06 Linear Algebra» — https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/
  - 3Blue1Brown — «Essence of Linear Algebra» (serie de video) — https://www.3blue1brown.com/topics/linear-algebra
  - SciPy/NumPy — «Linear algebra» — https://numpy.org/doc/stable/reference/routines.linalg.html
limites:
  - Es una introducción conceptual; no exige cálculo diferencial ni demostraciones formales de álgebra lineal.
  - No cubre espacios vectoriales abstractos, diagonalización completa ni análisis numérico avanzado.
  - No enseña a programar álgebra lineal con NumPy en profundidad; se mencionan ejemplos.
  - Las aplicaciones se presentan como panorama, sin derivar los algoritmos de cada una.
---

## Vectores: listas con geometría

Un **vector** es una lista ordenada de números, como (3, 4) o (1, -2, 0.5). Se puede ver como un punto o como una flecha desde el origen. Se suman componente a componente y se multiplican por un número (**escalar**). En programación un vector es un arreglo; en estadística, una observación con varias variables; en gráficos, una posición o una dirección.

El **producto punto** de dos vectores suma los productos de sus componentes. Si es cero, los vectores son perpendiculares; si es positivo, apuntan en una dirección parecida. La **norma** mide su longitud. El producto punto permite calcular ángulos, proyecciones y similitud entre documentos: dos vectores de palabras que apuntan en la misma dirección representan textos parecidos.

## Matrices y operaciones

Una **matriz** es una tabla de números. Se suma entrada por entrada y se multiplica por un escalar. El producto de matrices A·B combina filas de A con columnas de B: puede verse como aplicar primero la transformación B y luego A. El producto no es conmutativo: A·B y B·A pueden ser distintos. La **transpuesta** intercambia filas y columnas.

Una matriz puede representar:

- un sistema de ecuaciones lineales (cada fila es una ecuación);
- una transformación geométrica (rotar, escalar, reflejar, proyectar);
- una tabla de datos (filas por observaciones, columnas por variables);
- las conexiones de un grafo (matriz de adyacencia);
- los pesos de una capa de red neuronal.

## Sistemas Ax=b y eliminación gaussiana

El sistema de ecuaciones

```text
2x + y = 5
x - y = 1
```

se escribe como A·x = b, con A = [[2, 1], [1, -1]], x = (x, y) y b = (5, 1). La **eliminación gaussiana** transforma la matriz en una forma escalonada mediante operaciones entre filas, y luego se resuelve por sustitución hacia atrás. El algoritmo es la base de muchos solucionadores numéricos y sirve para entender cuándo un sistema tiene solución única, infinitas soluciones o ninguna.

Geométricamente, A·x = b pregunta qué vector x, al aplicarle la transformación A, cae en b. Si A aplana el plano (por ejemplo, proyecta todo sobre una línea), puede no existir solución para algunos b o existir infinitas.

## Independencia, rango y determinante

Un conjunto de vectores es **linealmente independiente** si ninguno se puede escribir como combinación de los otros. El **rango** de una matriz es el número de direcciones independientes que conserva; si el rango es menor que el número de columnas, la matriz «pierde información» y no es invertible. El **determinante** mide el factor de escala de áreas o volúmenes bajo la transformación; si es cero, la transformación colapsa alguna dirección.

La **matriz inversa** A⁻¹ deshace la transformación cuando existe. En la práctica no siempre se calcula: resolver Ax=b directamente suele ser más estable y más rápido que invertir A.

## Valores propios y SVD

Un **valor propio** de A es un número λ para el que existe un vector v no nulo con A·v = λ·v. Es decir, hay direcciones que la transformación solo estira o encoge, sin girarlas. Los **vectores propios** son esas direcciones. Aparecen en vibraciones, dinámicas de poblaciones, páginas web (PageRank) y análisis de componentes principales.

La **descomposición en valores singulares (SVD)** factoriza cualquier matriz en rotaciones y escalados. Sirve para comprimir imágenes, recomendar películas, reducir dimensionalidad y resolver sistemas mal condicionados. No hace falta dominar su demostración para entender su utilidad: descompone un problema complicado en piezas simples.

## Dónde se usa en computación

En **gráficos**, las transformaciones de modelos, cámaras y luces se hacen con matrices 4×4. En **aprendizaje automático**, cada ejemplo es un vector de características y las capas lineales multiplican por matrices de pesos; el álgebra lineal explica por qué la multiplicación de matrices es la operación dominante en el entrenamiento. En **búsqueda y recomendación**, el producto punto mide similitud. En **redes**, la teoría espectral ayuda a analizar conectividad. Y en **cálculo numérico**, las técnicas para resolver sistemas grandes son un campo propio.

## Lo que esta ficha no resuelve

- No cubre demostraciones formales de espacios vectoriales, bases ni diagonalización.
- No desarrolla análisis numérico, estabilidad, descomposición QR ni métodos iterativos.
- No enseña a programar con NumPy/SciPy ni a optimizar operaciones matriciales.
- No deriva los algoritmos de aprendizaje automático que usan estas herramientas.

## Preguntas para seguir explorando

- ¿Por qué el producto de matrices no es conmutativo? Da un ejemplo geométrico.
- ¿Qué significa que una matriz tenga determinante cero?
- ¿Por qué el producto punto sirve para medir similitud entre textos?
- ¿Cómo se relaciona SVD con comprimir una imagen?
