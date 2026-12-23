---
titulo: "Listas, pilas y colas: tipos abstractos de datos"
slug: listas-pilas-y-colas
tipo: disciplina
disciplina: Informática
tema: Tipos abstractos de dato, pila LIFO, cola FIFO y sus aplicaciones
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-22
resumen: Qué es un tipo abstracto de datos, cómo funcionan una pila y una cola, por qué list.pop(0) es caro y cómo usar deque, con ejemplos de paréntesis equilibrados y turnos.
prerrequisitos:
  - Manejar listas, tuplas y diccionarios en Python
  - Escribir funciones y ciclos
  - Entender la noción de complejidad O(1) y O(n)
fundamentos:
  - Un tipo abstracto de datos define operaciones y significado, no una implementación única
  - Una pila es LIFO: el último que entra es el primero que sale
  - Una cola es FIFO: el primero que entra es el primero que sale
  - Las operaciones al final de una lista de Python son O(1) amortizado; quitar el primer elemento es O(n)
  - collections.deque ofrece operaciones eficientes en ambos extremos
relaciones:
  - prerrequisito:colecciones-basicas
  - prerrequisito:funciones-y-modularidad
  - prerrequisito:complejidad-algoritmica
  - parte_de:informatica-mapa
  - relacionado_con:arboles-y-grafos
  - relacionado_con:memoria-y-punteros-en-c
  - relacionado_con:practica-estructuras
  - relacionado_con:proyecto-nivel-2
fuentes:
  - Miller y Ranum — Problem Solving with Algorithms and Data Structures using Python (Runestone Academy) — https://runestone.academy/ns/books/published/pythonds/index.html
  - Pat Morin — Open Data Structures (edición Python) — https://opendatastructures.org/
  - Python Software Foundation — «collections — Container datatypes» — https://docs.python.org/es/3/library/collections.html
  - Python Software Foundation — «5. Estructuras de datos» — https://docs.python.org/es/3/tutorial/datastructures.html
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Software Development Fundamentals — https://csed.acm.org/software-development-fundamentals/
limites:
  - Cubre pila y cola con implementaciones en Python; no implementa listas enlazadas completas ni analiza el costo amortizado con demostración formal.
  - `collections.deque` está implementada en C y tiene su propio comportamiento; aquí se usa como caja confiable, no se reproduce su código interno.
  - No cubre colas con prioridad, colas dobles completas ni estructuras concurrentes.
  - Los ejemplos usan datos pequeños y no representan cargas reales de servidores o sistemas operativos.
---

## Objetivo de aprendizaje

Al terminar podrás distinguir un tipo abstracto de datos de su implementación, usar una pila para resolver un problema LIFO y una cola para uno FIFO, elegir `deque` cuando necesitas eficiencia en los extremos y explicar por qué quitar el primer elemento de una lista puede ser costoso.

## Tipo abstracto de datos

Un **tipo abstracto de datos (TAD)** describe qué operaciones ofrece una estructura y qué significa cada una, sin fijar cómo se guarda por dentro. Por ejemplo, una pila promete:

- `apilar(x)`: agregar un elemento arriba.
- `desapilar()`: quitar y devolver el elemento de arriba.
- `cima()` / `peek()`: mirar el elemento de arriba sin quitarlo.
- `esta_vacia()`: indicar si no hay elementos.

Puedes implementar una pila con una lista de Python, con una lista enlazada o con un arreglo de tamaño fijo. El **contrato** (lo que el usuario observa) es el mismo; cambian el costo y los detalles. Esta separación entre interfaz e implementación es la base para elegir estructuras en [Complejidad algorítmica](complejidad-algoritmica.html).

## Pila: LIFO

Una **pila** (*stack*) sigue el orden **LIFO**: *Last In, First Out*. El último elemento que entra es el primero que sale. Piensa en una pila de platos: solo puedes tomar el de arriba.

En Python, una lista sirve directamente como pila si usas el final:

```python
pila = []
pila.append("a")      # apilar
pila.append("b")
pila.append("c")
print(pila[-1])       # c: cima sin quitar
print(pila.pop())     # c
print(pila.pop())     # b
print(pila)           # ['a']
print(len(pila))      # 1
```

`append()` y `pop()` sin argumentos trabajan al final de la lista y cuestan `O(1)` amortizado: el costo de una operación individual puede variar cuando la lista crece, pero el promedio por operación es constante.

Las pilas aparecen en muchos lugares:

- **Deshacer:** guardas acciones y las deshaces en orden inverso.
- **Pila de llamadas:** cada función activa se apila y se desapila al terminar, como viste en [Recursión](recursion.html).
- **Paréntesis equilibrados:** los cierres deben coincidir con el último abierto.
- **Recorrido en profundidad (DFS):** se puede implementar con una pila.

### Ejemplo trabajado: paréntesis equilibrados

Queremos comprobar si los símbolos `()`, `[]` y `{}` están bien balanceados en un texto. Al encontrar una apertura la apilamos; al encontrar un cierre, debe coincidir con la última apertura pendiente.

```python
def equilibrar_simbolos(texto):
    pares = {")": "(", "]": "[", "}": "{"}
    pila = []
    for caracter in texto:
        if caracter in "([{":
            pila.append(caracter)
        elif caracter in pares:
            if not pila or pila.pop() != pares[caracter]:
                return False
    return not pila

casos = ["({[]})", "(]", "([)]", "((()))", ""]
for caso in casos:
    print(repr(caso), equilibrar_simbolos(caso))
```

Salida:

```text
'({[]})' True
'(]' False
'([)]' False
'((()))' True
'' True
```

El costo es `O(n)` en tiempo y `O(n)` en el peor caso por la pila. La función ignora los caracteres que no son paréntesis, corchetes o llaves; si quieres validar otros símbolos, tendrías que agregarlos al contrato.

## Cola: FIFO

Una **cola** (*queue*) sigue el orden **FIFO**: *First In, First Out*. El primero que llega es el primero que sale, como una fila para pasar a una ventanilla. Operaciones típicas:

- `encolar(x)` / `enqueue`: agregar al final.
- `desencolar()` / `dequeue`: quitar y devolver el primero.
- `frente()` / `front`: mirar el primero sin quitarlo.
- `esta_vacia()`: indicar si está vacía.

### El error común: `list.pop(0)`

Podrías intentar una cola con una lista y `lista.pop(0)`. Funciona, pero `pop(0)` tiene que recorrer todos los elementos para moverlos un lugar a la izquierda: cuesta `O(n)`.

```python
from collections import deque

cola = list(range(5))
print(cola.pop(0))   # 0; internamente mueve los demás elementos
print(cola)          # [1, 2, 3, 4]
```

Con `collections.deque`, quitar por la izquierda cuesta `O(1)` amortizado:

```python
from collections import deque

cola = deque(["Ana", "Luis", "Marta"])
print(cola.popleft())   # Ana
print(cola.popleft())   # Luis
print(cola.popleft())   # Marta
print(bool(cola))       # False
```

`deque` significa *double-ended queue*: permite insertar y quitar por ambos extremos con costo constante amortizado. En una cola FIFO normalmente usas `append()` para entrar y `popleft()` para salir. No uses `pop(0)` en listas dentro de bucles grandes si puedes usar `deque`.

### Ejemplo trabajado: turnos con rondas

Supongamos que Ana tiene 2 turnos pendientes, Luis 1 y Marta 3. En cada vuelta se atiende un turno de la persona al frente; si le quedan turnos, vuelve al final de la cola.

```python
from collections import deque

cola = deque([("Ana", 2), ("Luis", 1), ("Marta", 3)])
turnos = []
while cola:
    nombre, restantes = cola.popleft()
    turnos.append(nombre)
    if restantes > 1:
        cola.append((nombre, restantes - 1))
print(turnos)
```

Salida:

```text
['Ana', 'Luis', 'Marta', 'Ana', 'Marta', 'Marta']
```

Cada persona se encola de nuevo al final hasta agotar sus turnos. El costo es proporcional al número total de turnos atendidos.

## Pilas y colas en otros problemas

| Estructura | Orden | Operación clave | Ejemplo |
|---|---|---|---|
| Pila | LIFO | `append` / `pop` al final | deshacer, paréntesis, DFS |
| Cola | FIFO | `append` + `popleft` en `deque` | turnos, impresión, BFS |
| Lista | por índice | `lista[i]` | secuencias que se consultan por posición |
| Conjunto | sin orden garantizado | `in` / `add` | evitar duplicados y comprobar pertenencia |
| Diccionario | por clave | `d[clave]` | asociar un identificador con un valor |

Los recorridos de árboles y grafos usan estas estructuras: BFS usa una cola y DFS usa una pila o recursión. Lo verás en [Árboles y grafos](arboles-y-grafos.html). Si quieres implementar tus propias versiones y probarlas, haz [Práctica — estructuras](practica-estructuras.html).

## Errores frecuentes

- **Quitar el primer elemento de una lista en un ciclo.** `while cola: x = cola.pop(0)` es `O(n²)` si la cola tiene `n` elementos. Usa `deque.popleft()`.
- **Confundir la cima con el fondo.** En una pila solo debes leer o quitar el último elemento; acceder a `pila[0]` no es una operación de pila.
- **Olvidar comprobar si está vacía.** `pop()` o `popleft()` sobre una estructura vacía lanza `IndexError`; decide si tu contrato devuelve un valor especial o lanza una excepción y pruébalo.
- **Usar una lista como cola sin pensar en el costo.** Para pocos elementos funciona; el problema aparece con miles de extracciones.
- **Creer que `deque` es una lista.** No admite cortes arbitrarios como una lista y el acceso por índice en el centro es más lento; úsala para lo que fue diseñada.

## Cómo comprobar lo aprendido

1. Ejecuta el validador de paréntesis con `"({[]})"`, `"(]"`, `"([)]"` y `"((()))"`. Debes obtener `True`, `False`, `False`, `True`.
2. Escribe una pila con una lista y prueba el orden LIFO con `apilar("a")`, `apilar("b")`, `desapilar()`. Debe devolver `"b"` antes que `"a"`.
3. Simula una cola de tres nombres con `deque` y comprueba que salen en el orden en que entraron.
4. Explica con tus palabras por qué `pop(0)` cuesta `O(n)` y `popleft()` cuesta `O(1)` amortizado.
5. Modifica el ejemplo de turnos para que cada persona tenga una cantidad inicial distinta y verifica el orden de salida a mano.

Continúa con [Árboles y grafos](arboles-y-grafos.html) y [Tablas hash](tablas-hash.html).

## Preguntas para seguir explorando

- ¿Por qué un sistema operativo usa colas para atender procesos y una pila para las llamadas de funciones?
- ¿Qué operación extra necesitarías para convertir una cola en una cola con prioridad?
- ¿Cómo cambiaría el validador de paréntesis si además quisieras aceptar etiquetas HTML?
