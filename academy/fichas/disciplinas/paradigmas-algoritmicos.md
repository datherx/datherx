---
titulo: "Paradigmas algorítmicos: voraces, programación dinámica, vuelta atrás y compromisos espacio-tiempo"
slug: paradigmas-algoritmicos
tipo: disciplina
disciplina: Informática
tema: Estrategias de diseño de algoritmos, programación dinámica, backtracking y tradeoffs
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-30
resumen: Qué estrategias generales usan los algoritmos para resolver problemas complejos, cómo distinguir voraces, transformar y vencer, programación dinámica y vuelta atrás, por qué la memoización canjea memoria por tiempo y cómo razonar los compromisos espacio-tiempo sin magia.
prerrequisitos:
  - Haber leído Recursión y Complejidad algorítmica
  - Saber implementar funciones recursivas y usar listas y diccionarios
fundamentos:
  - Un paradigma algorítmico es un patrón de diseño que se adapta a muchos problemas
  - Los voraces toman la mejor opción local y solo garantizan óptimo con propiedades de intercambio demostrables
  - La programación dinámica combina subproblemas superpuestos y evita recalcularlos
  - La vuelta atrás explora decisiones y poda cuando una rama ya no puede cumplir las restricciones
  - Memorizar resultados es un compromiso tiempo-espacio clásico
relaciones:
  - prerrequisito:recursion
  - prerrequisito:complejidad-algoritmica
  - relacionado_con:busqueda-y-ordenamiento
  - relacionado_con:estructuras-de-datos-avanzadas
  - relacionado_con:complejidad-computacional-p-np
  - relacionado_con:agentes-y-busqueda-en-ia
  - relacionado_con:practica-complejidad
  - parte_de:informatica-mapa
fuentes:
  - MIT OpenCourseWare — «6.046J Design and Analysis of Algorithms» — https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/
  - Jeff Erickson — «Algorithms» — https://jeffe.cs.illinois.edu/teaching/algorithms/
  - GeeksforGeeks — «Dynamic Programming» — https://www.geeksforgeeks.org/dynamic-programming/
  - GeeksforGeeks — «Backtracking Algorithms» — https://www.geeksforgeeks.org/backtracking-algorithms/
  - Red Blob Games — «Introduction to the A* Algorithm» — https://www.redblobgames.com/pathfinding/a-star/introduction.html
  - Cormen, Leiserson, Rivest y Stein, «Introduction to Algorithms» (referencia bibliográfica, sin enlace)
limites:
  - Es una panorámica introductoria; no demuestra los teoremas de optimalidad de cada problema ni cubre programación dinámica avanzada sobre autómatas o árboles.
  - No trata algoritmos de aproximación, metaheurísticas, programación lineal ni complejidad paramétrica.
  - La vuelta atrás se muestra para problemas pequeños; no se analiza poda avanzada ni satisfacibilidad.
  - No sustituye la práctica de resolver problemas en un juez en línea ni la medición empírica de rendimiento.
---

## Qué es un paradigma algorítmico

Un **paradigma algorítmico** es una estrategia general para atacar problemas nuevos. No es una biblioteca ni una receta exacta: es una forma de mirar el problema que ayuda a decidir qué técnica probar. La mayoría de los algoritmos útiles se pueden entender como una de estas ideas, o como una combinación.

| Paradigma | Idea central | Ejemplos típicos | Cuidado principal |
|---|---|---|---|
| Fuerza bruta | Probar todas las posibilidades | Búsqueda exhaustiva, ordenamiento burbuja | Costo exponencial o cuadrático |
| Disminución y conquista | Reducir el problema hasta un caso base | Búsqueda binaria, exponenciación rápida | Demostrar que la reducción avanza |
| Dividir y vencer | Partir, resolver y mezclar | Merge sort, quicksort, máximos y mínimos | Mezclar cuesta trabajo |
| Voraz (*greedy*) | Tomar la mejor opción local | Selección de actividades, Huffman, mochila fraccionaria | No siempre da el óptimo |
| Transformar y vencer | Cambiar la representación o preprocesar | Búsqueda binaria, prefijos, ordenar antes de buscar | El costo de transformar puede comerse la ganancia |
| Programación dinámica | Reusar soluciones de subproblemas | Mochila 0/1, LCS, edición de cadenas | Memoria y orden de cálculo |
| Vuelta atrás (*backtracking*) | Probar decisiones y deshacer | N reinas, sudoku, laberintos | Poda insuficiente |
| Búsqueda heurística | Explorar guiado por una estimación | A*, greedy best-first | Heurística mal diseñada |

Ya conoces fuerza bruta, disminución y conquista, dividir y vencer (con `merge sort`) e iteración frente a recursión. Esta ficha se concentra en las estrategias que faltaban: **voraces**, **transformar y vencer**, **programación dinámica**, **vuelta atrás** y **compromisos espacio-tiempo**, con un puente a [Agentes y búsqueda en IA](agentes-y-busqueda-en-ia.html) para la parte heurística.

## Voraces: decidir lo mejor en cada paso

Un algoritmo **voraz** construye la solución pieza por pieza. En cada paso elige la opción que parece mejor localmente —la más barata, la más temprana, la que más cubre— sin reconsiderar lo ya decidido. Es rápido y simple, pero solo es correcto cuando el problema tiene dos propiedades:

- **Subestructura óptima:** una solución óptima del problema contiene soluciones óptimas de los subproblemas.
- **Propiedad de intercambio:** se puede reemplazar la primera decisión de una solución óptima por la decisión voraz sin empeorar el resultado.

**Selección de actividades:** dado un conjunto de actividades con inicio y fin, se quiere seleccionar el máximo número que no se solapen. La estrategia voraz correcta es ordenar por hora de fin y elegir la siguiente compatible lo antes posible. Ordenar por duración o por inicio falla.

```python
def max_actividades(intervalos):
    ordenados = sorted(intervalos, key=lambda par: par[1])
    elegidas = []
    ultimo_fin = float("-inf")
    for inicio, fin in ordenados:
        if inicio >= ultimo_fin:
            elegidas.append((inicio, fin))
            ultimo_fin = fin
    return elegidas

print(max_actividades([(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (6, 10)]))
# [(1, 4), (5, 7), (6, 10)]
```

**Mochila fraccionaria:** se puede fractionar el contenido de cada objeto. El voraz ordena por valor por unidad de peso y llena la mochila; es óptimo. En cambio, la **mochila 0/1** (no se puede fraccionar) no se resuelve con ese voraz: un objeto muy valioso y pesado puede bloquear dos ligeros. Para 0/1 hace falta programación dinámica. Este contraste es la lección: **un voraz parecido no demuestra que el tuyo sea correcto**.

Otros voraces clásicos son **Huffman** (árbol de codificación prefija para comprimir) y **Kruskal** (aristas más baratas sin ciclos). En ambos hay una demostración de intercambio detrás. Si no puedes explicar por qué la decisión local es segura, probablemente necesitas otra técnica.

## Transformar y vencer

**Transformar y vencer** cambia el problema original por otro equivalente más fácil. Ejemplos:

- **Preprocesar:** ordenar un arreglo para que después la búsqueda sea O(log n); construir una tabla de prefijos para responder sumas de rangos O(1).
- **Cambiar la representación:** convertir un número decimal a binario para aplicar propiedades de bits; pasar de lista de adyacencia a matriz si se consulta muchas veces la existencia de una arista.
- **Reducir a un problema conocido:** hallar la mediana convirtiéndola en selección; convertir un problema de caminos en BFS.
- **Invertir el orden:** recorrer de derecha a izquierda para acumular sufijos.

El costo de la transformación no se puede obviar: ordenar cuesta O(n log n) y solo compensa si se harán suficientes búsquedas. Si necesitas una transformación y no sabes cuántas operaciones harás encima, mide antes de optimizar.

## Programación dinámica: recordar para no repetir

La **programación dinámica (DP)** resuelve problemas combinando subproblemas. Se diferencia de dividir y vencer en que los subproblemas **se repiten**: si una función recursiva como la de Fibonacci vuelve a calcular el mismo valor muchísimas veces, la complejidad se dispara. DP calcula cada subproblema una sola vez y guarda su resultado.

Dos formas comunes:

1. **Memoización (top-down):** escribes la recursión natural y guardas cada resultado en un diccionario o tabla. Antes de calcular, revisas si ya existe.
2. **Tabulación (bottom-up):** llenas una tabla en orden creciente de tamaño, desde los casos base hasta el problema completo. Evita la pila de recursión y a veces ahorra memoria.

### Ejemplo 1: Fibonacci con y sin memoria

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib_memo(n):
    if n < 2:
        return n
    return fib_memo(n - 1) + fib_memo(n - 2)

def fib_tabla(n):
    if n < 2:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

print(fib_memo(50), fib_tabla(50))  # 12586269025 12586269025
```

Sin memoria, `fib(50)` haría más de mil millones de llamadas; con memoización o tabulación tarda milisegundos. La versión con tabla ni siquiera necesita guardar toda la serie: solo los dos últimos valores.

### Ejemplo 2: mochila 0/1

Tienes objetos con peso `w` y valor `v` y una mochila de capacidad `C`. Cada objeto se toma o no se toma. La tabla `dp[i][c]` guarda el mejor valor usando los primeros `i` objetos con capacidad `c`:

- Si no cabe `w[i-1]`, `dp[i][c] = dp[i-1][c]`.
- Si cabe, `dp[i][c] = max(dp[i-1][c], v[i-1] + dp[i-1][c - w[i-1]])`.

```python
def mochila_01(pesos, valores, capacidad):
    n = len(pesos)
    dp = [[0] * (capacidad + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for c in range(capacidad + 1):
            dp[i][c] = dp[i - 1][c]
            if pesos[i - 1] <= c:
                dp[i][c] = max(dp[i][c],
                               valores[i - 1] + dp[i - 1][c - pesos[i - 1]])
    return dp[n][capacidad]

print(mochila_01([2, 3, 4], [3, 4, 5], 5))  # 7
```

Costo: O(n·C) en tiempo y O(n·C) en memoria; se puede reducir a O(C) usando una fila y recorriendo capacidades de mayor a menor. Observa que el costo depende de la capacidad numérica, no solo de la cantidad de objetos: si `C` es enorme, esta DP deja de ser práctica.

### Ejemplo 3: subsecuencia común más larga (LCS)

Para dos cadenas, `lcs[i][j]` es la longitud de la LCS de los prefijos `a[:i]` y `b[:j]`. Si los últimos caracteres coinciden, `1 + lcs[i-1][j-1]`; si no, el máximo de `lcs[i-1][j]` y `lcs[i][j-1]`. Es el mismo tipo de tabla que usan `diff` y los correctores ortográficos para medir distancia de edición.

Las claves para reconocer un problema de DP son: **subestructura óptima** (la solución se arma con soluciones óptimas de partes), **subproblemas superpuestos** y un **estado** bien definido con unas pocas variables. Si el estado tiene demasiadas dimensiones o el valor de la tabla es enorme, la DP explota en tiempo o memoria.

## Vuelta atrás: explorar y deshacer

La **vuelta atrás** (*backtracking*) construye soluciones de forma incremental y retrocede cuando una decisión viola restricciones o ya no puede llevar a una solución completa. Es una búsqueda en el árbol de decisiones con poda: en el peor caso es exponencial, pero en problemas como sudoku o N reinas la poda lo hace viable para tamaños pequeños.

```python
def resolver_n_reinas(n):
    soluciones = []
    columnas, diag1, diag2 = set(), set(), set()

    def colocar(fila, tablero):
        if fila == n:
            soluciones.append(tablero[:])
            return
        for col in range(n):
            if col in columnas or (fila - col) in diag1 or (fila + col) in diag2:
                continue
            columnas.add(col); diag1.add(fila - col); diag2.add(fila + col)
            tablero.append(col)
            colocar(fila + 1, tablero)
            tablero.pop()
            columnas.remove(col); diag1.remove(fila - col); diag2.remove(fila + col)

    colocar(0, [])
    return soluciones

print(len(resolver_n_reinas(4)))  # 2
```

Las restricciones se verifican al colocar, no al final, y los conjuntos permiten saber en O(1) si una columna o diagonal ya está ocupada. Sin esa poda, se probarían `4^4 = 256` combinaciones; con ella, solo un puñado de ramas. La misma estructura aparece en sudoku, generación de permisos, empaquetado y resolución de laberintos.

## Búsqueda heurística y A* (puente)

Cuando el espacio de estados es grande y no hay una tabla de DP razonable, la búsqueda guiada por heurísticas explora solo una parte. Un algoritmo voraz de búsqueda (*greedy best-first*) elige el nodo con menor estimación al objetivo; **A*** combina el costo recorrido `g(n)` y la estimación restante `h(n)`: prioriza `f(n) = g(n) + h(n)`. Si `h` nunca sobreestima (es **admisible**), A* encuentra el camino óptimo. Esta idea se desarrolla con ejemplos en [Agentes y búsqueda en IA](agentes-y-busqueda-en-ia.html).

## Compromisos espacio-tiempo

Casi todas las técnicas anteriores cambian tiempo por memoria o al revés:

| Técnica | Tiempo | Memoria | Cuándo conviene |
|---|---|---|---|
| Recursión sin memoria | Exponencial | Pila de llamadas | Nunca si hay subproblemas repetidos |
| Memoización | Polinomial en estados | Alta (diccionario) | Pocos estados y necesitas rapidez |
| Tabulación | Polinomial | Tabla completa | Puedes llenar en orden y controlar memoria |
| Voraz | A menudo O(n log n) | Baja | Hay demostración de optimalidad |
| Vuelta atrás | Exponencial peor caso | Pila de decisiones | Restricciones fuertes y solución pequeña |
| Búsqueda heurística | Depende de `h` | Frontera de búsqueda | Espacio enorme y solución aceptable |

La regla práctica: **primero hazlo correcto, luego mídelo, después optimiza**. Si el problema es pequeño, la fuerza bruta o una solución simple puede ser más fácil de verificar. Si los datos crecen, identifica si hay subproblemas repetidos (DP), decisiones locales seguras (voraz) o restricciones que podar (backtracking). Y si el problema es NP-completo, revisa [Complejidad computacional: P, NP y NP-completos](complejidad-computacional-p-np.html): quizá no necesites la solución óptima, sino una aproximación o una heurística.

## Errores frecuentes

- **Aplicar un voraz sin demostrar la propiedad de intercambio.** Que funcione en dos ejemplos no lo hace correcto.
- **Confundir DP con recursión con memoización mal diseñada.** Si el estado no incluye todo lo que cambia el resultado, guardas respuestas equivocadas.
- **Olvidar el orden bottom-up.** En DP tabulada hay que calcular primero los estados pequeños.
- **No acotar la profundidad de la vuelta atrás.** Sin poda, un problema de 30 variables puede no terminar nunca.
- **Ignorar la memoria.** Una tabla de DP de 1000×1000×1000 no cabe en tu computadora aunque la fórmula sea correcta.
- **Optimizar antes de medir.** Un programa con DP elegante puede ser más lento que uno simple si el estado es enorme.

## Cómo comprobar lo aprendido

1. Modifica `max_actividades` para ordenar por duración y prueba con `[(1, 10), (2, 3), (4, 5)]`. ¿Cuántas actividades obtienes y cuántas debería devolver la solución óptima? Respuesta esperada: con duración elige `(2, 3)` y `(4, 5)` = 2; la óptima también es 2 en este caso, así que busca un contraejemplo como `[(1, 2), (2, 10), (3, 4)]` donde ordenar por duración no garantiza lo mismo que por fin.
2. Ejecuta `mochila_01([2, 3, 4], [3, 4, 5], 5)` y explica por qué el resultado es 7 y no 8. Respuesta esperada: los objetos de peso 3 y 4 suman 7 > 5; las combinaciones posibles son peso 2+3=5 con valor 7; no se pueden llevar los tres.
3. ¿Cuál es la diferencia entre memoización y tabulación? Da una ventaja de cada una. Respuesta esperada: memoización es top-down y solo calcula lo necesario, pero usa pila y diccionario; tabulación es bottom-up, sin pila, pero calcula toda la tabla.
4. Agrega una poda a `resolver_n_reinas` que detecte si las columnas libres restantes son insuficientes para las reinas que faltan. ¿Mejora el tiempo para n=8? Respuesta esperada: sí, reduce ramas aunque el árbol de 8 reinas ya es manejable.
5. Explica por qué A* con una heurística que sobreestima puede devolver un camino no óptimo. Respuesta esperada: la estimación hace que un camino peor parezca mejor y se descarte el óptimo antes de explorarlo.

## Lo que esta ficha no resuelve

- No es un curso completo de diseño de algoritmos ni cubre todas las técnicas de optimización combinatoria.
- No demuestra los teoremas de optimalidad ni analiza amortizaciones avanzadas.
- No enseña a resolver problemas de jueces en línea ni entrena para entrevistas técnicas.
- No sustituye la práctica de implementar, medir y comparar soluciones en una máquina real.

## Preguntas para seguir explorando

- ¿Qué problema cotidiano resolverías con un voraz y cómo comprobarías que la decisión local es segura?
- ¿Cómo decidirías entre memoización y tabulación si solo puedes usar 10 MB de memoria?
- ¿En qué caso la vuelta atrás con poda sigue siendo inviable y qué alternativa usarías?
- Si cambiaras el costo por unidad de una mochila fraccionaria, ¿seguiría siendo voraz la solución?
- ¿Qué relación hay entre la programación dinámica y el camino mínimo en un DAG?
