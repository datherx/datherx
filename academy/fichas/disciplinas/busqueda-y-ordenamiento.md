---
titulo: "Búsqueda y ordenamiento: de la búsqueda lineal a merge sort"
slug: busqueda-y-ordenamiento
tipo: disciplina
disciplina: Informática
tema: Búsqueda lineal y binaria, ordenamientos básicos y ordenamiento por mezcla
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-22
resumen: Cómo buscar un elemento en una lista, por qué la búsqueda binaria solo funciona con datos ordenados, cómo funcionan bubble sort, insertion sort y merge sort, y cómo elegir con criterio.
prerrequisitos:
  - Saber estimar la complejidad de un algoritmo con Big-O
  - Escribir ciclos, condicionales y funciones en Python
  - Manejar listas y saber que se pueden modificar o copiar
fundamentos:
  - La búsqueda lineal revisa hasta n elementos; la binaria descarta mitades y cuesta O(log n)
  - La búsqueda binaria requiere una lista ordenada
  - Ordenar por comparaciones tiene un costo que depende del algoritmo
  - Bubble sort e insertion sort cuestan O(n²); merge sort cuesta O(n log n)
  - La función sorted de Python usa Timsort, un ordenamiento estable y O(n log n)
relaciones:
  - prerrequisito:complejidad-algoritmica
  - prerrequisito:colecciones-basicas
  - prerrequisito:control-de-flujo
  - parte_de:informatica-mapa
  - aplicacion_de:complejidad-algoritmica
  - relacionado_con:recursion
  - relacionado_con:practica-complejidad
fuentes:
  - Miller y Ranum — «The Binary Search» (Problem Solving with Algorithms and Data Structures) — https://runestone.academy/ns/books/published/pythonds/SortSearch/TheBinarySearch.html
  - Miller y Ranum — «Sorting» (Problem Solving with Algorithms and Data Structures) — https://runestone.academy/ns/books/published/pythonds/SortSearch/sorting.html
  - Python Software Foundation — «Sorting techniques» — https://docs.python.org/es/3/howto/sorting.html
  - Python Software Foundation — «bisect — Array bisection algorithm» — https://docs.python.org/es/3/library/bisect.html
  - Pat Morin — Open Data Structures (edición Python) — https://opendatastructures.org/
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Algorithmic Foundations — https://csed.acm.org/algorithms-and-complexity/
limites:
  - Cubre búsqueda lineal, búsqueda binaria, bubble sort, insertion sort y merge sort; no cubre quicksort, heapsort, radix sort ni ordenamiento externo.
  - Las implementaciones son didácticas; para código real en Python conviene usar sorted, list.sort o bisect, que están probados y optimizados.
  - No se analiza en detalle la estabilidad de cada variante ni el ordenamiento de objetos con criterios compuestos.
  - Los tiempos dependen de la implementación y del entorno; los conteos de comparaciones de los ejemplos sí son reproducibles.
---

## Objetivo de aprendizaje

Al terminar podrás implementar búsqueda lineal y binaria, explicar por qué la segunda necesita datos ordenados, trazar el funcionamiento de bubble sort, insertion sort y merge sort, y elegir el algoritmo adecuado según tamaño, orden previo y costo.

## Búsqueda lineal

La **búsqueda lineal** revisa los elementos en orden hasta encontrar el objetivo o agotar la lista.

```python
def busqueda_lineal(lista, objetivo):
    comparaciones = 0
    for i, valor in enumerate(lista):
        comparaciones += 1
        if valor == objetivo:
            return i, comparaciones
    return -1, comparaciones
```

La función devuelve una pareja: la posición encontrada (o `-1`) y cuántas comparaciones hizo.

```python
datos = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
print(busqueda_lineal(datos, 23))   # (5, 6)
print(busqueda_lineal(datos, 100))  # (-1, 10)
```

Es `O(n)` en el peor caso y funciona con cualquier lista, ordenada o no. Es la opción razonable para listas pequeñas o cuando solo buscas una vez.

## Búsqueda binaria

La **búsqueda binaria** aprovecha que la lista está ordenada. Compara el objetivo con el elemento del centro:

- Si son iguales, encontró la posición.
- Si el centro es menor que el objetivo, la respuesta debe estar a la derecha.
- Si el centro es mayor, la respuesta debe estar a la izquierda.

```python
def busqueda_binaria(lista, objetivo):
    bajo, alto = 0, len(lista) - 1
    comparaciones = 0
    while bajo <= alto:
        medio = (bajo + alto) // 2
        comparaciones += 1
        if lista[medio] == objetivo:
            return medio, comparaciones
        if lista[medio] < objetivo:
            bajo = medio + 1       # descarta la mitad izquierda
        else:
            alto = medio - 1       # descarta la mitad derecha
    return -1, comparaciones
```

Prueba con la misma lista ordenada:

```python
print(busqueda_binaria(datos, 23))   # (5, 3)
print(busqueda_binaria(datos, 100))  # (-1, 4)
print(busqueda_binaria([], 1))       # (-1, 0)
```

Cada comparación reduce el rango a la mitad, así que el costo es `O(log n)`. La condición del ciclo es `bajo <= alto`, no `bajo < alto`: si usas `<`, te saltas el caso de un solo elemento restante.

Si la lista no está ordenada, la búsqueda binaria puede descartar la mitad donde estaba el objetivo y devolver `-1` incorrectamente. Ordenar primero cuesta al menos `O(n log n)`, así que no conviene ordenar solo para una búsqueda en listas pequeñas; sí conviene si harás muchas búsquedas sobre los mismos datos.

### La biblioteca estándar: `bisect`

En Python real no necesitas escribir la búsqueda binaria desde cero para datos ordenados:

```python
import bisect

ordenados = [1, 3, 5, 5, 7]
print(bisect.bisect_left(ordenados, 5))   # 2
print(bisect.bisect_right(ordenados, 5))  # 4
print(bisect.bisect_left(ordenados, 4))   # 2
```

`bisect_left` devuelve el primer índice donde insertar sin romper el orden; `bisect_right` devuelve el último. Fíjate en que `bisect_left` también te sirve para saber si un valor existe: revisa si el índice es menor que la longitud y si `ordenados[indice] == valor`. La documentación oficial está en [bisect](https://docs.python.org/es/3/library/bisect.html).

## Ordenamiento: bubble sort

**Bubble sort** recorre la lista comparando elementos vecinos e intercambiándolos si están fuera de orden. En cada pasada, el elemento mayor «burbujea» hasta el final.

```python
def ordenamiento_burbuja(lista):
    a = list(lista)
    comparaciones = 0
    intercambios = 0
    n = len(a)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            comparaciones += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                intercambios += 1
    return a, comparaciones, intercambios

print(ordenamiento_burbuja([5, 2, 9, 1, 5, 6]))
# ([1, 2, 5, 5, 6, 9], 15, 6)
```

Para 6 elementos hace 15 comparaciones y 6 intercambios. En general realiza cerca de `n(n-1)/2` comparaciones, es decir `O(n²)`. Es fácil de entender y detectar si ya está ordenada con una bandera, pero no se usa para listas grandes.

## Ordenamiento por inserción

**Insertion sort** construye una parte ordenada al principio de la lista: toma el siguiente elemento y lo inserta en la posición que le corresponde, desplazando los mayores.

```python
def ordenamiento_insercion(lista):
    a = list(lista)
    for i in range(1, len(a)):
        actual = a[i]
        j = i - 1
        while j >= 0 and a[j] > actual:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = actual
    return a

print(ordenamiento_insercion([5, 2, 9, 1, 5, 6]))
# [1, 2, 5, 5, 6, 9]
```

También es `O(n²)` en el peor caso, pero se acerca a `O(n)` cuando la lista ya está casi ordenada, y funciona bien con listas muy pequeñas. Es **estable**: si dos elementos son iguales, conserva su orden relativo porque solo mueve los estrictamente mayores.

## Merge sort: dividir y mezclar

**Merge sort** sigue la idea de dividir el problema en mitades, ordenar cada mitad recursivamente y mezclar dos listas ordenadas.

```python
def mezclar(izquierda, derecha):
    resultado = []
    i = j = 0
    while i < len(izquierda) and j < len(derecha):
        if izquierda[i] <= derecha[j]:
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1
    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])
    return resultado

def ordenamiento_mezcla(lista):
    if len(lista) <= 1:
        return list(lista)
    medio = len(lista) // 2
    return mezclar(
        ordenamiento_mezcla(lista[:medio]),
        ordenamiento_mezcla(lista[medio:]),
    )

print(mezclar([1, 4, 7], [2, 3, 9]))   # [1, 2, 3, 4, 7, 9]
print(ordenamiento_mezcla([5, 2, 9, 1, 5, 6]))  # [1, 2, 5, 5, 6, 9]
```

El costo es `O(n log n)`: hay `log n` niveles de división y en cada nivel se procesan todos los elementos al mezclar. Usa `O(n)` memoria extra para las listas auxiliares. La comparación `<=` conserva el orden relativo de elementos iguales, así que es estable.

## Comparación y elección

| Algoritmo | Mejor caso | Caso promedio / peor | Memoria extra | Estable | Cuándo se usa |
|---|---|---|---|---|---|
| Bubble sort | `O(n)` con bandera | `O(n²)` | `O(1)` | sí | enseñanza; listas diminutas |
| Insertion sort | `O(n)` | `O(n²)` | `O(1)` | sí | listas pequeñas o casi ordenadas |
| Merge sort | `O(n log n)` | `O(n log n)` | `O(n)` | sí | necesidad de garantía y estabilidad |
| `sorted` de Python | `O(n)` si ya está ordenada | `O(n log n)` | hasta `O(n)` | sí | opción por defecto en Python |

En Python, `sorted(lista)` devuelve una lista nueva y `lista.sort()` modifica la original; ambas usan Timsort, un híbrido de merge sort e insertion sort diseñado para aprovechar tramos ya ordenados. Para criterios personalizados, usa `key`:

```python
palabras = ["bb", "a", "ccc", "dd"]
print(sorted(palabras, key=len))   # ['a', 'bb', 'dd', 'ccc']
```

El resultado conserva el orden de las palabras de igual longitud (`bb` antes que `dd`) porque `sorted` es estable.

## Errores frecuentes

- **Aplicar búsqueda binaria a una lista sin ordenar.** No lanza un error: devuelve un resultado incorrecto. Ordena antes o documenta el requisito.
- **Salirse del rango en búsqueda binaria.** Usa `bajo <= alto` y actualiza `bajo = medio + 1` o `alto = medio - 1`; si usas `medio` en lugar de `medio + 1`, puedes entrar en un ciclo infinito.
- **Confundir `sort()` con `sorted()`.** `lista.sort()` devuelve `None` y modifica la lista; `sorted(lista)` devuelve una copia ordenada.
- **Copiar mal en las implementaciones.** Bubble e insertion copian con `list(lista)` para no modificar la entrada; merge sort con `lista[:medio]` crea sublistas nuevas.
- **Elegir un `O(n²)` para una lista enorme.** Para 100 000 elementos, insertion sort probablemente sea inviable; usa `sorted` o un algoritmo `O(n log n)`.
- **Creer que ordenar arregla duplicados o datos inválidos.** Ordenar solo cambia el orden; si necesitas quitar duplicados o validar tipos, eso es otro paso.

## Cómo comprobar lo aprendido

1. Ejecuta las funciones de búsqueda con `datos = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]`. Comprueba que `busqueda_lineal(datos, 23)` da `(5, 6)` y `busqueda_binaria(datos, 23)` da `(5, 3)`.
2. Predice cuántas comparaciones hace bubble sort con `[5, 2, 9, 1, 5, 6]` antes de ejecutar. Deben ser 15 comparaciones y 6 intercambios.
3. Ordena `[5, 2, 9, 1, 5, 6]` con insertion sort y con merge sort y verifica que ambos den `[1, 2, 5, 5, 6, 9]`.
4. Prueba `bisect_left` y `bisect_right` con `[1, 3, 5, 5, 7]` y el valor `5`. Explica por qué devuelven `2` y `4`.
5. Mide el tiempo de búsqueda lineal y binaria en una lista ordenada de 100 000 elementos buscando el último. Antes de medir, escribe qué esperas: la lineal debe hacer 100 000 comparaciones y la binaria 17.

Continúa con [Listas, pilas y colas](listas-pilas-y-colas.html) y [Tablas hash](tablas-hash.html). Para medir y comparar en un entorno aislado, haz [Práctica — complejidad](practica-complejidad.html).

## Preguntas para seguir explorando

- ¿Por qué ordenar una vez y hacer 1000 búsquedas binarias puede ser más barato que 1000 búsquedas lineales?
- ¿Qué pasaría si la lista tuviera elementos repetidos y usaras búsqueda binaria? ¿Siempre devuelve el primer índice?
- ¿Por qué merge sort necesita memoria extra mientras insertion sort puede trabajar en el mismo lugar?
