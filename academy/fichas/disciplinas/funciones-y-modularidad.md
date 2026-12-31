---
titulo: "Funciones y modularidad: descomponer un problema en piezas"
slug: funciones-y-modularidad
tipo: disciplina
disciplina: Informática
tema: Funciones, parámetros, retorno, ámbito y módulos
nivel: inicial
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo nombrar y encapsular partes de un programa con funciones, distinguir print de return, entender el ámbito de las variables y separar código en módulos.
prerrequisitos:
  - Haber escrito programas con variables, condicionales y ciclos
  - Saber leer un traceback sencillo
fundamentos:
  - Una función encapsula una tarea con nombre, entradas y resultado
  - return devuelve un valor; print solo lo muestra en pantalla
  - Los parámetros y variables locales viven dentro de la función
  - Los módulos agrupan funciones y permiten importarlas desde otros archivos
  - Una función clara hace una sola cosa y se puede probar por separado
relaciones:
  - prerrequisito:control-de-flujo
  - parte_de:informatica-mapa
  - amplia:primer-programa-python
  - relacionado_con:depuracion-y-herramientas-de-desarrollo
  - relacionado_con:pruebas-de-software

fuentes:
  - Python Software Foundation — «Más herramientas para controlar el flujo: Definir funciones» — https://docs.python.org/es/3/tutorial/controlflow.html#defining-functions
  - Python Software Foundation — «Módulos» — https://docs.python.org/es/3/tutorial/modules.html
  - Allen Downey — Think Python (3.ª edición) — https://allendowney.github.io/ThinkPython/
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Software Development Fundamentals — https://csed.acm.org/software-development-fundamentals/
limites:
  - Cubre funciones básicas, parámetros con valor por defecto, ámbito local y módulos sencillos.
  - No cubre cierres, decoradores, recursión, clases ni paquetes instalables; las bibliotecas, las APIs y la depuración se introducen y se amplían en Depuración y herramientas de desarrollo.
  - Los conceptos de diseño de software se retoman en el Nivel 4; aquí el foco es la mecánica y el buen nombre.
  - Los ejemplos usan Python; otros lenguajes tienen reglas de ámbito y paso de parámetros distintas.
---

## Objetivo de aprendizaje

Al terminar podrás dividir un programa en funciones pequeñas, decidir qué devuelven y qué imprimen, explicar dónde vive cada variable y separar funciones en un archivo que otra parte del programa importe.

## Por qué funciones

Imagina que necesitas calcular el precio con impuesto en cinco partes de un programa. Si copias la fórmula cinco veces y un día cambia la tasa, tendrás que encontrarla y corregirla en cinco lugares. Si la guardas en una función `precio_con_iva`, cambias un solo lugar y todas las llamadas quedan actualizadas.

Las funciones también sirven para **nombrar una idea**: `es_mayor_de_edad(edad)`, `calcular_promedio(notas)`, `formatear_reporte(...)`. Un buen nombre de función dice qué hace; el cuerpo dice cómo.

## Definir y llamar

```python
def promedio(a, b, c):
    """Devuelve el promedio de tres números."""
    return (a + b + c) / 3

def imprimir_resultado(valor):
    print(f"Resultado: {valor:.2f}")

nota = promedio(8, 9, 10)
imprimir_resultado(nota)
```

Anatomía:

- `def` empieza la definición.
- `promedio` es el nombre.
- `(a, b, c)` son los **parámetros**: variables locales que reciben los argumentos.
- La línea de triple comilla es una **docstring** que describe la función.
- `return` termina la función y devuelve un valor a quien la llamó.
- La llamada `promedio(8, 9, 10)` sustituye los parámetros por esos valores y evalúa el cuerpo.

La diferencia entre `return` y `print` es clave. `print` muestra algo en pantalla y devuelve `None`; `return` entrega un valor para que el programa lo use, lo guarde o lo pase a otra función. Si una función calcula un promedio y solo lo imprime, no puedes sumar ese promedio después sin volver a capturarlo.

```python
def sumar(a, b):
    print(a + b)        # imprime 5, pero devuelve None

def sumar_bien(a, b):
    return a + b        # devuelve 5

resultado = sumar_bien(2, 3)
print(resultado * 2)    # 10
```

## Parámetros y valores por defecto

Puedes pasar argumentos por posición o por nombre, y dar valores por defecto:

```python
def precio_con_iva(precio, tasa=0.16):
    return round(precio * (1 + tasa), 2)

print(precio_con_iva(100))          # 116.0
print(precio_con_iva(100, 0.08))    # 108.0
print(precio_con_iva(tasa=0.08, precio=100))  # 108.0
```

Los parámetros con valor por defecto van al final. `round(..., 2)` redondea a dos decimales porque, como viste en Representación de datos, multiplicar por `1.16` puede dar `115.99999999999999` en punto flotante; redondear aquí es parte de la regla del negocio (pesos y centavos), no un adorno.

Evita usar una lista o un diccionario como valor por defecto mutable; se comparte entre llamadas. Si necesitas un valor por defecto que sea una colección, usa `None` y créala dentro de la función. Es un error que se entiende mejor cuando ya manejas colecciones, pero conviene reconocerlo.

## Ámbito de las variables

El **ámbito** es la zona donde un nombre existe. Los parámetros y las variables asignadas dentro de una función son **locales**: viven mientras la función se ejecuta y no cambian variables del mismo nombre fuera de ella.

```python
x = 10

def cambiar():
    x = 5
    print("dentro:", x)

cambiar()        # dentro: 5
print("fuera:", x)  # fuera: 10
```

La `x` de `cambiar` es una variable local distinta de la `x` global. Si una función necesita un valor de afuera, pásalo como parámetro; si necesita devolver un resultado, usa `return`. Modificar variables globales desde dentro de las funciones hace difícil seguir el flujo del programa y complica las pruebas.

Dentro de una función, Python busca un nombre en este orden aproximado: local, funciones que la encierran, global, incorporados. No necesitas memorizar siglas todavía; basta con que sepas que asignar dentro de una función crea una variable local salvo que declares otra cosa, y que eso casi nunca es lo que quieres.

## Modularidad: archivos que se importan

Cuando un programa crece, repartes las funciones en archivos llamados **módulos**. Un módulo es un archivo `.py` cuyo nombre se puede importar sin la extensión.

```python
# utilidades.py
IVA = 0.16

def precio_con_iva(precio, tasa=IVA):
    return round(precio * (1 + tasa), 2)
```

```python
# main.py
from utilidades import precio_con_iva

def main():
    print(precio_con_iva(100))

if __name__ == "__main__":
    main()
```

Guarda ambos archivos en la misma carpeta y ejecuta `python3 main.py` desde esa carpeta. La línea `if __name__ == "__main__":` hace que `main()` se ejecute solo cuando corres el archivo directamente, no cuando otro programa lo importa. Esa es la razón por la que una prueba puede hacer `from contador import contar` sin que el programa pida datos por teclado.

También puedes usar `import utilidades` y llamar `utilidades.precio_con_iva(100)`. La versión con `from ... import ...` es cómoda para programas pequeños; con módulos grandes conviene ver de dónde viene cada nombre.

## Bibliotecas, APIs y depuración

Una **biblioteca** es código que otra persona escribió y que puedes reutilizar: la biblioteca estándar de Python trae `math`, `random`, `json`, `datetime`, `pathlib`, `collections` y muchas más. Una **API** (*Application Programming Interface*) es el contrato que una biblioteca o servicio expone: nombres de funciones, parámetros, tipos, valores de retorno, errores y garantías. Usar una biblioteca sin leer su contrato es como llamar a una función sin saber qué recibe.

```python
import math
from collections import Counter
from pathlib import Path

print(math.gcd(48, 18))          # 6
print(math.sqrt(2))              # 1.4142135623730951
print(Counter("banana").most_common(2))  # [('a', 3), ('n', 2)]
print(Path("notas.txt").suffix)  # .txt (no lee el archivo)
```

Buenas prácticas al usar bibliotecas y APIs:

- **Lee la documentación de la versión que tienes instalada** (`help(funcion)`, `pydoc`, documentación oficial). Las firmas cambian entre versiones mayores.
- **Aísla dependencias externas.** Para paquetes de terceros se usa un entorno virtual (`python3 -m venv .venv`, activarlo e instalar con `pip install`); así no mezclas versiones entre proyectos. Un archivo `requirements.txt` o `pyproject.toml` fija lo necesario para reproducir el entorno.
- **Maneja los errores de la API.** Una función puede lanzar excepciones (`FileNotFoundError`, `ValueError`, `TimeoutError`) o devolver `None`; documenta y prueba esos casos, no solo el camino feliz.
- **Revisa licencias y mantenimiento** antes de añadir una dependencia: quién la mantiene, cada cuánto se actualiza, qué licencia tiene y si de verdad ahorra más trabajo del que cuesta.
- **No reinventes lo básico ni lo inseguro:** usa `json` en vez de parsear a mano, `secrets` en vez de `random` para contraseñas, `sqlite3` con parámetros en vez de concatenar SQL.

### Depurar cuando algo falla

Un **error** no se corrige adivinando. El método básico: reproducir el fallo, aislar la función o línea, formular una hipótesis, probarla y corregir la causa. Herramientas mínimas:

- **Mensaje de error y traceback:** léelo de abajo hacia arriba; la última línea dice el tipo de error y la anterior señala el archivo y la línea. Un `NameError` suele ser un nombre mal escrito; un `TypeError`, un argumento con tipo inesperado; un `IndexError`, un índice fuera de rango.
- **Impresiones y aserciones:** `print(valor, type(valor))` en el lugar sospechoso o `assert condicion` para invariantes internas. Para validar datos externos usa `if` y excepciones, no `assert` (se desactiva con `python -O`).
- **Depurador `pdb`:** ejecuta `python3 -m pdb programa.py` o inserta `breakpoint()`; con `n` avanzas, `s` entras a una función, `p expr` inspeccionas una variable, `w` ves la pila y `c` continúas. [Depuración y herramientas de desarrollo](depuracion-y-herramientas-de-desarrollo.html) enseña el flujo completo con `pdb`, `gdb`, IDE y linters.
- **Pruebas pequeñas:** convierte el caso que falla en una prueba automática (`assert`) para que no vuelva a romperse. [Pruebas de software](pruebas-de-software.html) explica cómo organizarlas.

Un ejemplo típico: `promedio([])` lanza `ZeroDivisionError` porque `len([])` es 0. El traceback señala la línea de la división; reproduce con una lista vacía, decide si el contrato debe devolver `None` o lanzar `ValueError`, corrígelo y añade una prueba con lista vacía. Ese ciclo —reproducir, entender, corregir, blindar— es más valioso que memorizar excepciones.

## Cómo diseñar funciones

- **Una sola responsabilidad:** si el nombre dice «y» («leer y validar y guardar»), probablemente sean varias funciones.
- **Nombres claros:** `calcular_total` dice más que `func1` o `procesar`.
- **Pocos parámetros:** si una función recibe diez datos, quizá necesita una estructura o dividirse.
- **Entradas y salida explícitas:** documenta qué recibe y qué devuelve; no dependas de variables globales.
- **Efectos secundarios separados:** calcular es distinto de imprimir, guardar o modificar un archivo. Sepáralos para poder probar el cálculo.
- **Prueba con ejemplos:** una función de cálculo se puede comprobar con `assert`. Lo harás en la práctica y en el proyecto.

## Errores frecuentes

- **Imprimir en vez de devolver.** Si más adelante necesitas el valor, ya no está.
- **Olvidar los paréntesis al llamar.** `calcular_total` sin `()` es la función, no su resultado.
- **Creer que cambiar un parámetro cambia la variable original.** En Python, reasignar un parámetro dentro de la función no afecta a quien llamó; sí puede mutar un objeto mutable como una lista, así que no confíes en que «no se puede cambiar».
- **Usar variables locales fuera de la función.** `NameError: name 'resultado' is not defined`.
- **Definir la función y no llamarla.** El cuerpo no se ejecuta hasta que la llamas.
- **Valores por defecto mutables.** `def agregar(x, lista=[]):` comparte la misma lista entre llamadas.
- **Nombre de módulo que choca con uno de la biblioteca estándar.** No llames `random.py` o `math.py` a tu archivo si vas a usar esos módulos.

## Cómo comprobar lo aprendido

1. Escribe `es_mayor_de_edad(edad)` que devuelva `True` si la edad es 18 o más y `False` si es menor. Prueba con `18` y `17`.
2. Escribe `precio_con_iva(precio, tasa=0.16)` usando `round`. Comprueba: `precio_con_iva(100)` → `116.0`; `precio_con_iva(100, 0.08)` → `108.0`; `precio_con_iva(99.9)` → `115.88` (calcula tú el redondeo y compáralo).
3. Predice la salida y luego ejecútala:
   ```python
   x = 3
   def f():
       x = 8
       return x
   print(f(), x)
   ```
   Resultado esperado: `8 3`.
4. Toma este código repetido y conviértelo en una función con parámetros:
   ```python
   a = 10
   resultado_a = a * 9 / 5 + 32
   b = -40
   resultado_b = b * 9 / 5 + 32
   ```
   Debe devolver los valores `50.0` y `-40.0` para 10 y -40 sin depender de variables globales.
5. Escribe una función que use `math.gcd` y otra que use `Counter` de `collections`; explica qué contrato esperas de cada biblioteca y qué pasa si la entrada está vacía.
6. Provoca un `IndexError` en un programa pequeño, lee el traceback, localiza la línea y corrígelo con una validación. ¿Por qué no conviene usar `assert` para validar datos de usuario?

## Preguntas para seguir explorando

- ¿Por qué `main()` se suele poner al final de un archivo, aunque se llame al principio?
- ¿Qué ventaja tiene separar «calcular» de «mostrar»?
- ¿Cómo probarías una función que pide datos por `input()`? (Pista: sepárala de la que calcula.)

Continúa con [Colecciones básicas](colecciones-basicas.html) para guardar y recorrer varios datos en una sola variable. También puedes practicar con [la práctica del primer programa](practica-primer-programa.html).

¿Quieres practicar este tema? En [DatherX Códice](https://datherx.github.io/codice/) puedes resolver los ejercicios 11, 12 y 13 de Funciones y modularidad (Informática, Nivel 1).
