---
titulo: "Práctica — tablas de verdad, compuertas y un sumador binario"
slug: practica-logica-digital
tipo: practica
disciplina: Informática
tema: Lógica booleana, compuertas lógicas, equivalencias y sumador completo
nivel: inicial
estado: verificado
fecha_revision: 2026-12-29
resumen: Construir tablas de verdad de las compuertas básicas, comprobar equivalencias lógicas y simular con Python un medio sumador y un sumador completo de un bit, sin hardware ni instalaciones.
prerrequisitos:
  - Haber leído Representación de datos
  - Saber sumar números binarios de un bit
fundamentos:
  - Las compuertas lógicas calculan funciones booleanas sobre bits
  - Una tabla de verdad enumera todas las combinaciones de entrada y su salida
  - Las equivalencias lógicas permiten simplificar circuitos
  - Un sumador completo combina dos bits más un acarreo de entrada
  - La misma lógica se puede comprobar a mano y con Python
relaciones:
  - relacionado_con:representacion-de-datos
  - relacionado_con:arquitectura-de-computadoras
  - relacionado_con:modelos-formales-de-computo
  - parte_de:informatica-mapa
fuentes:
  - MIT OpenCourseWare — «6.004 Computation Structures» — https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/
  - Matthews, Newhall y Webb — «Dive into Systems» — https://diveintosystems.org/book/
  - Nand2Tetris — «Building a Modern Computer from First Principles» — https://www.nand2tetris.org/
  - Python Software Foundation — «Expresiones booleanas» — https://docs.python.org/es/3/library/stdtypes.html
limites:
  - Práctica de bajo riesgo: se hace con papel y Python; opcionalmente un simulador en línea, sin conexión a hardware.
  - No cubre álgebra de Boole avanzada, minimización con Karnaugh ni diseño de circuitos secuenciales.
  - No enseña a construir circuitos físicos ni a usar un osciloscopio.
  - La simulación verifica la tabla de verdad, no el comportamiento eléctrico de un chip.
---

## Qué vas a practicar

Vas a pasar de las compuertas AND, OR, NOT y XOR a un **sumador completo**: el bloque que suma dos bits y un acarreo de entrada. Es una de las primeras piezas de la unidad aritmético-lógica de un procesador. Todo se comprueba con tablas de verdad y un pequeño programa en Python.

## Materiales y seguridad

Necesitas papel o un editor de texto y Python 3. Trabaja en una carpeta temporal o en tu cuaderno. No se conecta nada a la corriente eléctrica ni se modifica el sistema. Riesgo: bajo.

## Paso 1: compuertas básicas

Completa las tablas para A y B∈{0,1}:

| A | B | AND (A·B) | OR (A+B) | XOR (A⊕B) |
|---|---|---|---|---|
| 0 | 0 |  |  |  |
| 0 | 1 |  |  |  |
| 1 | 0 |  |  |  |
| 1 | 1 |  |  |  |

Reglas: AND vale 1 solo si ambas son 1; OR vale 1 si al menos una es 1; XOR vale 1 si son distintas; NOT invierte. Comprueba tus resultados con:

```python
for a in (0, 1):
    for b in (0, 1):
        print(a, b, "AND", a & b, "OR", a | b, "XOR", a ^ b)
```

## Paso 2: equivalencias

Comprueba con una tabla que NOT(A AND B) es equivalente a (NOT A) OR (NOT B) —ley de De Morgan— y que XOR es equivalente a (A OR B) AND NOT(A AND B). No basta con decir «sí»: escribe las filas y compáralas.

```python
for a in (0, 1):
    for b in (0, 1):
        izq = int(not (a and b))
        der = int((not a) or (not b))
        xor1 = a ^ b
        xor2 = int((a or b) and not (a and b))
        assert izq == der and xor1 == xor2
print("Equivalencias verificadas para las 4 combinaciones")
```

## Paso 3: medio sumador y sumador completo

Un **medio sumador** toma A y B y produce suma (XOR) y acarreo (AND). Un **sumador completo** añade un acarreo de entrada Cin y produce suma y acarreo de salida Cout. Reglas: la suma es A XOR B XOR Cin; Cout vale 1 si al menos dos de las tres entradas son 1. Impleméntalo:

```python
def sumador_completo(a, b, cin):
    suma = a ^ b ^ cin
    cout = int((a and b) or (a and cin) or (b and cin))
    return suma, cout

print("a b cin | suma cout")
for a in (0, 1):
    for b in (0, 1):
        for cin in (0, 1):
            s, c = sumador_completo(a, b, cin)
            print(f"{a} {b}  {cin}  |  {s}    {c}")
```

Verifica que la columna suma coincide con (a + b + cin) mod 2 y que Cout es 1 cuando la suma total es 2 o 3. Prueba encadenar dos sumadores completos para sumar números de dos bits (el acarreo de salida del primero entra al segundo) y comprueba contra la suma en binario.

## Paso 4 (opcional): dibuja el circuito

Con las compuertas aprendidas, dibuja el circuito del sumador completo: dos XOR, dos AND y una OR. Si tienes un simulador de circuitos lógicos, arma el circuito y cambia las entradas; si no, el diagrama y la tabla bastan.

## Cómo registrar la práctica

Anota las tablas de verdad, el resultado de las equivalencias, la salida del sumador completo y una comprobación con un ejemplo de suma de dos bits (por ejemplo, 10₂ + 11₂ = 101₂) usando dos sumadores encadenados.

## Errores comunes

- Confundir OR con XOR: con 1 y 1, OR da 1 y XOR da 0.
- Pensar que una suma de bits es una operación aritmética normal: suma 1 y 1 da 0 con acarreo 1.
- Olvidar el acarreo de entrada al encadenar sumadores.
- Creer que la simulación en Python demuestra que un circuito físico funcionará: solo verifica la lógica.

## Lo que esta práctica no cubre

- No cubre minimización de funciones ni diseño de circuitos con muchos bits.
- No aborda circuitos secuenciales, relojes ni memoria (flip-flops).
- No enseña electrónica digital ni medición de señales.
- No reemplaza la práctica de laboratorio de arquitectura de computadoras.

## Preguntas para seguir explorando

- ¿Por qué XOR aparece tanto en sumadores y en cifrado?
- ¿Cuántos sumadores completos necesitas para sumar números de 4 bits?
- ¿Qué ventaja tiene simplificar una expresión lógica antes de construir el circuito?
- ¿Cómo se representan los números negativos y cómo afecta eso a la suma?
