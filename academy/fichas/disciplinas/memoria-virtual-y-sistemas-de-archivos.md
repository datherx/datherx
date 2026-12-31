---
titulo: "Memoria virtual y sistemas de archivos: páginas, inodos, permisos y montaje"
slug: memoria-virtual-y-sistemas-de-archivos
tipo: disciplina
disciplina: Informática
tema: Paginación, inodos, permisos y montaje de sistemas de archivos
nivel: profundo
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo cada proceso ve un espacio de direcciones propio mediante páginas y memoria virtual, cómo un sistema de archivos organiza nombres, inodos y bloques, y cómo los permisos y el montaje controlan el acceso a los datos.
prerrequisitos:
  - Entender procesos y llamadas al sistema
  - Saber qué es una dirección de memoria y un puntero
  - Usar rutas, archivos y comandos básicos de terminal
fundamentos:
  - La memoria virtual da a cada proceso direcciones propias que se traducen a marcos de memoria física
  - Las páginas se cargan bajo demanda; un fallo de página puede traer datos del almacenamiento o de swap
  - Un sistema de archivos relaciona directorios con inodos que describen datos y metadatos
  - Los permisos rwx y la máscara umask controlan lectura, escritura y recorrido de directorios
  - Montar un sistema de archivos es conectarlo en un punto de un único árbol de directorios
relaciones:
  - prerrequisito:sistemas-operativos-procesos
  - prerrequisito:representacion-de-datos
  - prerrequisito:terminal-y-archivos
  - parte_de:informatica-mapa
  - relacionado_con:seguridad-en-sistemas
  - relacionado_con:arranque-de-un-sistema
  - relacionado_con:proyecto-nivel-3
  - relacionado_con:fiabilidad-y-tolerancia-a-fallos
  - relacionado_con:computacion-distribuida-y-nube

fuentes:
  - Remzi Arpaci-Dusseau y Andrea Arpaci-Dusseau — OSTEP, «The Abstraction: Address Spaces» — https://pages.cs.wisc.edu/~remzi/OSTEP/vm-intro.pdf
  - Remzi Arpaci-Dusseau y Andrea Arpaci-Dusseau — OSTEP, «Files and Directories» — https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf
  - Dive into Systems — «The Operating System» (memoria virtual y archivos) — https://diveintosystems.org/book/C13-OS/index.html
  - Dive into Systems — «Virtual Memory» — https://diveintosystems.org/book/C13-OS/vm.html
  - Dive into Systems — «File Systems» — https://diveintosystems.org/book/C13-OS/filesys.html
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Systems Fundamentals — https://csed.acm.org/knowledge-area-subcommittees/systems-fundamentals
  - Linux Kernel Documentation — «ext4 Data Structures and Algorithms» — https://www.kernel.org/doc/html/latest/filesystems/ext4/index.html
  - Linux man-pages — inode(7) — https://man7.org/linux/man-pages/man7/inode.7.html
  - Linux man-pages — chmod(1) — https://man7.org/linux/man-pages/man1/chmod.1.html
  - Linux man-pages — fstab(5) — https://man7.org/linux/man-pages/man5/fstab.5.html
limites:
  - El montaje con imagen loop se practica solo en una VM o contenedor desechable; no montes imágenes ni cambies montajes en el sistema anfitrión.
  - Se describe ext4 como ejemplo concreto; otros sistemas de archivos (FAT, NTFS, Btrfs, XFS) tienen estructuras distintas.
  - No se cubren RAID, cifrado de disco completo ni depuración de sistemas de archivos dañados; RAID y replicación se amplían en Fiabilidad y tolerancia a fallos.
  - La traducción de direcciones se explica de forma conceptual; no se implementa un simulador de tablas de páginas ni se estudian TLB avanzados.
---

## Objetivo de aprendizaje

Al terminar podrás explicar cómo un proceso usa direcciones virtuales que el hardware traduce a memoria física, por qué existen los fallos de página, cómo se relacionan nombres de archivo, inodos y bloques, cómo se calculan permisos con `chmod` y `umask`, y cómo montar y desmontar un sistema de archivos dentro de una VM.

## Memoria virtual

Un proceso no debería poder leer ni escribir la memoria de otro, y tampoco debería necesitar saber cuánta RAM libre hay para arrancar. La **memoria virtual** resuelve ambos problemas: cada proceso ve un espacio de direcciones propio, continuo para él, dividido en **páginas** de tamaño fijo (en Linux x86-64 suelen ser de 4 KiB; consulta `getconf PAGESIZE`).

La memoria física también se divide en **marcos** del mismo tamaño. La CPU incluye una unidad de gestión de memoria (MMU) que traduce cada dirección virtual a una dirección física consultando la **tabla de páginas** del proceso. Si la página no está presente en memoria, se produce un **fallo de página** y el sistema operativo decide si la carga desde disco, la obtiene de **swap** o detiene el proceso por acceso inválido.

Beneficios principales:

- **Aislamiento:** un proceso no puede acceder a direcciones de otro sin permiso del núcleo.
- **Protección:** cada página tiene permisos (lectura, escritura, ejecución); el hardware comprueba esos bits en cada acceso.
- **Facilidad de programación:** el proceso usa direcciones propias sin conocer la ubicación física.
- **Uso eficiente de RAM:** las páginas se cargan bajo demanda y se pueden compartir páginas de solo lectura, como bibliotecas o código.

Puedes ver el mapa de memoria de un proceso en Linux con:

```sh
cat /proc/self/maps | head
```

Las direcciones concretas cambian en cada ejecución, pero verás varias regiones: código, datos, pila, bibliotecas compartidas y áreas anónimas. Otra herramienta útil es `ps`:

```sh
ps -o pid,vsz,rss,comm -p $$
```

`VSZ` es el tamaño de memoria virtual reservada (en KiB) y `RSS` es la memoria física residente. Que `VSZ` sea grande no significa que el proceso esté ocupando esa RAM: muchas páginas pueden no haberse tocado todavía. Si un proceso reserva 500 MB y solo usa 10 MB, su RSS será cercano a 10 MB.

### Pila, montículo y mmap

Dentro del espacio de direcciones virtual hay zonas con propósitos distintos: la **pila** crece y decrece con las llamadas a funciones; el **montículo** guarda memoria dinámica reservada con `malloc`/`free`; el código y los datos globales ocupan sus propias regiones. La llamada al sistema `mmap` puede mapear archivos o memoria anónima en el espacio del proceso, y es una base de bibliotecas y cargadores dinámicos. No necesitas programar `mmap` para esta ficha, solo reconocer que la memoria de un proceso es un mapa administrado por el núcleo.

## Sistemas de archivos: nombres, inodos y bloques

Un usuario ve un árbol de directorios con nombres como `/etc/hostname` o `~/Documentos/nota.txt`. Por debajo, el sistema de archivos organiza los datos en bloques y mantiene metadatos. En ext4, la idea central es el **inodo**: una estructura que describe un archivo (tipo, permisos, propietario, tamaño, fechas, enlaces y punteros a sus bloques de datos). El nombre no es el archivo: las entradas del directorio asocian un nombre con un número de inodo.

Puedes observarlo en Linux:

```sh
stat -c '%i %F %a %h %n' archivo.txt
```

La salida tendrá el número de inodo (`%i`), el tipo, los permisos en octal, el número de enlaces (`%h`) y el nombre. Si creas un **enlace duro** con `ln archivo.txt copia.txt`, ambos nombres apuntan al mismo inodo y al borrar uno el otro sigue existiendo. Un **enlace simbólico** (`ln -s archivo.txt atajo.txt`) es un archivo distinto cuyo contenido es la ruta destino: si borras el original, el enlace queda roto.

Una consecuencia importante: si un proceso tiene un archivo abierto y otro proceso borra el nombre, los datos siguen ocupando espacio hasta que el proceso cierra el descriptor. El sistema de archivos reduce el contador de enlaces del inodo, pero no libera los bloques mientras siga abierto.

### Montaje

En UNIX todo el árbol de directorios es uno solo: no hay letras de unidad como `C:\`. Un **punto de montaje** es un directorio donde se conecta un sistema de archivos. El sistema de archivos raíz se monta en `/` al arrancar, y otros discos o particiones se montan en carpetas como `/home`, `/media` o `/mnt`. El archivo `/etc/fstab` describe montajes que se realizan al inicio; `findmnt /` o `lsblk -f` muestran el estado actual.

Para practicar sin tocar el sistema anfitrión, hazlo dentro de una VM desechable que tenga `e2fsprogs` y `sudo`. Crea una imagen pequeña, dale formato ext4 y móntala:

```sh
mkdir -p /tmp/practica-fs
cd /tmp/practica-fs
truncate -s 32M disco.img
mkfs.ext4 -q disco.img
mkdir punto
sudo mount -o loop disco.img punto
sudo chown "$USER":"$USER" punto
df -h punto
```

Copia un archivo pequeño a `punto/`, mira su inodo con `stat`, desmonta y vuelve a montar:

```sh
echo "hola sistema de archivos" > punto/nota.txt
stat -c '%i %a %n' punto/nota.txt
sync
sudo umount punto
sudo mount -o loop disco.img punto
cat punto/nota.txt
sudo umount punto
```

La salida de `stat` y `df` depende de tu VM; lo importante es que el archivo persiste en la imagen y que `umount` libera el punto de montaje. Si `umount` dice que el dispositivo está ocupado, revisa si tienes el directorio como directorio actual o algún archivo abierto dentro. Al terminar la práctica, sal de la carpeta y borra solo tus archivos temporales si ya guardaste evidencias.

## Permisos y máscara umask

Cada archivo tiene bits de permiso para tres categorías:

- **Propietario (usuario)**
- **Grupo**
- **Otros**

Y tres permisos por categoría:

| Permiso | Sobre archivo | Sobre directorio |
|---|---|---|
| `r` (4) | Leer contenido | Listar nombres |
| `w` (2) | Modificar contenido | Crear, borrar o renombrar entradas |
| `x` (1) | Ejecutar (si es ejecutable o binario) | Entrar y recorrer la ruta |

Por eso un archivo ejecutable se ve como `rwxr-xr-x` (755) y una carpeta privada como `rwx------` (700). Los bits se representan en octal: `r=4`, `w=2`, `x=1`; el primer dígito es propietario, el segundo grupo y el tercero otros.

`chmod 600 archivo` deja lectura y escritura solo al propietario; `chmod 640 archivo` añade lectura al grupo; `chmod 700 carpeta` permite que solo el propietario la recorra. Los bits especiales (`setuid`, `setgid`, `sticky`) se usan para casos concretos y tienen implicaciones de seguridad que se estudian en [Seguridad en sistemas](seguridad-en-sistemas.html).

La **máscara `umask`** indica qué bits se quitan a los archivos nuevos. Una máscara `027` quita escritura al grupo y todos los permisos a otros: los archivos nacen con modo `666 & ~027 = 640` y los directorios con `777 & ~027 = 750`. Comprueba el efecto en una carpeta temporal:

```sh
mkdir -p /tmp/practica-permisos && cd /tmp/practica-permisos
( umask 027; : > privado.txt; mkdir carpeta )
stat -c '%a %n' privado.txt carpeta
```

La salida esperada es:

```text
640 privado.txt
750 carpeta
```

Los paréntesis ejecutan la máscara en una subshell, así no cambias la `umask` de tu terminal. El propietario normalmente puede leer y escribir cualquier archivo aunque los permisos no lo permitan; el superusuario `root` puede saltarse las comprobaciones de lectura y escritura, pero necesita permiso de ejecución para ejecutar un archivo. Por eso trabajar como `root` es peligroso: un error afecta a todo el sistema.

### Diagnóstico rápido de permisos

Si un script no se ejecuta, comprueba al menos: existe el archivo, tiene bit `x`, la ruta completa tiene permisos `x` en todos los directorios y el intérprete de la primera línea (`#!/bin/sh`, `#!/usr/bin/env python3`) existe. Si un archivo no se puede abrir, mira `ls -l`, `stat` y si el sistema de archivos está montado como solo lectura.

## Sistemas de archivos modernos: journaling, volúmenes y protección

Si se corta la energía mientras se actualiza un inodo y un bloque de datos, el sistema de archivos puede quedar inconsistente. Los sistemas **con journaling** (ext3/ext4, XFS, NTFS) escriben primero en un **diario** (*journal*) la intención de los cambios y después los aplican; tras una caída, el sistema reproduce o descarta las transacciones pendientes y vuelve a un estado consistente. Los modos de journaling de ext4 (`data=journal`, `data=ordered`, `data=writeback`) difieren en qué se registra: el más seguro registra datos y metadatos, el más rápido solo metadatos. Los sistemas **copy-on-write** (Btrfs, ZFS) nunca sobrescriben bloques en uso: escriben datos nuevos y actualizan la raíz con una transacción atómica, lo que facilita instantáneas y verificaciones de integridad.

Los **volúmenes lógicos** (LVM en Linux) separan discos físicos de volúmenes lógicos: se agrupan dispositivos en un *volume group* y se crean *logical volumes* que se pueden redimensionar, crear instantáneas o combinar con RAID por software. La **cuota** de disco limita cuánto puede ocupar un usuario o grupo, y el sistema de archivos virtual `/proc`, `/sys` y `tmpfs` muestra que «archivo» es una abstracción que también sirve para exponer información del núcleo o memoria RAM. Los **sistemas de archivos en red** (NFS, SMB) y distribuidos (HDFS, Ceph) llevan la abstracción más allá de una máquina; [Computación distribuida y nube](computacion-distribuida-y-nube.html) los sitúa en su contexto.

## Protección de memoria: ASLR, NX/DEP y canarios

La memoria virtual no solo aísla procesos; también permite aplicar protecciones contra explotación de errores:

- **Páginas no ejecutables (NX/DEP):** el hardware permite marcar páginas de datos, pila y montículo como no ejecutables; un ataque que inyecta código en la pila y salta a él falla. En Linux se combina con `readelf -l`/`GNU_STACK` y la tecnología NX del procesador.
- **ASLR (*Address Space Layout Randomization*):** aleatoriza las direcciones base del ejecutable, la pila, el montículo y las bibliotecas en cada ejecución; complica los ataques que necesitan direcciones conocidas. Es una mitigación probabilística, no una garantía absoluta.
- **Canarios de pila (*stack canaries*):** el compilador coloca un valor aleatorio antes de la dirección de retorno; si un desbordamiento lo sobrescribe, el programa aborta antes de volver. `-fstack-protector-strong` lo activa en GCC/Clang.
- **Marcado W^X y separación de código/datos:** regiones que no son a la vez escribibles y ejecutables, junto con la aleatorización de la pila y el aislamiento de espacios de direcciones (KPTI), endurecen el sistema.

Estas mitigaciones elevan el costo de un ataque, pero no arreglan el error de programación: la causa raíz sigue siendo un desbordamiento o un uso después de liberar memoria. [Seguridad en sistemas](seguridad-en-sistemas.html) explica cómo se combinan con validación de entradas, mínimo privilegio y lenguajes con seguridad de memoria.

## Errores frecuentes

- **Confundir memoria virtual con memoria física.** Reservar un arreglo grande no implica usar RAM hasta que se escribe; RSS mide lo residente, VSZ lo virtual.
- **Creer que un archivo es su nombre.** El nombre es una entrada de directorio que apunta a un inodo; dos nombres pueden apuntar al mismo inodo y un enlace simbólico es otro archivo.
- **Pensar que borrar un archivo libera el espacio al instante.** Si otro proceso lo tiene abierto, el espacio se libera cuando se cierra el último descriptor.
- **Usar `chmod 777` para resolver un error.** Da escritura a todos y suele crear un riesgo de seguridad; asigna el mínimo necesario (`600`, `640`, `700`, `750`).
- **Olvidar el bit `x` en directorios.** Sin permiso de recorrido, aunque el archivo tenga permisos, no se puede llegar a él.
- **Confundir `chmod` con `umask`.** `chmod` cambia permisos existentes; `umask` solo afecta a los archivos nuevos del proceso actual.
- **Montar imágenes o discos en el sistema anfitrión durante ejercicios.** Hazlo solo en la VM desechable y desmonta antes de apagarla.
- **Desmontar con archivos abiertos.** `umount` falla para evitar corrupción; cierra procesos y sal de la carpeta antes de desmontar.

## Cómo comprobar lo aprendido

1. Ejecuta la prueba de `umask 027` en una carpeta temporal. Comprueba que `privado.txt` tiene modo `640` y `carpeta` modo `750`. Explica qué bits quitó la máscara.
2. Crea un archivo, mira su inodo con `stat -c '%i'`, crea un enlace duro y un enlace simbólico y compara `stat` de los tres. ¿Qué comparten y qué no?
3. En tu VM, crea la imagen ext4 de 32 MB, monta, guarda una nota, desmonta y vuelve a montar. Comprueba que la nota sigue ahí y desmonta al final.
4. Ejecuta `ps -o pid,vsz,rss,comm -p $$` y explica por qué `VSZ` suele ser varias veces mayor que `RSS`.
5. Si un archivo tiene permisos `640` y pertenece a `ana:staff`, ¿puede leerlo `luis`, miembro del grupo `staff`? Respuesta esperada: sí, porque el grupo tiene lectura (`r--` en el segundo dígito); no puede escribirlo porque el grupo no tiene `w`.
6. ¿Qué pasa si un proceso escribe en una página de solo lectura o en una dirección no mapeada? Respuesta esperada: el hardware genera una falta o protección de página; el núcleo normalmente envía una señal y el proceso termina por violación de segmento.

Los permisos y el aislamiento se usan en [Seguridad en sistemas](seguridad-en-sistemas.html) y en [Práctica — servicio local](practica-servicio-local.html). El arranque del sistema y el montaje de la raíz se explican en [Arranque de un sistema](arranque-de-un-sistema.html).

## Preguntas para seguir explorando

- ¿Por qué las páginas de una biblioteca compartida pueden estar presentes una sola vez en memoria física mientras varios procesos las usan?
- ¿Qué ventaja tiene copy-on-write en `fork` y cuándo se rompe el ahorro?
- ¿Cómo afectaría a la fragmentación usar páginas de distinto tamaño?
- ¿Qué información de un inodo se modifica al renombrar un archivo dentro del mismo sistema de archivos y qué ocurre si se mueve a otro sistema de archivos?
