---
titulo: "Programación paralela y distribuida: tareas, mensajes y fallos"
slug: programacion-paralela
tipo: disciplina
disciplina: Informática
tema: Dependencias, DAG de tareas, modelos de paralelismo, consistencia y tolerancia a fallos
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-29
resumen: Cómo se descompone un programa para ejecutar varias partes a la vez, qué modelos existen (memoria compartida, paso de mensajes, futuros y actores), por qué la consistencia y la tolerancia a fallos no aparecen solas y cómo se mide el rendimiento.
prerrequisitos:
  - Haber leído Concurrencia y paralelismo
  - Saber qué es un proceso y un hilo
fundamentos:
  - Paralelizar exige identificar dependencias entre tareas y respetarlas
  - El DAG de tareas describe qué puede ejecutarse a la vez y qué debe esperar
  - Memoria compartida y paso de mensajes resuelven la comunicación con costos distintos
  - La consistencia y la tolerancia a fallos son propiedades de diseño, no efectos automáticos
  - El rendimiento se evalúa con speedup, eficiencia y leyes de Amdahl y Gustafson
relaciones:
  - prerrequisito:concurrencia-y-paralelismo
  - relacionado_con:sistemas-operativos-procesos
  - relacionado_con:redes-tcp-ip
  - relacionado_con:practica-paralelismo-con-hilos
  - relacionado_con:fiabilidad-y-tolerancia-a-fallos
  - parte_de:informatica-mapa
fuentes:
  - MIT OpenCourseWare — «6.172 Performance Engineering of Software Systems» — https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/
  - Carnegie Mellon University — «15-418 Parallel Computer Architecture and Programming» — https://www.cs.cmu.edu/~418/
  - Lawrence Livermore National Laboratory — «OpenMP Tutorials» — https://hpc-tutorials.llnl.gov/openmp/
  - Python Software Foundation — «threading — Thread-based parallelism» — https://docs.python.org/es/3/library/threading.html
limites:
  - Es una introducción conceptual; no enseña a programar con MPI, CUDA ni OpenMP en profundidad.
  - No cubre modelos formales de consistencia débil ni algoritmos de consenso en detalle.
  - Las leyes de Amdahl y Gustafson se explican como intuición, sin desarrollos algebraicos.
  - No trata rendimiento energético ni sistemas distribuidos a escala industrial.
---

## Por qué cuesta paralelizar

Tener varios núcleos no hace que un programa vaya automáticamente más rápido. Hay que **encontrar trabajo independiente** y ejecutarlo a la vez sin violar las dependencias. Si una tarea necesita el resultado de otra, debe esperar. El **grafo dirigido acíclico (DAG) de tareas** representa eso: cada nodo es una tarea y cada flecha indica «debe terminar antes de». El camino más largo del DAG marca el tiempo mínimo posible aunque tengas infinitos procesadores.

Por ejemplo, para preparar un informe se pueden leer tres archivos en paralelo, pero el resumen solo se puede escribir cuando los tres terminaron. Paralelismo de **datos** reparte la misma operación sobre muchos elementos (procesar mil imágenes); paralelismo de **tareas** reparte operaciones distintas (leer, comprimir, enviar). Los dos se combinan.

## Modelos de comunicación

En **memoria compartida**, varios hilos o procesos leen y escriben el mismo espacio de direcciones. Es cómodo, pero exige sincronización: candados, variables atómicas, barreras. Los hilos de Python comparten memoria, aunque el intérprete (GIL) limita la ejecución paralela de código Python puro; los procesos evitan esa limitación a cambio de comunicar datos por colas o tuberías.

En **paso de mensajes**, cada proceso tiene su propia memoria y se comunica enviando mensajes: sockets, colas, RPC, MPI. Es el modelo natural en clústeres y sistemas distribuidos. Obliga a serializar datos, pensar en latencias, pérdidas y reintentos, pero evita muchas condiciones de carrera porque nadie escribe en la memoria del otro sin permiso.

| Modelo | Comunicación | Ventaja | Reto |
|---|---|---|---|
| Memoria compartida (hilos) | Variables compartidas | Rápido y sencillo localmente | Candados y condiciones de carrera |
| Futuros y promesas | Resultado diferido | Componer tareas asíncronas | Comprender orden real de ejecución |
| Actores | Mensajes a buzones | Aislamiento por actor | Diseñar protocolos y supervisión |
| Paso de mensajes (MPI/RPC) | Envío explícito | Escala a clústeres | Serialización, red y fallos |

## Consistencia y coordinación

La **consistencia secuencial** es la idea de que el resultado de una ejecución concurrente se ve como si las operaciones se hubieran ejecutado en algún orden, una tras otra. No sale gratis: requiere sincronizar accesos. Sin candados, dos hilos que suman a la vez pueden perder actualizaciones; con granularidad demasiado gruesa, el programa se vuelve casi secuencial.

Las **barreras** obligan a que todos los hilos lleguen a un punto antes de seguir; el patrón **productor-consumidor** usa colas para desacoplar ritmos; las operaciones **atómicas** evitan carreras en contadores simples; los **futuros** representan un valor que estará disponible después; los **actores** procesan mensajes de uno en uno y se supervisan entre sí. Cada mecanismo tiene un costo, y el diseño consiste en elegir el más simple que garantice lo necesario.

## Por qué la tolerancia a fallos no surge sola

Un programa secuencial que falla se detiene y ya. Un sistema paralelo o distribuido puede fallar en una parte mientras otras siguen: un nodo se cae, un mensaje se pierde, un disco devuelve un error. Para sobrevivir hacen falta **réplicas**, **checkpoints**, **reintentos con idempotencia**, **detección de fallos** y protocolos de consenso. Nada de eso aparece por usar hilos o sockets: es diseño explícito.

Tampoco la consistencia entre réplicas es automática. Si un cliente escribe en una réplica y otro lee de otra, puede ver datos viejos. Los sistemas reales eligen entre consistencia fuerte (más coordinación) y consistencia eventual (más disponibilidad), según el problema. [Fiabilidad y tolerancia a fallos](fiabilidad-y-tolerancia-a-fallos.html) desarrolla el tema.

## Cómo se mide el rendimiento

El **speedup** es el tiempo secuencial dividido por el tiempo paralelo; la **eficiencia** divide el speedup entre el número de procesadores. La **ley de Amdahl** recuerda que si una fracción del trabajo es inevitablemente secuencial, el speedup máximo está acotado por ella. La **ley de Gustafson** matiza: en problemas grandes, el trabajo paralelo crece con el tamaño y el límite se relaja.

Además del speedup importan la latencia, el uso de memoria, el consumo energético y el costo de comunicación. Un programa que escala bien en 4 núcleos puede empeorar en 32 por contención o por datos que no caben en caché. Medir antes y después, con cargas realistas, es parte del oficio.

## Conexión con otras fichas

[Concurrencia y paralelismo](concurrencia-y-paralelismo.html) introduce hilos, regiones críticas e interbloqueos. [Sistemas operativos: procesos](sistemas-operativos-procesos.html) explica cómo el sistema planifica y aísla la ejecución. La [Práctica — paralelismo con hilos](practica-paralelismo-con-hilos.html) muestra condiciones de carrera, candados y productor-consumidor con código ejecutable.

## Lo que esta ficha no resuelve

- No es un manual de MPI, OpenMP, CUDA ni programación de sistemas distribuidos reales.
- No demuestra teoremas de consenso ni desarrolla modelos formales de consistencia.
- No cubre ajuste de rendimiento a bajo nivel (afinidad, NUMA, vectorización).
- No trata seguridad de sistemas distribuidos ni tolerancia a ataques bizantinos.

## Preguntas para seguir explorando

- ¿Por qué dos tareas que se ejecutan «a la vez» pueden tardar más que secuencialmente?
- ¿Qué diferencia hay entre un hilo y un actor en cuanto a quién puede modificar los datos?
- Si el 20 % de un programa es secuencial, ¿qué speedup máximo se obtiene con muchos núcleos?
- ¿Por qué duplicar servidores no basta sin replicar también los datos?
