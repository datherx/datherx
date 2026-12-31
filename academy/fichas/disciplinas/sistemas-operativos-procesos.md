---
titulo: "Sistemas operativos: procesos, hilos, planificación y llamadas al sistema"
slug: sistemas-operativos-procesos
tipo: disciplina
disciplina: Informática
tema: Procesos, hilos, planificación y llamadas al sistema
nivel: profundo
estado: verificado
fecha_revision: 2026-12-30
resumen: Qué hace el sistema operativo para aislar programas, cómo se crea y termina un proceso con fork, exec y wait, en qué se diferencia de un hilo y cómo el planificador reparte la CPU.
prerrequisitos:
  - Entender qué es una dirección de memoria y qué guarda la pila
  - Saber usar la terminal, archivos y procesos en segundo plano
  - Haber leído Arquitectura de computadoras o distinguir CPU, registros y memoria
fundamentos:
  - El sistema operativo virtualiza la CPU y la memoria para aislar procesos
  - Un proceso tiene espacio de direcciones propio, registros, pila y estado gestionado por el núcleo
  - fork duplica el proceso actual, exec reemplaza su imagen y wait espera y recoge su estado
  - Los hilos comparten el espacio de direcciones pero tienen pila y registros propios
  - El planificador reparte tiempo de CPU entre procesos listos según políticas de turno y prioridad
relaciones:
  - prerrequisito:arquitectura-de-computadoras
  - prerrequisito:memoria-y-punteros-en-c
  - prerrequisito:terminal-y-archivos
  - parte_de:informatica-mapa
  - relacionado_con:memoria-virtual-y-sistemas-de-archivos
  - relacionado_con:concurrencia-y-paralelismo
  - relacionado_con:arranque-de-un-sistema
  - relacionado_con:proyecto-nivel-3
  - relacionado_con:sistemas-moviles-embebidos-y-robotica
  - relacionado_con:computacion-distribuida-y-nube
  - relacionado_con:rendimiento-y-evaluacion-de-sistemas

fuentes:
  - Remzi Arpaci-Dusseau y Andrea Arpaci-Dusseau — Operating Systems: Three Easy Pieces, «A Dialogue on the Book» — https://pages.cs.wisc.edu/~remzi/OSTEP/dialogue-threeeasy.pdf
  - Remzi Arpaci-Dusseau y Andrea Arpaci-Dusseau — OSTEP, «The Abstraction: The Process» — https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf
  - Dive into Systems — «The Operating System» — https://diveintosystems.org/book/C13-OS/index.html
  - Dive into Systems — «Processes» — https://diveintosystems.org/book/C13-OS/processes.html
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Operating Systems — https://csed.acm.org/operating-systems/
  - Linux man-pages — fork(2) — https://man7.org/linux/man-pages/man2/fork.2.html
  - Linux man-pages — execve(2) — https://man7.org/linux/man-pages/man2/execve.2.html
  - Linux man-pages — wait(2) — https://man7.org/linux/man-pages/man2/wait.2.html
limites:
  - Los ejemplos son de Linux y POSIX; Windows y macOS tienen interfaces distintas aunque conceptos equivalentes.
  - Las prácticas se hacen en una VM o contenedor desechable con procesos propios; no se administran servicios del sistema anfitrión.
  - No se estudia a fondo el planificador interno de Linux ni se mide latencia de cambio de contexto; se explica el modelo y se usan herramientas de observación.
  - La seguridad de procesos, los contenedores y la virtualización se conectan con otras fichas del nivel; aquí se presentan sus principios y mecanismos de protección.
---

## Objetivo de aprendizaje

Al terminar podrás explicar qué es un proceso frente a un programa en disco, crear y esperar procesos hijos con `fork` y `wait`, describir cómo `exec` inicia otro programa, comparar procesos e hilos y observar el estado de los procesos en Linux usando `ps` y `/proc`.

## Qué hace un sistema operativo

Un programa en disco es pasivo: bytes e instrucciones. Un **proceso** es un programa en ejecución con su propio estado: espacio de direcciones, registros de CPU, pila, contador de programa, archivos abiertos y metadatos que guarda el núcleo. El sistema operativo actúa como intermediario de tres recursos principales:

1. **CPU:** decide qué proceso usa el procesador y por cuánto tiempo.
2. **Memoria:** da a cada proceso una vista privada de direcciones y protege la memoria de los demás.
3. **Entrada/salida y archivos:** expone archivos, sockets y dispositivos mediante llamadas al sistema.

El procesador tiene al menos dos modos: **usuario** y **núcleo**. Tu código corre normalmente en modo usuario y no puede escribir directamente en memoria ajena ni hablar con el disco. Para pedir algo, invoca una **llamada al sistema** (por ejemplo `read`, `write`, `fork`), que cambia a modo núcleo mediante una instrucción especial y ejecuta código confiable del sistema operativo. Python, C y Bash terminan usando estas llamadas aunque no las veas.

## El proceso y sus estados

Un proceso puede estar en varios estados:

- **Listo:** puede ejecutar, pero espera a que el planificador le asigne CPU.
- **En ejecución:** está usando un núcleo de la CPU.
- **Bloqueado o durmiendo:** espera un evento, como entrada del usuario, un temporizador o una operación de disco.
- **Terminado (zombi):** ya terminó, pero su padre todavía no recoge su código de salida.

En Linux puedes ver procesos con `ps`, por ejemplo:

```sh
ps -o pid,ppid,stat,comm -p $$
```

La orden `ps` varía según la distribución y la versión; lo que importa son las columnas: `PID` es el identificador del proceso, `PPID` el del padre, `STAT` resume el estado (`R` ejecutando, `S` durmiendo, `Z` zombi) y `COMM` el nombre del ejecutable. El directorio `/proc/<pid>/` expone información viva del proceso; por ejemplo, `/proc/self/status` describe al propio comando `cat` que lo lee:

```sh
cat /proc/self/status | head -n 8
```

Los números y nombres concretos cambian en cada ejecución; lo que se observa es la interfaz del núcleo para consultar procesos.

## Crear procesos con fork y wait

En UNIX, un proceso crea otro con `fork`. La llamada devuelve dos veces: en el hijo devuelve `0`, en el padre devuelve el PID del hijo recién creado y en caso de error devuelve `-1`. El hijo recibe una copia del espacio de direcciones (con optimización **copy-on-write**: las páginas se copian solo cuando alguien escribe).

Escribe `procesos.c` en una carpeta de práctica dentro de tu VM:

```c
#include <stdio.h>
#include <stdlib.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void) {
    fflush(stdout);
    pid_t pid = fork();
    if (pid < 0) {
        perror("fork");
        return 1;
    }
    if (pid == 0) {
        printf("hijo: pid=%ld, padre=%ld\n", (long)getpid(), (long)getppid());
        return 0;
    }
    int estado = 0;
    waitpid(pid, &estado, 0);
    printf("padre: el hijo terminó con código %d\n", WEXITSTATUS(estado));
    return 0;
}
```

Compila y ejecuta:

```sh
gcc -std=c11 -Wall -Wextra -Werror -O0 procesos.c -o procesos
./procesos
```

Una ejecución real en Linux mostró:

```text
hijo: pid=17727, padre=17726
padre: el hijo terminó con código 0
```

Los números de PID cambian en cada ejecución; el orden sí es estable porque el padre espera con `waitpid` a que el hijo termine antes de imprimir. `fflush(stdout)` evita que el búfer de salida se duplique en el hijo si el padre ya tenía texto pendiente antes de `fork`.

### exec y el ciclo de vida

`fork` copia el proceso; **`exec`** (en sus variantes `execl`, `execvp`, `execve`, etc.) reemplaza la imagen del proceso por otro programa, conservando el PID y los archivos abiertos. La combinación típica de un shell es:

1. Hace `fork` para crear un hijo.
2. En el hijo llama a `execvp` con el comando solicitado.
3. En el padre hace `waitpid` para esperar a que termine.

El shell también bifurca antes de una tubería o una redirección para conectar descriptores. Cuando escribes `ls -l | sort` en Bash, hay al menos dos procesos conectados por una tubería.

Mira `man 2 fork`, `man 2 execve` y `man 2 wait` en la VM. Si practicas en un entorno sin páginas de manual, consulta las fuentes enlazadas al final.

### Zombis y huérfanos

Si el hijo termina y el padre nunca llama a `wait`/`waitpid`, el hijo queda como **zombi** hasta que el padre lo recoja o termine. Los zombis no consumen CPU, pero ocupan una entrada en la tabla de procesos. Si el padre muere antes que el hijo, el hijo queda **huérfano** y el sistema lo adopta (en Linux, normalmente un subreaper o `init`), que se encarga de recogerlo.

## Procesos frente a hilos

Un **hilo** (thread) es una unidad de ejecución dentro de un proceso. Todos los hilos de un proceso comparten:

- El espacio de direcciones, los datos globales y los descriptores de archivo.
- La misma memoria y los mismos recursos.

Pero cada hilo tiene:

- Su propia pila y su propio conjunto de registros.
- Su propio estado en el planificador y su contador de programa.

Cambiar de un hilo a otro del mismo proceso suele ser más barato que cambiar de proceso, porque no hay que cambiar el espacio de direcciones. El precio es que un error de memoria en un hilo puede afectar a todos los demás. La colaboración entre hilos, los candados y las condiciones de carrera se estudian en [Concurrencia y paralelismo](concurrencia-y-paralelismo.html).

En una terminal puedes ver hilos con `ps -L -p <pid>` (la columna `LWP` identifica cada hilo ligero). Prueba a lanzar un servidor Python en tu VM y observa sus hilos; no cambies procesos del sistema anfitrión.

## Planificación de la CPU

¿Cómo reparte el sistema la CPU entre varios procesos listos? El **planificador** mantiene colas de procesos y decide a quién le toca ejecutar. Dos ideas básicas:

- **Rodaja de tiempo (time slice):** el proceso usa la CPU durante un intervalo pequeño y luego el sistema puede cambiar a otro. Así un proceso que calcula mucho no bloquea la interfaz gráfica ni tus comandos.
- **Prioridad y equidad:** los procesos interactivos suelen necesitar respuesta rápida; los procesos de fondo pueden ceder tiempo. Los sistemas modernos usan políticas con prioridades dinámicas y herencia de prioridad, pero el objetivo es parecido: mantener la máquina utilizable y repartir el recurso de forma razonable.

Medir la planificación real es difícil y depende de la carga; las herramientas como `top` o `ps` muestran el uso de CPU, no la política exacta. Lo importante es distinguir **concurrencia** (varios procesos progresan en el mismo intervalo de tiempo) de **paralelismo** (varias instrucciones se ejecutan literalmente al mismo tiempo en distintos núcleos).

## Funciones especializadas y compromisos de diseño

Un sistema operativo no es solo el de una laptop. Sus funciones y prioridades cambian según el entorno:

- **Servidores:** muchos procesos y usuarios, red intensiva, virtualización, aislamiento, disponibilidad y administración remota. Priorizan rendimiento sostenido, seguridad y capacidad de observar el sistema.
- **Escritorio:** interfaz gráfica, controladores de periféricos, archivos locales, actualizaciones y compatibilidad con aplicaciones diversas.
- **Móviles:** gestión agresiva de energía, ciclo de vida de apps, permisos en tiempo de ejecución, actualizaciones firmadas y aislamiento entre aplicaciones.
- **Embebidos y tiempo real:** recursos escasos, plazos deterministas, arranque rápido, a veces sin memoria virtual ni sistema de archivos; un RTOS o Linux embebido cubre ese nicho (ver [Sistemas móviles, embebidos y robótica](sistemas-moviles-embebidos-y-robotica.html)).
- **Sistemas distribuidos y nube:** el SO de cada nodo se coordina con hipervisores, contenedores y orquestadores; la frontera entre sistema operativo y aplicación se vuelve difusa.

Los **compromisos de diseño** aparecen en cada decisión: rendimiento frente a aislamiento (una llamada al sistema tiene costo), seguridad frente a compatibilidad (un mecanismo nuevo puede romper apps viejas), simplicidad frente a funciones, y latencia frente a eficiencia energética. La **seguridad es una preocupación transversal**: no es una capa que se añade al final, sino una propiedad que se diseña en la gestión de memoria, procesos, archivos, permisos y actualizaciones.

## Enfoques de diseño y evolución

La organización del núcleo (*kernel*) varía:

| Enfoque | Idea | Ventaja | Costo |
|---|---|---|---|
| Monolítico | Todo el núcleo (procesos, memoria, archivos, drivers) en un espacio privilegiado | Rápido, llamadas internas directas | Un fallo en un driver puede tumbar el sistema; núcleo grande |
| Capas | Servicios organizados en niveles que solo dependen del inferior | Diseño claro y depurable | Capas rígidas y sobrecarga al cruzar fronteras |
| Microkernel | Núcleo mínimo (IPC, planificación básica, memoria); drivers y archivos como servidores en espacio de usuario | Aislamiento, fácil de verificar | Costo de paso de mensajes y complejidad de IPC |
| Híbrido / modular | Núcleo con módulos cargables y algunos servicios fuera | Equilibrio práctico | Fronteras menos puras |

Linux es un núcleo **monolítico modular** (drivers y módulos cargables); Minix, QNX y seL4 son **microkernels**; Windows y macOS combinan núcleo con servicios en espacio de usuario (**híbridos**). La **evolución** acompaña al hardware: de máquinas sin protección a memoria virtual, modo dual, interrupciones, multiprocesadores, virtualización asistida por hardware y contenedores. Cada avance agregó abstracciones (procesos, hilos, máquinas virtuales, espacios de nombres) para que las aplicaciones no dependan de los detalles físicos.

## Recursos, asignación justa y ataques a la planificación

Un SO administra **recursos** de distinto tipo: tiempo de CPU, memoria, espacio en disco, ancho de banda de red, descriptores de archivo, impresoras y dispositivos. La asignación puede buscar equidad, prioridad, plazo o rendimiento:

- **Turno rotatorio (*round robin*) y colas multinivel:** reparten la CPU por rodajas y favorecen procesos interactivos.
- **Participación proporcional (*fair share*):** cada usuario o grupo recibe una fracción definida del recurso, por ejemplo con cuotas de CPU o de disco.
- **Subasta y lotería:** asignan probabilísticamente según prioridades o tickets; son justas a largo plazo y simples de implementar.
- **Límites y grupos de control:** en Linux, `nice`, `ulimit`, cuotas y *cgroups* acotan CPU, memoria y E/S por proceso o contenedor. Sin límites, un proceso puede consumir todo y degradar al resto.

La planificación también es blanco de **ataques**: un **fork bomb** crea procesos hasta agotar la tabla de procesos; un bucle de alta prioridad deja en inanición a los demás; un ataque de **agotamiento** de memoria o descriptores provoca fallos; la **inversión de prioridad** hace que una tarea de baja prioridad que retiene un recurso bloquee a una de alta (se mitiga con herencia de prioridad). Las **vulnerabilidades del SO** incluyen desbordamientos de búfer en el núcleo o drivers, escalada de privilegios, condiciones de carrera en llamadas al sistema y errores de validación (por ejemplo, `TOCTOU` entre comprobar y usar). Mitigaciones: mínimo privilegio, separación de espacios de usuario y núcleo, actualizaciones oportunas, `seccomp` y capacidades restringidas, `namespaces`/contenedores, verificación de entradas en el núcleo y mecanismos como ASLR, NX y canarios de pila (ver [Seguridad en sistemas](seguridad-en-sistemas.html)).

## Llamadas al sistema en la práctica

Si tienes `strace` instalado en tu VM, puedes ver las llamadas de un comando sencillo:

```sh
strace -c ls /tmp
```

No pasa nada si no está instalado; la observación opcional no es requisito. Otra forma de ver la interceptación del núcleo es compilar el programa `procesos.c` y ejecutarlo bajo `strace -f ./procesos`, que muestra `clone`, `wait4` y `exit_group`. En este curso no necesitas instalar herramientas extra: con `ps`, `/proc` y el programa de ejemplo ya puedes comprobar los conceptos.

## Errores frecuentes

- **Olvidar `wait` para el hijo.** El hijo queda zombi; en un programa pequeño el sistema lo limpia al salir el padre, pero en un servicio que crea muchos hijos se acumulan.
- **No distinguir el retorno de `fork`.** Comprobar `pid == 0` es el hijo; `pid > 0` es el padre; `pid < 0` es error. Un `if (pid)` mal escrito hace que el padre ejecute código del hijo.
- **Llamar a `fork` dentro de un ciclo sin salir.** Puedes multiplicar procesos de forma explosiva; en ejemplos didácticos, el hijo debe hacer su tarea y terminar o `exec`.
- **Usar `exit` en el hijo justo después de `fork` sin pensar en búferes.** `exit` vacía los búferes copiados y puede duplicar salida; `_exit` termina sin vaciar búferes de la biblioteca. En programas en C, flushear antes de bifurcar o usar `_exit` en el hijo cuando corresponda.
- **Creer que los hilos están aislados.** Comparten memoria y descriptores; una escritura en un arreglo global la ven los demás hilos.
- **Confundir proceso con programa.** El mismo ejecutable puede tener varios procesos en ejecución, cada uno con su propio PID y estado.
- **Confiar en el número de PID como identidad permanente.** Los PID se reutilizan; para seguimiento persistente se usan identificadores propios y marcas de tiempo.
- **Suponer que lo que no se escribe en disco es lo único que el proceso guarda.** Descriptores, directorio actual, máscara de permisos y entorno también forman parte del estado del proceso.

## Cómo comprobar lo aprendido

1. Compila y ejecuta `procesos.c` dos veces. Anota los PID de padre e hijo en cada ejecución y explica por qué cambian y por qué el orden de las líneas se mantiene. Respuesta esperada: el sistema asigna PIDs nuevos; `waitpid` obliga al padre a esperar al hijo.
2. Cambia el hijo para que devuelva `7` en lugar de `0`. Ejecuta y comprueba que el padre imprime `código 7`. Si usas `return 7`, `WEXITSTATUS(estado)` debe ser 7.
3. Ejecuta `ps -o pid,ppid,stat,comm -p $$` en tu VM y localiza el padre del shell. ¿Qué proceso es? Varía según la terminal o sesión, pero normalmente es la terminal o el gestor de sesión.
4. Explica la diferencia entre un proceso bloqueado y uno listo. Da un ejemplo de cada uno.
5. ¿Qué hace `fork` con la memoria del proceso? ¿Por qué se habla de copy-on-write? Respuesta esperada: crea una copia lógica con páginas compartidas hasta que alguna escritura provoque la copia de la página.
6. ¿Por qué un servidor que atiende muchas conexiones podría usar hilos en lugar de procesos? ¿Qué riesgo adicional introduce? Respuesta esperada: compartir memoria reduce el costo de cambio y permite compartir estado; a cambio, un acceso concurrente sin protección puede corromper datos.

Esta ficha prepara [Memoria virtual y sistemas de archivos](memoria-virtual-y-sistemas-de-archivos.html), [Concurrencia y paralelismo](concurrencia-y-paralelismo.html) y el [Proyecto de Nivel 3](proyecto-nivel-3.html), donde varios clientes pueden hablar con un servicio local al mismo tiempo. El arranque del sistema y la creación de servicios se ven en [Arranque de un sistema](arranque-de-un-sistema.html).

## Preguntas para seguir explorando

- ¿Qué pasa con los descriptores de archivo abiertos cuando un proceso hace `fork` y luego `exec`?
- ¿Cómo decide el núcleo qué página de memoria puede leer un proceso? Relaciónalo con la ficha de memoria virtual.
- ¿Qué diferencia hay entre terminar un proceso con `SIGTERM` y con `SIGKILL`? ¿Cuál puede ignorarse?
- Si un servicio recibe diez peticiones a la vez, ¿preferirías diez procesos, diez hilos o un bucle de eventos? Argumenta según el costo de cambio y el aislamiento.
