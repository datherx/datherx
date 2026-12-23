---
titulo: "Complejidad algorítmica: contar operaciones y entender Big-O"
slug: complejidad-algoritmica
tipo: disciplina
disciplina: Informática
tema: Conteo de operaciones, notación Big-O y medición del costo
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-22
resumen: Cómo estimar cuánto trabajo hace un algoritmo contando operaciones, qué significa la notación Big-O y cómo medir tiempos sin confundir una medición con una garantía.
prerrequisitos:
  - Saber describir algoritmos con pseudocódigo y comprobar su terminación
  - Escribir funciones y ciclos en Python
  - Entender listas y diccionarios básicos
fundamentos:
  - El costo de un algoritmo se estima por cómo crece el número de operaciones cuando crece la entrada
  - Big-O describe una cota superior asintótica, no un tiempo exacto en segundos
  - Las clases más comunes son O(1), O(log n), O(n), O(n log n), O(n²) y O(2^n)
  - Contar comparaciones o iteraciones da resultados reproducibles; medir tiempo depende del entorno
  - El peor caso y el caso promedio responden preguntas distintas
relaciones:
  - prerrequisito:algoritmos-y-pseudocodigo
  - prerrequisito:funciones-y-modularidad
  - prerrequisito:colecciones-basicas
  - parte_de:informatica-mapa
  - relacionado_con:recursion
  - relacionado_con:busqueda-y-ordenamiento
  - relacionado_con:practica-complejidad
  - relacionado_con:proyecto-nivel-2
fuentes:
  - Miller y Ranum — «What Is Algorithm Analysis?» (Problem Solving with Algorithms and Data Structures) — https://runestone.academy/ns/books/published/pythonds/AlgorithmAnalysis/WhatIsAlgorithmAnalysis.html
  - Miller y Ranum — «Big-O Notation» (Problem Solving with Algorithms and Data Structures) — https://runestone.academy/ns/books/published/pythonds/AlgorithmAnalysis/BigONotation.html
  - Pat Morin — Open Data Structures (edición Python) — https://opendatastructures.org/
  - Python Software Foundation — «time — Time access and conversions» — https://docs.python.org/es/3/library/time.html
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Algorithmic Foundations — https://csed.acm.org/algorithms-and-complexity/
limites:
  - Es una introducción al análisis de costo; no cubre notación Theta/Omega formal, recurrencias avanzadas ni demostraciones rigurosas.
  - Las mediciones de tiempo dependen del procesador, la carga del sistema, la versión de Python y la implementación; sirven para comparar tendencias, no para dar cifras absolutas.
  - Los ejemplos usan entradas pequeñas y listas de Python; no analizan consumo real de memoria del intérprete.
  - Saber estimar complejidad no demuestra que un programa esté bien diseñado ni que sea seguro.
---

## Objetivo de aprendizaje

Al terminar podrás contar las operaciones principales de un algoritmo, identificar su orden de crecimiento con notación Big-O, comparar alternativas con una tabla de crecimiento y explicar por qué una medición de tiempo en tu equipo no sustituye un análisis.

## Por qué no basta con «funciona»

Dos programas pueden dar el mismo resultado correcto y tardar de forma muy distinta cuando la entrada crece. Si una lista tiene 10 elementos, casi cualquier búsqueda parece instantánea. Con 10 millones de elementos, recorrerla completa para encontrar un dato puede marcar una diferencia enorme frente a dividir el problema por la mitad.

La **complejidad algorítmica** estudia cómo crece el trabajo de un algoritmo en función del tamaño de la entrada. No pregunta «¿cuántos milisegundos tarda en mi computadora?» sino «si la entrada se duplica, ¿cuánto más trabajo hace?».

El tamaño de la entrada se suele llamar `n`: número de elementos de una lista, longitud de un texto, cantidad de nodos de un grafo o número de bits de un número.

## Contar operaciones

Una primera forma de estimar el costo es contar las operaciones que más se repiten: comparaciones, sumas, asignaciones o iteraciones de un ciclo.

```python
def suma_lista(numeros):
    total = 0
    for numero in numeros:
        total += numero
    return total
```

Si la lista tiene `n` elementos, el ciclo se ejecuta `n` veces. Hacemos una inicialización y, por cada vuelta, una suma y una asignación. Para entradas grandes, lo que importa es que el trabajo crece **proporcionalmente a `n`**: si la lista se duplica, el ciclo tarda aproximadamente el doble. Decimos que el algoritmo es `O(n)`.

En cambio, acceder a un elemento por índice (`numeros[0]`) no depende del tamaño de la lista: hace el mismo trabajo con 10 o con un millón de elementos. Es `O(1)` (tiempo constante).

```python
def tiene_cero(numeros):
    for numero in numeros:       # hasta n vueltas
        if numero == 0:
            return True
    return False
```

Esta función es `O(n)` en el peor caso (cuando no hay ceros o el cero está al final) porque revisa hasta `n` elementos. Si el primer elemento es cero, tarda menos, pero Big-O describe una cota para entradas suficientemente grandes.

## Notación Big-O

Intuitivamente, `f(n) = O(g(n))` significa que, para entradas grandes, `f(n)` no crece más rápido que `g(n)` multiplicada por una constante. Formalmente, existen una constante positiva `c` y un valor `n0` tales que:

```text
0 <= f(n) <= c * g(n)    para todo n >= n0
```

Por eso se ignoran las constantes y los términos de menor orden cuando hablamos de crecimiento:

- `3n + 5` es `O(n)`: para `n` grande, el `5` y el factor `3` no cambian el orden.
- `n² + 100n` es `O(n²)`: el término `n²` domina cuando `n` crece.
- `2n log n + n` es `O(n log n)`.

Big-O no dice qué algoritmo es «mejor» en todos los casos. Un algoritmo `O(n²)` con operaciones muy rápidas puede ganar a uno `O(n log n)` para entradas pequeñas; lo que describe es cómo se comportan cuando la entrada crece.

### Clases comunes

| Clase | Nombre | Ejemplo típico |
|---|---|---|
| `O(1)` | constante | acceso por índice, operación sobre una variable |
| `O(log n)` | logarítmica | búsqueda binaria en una lista ordenada |
| `O(n)` | lineal | recorrer una lista, búsqueda lineal |
| `O(n log n)` | casi lineal | ordenamientos por mezcla o quicksort promedio |
| `O(n²)` | cuadrática | ciclos anidados que recorren la entrada dos veces |
| `O(2^n)` | exponencial | probar todas las combinaciones de `n` elementos |
| `O(n!)` | factorial | generar todas las permutaciones de `n` elementos |

Para ver la diferencia en números redondos:

| `n` | `log2 n` | `n` | `n log2 n` (aprox.) | `n²` |
|---:|---:|---:|---:|---:|
| 10 | 3 | 10 | 33 | 100 |
| 100 | 7 | 100 | 664 | 10 000 |
| 1000 | 10 | 1000 | 9 966 | 1 000 000 |
| 10 000 | 13 | 10 000 | 132 877 | 100 000 000 |

Con `n = 10 000`, un algoritmo `O(n²)` hace cerca de mil veces más trabajo que uno `O(n log n)`. Ahí está la diferencia práctica.

## Ejemplo trabajado: búsqueda lineal frente a búsqueda binaria

En una lista ordenada de 10 números, busca el valor `23`:

```text
lista = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
```

**Búsqueda lineal:** compara desde el inicio hasta encontrarlo. Para `23`, que está en el índice 5 (empezando en 0), hace **6 comparaciones**. Si el valor no estuviera, haría 10.

**Búsqueda binaria:** mira el elemento del medio, descarta la mitad que no puede contener el objetivo y repite. El proceso es:

| Paso | Rango `[bajo, alto]` | Medio | Valor en medio | Decisión |
|---:|---|---:|---:|---|
| 1 | `[0, 9]` | 4 | 16 | `16 < 23`: buscar a la derecha |
| 2 | `[5, 9]` | 7 | 56 | `56 > 23`: buscar a la izquierda |
| 3 | `[5, 6]` | 5 | 23 | encontrado en el índice 5 |

Hace **3 comparaciones** en lugar de 6. Con 1000 elementos, la búsqueda lineal haría hasta 1000 comparaciones y la binaria unas 10. Esa es la diferencia entre `O(n)` y `O(log n)`.

La búsqueda binaria solo es válida si la lista está ordenada. Si no lo está, la decisión de descartar una mitad puede eliminar la respuesta correcta. Ese requisito se estudia en [Búsqueda y ordenamiento](busqueda-y-ordenamiento.html).

## Reglas prácticas para estimar complejidad

1. **Un ciclo sobre `n` elementos** cuesta `O(n)` (si su cuerpo es constante).
2. **Ciclos anidados:** si uno se ejecuta `n` veces y dentro hay otro que también hace hasta `n` vueltas, el costo es `O(n²)`. Si los rangos son independientes (`n` y `m`), es `O(n * m)`.
3. **Dividir el problema a la mitad** con trabajo constante por paso tiende a `O(log n)`.
4. **Dividir a la mitad y procesar todo en cada nivel** (como merge sort) tiende a `O(n log n)`.
5. **Secuencias de bloques:** se suma el costo de cada bloque y se queda el término dominante.
6. **Llamadas dentro de un ciclo:** si cada llamada cuesta `O(n)` y se hace `n` veces, puede aparecer `O(n²)` aunque no veas dos `for` escritos juntos.

Ejemplo de dos versiones del mismo cálculo:

```python
def tiene_duplicados_lento(numeros):
    for i in range(len(numeros)):
        for j in range(i + 1, len(numeros)):
            if numeros[i] == numeros[j]:
                return True
    return False

def tiene_duplicados_rapido(numeros):
    vistos = set()
    for numero in numeros:
        if numero in vistos:
            return True
        vistos.add(numero)
    return False
```

La primera hace hasta `n(n-1)/2` comparaciones: `O(n²)`. La segunda usa un conjunto, que en promedio consulta e inserta en `O(1)`, así que tarda `O(n)` en promedio. El costo extra es que gasta `O(n)` memoria para guardar los vistos.

## Complejidad espacial

También importa cuánta memoria extra usa un algoritmo:

- `suma_lista` usa una variable `total` y el dato de entrada: memoria extra `O(1)`.
- `tiene_duplicados_rapido` guarda hasta `n` elementos en `vistos`: memoria extra `O(n)`.
- Una función recursiva que se llama a sí misma `n` veces mantiene `n` marcos en la pila de llamadas: memoria `O(n)`.

En un problema real se intercambia tiempo por memoria con frecuencia. Lo importante es poder decir **qué se está gastando** y **cuánto crece**.

## Medir tiempos con cuidado

Contar operaciones no siempre es fácil (por ejemplo, no sabemos cuántas operaciones internas hace una función de librería). Entonces medimos. En Python, `time.perf_counter()` sirve para intervalos cortos:

```python
import time

def busqueda_lineal(lista, objetivo):
    for i, valor in enumerate(lista):
        if valor == objetivo:
            return i
    return -1

datos = list(range(100_000))
objetivo = datos[-1]

inicio = time.perf_counter()
posicion = busqueda_lineal(datos, objetivo)
fin = time.perf_counter()
print(posicion, f"{fin - inicio:.4f} s")
```

El resultado debe ser `99999` y un tiempo que depende de tu máquina. Para comparar dos algoritmos:

1. Genera los mismos datos para ambos.
2. Repite la medición varias veces y usa un promedio o la mediana; descarta valores atípicos.
3. Haz que el objetivo obligue al algoritmo a llegar al peor caso (por ejemplo, el último elemento o un valor ausente).
4. Cambia un factor a la vez y registra los resultados en una tabla.
5. No compares tiempos entre máquinas distintas ni concluyas con una sola ejecución.

Las mediciones confirman tendencias, pero el análisis de complejidad explica si el cambio de tendencia se mantendrá cuando `n` sea aún mayor.

## Errores frecuentes

- **Creer que Big-O es el tiempo exacto.** `O(n)` no significa «tarda un segundo»; significa que el trabajo crece proporcionalmente a `n`.
- **Pensar que un `O(n²)` siempre es peor.** Para `n` muy pequeña puede ser más rápido por sus constantes; lo grave aparece al crecer `n`.
- **Ignorar las operaciones escondidas.** Un `valor in lista` dentro de un ciclo es `O(n)` por consulta, así que el ciclo completo puede volver a `O(n²)`.
- **Contar líneas de código en vez de ejecuciones.** Un `for` con una línea dentro puede ser más costoso que diez líneas fuera de un ciclo.
- **Suponer que `list.pop(0)` es gratis.** Quitar el primer elemento de una lista de Python cuesta `O(n)` porque mueve los demás.
- **Confundir `O(1)` promedio con garantía.** Una tabla hash puede ser `O(1)` en promedio y `O(n)` en el peor caso si todas las claves colisionan.

## Cómo comprobar lo aprendido

1. Sin ejecutar el código, indica la complejidad de:
   - acceder a `lista[0]`;
   - recorrer una lista de `n` elementos y sumar sus valores;
   - recorrer dos listas de `n` elementos en ciclos anidados;
   - buscar un valor con búsqueda binaria en una lista ordenada de `n` elementos.
   Respuestas esperadas: `O(1)`, `O(n)`, `O(n²)`, `O(log n)`.
2. Implementa `busqueda_lineal` y `busqueda_binaria` que cuenten comparaciones. Sobre `[2, 5, 8, 12, 16, 23, 38, 56, 72, 91]` con objetivo `23`, deben devolver `6` y `3` comparaciones respectivamente.
3. Para `n = 1000`, `10 000` y `100 000`, llena una tabla con las comparaciones de búsqueda lineal y binaria cuando el objetivo es el último elemento. Los valores esperados son `1000/10`, `10 000/14` y `100 000/17`.
4. Escribe una versión que detecte duplicados en una lista y explica por qué la versión con conjunto suele ser más rápida, además de qué memoria extra paga.

Continúa con [Recursión](recursion.html) y [Búsqueda y ordenamiento](busqueda-y-ordenamiento.html) para aplicar estas herramientas. También puedes practicar con [Práctica — complejidad](practica-complejidad.html).

## Preguntas para seguir explorando

- ¿Por qué `O(log n)` crece tan despacio y qué condición de los datos necesita la búsqueda binaria?
- Si un algoritmo tarda `O(1)` en promedio pero `O(n)` en el peor caso, ¿en qué situaciones te preocuparía el peor caso?
- ¿Por qué dos algoritmos `O(n log n)` pueden tener tiempos distintos en la práctica?
