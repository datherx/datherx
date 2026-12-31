---
titulo: "Representación de datos: bits, bytes, texto y errores de redondeo"
slug: representacion-de-datos
tipo: disciplina
disciplina: Informática
tema: Bits, bytes, binario, texto y punto flotante
nivel: inicial
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo se guardan números, texto e imágenes como bits y por qué aparecen errores de redondeo y límites al representar el mundo con un número finito de símbolos.
prerrequisitos:
  - Saber sumar, restar, multiplicar y dividir números enteros y decimales
  - No hace falta experiencia previa programando; los ejemplos en Python se pueden leer aunque todavía no lo domines
fundamentos:
  - Toda la información en una computadora se reduce a bits, cada uno con valor 0 o 1
  - Ocho bits forman un byte y un byte puede representar 256 valores distintos
  - El mismo patrón de bits significa cosas diferentes según la codificación y el tipo de dato
  - Los enteros tienen límites de tamaño y los números decimales de punto flotante tienen error de redondeo
  - Texto e imágenes necesitan convenciones y compresión; ninguna representación es neutral
relaciones:
  - prerrequisito:investigar-y-verificar
  - parte_de:informatica-mapa
  - relacionado_con:razones-y-fracciones-equivalentes
  - fundamenta:primer-programa-python
  - relacionado_con:arquitectura-de-computadoras
  - relacionado_con:rendimiento-y-evaluacion-de-sistemas
  - relacionado_con:sistemas-moviles-embebidos-y-robotica

fuentes:
  - Matthews, Newhall y Webb — Dive into Systems, capítulo 4 «Binary and Data Representation» — https://diveintosystems.org/book/C4-Binary/index.html
  - Matthews, Newhall y Webb — Dive into Systems, «Binary Numbers and Bases» — https://diveintosystems.org/book/C4-Binary/bases.html
  - Matthews, Newhall y Webb — Dive into Systems, «Floating-Point Representation» — https://diveintosystems.org/book/C4-Binary/floating_point.html
  - Python Software Foundation — «Aritmética de punto flotante: problemas y limitaciones» — https://docs.python.org/es/3/tutorial/floatingpoint.html
  - IETF (2003) — RFC 3629: UTF-8, a transformation format of ISO 10646 — https://www.rfc-editor.org/rfc/rfc3629
limites:
  - Cubre la representación a nivel introductorio; el punto fijo se explica como alternativa, pero no se enseña el formato IEEE 754 bit a bit ni aritmética binaria avanzada.
  - Las imágenes y el sonido se presentan como ejemplos; no es un curso de formatos multimedia.
  - Los ejemplos usan enteros y flotantes de Python. Otros lenguajes usan tamaños fijos distintos y pueden desbordarse antes.
  - UTF-8 es una convención entre varias; no todos los sistemas, archivos antiguos o protocolos usan la misma codificación.
---

## Objetivo de aprendizaje

Al terminar esta ficha podrás explicar cómo se guarda información con bits, convertir números pequeños entre decimal y binario, distinguir bytes de caracteres en texto UTF-8 y anticipar los errores de redondeo de los números decimales. También podrás reconocer cuándo un límite de representación explica un resultado raro.

## Todo es bits

Una computadora digital trabaja con dos estados que llamamos **0** y **1**. Un **bit** es uno de esos valores. Un **byte** es un grupo de ocho bits, así que hay `2^8 = 256` combinaciones distintas por byte.

El mismo byte puede significar cosas muy diferentes según cómo se interprete:

| Byte (hexadecimal) | Como entero sin signo | Como carácter ASCII | Como parte de una imagen |
|---|---|---|---|
| `0x41` | 65 | `A` | valor de un canal de color |
| `0x7A` | 122 | `z` | otro valor de canal |
| `0x0A` | 10 | salto de línea | otro valor de canal |

No hay separación mágica entre «texto» y «número» dentro de la memoria: hay patrones de bits y una convención que dice cómo leerlos. Esta es la primera idea importante de la ficha.

## Bases numéricas

Nosotros contamos en base 10 con diez dígitos. En base 2 solo hay dos dígitos, y cada posición vale una potencia de 2: 1, 2, 4, 8, 16, 32, 64, 128...

Para convertir un entero decimal a binario, divide entre 2 y guarda los residuos de abajo hacia arriba. Ejemplo con 13:

```
13 / 2 = 6   residuo 1
 6 / 2 = 3   residuo 0
 3 / 2 = 1   residuo 1
 1 / 2 = 0   residuo 1
```

Leídos de abajo hacia arriba: `1101`. Comprobación: `8 + 4 + 0 + 1 = 13`.

Otra base muy usada al trabajar con bytes es la **hexadecimal** (base 16), con dígitos `0-9` y `A-F`. Un byte se escribe con dos dígitos hexadecimales porque `16^2 = 256`. Por eso `45` en decimal es `0b101101` en binario y `0x2D` en hexadecimal.

En Python puedes comprobarlo:

```python
print(bin(45))   # 0b101101
print(hex(45))   # 0x2d
print(0b101101, 0x2D)  # 45 45
```

## Enteros con signo y límites

Un byte tiene 256 patrones posibles. Si se usa para representar enteros **sin signo**, caben de 0 a 255. Si se usa para enteros **con signo** en complemento a dos, caben de -128 a 127: la mitad de los patrones se reserva para negativos.

En general, con `n` bits hay `2^n` patrones. Ese límite es físico: si un lenguaje usa enteros de 8 bits y sumas 127 + 1, el resultado no cabe y ocurre un **desbordamiento** (overflow). El resultado puede dar la vuelta y sorprender.

Python es distinto: sus enteros tienen precisión arbitraria, así que `2**100` se calcula exactamente. Eso no significa que no existan límites: el tamaño de la memoria y el costo de operar con números enormes siguen ahí. Pero el concepto de «número que no cabe en n bits» es esencial para entender C, binarios, protocolos y archivos.

## Texto: de los caracteres a los bytes

Para representar texto necesitamos una tabla que asocie caracteres con números. **ASCII** es una tabla antigua de 128 caracteres: por ejemplo, `A` es 65, `a` es 97 y el espacio es 32. Solo alcanza para inglés básico.

**Unicode** asigna un número llamado *code point* a muchísimos caracteres de muchos sistemas de escritura. Por ejemplo, `A` es U+0041, `ñ` es U+00F1 y `é` es U+00E9. Pero Unicode es la tabla de caracteres, no una única forma de guardarlos en bytes.

**UTF-8** es una codificación que traduce code points a bytes usando entre 1 y 4 bytes según el carácter. Es compatible con ASCII en los primeros 128 caracteres y es la codificación más usada en la web. En Python:

```python
texto = "é"
print(len(texto))                    # 1: un carácter
print(texto.encode("utf-8"))         # b'\xc3\xa9'
print(len(texto.encode("utf-8")))    # 2: dos bytes
print(ord("A"), ord("ñ"))            # 65 241
```

Esa diferencia entre **caracteres** y **bytes** explica confusión al cortar cadenas, al leer archivos con la codificación equivocada o al ver «mojibake» (texto como `Ã©` cuando algo se leyó como Latin-1 en vez de UTF-8). Si el emisor y el receptor no acuerdan la codificación, los bytes existen pero el significado se rompe.

## Imágenes: muchos números juntos

Una imagen sin comprimir se puede guardar como una cuadrícula de **píxeles**. En color RGB, cada píxel se guarda con tres valores (rojo, verde y azul), normalmente un byte por canal. Una imagen de 1920 × 1080 píxeles ocuparía:

```
1920 · 1080 · 3 bytes = 6 220 800 bytes ≈ 5,93 MiB
```

Por eso los formatos reales usan compresión. PNG comprime sin pérdida (los archivos se reducen y al descomprimir se recupera exactamente la imagen); JPEG comprime con pérdida (descarta información que el ojo humano nota menos) para lograr archivos mucho más pequeños. Ahí aparece una idea que se repetirá: **representar algo implica decidir qué se conserva y qué se sacrifica**.

## Punto fijo: decimales sin exponente

El punto flotante sacrifica precisión para cubrir rangos enormes. Cuando el rango es acotado y la precisión debe ser uniforme, se usa **punto fijo**: los bits se parten en una parte entera y una parte fraccionaria con un número fijo de bits para cada una. Por ejemplo, en un formato `Q8.8` con 16 bits, 8 bits son para la parte entera (con signo) y 8 para la fraccionaria; el valor real de un entero `N` almacenado es `N / 2^8 = N / 256`.

- **Resolución:** el paso más pequeño representable es `2^-8 = 1/256 ≈ 0.0039`. Todos los valores son múltiplos exactos de ese paso.
- **Rango:** con 8 bits enteros con signo, de -128 a 127.996; los valores muy grandes se desbordan y los muy pequeños se redondean a cero.
- **Operaciones:** sumar y restar es sumar los enteros; multiplicar dos `Q8.8` exige desplazar el resultado 8 bits a la derecha para volver a la escala, y dividir desplaza a la izquierda. Cada operación puede perder bits y hay que decidir redondeo y saturación.

El punto fijo es habitual en **DSP**, audio, control de motores y microcontroladores sin unidad de punto flotante: es predecible, rápido y no tiene sorpresas como `0.1 + 0.2 ≠ 0.3`. Su costo es que el programador debe vigilar el rango y la escala de cada variable. El punto flotante, en cambio, da un rango dinámico gigantesco con precisión relativa casi constante, a cambio de errores de redondeo variables y de un formato más complejo. Elegir entre ambos es un compromiso de ingeniería, no una cuestión de cuál es «mejor».

## Números decimales y redondeo

Los números de punto flotante, como `float` en Python, guardan una aproximación con un número fijo de bits significativos. El problema no es que estén «mal calculados», sino que muchos decimales exactos en base 10 no tienen representación finita en base 2. `0.1` es el caso clásico:

```python
print(0.1 + 0.2)          # 0.30000000000000004
print(0.1 + 0.2 == 0.3)   # False
```

La comparación directa falla porque ninguno de los dos lados es exactamente tres décimos. Para comparar floats se usa una tolerancia:

```python
def casi_iguales(a, b, epsilon=1e-9):
    return abs(a - b) < epsilon
```

Para dinero conviene trabajar con **centavos como enteros** (por ejemplo, `1990` centavos en vez de `19.90` pesos) o con un tipo decimal exacto, y redondear solo al presentar. Así evitas que una suma de precios muestre `$19.899999999999999`. La ficha de [Razones y fracciones equivalentes](razones-y-fracciones-equivalentes.html) ya mostró que distintas representaciones pueden expresar el mismo valor; aquí ves la otra cara: una representación finita del mundo real siempre tiene límites.

## Errores frecuentes

- **Creer que un byte es siempre un carácter.** En UTF-8 un carácter puede ocupar de 1 a 4 bytes.
- **Comparar floats con `==`.** Usa una tolerancia o compara enteros en centavos.
- **Suponer que los enteros no tienen límite en todos los lenguajes.** En C, Java o Rust el tamaño depende del tipo.
- **Abrir un archivo con la codificación equivocada.** Un texto puede verse roto sin que el archivo esté corrupto.
- **Confundir base con valor.** `10` en binario vale 2, no 10.

## Cómo comprobar lo aprendido

1. Convierte 45 a binario y a hexadecimal. Comprueba con `bin(45)` y `hex(45)` en Python. Resultado esperado: `101101` y `2D`.
2. ¿Cuántos valores distintos pueden guardarse en 1 byte? ¿Y en 4 bytes? Explica con la fórmula `2^n`. Resultado: 256 y `2^32 = 4 294 967 296`.
3. Ejecuta `0.1 + 0.2 == 0.3` y explica en dos oraciones por qué da ese resultado. Después escribe una función que compare con tolerancia y pruébala con `0.1 + 0.2` y `0.3`.
4. Calcula en Python `len("ñ")` y `len("ñ".encode("utf-8"))`. ¿Por qué no coinciden?
5. Si cada píxel RGB ocupa 3 bytes, ¿cuántos bytes ocupa una imagen de 640 × 480 sin comprimir? ¿Por qué un JPEG del mismo tamaño puede pesar mucho menos?

## Preguntas para seguir explorando

- ¿Por qué `0.5` sí se representa exacto en binario y `0.1` no?
- ¿Qué ganarías y qué perderías si todos los archivos de texto de tu sistema usaran UTF-32 en lugar de UTF-8?
- ¿Qué tipo de archivo se puede comprimir sin pérdida y cuál no? Busca un ejemplo y explica por qué.

Para seguir con el Nivel 1, continúa por [Algoritmos y pseudocódigo](algoritmos-y-pseudocodigo.html).

¿Quieres practicar este tema? En [DatherX Códice](https://datherx.github.io/codice/) puedes resolver los ejercicios 1 y 2 de Representación de datos (Informática, Nivel 1).
