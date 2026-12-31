---
titulo: "Programación paralela y distribuida: tareas, mensajes y fallos"
slug: programacion-paralela
tipo: disciplina
disciplina: Informática
tema: Dependencias, DAG de tareas, modelos de paralelismo, consistencia y tolerancia a fallos
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-30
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
  - relacionado_con:computacion-distribuida-y-nube
  - relacionado_con:arquitectura-de-computadoras
  - relacionado_con:rendimiento-y-evaluacion-de-sistemas

fuentes:
  - MIT OpenCourseWare — «6.172 Performance Engineering of Software Systems» — https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/
  - Carnegie Mellon University — «15-418 Parallel Computer Architecture and Programming» — https://www.cs.cmu.edu/~418/
  - Lawrence Livermore National Laboratory — «OpenMP Tutorials» — https://hpc-tutorials.llnl.gov/openmp/
  - Python Software Foundation — «threading — Thread-based parallelism» — https://docs.python.org/es/3/library/threading.html
limites:
  - Es una introducción conceptual; no enseña a programar con MPI, CUDA ni OpenMP en profundidad, aunque muestra cómo se piensan RPC, map/reduce y la ejecución en GPU o clúster.
  - No cubre modelos formales de consistencia débil ni algoritmos de consenso en detalle.
  - Las leyes de Amdahl y Gustafson se explican como intuición, sin desarrollos algebraicos.
  - El rendimiento energético se toca en Rendimiento y evaluación de sistemas y Computación sostenible; los sistemas distribuidos a escala industrial se amplían en Computación distribuida y nube.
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

## Heterogeneidad, memoria y coordinación fina

En un sistema real los participantes no son idénticos: núcleos de distinta velocidad, aceleradores, nodos con más o menos memoria, redes con latencias variadas. La **heterogeneidad** obliga a repartir el trabajo según capacidad y a prever que la tarea más lenta determine el tiempo total (**straggler**). Estrategias: dividir en más tareas pequeñas, robar trabajo (*work stealing*), replicar tareas lentas o usar colas dinámicas en lugar de asignación fija.

La **coherencia de memoria** es más débil de lo que suele suponerse. En un programa con varios hilos, cada CPU puede reordenar o almacenar en búfer sus escrituras; sin barreras o invalidaciones, un hilo puede ver valores viejos aunque otro ya los escribió. Los modelos de memoria (secuencial consistente, TSO, relajado) definen qué reordenamientos se permiten; las operaciones atómicas con orden (`acquire`/`release`, `seq_cst`) establecen las garantías mínimas. En sistemas distribuidos de **almacenes de datos** (bases replicadas, cachés, almacenes clave-valor) la coherencia de caché y la consistencia de réplicas se vuelven un problema de protocolo: quién puede leer, qué versión ve cada cliente y cómo se resuelven escrituras concurrentes.

### Coordinación: sondeo, reintentos y flujos reactivos

- **Sondeo (*polling*) frente a notificación:** preguntar cada cierto tiempo si hay trabajo es simple pero gasta CPU y añade latencia; las colas con bloqueo o notificación despiertan al consumidor cuando hay datos. En redes y sistemas distribuidos se combina: sondeos con espera creciente.
- **Reintentos con retroceso exponencial y jitter:** si una operación falla por congestión o fallo transitorio, reintentar de inmediato empeora el problema. Se espera un tiempo que crece exponencialmente (1 s, 2 s, 4 s…) con un componente aleatorio para que muchos clientes no reintenten a la vez. Los reintentos deben ser **idempotentes** o acompañarse de claves de deduplicación; si no, una transferencia bancaria puede ejecutarse dos veces. Hay que fijar un máximo de intentos y distinguir errores transitorios de permanentes.
- **Circuit breaker y timeouts:** si un servicio dependiente no responde, cortar las llamadas durante un tiempo evita agotar hilos y propagar la caída. Todo llamado de red necesita timeout; esperar indefinidamente es un interbloqueo disfrazado.
- **Construcciones reactivas:** futuros, promesas, `async`/`await`, flujos observables y actores permiten expresar dependencias sin bloquear hilos. Un flujo reactivo con contrapresión (*backpressure*) regula la velocidad del productor según el consumidor; sin ella, un productor rápido desborda la memoria del consumidor lento. Los actores y las colas de mensajes acotan la concurrencia por diseño.

### Map/reduce, RPC y aceleradores

- **Map/reduce:** el modelo divide el problema en dos fases. *Map* procesa cada elemento y emite pares clave-valor; *Reduce* agrupa por clave y combina los valores. El sistema se encarga de particionar, ordenar, distribuir y tolerar fallos de tareas. Ejemplos: contar palabras por documento, calcular promedios por categoría, construir índices invertidos. No todo problema encaja: los algoritmos iterativos (aprendizaje automático, grafos) se benefician de otros modelos (BSP, grafos, memoria compartida distribuida). [Computación distribuida y nube](computacion-distribuida-y-nube.html) describe su implementación y límites.
- **RPC (*Remote Procedure Call*):** permite invocar una función en otra máquina como si fuera local. gRPC y JSON-RPC usan HTTP/2 o conexiones propias y serializan con Protocol Buffers o JSON. Detrás de la apariencia local hay latencia, fallos parciales, duplicados y versiones de interfaz: un RPC puede fallar después de ejecutarse en el servidor sin que el cliente reciba la respuesta. Por eso los contratos llevan ID de solicitud, timeouts, reintentos idempotentes y compatibilidad hacia atrás.
- **GPU, SIMD y clústeres:** SIMD y las GPU aplican la misma operación a muchos datos en paralelo (procesamiento de imágenes, álgebra lineal, entrenamiento de modelos); un clúster combina nodos completos comunicados por red con MPI, almacenamiento compartido o colas de trabajo. La nube ofrece clústeres y aceleradores bajo demanda, con el costo de transferir datos y de coordinarlos. Elegir el acelerador depende de la regularidad del paralelismo, la memoria disponible y la latencia de comunicación.

### Evaluación formal: seguridad y progreso

Además del speedup, en sistemas concurrentes se razona sobre dos propiedades:

- **Seguridad (*safety*):** «nunca ocurre algo malo». Ejemplos: nunca hay dos hilos a la vez en la sección crítica; el saldo nunca queda negativo; nunca se lee una versión parcialmente escrita. Las invariantes y los candados se diseñan para garantizarla.
- **Progreso (*liveness*):** «tarde o temprano ocurre algo bueno». Ejemplos: toda petición eventualmente recibe respuesta; un hilo que espera el candado finalmente lo obtiene (sin inanición); el sistema no se queda bloqueado. Los interbloqueos violan el progreso; los bloqueos con justicia (*fairness*) evitan que un hilo espere para siempre.

Un sistema puede cumplir una y violar la otra: un programa que no entra nunca a la sección crítica es seguro pero no progresa; uno que entra siempre sin candado es progreso pero inseguro. **Lógica temporal** (LTL, CTL) formaliza estas propiedades con operadores como `G` (siempre), `F` (algún día) y `X` (siguiente) para verificar diseños; los system builders desarrollan además un **método de diseño** explícito (requisitos, invariantes, modelo de fallos, elección de mecanismos, verificación y medición) que luego conecta con [Fiabilidad y tolerancia a fallos](fiabilidad-y-tolerancia-a-fallos.html).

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
