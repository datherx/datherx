---
titulo: "Práctica — pila, cola y paréntesis equilibrados"
slug: practica-estructuras
tipo: practica
disciplina: Informática
tema: Implementación y pruebas de pila, cola, paréntesis equilibrados y turnos
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-22
resumen: Práctica guiada para implementar una pila LIFO y una cola FIFO con sus contratos, resolver paréntesis equilibrados y simular turnos, todo con pruebas automáticas en una carpeta temporal.
prerrequisitos:
  - Haber leído Listas, pilas y colas
  - Haber leído Recursión o entender la idea de pila de llamadas
  - Escribir clases y funciones en Python
  - Tener Python 3 en una VM, contenedor o carpeta temporal desechable
fundamentos:
  - Una pila sigue LIFO y una cola FIFO; su contrato define qué operaciones existen y qué hacen al estar vacías
  - collections.deque permite operar en ambos extremos con costo O(1) amortizado
  - Los paréntesis equilibrados se validan apilando aperturas y comparando cierres
  - Las pruebas deben cubrir estructura vacía, orden de salida y errores esperados
relaciones:
  - prerrequisito:listas-pilas-y-colas
  - prerrequisito:recursion
  - aplicacion_de:listas-pilas-y-colas
  - aplicacion_de:colecciones-basicas
  - parte_de:informatica-mapa
  - relacionado_con:practica-complejidad
  - relacionado_con:proyecto-nivel-2
fuentes:
  - Miller y Ranum — Problem Solving with Algorithms and Data Structures using Python (Runestone Academy) — https://runestone.academy/ns/books/published/pythonds/index.html
  - Pat Morin — Open Data Structures (edición Python) — https://opendatastructures.org/
  - Python Software Foundation — «collections — Container datatypes» — https://docs.python.org/es/3/library/collections.html
  - Python Software Foundation — «5. Estructuras de datos» — https://docs.python.org/es/3/tutorial/datastructures.html
limites:
  - Práctica de bajo riesgo: se ejecuta en una VM, contenedor o carpeta temporal con datos inventados; no usa sudo ni datos personales.
  - Las implementaciones son didácticas; en código real de Python puedes usar listas como pila y deque como cola sin escribir clases propias.
  - No se mide memoria ni se analiza el costo amortizado con demostración formal; el objetivo es el contrato y el uso correcto.
  - No cubre colas con prioridad, listas enlazadas completas ni hilos.
---

## Qué vas a construir

Un módulo `estructuras.py` con cuatro piezas:

- La clase `Pila`, con operaciones LIFO: `apilar`, `desapilar`, `cima`, `esta_vacia` y `len`.
- La clase `Cola`, con operaciones FIFO usando `collections.deque`: `encolar`, `desencolar`, `frente`, `esta_vacia` y `len`.
- La función `expresion_equilibrada(texto)`, que comprueba si `()`, `[]` y `{}` están bien balanceados usando tu `Pila`.
- La función `turnos(participantes, vueltas)`, que simula rondas con tu `Cola`.

Después escribirás `pruebas_estructuras.py` para comprobar el orden de salida, los casos vacíos y los errores esperados. Esta práctica aplica [Listas, pilas y colas](listas-pilas-y-colas.html).

## Materiales y entorno

- Una VM, contenedor o terminal desechable con Python 3.
- Terminal y editor de texto.
- Datos inventados escritos por ti; no necesitas archivos externos.
- **Nivel de riesgo: bajo.** No uses `sudo` ni conexión a internet.

Prepara una carpeta temporal:

```sh
python3 --version
mkdir -p /tmp/practica-estructuras
cd /tmp/practica-estructuras
pwd
```

Si `pwd` no muestra `/tmp/practica-estructuras`, detente y revisa. Trabaja solo dentro de esa carpeta. Si quieres repasar el aislamiento, lee [Práctica aislada](laboratorio-aislado-verificacion.html).

## Contrato

| Operación | Comportamiento |
|---|---|
| `Pila()` | crea una pila vacía |
| `apilar(valor)` | agrega el valor arriba |
| `desapilar()` | quita y devuelve el valor de arriba; si está vacía lanza `IndexError` |
| `cima()` | devuelve el valor de arriba sin quitarlo; si está vacía lanza `IndexError` |
| `esta_vacia()` | devuelve `True` si no tiene elementos |
| `len(pila)` | cantidad de elementos |
| `Cola()` | crea una cola vacía |
| `encolar(valor)` | agrega el valor al final |
| `desencolar()` | quita y devuelve el primero; si está vacía lanza `IndexError` |
| `frente()` | devuelve el primero sin quitarlo; si está vacía lanza `IndexError` |
| `esta_vacia()` | devuelve `True` si no tiene elementos |
| `len(cola)` | cantidad de elementos |
| `expresion_equilibrada(texto)` | devuelve `True` si los símbolos `()`, `[]`, `{}` cierran en el orden correcto; ignora los demás caracteres |
| `turnos(participantes, vueltas)` | devuelve la lista de nombres atendidos en cada vuelta; si `vueltas < 1` lanza `ValueError` |

Reglas:

- `Pila` puede guardar sus datos en una lista; `Cola` debe usar `collections.deque` por eficiencia.
- No uses `pop(0)` en una lista para desencolar.
- Los métodos internos no forman parte del contrato; prueba solo la interfaz pública.

## Procedimiento

### Paso 1: escribir la pila

Crea `estructuras.py` y empieza por la pila:

```python
class Pila:
    def __init__(self):
        self._datos = []

    def apilar(self, valor):
        self._datos.append(valor)

    def desapilar(self):
        if not self._datos:
            raise IndexError("La pila está vacía")
        return self._datos.pop()

    def cima(self):
        if not self._datos:
            raise IndexError("La pila está vacía")
        return self._datos[-1]

    def esta_vacia(self):
        return not self._datos

    def __len__(self):
        return len(self._datos)
```

Prueba rápido en una sesión interactiva:

```python
from estructuras import Pila

p = Pila()
p.apilar("a")
p.apilar("b")
print(p.cima())        # b
print(p.desapilar())   # b
print(len(p))          # 1
```

### Paso 2: escribir la cola

Agrega al mismo archivo:

```python
from collections import deque


class Cola:
    def __init__(self):
        self._datos = deque()

    def encolar(self, valor):
        self._datos.append(valor)

    def desencolar(self):
        if not self._datos:
            raise IndexError("La cola está vacía")
        return self._datos.popleft()

    def frente(self):
        if not self._datos:
            raise IndexError("La cola está vacía")
        return self._datos[0]

    def esta_vacia(self):
        return not self._datos

    def __len__(self):
        return len(self._datos)
```

Comprueba el orden FIFO:

```python
from estructuras import Cola

c = Cola()
c.encolar("Ana")
c.encolar("Luis")
print(c.frente())       # Ana
print(c.desencolar())   # Ana
print(c.desencolar())   # Luis
```

### Paso 3: paréntesis equilibrados

Agrega una función que use tu `Pila`:

```python
def expresion_equilibrada(texto):
    pares = {")": "(", "]": "[", "}": "{"}
    pila = Pila()
    for caracter in texto:
        if caracter in "([{":
            pila.apilar(caracter)
        elif caracter in pares:
            if pila.esta_vacia() or pila.desapilar() != pares[caracter]:
                return False
    return pila.esta_vacia()
```

Prueba los casos importantes:

```python
print(expresion_equilibrada("({[]})"))   # True
print(expresion_equilibrada("(]"))       # False
print(expresion_equilibrada("([)]"))     # False
print(expresion_equilibrada("((()))"))   # True
print(expresion_equilibrada(""))         # True
```

Observa que `([)]` debe dar `False`: la pila obliga a cerrar primero el corchete, no el paréntesis.

### Paso 4: turnos con cola

Agrega una función que rote a los participantes hasta dar `vueltas` rondas:

```python
def turnos(participantes, vueltas):
    if vueltas < 1:
        raise ValueError("vueltas debe ser al menos 1")
    cola = Cola()
    for nombre in participantes:
        cola.encolar((nombre, 1))
    resultado = []
    while not cola.esta_vacia():
        nombre, vuelta = cola.desencolar()
        resultado.append(nombre)
        if vuelta < vueltas:
            cola.encolar((nombre, vuelta + 1))
    return resultado
```

Con `["Ana", "Luis", "Marta"]` y `2` vueltas, la salida debe ser:

```text
['Ana', 'Luis', 'Marta', 'Ana', 'Luis', 'Marta']
```

### Paso 5: escribir las pruebas

Crea `pruebas_estructuras.py`:

```python
from estructuras import Pila, Cola, expresion_equilibrada, turnos

pila = Pila()
assert pila.esta_vacia() and len(pila) == 0
pila.apilar("a")
pila.apilar("b")
assert pila.cima() == "b"
assert pila.desapilar() == "b"
assert pila.desapilar() == "a"
assert pila.esta_vacia()
try:
    pila.desapilar()
except IndexError:
    pass
else:
    raise AssertionError("La pila vacía debió lanzar IndexError")

cola = Cola()
assert cola.esta_vacia() and len(cola) == 0
cola.encolar("Ana")
cola.encolar("Luis")
assert cola.frente() == "Ana"
assert cola.desencolar() == "Ana"
assert cola.desencolar() == "Luis"
assert cola.esta_vacia()
try:
    cola.desencolar()
except IndexError:
    pass
else:
    raise AssertionError("La cola vacía debió lanzar IndexError")

assert expresion_equilibrada("({[]})")
assert expresion_equilibrada("")
assert not expresion_equilibrada("(]")
assert not expresion_equilibrada("([)]")
assert not expresion_equilibrada("((")
assert expresion_equilibrada("hola (mundo) [ok]")

assert turnos(["Ana", "Luis", "Marta"], 2) == [
    "Ana", "Luis", "Marta", "Ana", "Luis", "Marta"
]
assert turnos([], 2) == []
try:
    turnos(["Ana"], 0)
except ValueError:
    pass
else:
    raise AssertionError("vueltas=0 debió lanzar ValueError")

print("Pruebas de estructuras: OK")
```

Ejecuta:

```sh
python3 pruebas_estructuras.py
```

Debe imprimir `Pruebas de estructuras: OK`. Si falla, revisa primero el caso que reporta el `assert`: casi siempre es un método que no comprueba si la estructura está vacía o una cola que no respeta el orden FIFO.

### Paso 6: experimentar con una variante

Cambia la prueba de `turnos` para simular estas vueltas iniciales: Ana 2, Luis 1 y Marta 3 (en lugar de recibir un número igual de vueltas para todos). Antes de programar, escribe a mano el orden esperado para:

```text
Ana (2), Luis (1), Marta (3)
```

Después implementa una función `turnos_distintos(iniciales)` donde `iniciales` sea una lista de parejas `(nombre, rondas)`, y comprueba tu predicción. Este paso no se califica en la rúbrica, pero te ayuda a ver que la cola no depende del problema concreto.

### Paso 7: limpiar

Sal de la carpeta y borra solo la tuya, después de comprobar la ruta:

```sh
cd /tmp
pwd
ls -d /tmp/practica-estructuras
rm -r /tmp/practica-estructuras
[ -d /tmp/practica-estructuras ] && echo "Aún existe" || echo "Limpieza OK"
```

Si `pwd` no es `/tmp` o la ruta no coincide exactamente, no borres nada.

## Evidencia que debes guardar

1. `estructuras.py` y `pruebas_estructuras.py`.
2. La salida de `python3 pruebas_estructuras.py`, con `Pruebas de estructuras: OK`.
3. Una nota breve que explique por qué la cola usa `deque` y no `lista.pop(0)`.
4. La predicción escrita a mano del paso 6 y el resultado de tu variante, si la hiciste.

Puedes guardar el registro en [Laboratorios](laboratorios.html) o en [Mi aprendizaje](mi-aprendizaje.html); esos datos quedan solo en tu navegador.

## Cómo se evalúa

| Criterio | Puntos |
|---|---:|
| `Pila` y `Cola` cumplen el contrato, incluidos los errores al estar vacías | 30 |
| `expresion_equilibrada` y `turnos` funcionan con los casos de prueba | 25 |
| `pruebas_estructuras.py` pasa completo | 20 |
| Explicación del uso de `deque` y del orden LIFO/FIFO | 15 |
| Evidencia completa y limpieza verificada | 10 |

La rúbrica es de autoevaluación; no es una calificación oficial. Para seguir construyendo, continúa con [Proyecto de Nivel 2](proyecto-nivel-2.html).
