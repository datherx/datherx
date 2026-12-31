---
titulo: "Computación distribuida y nube: RPC, consistencia, MapReduce, contenedores y borde"
slug: computacion-distribuida-y-nube
tipo: disciplina
disciplina: Informática
tema: Sistemas distribuidos, modelos de consistencia, almacenes de datos, MapReduce, nube, contenedores, edge/fog y P2P
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-30
resumen: Qué cambia cuando un programa corre en varias máquinas que fallan y se comunican por red, cómo se modelan fallos y consistencia con CAP, qué son RPC y almacenes distribuidos, cómo MapReduce procesa datos en paralelo, y cómo se organizan la nube, los contenedores, el borde y las redes P2P.
prerrequisitos:
  - Haber leído Redes TCP/IP, Programación paralela y Sistemas operativos: procesos
  - Saber qué es un socket, un proceso y un hilo
fundamentos:
  - Un sistema distribuido coordina varios nodos por red; la latencia, las particiones y los fallos parciales son normales
  - CAP y PACELC resumen compromisos entre consistencia, disponibilidad y latencia ante particiones
  - RPC y gRPC hacen que una llamada remota parezca local, pero los fallos y la serialización siguen presentes
  - Los almacenes distribuidos replican y particionan datos; la consistencia varía de linealizable a eventual
  - La nube ofrece recursos virtualizados y elásticos; edge y fog acercan cómputo a la fuente de datos
relaciones:
  - prerrequisito:redes-tcp-ip
  - prerrequisito:programacion-paralela
  - prerrequisito:sistemas-operativos-procesos
  - relacionado_con:concurrencia-y-paralelismo
  - relacionado_con:fiabilidad-y-tolerancia-a-fallos
  - relacionado_con:bases-de-datos-relacionales
  - relacionado_con:seguridad-en-sistemas
  - relacionado_con:sistemas-moviles-embebidos-y-robotica
  - relacionado_con:proyecto-nivel-3
  - relacionado_con:practica-red-local
  - parte_de:informatica-mapa
fuentes:
  - MIT OpenCourseWare — «6.824 Distributed Computer Systems Engineering» — https://ocw.mit.edu/courses/6-824-distributed-computer-systems-engineering-spring-2006/
  - Cloudflare Learning Center — «What is the cloud?» — https://www.cloudflare.com/learning/cloud/what-is-the-cloud/
  - AWS — «What is cloud computing?» — https://aws.amazon.com/what-is-cloud-computing/
  - Google Research — «MapReduce: Simplified Data Processing on Large Clusters» — https://research.google/pubs/mapreduce-simplified-data-processing-on-large-clusters/
  - gRPC — «Introduction to gRPC» — https://grpc.io/docs/what-is-grpc/introduction/
  - Kubernetes — «Overview» — https://kubernetes.io/docs/concepts/overview/
  - Kleppmann, «Designing Data-Intensive Applications» (referencia bibliográfica, sin enlace)
limites:
  - Es una panorámica conceptual; no implementa un sistema distribuido completo ni demuestra consenso (Raft/Paxos) con rigor formal.
  - No enseña las interfaces de un proveedor de nube concreto ni costos reales; los ejemplos de configuración son mínimos.
  - No cubre temas avanzados como transacciones distribuidas en profundidad, CRDT, service mesh ni edge computing de operadores móviles.
  - La práctica propuesta es de laboratorio local; no reemplaza desplegar y operar un clúster real.
---

## Qué cambia cuando hay varias máquinas

Un programa en una sola computadora asume que la memoria es compartida, que las llamadas terminan y que si el proceso muere todo muere junto. En un **sistema distribuido** varias máquinas coordinan trabajo mediante una red, y esas suposiciones se rompen:

- **Fallos parciales:** un nodo se cae mientras otro sigue funcionando; el cliente no sabe si su petición se procesó antes de la caída.
- **Latencia no despreciable:** una llamada de red tarda milisegundos o segundos, frente a nanosegundos de la memoria local.
- **Particiones:** la red se corta entre grupos de nodos y cada lado debe decidir cómo seguir.
- **Sin reloj global confiable:** los relojes se desfasan; ordenar eventos requiere relojes lógicos o sincronización con límites.
- **Heterogeneidad:** nodos con distintos sistemas operativos, arquitecturas (x86_64, ARM), GPUs y versiones de software.

Estas características aparecen en bases de datos replicadas, servicios web, sistemas de mensajería, almacenamiento en la nube, CDN y sistemas P2P. [Programación paralela](programacion-paralela.html) trató el paralelismo dentro de una máquina; [Concurrencia y paralelismo](concurrencia-y-paralelismo.html) explicó candados e interbloqueos; esta ficha añade la coordinación entre máquinas.

## Modelos de fallo y comunicación

Los fallos se clasifican según lo que el sistema no puede distinguir:

- **Parada o crash:** un nodo deja de responder. Es el modelo más común para diseñar consenso.
- **Omisión:** se pierden o retrasan mensajes.
- **Byzantino:** un nodo malicioso o defectuoso envía mensajes contradictorios; se estudia en blockchain y en sistemas tolerantes a intrusiones.
- **Partición de red:** dos conjuntos de nodos no pueden comunicarse temporalmente.

La comunicación entre procesos usa **sockets** (TCP/UDP), **paso de mensajes** con colas o brokers, o **RPC** (*Remote Procedure Call*), que envuelve la petición en un mensaje, la envía por la red y devuelve el resultado como si fuera una llamada local. **gRPC** usa HTTP/2 y Protocol Buffers para definir contratos y serializar de forma eficiente; **REST** sobre HTTP es otra interfaz muy común. La serialización (JSON, Protobuf, AVRO) tiene costo y debe versionarse: un cliente viejo puede enviar campos que el servidor nuevo no entiende.

Cuidados del RPC: las llamadas **pueden fallar a medias** (timeout sin saber si se ejecutó), los reintentos pueden duplicar una operación si no es idempotente, y una cadena de llamadas sincronas acumula latencia. Los **reintentos con retroceso exponencial** y *jitter* evitan tormentas de peticiones cuando un servicio se recupera; la idempotencia y los identificadores de petición permiten reintentar con seguridad.

## Consistencia, replicación y CAP

**Replicación:** mantener copias de los datos en varios nodos para tolerar fallos y acercar lecturas. Puede ser **primario-respaldo** (un líder acepta escrituras y propaga) o **multi-líder**. En un sistema con quórum, una escritura espera `W` confirmaciones y una lectura consulta `R` réplicas; si `R + W > N` (número de réplicas), lectura y escritura al menos se solapan.

**Teorema CAP (Brewer, formalizado por Gilbert y Lynch):** ante una **partición de red**, un sistema distribuido no puede garantizar a la vez **consistencia** (toda lectura ve la última escritura, en el sentido de linealizabilidad) y **disponibilidad** (toda petición a un nodo sano recibe respuesta). Debe elegir. Si no hay partición, se habla de **PACELC**: además de C frente a A ante partición (P), hay compromiso entre latencia (L) y consistencia (C). Ejemplos: una base bancaria prefiere consistencia y rechaza operaciones durante una partición; una red social prefiere disponibilidad y muestra datos que pueden estar desactualizados.

**Modelos de consistencia**, de más fuerte a más débil:

| Modelo | Garantía intuitiva |
|---|---|
| Linealizable | Cada operación parece ocurrir en un instante entre su inicio y su fin, en un orden global |
| Secuencial | Todos ven el mismo orden de operaciones, no necesariamente en tiempo real |
| Causal | Operaciones relacionadas causalmente se ven en orden; las concurrentes pueden diferir |
| De lectura monotónica | Una vez que veo un valor, no veo uno más viejo |
| Eventual | Si dejan de haber escrituras, todas las réplicas acaban convergiendo |

El **consenso** (Raft, Paxos) permite que un conjunto de nodos acuerde un valor pese a fallos de crash, eligiendo un líder y replicando un registro. Es la base de sistemas como etcd o ZooKeeper. No entraremos en su demostración, pero la intuición clave es que tolera `f` fallos con `2f + 1` nodos y requiere quórum.

## Almacenes de datos y MapReduce

Las bases **relacionales distribuidas** ofrecen SQL y transacciones ACID con replicación; sistemas NoSQL suelen relajar el esquema o la consistencia para escalar horizontalmente:

- **Clave-valor:** diccionario distribuido (Redis, DynamoDB, Etcd). Simple, rápido, ideal para caché y sesiones.
- **Documental:** documentos JSON con consultas por campo (MongoDB, CouchDB).
- **Columnar:** filas dispersas por familia de columnas (Cassandra, HBase); buen rendimiento en escritura masiva.
- **Grafos:** nodos y aristas para redes sociales o recomendaciones (Neo4j).
- **Objetos:** blobs inmutables con URL (S3 y compatibles); base de lagos de datos y respaldos.

**Particionado (sharding)** reparte datos por clave (hash) o por rango; el **rebalanceo** mueve particiones cuando se añaden nodos. La elección de la clave afecta el rendimiento y los puntos calientes: si todos los usuarios van a la misma partición, no hay paralelismo.

**MapReduce** es un modelo de procesamiento por lotes en paralelo: *map* transforma cada registro en pares clave-valor; *shuffle* agrupa por clave; *reduce* agrega los valores de cada clave. Contar palabras en un corpus grande es su ejemplo canónico: cada archivo se mapea a `(palabra, 1)` y el reductor suma. Su valor es que oculta distribución, reintentos y fallos de nodos; su límite es la latencia para trabajos iterativos (machine learning) y el exceso de disco. Apache Spark generaliza el modelo con datos en memoria y DAG de etapas. **Hadoop** y **Spark** son las implementaciones históricas más conocidas.

## Nube, contenedores y orquestación

**Computación en la nube** alquila recursos computacionales bajo demanda y se paga por uso. Modelos de servicio:

- **IaaS:** máquinas virtuales, discos y redes (AWS EC2, Google Compute Engine, Azure Virtual Machines).
- **PaaS:** plataforma administrada para desplegar apps (App Engine, Heroku).
- **FaaS / serverless:** funciones que se ejecutan por evento sin gestionar servidores (AWS Lambda, Cloud Functions).
- **SaaS:** aplicaciones completas por suscripción (correo, suites de oficina).

La nube se organiza en **regiones** (ubicaciones geográficas) y **zonas de disponibilidad** (centros de datos aislados dentro de una región). **Elasticidad** permite escalar hacia arriba y abajo automáticamente; **virtualización** con hipervisores aísla máquinas en un mismo servidor físico, y los **contenedores** (Docker, OCI) empaquetan aplicación y dependencias usando aislamiento del kernel. **Kubernetes** orquesta contenedores: declara el estado deseado (número de réplicas, servicios, volúmenes), y el controlador lo reconcilia. **Infraestructura como código** (Terraform, Ansible) describe y versiona la infraestructura.

Riesgos: dependencia de proveedor (*vendor lock-in*), costo impredecible si no se vigila, configuración expuesta por error (buckets públicos, puertos abiertos), falta de presupuesto de salida de datos y responsabilidad compartida: el proveedor asegura la infraestructura, el cliente los datos, accesos y aplicaciones.

## Borde, niebla y P2P

**Edge computing** (y su antecesor *fog*): procesar cerca de donde se generan los datos (sensores, teléfonos, routers, CDN) para reducir latencia y tráfico. Un coche que frena necesita decidir en milisegundos; mandar el video a un centro de datos lejano no basta. Las **CDN** (redes de distribución de contenido) cachean contenido en puntos de presencia cercanos al usuario. Edge añade restricciones de seguridad física, actualizaciones remotas y cómputo limitado, y conecta con [Sistemas móviles, embebidos y robótica](sistemas-moviles-embebidos-y-robotica.html).

**Redes P2P (peer-to-peer):** nodos iguales comparten recursos sin servidor central. **BitTorrent** divide archivos en piezas y las intercambia entre pares; las **DHT** (tablas hash distribuidas, como Kademlia) asignan claves a nodos para localizar datos sin coordinador. Las blockchains son redes P2P con consenso bizantino y registros replicados. Ventajas: escalabilidad y resistencia a censura; retos: descubrimiento, incentivos, seguridad, anonimato y legalidad del contenido.

## Diversidad de demandas

Una aplicación distribuida no tiene un único requisito: pregúntate qué necesita cada operación.

| Demanda | Ejemplo | Qué privilegia |
|---|---|---|
| Latencia baja | Videojuego en línea, trading | Cómputo cerca, consistencia fuerte o regional |
| Ancho de banda alto | Video 4K, respaldos | CDN, compresión, procesamiento por lotes |
| Tolerancia a pérdida | Streaming en vivo | UDP/QUIC, buffers, reintentos selectivos |
| Consistencia fuerte | Pagos, inventario | Transacciones, quórum, líder |
| Disponibilidad alta | Red social, catálogo | Réplicas, consistencia eventual |

Un mismo sistema puede combinar estrategias: caché en el borde para lecturas, base transaccional para pagos y procesamiento por lotes para analítica.

## Cómo comprobar lo aprendido

1. Explica con un ejemplo de tienda en línea qué significa que una red sufrió una partición y el sistema eligió disponibilidad. Respuesta esperada: dos réplicas aceptan compras o cambios de inventario y luego hay que reconciliar; una puede mostrar stock desactualizado.
2. ¿Por qué una llamada RPC que devuelve timeout no garantiza que la operación no se haya hecho? Respuesta esperada: la petición pudo llegar y ejecutarse antes de que se perdiera la respuesta; hay que consultar estado o usar idempotencia.
3. Diseña la clave de particionado de una tabla de pedidos para que las consultas por usuario se dirijan a una sola partición. Respuesta esperada: particionar por `usuario_id`; el detalle de pedidos de un usuario queda en una partición.
4. Escribe el *map* y *reduce* para contar cuántas veces aparece cada palabra en un archivo. Respuesta esperada: mapa emite `(palabra, 1)` por cada aparición; el reductor suma los unos.
5. ¿Qué diferencia hay entre una máquina virtual y un contenedor? Respuesta esperada: la VM ejecuta un kernel completo virtualizado; el contenedor comparte el kernel del anfitrión y aísla procesos, sistema de archivos y red con namespaces/cgroups.
6. Menciona una ventaja y un riesgo de ejecutar una app en la nube. Respuesta esperada: ventaja: escalar bajo demanda y pagar por uso; riesgo: dependencia del proveedor o configuración insegura expuesta a internet.
7. ¿Por qué un vehículo autónomo puede necesitar cómputo en el borde y no solo en la nube? Respuesta esperada: la latencia de la red y la necesidad de reaccionar en milisegundos aunque se pierda la conexión.

## Lo que esta ficha no resuelve

- No implementa un servicio distribuido real ni explica paso a paso Raft/Paxos con demostraciones.
- No detalla un proveedor de nube ni costos; los ejemplos son conceptuales.
- No cubre bases de datos NewSQL, transacciones distribuidas con 2PC, CRDT ni service mesh.
- No profundiza en seguridad de contenedores, Kubernetes hardening ni cumplimiento normativo.

## Preguntas para seguir explorando

- ¿Qué pasaría si tu servicio de pagos usara consistencia eventual?
- ¿Cómo decidirías entre una base relacional replicada y una base clave-valor para un carrito de compras?
- ¿Qué ventajas y problemas éticos tienen las redes P2P para compartir contenido?
- ¿Cómo afecta la ubicación de un centro de datos a la latencia de un usuario en tu país?
- ¿Qué estrategia de reintentos usarías para un servicio que se cae con frecuencia?
