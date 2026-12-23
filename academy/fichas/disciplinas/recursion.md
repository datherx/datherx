---
titulo: "Recursión: funciones que se llaman a sí mismas"
slug: recursion
tipo: disciplina
disciplina: Informática
tema: Caso base, pila de llamadas, recursión y memoización
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-22
resumen: Cómo resolver problemas dividiéndolos en versiones más pequeñas de sí mismos, cómo sigue Python la pila de llamadas y cómo evitar recursión sin fin o repetida de más.
prerrequisitos:
  - Saber definir funciones con parámetros y return
  - Escribir condicionales y ciclos
  - Entender cómo se cuenta el costo de un algoritmo
fundamentos:
  - Una función recursiva necesita un caso base y un caso recursivo que avance hacia él
  - Cada llamada activa crea un marco en la pila de llamadas
  - Sin caso base o sin reducción del problema se produce recursión infinita
  - Algunos problemas se expresan de forma natural de manera recursiva, como árboles y divide y vencerás
  - La memoización evita recalcular subproblemas repetidos
relaciones:
  - prerrequisito:funciones-y-modularidad
  - prerrequisito:control-de-flujo
  - prerrequisito:complejidad-algoritmica
  - parte_de:informatica-mapa
  - relacionado_con:arboles-y-grafos
  - relacionado_con:practica-estructuras
  - relacionado_con:paradigmas-de-programacion
fuentes:
  - Allen Downey — Think Python (3.ª edición) — https://allendowney.github.io/ThinkPython/
  - Allen Downey — «Conditionals and Recursion» (Think Python) — https://allendowney.github.io/ThinkPython/chap05.html
  - Miller y Ranum — Problem Solving with Algorithms and Data Structures using Python (Runestone Academy) — https://runestone.academy/ns/books/published/pythonds/index.html
  - Pat Morin — Open Data Structures (edición Python) — https://opendatastructures.org/
  - Python Software Foundation — «sys — System-specific parameters and functions» — https://docs.python.org/es/3/library/sys.html
limites:
  - Cubre recursión directa y memoización básica; no trata recursión mutua, recursión de cola optimizada ni técnicas avanzadas de programación dinámica.
  - Python no optimiza llamadas recursivas en cola y tiene un límite de profundidad; otros lenguajes y compiladores se comportan distinto.
  - Se explica `sys.getrecursionlimit()` como dato del entorno, pero no se recomienda subir el límite para “arreglar” una recursión mal diseñada.
  - Los ejemplos son pequeños y didácticos; para producción conviene considerar iteración, tamaño de pila y costo de crear muchas estructuras.
---

## Objetivo de aprendizaje

Al terminar podrás escribir funciones recursivas con caso base y caso recursivo, dibujar la pila de llamadas de una ejecución pequeña, transformar un cálculo recursivo repetido en uno memoizado y decidir cuándo conviene usar iteración en lugar de recursión.

## Qué es la recursión

Una función es **recursiva** cuando se llama a sí misma para resolver un problema, pero con una entrada más pequeña o más cercana a un caso sencillo. La estructura clásica tiene dos partes:

- **Caso base:** la situación más simple, que se responde directamente sin volver a llamar a la función.
- **Caso recursivo:** la función se llama con una versión reducida del problema y usa ese resultado para construir el suyo.

```python
def factorial(n):
    if n < 0:
        raise ValueError("n no puede ser negativo")
    if n == 0:          # caso base
        return 1
    return n * factorial(n - 1)   # caso recursivo
```

Prueba algunos valores:

```python
print(factorial(0))   # 1
print(factorial(1))   # 1
print(factorial(5))   # 120
```

`factorial(5)` se convierte en `5 * factorial(4)`, que se convierte en `4 * factorial(3)`, y así hasta `factorial(0)`, que devuelve `1`. Luego los resultados se multiplican de regreso: `1 * 2 * 3 * 4 * 5 = 120`.

## La pila de llamadas

Cada vez que una función llama a otra, Python guarda un **marco** con sus variables locales y el punto al que debe volver. Esa pila de marcos se llama **pila de llamadas** (*call stack*).

Para `factorial(3)` la pila crece y luego se vacía:

| Momento | Pila de llamadas (de abajo hacia arriba) | Qué ocurre |
|---|---|---|
| 1 | `factorial(3)` | `3 != 0`, pide `factorial(2)` |
| 2 | `factorial(3)` → `factorial(2)` | `2 != 0`, pide `factorial(1)` |
| 3 | `factorial(3)` → `factorial(2)` → `factorial(1)` | `1 != 0`, pide `factorial(0)` |
| 4 | `factorial(3)` → `factorial(2)` → `factorial(1)` → `factorial(0)` | caso base: devuelve `1` |
| 5 | `factorial(3)` → `factorial(2)` → `factorial(1)` | `1 * 1 = 1`, devuelve `1` |
| 6 | `factorial(3)` → `factorial(2)` | `2 * 1 = 2`, devuelve `2` |
| 7 | `factorial(3)` | `3 * 2 = 6`, devuelve `6` |

La memoria de la pila es parte del costo: `factorial(n)` usa `O(n)` marcos. Además, si `n` es demasiado grande, Python lanza `RecursionError` al alcanzar el límite configurado. Puedes consultar el valor en tu entorno con:

```python
import sys
print(sys.getrecursionlimit())
```

En muchas instalaciones de CPython el valor inicial es `1000`, pero no es una garantía universal.

## Reglas para una recursión correcta

1. **Debe existir un caso base alcanzable.** Si nunca se llega a él, la recursión no termina.
2. **Cada llamada debe acercarse al caso base.** Restar, dividir o recorrer una parte más pequeña debe hacer progreso real.
3. **El caso base debe devolver el resultado correcto**, no solo detener la función.
4. **Confía en la hipótesis recursiva:** si la llamada con `n - 1` funciona, úsala para resolver `n`. No intentes seguir mentalmente todas las llamadas a la vez.

Ejemplo de una recursión que no avanza: `factorial(n)` llamando otra vez a `factorial(n)` nunca cambia de entrada. Python termina con `RecursionError` en lugar de quedarse colgado, pero el programa falla igual.

## Más ejemplos

### Sumar una lista

```python
def suma_lista(valores):
    if not valores:              # caso base: lista vacía
        return 0
    return valores[0] + suma_lista(valores[1:])
```

Para `[3, 1, 4, 1, 5]` devuelve `14`. Funciona, pero `valores[1:]` crea una lista nueva en cada llamada: el costo total es `O(n²)` en tiempo y memoria por copiar elementos. Una versión con índice evita las copias:

```python
def suma_lista_indice(valores, i=0):
    if i == len(valores):
        return 0
    return valores[i] + suma_lista_indice(valores, i + 1)
```

Ambas son útiles para entender la recursión; para un recorrido simple, un ciclo `for` es más claro y no consume marcos extra.

### Invertir un texto

```python
def invertir(texto):
    if len(texto) <= 1:
        return texto
    return invertir(texto[1:]) + texto[0]

print(invertir("hola"))   # aloh
```

Cada llamada quita el primer carácter y lo agrega al final cuando la recursión regresa. Otra vez aparece el costo de crear subcadenas; en la práctica se puede hacer con `texto[::-1]` o un ciclo.

## Fibonacci: el problema de recalcular

La sucesión de Fibonacci empieza `0, 1, 1, 2, 3, 5, 8, ...`: cada término es la suma de los dos anteriores. La definición recursiva directa es:

```python
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
```

El código es corto y correcto, pero hace muchísimo trabajo repetido: para calcular `fibonacci(6)` llama a `fibonacci(4)` y `fibonacci(5)`, y ambos vuelven a calcular `fibonacci(3)` y `fibonacci(2)`. Si contamos todas las llamadas:

| `n` | Llamadas de `fibonacci(n)` sin memoria | Resultado |
|---:|---:|---:|
| 6 | 25 | 8 |
| 10 | 177 | 55 |

El crecimiento es aproximadamente exponencial (`O(2^n)`). La solución es **memoizar**: guardar cada resultado ya calculado en un diccionario para no repetirlo.

```python
def fibonacci_memo(n, memo=None):
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n < 2:
        resultado = n
    else:
        resultado = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    memo[n] = resultado
    return resultado
```

Con memoización, `fibonacci_memo(6)` hace 11 llamadas (contando las consultas al diccionario) en lugar de 25, y el costo baja a `O(n)` en tiempo y `O(n)` en memoria. La clave es que **cada subproblema se resuelve una vez**. Esto conecta con [Tablas hash](tablas-hash.html), porque el diccionario guarda los resultados por clave `n`.

## Recursión frente a iteración

| Pregunta | Recursión | Iteración |
|---|---|---|
| ¿Cuándo se usa? | Problemas con estructura recursiva natural: árboles, grafos, divide y vencerás | Recorridos lineales, acumuladores, casos simples |
| Legibilidad | Puede ser muy clara para tareas jerárquicas | Suele ser clara para pasos repetitivos |
| Memoria extra | Pila de llamadas `O(profundidad)` | Normalmente `O(1)` |
| Riesgo principal | `RecursionError` o falta de caso base | Olvidar actualizar la condición del ciclo |

En Python, una llamada a función tiene un costo mayor que una vuelta de ciclo. Para sumar una lista o contar hasta un número, prefiere iteración. Para recorrer un árbol o dividir un problema en mitades, la recursión suele ser la forma más natural; más adelante se estudia en [Árboles y grafos](arboles-y-grafos.html) y en [Paradigmas de programación](paradigmas-de-programacion.html).

## Errores frecuentes

- **No llegar nunca al caso base.** Olvidar restar, no reducir el rango o llamar con el mismo argumento produce `RecursionError`.
- **Caso base incorrecto.** Un `return` que devuelve el valor equivocado pasa desapercibido en pruebas pequeñas; prueba siempre `n = 0`, `n = 1` y valores negativos cuando correspondan.
- **Recalcular subproblemas.** La versión ingenua de Fibonacci es el ejemplo clásico; memoizar o usar iteración evita el costo exponencial.
- **Crear copias grandes en cada llamada.** `lista[1:]` o `texto[1:]` dentro de la llamada pueden volver cuadrático el costo.
- **Subir el límite de recursión como solución.** Si un problema necesita profundidad enorme, quizá sea mejor un enfoque iterativo explícito con una pila.
- **Olvidar que la pila consume memoria.** Una recursión con `n` llamadas simultáneas ocupa `O(n)` de memoria, aunque el cuerpo de la función sea corto.

## Cómo comprobar lo aprendido

1. Ejecuta `factorial(0)`, `factorial(1)` y `factorial(6)` y comprueba los resultados `1`, `1` y `720`.
2. Escribe `potencia(base, exponente)` de forma recursiva para exponentes enteros no negativos. Prueba `potencia(2, 10) == 1024` y `potencia(5, 0) == 1`.
3. Dibuja la pila de llamadas de `suma_lista([2, 4, 6])` y explica cuál es el caso base y cuántas llamadas se hacen.
4. Compara `fibonacci(6)` y `fibonacci_memo(6)` contando llamadas. Deberías ver 25 frente a 11, ambos con resultado 8.
5. Escribe una versión iterativa de Fibonacci que use dos variables y explique por qué usa `O(1)` memoria extra.

Practica estas ideas con [Práctica — estructuras](practica-estructuras.html). Para seguir con el orden de los problemas, continúa con [Búsqueda y ordenamiento](busqueda-y-ordenamiento.html).

## Preguntas para seguir explorando

- ¿Por qué una recursión que divide el problema a la mitad suele tener profundidad `O(log n)`?
- ¿Qué diferencia hay entre memoización y convertirlo todo en un ciclo?
- ¿En qué caso una función recursiva sobre una estructura enlazada sería más clara que usar un índice?
