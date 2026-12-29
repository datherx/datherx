---
titulo: "Tu primer programa en Python: variables, tipos y errores"
slug: primer-programa-python
tipo: disciplina
disciplina: Informática
tema: Variables, tipos, entrada/salida y lectura de errores
nivel: inicial
estado: verificado
fecha_revision: 2026-12-28
resumen: Cómo ejecutar Python, guardar valores en variables, pedir datos, mostrar resultados y leer un mensaje de error para encontrar la línea que falló.
prerrequisitos:
  - Haber leído Algoritmos y pseudocódigo
  - Conocer la idea de bit, byte y tipo de dato de Representación de datos
  - Tener un editor de texto y una terminal en tu entorno de práctica
fundamentos:
  - Un programa es una secuencia de instrucciones que la computadora ejecuta en orden
  - Las variables tienen un nombre y un tipo; el tipo determina qué operaciones aceptan
  - input siempre devuelve texto, así que hay que convertirlo antes de operar
  - Leer un traceback de abajo hacia arriba ahorra tiempo para encontrar un error
  - Los errores son información sobre el programa, no un veredicto sobre ti
relaciones:
  - prerrequisito:representacion-de-datos
  - prerrequisito:algoritmos-y-pseudocodigo
  - parte_de:informatica-mapa
  - relacionado_con:terminal-y-archivos
fuentes:
  - Python Software Foundation — «El tutorial de Python: Introducción informal a Python» — https://docs.python.org/es/3/tutorial/introduction.html
  - Python Software Foundation — «Usar el intérprete de Python» — https://docs.python.org/es/3/tutorial/interpreter.html
  - Python Software Foundation — «Errores y excepciones» — https://docs.python.org/es/3/tutorial/errors.html
  - Harvard University — CS50's Introduction to Programming with Python — https://cs50.harvard.edu/python/
limites:
  - Usa Python 3 y cubre solo lo necesario para empezar; no instala Python ni configura editores o entornos virtuales.
  - No es una referencia completa de tipos ni de operadores. Los detalles se consultan en la documentación oficial.
  - El texto exacto de un error cambia con la versión de Python y del sistema; lo importante es el tipo de error y la línea.
  - Los ejemplos no cubren manejo de excepciones; eso aparece en Control de flujo y se amplía en el Nivel 2.
---

## Objetivo de aprendizaje

Al terminar podrás escribir un programa corto en Python que pida datos, los convierta al tipo correcto, haga una operación y muestre un resultado con formato. También podrás leer un error y localizar la línea que lo causó.

## Cómo ejecutar Python

Puedes trabajar de dos formas:

- **Intérprete interactivo:** escribes `python3` en la terminal y pruebas instrucciones una por una. Sales con `exit()` o `Ctrl+D`.
- **Archivo de script:** guardas las instrucciones en un archivo con extensión `.py`, por ejemplo `convertir.py`, y lo ejecutas con `python3 convertir.py`.

Comprueba la versión antes de empezar:

```sh
python3 --version
```

Si el comando no existe o la versión es muy antigua, instala Python 3 en tu máquina virtual o contenedor de práctica. Los ejercicios de esta ficha se pueden hacer dentro de una VM o contenedor desechable; no necesitas modificar tu sistema principal.

## Variables y tipos

Una **variable** es un nombre que apunta a un valor. En Python se crea al asignarle un valor con `=`; no hace falta declarar el tipo. Los tipos básicos que usarás ahora son:

| Tipo | Ejemplos | Para qué sirve |
|---|---|---|
| `int` | `19`, `-4`, `0` | números enteros |
| `float` | `1.68`, `-0.5`, `3.0` | números con parte decimal |
| `str` | `"Ana"`, `'hola'`, `""` | texto |
| `bool` | `True`, `False` | verdadero o falso |
| `None` | `None` | ausencia de valor |

```python
nombre = "Ana"
edad = 19
estatura = 1.68
estudiante = True

print(nombre, edad, estatura, estudiante)
print(type(edad))       # <class 'int'>
print(type(estatura))   # <class 'float'>
```

Los nombres de variables distinguen mayúsculas y minúsculas: `Nombre` y `nombre` son diferentes. Por convención en Python se usa `snake_case` en minúsculas: `precio_total`, `nombre_cliente`. Los comentarios empiezan con `#` y no se ejecutan.

## Operaciones y texto

Los operadores aritméticos principales son:

| Operador | Significado | Ejemplo | Resultado |
|---|---|---|---|
| `+` | suma | `7 + 2` | `9` |
| `-` | resta | `7 - 2` | `5` |
| `*` | multiplicación | `7 * 2` | `14` |
| `/` | división | `7 / 2` | `3.5` |
| `//` | división entera | `7 // 2` | `3` |
| `%` | residuo | `7 % 2` | `1` |
| `**` | potencia | `2 ** 3` | `8` |

Fíjate en que `/` siempre devuelve un número decimal, aunque el resultado sea exacto: `6 / 2` es `3.0`. Si necesitas el residuo de una división, `%` es más claro que intentar deducirlo con decimales.

Para unir texto y valores se usan **f-strings**: una cadena con `f` delante y expresiones entre llaves. También puedes formatear decimales:

```python
precio = 19.9
cantidad = 3
total = precio * cantidad
print(f"{cantidad} artículos cuestan ${total:.2f}")
# 3 artículos cuestan $59.70
```

`:.2f` significa «muestra el número con dos cifras decimales». El redondeo de presentación no cambia el valor guardado en la variable.

## Entrada y salida

`print()` muestra datos en pantalla. `input()` pide texto al usuario y **siempre devuelve una cadena**, aunque la persona escriba un número. Por eso hay que convertir:

```python
nombre = input("¿Cómo te llamas? ").strip()
edad = int(input("¿Cuántos años tienes? "))
print(f"Hola, {nombre}. Dentro de un año tendrás {edad + 1}.")
```

`strip()` quita espacios al inicio y al final. `int()` convierte una cadena a entero; si el texto no es un número entero válido, el programa se detiene con `ValueError`. Para decimales usa `float(...)`. Ten cuidado con el separador decimal: en Python se escribe con punto (`3.5`); `float("3,5")` falla.

## Un programa completo

Guarda esto como `convertir.py` y ejecútalo en tu entorno de práctica:

```python
celsius = float(input("Temperatura en °C: "))
fahrenheit = celsius * 9 / 5 + 32
print(f"{celsius:.1f} °C equivalen a {fahrenheit:.1f} °F")
```

Prueba con `25`: la salida debe ser `25.0 °C equivalen a 77.0 °F`. Prueba con `-40`: debe dar `-40.0 °C equivalen a -40.0 °F`. Prueba con `0`: `32.0 °F`. Si escribes `abc`, el programa falla con `ValueError`; en la siguiente ficha aprenderás a validar la entrada para que no se caiga.

## Leer un mensaje de error

Cuando algo falla, Python muestra un **traceback**. Léelo de abajo hacia arriba:

```
Traceback (most recent call last):
  File "convertir.py", line 1, in <module>
    celsius = float(input("Temperatura en °C: "))
ValueError: could not convert string to float: 'abc'
```

La última línea dice el tipo de error y el problema. Las líneas anteriores indican el archivo y el número de línea. En este caso, `ValueError` avisa que `abc` no se puede convertir a `float`.

Errores comunes al empezar:

| Error | Causa típica |
|---|---|
| `SyntaxError` | falta un paréntesis, una comilla o dos puntos |
| `NameError` | usaste un nombre que no existe, por una errata |
| `TypeError` | mezclaste tipos incompatibles, como texto y número |
| `ValueError` | el tipo es correcto pero el valor no se puede convertir |
| `ZeroDivisionError` | dividiste entre cero |
| `IndentationError` | la indentación no corresponde a ningún bloque |

No borres el error completo: lo necesitas para encontrar la línea. Cambia una cosa a la vez y vuelve a ejecutar.

## Errores frecuentes

- **Olvidar convertir `input()`.** `edad + 1` falla si `edad` sigue siendo texto.
- **Usar coma decimal.** `float("3,14")` produce `ValueError`; escribe `3.14`.
- **Confundir `=` con `==`.** `=` asigna; `==` compara.
- **Usar el nombre de una función como variable.** Evita llamar `print` o `input` a tus variables.
- **Escribir mal un nombre.** Python distingue mayúsculas y minúsculas; `Edad` y `edad` no son lo mismo.
- **Suponer que `round` cambia la variable.** `round(x, 2)` devuelve un valor nuevo; no modifica `x` por sí solo.

## Cómo comprobar lo aprendido

1. Predice la salida de `print(7 / 2)`, `print(7 // 2)`, `print(7 % 2)` y `print(2 ** 3)`. Compruébalo en el intérprete. Resultados esperados: `3.5`, `3`, `1`, `8`.
2. Escribe un programa que pida tres calificaciones con `float(input(...))` y muestre su promedio con dos decimales. Pruébalo con `8`, `9` y `10`: debe mostrar `9.00`. Prueba también con `7.5`, `8.25` y `9.0`: debe mostrar `8.25`.
3. Corrige este programa para que funcione cuando el usuario escribe `20`:
   ```python
   edad = input("Edad: ")
   print("El año que viene tendrás", edad + 1)
   ```
   Explica qué error aparecía y por qué.
4. Provoca a propósito un `NameError` y un `ValueError`. Copia las últimas líneas de cada traceback y subraya dónde está el nombre mal escrito o el valor que no se pudo convertir.

## Preguntas para seguir explorando

- ¿Por qué `input()` devuelve texto en lugar de adivinar el tipo?
- ¿Qué diferencia hay entre `float("3.0")` y `int("3.0")`? ¿Por qué uno funciona y el otro no?
- ¿Qué ventaja tiene un f-string frente a unir cadenas con `+`?

Continúa con [Control de flujo](control-de-flujo.html) para que tu programa tome decisiones y repita pasos.

¿Quieres practicar este tema? En [DatherX Códice](https://datherx.github.io/codice/) puedes resolver los ejercicios 5, 6 y 7 de Tu primer programa en Python (Informática, Nivel 1).
