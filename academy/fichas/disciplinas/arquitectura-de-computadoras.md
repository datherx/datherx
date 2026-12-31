---
titulo: "Arquitectura de computadoras: CPU, registros, memoria y jerarquía"
slug: arquitectura-de-computadoras
tipo: disciplina
disciplina: Informática
tema: CPU, registros, memoria y jerarquía de almacenamiento
nivel: profundo
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo ejecuta una computadora las instrucciones de un programa, qué papel tienen los registros y por qué la jerarquía de memoria obliga a pensar en el costo de acceder a los datos.
prerrequisitos:
  - Saber representar datos en binario y hexadecimal
  - Entender direcciones y punteros en C a nivel básico
  - Poder compilar y ejecutar un programa en C en una terminal
fundamentos:
  - El modelo de von Neumann separa CPU, memoria y entrada/salida conectadas por buses
  - El ciclo de instrucción busca, decodifica, ejecuta y escribe resultados
  - Los registros son el almacenamiento más rápido y pequeño; PC, IR, SP y registros generales son clave
  - La jerarquía de memoria intercambia velocidad por capacidad entre registros, caché, RAM y almacenamiento
  - El ensamblador que genera un compilador muestra cómo se traducen las operaciones de alto nivel
relaciones:
  - prerrequisito:representacion-de-datos
  - prerrequisito:memoria-y-punteros-en-c
  - parte_de:informatica-mapa
  - relacionado_con:sistemas-operativos-procesos
  - relacionado_con:lenguajes-y-compilacion
  - relacionado_con:proyecto-nivel-3
  - relacionado_con:rendimiento-y-evaluacion-de-sistemas
  - relacionado_con:circuitos-secuenciales-y-diseno-digital
  - relacionado_con:sistemas-moviles-embebidos-y-robotica

fuentes:
  - Dive into Systems — «What von Neumann Knew: Computer Architecture» — https://diveintosystems.org/book/C5-Arch/von.html
  - Dive into Systems — «Computer Architecture» (capítulo 5) — https://diveintosystems.org/book/C5-Arch/index.html
  - Dive into Systems — «Storage and the Memory Hierarchy» — https://diveintosystems.org/book/C11-MemHierarchy/index.html
  - Dive into Systems — «64-bit x86 Assembly» — https://diveintosystems.org/book/C7-x86_64/index.html
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Architecture and Organization — https://csed.acm.org/architecture-and-organization/
  - GCC — «Overall Options» (compilación con -E, -S y -c) — https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html
limites:
  - No se enseña ensamblador de forma completa ni se optimizan programas; se usa x86-64 de forma ilustrativa y los registros exactos dependen de la arquitectura y del compilador.
  - El pipeline, la predicción de ramas y los aceleradores se presentan conceptualmente; el análisis cuantitativo de rendimiento se desarrolla en Rendimiento y evaluación de sistemas.
  - Las cifras de latencia son órdenes de magnitud aproximados que varían por máquina, carga y tecnología; no son constantes universales.
  - Es una base para leer código y razonar sobre el costo de acceder a memoria, no un sustituto de un curso con laboratorio de arquitectura.
---

## Objetivo de aprendizaje

Al terminar podrás explicar cómo se ejecuta una instrucción, qué guardan los registros y por qué la memoria no es toda igual de rápida. Además, compilarás un programa pequeño en C a ensamblador con dos niveles de optimización y compararás cómo cambia el código generado.

## De una operación a instrucciones

Un programa en C como el siguiente parece una sola idea: sumar dos números.

```c
#include <stdio.h>

int suma(int a, int b) {
    return a + b;
}

int main(void) {
    int x = suma(2, 3);
    printf("%d\n", x);
    return 0;
}
```

Al compilarlo con `gcc arq.c -o arq` y ejecutarlo, imprime `5`. Pero el procesador no ejecuta directamente esa sintaxis: ejecuta instrucciones de máquina muy pequeñas. La **arquitectura de conjunto de instrucciones** (ISA) define qué instrucciones entiende la CPU, qué registros tiene y cómo se comunican con la memoria.

### Modelo de von Neumann

La organización clásica de von Neumann propone cuatro bloques:

1. **Unidad de control:** coordina el ciclo de instrucción y las señales de control.
2. **Unidad aritmético-lógica (ALU):** realiza operaciones enteras, lógicas y comparaciones.
3. **Memoria:** guarda instrucciones y datos, identificados por direcciones.
4. **Entrada/salida:** comunica el sistema con teclado, pantalla, discos y red.

Un detalle importante: en este modelo las instrucciones y los datos conviven en la misma memoria. Por eso un programa es, en último término, una secuencia de bytes en memoria y el puntero de instrucción indica dónde leer la siguiente.

### Ciclo de instrucción

La CPU repite sin parar cuatro pasos:

1. **Buscar (fetch):** lee de memoria la instrucción apuntada por el registro `PC` (program counter).
2. **Decodificar (decode):** interpreta el código de operación y sus operandos.
3. **Ejecutar (execute):** la ALU opera o se calcula una dirección de memoria.
4. **Escribir (write back):** guarda el resultado en un registro o en memoria y actualiza `PC`.

Las instrucciones de salto modifican `PC`; por eso un `if` o un ciclo se convierten en comparaciones y saltos condicionales. Los **registros** son posiciones de almacenamiento dentro de la CPU: son muy rápidos, pero hay pocos. Algunos tienen funciones fijas:

| Registro | Papel habitual |
|---|---|
| `PC` / `IP` | Dirección de la siguiente instrucción |
| `IR` | Instrucción que se está decodificando |
| `SP` | Puntero de la pila de llamadas |
| Registros generales | Operandos temporales de la ALU |
| Registro de estado | Banderas de cero, signo, acarreo u desbordamiento |

## Del C al ensamblador

El compilador traduce C a instrucciones. Puedes ver el resultado intermedio con `gcc -S`:

```sh
gcc -std=c11 -Wall -Wextra -Werror -O0 -S arq.c -o arq-O0.s
gcc -std=c11 -Wall -Wextra -Werror -O2 -S arq.c -o arq-O2.s
```

Abre `arq-O0.s` y busca la etiqueta `suma:`. En un x86-64 con GCC 16.2.1, la parte central se parece a esto:

```asm
suma:
    pushq   %rbp
    movq    %rsp, %rbp
    movl    %edi, -4(%rbp)
    movl    %esi, -8(%rbp)
    movl    -4(%rbp), %edx
    movl    -8(%rbp), %eax
    addl    %edx, %eax
    popq    %rbp
    ret
```

Con `-O0` (sin optimizar) el compilador guarda los parámetros en la pila y los vuelve a leer. Con `-O2` (optimizado), en la misma máquina el archivo puede reducirse a algo como:

```asm
suma:
    leal    (%rdi,%rsi), %eax
    ret
```

La instrucción `ret` devuelve el valor en `%eax`, porque la convención de llamadas de x86-64 System V usa `%edi` y `%esi` para los dos primeros argumentos enteros y `%eax` para el entero devuelto. **No memorices estos registros como si fueran universales:** cambian en ARM, en Windows x64 o entre convenciones. Lo que sí permanece es la idea: los argumentos y el resultado viajan por registros o por la pila.

Prueba a cambiar `-O0` por `-O2` y cuenta las instrucciones del cuerpo de `suma` en ambos archivos. Con `-O2` el compilador pudo plegar la suma en una sola instrucción de cálculo de dirección, algo que la semántica de C permite porque el resultado observable es idéntico. Esa es la **regla «as-if»**: el compilador puede reorganizar mientras el programa se comporte como dice el estándar. Si dos programas dependen de un comportamiento no definido (un desbordamiento de entero con signo, un puntero fuera de rango), la optimización puede cambiar el resultado.

## Jerarquía de memoria

Los registros son rápidos pero no alcanzan para guardar un arreglo grande. La memoria es amplia pero lenta comparada con la CPU. La solución física es una **jerarquía**: varias capas de distinto tamaño y velocidad, donde lo que se usa seguido se copia cerca del procesador.

| Nivel | Capacidad típica | Latencia aproximada | Quién la gestiona |
|---|---|---|---|
| Registros | Decenas de bytes | Menor que un ciclo | Compilador y CPU |
| Caché L1 | Decenas de KB por núcleo | Unos pocos ciclos | Hardware |
| Caché L2 | Cientos de KB a varios MB | Decenas de ciclos | Hardware |
| Caché L3 | Varios MB a decenas de MB | Decenas a cientos de ciclos | Hardware |
| RAM | GB | Cientos de ciclos | Sistema operativo y hardware |
| SSD / disco | Cientos de GB a TB | Miles a millones de ciclos | Sistema operativo |
| Red / nube | Ilimitada de facto | Milisegundos o más | Aplicaciones y protocolos |

Las cifras exactas no se deben tomar como receta: dependen del procesador y de la carga. Lo que importa es la diferencia de **órdenes de magnitud**: acceder a un registro no se parece a acceder a un archivo en disco.

### Localidad y recorrido de arreglos

Cuando el programa recorre memoria de forma secuencial, el hardware aprovecha la **localidad espacial**: al traer un bloque (línea de caché) se traen los bytes vecinos. Compara dos recorridos de una matriz cuadrada de enteros:

```c
int suma_filas(int m[1000][1000]) {
    int total = 0;
    for (int i = 0; i < 1000; i++)
        for (int j = 0; j < 1000; j++)
            total += m[i][j];
    return total;
}

int suma_columnas(int m[1000][1000]) {
    int total = 0;
    for (int j = 0; j < 1000; j++)
        for (int i = 0; i < 1000; i++)
            total += m[i][j];
    return total;
}
```

En C los arreglos se guardan por filas: `m[0][0]`, `m[0][1]`, … están seguidos en memoria. `suma_filas` avanza de forma secuencial y suele ser mucho más rápido que `suma_columnas`, que salta más de un kilobyte entre accesos y desaprovecha las líneas de caché. La diferencia exacta se mide con herramientas, no se adivina; pero la razón estructural es la localidad.

### Cómo funciona una caché: mapeo, reemplazo, prefetch y coherencia

Una caché guarda **líneas** o bloques (típicamente 64 bytes) que se traen de RAM; la dirección se divide en etiqueta, índice y desplazamiento. Según dónde puede colocarse un bloque hay tres organizaciones:

| Organización | Dónde puede ir un bloque | Ventaja | Costo |
|---|---|---|---|
| Mapeo directo | Una sola línea fija | Sencilla, baja latencia | Conflictos si dos direcciones comparten línea |
| Asociativa por conjuntos | En cualquiera de `k` vías de un conjunto | Buen equilibrio | Más comparadores y lógica |
| Totalmente asociativa | En cualquier línea | Mínimos conflictos | Cara en hardware para cachés grandes |

En una caché asociativa, cuando llega un bloque nuevo y el conjunto está lleno hay que **reemplazar** uno. Las políticas comunes son **LRU** (desalojar el usado menos recientemente), **FIFO** (el más antiguo) y aleatoria; LRU aproximada se usa mucho porque la exacta es costosa. En escritura se elige **write-through** (escribir también en RAM, simple y seguro) o **write-back** (marcar la línea sucia y escribirla al desalojarla, más rápido y con mayor complejidad). El **prefetch** intenta traer por adelantado líneas que se usarán pronto (secuencias, patrones de acceso) para ocultar latencia.

En un procesador **multinúcleo** cada núcleo tiene su caché; si un núcleo modifica una línea que otro tiene copiada, aparece **coherencia de caché**. Los protocolos como **MESI** (modificada, exclusiva, compartida, inválida) usan mensajes entre cachés para invalidar copias viejas o compartir datos actualizados. Dos variables independientes que caen en la misma línea y las escriben núcleos distintos provocan **falso compartido**: las invalidaciones cuestan rendimiento aunque el programa no comparta datos. Por eso a veces se alinean o separan estructuras por núcleo.

Otras dos tendencias amplían la jerarquía: la **memoria persistente** (como Intel Optane o NVDIMM, de tipo byte direccionable y con retención sin energía) se sitúa entre RAM y almacenamiento y exige pensar en consistencia y recuperación; la **compresión de memoria** y de caché (hardware como zram o compresión en líneas) intercambia ciclos de cómputo por capacidad efectiva. Los tres compromisos —capacidad, latencia y costo— siguen siendo el hilo conductor.

### Buses y entrada/salida

La CPU se comunica con memoria y dispositivos mediante buses y controladores. Los lenguajes de alto nivel ofrecen llamadas al sistema (por ejemplo, `read` o `write`) para pedir al sistema operativo que haga la operación de entrada/salida en nombre del proceso. Esa frontera entre programa y sistema se estudia en [Sistemas operativos: procesos y llamadas al sistema](sistemas-operativos-procesos.html).

## Paralelismo en la arquitectura: Flynn, SIMD y multicore

La **taxonomía de Flynn** clasifica las arquitecturas según cuántos flujos de instrucciones y de datos procesan a la vez:

| Clase | Significado | Ejemplo |
|---|---|---|
| SISD | Una instrucción, un dato | CPU escalar clásica |
| SIMD | Una instrucción, varios datos | Instrucciones vectoriales (SSE, AVX, NEON), GPU |
| MISD | Varias instrucciones, un dato | Raro; se cita por completitud |
| MIMD | Varias instrucciones, varios datos | Multicore, clústeres, procesadores paralelos |

**SIMD** (*Single Instruction, Multiple Data*) aplica la misma operación a varios elementos en paralelo: sumar dos vectores de 8 enteros con una instrucción vectorial cuesta menos que ocho sumas escalares. Los compiladores aprovechan **auto-vectorización** cuando el código tiene bucles simples sin dependencias, y también se puede escribir con **intrinciones** o con código que el compilador reconozca; es habitual en imágenes, audio, criptografía y machine learning.

**MIMD** es el modelo de los procesadores **multicore** actuales: cada núcleo ejecuta su propio flujo de instrucciones y comparte memoria y caché de último nivel. Puede haber **multithreading simultáneo** (varios hilos lógicos por núcleo, como Hyper-Threading) para ocultar latencias. Añadir núcleos ya no duplica automáticamente el rendimiento: aparecen límites de memoria, coherencia, sincronización y consumo; es la **hoja de ruta** que conecta esta ficha con [Programación paralela](programacion-paralela.html) y [Rendimiento y evaluación de sistemas](rendimiento-y-evaluacion-de-sistemas.html). Los aceleradores heterogéneos (GPU, NPU, FPGAs) combinan SIMD masivo con MIMD y se usan cuando el problema encaja en su modelo de ejecución.

## Tamaños de tipos en C

Otro detalle de arquitectura que afecta el código es cuántos bytes ocupa cada tipo. Compila y ejecuta este programa en tu VM:

```c
#include <stdio.h>

int main(void) {
    printf("char=%zu int=%zu long=%zu puntero=%zu\n",
           sizeof(char), sizeof(int), sizeof(long), sizeof(void *));
    return 0;
}
```

En x86-64 con Linux y GCC 16.2.1 el resultado es:

```text
char=1 int=4 long=8 puntero=8
```

En otra arquitectura, por ejemplo un sistema de 32 bits, `long` y un puntero pueden ocupar 4 bytes. Por eso el tamaño de un puntero no se puede suponer en código portable y hay que usar `sizeof` o cabeceras como `<stdint.h>` cuando necesitas anchos exactos (`int32_t`, `uint64_t`).

## Errores frecuentes

- **Confundir bits con bytes.** Un byte tiene 8 bits; un arreglo de `int` de 4 bytes no ocupa lo mismo que uno de `char`.
- **Creer que las variables viven en la CPU para siempre.** Cuando hay un cambio de contexto, el sistema guarda y restaura los registros del proceso; una función no puede asumir que conserva registros entre llamadas si no respeta la convención.
- **Pensar que `-O2` es «otro programa».** La optimización conserva la semántica válida; si tu programa depende de comportamiento no definido, el resultado no está garantizado.
- **Suponer que toda la memoria es igual.** Elegir el orden de un recorrido o el tamaño de una estructura cambia el rendimiento por caché.
- **Usar la latencia de RAM como si fuera una constante.** Las mediciones de tiempo tienen ruido térmico, carga del sistema y frecuencia variable.
- **Ignorar la portabilidad del modelo de datos.** Los tamaños de `long` y punteros cambian entre arquitecturas; usa `sizeof` y formatos como `%zu`.
- **Confundir frecuencia de reloj con rendimiento total.** Un procesador con más MHz no necesariamente resuelve mejor una tarea con más memoria, peor caché o muchas esperas de entrada/salida.

## Cómo comprobar lo aprendido

1. Compila `arq.c` con `-O0` y `-O2` a ensamblador. ¿Cuántas instrucciones tiene el cuerpo de `suma` en cada caso? Respuesta esperada: varias líneas en `-O0` y una `leal` más `ret` en `-O2` en x86-64 con GCC; en otra arquitectura las instrucciones pueden variar.
2. Ejecuta el programa de `sizeof` en tu VM y anota los tamaños. ¿Cuánto ocupa un arreglo de 1000 `int`? Respuesta esperada: en esta máquina, 4000 bytes.
3. Explica con tus palabras por qué `suma_filas` suele ser más rápido que `suma_columnas`. Nombra la localidad espacial y la línea de caché.
4. Mira la salida de `cat /proc/cmdline` y de `lscpu` en tu VM. No memorices los valores; identifica arquitectura, número de procesadores lógicos y tamaño de caché si aparecen. ¿Puedes explicar qué significa cada uno? (La observación del arranque se detalla en [Arranque de un sistema](arranque-de-un-sistema.html).)
5. Si un proceso pasa de ejecutar en el núcleo 0 a ejecutar en el núcleo 1, ¿qué tipo de estado debe guardar y restaurar el sistema operativo? Respuesta esperada: registros de la CPU, puntero de pila, contador de programa y estado del proceso; los datos siguen en la memoria compartida del proceso.

Esta ficha se relaciona con [Lenguajes y compilación](lenguajes-y-compilacion.html), donde se sigue el paso de código fuente a binario, y con [Sistemas operativos: procesos y llamadas al sistema](sistemas-operativos-procesos.html). El uso de memoria en un servicio real se trabaja en [Proyecto de Nivel 3](proyecto-nivel-3.html).

## Preguntas para seguir explorando

- ¿Qué modifica el compilador en `-O2` y por qué no puede eliminar un `printf` que parece inútil?
- ¿Por qué dos programas que hacen las mismas operaciones pueden tardar muy distinto según el orden en que recorren memoria?
- ¿Qué diferencia hay entre una caché completamente gestionada por hardware y la memoria virtual gestionada por el sistema operativo?
- ¿Cómo afectaría usar una arquitectura ARM de 64 bits a los ejemplos de esta ficha?
