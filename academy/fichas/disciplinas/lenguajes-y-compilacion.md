---
titulo: "Lenguajes y compilación: intérpretes, tokens, AST y enlace"
slug: lenguajes-y-compilacion
tipo: disciplina
disciplina: Informática
tema: Análisis léxico, árbol sintáctico, intérpretes, bytecode y compilación en C
nivel: profundo
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo se transforma texto fuente en tokens y un árbol sintáctico, cómo lo ejecutan un intérprete o una máquina de bytecode, y cómo un compilador de C recorre preprocesado, ensamblado, objetos y enlace para producir un ejecutable.
prerrequisitos:
  - Saber programar funciones y estructuras básicas en Python y C
  - Entender la memoria, los punteros y la pila de llamadas
  - Distinguir paradigmas imperativo, orientado a objetos y funcional a nivel introductorio
fundamentos:
  - El código fuente pasa por análisis léxico, sintáctico y semántico antes de ejecutarse o generarse
  - Los tokens son unidades mínimas con tipo y valor; el parser construye un árbol sintáctico según la gramática
  - Un intérprete recorre el árbol o bytecode; un compilador traduce a otro lenguaje o a código máquina
  - En C, gcc ejecuta preprocesado, compilación, ensamblado y enlace produciendo archivos intermedios y símbolos
  - Los errores de compilación, enlace y ejecución ocurren en etapas distintas y se diagnostican de forma diferente
relaciones:
  - prerrequisito:representacion-de-datos
  - prerrequisito:memoria-y-punteros-en-c
  - prerrequisito:paradigmas-de-programacion
  - prerrequisito:funciones-y-modularidad
  - parte_de:informatica-mapa
  - relacionado_con:arquitectura-de-computadoras
  - relacionado_con:sistemas-operativos-procesos
  - relacionado_con:proyecto-nivel-3
  - relacionado_con:modelos-formales-de-computo
  - relacionado_con:depuracion-y-herramientas-de-desarrollo
  - relacionado_con:complejidad-computacional-p-np

fuentes:
  - Robert Nystrom — Crafting Interpreters — https://craftinginterpreters.com/
  - Robert Nystrom — Crafting Interpreters, «Scanning» — https://craftinginterpreters.com/scanning.html
  - Robert Nystrom — Crafting Interpreters, «Parsing Expressions» — https://craftinginterpreters.com/parsing-expressions.html
  - Robert Nystrom — Crafting Interpreters, «Evaluating Expressions» — https://craftinginterpreters.com/evaluating-expressions.html
  - Python Software Foundation — «dis — Disassembler for Python bytecode» — https://docs.python.org/es/3/library/dis.html
  - Python Software Foundation — «ast — Abstract syntax trees» — https://docs.python.org/es/3/library/ast.html
  - Python Software Foundation — «Análisis léxico» — https://docs.python.org/es/3/reference/lexical_analysis.html
  - GCC — «Overall Options» — https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html
  - GCC — «Preprocessor Options» — https://gcc.gnu.org/onlinedocs/gcc/Preprocessor-Options.html
  - GCC — «Link Options» — https://gcc.gnu.org/onlinedocs/gcc/Link-Options.html
  - Linux man-pages — ld(1) — https://man7.org/linux/man-pages/man1/ld.1.html
  - Linux man-pages — nm(1) — https://man7.org/linux/man-pages/man1/nm.1.html
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Foundations of Programming Languages — https://csed.acm.org/programming-languages/
limites:
  - No se implementa un compilador completo ni un lenguaje nuevo; se estudian las etapas con ejemplos pequeños de Python y C.
  - No se cubren optimización avanzada, análisis estático formal, sistemas de tipos avanzados ni generación de código para múltiples arquitecturas; la ambigüedad, los árboles de parseo y la compilación JIT se presentan con ejemplos.
  - Los ejemplos de C usan GCC y Linux x86-64; otros compiladores (Clang, MSVC) y sistemas (Windows, macOS) generan objetos y símbolos con formatos distintos.
  - El desensamblado de bytecode de Python cambia entre versiones; se explica el concepto y se enlaza la documentación en lugar de memorizar opcodes.
---

## Objetivo de aprendizaje

Al terminar podrás describir las etapas que van del texto fuente a la ejecución, obtener e interpretar los tokens y el árbol sintáctico de una expresión en Python, y ejecutar el flujo de compilación de C con `gcc` separando preprocesado, ensamblador, objeto y enlace. También podrás distinguir un error de compilación de uno de enlace y de uno en tiempo de ejecución.

## Del texto a la estructura

Un lenguaje de programación es una notación con reglas. Para que una máquina o un intérprete la ejecute, primero hay que entender su estructura. El proceso clásico tiene estas etapas:

```text
Texto fuente
   ↓  análisis léxico (lexer)       → tokens
   ↓  análisis sintáctico (parser)  → AST (árbol sintáctico)
   ↓  análisis semántico            → resolución de nombres y tipos
   ↓
Intérprete que recorre el AST  o  bytecode  o  código máquina
```

Un **token** es la unidad mínima con significado: un número, un nombre, un operador, un paréntesis. El **lexer** (o scanner) recorre el texto y produce una secuencia de tokens; por ejemplo, en `total = 2 + 3 * 4` reconoce `total` como nombre, `=` como operador, `2`, `3` y `4` como números y `+`, `*` como operadores. Los espacios y comentarios suelen descartarse en esta etapa.

En Python puedes ver los tokens con la biblioteca estándar:

```python
import io
import tokenize

codigo = "total = 2 + 3 * 4\n"
for tok in tokenize.generate_tokens(io.StringIO(codigo).readline):
    if tok.type in (tokenize.NUMBER, tokenize.OP, tokenize.NAME):
        print(tokenize.tok_name[tok.type], repr(tok.string))
```

La salida es:

```text
NAME 'total'
OP '='
NUMBER '2'
OP '+'
NUMBER '3'
OP '*'
NUMBER '4'
```

El **parser** (o analizador sintáctico) toma esa secuencia y construye un **árbol sintáctico abstracto (AST)** según la gramática del lenguaje. El árbol de la misma expresión se puede obtener con:

```python
import ast

arbol = ast.parse("x = 2 + 3 * 4")
print(ast.dump(arbol, indent=2))
```

En Python 3.14 la salida tiene esta forma:

```text
Module(
  body=[
    Assign(
      targets=[
        Name(id='x', ctx=Store())],
      value=BinOp(
        left=Constant(value=2),
        op=Add(),
        right=BinOp(
          left=Constant(value=3),
          op=Mult(),
          right=Constant(value=4))))])
```

La estructura revela la precedencia: la multiplicación `3 * 4` es el hijo derecho de la suma `2 + ...`, no al revés. Si el lenguaje no tuviera precedencia, el árbol sería ambiguo y cada implementación podría evaluar distinto. Los paréntesis `2 + (3 * 4)` no cambian el árbol, pero `(2 + 3) * 4` sí lo cambiaría colocando la suma como operando izquierdo de la multiplicación. El formato exacto de `ast.dump` puede variar ligeramente entre versiones de Python; lo importante es la jerarquía `Module → Assign → BinOp`.

### Ambigüedad, notación BNF y árboles de parseo

Una gramática es **ambigua** si una misma cadena tiene más de un árbol de derivación posible. La gramática clásica de expresiones `E → E + E | E * E | id` genera `1 + 2 * 3` de dos formas: `(1 + 2) * 3` o `1 + (2 * 3)`. Sin una regla que fije **precedencia** (la multiplicación agrupa más fuerte) y **asociatividad** (la suma y resta se asocian por la izquierda), el significado no está definido. Se reescribe con niveles: `Expr → Expr + Term | Term`, `Term → Term * Factor | Factor`, `Factor → id | ( Expr )`. Otro caso famoso es el **else colgado** en `if a if b s1 else s2`: la gramática no dice si el `else` pertenece al `if` interno o al externo; los lenguajes lo resuelven asociándolo al `if` más cercano.

La **notación BNF** (Backus-Naur) describe gramáticas con reglas `no terminal ::= secuencia`; EBNF añade repeticiones `{}` y opciones `[]`. Un **árbol de parseo** (o árbol de derivación) muestra cada aplicación de regla, incluidos los no terminales intermedios; el **árbol de sintaxis abstracta (AST)** elimina esos nodos auxiliares y guarda solo la estructura semántica: para `1 + 2 * 3`, un AST con precedencia tiene `+` en la raíz con hijos `1` y `*`, y este con hijos `2` y `3`. Los generadores de analizadores (Yacc/Bison, ANTLR, PLY) convierten una gramática en un parser; si detectan conflictos (shift/reduce o reduce/reduce) avisan de ambigüedades. [Modelos formales de cómputo](modelos-formales-de-computo.html) presenta autómatas de pila y gramáticas libres de contexto.

## Análisis semántico y errores de sintaxis

Un lexer detecta caracteres inválidos o tokens mal formados; un parser detecta errores de gramática, como un paréntesis sin cerrar. Después viene el **análisis semántico**: comprobar que las variables existen, que los tipos son compatibles, que una función se llama con la cantidad correcta de argumentos y que no hay declaraciones duplicadas. En Python, parte de estas comprobaciones sucede en tiempo de ejecución; en C, muchas se detectan al compilar.

Un error de sintaxis (`SyntaxError` en Python o un error del parser de GCC) impide construir el AST o el código. Un error de tipo o de nombre en C (por ejemplo, usar una variable no declarada) suele ser error de compilación. Un acceso fuera de un arreglo en C puede compilar sin avisar y fallar en ejecución: eso es **comportamiento no definido**, no un error de sintaxis.

## Interpretación, bytecode y compilación

Un **intérprete** recorre el AST o una representación interna y ejecuta las operaciones. Un **compilador** traduce el programa a otro lenguaje, a menudo instrucciones de máquina. La frontera es difusa: CPython compila el código Python a **bytecode** (instrucciones para una máquina virtual) y luego interpreta ese bytecode. Puedes verlo con:

```sh
python3 -m dis - <<'PY'
x = 2 + 3 * 4
PY
```

La salida muestra opcodes como `LOAD_CONST`, `BINARY_OP`, `STORE_NAME` y otros; los nombres y detalles cambian entre versiones de Python, por eso no conviene memorizarlos. Lo importante es que el archivo `.py` se analiza, se compila a bytecode y se ejecuta en la máquina virtual de CPython. Los archivos `.pyc` de `__pycache__` guardan ese bytecode compilado para no repetir el trabajo.

Las ventajas de cada enfoque dependen del objetivo:

- **Intérprete:** portabilidad y ciclo de edición rápido; suele ser más lento para cálculo puro.
- **Compilador a código máquina:** mayor rendimiento potencial y detección temprana de errores; el binario depende de la arquitectura y del sistema.
- **Bytecode + máquina virtual:** equilibrio entre portabilidad y velocidad; ejemplos: CPython, Java, C# o Lua.

### Compilación JIT y ejecución híbrida

Un compilador **JIT** (*Just-In-Time*) traduce código a instrucciones de máquina **durante la ejecución**, cuando ya sabe qué funciones se usan y con qué tipos de datos. Ventajas: arranque rápido si se pospone la compilación, optimizaciones guiadas por el perfil real (desenrollado de bucles, sustitución de llamadas, tipos estables) y portabilidad del bytecode. Costos: el propio compilador consume tiempo y memoria, y el comportamiento puede volverse impredecible.

Ejemplos: la JVM de Java compila métodos calientes a código nativo con C1/C2 y puede **desoptimizar** si cambian las suposiciones; V8 (JavaScript) interpreta y compila en niveles (Ignition/Sparkplug/Maglev/TurboFan); PyPy implementa Python con un JIT que acelera bucles; los navegadores compilan WebAssembly con JIT o intérpretes. Existen JIT **basados en trazas** (registran bucles calientes) y **por método**. El JIT es una tercera vía frente a la compilación anticipada (AOT) y la interpretación pura, y explica por qué un mismo programa puede ir lento los primeros milisegundos y luego acelerar.

## La cadena de compilación en C

En C, `gcc` no hace todo de una sola vez aunque lo parezca. Puedes separar las etapas con un archivo `mini.c`:

```c
#include <stdio.h>

static int doble(int x) {
    return x * 2;
}

int main(void) {
    printf("%d\n", doble(21));
    return 0;
}
```

Ejecuta las etapas por separado:

```sh
gcc -std=c11 -Wall -Wextra -Werror -E mini.c -o mini.i
gcc -std=c11 -Wall -Wextra -Werror -S mini.c -o mini.s
gcc -std=c11 -Wall -Wextra -Werror -c mini.c -o mini.o
gcc mini.o -o mini
./mini
```

Al ejecutar `./mini` se imprime `42`. Cada archivo intermedio tiene un papel:

| Archivo | Etapa | Qué contiene |
|---|---|---|
| `mini.i` | Preprocesado (`-E`) | C con `#include` y macros ya expandidos; es texto muy largo |
| `mini.s` | Compilación (`-S`) | Ensamblador legible para la arquitectura destino |
| `mini.o` | Ensamblado (`-c`) | Archivo objeto con código máquina, datos y tabla de símbolos |
| `mini` | Enlace | Ejecutable final con el código y las bibliotecas necesarias |

Puedes inspeccionar los símbolos del objeto y del ejecutable:

```sh
nm mini.o | grep -E 'doble|main'
```

Una salida típica es:

```text
0000000000000000 t doble
000000000000000e T main
```

Las direcciones cambian, pero las letras indican algo importante: `t` minúscula es un símbolo local (porque `doble` es `static`), `T` mayúscula es un símbolo global presente en el objeto. `main` queda sin resolver hasta el enlace, cuando se une con la biblioteca estándar de C que aporta `printf` y el código de inicio del proceso. Si falta una función, el enlace falla con `undefined reference`; si defines la misma función global en dos archivos y los enlazas juntos, obtienes un error de definición múltiple. Con `file mini.o` y `file mini` verás la diferencia entre un archivo objeto «relocatable» y un ejecutable enlazado.

### Preprocesador, cabeceras y errores

La línea `#include <stdio.h>` no es una importación de un módulo: el **preprocesador** copia el contenido del archivo de cabecera en el punto donde aparece la directiva, junto con las macros que encuentre. Por eso `mini.i` es enorme aunque `mini.c` tenga diez líneas. Los errores de cabecera no encontrada (`No such file or directory`) ocurren antes de compilar; los errores de sintaxis de C en la fase de compilación; los de símbolos en el enlace (`undefined reference`, `multiple definition`); y los de lógica o memoria al ejecutar.

Opciones útiles de GCC:

- `-Wall -Wextra -Werror`: activan avisos importantes y convierten cualquier aviso en error para no ignorarlos.
- `-g`: incluye información de depuración para usar con `gdb`.
- `-O0`, `-O2`: control de optimización; como se vio en [Arquitectura de computadoras](arquitectura-de-computadoras.html), cambian el código generado.
- `-lm`: enlaza la biblioteca matemática cuando usas funciones como `sqrt` o `sin` (el orden de las opciones puede importar en enlazadores clásicos).
- `-I` y `-L`: añaden directorios de cabeceras y bibliotecas.

## Errores frecuentes

- **Confundir error de compilación con error de enlace.** Un paréntesis mal cerrado es de sintaxis; una función declarada pero nunca definida es de enlace.
- **Creer que `#include` enlaza código.** La cabecera aporta declaraciones, macros y tipos; la implementación suele estar en una biblioteca que se enlaza al final.
- **Olvidar la guarda `if __name__ == "__main__":` al usar multiprocessing o scripts importables.** Se relaciona con [Concurrencia y paralelismo](concurrencia-y-paralelismo.html).
- **Ignorar avisos de GCC.** Un aviso de variable no inicializada o de formato incorrecto puede ser un error latente; usa `-Wall -Wextra` y entiende cada aviso.
- **Suponer que un programa que compila no tiene errores.** En C la comprobación de límites es mínima; un acceso fuera de rango o un puntero colgante compilan sin problema.
- **Memorizar el AST o el bytecode de una versión.** Cambian con el lenguaje; entiende la estructura y consulta la documentación de tu instalación.
- **Declarar variables globales en cabeceras incluidas por varios archivos.** Puede provocar definiciones múltiples al enlazar; usa `static`, `extern` y una sola definición o `inline` con criterio.
- **Confundir `-c` con `-S`.** `-c` genera un objeto binario `.o`; `-S` genera ensamblador legible `.s`.
- **Usar el mismo nombre de archivo de salida que uno de entrada.** Puedes sobrescribir el fuente; sé explícito con `-o`.

## Cómo comprobar lo aprendido

1. Ejecuta el ejemplo de `tokenize` y anota los tokens de `total = 2 + 3 * 4`. Debe haber un token por cada palabra, número y operador de la lista: `total`, `=`, `2`, `+`, `3`, `*`, `4`.
2. Ejecuta `ast.dump(ast.parse("x = 2 + 3 * 4"))` y comprueba que la raíz del valor es `BinOp` con `op=Add()` y que su hijo derecho es `BinOp` con `op=Mult()`. ¿Cómo cambia el árbol con `(2 + 3) * 4`? Respuesta esperada: ahora `Mult` es la operación exterior y `Add` queda a la izquierda.
3. Ejecuta el flujo de `mini.c` con `-E`, `-S`, `-c` y enlace. Comprueba que `./mini` imprime `42` y que `nm mini.o | grep doble` muestra un símbolo local `t`.
4. Quita `static` de `doble` y repite `nm mini.o`. ¿Qué letra aparece ahora? Respuesta esperada: `T` mayúscula, porque el símbolo pasa a ser global.
5. Divide el ejemplo en dos archivos, uno con `doble` y otro con `main`, y enlázalos juntos. Después quita la implementación de `doble` y observa el error de enlace: debe contener `undefined reference`.
6. Escribe un programa C con una variable no inicializada y un formato `%d` para un `float`, compílalo con `-Wall -Wextra -Werror`. ¿Qué pasa? Respuesta esperada: GCC lo rechaza por avisos convertidos en error; sin `-Werror` avisaría pero generaría el binario.

Practica el diagnóstico de errores y la organización de archivos en [Práctica — terminal segura](practica-terminal-segura.html) y en el [Proyecto de Nivel 3](proyecto-nivel-3.html), donde el código debe pasar pruebas automáticas. Para el papel de la CPU y la memoria en la ejecución, revisa [Arquitectura de computadoras](arquitectura-de-computadoras.html) y [Sistemas operativos: procesos y llamadas al sistema](sistemas-operativos-procesos.html).

## Preguntas para seguir explorando

- ¿Qué diferencia hay entre compilar a bytecode y compilar a código máquina nativo en cuanto a portabilidad y velocidad?
- ¿Cómo se representa una expresión aritmética como árbol y cómo se evaluaría con recursión?
- ¿Qué hace el enlazador con las bibliotecas compartidas y en qué se diferencia de una biblioteca estática?
- ¿Por qué un lenguaje con tipado estático detecta algunos errores antes de ejecutar, y qué tipo de errores no detecta?
