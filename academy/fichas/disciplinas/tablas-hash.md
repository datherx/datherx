---
titulo: "Tablas hash: asociación rápida, colisiones y factor de carga"
slug: tablas-hash
tipo: disciplina
disciplina: Informática
tema: Funciones hash, colisiones, encadenamiento y costo promedio
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-22
resumen: Cómo una tabla hash guarda pares clave-valor en tiempo promedio O(1), por qué ocurren colisiones, cómo resolverlas con encadenamiento y por qué el peor caso puede volverse lineal.
prerrequisitos:
  - Manejar diccionarios y conjuntos en Python
  - Escribir funciones y comprender costo promedio frente a peor caso
  - Entender listas y recorridos
fundamentos:
  - Una tabla hash usa una función hash para convertir una clave en un índice de una cubeta
  - Las colisiones ocurren cuando claves distintas caen en el mismo índice
  - El encadenamiento guarda una lista de pares en cada cubeta; el sondeo abierto busca otro espacio
  - Con buena función hash y factor de carga controlado, buscar e insertar cuestan O(1) en promedio
  - El peor caso es O(n) si todas las claves colisionan
relaciones:
  - prerrequisito:colecciones-basicas
  - prerrequisito:complejidad-algoritmica
  - prerrequisito:funciones-y-modularidad
  - parte_de:informatica-mapa
  - relacionado_con:arboles-y-grafos
  - relacionado_con:memoria-y-punteros-en-c
  - relacionado_con:practica-estructuras
  - relacionado_con:proyecto-nivel-2
fuentes:
  - Miller y Ranum — «Hashing» (Problem Solving with Algorithms and Data Structures) — https://runestone.academy/ns/books/published/pythonds/SortSearch/Hashing.html
  - Pat Morin — Open Data Structures (edición Python) — https://opendatastructures.org/
  - Python Software Foundation — «5. Estructuras de datos» — https://docs.python.org/es/3/tutorial/datastructures.html
  - Python Software Foundation — «Built-in Types» — https://docs.python.org/es/3/library/stdtypes.html
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Software Development Fundamentals — https://csed.acm.org/software-development-fundamentals/
limites:
  - La tabla de ejemplo tiene capacidad fija y no implementa redimensionamiento; sirve para entender el mecanismo, no para reemplazar un diccionario de producción.
  - No se estudian funciones hash criptográficas ni ataques avanzados de colisiones; solo se menciona el riesgo de un mal hash.
  - No se analiza en detalle el sondeo abierto, el borrado con marcas ni la implementación interna de dict en CPython.
  - Los costos O(1) son promedios con una función hash razonable y un factor de carga acotado; no son garantías para cualquier entrada.
---

## Objetivo de aprendizaje

Al terminar podrás explicar cómo una tabla hash transforma una clave en un índice, implementar una tabla con encadenamiento, demostrar una colisión con un ejemplo pequeño y explicar por qué el costo promedio es `O(1)` pero el peor caso puede ser `O(n)`.

## Por qué una tabla hash

Si guardas pares clave-valor en una lista y buscas una clave recorriendo todos los elementos, la búsqueda cuesta `O(n)`. Una **tabla hash** intenta un atajo: calcula un número a partir de la clave y lo usa como índice para ir casi directo a la posición donde está guardado el valor.

En Python usas `dict` y `set` todo el tiempo:

```python
edades = {"Ana": 19, "Luis": 21, "Marta": 18}
print(edades["Luis"])        # 21
print("Pedro" in edades)     # False
edades["Pedro"] = 20         # inserción
del edades["Ana"]            # eliminación
```

Detrás de un diccionario hay una tabla hash. En promedio, insertar, buscar y eliminar cuestan `O(1)`. Entender el mecanismo te ayuda a razonar sobre colisiones, memoria y peor caso.

## Función hash

Una **función hash** toma una clave y devuelve un entero en el rango de índices de la tabla. Por ejemplo, para un texto podrías sumar los códigos de sus caracteres y aplicar módulo:

```python
def hash_simple(clave, capacidad):
    return sum(ord(c) for c in clave) % capacidad
```

Una buena función hash debería:

1. **Ser determinista:** la misma clave siempre produce el mismo índice dentro de la misma tabla.
2. **Distribuir las claves de forma pareja:** evitar que muchas claves caigan en pocas cubetas.
3. **Ser rápida de calcular**, porque se ejecuta en cada operación.

Mejor que sumar códigos es usar un polinomio como el siguiente, que considera el orden de los caracteres:

```python
def hash_clave(clave, capacidad):
    total = 0
    for caracter in clave:  # recorre la clave
        total = (total * 31 + ord(caracter)) % capacidad
    return total
```

No es una función perfecta, pero reparte mejor que una suma simple y sirve para el ejercicio. En Python, la función `hash()` integrada combina este tipo de ideas y aleatoriza el hash de las cadenas por proceso; por eso no debes usar `hash("texto")` para guardar valores persistentes ni asumir que el orden de un `set` será igual en otra ejecución.

## Colisiones

Como hay más claves posibles que cubetas, por el principio de las casillas dos claves distintas pueden terminar en el mismo índice. Eso es una **colisión**. No es un error del programa: es algo inevitable que toda tabla hash debe manejar.

Con `hash_clave` y capacidad `2`, las claves `"A"` y `"C"` colisionan porque ambas caen en el índice `1`:

```text
hash_clave("A", 2) = (65) % 2 = 1
hash_clave("C", 2) = (67) % 2 = 1
```

### Encadenamiento

La solución más sencilla es el **encadenamiento**: cada cubeta es una lista de pares `(clave, valor)`. Si dos claves caen en la misma cubeta, ambas se guardan en la lista y al buscar se recorre esa lista corta comparando claves.

```python
class TablaHash:
    def __init__(self, capacidad=17):
        self.capacidad = capacidad
        self.cubetas = [[] for _ in range(capacidad)]
        self.tamano = 0

    def poner(self, clave, valor):
        indice = hash_clave(clave, self.capacidad)
        cubeta = self.cubetas[indice]
        for i, (clave_actual, _) in enumerate(cubeta):
            if clave_actual == clave:  # ¿ya existe?
                cubeta[i] = (clave, valor)   # reemplaza el valor
                return
        cubeta.append((clave, valor))
        self.tamano += 1

    def obtener(self, clave):
        indice = hash_clave(clave, self.capacidad)
        for clave_actual, valor in self.cubetas[indice]:
            if clave_actual == clave:  # coincide
                return valor
        raise KeyError(clave)

    def existe(self, clave):
        indice = hash_clave(clave, self.capacidad)
        return any(clave_actual == clave for clave_actual, _ in self.cubetas[indice])

    def __len__(self):
        return self.tamano
```

Prueba la tabla con varias claves:

```python
h = TablaHash(capacidad=5)
for nombre, edad in [("Ana", 19), ("Luis", 21), ("Marta", 18), ("Eva", 20)]:
    h.poner(nombre, edad)

print(len(h))               # 4
print(h.obtener("Luis"))    # 21
print(h.existe("Pedro"))    # False
print(h.existe("Ana"))      # True
```

Y ahora fuerza la colisión con capacidad 2:

```python
h2 = TablaHash(capacidad=2)
h2.poner("A", 1)
h2.poner("C", 2)
print(h2.cubetas[1])        # [('A', 1), ('C', 2)]
print(h2.obtener("C"))      # 2
print(len(h2))              # 2

h2.poner("A", 9)            # reemplaza, no aumenta el tamaño
print(h2.obtener("A"), len(h2))   # 9 2
```

En la cubeta 1 conviven `"A"` y `"C"`. Al buscar `"C"`, la tabla calcula el índice 1 y recorre esa lista comparando claves hasta encontrarla.

### Sondeo abierto (mención)

Otra estrategia es el **sondeo abierto**: si la posición calculada está ocupada, se prueba otra posición siguiendo una regla (por ejemplo, la siguiente disponible). El borrado se complica porque hay que dejar marcas para no cortar cadenas de búsqueda. Python usa técnicas de este tipo en sus diccionarios, pero aquí basta con entender la idea y el encadenamiento.

## Costo promedio y factor de carga

Sea `n` el número de claves guardadas y `m` la capacidad de la tabla. El **factor de carga** es `α = n / m`.

- Si `α` es pequeño (por ejemplo, menor que 1), las cubetas suelen tener pocos elementos y buscar cuesta `O(1)` en promedio.
- Si `α` crece mucho, las cadenas se alargan y el costo se acerca a `O(n)`.

Para mantener el costo promedio, las implementaciones reales **redimensionan**: cuando el factor de carga supera un umbral, crean una tabla más grande y vuelven a insertar todas las claves. Ese proceso cuesta `O(n)` en ese momento, pero ocurre pocas veces y el costo amortizado sigue siendo `O(1)` por operación.

El **peor caso** aparece cuando todas las claves colisionan en una misma cubeta: buscar o insertar recorre una lista de longitud `n` y cuesta `O(n)`. Un adversario que conozca una función hash débil podría provocar muchas colisiones; en sistemas reales se usan funciones hash de buena calidad y, en algunos entornos, aleatorización.

## Claves hashables y Python

En Python, las claves de un `dict` o los elementos de un `set` deben ser **hashables**: su valor no puede cambiar de forma que cambie su hash. Los tipos inmutables como `str`, `int` o una tupla de inmutables sirven; una lista no:

```python
d = {}
d[("Ana", 1)] = "ok"       # tupla: funciona
try:
    d[["Ana", 1]] = "no"   # lista: no es hashable
except TypeError as error:
    print(error)           # unhashable type: 'list'
```

Al contar frecuencias con un diccionario, cada clave única ocupa una entrada:

```python
texto = "sol luna sol mar luna sol"
frecuencias = {}
for palabra in texto.split():
    frecuencias[palabra] = frecuencias.get(palabra, 0) + 1
print(frecuencias["sol"])   # 3
```

La misma idea se puede implementar con la `TablaHash` del ejemplo usando `existe`, `obtener` y `poner`, aunque el diccionario integrado está más optimizado.

## Errores frecuentes

- **Creer que no puede haber colisiones.** Siempre pueden ocurrir; una tabla sin manejo de colisiones pierde datos.
- **Contar una clave reemplazada como nueva.** Al actualizar un valor existente, el tamaño no debe aumentar.
- **Usar una función hash que no depende de toda la clave.** Si ignoras parte del texto, muchas claves distintas caerán en la misma cubeta.
- **No controlar el factor de carga.** Una tabla con capacidad fija y miles de claves degenera en listas largas.
- **Suponer que el orden de iteración de un conjunto es estable.** En Python el orden de un `set` no está garantizado; si necesitas orden, usa una lista ordenada o `sorted(...)`.
- **Usar claves mutables.** Si modificas una clave después de insertarla, su hash puede cambiar y ya no la encontrarás donde la guardaste.
- **Confiar en el peor caso.** Que un diccionario sea rápido en pruebas normales no elimina la posibilidad de colisiones masivas con entradas adversarias.

## Cómo comprobar lo aprendido

1. Ejecuta la `TablaHash` con capacidad 5 y las claves `Ana`, `Luis`, `Marta`, `Eva`. Comprueba `len(h) == 4`, `h.obtener("Luis") == 21` y `h.existe("Pedro") == False`.
2. Fuerza una colisión con capacidad 2 y las claves `"A"` y `"C"`. Muestra `h2.cubetas[1]` y explica por qué tiene dos pares.
3. Actualiza `"A"` con `h2.poner("A", 9)` y verifica que `len(h2)` sigue siendo 2 y que `h2.obtener("A")` es 9.
4. Cuenta las frecuencias de `"sol luna sol mar luna sol"` con un diccionario y con tu propia tabla. En ambos casos `"sol"` debe dar 3.
5. Calcula el factor de carga de una tabla con 12 claves y capacidad 17. Respuesta: `12/17 ≈ 0.71`.

Aplica tablas hash y colas en [Proyecto de Nivel 2](proyecto-nivel-2.html). Para repasar la noción de promedio frente a peor caso, vuelve a [Complejidad algorítmica](complejidad-algoritmica.html).

## Preguntas para seguir explorando

- ¿Qué pasaría con el costo de búsqueda si la tabla nunca se redimensiona y recibe un millón de claves?
- ¿Por qué una lista no puede ser clave de un diccionario en Python?
- ¿Cómo afecta el tamaño de la tabla a la probabilidad de colisiones cuando la cantidad de claves es fija?
