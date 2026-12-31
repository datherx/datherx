---
titulo: "Concurrencia y paralelismo: condiciones de carrera, candados y procesos distribuidos"
slug: concurrencia-y-paralelismo
tipo: disciplina
disciplina: Informática
tema: Condiciones de carrera, candados, hilos, procesos y sistemas distribuidos
nivel: profundo
estado: verificado
fecha_revision: 2026-12-30
resumen: Por qué dos tareas que comparten datos pueden perder actualizaciones, cómo proteger secciones críticas con candados sin caer en interbloqueos, cuándo conviene usar hilos o procesos y qué retos añaden los sistemas distribuidos.
prerrequisitos:
  - Entender procesos, hilos y cambios de contexto
  - Saber qué es una cola FIFO y cómo se usa
  - Escribir y probar funciones en Python
fundamentos:
  - Varias tareas pueden intercalar sus operaciones y producir resultados distintos a los esperados
  - Una condición de carrera ocurre cuando el resultado depende del orden de acceso a datos compartidos
  - Un candado protege una sección crítica, pero candados mal ordenados pueden causar interbloqueo
  - Los hilos comparten memoria; los procesos separan memoria y se comunican por colas o sockets
  - Los sistemas distribuidos añaden latencia, fallos parciales y necesidad de idempotencia y coordinación
relaciones:
  - prerrequisito:sistemas-operativos-procesos
  - prerrequisito:listas-pilas-y-colas
  - prerrequisito:funciones-y-modularidad
  - parte_de:informatica-mapa
  - relacionado_con:redes-tcp-ip
  - relacionado_con:bases-de-datos-relacionales
  - relacionado_con:seguridad-en-sistemas
  - relacionado_con:proyecto-nivel-3
  - relacionado_con:sistemas-operativos-procesos
  - relacionado_con:programacion-paralela

fuentes:
  - Remzi Arpaci-Dusseau y Andrea Arpaci-Dusseau — OSTEP, «Concurrency: An Introduction» — https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf
  - Remzi Arpaci-Dusseau y Andrea Arpaci-Dusseau — OSTEP, «Lock-based Data Structures» — https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks.pdf
  - Dive into Systems — «Leveraging Shared Memory in the Multicore Era» — https://diveintosystems.org/book/C14-SharedMemory/index.html
  - Dive into Systems — «Parallel Programming» — https://diveintosystems.org/book/C15-Parallel/index.html
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Parallel and Distributed Computing — https://csed.acm.org/parallel-and-distributed-computing/
  - Python Software Foundation — «threading — Thread-based parallelism» — https://docs.python.org/es/3/library/threading.html
  - Python Software Foundation — «multiprocessing — Process-based parallelism» — https://docs.python.org/es/3/library/multiprocessing.html
  - Linux man-pages — pthreads(7) — https://man7.org/linux/man-pages/man7/pthreads.7.html
limites:
  - Los ejemplos usan Python y se ejecutan en una VM o carpeta temporal; no se administran hilos del sistema anfitrión.
  - Los sistemas distribuidos se presentan como introducción conceptual; no se implementa consenso, replicación ni tolerancia a particiones de red.
  - El GIL de CPython depende de la versión y de si se usa una compilación con hilos nativos opcional; aquí se explica el caso clásico y se recomienda medir en tu entorno.
  - Las condiciones de carrera no siempre aparecen en cada ejecución; los ejemplos usan barreras para hacer visible un intercalado concreto, no para demostrar que todos los programas fallan siempre.
---

## Objetivo de aprendizaje

Al terminar podrás explicar la diferencia entre concurrencia y paralelismo, reproducir una condición de carrera con un ejemplo controlado, corregirla con un candado, describir qué es un interbloqueo y elegir entre hilos, procesos y colas según el problema. También podrás relacionar estos conceptos con transacciones de bases de datos y servicios en red.

## Concurrencia no es lo mismo que paralelismo

**Concurrencia** es la capacidad de un sistema para manejar varias tareas que progresan en intervalos solapados, incluso si solo hay un núcleo. Un navegador descarga una imagen mientras dibuja la página y atiende el teclado; las tareas avanzan un poco cada una, intercaladas por el planificador. **Paralelismo** es ejecutar instrucciones al mismo tiempo en dos o más núcleos físicos o lógicos. Dos tareas pueden ser concurrentes sin ser paralelas, y el paralelismo es una forma de lograr más velocidad en programas que se pueden dividir.

El problema aparece cuando varias tareas comparten estado mutable: variables, archivos, filas de una tabla o conexiones de red. Si el resultado depende de qué tarea leyó o escribió primero, hay una **condición de carrera**.

## Una condición de carrera visible

Supón que dos hilos leen una variable compartida, suman uno y escriben el resultado. La operación `contador += 1` no es atómica: se compone de leer, sumar y escribir. Si ambos hilos leen antes de que el otro escriba, se pierde una actualización.

El siguiente programa fuerza ese intercalado con una **barrera**: los dos hilos leen el valor, esperan a que ambos hayan leído y luego escriben. Después repite el experimento con un candado alrededor de la lectura y la escritura:

```python
import threading
from threading import Barrier, Lock

# 1) Carrera: ambas leen 0 y ambas escriben 1
barrera = Barrier(2)
contador = 0


def sumar_sin_lock():
    global contador
    actual = contador
    barrera.wait()
    contador = actual + 1


hilos = [threading.Thread(target=sumar_sin_lock) for _ in range(2)]
for h in hilos:
    h.start()
for h in hilos:
    h.join()
print("sin lock:", contador)   # 1

# 2) Con lock: la lectura y la escritura son atómicas entre hilos
barrera = Barrier(2)
candado = Lock()
contador = 0


def sumar_con_lock():
    global contador
    barrera.wait()
    with candado:
        actual = contador
        contador = actual + 1


hilos = [threading.Thread(target=sumar_con_lock) for _ in range(2)]
for h in hilos:
    h.start()
for h in hilos:
    h.join()
print("con lock:", contador)   # 2
```

La salida verificada es:

```text
sin lock: 1
con lock: 2
```

En el primer caso ambos leyeron `0`, ambos escribieron `1` y el resultado final debería haber sido `2`. En el segundo, el candado hace que solo un hilo entre a leer y escribir a la vez; el otro espera y luego lee `1` para escribir `2`. La región de código que no debe intercalarse se llama **sección crítica**.

Nota: en este ejemplo la barrera dentro del candado se movió fuera a propósito. Si un hilo mantuviera el candado mientras espera en una barrera a que otro hilo haga lo mismo, ambos se quedarían esperando para siempre: sería un interbloqueo.

## Candados, exclusión mutua y bloqueos

Un **candado** o mutex ofrece dos operaciones: adquirir y liberar. Mientras un hilo lo tiene, los demás que intentan adquirirlo se bloquean hasta que se libere. En Python, `with candado:` garantiza que se libere aunque ocurra una excepción dentro del bloque.

Buenas prácticas:

- **Proteger todas las lecturas y escrituras del estado compartido**, no solo algunas. Un candado a medias no sirve.
- **Mantener la sección crítica corta.** Si dentro del candado haces una consulta de red, un cálculo largo o esperas al usuario, bloqueas a todos los demás y pierdes paralelismo.
- **No llamar código que vuelva a adquirir el mismo candado** si es un candado no reentrante; en Python `threading.Lock` no es reentrante, mientras que `RLock` sí. Un candado no reentrante adquirido dos veces por el mismo hilo produce interbloqueo.
- **Definir un orden global de candados** cuando necesitas más de uno. Si el hilo A toma el candado 1 y luego el 2, y el hilo B toma el 2 y luego el 1, ambos pueden quedarse esperando: cada uno tiene lo que el otro quiere.

Las cuatro condiciones clásicas para un **deadlock** (interbloqueo) son: exclusión mutua, retención y espera, no expropiación y espera circular. Se puede romper alguna de ellas, por ejemplo evitando la espera circular con un orden fijo de adquisición o usando intentos con tiempo límite (`acquire(timeout=...)`). En sistemas reales también existen esperas activas, inanición (un hilo que nunca consigue el candado) y problemas de prioridad.

### Operaciones compuestas

Otro patrón peligroso es «comprobar y luego actuar» sin candado:

```python
# Mal: entre la comprobación y la escritura otro hilo puede cambiar el estado
#if not existe_usuario(nombre):
#    crear_usuario(nombre)

# Bien: una sola operación atómica o protegida por un candado
```

El comentario del ejemplo evita ejecutar código ficticio; la idea es que si `existe_usuario` y `crear_usuario` son dos pasos separados, dos hilos pueden pasar la comprobación a la vez y crear duplicados. En una base de datos esto se resuelve con restricciones `UNIQUE`, transacciones o bloqueos; en memoria, con un candado que cubra ambos pasos o con una estructura de datos concurrente adecuada. Es el mismo patrón que la condición de carrera de la transferencia bancaria de [Bases de datos relacionales](bases-de-datos-relacionales.html).

## Spin-locks, interrupciones y espera activa

Un **spin-lock** (candado de giro) es un candado que, si está ocupado, hace que el hilo **gire** comprobando una y otra vez hasta que se libera, en lugar de dormir. Se implementa con una operación atómica como *test-and-set* o *compare-and-swap* y una barrera de memoria. Ventaja: si la sección crítica dura muy poco (unos pocos ciclos), evita el costo de dormir y despertar; en un sistema con varios núcleos es eficiente para candados cortos. Desventaja: desperdicia CPU si la espera se alarga, y en un sistema de un solo núcleo puede ser fatal si el hilo que tiene el candado fue desalojado: el que gira nunca lo suelta y se pierde tiempo. Por eso los spin-locks solo se usan en código de bajo nivel, con secciones muy cortas y a menudo con interrupciones desactivadas.

Las **interrupciones** son la forma en que hardware y software avisan al procesador de un evento (un temporizador, un paquete de red, una tecla). En concurrencia cumplen varios papeles:

- **Cambio de contexto forzado:** el temporizador interrumpe al proceso actual y da oportunidad al planificador de ejecutar otro; sin esa interrupción, un bucle infinito monopolizaría la CPU.
- **Despertar bloqueados:** un hilo que espera un candado o una operación de E/S se marca como listo cuando llega la interrupción del dispositivo o se libera el recurso.
- **Protección de estructuras del núcleo:** durante una sección crítica muy corta, un núcleo puede desactivar interrupciones locales en esa CPU para que no lo interrumpan a medias; es peligroso si la sección se alarga o si se intenta tomar un candado que puede estar retenido por otro núcleo (puede provocar interbloqueo).
- **Manejadores (ISR):** deben ser cortos y no bloquearse; el trabajo pesado se difiere a una segunda mitad o a un hilo del núcleo. En sistemas de tiempo real, la latencia de atención de interrupciones es parte del peor caso.

En resumen: el temporizador y las interrupciones hacen posible el multiprograma y la concurrencia; los candados y semáforos coordinan; los spin-locks optimizan esperas mínimas. Ninguna herramienta sustituye entender qué recurso se comparte y qué invariante se protege.

## Hilos, procesos y el GIL

En Python, los hilos son útiles para tareas limitadas por entrada/salida: esperar una respuesta de red, leer archivos o mantener una interfaz receptiva. En las versiones clásicas de CPython, el **GIL** (Global Interpreter Lock) hace que solo un hilo ejecute bytecode de Python a la vez. Por eso dos hilos que suman en un bucle no suelen aprovechar dos núcleos para cálculo puro, aunque sí pueden solaparse durante llamadas que liberan el GIL (como muchas operaciones de E/S). Algunas compilaciones y versiones experimentales permiten prescindir del GIL; no des por hecho el comportamiento sin medir en tu entorno.

Para trabajo intensivo de CPU en Python se usan **procesos** (`multiprocessing` o `subprocess`): cada proceso tiene su propio intérprete y espacio de memoria, así que trabajan en paralelo de verdad, a cambio de más costo de creación y de comunicación. Un ejemplo mínimo:

```python
from multiprocessing import Pool


def cuadrado(n):
    return n * n


if __name__ == "__main__":
    with Pool(processes=2) as grupo:
        print(grupo.map(cuadrado, [1, 2, 3, 4]))
```

La salida es `[1, 4, 9, 16]`. La guarda `if __name__ == "__main__":` importa: al crear procesos hijos, el módulo se vuelve a importar y sin la guarda podrías crear procesos recursivamente sin querer. En Linux el método de inicio típico es `fork` o `forkserver`; elija el que elija tu entorno, la guarda es buena práctica.

### Comunicación: memoria compartida frente a mensajes

Los hilos comparten memoria; por eso necesitan candados. Los procesos no comparten el espacio de direcciones por defecto: se comunican con **colas**, tuberías, sockets o memoria compartida explícita. La comunicación por mensajes facilita razonar porque no hay una variable global que dos tareas modifiquen al mismo tiempo, pero introduce copias, serialización y posibles bloqueos si la cola se llena o si un proceso muere.

Regla práctica: si necesitas compartir mucho estado mutable y operaciones rápidas, un candado bien delimitado puede servir; si las tareas son independientes o quieres aislar fallos, usa procesos y mensajes. Y si el estado vive en una base de datos, deja que la base gestione la concurrencia con transacciones y restricciones en lugar de reinventar candados en memoria.

## Sistemas distribuidos

Cuando las tareas corren en máquinas distintas conectadas por red, aparecen problemas nuevos:

- **Latencia y tiempo:** una operación que parecía instantánea puede tardar milisegundos o perderse; los relojes de las máquinas no están perfectamente sincronizados.
- **Fallos parciales:** una máquina puede caerse mientras otra sigue funcionando; el cliente no siempre sabe si el servidor recibió su petición.
- **Reintentos e idempotencia:** si un cliente reintenta una compra porque no recibió respuesta, el servidor debe evitar cobrar dos veces; se usan identificadores de operación y operaciones idempotentes.
- **Particiones de red:** dos partes del sistema pueden comunicarse entre sí pero no con la otra; aparece la disyuntiva entre seguir respondiendo con datos posiblemente desactualizados o rechazar operaciones para conservar consistencia (idea que resume el teorema CAP).
- **Replicación y consenso:** mantener copias de los datos requiere protocolos para elegir líder, ordenar escrituras y recuperarse; se estudian en cursos avanzados de sistemas distribuidos.

Los servicios locales de este nivel son un primer paso: un proceso servidor que atiende peticiones en la misma máquina. El [Proyecto de Nivel 3](proyecto-nivel-3.html) añade concurrencia al servicio con un candado para que las escrituras a la base y a la bitácora no se entremezclen; si mañana el servicio se separara en varias máquinas, harían falta mecanismos de coordinación distinta.

## Errores frecuentes

- **Creer que `+=` o `append` son atómicos.** En Python muchas operaciones simples pueden intercalarse o no estar protegidas entre hilos; no asumas atomicidad sin verificar el nivel de abstracción.
- **Usar un candado solo en una parte del código.** Si un hilo lee sin candado mientras otro escribe con candado, la condición de carrera sigue existiendo.
- **Mantener el candado mientras se espera algo lento.** Una llamada de red, un `sleep` o una barrera dentro del candado puede bloquear todo o producir interbloqueo.
- **Adquirir dos candados en órdenes distintos.** Es una receta clásica de deadlock; documenta y respeta un orden.
- **Usar hilos para acelerar cálculo puro en Python sin medir.** El GIL puede hacer que el programa no vaya más rápido e incluso sea más lento por el cambio de contexto.
- **Olvidar `join()` o cerrar procesos.** Los programas pueden terminar antes de que los hijos hagan su trabajo o dejar recursos abiertos.
- **Confundir condición de carrera con error determinista.** Una carrera puede no manifestarse en tus pruebas y aparecer en producción con más carga; usa pruebas de estrés y razonamiento sobre el intercalado.
- **Reintentar sin idempotencia.** En una red, un timeout no significa que la operación no ocurrió; repetirla a ciegas puede duplicar efectos.

## Cómo comprobar lo aprendido

1. Ejecuta el programa de `concurrencia.py`. Debe imprimir `sin lock: 1` y `con lock: 2`. Explica por qué la barrera hace visible el problema la primera vez.
2. Cambia el contador por un total que sume `100_000` en dos hilos con candado. Comprueba que el resultado es `200_000`. Si quitas el candado, ¿el resultado será siempre distinto? Respuesta esperada: no necesariamente; la carrera puede aparecer de forma intermitente y el resultado incorrecto depende del intercalado.
3. Dibuja dos hilos que toman los candados A y B en orden distinto y muestra cómo se produce un interbloqueo. ¿Qué regla aplicarías para evitarlo? Respuesta esperada: todos adquieren los candados en el mismo orden o se usan tiempos de espera.
4. Ejecuta el ejemplo de `multiprocessing` y compáralo con usar hilos para la misma tarea de cuadrados. ¿Cuál es más rápido en tu VM para cuatro números? Las mediciones pequeñas tienen mucho ruido; prueba con más carga y anota que los resultados dependen del entorno.
5. ¿Por qué una tienda en línea necesita un identificador de operación en un reintento de pago? Respuesta esperada: porque si la red se corta después de que el servidor procesó el pago, el cliente reintenta y sin idempotencia podría cobrarse dos veces.

Practica la escritura concurrente segura en [Proyecto de Nivel 3](proyecto-nivel-3.html), donde el servicio local usa un candado para proteger base de datos y bitácora. También se aplica en [Bases de datos relacionales](bases-de-datos-relacionales.html) al hablar de transacciones y en [Redes TCP/IP](redes-tcp-ip.html) al atender varios clientes.

## Preguntas para seguir explorando

- ¿Qué diferencia hay entre un candado, un semáforo y una variable de condición?
- ¿Cómo afecta el orden de adquisición de candados a la probabilidad de interbloqueo?
- ¿Qué significa que una operación sea idempotente y cómo se implementa en una API HTTP?
- ¿Cuándo elegirías un modelo de actores o paso de mensajes en lugar de memoria compartida?
