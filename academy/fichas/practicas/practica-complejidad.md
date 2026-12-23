---
titulo: "Práctica — búsqueda lineal y binaria: contar y medir"
slug: practica-complejidad
tipo: practica
disciplina: Informática
tema: Conteo de comparaciones y medición de tiempos con búsqueda lineal y binaria
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-22
resumen: Práctica guiada para implementar búsqueda lineal y binaria, comprobar sus conteos de comparaciones con pruebas y medir su crecimiento en una tabla dentro de un entorno aislado.
prerrequisitos:
  - Haber leído Complejidad algorítmica y Búsqueda y ordenamiento
  - Escribir funciones y ciclos en Python
  - Tener Python 3 en una máquina virtual, contenedor o carpeta temporal desechable
fundamentos:
  - Contar comparaciones da una medida reproducible que no depende del hardware
  - La búsqueda binaria requiere una lista ordenada y reduce el rango a la mitad
  - Medir tiempos requiere repetir, comparar los mismos datos y no sacar conclusiones de una sola ejecución
  - Las tendencias de crecimiento importan más que un tiempo aislado
relaciones:
  - prerrequisito:complejidad-algoritmica
  - prerrequisito:busqueda-y-ordenamiento
  - prerrequisito:primer-programa-python
  - aplicacion_de:complejidad-algoritmica
  - aplicacion_de:busqueda-y-ordenamiento
  - parte_de:informatica-mapa
  - relacionado_con:practica-estructuras
  - relacionado_con:proyecto-nivel-2
fuentes:
  - Miller y Ranum — «What Is Algorithm Analysis?» (Problem Solving with Algorithms and Data Structures) — https://runestone.academy/ns/books/published/pythonds/AlgorithmAnalysis/WhatIsAlgorithmAnalysis.html
  - Miller y Ranum — «Big-O Notation» (Problem Solving with Algorithms and Data Structures) — https://runestone.academy/ns/books/published/pythonds/AlgorithmAnalysis/BigONotation.html
  - Miller y Ranum — «The Binary Search» (Problem Solving with Algorithms and Data Structures) — https://runestone.academy/ns/books/published/pythonds/SortSearch/TheBinarySearch.html
  - Python Software Foundation — «time — Time access and conversions» — https://docs.python.org/es/3/library/time.html
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Algorithmic Foundations — https://csed.acm.org/algorithms-and-complexity/
limites:
  - Práctica de bajo riesgo: se ejecuta en una VM, contenedor o carpeta temporal con listas generadas en memoria; no usa datos personales ni modifica el sistema.
  - Los tiempos varían según la máquina y la carga; las conclusiones deben apoyarse en los conteos de comparaciones y en la tendencia, no en un único tiempo.
  - Las listas son de enteros consecutivos ya ordenados; no se prueba ordenar primero ni se comparan otros algoritmos de búsqueda.
  - Los resultados no son una evaluación oficial ni sustituyen revisión por una persona competente.
---

## Qué vas a construir

Dos funciones en Python que buscan un número en una lista y devuelven la posición y el número de comparaciones hechas: `buscar_lineal` y `buscar_binaria`. Después escribirás pruebas automáticas y un script que mida el tiempo de ambas en listas cada vez más grandes para comprobar la diferencia entre `O(n)` y `O(log n)`.

Esta práctica aplica [Complejidad algorítmica](complejidad-algoritmica.html) y [Búsqueda y ordenamiento](busqueda-y-ordenamiento.html).

## Materiales y entorno

- Una VM, contenedor o sesión desechable con Python 3.
- Terminal y editor de texto dentro del entorno.
- Listas generadas con `list(range(n))`: datos inventados y ordenados, sin archivos externos.
- **Nivel de riesgo: bajo.** No necesitas `sudo` ni conexión a internet.

Prepara una carpeta temporal:

```sh
python3 --version
mkdir -p /tmp/practica-complejidad
cd /tmp/practica-complejidad
pwd
```

Trabaja solo dentro de esa carpeta. Si quieres repasar por qué, lee [Práctica aislada](laboratorio-aislado-verificacion.html).

## Contrato de las funciones

Crea `busqueda.py` con estas funciones:

| Función | Supone | Qué devuelve |
|---|---|---|
| `buscar_lineal(lista, objetivo)` | lista en cualquier orden | `(indice, comparaciones)`; `indice = -1` si no está |
| `buscar_binaria(lista, objetivo)` | lista ordenada de menor a mayor | `(indice, comparaciones)`; `indice = -1` si no está |

Reglas:

- Cada comparación entre `lista[...]` y `objetivo` cuenta como una comparación. No cuentes las comparaciones de índices del ciclo.
- Con lista vacía, ambas devuelven `(-1, 0)`.
- En `buscar_binaria`, si hay valores repetidos el índice devuelto puede ser cualquiera que contenga el objetivo; en las pruebas se usan listas sin repetidos.
- No uses `bisect` ni `in` dentro de las funciones: el objetivo es implementar el algoritmo.

## Procedimiento

### Paso 1: implementar la búsqueda lineal

Recorre la lista con `enumerate`. Por cada elemento incrementa el contador de comparaciones y devuelve `(i, comparaciones)` si coincide. Si terminas sin encontrarlo, devuelve `(-1, comparaciones)`.

### Paso 2: implementar la búsqueda binaria

Usa dos índices `bajo` y `alto`, ambos inclusivos, y un ciclo `while bajo <= alto`:

```python
def buscar_binaria(lista, objetivo):
    bajo, alto = 0, len(lista) - 1
    comparaciones = 0
    while bajo <= alto:
        medio = (bajo + alto) // 2
        comparaciones += 1
        if lista[medio] == objetivo:
            return medio, comparaciones
        if lista[medio] < objetivo:
            bajo = medio + 1
        else:
            alto = medio - 1
    return -1, comparaciones
```

Si el elemento no está, ¿cuántas comparaciones debería hacer con una lista de 10 elementos? Comprueba en tus pruebas: con la lista del ejemplo debe dar 4.

### Paso 3: escribir las pruebas

Crea `pruebas_busqueda.py` con este contenido y ejecútalo:

```python
from busqueda import buscar_lineal, buscar_binaria

datos = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]

assert buscar_lineal([], 1) == (-1, 0)
assert buscar_binaria([], 1) == (-1, 0)
assert buscar_lineal(datos, 23) == (5, 6)
assert buscar_lineal(datos, 100) == (-1, 10)
assert buscar_binaria(datos, 23) == (5, 3)
assert buscar_binaria(datos, 100) == (-1, 4)
assert buscar_binaria([7], 7) == (0, 1)
assert buscar_binaria([7], 9) == (-1, 1)
print("Pruebas de búsqueda: OK")
```

Ejecuta:

```sh
python3 pruebas_busqueda.py
```

Debe imprimir `Pruebas de búsqueda: OK`. Si falla una aserción, revisa los índices `bajo` y `alto` y el número de comparaciones; cambia una cosa a la vez.

### Paso 4: medir ambos algoritmos

Crea `medir.py` que pruebe tamaños `1000`, `10 000` y `100 000`, siempre buscando el último elemento. Repite cada medición 30 veces y promedia con `time.perf_counter()`:

```python
import time
from busqueda import buscar_lineal, buscar_binaria

for n in (1000, 10_000, 100_000):
    datos = list(range(n))
    objetivo = n - 1
    for nombre, funcion in [("lineal", buscar_lineal), ("binaria", buscar_binaria)]:
        inicio = time.perf_counter()
        for _ in range(30):
            indice, comparaciones = funcion(datos, objetivo)
        fin = time.perf_counter()
        promedio = (fin - inicio) / 30
        print(f"n={n:>6} {nombre:>7} indice={indice} comparaciones={comparaciones} tiempo={promedio:.6f}s")
```

Ejecuta:

```sh
python3 medir.py
```

Los índices deben ser `999`, `9999` y `99999`; las comparaciones deben ser:

| `n` | Comparaciones búsqueda lineal | Comparaciones búsqueda binaria |
|---:|---:|---:|
| 1000 | 1000 | 10 |
| 10 000 | 10 000 | 14 |
| 100 000 | 100 000 | 17 |

Anota tus tiempos en una tabla propia. No importa que tus milisegundos no coincidan con los de otra persona: importa que al multiplicar `n` por 10, la búsqueda lineal haga unas 10 veces más comparaciones y la binaria sume solo unas 3 o 4 comparaciones más.

### Paso 5: escribir conclusiones

En tu cuaderno, responde:

1. ¿Cuántas comparaciones más hizo la búsqueda lineal que la binaria con `n = 100 000`?
2. ¿Por qué la búsqueda binaria necesita que la lista esté ordenada?
3. ¿Qué pasaría si la búsqueda binaria se aplicara a `[5, 2, 9, 1, 10]` buscando `10`?
4. ¿Qué fue más estable: los conteos de comparaciones o los tiempos? Explica por qué.

### Paso 6: limpiar

Sal de la carpeta y borra solo la carpeta de práctica:

```sh
cd /tmp
pwd
ls -d /tmp/practica-complejidad
rm -r /tmp/practica-complejidad
[ -d /tmp/practica-complejidad ] && echo "Aún existe" || echo "Limpieza OK"
```

Si `pwd` no es `/tmp` o la ruta no coincide exactamente, no borres nada y revisa.

## Evidencia que debes guardar

1. `busqueda.py`, `pruebas_busqueda.py` y `medir.py`.
2. La salida de `python3 pruebas_busqueda.py`.
3. Tu tabla de tiempos con las columnas `n`, algoritmo, comparaciones y tiempo promedio.
4. Respuestas a las cuatro preguntas del paso 5, con al menos una oración que relacione los resultados con `O(n)` y `O(log n)`.

Puedes guardar el registro en [Laboratorios](laboratorios.html) o en [Mi aprendizaje](mi-aprendizaje.html); esos datos quedan solo en tu navegador.

## Cómo se evalúa

| Criterio | Puntos |
|---|---:|
| `buscar_lineal` y `buscar_binaria` cumplen el contrato | 30 |
| `pruebas_busqueda.py` pasa completo | 20 |
| Tabla de comparaciones y tiempos correcta y reproducible | 25 |
| Conclusiones explican la diferencia de crecimiento y el requisito de orden | 15 |
| Evidencia completa y limpieza verificada | 10 |

La rúbrica es de autoevaluación; no es una calificación oficial.
