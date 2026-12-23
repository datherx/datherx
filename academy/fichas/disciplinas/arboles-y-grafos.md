---
titulo: "Árboles y grafos: jerarquías, recorridos y representaciones"
slug: arboles-y-grafos
tipo: disciplina
disciplina: Informática
tema: Árboles binarios de búsqueda, recorridos, grafos, BFS y DFS
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-22
resumen: Cómo representar y recorrer árboles binarios y grafos, qué diferencia hay entre preorden, inorden y postorden, y cómo funcionan BFS y DFS con cola, pila y conjunto de visitados.
prerrequisitos:
  - Entender la recursión y la pila de llamadas
  - Manejar pilas, colas y conjuntos
  - Saber estimar complejidad en función de vértices y aristas
fundamentos:
  - Un árbol es un grafo conexo sin ciclos; un árbol binario limita a dos hijos por nodo
  - Un árbol binario de búsqueda mantiene menores a la izquierda y mayores a la derecha
  - El recorrido inorden de un BST devuelve los elementos ordenados
  - Un grafo se representa con lista de adyacencia o matriz de adyacencia según densidad
  - BFS usa una cola y DFS usa una pila o recursión; ambos necesitan marcar visitados
relaciones:
  - prerrequisito:recursion
  - prerrequisito:listas-pilas-y-colas
  - parte_de:informatica-mapa
  - relacionado_con:practica-estructuras
  - relacionado_con:proyecto-nivel-2
fuentes:
  - Pat Morin — Open Data Structures (edición Python) — https://opendatastructures.org/
  - Miller y Ranum — Problem Solving with Algorithms and Data Structures using Python (Runestone Academy) — https://runestone.academy/ns/books/published/pythonds/index.html
  - Python Software Foundation — «collections — Container datatypes» — https://docs.python.org/es/3/library/collections.html
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Algorithmic Foundations — https://csed.acm.org/algorithms-and-complexity/
limites:
  - Cubre árboles binarios de búsqueda simples y grafos no ponderados; no cubre árboles AVL, rojos y negros, B-trees ni grafos ponderados con Dijkstra.
  - No se analizan algoritmos de caminos mínimos, componentes fuertemente conexas ni detección de ciclos en grafos dirigidos.
  - Las implementaciones son didácticas y no balancean el árbol; un BST puede degradarse a una lista si insertas datos ordenados.
  - La elección de representación depende de tamaño y densidad; aquí se da la intuición, no una medición de memoria del intérprete.
---

## Objetivo de aprendizaje

Al terminar podrás insertar y buscar valores en un árbol binario de búsqueda, obtener sus recorridos preorden, inorden y postorden, representar un grafo con lista de adyacencia y ejecutar BFS y DFS marcando los nodos visitados.

## Árboles: una jerarquía

Un **árbol** son nodos conectados por aristas, sin ciclos, con un nodo **raíz**. Cada nodo puede tener hijos; el que no tiene hijos es una **hoja**. En un **árbol binario** cada nodo tiene como máximo dos hijos: izquierdo y derecho.

Términos útiles:

- **Profundidad** de un nodo: número de aristas desde la raíz hasta él.
- **Altura** del árbol: longitud del camino más largo desde la raíz hasta una hoja; en este artículo la contamos en nodos (hoja = 1, árbol vacío = 0).
- **Subárbol:** un nodo junto con todos sus descendientes.

Un **árbol binario de búsqueda (BST)** agrega una regla de orden: para cada nodo, todos los valores del subárbol izquierdo son menores y todos los del derecho son mayores. Eso permite buscar como en búsqueda binaria: en cada paso descartas un subárbol.

### Implementación y recorridos

```python
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None

def insertar(raiz, valor):
    if raiz is None:
        return Nodo(valor)
    if valor < raiz.valor:
        raiz.izq = insertar(raiz.izq, valor)
    elif valor > raiz.valor:
        raiz.der = insertar(raiz.der, valor)
    return raiz

def preorden(nodo, salida):
    if nodo:
        salida.append(nodo.valor)
        preorden(nodo.izq, salida)
        preorden(nodo.der, salida)

def inorden(nodo, salida):
    if nodo:
        inorden(nodo.izq, salida)
        salida.append(nodo.valor)
        inorden(nodo.der, salida)

def postorden(nodo, salida):
    if nodo:
        postorden(nodo.izq, salida)
        postorden(nodo.der, salida)
        salida.append(nodo.valor)

def altura(nodo):
    if nodo is None:
        return 0
    return 1 + max(altura(nodo.izq), altura(nodo.der))
```

Construye este árbol insertando en orden `[8, 3, 10, 1, 6, 14, 4, 7, 13]`:

```python
raiz = None
for valor in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
    raiz = insertar(raiz, valor)

for nombre, recorrido in [("pre", preorden), ("in", inorden), ("post", postorden)]:
    salida = []
    recorrido(raiz, salida)
    print(nombre, salida)

print("altura", altura(raiz))
```

Resultado:

```text
pre [8, 3, 1, 6, 4, 7, 10, 14, 13]
in [1, 3, 4, 6, 7, 8, 10, 13, 14]
post [1, 4, 7, 6, 3, 13, 14, 10, 8]
altura 4
```

El árbol resultante es:

```text
        8
       / \
      3   10
     / \    \
    1   6    14
       / \   /
      4   7 13
```

Observa:

- **Preorden** (nodo, izquierda, derecha) sirve para copiar o serializar un árbol respetando su forma.
- **Inorden** (izquierda, nodo, derecha) devuelve los valores **ordenados** en un BST: `[1, 3, 4, 6, 7, 8, 10, 13, 14]`.
- **Postorden** (izquierda, derecha, nodo) sirve para liberar nodos o evaluar expresiones: los hijos se procesan antes que el padre.
- La altura es 4 porque el camino más largo tiene 4 nodos (`8 → 3 → 6 → 4` o `8 → 3 → 6 → 7`).

### Buscar en un BST

```python
def contiene(raiz, valor):
    if raiz is None:
        return False
    if valor == raiz.valor:
        return True
    if valor < raiz.valor:
        return contiene(raiz.izq, valor)
    return contiene(raiz.der, valor)

print(contiene(raiz, 7))    # True
print(contiene(raiz, 5))    # False
```

Cada comparación desciende un nivel. En un árbol balanceado con `n` nodos la altura es `O(log n)`, así que buscar cuesta `O(log n)`. Pero si insertas valores ya ordenados (`1, 2, 3, 4, ...`), el árbol se convierte en una cadena y buscar cuesta `O(n)`. Para evitarlo se usan árboles balanceados (AVL, rojo-negro), que quedan fuera de esta ficha.

## Grafos: relaciones y conexiones

Un **grafo** `G = (V, E)` tiene un conjunto de **vértices** o nodos `V` y un conjunto de **aristas** `E` que conectan pares de vértices.

- **No dirigido:** la arista va en ambos sentidos (amistad, carretera de doble sentido).
- **Dirigido:** la arista tiene dirección (una página que enlaza a otra, una dependencia).
- **Ponderado:** cada arista tiene un costo o peso (distancia, tiempo).
- Un grafo puede tener ciclos; un árbol es un caso particular sin ciclos.

### Representación con lista de adyacencia

La forma más común en Python es un diccionario que asocia cada vértice con la lista de sus vecinos:

```python
grafo = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": ["D", "E"],
    "D": ["F"],
    "E": ["F"],
    "F": [],
}
```

Ocupa espacio `O(V + E)`: proporcional a vértices más aristas. Es eficiente para grafos dispersos (pocas aristas comparadas con `V²`). La alternativa es una **matriz de adyacencia** `V × V` que responde «¿hay arista entre `u` y `v`?» en `O(1)`, pero gasta `O(V²)`. En grafos densos la matriz puede ser razonable; en grafos grandes y dispersos la lista suele ganar.

## Recorridos: BFS y DFS

Para recorrer un grafo necesitamos saber qué nodos ya visitamos; si no, con un ciclo entraríamos en un bucle infinito. Usamos un conjunto `visitados`.

### BFS: búsqueda en anchura

**BFS** (*breadth-first search*) explora el grafo por niveles, usando una **cola**:

```python
from collections import deque

def bfs(grafo, inicio):
    visitados = {inicio}
    cola = deque([inicio])
    orden = []
    while cola:
        nodo = cola.popleft()
        orden.append(nodo)
        for vecino in grafo[nodo]:
            if vecino not in visitados:
                visitados.add(vecino)
                cola.append(vecino)
    return orden

print(bfs(grafo, "A"))   # ['A', 'B', 'C', 'D', 'E', 'F']
```

BFS visita primero todos los vecinos directos de `A` (`B`, `C`), después `D` y `E`, y al final `F`. En un grafo no ponderado, BFS encuentra el camino con menos aristas desde el inicio hasta cualquier nodo alcanzable.

### DFS: búsqueda en profundidad

**DFS** (*depth-first search*) sigue un camino hasta el fondo antes de retroceder. Se implementa con recursión o con una **pila**:

```python
def dfs(grafo, inicio):
    visitados = set()
    orden = []

    def visitar(nodo):
        visitados.add(nodo)
        orden.append(nodo)
        for vecino in grafo[nodo]:
            if vecino not in visitados:
                visitar(vecino)

    visitar(inicio)
    return orden

print(dfs(grafo, "A"))   # ['A', 'B', 'D', 'F', 'C', 'E']
```

Ambos recorridos cuestan `O(V + E)` con lista de adyacencia: cada vértice se encola o visita una vez y cada arista se examina una vez (dos veces en grafos no dirigidos). Si el grafo está desconectado, hay que repetir el recorrido desde cada vértice no visitado para cubrir todos los componentes.

## Errores frecuentes

- **No marcar los visitados.** En un grafo con ciclo, BFS o DFS pueden repetir nodos indefinidamente.
- **Marcar tarde en BFS.** Si agregas un vecino a la cola varias veces antes de marcarlo, harás trabajo repetido. Márcalo al encolarlo, como en el ejemplo.
- **Olvidar que un BST puede desbalancearse.** Insertar datos ordenados produce un árbol con forma de lista; la búsqueda deja de ser logarítmica.
- **Usar recursión para un recorrido de grafo muy profundo.** Puedes superar el límite de recursión; una versión iterativa con pila evita ese límite.
- **Confundir grafo con árbol.** Todo árbol es un grafo, pero un grafo puede tener ciclos, nodos aislados y varias conexiones entre los mismos nodos.
- **Elegir matriz para un grafo disperso enorme.** `O(V²)` puede ser inviable; la lista de adyacencia suele ser mejor cuando las aristas son pocas.

## Cómo comprobar lo aprendido

1. Inserta `[8, 3, 10, 1, 6, 14, 4, 7, 13]` en un BST y ejecuta los tres recorridos. Comprueba las salidas de la ficha y que `inorden` esté ordenado.
2. Busca `7` y `5` con `contiene`. Deben dar `True` y `False`.
3. Ejecuta BFS y DFS sobre el grafo de la ficha desde `A` y compara las salidas `['A', 'B', 'C', 'D', 'E', 'F']` y `['A', 'B', 'D', 'F', 'C', 'E']`.
4. Agrega una arista `A-D` al grafo (en ambos sentidos) y vuelve a ejecutar BFS y DFS. Anota cómo cambia el orden y explica por qué.
5. Explica por qué un árbol con `n` nodos balanceado tiene altura `O(log n)` mientras que uno construido con datos ordenados puede tener altura `O(n)`.

Practica pilas y colas con [Práctica — estructuras](practica-estructuras.html) y aplica estas ideas en [Proyecto de Nivel 2](proyecto-nivel-2.html). También puedes continuar con [Tablas hash](tablas-hash.html).

## Preguntas para seguir explorando

- ¿Qué cambios harías para que un BST siguiera siendo eficiente aunque insertes valores ordenados?
- ¿Cómo usarías BFS para encontrar el camino más corto entre dos personas en una red de amistades?
- ¿Qué estructura usarías si las aristas tuvieran pesos y quisieras minimizar la distancia total en lugar del número de saltos?
