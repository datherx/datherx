---
titulo: "Colecciones básicas: listas, tuplas, diccionarios y conjuntos"
slug: colecciones-basicas
tipo: disciplina
disciplina: Informática
tema: Listas, tuplas, diccionarios, conjuntos y recorridos
nivel: inicial
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo guardar varios valores en una lista, una tupla, un diccionario o un conjunto, cuándo elegir cada uno y qué errores aparecen al recorrerlos o copiarlos.
prerrequisitos:
  - Saber escribir funciones y ciclos for y while
  - Entender variables, tipos y listas por índice a nivel introductorio
fundamentos:
  - Las colecciones agrupan varios valores en una sola variable
  - Lista y tupla conservan orden; el diccionario asocia claves con valores; el conjunto evita duplicados
  - Los métodos de lista modifican la lista; algunas operaciones devuelven una nueva
  - Asignar una lista a otra variable copia la referencia, no los elementos
  - Recorrer una colección con ciclos permite calcular resúmenes y frecuencias
relaciones:
  - prerrequisito:control-de-flujo
  - prerrequisito:funciones-y-modularidad
  - parte_de:informatica-mapa
  - relacionado_con:representacion-de-datos

fuentes:
  - Python Software Foundation — «Estructuras de datos» — https://docs.python.org/es/3/tutorial/datastructures.html
  - Python Software Foundation — «Tipos incorporados: list, tuple, dict, set» — https://docs.python.org/es/3/builtins/stdtypes.html
  - Miller y Ranum — Problem Solving with Algorithms and Data Structures using Python (Runestone Academy) — https://runestone.academy/ns/books/published/pythonds/index.html
limites:
  - Cubre lo básico de list, tuple, dict y set en Python; no es un análisis de complejidad ni de tablas hash internas.
  - No cubre clases propias, colecciones ordenadas especializadas ni comprehensions como tema central.
  - Python es un lenguaje con colecciones muy flexibles; otros lenguajes exigen declarar tipos y tamaños.
  - Los ejemplos usan datos pequeños para concentrarse en la lógica.
---

## Objetivo de aprendizaje

Al terminar podrás crear y recorrer listas, tuplas, diccionarios y conjuntos, elegir la colección adecuada para un problema sencillo, explicar la diferencia entre copiar y compartir una lista, y evitar los errores más comunes al modificarlas o buscarlas.

## Cómo elegir una colección

| Colección | Orden | ¿Permite cambios? | ¿Duplicados? | Uso típico |
|---|---|---|---|---|
| `list` | sí, por índice | sí | sí | secuencia de datos que crece o cambia |
| `tuple` | sí, por índice | no | sí | registro fijo de valores que no cambia |
| `dict` | orden de inserción | sí | claves únicas | asociar un nombre con un valor |
| `set` | no garantizado | sí | no | saber si algo ya apareció o comparar grupos |

Ninguna es «la mejor»: depende de si necesitas posición, búsqueda por clave, evitar duplicados o inmutabilidad.

## Listas

Una lista se escribe con corchetes y guarda elementos en un orden. Cada elemento tiene un índice que empieza en 0.

```python
numeros = [10, 20, 30, 40, 50]
print(numeros[0])     # 10
print(numeros[-1])    # 50
print(numeros[1:4])   # [20, 30, 40]
print(len(numeros))   # 5

numeros.append(60)         # agrega al final
numeros[0] = 15            # cambia el primer elemento
ultimo = numeros.pop()     # quita y devuelve el último
numeros.sort()             # ordena la lista original
print(numeros)             # [15, 20, 30, 40, 50]
```

Los **cortes** o *slices* `[inicio:fin]` incluyen el inicio y excluyen el fin. `numeros[:3]` toma los primeros tres y `numeros[2:]` toma desde el índice 2 hasta el final.

`sort()` modifica la lista y devuelve `None`; `sorted(numeros)` devuelve una lista nueva ordenada sin tocar la original. Confundirlos es un error clásico:

```python
resultado = numeros.sort()
print(resultado)   # None
```

## Alias y copia

Asignar una lista a otra variable no la copia: ambas apuntan a la **misma** lista.

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)        # [1, 2, 3, 4]

c = a.copy()
c.append(5)
print(a)        # [1, 2, 3, 4]
print(c)        # [1, 2, 3, 4, 5]
```

Si quieres una lista independiente, usa `a.copy()` o `list(a)`. Esto importa cuando pasas listas a funciones: si llenas un resultado dentro de la lista que recibiste, estás modificando la original.

No modifiques una lista mientras la recorres: si eliminas elementos, el índice avanza y puedes saltarte el siguiente. Es más seguro construir una lista nueva con los elementos que quieres conservar.

## Tuplas

Una tupla es una secuencia ordenada que no se puede modificar. Se escribe con paréntesis (aunque los paréntesis a veces se omiten) y sirve para valores que van juntos y no deben cambiar.

```python
punto = (2, 3)
x, y = punto
print(x, y)      # 2 3

un_solo_elemento = (5,)
print(type(un_solo_elemento))  # <class 'tuple'>
```

La coma de `(5,)` es necesaria; `(5)` es solo el número 5 entre paréntesis. Como las tuplas son inmutables, también sirven como claves de diccionario.

## Diccionarios

Un diccionario asocia **claves** con **valores**. Las claves no se repiten; en Python 3.7 o posterior, el diccionario conserva el orden en que se insertaron.

```python
edades = {"Ana": 19, "Luis": 21}
print(edades["Ana"])          # 19
print(edades.get("Marta"))    # None
print(edades.get("Marta", 0)) # 0
edades["Marta"] = 18          # agrega una nueva clave

for nombre, edad in edades.items():
    print(f"{nombre}: {edad}")
```

Si usas `edades["Marta"]` cuando la clave no existe, obtienes `KeyError`. Cuando la clave puede faltar, `.get(clave, valor_por_defecto)` es más seguro. Las claves deben ser de un tipo inmutable como `str`, `int` o una tupla; una lista no sirve como clave.

Un uso muy común es contar frecuencias:

```python
texto = "banana"
frecuencias = {}
for letra in texto:
    frecuencias[letra] = frecuencias.get(letra, 0) + 1
print(frecuencias)   # {'b': 1, 'a': 3, 'n': 2}
```

## Conjuntos

Un conjunto guarda elementos únicos sin orden garantizado. Se crea con `set()` o con llaves con elementos; cuidado: `{}` crea un diccionario vacío, no un conjunto vacío.

```python
a = {1, 2, 3}
b = {3, 4}
print(sorted(a | b))   # [1, 2, 3, 4]  unión
print(sorted(a & b))   # [3]           intersección
print(sorted(a - b))   # [1, 2]        diferencia

print(len(set(["manzana", "pera", "manzana"])))  # 2
print(3 in a)          # True
```

El conjunto vacío se escribe `set()`. Un conjunto no permite índice; si necesitas orden, conviértelo con `sorted(...)` o `list(...)`.

## Cadenas: procesar texto

Una cadena (`str`) es una **secuencia inmutable** de caracteres Unicode. Se puede indexar y recorrer como una lista, pero no modificar en su lugar: `texto[0] = "X"` falla; se crea una cadena nueva con métodos o concatenación.

```python
frase = "  Hola, mundo. Hola, Python.  "
limpia = frase.strip().lower()
print(limpia)                       # "hola, mundo. hola, python."
print(limpia.split())               # ['hola,', 'mundo.', 'hola,', 'python.']
print(limpia.replace("hola", "adiós"))
print("-".join(["a", "b", "c"]))    # "a-b-c"
print(limpia.startswith("hola"))    # True
print(limpia.find("python"))        # posición de la subcadena o -1
print(limpia.count("hola"))         # 2
```

Operaciones habituales con texto:

- **Limpieza:** `strip()`, `lstrip()`, `rstrip()` quitan espacios o caracteres indicados; `lower()`/`upper()` normalizan mayúsculas; `casefold()` es más agresivo para comparar sin distinguir mayúsculas en varios idiomas.
- **División y unión:** `split(sep)` separa; sin argumento parte por cualquier espacio y elimina vacíos; `splitlines()` separa por saltos de línea; `join(iterable)` une con un separador, más eficiente que concatenar en un ciclo.
- **Búsqueda y reemplazo:** `in`, `find()`, `index()`, `startswith()`, `endswith()`, `replace()`, `count()`. Para patrones complejos se usa el módulo `re` (expresiones regulares), que conviene reservar para cuando los métodos simples no bastan.
- **Formato:** f-strings (`f"{nombre}: {nota:.1f}"`) y `str.format()`; para tablas simples `ljust`, `rjust` y `center` alinean texto.
- **Unicode:** `len("ñ")` cuenta caracteres, no bytes; al leer archivos hay que indicar `encoding="utf-8"` y al comparar textos de usuarios conviene normalizar (`unicodedata.normalize("NFC", texto)`) porque una `ñ` puede estar compuesta por dos code points. [Representación de datos](representacion-de-datos.html) explica la diferencia entre caracteres y bytes.

Un ejemplo integrado: contar palabras de un texto y mostrar las más frecuentes.

```python
from collections import Counter

def palabras_frecuentes(texto, n=3):
    palabras = texto.lower().split()
    palabras = [p.strip(".,;:¡!¿?()\"'") for p in palabras if p.strip(".,;:¡!¿?()\"'")]
    return Counter(palabras).most_common(n)

print(palabras_frecuentes("Hola, mundo. Hola, Python. Adiós, mundo."))
# [('hola', 2), ('mundo', 2), ('python', 1)]
```

`Counter` es un diccionario especializado; también se puede resolver con un `dict` normal y un ciclo. Ten cuidado con `split()` sobre textos enormes: crea una lista de todas las palabras en memoria; para archivos grandes se procesa línea por línea. El **procesamiento de cadenas** aparece en validación de formularios, análisis de registros, plantillas, limpieza de datos y compiladores (el análisis léxico es, en parte, recorrer y cortar cadenas con reglas). [Práctica — automatización con shell](practica-automatizacion-shell.html) muestra cómo herramientas de terminal (`cut`, `awk`, `sed`) procesan texto sin escribir un programa completo.

## Combinar con funciones

Las colecciones se llevan bien con funciones que reciben una secuencia y devuelven un resultado:

```python
def contar_pares(numeros):
    pares = 0
    for n in numeros:
        if n % 2 == 0:
            pares += 1
    return pares

def promedio(numeros):
    if not numeros:
        return None
    return sum(numeros) / len(numeros)

print(contar_pares([1, 2, 4, 7, 8]))   # 3
print(promedio([9, 7, 8]))             # 8.0
print(promedio([]))                    # None
```

`sum` y `len` son funciones incorporadas que ya trabajan con secuencias. El caso de la lista vacía en `promedio` evita una división entre cero.

## Errores frecuentes

- **Índice fuera de rango.** `IndexError: list index out of range` aparece si pides una posición que no existe.
- **Creer que los cortes incluyen el final.** `[1:4]` toma los índices 1, 2 y 3.
- **Guardar el resultado de `sort()`.** Devuelve `None`; la lista ya quedó ordenada en su lugar.
- **Compartir una lista sin querer.** `b = a` crea un alias; usa `.copy()` si quieres independencia.
- **Modificar una lista mientras la recorres.** Puedes saltarte elementos; crea una nueva.
- **Usar `{}` como conjunto vacío.** Es un diccionario; para conjunto vacío usa `set()`.
- **Buscar una clave inexistente con `[]`.** Usa `.get()` si puede faltar.
- **Pensar que un conjunto conserva orden.** No lo asumas; usa `sorted()` cuando necesites un orden estable.

## Cómo comprobar lo aprendido

1. Dada `frutas = ["manzana", "pera", "manzana", "uva"]`, calcula cuántas frutas distintas hay y cuántas veces aparece cada una. Resultados esperados: 3 distintas; `manzana` 2, `pera` 1, `uva` 1.
2. Con `numeros = [10, 20, 30, 40, 50]`, predice `numeros[:2]`, `numeros[3:]` y `numeros[-1]`. Resultados: `[10, 20]`, `[40, 50]`, `50`.
3. Escribe `promedio(numeros)` como en el ejemplo y pruébala con `[]`, `[5]` y `[9, 7, 8]`. Resultados: `None`, `5.0`, `8.0`.
4. Predice la salida:
   ```python
   a = [1, 2]
   b = a
   b.append(3)
   c = a.copy()
   c.append(4)
   print(a, c)
   ```
   Resultado esperado: `[1, 2, 3] [1, 2, 3, 4]`.

## Preguntas para seguir explorando

- ¿Cuándo usarías una tupla en lugar de una lista?
- ¿Por qué un diccionario encuentra una clave rápido aunque tenga muchas entradas? (Lo verás con tablas hash en el Nivel 2.)
- ¿Cómo contarías las palabras de un texto usando un diccionario? Inténtalo; lo necesitarás en el proyecto de Nivel 1.

Continúa con [Terminal y archivos](terminal-y-archivos.html) o practica con [la práctica del primer programa](practica-primer-programa.html).

¿Quieres practicar este tema? En [DatherX Códice](https://datherx.github.io/codice/) puedes resolver los ejercicios 14, 15 y 16 de Colecciones básicas (Informática, Nivel 1).
