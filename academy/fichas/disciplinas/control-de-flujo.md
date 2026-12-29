---
titulo: "Control de flujo: decisiones, ciclos y casos límite"
slug: control-de-flujo
tipo: disciplina
disciplina: Informática
tema: Condicionales, ciclos, validación de entrada y casos límite
nivel: inicial
estado: verificado
fecha_revision: 2026-12-28
resumen: Cómo hacer que un programa decida entre caminos y repita instrucciones sin caer en ciclos infinitos, entradas inválidas o divisiones entre cero.
prerrequisitos:
  - Haber escrito un programa corto en Python con variables, input e if simple
  - Saber leer un traceback básico
fundamentos:
  - Las condiciones eligen qué bloque se ejecuta y se evalúan en orden
  - while repite mientras una condición sea verdadera; for recorre un rango o una colección
  - Toda entrada externa debe considerarse sospechosa hasta validarla
  - Los casos límite son parte del problema, no excepciones raras
  - Un ciclo debe cambiar algo que afecte su condición para poder terminar
relaciones:
  - prerrequisito:primer-programa-python
  - parte_de:informatica-mapa
  - relacionado_con:algoritmos-y-pseudocodigo
fuentes:
  - Python Software Foundation — «Más herramientas para controlar el flujo» — https://docs.python.org/es/3/tutorial/controlflow.html
  - Python Software Foundation — «Errores y excepciones» — https://docs.python.org/es/3/tutorial/errors.html
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Software Development Fundamentals — https://csed.acm.org/software-development-fundamentals/
limites:
  - Cubre if, elif, else, while, for, range, break, continue y una introducción mínima a try/except para validar entrada.
  - No cubre match por patrones, generadores, iteradores personalizados ni programación asíncrona.
  - Los ejercicios usan entrada por teclado; en el Nivel 2 se trabaja con archivos y pruebas automáticas.
  - Los umbrales de los ejemplos son inventados para practicar; no son recomendaciones médicas ni financieras.
---

## Objetivo de aprendizaje

Al terminar podrás escribir programas que elijan entre alternativas, repitan instrucciones hasta cumplir una condición y rechacen entradas inválidas sin cerrarse. También podrás explicar por qué un ciclo termina y qué pasa en los casos límite.

## Tomar decisiones con if

Un condicional evalúa una expresión booleana y ejecuta un bloque u otro. En Python, el bloque se marca con **indentación** (cuatro espacios por convención) y lleva dos puntos.

```python
nota = float(input("Calificación (0 a 10): "))

if nota < 0 or nota > 10:
    print("Calificación fuera de rango")
elif nota >= 6:
    print("Aprobado")
else:
    print("Reprobado")
```

Las condiciones se evalúan de arriba hacia abajo y se ejecuta **solo** la primera que sea verdadera. Por eso el orden importa: si primero preguntas `nota >= 6`, una nota de 12 entraría a «Aprobado» aunque esté fuera de rango. Las condiciones deben cubrir el problema completo.

Operadores de comparación: `==`, `!=`, `<`, `<=`, `>`, `>=`. Operadores lógicos: `and`, `or`, `not`. Ejemplo:

```python
tiene_entrada = True
edad = 15
if tiene_entrada and edad >= 12:
    print("Puede pasar")
```

Puedes usar paréntesis para dejar clara la prioridad, sobre todo al mezclar `and` y `or`.

## Validar entrada con try/except

`int(input(...))` falla si la persona escribe algo que no es un entero. Para atrapar ese error y responder con un mensaje claro se usa `try`/`except`:

```python
try:
    edad = int(input("Edad: "))
except ValueError:
    print("Escribe un número entero.")
else:
    if edad < 0:
        print("La edad no puede ser negativa.")
    else:
        print(f"Tienes {edad} años.")
```

- `try` contiene lo que puede fallar.
- `except ValueError` se ejecuta solo si ocurre ese error.
- `else` se ejecuta si no ocurrió ningún error.

Aquí usamos excepciones como control de flujo defensivo. En el Nivel 2 verás cómo diseñar errores propios; por ahora basta con no dejar que una entrada inesperada tumbe el programa.

## Repetir con while

`while` repite un bloque mientras la condición sea verdadera. Sirve cuando no sabes cuántas veces hará falta repetir, por ejemplo hasta que la entrada sea válida.

```python
respuesta = ""
while respuesta not in ("s", "n"):
    respuesta = input("¿Continuar? (s/n): ").strip().lower()
print("Respuesta registrada:", respuesta)
```

La variable `respuesta` cambia dentro del ciclo; si no cambiara, el ciclo nunca terminaría. Revisa siempre qué variable controla la condición y si el cuerpo la actualiza.

Un patrón frecuente es `while True` con `break` para salir cuando se cumple una condición:

```python
suma = 0.0
cantidad = 0

while True:
    entrada = input("Número (0 para terminar): ").strip()
    try:
        numero = float(entrada)
    except ValueError:
        print("Eso no es un número. Intenta de nuevo.")
        continue
    if numero == 0:
        break
    suma += numero
    cantidad += 1

if cantidad == 0:
    print("No escribiste ningún número.")
else:
    print(f"Promedio: {suma / cantidad:.2f}")
```

`continue` salta a la siguiente vuelta sin ejecutar lo que queda; `break` sale del ciclo. El `if cantidad == 0` evita dividir entre cero cuando la lista está vacía.

## Recorrer con for y range

`for` recorre los elementos de una colección o los valores que produce `range`. `range(inicio, fin)` incluye el inicio y **excluye** el fin; `range(1, 6)` produce `1, 2, 3, 4, 5`. Si solo das un argumento, empieza en 0: `range(5)` produce `0, 1, 2, 3, 4`.

```python
total = 0
for numero in range(1, 21):
    if numero % 2 != 0:
        continue
    total += numero
print(total)   # 110
```

Ese programa suma los números pares del 1 al 20. `range` también acepta un paso: `range(10, 0, -2)` produce `10, 8, 6, 4, 2`.

## Casos límite

Un caso límite es una entrada en el borde de lo que consideras válido. Los más comunes al empezar:

- **Colección vacía:** el ciclo no se ejecuta ni una vez; no dividas entre la cantidad sin comprobarla.
- **Un solo elemento:** a veces los promedios y los mínimos funcionan, a veces no.
- **Cero y negativos:** no supongas que todos los números son positivos.
- **Texto con espacios o mayúsculas:** normaliza con `.strip().lower()` cuando corresponda.
- **El valor centinela forma parte de los datos:** si 0 puede ser un dato válido, no lo uses como señal de fin; pide otra cosa o cuenta primero.
- **Ciclo que no avanza:** si olvidas incrementar un contador o actualizar la variable de la condición, el programa no termina.

Escribir una tabla con entradas y salidas esperadas antes de programar te ayuda a no olvidar estos casos.

## Errores frecuentes

- **Usar `=` en una condición.** `if x = 5` es un error de sintaxis; la comparación es `==`.
- **Olvidar los dos puntos o la indentación.** `if x > 0` necesita `:` y un bloque indentado debajo.
- **Ordenar mal los `elif`.** Si la primera condición atrapa demasiados casos, las siguientes nunca se ejecutan.
- **Confundir `range(1, 10)`.** Produce del 1 al 9; el 10 no está incluido.
- **No actualizar la variable del ciclo.** Es la causa más común de un ciclo infinito.
- **Comparar floats con `==`.** Para decimales usa tolerancia o compara enteros, como viste en Representación de datos.
- **Olvidar `continue` o `break`.** Un `break` dentro de un `if` solo sale del ciclo en el que está.

## Cómo comprobar lo aprendido

1. Predice la salida:
   ```python
   x = 5
   if x > 3:
       print("A")
   elif x > 1:
       print("B")
   ```
   Resultado esperado: `A`. Explica por qué no se imprime `B`.
2. Escribe un programa con `for` que sume los números impares del 1 al 15 y muestre el total. Resultado esperado: `64` (1+3+5+7+9+11+13+15).
3. Escribe un programa que pida un número entero entre 1 y 12 y no termine hasta recibir un valor válido. Debe rechazar texto como `doce` sin cerrarse. Prueba las entradas `doce`, `0`, `13`, `7`: solo la última debe terminar el ciclo.
4. Escribe una cuenta regresiva con `while` desde 5 hasta 1 y muestra «¡Listo!» al final. Luego cambia el código para que imprima solo los números pares de la cuenta.

## Preguntas para seguir explorando

- ¿Cuándo conviene `while` y cuándo `for`?
- ¿Qué pasaría si el centinela fuera `-1` y también fuera una calificación válida?
- ¿Cómo comprobarías automáticamente que tu programa se comporta bien con entradas inválidas?

Continúa con [Funciones y modularidad](funciones-y-modularidad.html) para organizar el código en piezas reutilizables.

¿Quieres practicar este tema? En [DatherX Códice](https://datherx.github.io/codice/) puedes resolver los ejercicios 8, 9 y 10 de Control de flujo (Informática, Nivel 1).
