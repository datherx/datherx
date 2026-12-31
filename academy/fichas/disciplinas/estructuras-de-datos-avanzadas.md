---
titulo: "Estructuras de datos avanzadas: listas enlazadas, montículos, árboles balanceados y grafos ponderados"
slug: estructuras-de-datos-avanzadas
tipo: disciplina
disciplina: Informática
tema: Listas enlazadas, colas de prioridad, árboles balanceados, Dijkstra, Prim y Kruskal
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-30
resumen: Qué estructuras de datos resuelven problemas que los arreglos y las listas sencillas no atienden bien, cómo funcionan las listas enlazadas y los montículos, por qué un árbol binario de búsqueda puede degenerar y cómo Dijkstra, Prim y Kruskal encuentran caminos y árboles de costo mínimo en grafos ponderados.
prerrequisitos:
  - Haber leído Listas, pilas y colas, Árboles y grafos y Tablas hash
  - Saber estimar complejidad con Big-O
fundamentos:
  - Cada estructura de datos intercambia tiempo, memoria y complejidad de implementación
  - Las listas enlazadas insertan en O(1) si ya se tiene el nodo, pero no permiten acceso directo por índice
  - Un montículo binario implementa una cola de prioridad con inserción y extracción en O(log n)
  - Un BST sin balanceo puede degenerar en lista enlazada; AVL y rojo-negro mantienen altura logarítmica
  - Dijkstra resuelve caminos mínimos con pesos no negativos; Prim y Kruskal construyen el árbol de expansión mínimo
relaciones:
  - prerrequisito:listas-pilas-y-colas
  - prerrequisito:arboles-y-grafos
  - prerrequisito:tablas-hash
  - prerrequisito:complejidad-algoritmica
  - relacionado_con:paradigmas-algoritmicos
  - relacionado_con:busqueda-y-ordenamiento
  - relacionado_con:practica-estructuras
  - parte_de:informatica-mapa
fuentes:
  - Open Data Structures — «Open Data Structures» — https://opendatastructures.org/
  - MIT OpenCourseWare — «6.006 Introduction to Algorithms» — https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/
  - cp-algorithms — «Dijkstra's algorithm» — https://cp-algorithms.com/graph/dijkstra.html
  - cp-algorithms — «Minimum Spanning Tree — Kruskal and Prim» — https://cp-algorithms.com/graph/mst_kruskal.html
  - VisuAlgo — «Binary Heap» — https://visualgo.net/en/heap
  - Cormen, Leiserson, Rivest y Stein, «Introduction to Algorithms» (referencia bibliográfica, sin enlace)
limites:
  - Es una introducción conceptual y de implementación básica; no demuestra formalmente las rotaciones AVL, las propiedades rojo-negro ni la corrección de Dijkstra.
  - No cubre estructuras persistentes, árboles B/B+, montículos de Fibonacci, grafos negativos con Bellman-Ford ni flujo en redes.
  - Los ejemplos usan Python estándar y grafos pequeños inventados; en producción conviene apoyarse en bibliotecas probadas.
  - No incluye análisis amortizado detallado de union-find ni implementación de colas de prioridad indexadas.
---

## Por qué hacen falta más estructuras

En el Nivel 2 se usaron listas, pilas, colas, tablas hash y árboles binarios de búsqueda. Con esas herramientas se resuelven muchos problemas, pero aparecen tres situaciones que exigen algo más:

1. **Insertar y borrar en medio de una secuencia sin recorrer todo.** Un arreglo obliga a desplazar elementos; una lista enlazada no.
2. **Atender siempre el elemento de mayor prioridad.** Buscar el máximo en un arreglo cuesta O(n); un montículo lo hace en O(log n).
3. **Mantener un árbol de búsqueda equilibrado.** Un BST que recibe datos ya ordenados se convierte en una lista de altura n.

Además, cuando las aristas de un grafo tienen costo (distancia, precio, tiempo), BFS ya no basta: hace falta **Dijkstra** para caminos mínimos y **Prim** o **Kruskal** para el árbol de expansión mínimo. Estas estructuras y algoritmos son la base de routers, mapas, planificadores, compiladores y sistemas de recomendación.

## Listas enlazadas

Una **lista enlazada** guarda cada elemento en un nodo con un puntero al siguiente nodo. La lista no necesita un bloque contiguo de memoria y puede crecer o encogerse sin redimensionar un arreglo.

| Variante | Punteros por nodo | Ventaja | Cuidado |
|---|---|---|---|
| Simple | `siguiente` | Inserción al inicio | Recorrer en un solo sentido |
| Doble | `siguiente` y `anterior` | Borrar un nodo conocido y recorrer hacia atrás | Más memoria y más punteros que actualizar |
| Circular | Último apunta al primero | Turnos y buffers circulares | Bucles infinitos si se recorre sin control |

Operaciones y costo:

- **Insertar al inicio:** O(1). **Insertar después de un nodo conocido:** O(1). **Insertar en la posición k:** O(k), porque hay que llegar hasta ahí.
- **Buscar por valor:** O(n). **Borrar un nodo conocido:** O(1) en lista doble; en simple hay que encontrar al anterior.
- **Acceso por índice:** O(n), a diferencia del arreglo, que es O(1).

En Python casi siempre se usa `list` o `deque` por velocidad y comodidad, pero en C las listas enlazadas manuales son el ejercicio canónico de punteros: cada `malloc` debe tener su `free`, y borrar un nodo sin actualizar el puntero del anterior deja memoria huérfana. También aparecen en estructuras internas de kernels y en implementaciones de tablas hash con encadenamiento.

```python
class Nodo:
    def __init__(self, valor, siguiente=None):
        self.valor = valor
        self.siguiente = siguiente

class ListaEnlazada:
    def __init__(self):
        self.cabeza = None

    def insertar_inicio(self, valor):
        self.cabeza = Nodo(valor, self.cabeza)

    def buscar(self, valor):
        actual = self.cabeza
        while actual is not None:
            if actual.valor == valor:
                return actual
            actual = actual.siguiente
        return None

    def a_lista(self):
        salida, actual = [], self.cabeza
        while actual is not None:
            salida.append(actual.valor)
            actual = actual.siguiente
        return salida
```

Prueba: crea `l = ListaEnlazada()`, inserta `1`, `2`, `3` al inicio y comprueba que `a_lista()` devuelve `[3, 2, 1]`. Después borra manualmente un nodo y explica qué puntero debes actualizar.

## Cola de prioridad y montículos

Una **cola de prioridad** guarda elementos con una prioridad y permite insertar y extraer el de mayor (o menor) prioridad. Se usa en planificadores de procesos, en el algoritmo de Dijkstra y en simulación de eventos.

El **montículo binario** (*binary heap*) es un árbol binario casi completo que cumple una regla:

- **Montículo de máximo:** cada padre es mayor o igual que sus hijos; el máximo está en la raíz.
- **Montículo de mínimo:** cada padre es menor o igual que sus hijos; el mínimo está en la raíz.

Se almacena en un arreglo: para el índice `i`, el padre está en `(i - 1) // 2` y los hijos en `2*i + 1` y `2*i + 2`. No necesita punteros. Operaciones:

- **Ver el extremo:** O(1).
- **Insertar:** se coloca al final y se sube mientras viole el orden (O(log n)).
- **Extraer el extremo:** se mueve el último elemento a la raíz y se baja (O(log n)).
- **Construir un montículo desde un arreglo:** O(n) con el algoritmo de *heapify*.

```python
import heapq

prioridades = []
heapq.heappush(prioridades, (3, "imprimir informe"))
heapq.heappush(prioridades, (1, "responder alerta"))
heapq.heappush(prioridades, (2, "revisar correo"))
while prioridades:
    print(heapq.heappop(prioridades))
# (1, 'responder alerta')
# (2, 'revisar correo')
# (3, 'imprimir informe')
```

`heapq` implementa un montículo de **mínimo**; para prioridades donde `1` es más urgente eso es exactamente lo que queremos. El **heapsort** usa un montículo para ordenar en O(n log n) y O(1) de memoria extra. En C o en entrevistas técnicas es común pedir implementar `subir` y `bajar` a mano; en código real se usa `heapq` o la cola de prioridad de la biblioteca estándar.

## Árboles balanceados: AVL y rojo-negro

Un **árbol binario de búsqueda (BST)** mantiene la propiedad `izquierda < nodo < derecha`. Si se insertan 1, 2, 3, 4, 5 en ese orden, el árbol queda una cadena a la derecha: la búsqueda pasa de O(log n) a O(n).

Un árbol **balanceado** reorganiza las inserciones y eliminaciones para mantener la altura acotada:

- **AVL:** en cada nodo, la diferencia de alturas entre subárboles es como mucho 1. Si una inserción rompe la condición, se hacen rotaciones simples o dobles. Las búsquedas son O(log n) y las inserciones/borrados también, con un poco más de trabajo de rotación.
- **Rojo-negro:** usa un color por nodo y reglas de color para garantizar altura O(log n) con menos rotaciones en promedio. Es la base de estructuras de bibliotecas como `std::map` de C++ y de árboles usados en kernels y bases de datos.

| Estructura | Búsqueda | Inserción | Borrado | Notas |
|---|---|---|---|---|
| Arreglo ordenado | O(log n) | O(n) | O(n) | Búsqueda binaria rápida |
| BST sin balanceo | O(log n) mejor, O(n) peor | O(n) peor | O(n) peor | Depende del orden de entrada |
| AVL | O(log n) | O(log n) | O(log n) | Muy estricto en altura |
| Rojo-negro | O(log n) | O(log n) | O(log n) | Más usado en bibliotecas |

Los árboles **B y B+** son primos cercanos que guardan muchos elementos por nodo y se usan en índices de bases de datos y sistemas de archivos; se nombran aquí para que sepas dónde seguir cuando el árbol no cabe en memoria o se guarda en disco.

## Grafos ponderados: caminos mínimos con Dijkstra

En un grafo ponderado cada arista tiene un costo no negativo. **Dijkstra** calcula la distancia mínima desde un origen a todos los nodos:

1. Inicializa `dist[origen] = 0` y el resto en infinito.
2. Mete el origen en una cola de prioridad.
3. Extrae el nodo con menor distancia tentativa; si ya fue procesado, lo ignora.
4. Para cada vecino, si `dist[u] + peso(u, v) < dist[v]`, actualiza `dist[v]` y mete `(dist[v], v)` en la cola.
5. Repite hasta vaciar la cola.

Con un montículo binario, el costo es **O((V + E) log V)** y la memoria es O(V). Con un arreglo simple sin montículo es O(V²), que puede ser aceptable en grafos densos pequeños. Dijkstra **no funciona con pesos negativos**: para eso existen Bellman-Ford o SPFA, y para distancias en pasos sin peso está BFS.

```python
import heapq

def dijkstra(grafo, origen):
    dist = {origen: 0}
    previo = {}
    cola = [(0, origen)]
    while cola:
        d, u = heapq.heappop(cola)
        if d > dist.get(u, float("inf")):
            continue
        for v, peso in grafo.get(u, []):
            nueva = d + peso
            if nueva < dist.get(v, float("inf")):
                dist[v] = nueva
                previo[v] = u
                heapq.heappush(cola, (nueva, v))
    return dist, previo

grafo = {
    "A": [("B", 4), ("C", 2)],
    "B": [("D", 5)],
    "C": [("B", 1), ("D", 8)],
    "D": [],
}
print(dijkstra(grafo, "A")[0])
# {'A': 0, 'C': 2, 'B': 3, 'D': 8}
```

Observa que la ruta A→C→B cuesta 3, mejor que la arista directa A→B de costo 4. Esa es la diferencia entre un recorrido cualquiera y un camino mínimo.

## Árbol de expansión mínimo: Prim y Kruskal

Dado un grafo conexo y ponderado, un **árbol de expansión mínimo (MST)** conecta todos los vértices con V-1 aristas y costo total mínimo. Se usa para diseñar redes de fibra, agrupar datos o aproximar problemas más difíciles.

- **Prim:** crece el árbol desde un vértice, eligiendo siempre la arista más barata que cruza del árbol a un vértice nuevo. Con montículo cuesta O(E log V). Se parece a Dijkstra, pero la clave de cada vértice es el costo de la mejor arista que lo conecta al árbol, no la distancia desde el origen.
- **Kruskal:** ordena todas las aristas por peso y las agrega si no forman un ciclo, usando un **union-find** para detectar si dos vértices ya están conectados. Cuesta O(E log E) por el ordenamiento. Es muy simple de implementar y funciona bien con grafos dispersos.

```python
def kruskal(nodos, aristas):
    padre = {n: n for n in nodos}
    def hallar(x):
        while padre[x] != x:
            padre[x] = padre[padre[x]]
            x = padre[x]
        return x
    total, elegidas = 0, []
    for peso, u, v in sorted(aristas):
        ru, rv = hallar(u), hallar(v)
        if ru != rv:
            padre[ru] = rv
            total += peso
            elegidas.append((u, v, peso))
    return total, elegidas

print(kruskal(["A", "B", "C"],
              [(1, "A", "B"), (4, "B", "C"), (2, "A", "C")]))
# (3, [('A', 'B', 1), ('A', 'C', 2)])
```

## Cómo elegir y qué revisar

1. ¿Necesitas acceso por índice? Usa arreglo o `list`.
2. ¿Necesitas insertar/borrar en extremos? Usa `deque` o lista doble.
3. ¿Necesitas siempre el mayor o menor? Usa un montículo o `heapq`.
4. ¿Necesitas búsqueda ordenada y datos que cambian mucho? Usa un árbol balanceado o una tabla hash si no te importa el orden.
5. ¿Necesitas caminos mínimos sin pesos negativos? Usa Dijkstra con montículo.
6. ¿Necesitas conectar todos los nodos con costo mínimo? Usa Prim o Kruskal.

Errores frecuentes: usar DFS para caminos mínimos con pesos, enjaular una lista enlazada con ciclos, olvidar actualizar la cola de prioridad en Dijkstra (por eso esta versión «perezosa» mete duplicados y descarta los viejos), comparar tuplas sin definir prioridad de desempate o usar `list.pop(0)` en lugar de `deque.popleft()` cuando se necesita una cola O(1).

## Cómo comprobar lo aprendido

1. Inserta 1, 2, 3, 4 y 5 en un BST y dibuja el árbol resultante. ¿Cuál es su altura y cuánto tarda una búsqueda que no encuentra el valor? Respuesta esperada: una cadena de altura 5; la búsqueda recorre 5 nodos, O(n).
2. Explica por qué un montículo puede verse como árbol completo y guardarse en un arreglo sin punteros. Respuesta esperada: los hijos de la posición `i` están en `2i+1` y `2i+2`, y todo árbol binario completo cabe compacto.
3. Ejecuta el `dijkstra` del ejemplo y cambia la arista C→B a peso 10. ¿Cambia el camino a D? ¿Por qué? Respuesta esperada: sí; A→C→D cuesta 2+8=10 y A→B→D cuesta 4+5=9, así que gana A→B→D.
4. ¿Cuál es la diferencia entre Prim y Dijkstra? Respuesta esperada: ambos eligen lo más barato que cruza el corte, pero Prim minimiza el costo de la arista al árbol y Dijkstra minimiza la distancia total desde el origen.
5. ¿Por qué Kruskal necesita un union-find y no basta un `visited`? Respuesta esperada: porque hay que evitar ciclos entre componentes ya formadas, no solo evitar visitar dos veces un vértice.

Practica en [Práctica — pila, cola y paréntesis equilibrados](practica-estructuras.html) y, si quieres comparar enfoques, revisa [Paradigmas algorítmicos](paradigmas-algoritmicos.html).

## Lo que esta ficha no resuelve

- No demuestra las cotas de altura de AVL y rojo-negro ni implementa las rotaciones paso a paso.
- No cubre montículos de Fibonacci, colas de prioridad con aumento de clave, ni Bellman-Ford.
- No trata grafos con pesos negativos, flujo máximo, algoritmos de aproximación ni planificación de rutas con restricciones reales.
- No mide en hardware el efecto de caché de las listas enlazadas frente a los arreglos; eso pertenece a rendimiento de sistemas.

## Preguntas para seguir explorando

- ¿Por qué recorrer una lista enlazada es más lento en la práctica que recorrer un arreglo del mismo tamaño, aunque ambos sean O(n)?
- ¿Qué cambia en Dijkstra si en lugar de montículo usas un arreglo y buscas el mínimo linealmente?
- Si un árbol AVL ya garantiza O(log n), ¿por qué existen los árboles rojo-negro y los B+?
- ¿Cómo usarías un union-find para detectar si al agregar una arista ya habías conectado dos componentes?
- ¿En qué problema de tu vida cotidiana usarías un camino mínimo y en cuál un árbol de expansión mínimo?
