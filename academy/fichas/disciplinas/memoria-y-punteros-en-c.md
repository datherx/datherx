---
titulo: "Memoria y punteros en C: pila, montículo y malloc/free"
slug: memoria-y-punteros-en-c
tipo: disciplina
disciplina: Informática
tema: Direcciones, punteros, memoria estática, pila, heap y errores comunes
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo una variable ocupa una dirección en memoria, cómo se usan punteros y memoria dinámica con malloc y free en C, y cómo detectar fugas, accesos fuera de rango y dobles liberaciones.
prerrequisitos:
  - Entender qué es un byte y cómo se numeran las direcciones
  - Escribir funciones y programas sencillos en Python
  - Saber usar una terminal y compilar un archivo en un entorno aislado
fundamentos:
  - Un puntero guarda una dirección de memoria; & obtiene la dirección y * accede al valor
  - Las variables locales viven en la pila y se liberan al salir de la función
  - malloc reserva memoria en el montículo (heap) y free la devuelve al sistema
  - Los errores de memoria en C no siempre fallan de inmediato y pueden ser difíciles de reproducir
  - Herramientas como las advertencias del compilador, AddressSanitizer y Valgrind ayudan a detectarlos
relaciones:
  - prerrequisito:representacion-de-datos
  - prerrequisito:funciones-y-modularidad
  - prerrequisito:terminal-y-archivos
  - parte_de:informatica-mapa
  - relacionado_con:listas-pilas-y-colas
  - relacionado_con:tablas-hash
  - relacionado_con:paradigmas-de-programacion
  - relacionado_con:proyecto-nivel-2
  - relacionado_con:seguridad-en-sistemas
  - relacionado_con:lenguajes-y-compilacion
  - relacionado_con:sistemas-operativos-procesos

fuentes:
  - Matthews, Newhall y Webb — Dive into Systems, «C’s Pointer Variables» — https://diveintosystems.org/book/C2-C_depth/pointers.html
  - Matthews, Newhall y Webb — Dive into Systems, «Dynamic Memory Allocation» — https://diveintosystems.org/book/C2-C_depth/dynamic_memory.html
  - Matthews, Newhall y Webb — Dive into Systems, «Arrays in C» — https://diveintosystems.org/book/C2-C_depth/arrays.html
  - Free Software Foundation — Using the GNU Compiler Collection: Instrumentation Options — https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html
  - Valgrind Developers — The Valgrind Quick Start Guide — https://valgrind.org/docs/manual/quick-start.html
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Software Development Fundamentals — https://csed.acm.org/software-development-fundamentals/
limites:
  - Es una introducción; no cubre todos los detalles de gestión de memoria de un sistema operativo ni la implementación de malloc en una libc concreta.
  - Los ejemplos se compilan y ejecutan en una VM o contenedor de práctica con GCC o Clang; no se prueba con todos los compiladores ni arquitecturas.
  - No se estudian estructuras enlazadas completas, hilos ni punteros a funciones en profundidad; las secciones de memoria y las abstracciones de control se explican conceptualmente.
  - Los errores de memoria en C son comportamiento indefinido: el programa puede fallar, imprimir basura o “parecer” funcionar. Las herramientas ayudan, pero no sustituyen pruebas ni revisión.
---

## Objetivo de aprendizaje

Al terminar podrás explicar qué guarda un puntero, usar `&` y `*` para modificar variables desde una función, reservar y liberar memoria con `malloc` y `free`, distinguir pila y montículo y reconocer los errores de memoria más comunes antes de que se conviertan en fallos silenciosos.

## Por qué C en el Nivel 2

En Python no gestionas direcciones ni liberas memoria: el intérprete crea objetos, los referencia y un recolector se encarga de limpiar lo que ya no se usa. Eso es cómodo y seguro, pero esconde lo que ocurre debajo.

C te obliga a ver la memoria como es: bytes con dirección, variables locales en una **pila** de llamadas, reservas explícitas en el **montículo** y responsabilidad de liberar lo que reservas. Esa comprensión sirve para entender sistemas operativos, errores de programas reales, lenguajes compilados y por qué una estructura enlazada necesita punteros. No significa que C sea siempre mejor que Python: cada lenguaje cambia comodidad por control.

## Variables, direcciones y punteros

Una variable ocupa una o más posiciones de memoria. El operador `&` obtiene su dirección y `*`, aplicado a un tipo puntero, accede al valor almacenado en esa dirección.

```c
#include <stdio.h>

int main(void) {
    int x = 3;
    int *p = &x;          /* p guarda la dirección de x */

    printf("x=%d, *p=%d\n", x, *p);
    *p = 10;              /* modifica x a través de p */
    printf("x=%d\n", x);
    return 0;
}
```

Salida esperada:

```text
x=3, *p=3
x=10
```

`p` es un puntero a `int`: guarda una dirección, no el número. `&x` es la dirección de `x`; `*p` es «el valor que está en la dirección guardada por `p`». Al escribir `*p = 10` modificas la variable `x` original.

Los punteros permiten que una función modifique una variable del llamador. En C los argumentos se pasan por valor; si pasas un entero, la función recibe una copia. Si pasas la dirección, puede modificar el original:

```c
void intercambiar(int *a, int *b) {
    int temporal = *a;
    *a = *b;
    *b = temporal;
}
```

Con `intercambiar(&x, &y)` se intercambian los valores de `x` y `y`. Sin los `&` y sin desreferenciar con `*`, solo se intercambiarían copias locales.

## Pila y montículo

Cuando llamas a una función, sus variables locales viven en un marco de la **pila** (*stack*). Al regresar, ese marco desaparece y la memoria se reutiliza. La pila es rápida y automática, pero:
- No debe usarse después de que la función regresa: devolver la dirección de una variable local (`return &x;`) es un error.
- Suele tener un tamaño limitado; reservar arreglos enormes como variable local puede desbordarla.

El **montículo** (*heap*) es una zona de memoria más grande y flexible donde puedes reservar bloques en tiempo de ejecución con `malloc`. Esa memoria permanece reservada hasta que la liberas con `free`. Si olvidas liberarla, el programa pierde memoria mientras sigue vivo; si la usas después de liberarla, el comportamiento es indefinido.

## Ejemplo completo: arreglo dinámico

Guarda este archivo como `memoria.c` en tu máquina virtual o carpeta de práctica:

```c
#include <stdio.h>
#include <stdlib.h>

void intercambiar(int *a, int *b) {
    int temporal = *a;
    *a = *b;
    *b = temporal;
}

int main(void) {
    int x = 3;
    int y = 8;
    int *p = &x;

    printf("x=%d, *p=%d, direccion=%p\n", x, *p, (void *)p);
    *p = 10;
    printf("x despues de *p = 10: %d\n", x);

    intercambiar(&x, &y);
    printf("x=%d, y=%d\n", x, y);

    int n = 4;
    int *valores = malloc((size_t)n * sizeof(int));
    if (valores == NULL) {
        fprintf(stderr, "No hay memoria\n");
        return 1;
    }
    for (int i = 0; i < n; i++) {
        valores[i] = (i + 1) * 10;
    }
    int suma = 0;
    for (int i = 0; i < n; i++) {
        suma += valores[i];
        printf("valores[%d]=%d\n", i, valores[i]);
    }
    printf("suma=%d\n", suma);
    free(valores);
    valores = NULL;
    return 0;
}
```

Compila con advertencias activadas:

```sh
gcc -std=c11 -Wall -Wextra -Werror -g memoria.c -o memoria
./memoria
```

La dirección que imprime `%p` cambia en cada ejecución; el resto de la salida debe ser:

```text
x=3, *p=3, direccion=0x...
x despues de *p = 10: 10
x=8, y=10
valores[0]=10
valores[1]=20
valores[2]=30
valores[3]=40
suma=100
```

Puntos clave del ejemplo:

- `malloc((size_t)n * sizeof(int))` reserva espacio para `n` enteros y devuelve la dirección del inicio del bloque. Multiplicar por `sizeof(int)` es esencial: no reservas `n` bytes, sino `n` enteros.
- Hay que comprobar si `malloc` devuelve `NULL` (fallo de reserva).
- `valores[i]` equivale a `*(valores + i)`.
- `free(valores)` devuelve el bloque al montículo. Asignar `NULL` después ayuda a que un uso accidental posterior sea más fácil de detectar, pero no lo corrige por sí solo.
- No liberes dos veces el mismo bloque ni uses `valores` después de `free`.

## Herramientas para detectar errores

### Advertencias del compilador

`-Wall -Wextra -Werror` hace que muchas sospechas se conviertan en advertencias o errores de compilación. No detecta todo, pero es lo mínimo. Compila con `-g` para tener información de líneas al depurar.

### AddressSanitizer y UndefinedBehaviorSanitizer

Con GCC o Clang en Linux puedes instrumentar el programa:

```sh
gcc -std=c11 -Wall -Wextra -Werror -g -fsanitize=address,undefined memoria.c -o memoria-asan
./memoria-asan
```

Si el programa accede fuera de un arreglo, libera dos veces, usa memoria liberada o hace una operación indefinida, el sanitizador suele abortar con un informe detallado y un código de salida distinto de cero. En el ejemplo correcto termina con código 0.

### Valgrind

Valgrind es otra herramienta que ejecuta el programa bajo supervisión y reporta fugas y accesos inválidos:

```sh
valgrind --leak-check=full ./memoria
```

Es más lenta que ejecutar directamente, pero útil cuando el sanitizador no está disponible. Recuerda que estas herramientas trabajan en tu VM o contenedor de práctica, no en un sistema de producción.

## Errores comunes de memoria en C

| Error | Qué pasa | Cómo prevenirlo o detectarlo |
|---|---|---|
| Puntero sin inicializar | Apunta a una dirección arbitraria; `*p` es indefinido | Inicializa con `NULL` y asigna antes de usar |
| Ignorar `malloc` que devuelve `NULL` | Se desreferencia una dirección nula y el programa falla | Comprueba `if (ptr == NULL)` y maneja el error |
| Acceso fuera de rango | Escribes antes o después del bloque reservado | Revisa índices `0 <= i < n`; usa sanitizadores |
| Fuga de memoria | Reservas y no llamas a `free` | Libera cada bloque en todos los caminos de salida |
| Doble `free` | Liberas el mismo bloque dos veces | Una sola variable responsable de liberar; pon `NULL` después |
| Uso después de `free` | Lees o escribes memoria ya liberada | No conserves punteros al bloque liberado |
| Devolver dirección de variable local | El marco desaparece y el puntero queda colgando | Reserva memoria dinámica o devuelve por valor |
| Copiar texto sin límite | Desbordas el arreglo de destino | Usa funciones con límite o valida tamaños; no confíes en datos externos |

Estos errores son **comportamiento indefinido**: el estándar de C no garantiza qué hará el programa. Puede fallar con «segmentation fault», imprimir basura o funcionar aparentemente bien en tu máquina y fallar en otra. Por eso se combinan diseño cuidadoso, advertencias, pruebas con sanitizadores y revisión.

## Secciones de memoria y abstracciones de control

Un ejecutable en Linux organiza la memoria de un proceso en regiones con propósitos distintos:

| Región | Qué guarda | Cuándo se reserva |
|---|---|---|
| Texto (`.text`) | Instrucciones del programa | Al cargar el ejecutable; solo lectura y ejecución |
| Datos inicializados (`.data`) | Variables globales y `static` con valor inicial distinto de cero | Al cargar el ejecutable |
| Datos sin inicializar (`.bss`) | Variables globales y `static` que empiezan en cero | Al cargar; el sistema la pone en cero |
| Montículo (*heap*) | Memoria dinámica (`malloc`, `new`) | Durante la ejecución, crece hacia direcciones altas |
| Pila (*stack*) | Marcos de función: parámetros, variables locales, dirección de retorno | Al llamar y salir de funciones, crece hacia direcciones bajas |

Las variables **globales** y las `static` viven toda la ejecución del programa, por eso conservan su valor entre llamadas; las locales viven en la pila y desaparecen al volver. Un puntero a una local que ya salió de la función queda **colgado** (*dangling*), aunque la memoria aún contenga el valor viejo. Las variables `static` locales son la excepción: se guardan en `.data`/`.bss` y conservan estado entre llamadas (útil para contadores, pero también una fuente de acoplamiento oculto).

### Cómo se ejecutan las abstracciones de control

Las estructuras de control de alto nivel se apoyan en la pila y en saltos:

- **Llamadas a función:** quien llama empuja los argumentos y la dirección de retorno; la función reserva su marco, guarda registros que debe preservar y al terminar restaura la pila y salta de vuelta. El **convenio de llamadas** (por ejemplo System V AMD64) decide qué registros se usan para argumentos y resultado.
- **Recursión:** no hay magia; cada llamada crea un marco nuevo. Una recursión sin caso base o demasiado profunda agota la pila (*stack overflow*), que en C es un fallo en tiempo de ejecución.
- **Objetos y cierres:** un objeto en C++ suele ser una estructura en memoria con un puntero a su tabla de métodos virtuales (*vtable*) para el despacho dinámico; un cierre (*closure*) en Python o JavaScript guarda la función junto con las variables capturadas en el montículo. Así, la «abstracción» se convierte en datos y código que el procesador puede ejecutar.
- **Manejo de excepciones:** lenguajes como C++ o Java usan tablas de desenrollado que indican qué limpiar al salir de una función por una excepción; en C no hay excepciones nativas y se usan códigos de error o `setjmp`/`longjmp` con cuidado.

Entender este mapa ayuda a diagnosticar segmentation faults, fugas, corrupción de la pila y por qué una variable local devuelta por referencia «funciona a veces». [Lenguajes y compilación](lenguajes-y-compilacion.html) conecta esto con el código generado y [Seguridad en sistemas](seguridad-en-sistemas.html) con los ataques que abusan de estas regiones.

## Errores frecuentes al aprender punteros

- **Confundir `*` en la declaración con `*` en una expresión.** `int *p = &x;` declara; `*p = 5;` desreferencia y asigna.
- **Pensar que `p` y `*p` son lo mismo.** `p` es una dirección; `*p` es el valor guardado en esa dirección.
- **Reservar `n` bytes en lugar de `n` enteros.** Usa `n * sizeof(int)` (o el tipo correspondiente) y comprueba desbordamientos si `n` es muy grande.
- **No liberar memoria en una función que retorna temprano.** Revisa todos los caminos de salida; a veces conviene un único punto de limpieza.
- **Creer que `free` pone el puntero a `NULL`.** `free` no modifica la variable puntero; después de liberar, el puntero sigue guardando la dirección antigua.
- **Compilar sin advertencias y confiar en que «funciona».** Un programa con acceso fuera de rango puede pasar pruebas pequeñas y fallar después.

## Cómo comprobar lo aprendido

1. Compila y ejecuta `memoria.c` con `gcc -std=c11 -Wall -Wextra -Werror -g memoria.c -o memoria`. Debes ver `x=8, y=10`, los cuatro valores `10, 20, 30, 40` y `suma=100`.
2. Compila la versión con `-fsanitize=address,undefined` y comprueba que termina sin errores.
3. Modifica el programa para reservar `n = 6`, llena los valores con `i * 3` y calcula la suma. Resultado esperado: `0 + 3 + 6 + 9 + 12 + 15 = 45`.
4. Provoca a propósito una fuga de memoria (quita `free(valores)`) y ejecuta `valgrind --leak-check=full ./memoria`. Localiza en el informe la línea de la reserva y explica cómo volver a liberarla.
5. Responde: ¿por qué `free(valores)` va al final y no dentro del primer ciclo `for`? ¿Qué pasaría si se llamara dentro del ciclo?

Para ver cómo estas ideas aparecen en estructuras de datos, revisa [Listas, pilas y colas](listas-pilas-y-colas.html) y [Tablas hash](tablas-hash.html). En [Paradigmas de programación](paradigmas-de-programacion.html) compararás este control explícito con la gestión automática de memoria de Python.

## Preguntas para seguir explorando

- ¿Por qué una variable local no debe devolverse por puntero desde una función?
- ¿Qué diferencia hay entre `malloc` y `calloc` al reservar un arreglo?
- ¿Cómo detectarías un acceso fuera de rango si el programa no se cae en tu máquina?
- ¿Qué ventajas y riesgos tiene dejar que un recolector de basura gestione la memoria por ti?
