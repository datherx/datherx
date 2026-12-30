---
titulo: "Entrada/salida, buses e interrupciones: cómo habla la computadora con el mundo"
slug: entrada-salida-y-buses
tipo: disciplina
disciplina: Informática
tema: E/S programada, interrupciones, DMA, buses y almacenamiento externo
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-29
resumen: Cómo un procesador intercambia datos con teclados, discos, tarjetas de red y pantallas, qué son los buses, por qué las interrupciones y el DMA liberan al procesador, y cómo se organizan los dispositivos de almacenamiento.
prerrequisitos:
  - Haber leído Arquitectura de computadoras
  - Conocer la idea de memoria principal y registros
fundamentos:
  - La E/S conecta el procesador y la memoria con dispositivos externos
  - El sondeo desperdicia ciclos; las interrupciones avisan cuando hay trabajo útil
  - El DMA mueve bloques de datos sin que la CPU esté pendiente de cada byte
  - Un bus es un conjunto de líneas con protocolo, anchura y frecuencia que determinan su rendimiento
  - El almacenamiento externo es mucho más lento que la memoria y se organiza por bloques
relaciones:
  - prerrequisito:arquitectura-de-computadoras
  - relacionado_con:sistemas-operativos-procesos
  - relacionado_con:memoria-virtual-y-sistemas-de-archivos
  - relacionado_con:arranque-de-un-sistema
  - relacionado_con:fiabilidad-y-tolerancia-a-fallos
  - parte_de:informatica-mapa
fuentes:
  - Matthews, Newhall y Webb — «Dive into Systems» — https://diveintosystems.org/book/
  - MIT OpenCourseWare — «6.004 Computation Structures» — https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/
  - NIST — «Special Publication 800-209: Security Guidelines for Storage Infrastructure» — https://csrc.nist.gov/pubs/sp/800/209/final
  - ACM, IEEE-CS y AAAI — «CS2023: Knowledge Areas» — https://csed.acm.org/knowledge-areas/
limites:
  - Presenta conceptos generales de arquitectura; no cubre protocolos eléctricos, temporización ni diseño de controladores.
  - No desarrolla PCI Express, USB, SATA o NVMe a nivel de especificación.
  - No entra en programación de controladores ni en sistemas embebidos concretos.
  - Las cifras de latencia y velocidad son órdenes de magnitud que cambian con la tecnología.
---

## El problema de la entrada/salida

Un procesador solo entiende registros y memoria. El teclado, el ratón, la pantalla, el disco, la tarjeta de red y un sensor externo hablan otros lenguajes y tiempos. La **entrada/salida (E/S)** es el conjunto de mecanismos que conectan el mundo exterior con la CPU y la memoria. Entenderla explica por qué abrir un archivo parece lento, por qué el sistema sigue respondiendo mientras descarga, y por qué un disco lleno o un cable flojo pueden tumbar un servidor.

## Sondeo, interrupciones y DMA

En la **E/S programada** (o *polling*), el procesador pregunta una y otra vez al dispositivo si tiene un dato listo. Es simple, pero desperdicia ciclos: mientras espera, no hace otra cosa.

Con **interrupciones**, el dispositivo avisa a la CPU cuando necesita atención. La CPU suspende brevemente lo que estaba haciendo, guarda su estado, ejecuta una **rutina de servicio de interrupción** y vuelve. Las interrupciones **vectorizadas** usan una tabla de vectores para saltar rápido a la rutina correcta. Las interrupciones tienen prioridad y se pueden enmascarar; un mal control de interrupciones produce latencia o pérdida de eventos.

El **acceso directo a memoria (DMA)** permite que un controlador mueva bloques entre un dispositivo y la memoria principal sin que la CPU copie cada byte. La CPU programa la transferencia, sigue trabajando y recibe una interrupción al terminar. Así funcionan las tarjetas de red modernas, los discos y los controladores de pantalla.

| Mecanismo | Quién mueve los datos | Costo para la CPU | Uso típico |
|---|---|---|---|
| Sondeo | La CPU pregunta y copia | Alto, espera activa | Dispositivos muy simples o cortos |
| Interrupción | CPU atiende el aviso | Medio, entra y sale | Teclado, temporizador, eventos |
| DMA | Controlador del dispositivo | Bajo, solo programa y aviso | Discos, red, gráficos, audio |

## Buses: el camino compartido

Un **bus** es un conjunto de líneas que transportan datos, direcciones y señales de control entre componentes. Se describe por su **anchura** (bits por transferencia), su **frecuencia** y su **protocolo** (cómo se pide el turno, se confirma la transmisión y se reportan errores). Hay buses internos del chip y buses de expansión como PCI Express.

El ancho de banda teórico es, a grandes rasgos, anchura × frecuencia × transferencias por ciclo, pero el rendimiento real depende de la latencia, del arbitraje y del patrón de acceso. Cuando varios dispositivos comparten un bus, hace falta un **árbitro** que decide quién transmite y evita que dos hablen a la vez. Los cuellos de botella en el bus explican por qué una máquina con buen procesador puede ir lenta al mover archivos pequeños.

## Dispositivos de almacenamiento externo

El almacenamiento externo guarda datos de forma persistente. Los discos duros (HDD) tienen platos y cabezales con costo de búsqueda y latencia de rotación; las unidades de estado sólido (SSD) usan memoria flash y no tienen partes móviles, pero tienen desgaste por bloques y patrones de escritura que importan. NVMe es un protocolo y conector diseñado para aprovechar la velocidad de los SSD por el bus PCI Express.

Los dispositivos se leen y escriben en **bloques** (por ejemplo, sectores de 512 o 4096 bytes), no en bytes aislados. El sistema operativo y el sistema de archivos gestionan cachés, ordenan solicitudes y mantienen la coherencia. Por eso «borrar archivos» o «actualizar un archivo» implica cambios en varios niveles: memoria caché, sistema de archivos, controlador y medio físico. La fiabilidad de esos medios se trata en [Fiabilidad y tolerancia a fallos](fiabilidad-y-tolerancia-a-fallos.html).

## Cómo se conecta con el sistema operativo

El sistema operativo expone la E/S mediante llamadas al sistema y controladores. También evita que un programa acceda directamente a cualquier dispositivo: usa memoria mapeada con permisos, interrupciones controladas y colas de E/S. Un programa que lee un archivo en Python está pasando por varias capas: biblioteca estándar, llamada al sistema, sistema de archivos, cola de bloque, controlador y dispositivo.

En [Memoria virtual y sistemas de archivos](memoria-virtual-y-sistemas-de-archivos.html) se explica cómo se organizan los archivos; en [Arranque de un sistema](arranque-de-un-sistema.html) se ve cómo la BIOS/UEFI inicializa los dispositivos mínimos antes de cargar el núcleo. Todo eso depende de la misma maquinaria de E/S.

## Lo que esta ficha no resuelve

- No enseña a programar controladores ni a configurar interrupciones a nivel de registros.
- No detalla protocolos como PCI Express, USB, SATA o NVMe ni sus capas eléctricas.
- No cubre E/S asíncrona, selectores ni colas de red a nivel de sistemas operativos modernos.
- No analiza el rendimiento de un dispositivo concreto ni recomienda comprar hardware.

## Preguntas para seguir explorando

- ¿Por qué un dispositivo que usa DMA libera más a la CPU que uno que solo interrumpe?
- Si un bus tiene 64 bits de datos a 1 GHz, ¿cuál es su ancho de banda máximo ideal y por qué el real suele ser menor?
- ¿Qué ventaja y qué desventaja tiene un SSD frente a un HDD para una base de datos?
- ¿Qué ocurre en tu computadora, paso a paso, cuando presionas una tecla?
