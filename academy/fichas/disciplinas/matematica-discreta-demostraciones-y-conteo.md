---
titulo: "Matemática discreta: demostraciones, conteo combinatorio y cardinalidad"
slug: matematica-discreta-demostraciones-y-conteo
tipo: disciplina
disciplina: Matemáticas
tema: Métodos de demostración, inducción, combinatoria y cardinalidad para computación
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo se demuestra una afirmación matemática con métodos directos, contrapositiva, contradicción e inducción, cómo contar configuraciones con permutaciones, combinaciones e inclusión-exclusión, y qué significa que dos conjuntos infinitos tengan distinto tamaño según Cantor.
prerrequisitos:
  - Manejar conjuntos, funciones y operaciones básicas de lógica proposicional
  - Saber leer una fórmula con cuantificadores y una demostración algebraica sencilla
fundamentos:
  - Una demostración es una cadena de pasos justificados que establece una verdad matemática
  - La inducción prueba una base y un paso inductivo para todos los naturales
  - La reducción al absurdo supone lo contrario y llega a una contradicción
  - Las reglas de suma, producto y el principio del palomar resuelven problemas de conteo
  - Hay conjuntos infinitos contables y no contables; no todos los infinitos tienen el mismo tamaño
relaciones:
  - prerrequisito:colecciones-basicas
  - prerrequisito:modelos-formales-de-computo
  - relacionado_con:probabilidad
  - relacionado_con:complejidad-algoritmica
  - relacionado_con:complejidad-computacional-p-np
  - relacionado_con:paradigmas-algoritmicos
  - relacionado_con:estructuras-de-datos-avanzadas
fuentes:
  - MIT OpenCourseWare — «6.042J Mathematics for Computer Science» — https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/
  - MIT — «Mathematics for Computer Science» (libro de Lehman, Leighton y Meyer) — https://courses.csail.mit.edu/6.042/spring18/mcs.pdf
  - LibreTexts — «Discrete Mathematics» — https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics
  - Stanford Encyclopedia of Philosophy — «The Continuum Hypothesis» — https://plato.stanford.edu/entries/continuum-hypothesis/
  - Rosen, «Discrete Mathematics and Its Applications» (referencia bibliográfica, sin enlace)
limites:
  - Es una introducción práctica; no sustituye un curso completo de lógica matemática, teoría de conjuntos ni combinatoria avanzada.
  - No cubre cuantificadores formales, deducción natural, axiomas de ZFC ni independencia.
  - No demuestra la cardinalidad de todos los conjuntos infinitos ni trata hipótesis del continuo.
  - Los ejercicios son de complejidad moderada y no preparan para olimpiadas ni investigación.
---

## Para qué sirve demostrar

En programación se escribe un algoritmo y se prueba con ejemplos. En matemática discreta se da el paso siguiente: **demostrar** que una afirmación vale para todos los casos, no solo para los probados. Esa habilidad se usa para justificar la correctitud de un algoritmo, el costo de una estructura de datos, la imposibilidad de una solución o la seguridad de un protocolo.

Una **afirmación** matemática puede ser universal («para todo entero n, ...») o existencial («existe al menos un...»). Una **demostración** es una secuencia finita de pasos donde cada uno se sigue de definiciones, axiomas o resultados ya demostrados. Un contraejemplo refuta una afirmación universal: basta un caso donde falle. Las conjeturas son afirmaciones que se creen ciertas pero aún no se han demostrado.

## Métodos de demostración

### Demostración directa

Para probar «si P entonces Q», se supone P y se deduce Q mediante definiciones y álgebra. Ejemplo: si n es par, entonces n² es par. Si `n = 2k`, entonces `n² = 4k² = 2(2k²)`, que es par.

### Contrapositiva

«Si P entonces Q» es lógicamente equivalente a «si no Q entonces no P». A veces la contrapositiva es más fácil. Ejemplo: si n² es par, entonces n es par. Suponemos n impar (`n = 2k + 1`), entonces `n² = 4k² + 4k + 1`, que es impar. Por contrapositiva, si n² es par, n debe ser par.

### Contradicción

Para probar P, se supone que no P y se deriva una contradicción. Ejemplo clásico: √2 es racional lleva a que una fracción irreducible `a/b` cumple `a² = 2b²`; entonces a es par, b es par, contradiciendo que la fracción era irreducible. Por tanto √2 no es racional.

### Demostración por casos

Se divide el universo en casos exhaustivos y se prueba cada uno. Ejemplo: para todo entero n, `n² + n` es par. Si n es par, n² es par y la suma es par; si n es impar, n² es impar y la suma de dos impares es par.

### Inducción matemática

Para probar que una propiedad P(n) vale para todo natural n ≥ n₀:

1. **Base:** verificar P(n₀) (y a veces algunos casos iniciales).
2. **Paso inductivo:** suponer P(k) para un k ≥ n₀ arbitrario (hipótesis inductiva) y demostrar P(k+1).
3. **Conclusión:** por el principio de inducción, P(n) vale para todo n ≥ n₀.

Ejemplo: `1 + 2 + ... + n = n(n+1)/2`. Base n=1: `1 = 1·2/2`. Paso: si vale para k, entonces la suma hasta k+1 es `k(k+1)/2 + (k+1) = (k+1)(k+2)/2`, que es la fórmula para k+1.

La **inducción fuerte** supone P(j) para todos los j < k y prueba P(k); es útil cuando el paso necesita varios casos anteriores (como en la descomposición de enteros en primos o en árboles). La **inducción estructural** aplica la misma idea a definiciones recursivas: árboles, fórmulas bien formadas, listas.

La inducción no es un adorno: es la herramienta para demostrar que un invariante de ciclo se conserva, que una función recursiva termina y que una recurrencia tiene la solución que proponemos.

## Conteo combinatorio

Contar no es solo un pasatiempo: sirve para analizar complejidad (¿cuántas cadenas hay de longitud n?), probabilidades (¿cuántos casos favorables?), contraseñas (espacio de búsqueda) y protocolos.

### Reglas básicas

- **Regla de la suma:** si una tarea se puede hacer de `m` maneras excluyentes o de `n` maneras distintas, hay `m + n` maneras.
- **Regla del producto:** si una tarea consiste en elegir una opción de `m` y luego otra de `n`, hay `m · n` maneras.
- **Principio de inclusión-exclusión:** `|A ∪ B| = |A| + |B| - |A ∩ B|`; para tres conjuntos se suma y resta alternadamente. Se usa para contar cadenas que cumplen «al menos una» condición.

### Permutaciones y combinaciones

- **Permutaciones de n objetos distintos:** `n!` órdenes posibles.
- **Permutaciones de k objetos tomados de n:** `P(n, k) = n! / (n-k)!`.
- **Combinaciones de k objetos tomados de n:** `C(n, k) = n! / (k! (n-k)!)`, también escrito `binom(n, k)`. El orden no importa.
- **Permutaciones con repetición:** si hay `n` objetos con `n₁, n₂, ...` repetidos, hay `n! / (n₁! n₂! ...)` arreglos distintos.

Ejemplo: un comité de 3 personas de un grupo de 10 se cuenta con `C(10,3) = 120`; si además se elige presidente, secretario y vocal, hay `P(10,3) = 720`.

### Principio del palomar

Si se distribuyen `n + 1` objetos en `n` cajas, al menos una caja recibe dos objetos. Parece trivial, pero demuestra resultados sorprendentes:

- En cualquier grupo de 13 personas hay dos que cumplen años el mismo mes.
- En una función de un conjunto de `n+1` elementos a uno de `n`, no puede ser inyectiva.
- En cadenas de bits de longitud n hay `2ⁿ` posibilidades; entre `2ⁿ + 1` cadenas, dos son iguales.

El palomar es una herramienta de existencia: dice que algo pasa, no cuál.

### Coeficientes binomiales y el triángulo de Pascal

El binomio `(a + b)ⁿ` se expande con coeficientes `C(n, k)`; el triángulo de Pascal organiza esos valores con la recurrencia `C(n, k) = C(n-1, k-1) + C(n-1, k)`. La suma de todos los coeficientes es `2ⁿ`, que cuenta todos los subconjuntos de un conjunto de n elementos. El binomio también aparece en el análisis de probabilidad binomial y en el conteo de caminos en una cuadrícula.

## Cardinalidad: tamaños de infinito

Para conjuntos finitos, dos conjuntos tienen el mismo tamaño si existe una **biyección** (correspondencia uno a uno) entre ellos. Cantor extendió esa idea a conjuntos infinitos:

- Un conjunto es **contable** si es finito o si existe una biyección con los naturales ℕ. Los enteros ℤ y los racionales ℚ son contables (se pueden enumerar en una tabla diagonal).
- Un conjunto es **no contable** si no existe tal biyección. Los reales ℝ son no contables: el argumento diagonal de Cantor construye un real que difiere de cada uno de una lista supuestamente completa.

Consecuencias:

- Hay distintos «tamaños» de infinito: `|ℕ| < |ℝ|`.
- El conjunto de todos los programas (cadenas finitas sobre un alfabeto finito) es contable, pero el conjunto de todas las funciones de ℕ a ℕ no lo es. Por eso hay funciones que ningún programa puede calcular: los programas son contables y las funciones no.
- El argumento diagonal reaparece en la **indecidibilidad** del problema de la parada y en la jerarquía de lenguajes de [Modelos formales de cómputo](modelos-formales-de-computo.html).

La cardinalidad conecta la matemática discreta con los límites de la computación: el infinito contable alcanza para describir programas, pero no para describir todas las funciones. No todo lo que existe matemáticamente es computable.

## Relación con la computación

- **Análisis de algoritmos:** las recurrencias se resuelven por inducción o con métodos como el teorema maestro; contar operaciones da las fórmulas de complejidad.
- **Estructuras de datos:** los árboles binarios, los grafos y las tablas hash se analizan con conteo y con inducción estructural.
- **Probabilidad:** las combinaciones y permutaciones calculan espacios muestrales; `C(n,k)/2ⁿ` es la probabilidad de obtener k caras en n volados.
- **Criptografía:** el tamaño del espacio de claves y los cumpleaños justifican por qué una clave de 128 bits es inalcanzable y por qué los hashes de 256 bits resisten colisiones.
- **Teoría de la computación:** la cardinalidad y el argumento diagonal prueban la existencia de problemas no decidibles y no contables.

## Errores frecuentes

- **Verificar solo la base o solo el paso inductivo.** La inducción necesita ambos.
- **Usar la hipótesis inductiva sin decir que se usa.** En el paso se supone P(k) para k arbitrario; si se supone P(k+1) se está asumiendo lo que se quiere probar.
- **Confundir permutaciones con combinaciones.** Si el orden importa, es permutación; si no, combinación.
- **Aplicar el palomar sin definir bien cajas y objetos.** Si se solapan las categorías, la conclusión no se sigue.
- **Decir que todos los infinitos son iguales.** ℕ y ℝ no tienen la misma cardinalidad.
- **Contar de más y no restar intersecciones.** La inclusión-exclusión evita contar dos veces.

## Cómo comprobar lo aprendido

1. Demuestra por inducción que `1² + 2² + ... + n² = n(n+1)(2n+1)/6`. Respuesta esperada: base n=1; paso sumando `(k+1)²` y simplificando hasta la fórmula para k+1.
2. ¿Cuántas claves de 8 caracteres se pueden formar con 26 letras minúsculas si se permiten repeticiones? ¿Y si no se permiten? Respuesta esperada: con repetición `26⁸`; sin repetición `P(26,8)`.
3. En un grupo de 367 personas, ¿por qué hay al menos dos con el mismo cumpleaños? Respuesta esperada: hay 366 fechas posibles (incluido el 29 de febrero como caso máximo); con 367 personas y 366 cajas, el palomar garantiza una repetición.
4. Explica con el argumento diagonal por qué los reales entre 0 y 1 no son contables. Respuesta esperada: cualquier lista de decimales se puede refutar construyendo un número que difiera en la posición n del n-ésimo número; ese número no está en la lista.
5. ¿Por qué el conjunto de todos los programas de Python es contable? Respuesta esperada: cada programa es una cadena finita sobre un alfabeto finito; las cadenas finitas se pueden enumerar por longitud y orden lexicográfico.
6. Usa inclusión-exclusión para contar números del 1 al 100 divisibles por 3 o por 5. Respuesta esperada: 33 + 20 - 6 = 47 (los divisibles por 15 son 6).

## Lo que esta ficha no resuelve

- No es un curso formal de lógica ni cubre deducción natural, completitud o teoría de modelos.
- No desarrolla combinatoria avanzada (funciones generadoras, diseño de experimentos, matroides).
- No demuestra la existencia de cardinales mayores que el continuo ni la hipótesis del continuo.
- No sustituye la práctica de demostrar; leer demostraciones no enseña a producirlas sin escribir.

## Preguntas para seguir explorando

- ¿Por qué el principio de inducción es equivalente al principio del buen orden?
- ¿Cuántas funciones existen de un conjunto de 3 elementos a uno de 5? ¿Y relaciones?
- ¿Qué problema de tu área de estudio se demostraría con el palomar?
- ¿Cómo usarías una biyección para demostrar que dos lenguajes tienen el mismo cardinal?
- ¿Por qué la diagonalización de Cantor también sirve para demostrar que hay problemas no decidibles?
