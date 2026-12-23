---
titulo: "Paradigmas de programación: imperativo, orientado a objetos y funcional"
slug: paradigmas-de-programacion
tipo: disciplina
disciplina: Informática
tema: Estilos para organizar programas, estado, objetos y funciones puras
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-22
resumen: Cómo se diferencian los estilos imperativo, orientado a objetos y funcional, qué problemas enfoca cada uno y cómo elegir sin convertirlos en dogmas.
prerrequisitos:
  - Escribir funciones, ciclos y condicionales en Python
  - Manejar listas y diccionarios
  - Haber entendido la recursión y las funciones que devuelven valores
fundamentos:
  - Un paradigma es un estilo de organizar el cómputo y los datos
  - El estilo imperativo describe pasos y cambios de estado; el funcional enfatiza funciones puras y composición
  - La orientación a objetos agrupa estado y comportamiento en objetos con interfaces
  - La mayoría de los lenguajes modernos, incluido Python, mezclan varios paradigmas
  - Elegir un paradigma es una decisión de diseño según el problema, el equipo y el mantenimiento
relaciones:
  - prerrequisito:funciones-y-modularidad
  - prerrequisito:colecciones-basicas
  - prerrequisito:recursion
  - parte_de:informatica-mapa
  - relacionado_con:memoria-y-punteros-en-c
  - relacionado_con:proyecto-nivel-2
fuentes:
  - Python Software Foundation — «9. Clases» — https://docs.python.org/es/3/tutorial/classes.html
  - Python Software Foundation — «Functional programming guide» — https://docs.python.org/es/3/howto/functional.html
  - Python Software Foundation — «functools — Higher-order functions and operations on callable objects» — https://docs.python.org/es/3/library/functools.html
  - Allen Downey — Think Python (3.ª edición) — https://allendowney.github.io/ThinkPython/
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Software Development Fundamentals — https://csed.acm.org/software-development-fundamentals/
limites:
  - Es una comparación introductoria; no enseña diseño orientado a objetos avanzado, patrones de diseño ni teoría de categorías.
  - Los ejemplos usan Python, que permite mezclar estilos; en lenguajes como Haskell o Smalltalk algunos estilos son más obligatorios.
  - No se afirma que un paradigma sea superior a otro; se explican sus énfasis y trade-offs.
  - No se cubren paradigmas lógicos, reactivos ni programación concurrente con actores.
---

## Objetivo de aprendizaje

Al terminar podrás reconocer el estilo imperativo, orientado a objetos y funcional en fragmentos de código, explicar qué gana y qué sacrifica cada uno y justificar una elección de diseño para un problema pequeño.

## Qué es un paradigma

Un **paradigma de programación** es una forma de pensar y organizar un programa: qué se considera unidad básica (instrucciones, objetos, funciones), cómo se representa el estado y cómo se compone el comportamiento. No es una regla de sintaxis ni una religión; es una lente para estructurar soluciones.

Tres estilos muy presentes en la formación inicial:

| Paradigma | Idea central | Pregunta típica |
|---|---|---|
| Imperativo / procedimental | Pasos que cambian variables y estado | ¿Qué instrucciones ejecuto en qué orden? |
| Orientado a objetos | Objetos que combinan datos y comportamiento | ¿Qué responsabilidades tiene cada objeto? |
| Funcional | Composición de funciones, evitando estado mutable | ¿Qué función transforma esta entrada en esta salida? |

Python permite escribir código con los tres estilos en el mismo programa. Lo importante es saber **por qué** eliges uno en cada parte.

## Estilo imperativo

El estilo imperativo describe el cómputo como una secuencia de instrucciones que modifican el estado: asignaciones, condicionales y ciclos. Es el estilo más cercano a cómo funciona una máquina y suele ser directo para algoritmos paso a paso.

Problema: obtener los cuadrados de los números pares de una lista.

```python
numeros = [1, 2, 3, 4, 5, 6]
cuadrados_pares = []
for n in numeros:
    if n % 2 == 0:
        cuadrados_pares.append(n * n)
print(cuadrados_pares)   # [4, 16, 36]
```

Ventajas: explícito, fácil de depurar paso a paso, control directo del orden y de la memoria. Costos: el estado mutable puede cambiar en muchos lugares; si el programa crece, cuesta rastrear quién modificó qué.

Un estilo intermedio es la **comprensión de listas**, que en Python dice «qué quiero» más que «cómo recorrerlo», aunque por dentro siga construyendo una lista:

```python
cuadrados_pares = [n * n for n in numeros if n % 2 == 0]
```

## Estilo funcional

El estilo funcional trata el programa como una composición de funciones. Sus ideas principales son:

- **Función pura:** con las mismas entradas devuelve siempre la misma salida y no tiene efectos secundarios (no modifica variables externas ni imprime ni escribe archivos).
- **Inmutabilidad:** en lugar de modificar una estructura, se crea una nueva.
- **Funciones de orden superior:** funciones que reciben o devuelven funciones, como `map`, `filter` o `sorted` con `key`.
- **Composición:** resolver problemas grandes encadenando funciones pequeñas y reutilizables.

El mismo ejemplo, escrito con herramientas funcionales de Python:

```python
cuadrados_pares = list(map(lambda n: n * n, filter(lambda n: n % 2 == 0, numeros)))
print(cuadrados_pares)   # [4, 16, 36]
```

Y una suma de todos los elementos con `functools.reduce`:

```python
from functools import reduce

suma = reduce(lambda acumulado, n: acumulado + n, numeros, 0)
print(suma)   # 21
```

Observa que `map` y `filter` no modifican `numeros`; devuelven iteradores que se transforman en lista con `list(...)`. Una función pura como esta es fácil de probar:

```python
def cuadrado(n):
    return n * n

assert cuadrado(4) == 16
```

El estilo funcional brilla en transformaciones de datos, procesamiento de listas y razonamiento matemático, y enlaza con [Recursión](recursion.html). En Python no es obligatorio eliminar todo efecto secundario: imprimir, leer teclado o escribir archivos son efectos necesarios. La idea es aislar esos efectos en los bordes y mantener el núcleo de lógica puro y comprobable.

## Orientación a objetos

La orientación a objetos (OO) agrupa **estado** (atributos) y **comportamiento** (métodos) en **objetos** que son instancias de una **clase**. Sus conceptos habituales:

- **Encapsulación:** exponer una interfaz pública y ocultar detalles internos.
- **Herencia:** crear una clase nueva a partir de otra reutilizando comportamiento.
- **Polimorfismo:** distintos objetos responden al mismo método de maneras adecuadas a su tipo.
- **Composición:** un objeto contiene a otros y delega responsabilidades.

Ejemplo de una cuenta bancaria sencilla:

```python
class CuentaBancaria:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self._saldo = saldo

    def depositar(self, monto):
        if monto <= 0:
            raise ValueError("El monto debe ser positivo")
        self._saldo += monto

    def saldo(self):
        return self._saldo

cuenta = CuentaBancaria("Ana", 100)
cuenta.depositar(50)
print(cuenta.saldo())   # 150
```

En Python, el guion bajo de `_saldo` es una convención de uso interno; no impide el acceso desde fuera como otros modificadores de acceso. La interfaz pública son `depositar` y `saldo`, y las reglas del depósito viven junto al estado que protegen. La OO es útil cuando hay varias entidades con estado y responsabilidades claras (una cuenta, un pedido, un archivo, un botón de interfaz), aunque abusar de jerarquías de herencia puede complicar más de lo que ayuda. En muchos casos, **composición** resulta más flexible que herencia profunda.

## Comparar los estilos en el mismo problema

| Criterio | Imperativo | Funcional | Orientado a objetos |
|---|---|---|---|
| Unidad principal | instrucciones y variables | funciones puras | objetos con estado y métodos |
| Estado | mutable y explícito | se evita; se crean nuevos valores | encapsulado en objetos |
| Pruebas | se prueba el resultado y los efectos | funciones puras muy fáciles de probar | se prueban métodos e interacciones |
| Reutilización | funciones y módulos | composición de funciones | clases, interfaces y composición |
| Riesgo típico | estado cambiado en muchos lugares | aislamiento excesivo o código críptico | jerarquías rígidas o clases con demasiadas responsabilidades |
| Ejemplo de uso | simulación paso a paso | procesar datos y listas | modelar entidades de un dominio |

Ningún estilo es «el correcto» para todo. Un programa real en Python suele mezclar: clases para las entidades, funciones puras para cálculos, ciclos imperativos en el código de entrada/salida o en optimizaciones locales.

## Errores frecuentes

- **Creer que un lenguaje pertenece a un solo paradigma.** Python, JavaScript, Rust o C++ permiten varios estilos; hasta C tiene programación procedimental y simulaciones de objetos con structs y punteros.
- **Convertir el paradigma en identidad.** Discutir «POO contra funcional» sin mirar el problema suele producir código más complicado. Pregunta qué hace más claro y mantenible tu caso.
- **Usar `lambda` para todo.** Una lambda solo admite una expresión y pierde nombre y documentación; si la lógica es mediana, define una función con `def`.
- **Mutabilidad inesperada.** En estilo funcional, modificar una lista que otra función también referencia rompe la promesa de pureza. Copia o crea estructuras nuevas cuando corresponda.
- **Clases sin responsabilidad clara.** Meter todo en una clase gigantesca o crear jerarquías de herencia para reutilizar dos líneas hace que el código sea difícil de seguir.
- **Confundir orientación a objetos con interfaz gráfica.** Son cosas distintas: se puede programar con objetos en un script de consola y sin clases en una interfaz.

## Cómo comprobar lo aprendido

1. Ejecuta las tres versiones del cálculo de cuadrados de pares y comprueba que todas devuelven `[4, 16, 36]`.
2. Escribe una función pura `es_par(n)` y una función pura `doble(n)`; úsalas para obtener los dobles de los pares de `[1, 2, 3, 4]`. Resultado: `[4, 8]`.
3. Ejecuta el ejemplo de `CuentaBancaria`, comprueba que `saldo()` devuelve `150` después del depósito y que `depositar(-5)` lanza `ValueError`.
4. Para un sistema de biblioteca escolar, propón qué entidades modelarías con clases y qué cálculos harías como funciones puras. Justifica en dos oraciones.
5. Reescribe el ciclo de `depositar` con validación en una función auxiliar pura `validar_monto(monto)` y explica qué se gana y qué se pierde.

Continúa con [Proyecto de Nivel 2](proyecto-nivel-2.html), donde mezclarás clases, estructuras propias y pruebas. Si vienes de sistemas, compara este control de memoria con [Memoria y punteros en C](memoria-y-punteros-en-c.html).

## Preguntas para seguir explorando

- ¿Por qué las funciones puras son más fáciles de probar de forma automática?
- ¿Qué problema intenta resolver la encapsulación y cuándo puede ser excesiva?
- ¿En qué situaciones la inmutabilidad te ahorra errores y en cuáles te hace gastar más memoria?
