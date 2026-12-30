---
titulo: "Fiabilidad y tolerancia a fallos: cuando algo va a fallar"
slug: fiabilidad-y-tolerancia-a-fallos
tipo: disciplina
disciplina: Informática
tema: Fallos, disponibilidad, redundancia, detección de errores, RAID, replicación y respaldos
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-29
resumen: Qué diferencia hay entre fallo, error y defecto, cómo se miden la fiabilidad y la disponibilidad, qué técnicas de redundancia y detección de errores existen, y por qué RAID, réplica y respaldo no son lo mismo.
prerrequisitos:
  - Haber leído Memoria virtual y sistemas de archivos
  - Conocer la idea de bit y de paridad o estar dispuesto a aprenderla
fundamentos:
  - Un sistema fiable sigue funcionando o falla de forma predecible
  - La disponibilidad se mide con el tiempo operativo y depende del MTBF y del MTTR
  - La redundancia y la detección de errores reducen el impacto de fallos individuales
  - RAID no sustituye a los respaldos, y las réplicas no sustituyen a las copias de seguridad
  - Toda recuperación debe probarse; un respaldo no probado es una suposición
relaciones:
  - relacionado_con:memoria-virtual-y-sistemas-de-archivos
  - relacionado_con:sistemas-operativos-procesos
  - relacionado_con:concurrencia-y-paralelismo
  - relacionado_con:seguridad-en-sistemas
  - relacionado_con:entrada-salida-y-buses
  - relacionado_con:computacion-sostenible
  - parte_de:informatica-mapa
fuentes:
  - Google — «Site Reliability Engineering» (libro completo en línea) — https://sre.google/sre-book/table-of-contents/
  - CISA — «Cybersecurity Best Practices» — https://www.cisa.gov/topics/cybersecurity-best-practices
  - NIST — «Computer Security Resource Center» — https://csrc.nist.gov/
  - Matthews, Newhall y Webb — «Dive into Systems» — https://diveintosystems.org/book/
limites:
  - No es un manual de ingeniería de confiabilidad ni de administración de sistemas de almacenamiento.
  - No cubre protocolos de consenso ni replicación distribuida con detalle matemático.
  - Las fórmulas de disponibilidad se presentan de forma simplificada.
  - No sustituye un plan de continuidad ni una auditoría de riesgos de una organización.
---

## Fallo, error y defecto

Tres palabras que suelen usarse como sinónimos no lo son. Un **defecto** es una imperfección en el diseño o el código; un **error** es un estado incorrecto que aparece durante la ejecución; un **fallo** es el evento observable en que el sistema deja de cumplir su función. Un defecto puede no manifestarse nunca, un error puede detectarse y corregirse antes de que nadie lo note, y un fallo es lo que ve el usuario.

La **fiabilidad** es la probabilidad de que un sistema funcione correctamente durante un periodo bajo condiciones definidas. La **disponibilidad** es la fracción del tiempo que el servicio está operativo. Un sistema puede ser muy disponible pero poco fiable (se reinicia siempre a tiempo) o muy fiable pero con mantenimientos largos que bajan la disponibilidad.

Las métricas clásicas son **MTBF** (tiempo medio entre fallos), **MTTF** (tiempo medio hasta el primer fallo) y **MTTR** (tiempo medio de reparación). La disponibilidad aproximada es MTBF / (MTBF + MTTR). Los «nueves» de disponibilidad (99 %, 99.9 %, 99.99 %) se traducen en minutos de caída al mes o al año; cada nueve adicional cuesta más.

## Modos de fallo y redundancia

Un fallo **fail-stop** detiene el sistema y es fácil de detectar; un fallo **bizantino** produce respuestas incorrectas que parecen válidas y es mucho más difícil de manejar. Un fallo por **partición** divide una red en grupos que no se comunican; cada grupo debe decidir si sigue atendiendo o se detiene para no contradecirse.

La **redundancia** añade componentes que solo son necesarios cuando algo falla:

- **Redundancia activa:** dos componentes trabajan a la vez; si uno falla, el otro continúa.
- **Redundancia pasiva:** un componente de reserva espera y se activa al detectar el fallo.
- **TMR (triple redundancia modular):** tres unidades calculan y una votación decide el resultado; tolera un fallo bizantino con supuestos.
- **Degradación graciosa:** el sistema reduce funciones en vez de caerse por completo.

La redundancia no elimina la causa raíz ni protege contra errores de software compartidos: tres servidores con el mismo bug pueden fallar juntos.

## Detectar y corregir errores

La **paridad** añade un bit para detectar un número impar de errores en un bloque. Un **checksum** como CRC detecta alteraciones en paquetes o archivos. Los códigos **ECC** de memoria corrigen errores de un bit y detectan dos, y son comunes en servidores. El código de **Hamming** ilustra la idea de añadir bits redundantes para localizar y corregir.

En almacenamiento, los sistemas **RAID** combinan discos:

| Nivel | Cómo organiza | Tolera | Advertencia |
|---|---|---|---|
| RAID 0 | Reparte datos | Ningún fallo de disco | Más rápido, más frágil |
| RAID 1 | Espeja | Un disco | Menos capacidad útil |
| RAID 5 | Paridad distribuida | Un disco | Reconstrucción lenta y riesgo |
| RAID 6 | Doble paridad | Dos discos | Más costo de escritura |
| RAID 10 | Espejo + reparto | Un disco por espejo | Mayor costo |

RAID protege de fallos de disco, pero no de borrados accidentales, ransomware, errores lógicos ni desastres del sitio. **RAID no es un respaldo.**

## Replicación, respaldos y recuperación

La **replicación** mantiene copias consistentes de datos en varios nodos. Puede ser síncrona (se confirma cuando todas las réplicas escriben) o asíncrona (más rápida, con posible retraso). En sistemas distribuidos se usa consenso (Raft, Paxos) para que las réplicas acuerden el orden de las operaciones. Aun así, si un borrado lógico se replica, desaparece en todas partes.

Un **respaldo** es una copia independiente para recuperarte de errores y desastres. La regla **3-2-1** recomienda tres copias, en dos medios distintos, con una fuera del sitio. Tan importante como copiar es **probar la restauración**: un respaldo que nunca se restauró puede estar corrupto o incompleto. También conviene definir cuánto dato puedes perder (RPO) y cuánto tiempo puedes tardar en volver (RTO).

La **recuperación** incluye detección, aislamiento, restauración, verificación y análisis posterior (*postmortem*). La práctica de **chaos engineering** introduce fallos controlados para comprobar que la resiliencia funciona antes de que ocurra un incidente real.

## Cómo se conecta con otras fichas

[Seguridad en sistemas](seguridad-en-sistemas.html) trata amenazas intencionales; esta ficha añade fallos accidentales y disponibilidad. [Concurrencia y paralelismo](concurrencia-y-paralelismo.html) explica las condiciones de carrera que también pueden corromper datos. La [Memoria virtual y sistemas de archivos](memoria-virtual-y-sistemas-de-archivos.html) describe dónde se guardan los datos y por qué un disco no es infinitamente confiable.

## Lo que esta ficha no resuelve

- No enseña a administrar un sistema RAID real ni a configurar una nube o un clúster.
- No cubre análisis de causa raíz ni metodologías de gestión de incidentes con detalle.
- No demuestra códigos de corrección de errores ni protocolos de consenso.
- No es un plan de recuperación para una organización concreta.

## Preguntas para seguir explorando

- ¿Por qué un RAID 1 no te salva de un borrado accidental?
- Si tu respaldo vive en el mismo disco que tus datos, ¿de qué fallos te protege y de cuáles no?
- ¿Qué significa que un servicio tenga «tres nueves» de disponibilidad y cuánto puede caer al mes?
- ¿Por qué un error bizantino es más peligroso que un fallo que apaga el sistema?
