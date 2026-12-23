---
titulo: "Arranque de un sistema: firmware, GRUB, kernel, initramfs y systemd"
slug: arranque-de-un-sistema
tipo: disciplina
disciplina: Informática
tema: Firmware, gestor de arranque, kernel, initramfs, root y systemd
nivel: profundo
estado: verificado
fecha_revision: 2026-12-22
resumen: Recorrido por la cadena de arranque de Linux en BIOS y UEFI, desde el firmware y GRUB hasta el kernel, el initramfs, el sistema de archivos raíz y systemd, con observación segura en una VM y un servicio de usuario.
prerrequisitos:
  - Entender procesos y llamadas al sistema
  - Comprender archivos, permisos y puntos de montaje
  - Usar la terminal y editar archivos de configuración con cuidado
fundamentos:
  - El firmware inicializa el hardware y cede el control a un gestor de arranque
  - GRUB carga el kernel y su línea de comandos, que indica la raíz y opciones de arranque
  - El kernel monta un initramfs temporal para cargar módulos y luego cambia al sistema de archivos raíz real
  - systemd es el proceso init que activa unidades y targets hasta llegar al sistema usable
  - Los servicios de usuario se declaran como unidades y se gestionan con systemctl --user
relaciones:
  - prerrequisito:sistemas-operativos-procesos
  - prerrequisito:memoria-virtual-y-sistemas-de-archivos
  - prerrequisito:terminal-y-archivos
  - parte_de:informatica-mapa
  - relacionado_con:recurso-compartido-arranque
  - relacionado_con:orden-ejecucion-idioma
  - relacionado_con:practica-servicio-local
  - relacionado_con:proyecto-nivel-3
fuentes:
  - ArchWiki — «Arch boot process» — https://wiki.archlinux.org/title/Arch_boot_process
  - GNU GRUB Manual 2.16 — https://www.gnu.org/software/grub/manual/grub/grub.html
  - Linux Kernel Documentation — «Using the initial RAM disk (initrd)» — https://www.kernel.org/doc/html/latest/admin-guide/initrd.html
  - systemd — «bootup» — https://www.freedesktop.org/software/systemd/man/latest/bootup.html
  - systemd — «systemd.service» — https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html
  - systemd — «systemd.exec» — https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html
  - Linux man-pages — systemctl(1) — https://man7.org/linux/man-pages/man1/systemctl.1.html
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Operating Systems — https://csed.acm.org/operating-systems/
limites:
  - El recorrido se enfoca en Linux x86-64 con BIOS o UEFI y con systemd; otras plataformas y otros gestores de arranque tienen variantes.
  - Las prácticas de observación y de servicio de usuario se hacen en una VM desechable; no modifiques el cargador de arranque ni los servicios del sistema anfitrión.
  - No se cubre Secure Boot a fondo, cifrado de disco, firmas de arranque ni recuperación de sistemas dañados; se mencionan riesgos y se recomienda VM para experimentar.
  - Los comandos para regenerar la configuración de GRUB varían entre distribuciones (por ejemplo `grub-mkconfig` frente a `update-grub`); consulta la documentación de la tuya.
---

## Objetivo de aprendizaje

Al terminar podrás nombrar en orden las etapas de arranque de Linux —firmware, gestor de arranque, kernel, initramfs, raíz y systemd—, explicar qué papel cumple cada una y observar la cadena en una VM sin modificarla. También podrás crear y verificar una unidad de servicio de usuario para un servicio local.

## La cadena de arranque

Cuando aprietas el botón de encendido pasan muchas cosas antes de que veas una terminal o un escritorio. En Linux se pueden resumir así:

```text
Firmware (BIOS/UEFI)
   ↓
Gestor de arranque (GRUB)
   ↓
Kernel + initramfs
   ↓
Montaje del sistema de archivos raíz
   ↓
init (systemd) → targets y servicios
```

Cada etapa confía en la siguiente y le entrega el control. Un fallo en un eslabón —una imagen de disco mal escrita, una línea de kernel incorrecta, un sistema de archivos raíz mal referenciado— se convierte en un kernel panic o en una pantalla de error antes de llegar a systemd.

### 1. Firmware: BIOS o UEFI

El **firmware** es el software guardado en la placa madre que inicializa memoria, buses y dispositivos básicos. En equipos x86 se encuentra en modo **BIOS** (heredado) o **UEFI** (más moderno):

- **BIOS:** lee el primer sector (MBR) de un disco, donde suele haber un pequeño cargador que continúa la búsqueda.
- **UEFI:** lee particiones con formato FAT (normalmente una partición EFI de unos 300 MB) y ejecuta un archivo `.efi` ubicado en `EFI/...`, por ejemplo `EFI/BOOT/BOOTX64.EFI` o el cargador registrado en la NVRAM.

Un disco puede tener una tabla de particiones GPT con una partición BIOS de arranque (`bios_grub`) y una partición EFI a la vez; así una misma imagen puede arrancar en ambos modos si el gestor de arranque se instala y configura para los dos. El firmware solo confía en el código de arranque si es válido; con Secure Boot habilitado, además exige firmas reconocidas, lo que complica usar cargadores propios y se deja como tema avanzado.

### 2. Gestor de arranque: GRUB

**GRUB** es un gestor de arranque habitual en Linux. Su tarea es mostrar un menú (o decidir una entrada por defecto), cargar el kernel y el initramfs en memoria y pasar el control al kernel con una **línea de comandos**.

La configuración de GRUB se genera normalmente a partir de archivos como `/etc/default/grub` y de scripts en `/etc/grub.d/`. El archivo final `grub.cfg` se produce con `grub-mkconfig -o ...` (en algunas distribuciones, `update-grub` es un envoltorio). No conviene editar `grub.cfg` a mano: se sobrescribe en la siguiente regeneración. Los parámetros importantes de la línea de kernel suelen ser:

- `root=...`: identificador de la partición raíz (`UUID=...` o `PARTUUID=...`).
- `ro` o `rw`: si la raíz se monta inicialmente en solo lectura o lectura/escritura.
- `rootwait`: esperar a que aparezca el dispositivo raíz antes de intentar montarlo. Es esencial cuando la raíz está en un USB lento que el kernel todavía no termina de enumerar.
- Opciones específicas de consola, fuente o depuración.

La instalación del cargador (`grub-install`) escribe los archivos en el disco o en la partición EFI; en una imagen de disco que vas a arrancar en otra máquina, conviene usar `--removable` o revisar la ruta `EFI/BOOT/BOOTX64.EFI` para que el firmware la encuentre sin una entrada NVRAM previa.

### 3. Kernel, línea de comandos e initramfs

El **kernel Linux** se inicializa, detecta memoria y procesadores, configura controladores y prepara el sistema. Arranca con una **imagen de rootfs temporal** llamada **initramfs** (empacada en un archivo `initrd` que el gestor de arranque carga junto al kernel). El initramfs contiene justo lo necesario para montar la raíz real:

- Módulos del kernel para controladoras de disco, USB o sistemas de archivos que no están compilados dentro del kernel.
- Herramientas mínimas de espacio de usuario, como `mount` o utilidades para descifrar o activar volúmenes.
- Un script `init` que localiza la raíz indicada en la línea de comandos, la monta y transfiere el control.

Si los controladores necesarios están compilados directamente en el kernel, un sistema puede arrancar sin initramfs; es una decisión de configuración, no una regla mágica. En una VM puedes leer la línea de comandos real con:

```sh
cat /proc/cmdline
```

La salida de tu máquina será distinta a la de otras, pero debe mostrar `root=` o `root=PARTUUID=...` y quizá opciones como `ro` o `rootwait`. La documentación del kernel sobre `initrd` describe cómo se empaqueta y cómo el kernel pasa del initramfs al `init` del sistema real.

### 4. systemd: unidades, targets y arranque

Una vez montada la raíz real, el kernel ejecuta el primer proceso de espacio de usuario, normalmente `/sbin/init`, que en la mayoría de distribuciones actuales es **systemd**. Systemd lee unidades (archivos `.service`, `.target`, `.socket`, etc.) y activa las que corresponden al target de arranque, por ejemplo `multi-user.target` para un sistema multiusuario sin entorno gráfico o `graphical.target` para uno con interfaz gráfica.

Conceptos clave:

- **Unidad (unit):** configuración declarativa de un servicio, un objetivo, un montaje o un temporizador.
- **Dependencias:** una unidad puede requerir o querer otras; systemd las inicia en orden.
- **Servicio:** describe un proceso que debe ejecutarse, con su comando, usuario y política de reinicio.
- **Target:** agrupa unidades para representar un estado del sistema, como «multiusuario».

En una VM puedes observar el arranque sin modificar nada:

```sh
cat /proc/cmdline
lsblk -f
findmnt /
systemctl get-default
systemctl list-units --type=service --state=running --no-pager
systemctl --failed --no-pager
systemd-analyze time
systemd-analyze blame | head
```

La salida varía mucho entre equipos; lo que buscas es responder: ¿qué dispositivo es la raíz?, ¿qué target es el predeterminado?, ¿qué servicios están activos o fallaron?, ¿cuánto tarda el arranque y qué unidades dominan el tiempo? `journalctl -b -p err --no-pager` muestra errores registrados en el arranque actual; suele ser más útil que revisar todos los mensajes.

## Servicios de usuario

Además de los servicios del sistema, systemd puede gestionar servicios del usuario sin privilegios de root. Viven en `~/.config/systemd/user/` y se controlan con `systemctl --user`. Son útiles para aplicaciones personales, agentes o servicios locales que no necesitan privilegios. Un ejemplo mínimo probado (y válido sintácticamente con `systemd-analyze verify`) es esta unidad para el servicio de práctica:

```ini
[Unit]
Description=Servicio de práctica local (DatherX Academia)

[Service]
Type=simple
WorkingDirectory=/tmp/practica-servicio
ExecStart=/usr/bin/python3 /tmp/practica-servicio/servicio.py /tmp/practica-servicio/datos 8766
Restart=on-failure
NoNewPrivileges=yes

[Install]
WantedBy=default.target
```

`ExecStart` debe llevar la ruta absoluta al ejecutable; los argumentos se separan por espacios. `Restart=on-failure` reinicia el proceso si termina con error. `WantedBy=default.target` indica que se habilite con el target por defecto del usuario. Los comandos típicos dentro de la VM son:

```sh
mkdir -p ~/.config/systemd/user
# copia la unidad a ~/.config/systemd/user/practica-servicio.service
systemctl --user daemon-reload
systemctl --user enable --now practica-servicio.service
systemctl --user status practica-servicio.service --no-pager
journalctl --user -u practica-servicio.service -n 20 --no-pager
```

Si quieres que un servicio de usuario arranque al iniciar la máquina aunque nadie inicie sesión, se necesita **linger** para ese usuario (`loginctl enable-linger`), que normalmente requiere privilegios administrativos. Sin linger, los servicios de usuario arrancan cuando el usuario abre sesión. Los detalles de crear el servicio, comprobarlo y limpiarlo están en [Práctica — servicio local](practica-servicio-local.html).

## Seguridad del arranque

La cadena de arranque es un punto sensible: quien controla el firmware, el cargador de arranque o el initramfs puede controlar el sistema antes de que se apliquen políticas de usuario. Riesgos y medidas básicas:

- **Arrancar desde medios ajenos:** un USB con un cargador modificado puede iniciar otro sistema. En equipos compartidos se puede restringir el orden de arranque o proteger el firmware con contraseña.
- **Editar la línea de kernel:** añadir `init=/bin/sh` o similar puede dar acceso sin autenticación si no hay protección del gestor de arranque ni cifrado de disco.
- **Confiar en initramfs de terceros:** el initramfs se ejecuta como root antes del sistema real; debe venir de una fuente confiable.
- **Servicios innecesarios:** cada servicio activo amplía la superficie de ataque; en una VM de práctica conviene desactivar los que no uses.
- **Registros:** `journalctl` y los archivos de registro ayudan a detectar fallos y servicios que no deberían estar activos.

No experimentes estas modificaciones en el sistema anfitrión. Si quieres probar una imagen de arranque, hazlo en una VM con disco virtual y snapshot; si la VM no arranca, puedes volver al snapshot sin perder tu sistema real.

## Errores frecuentes

- **Editar `grub.cfg` a mano.** El cambio se pierde al regenerar la configuración; edita los archivos fuente (`/etc/default/grub`, scripts de `/etc/grub.d/`) y regenera.
- **Olvidar `rootwait` cuando la raíz está en un USB.** El kernel puede intentar montar la raíz antes de que el dispositivo aparezca y terminar en kernel panic. Es un error típico al preparar imágenes portables.
- **Confundir `root=UUID=...` con `root=PARTUUID=...`.** Son identificadores distintos; si el initramfs no incluye herramienta para resolver UUID, el identificador de partición puede ser más seguro.
- **Olvidar `systemctl --user daemon-reload`.** Si cambias un archivo de unidad, systemd sigue usando la versión anterior hasta recargar.
- **Usar rutas relativas en `ExecStart`.** El servicio puede fallar al iniciar; usa rutas absolutas.
- **Suponer que un servicio de usuario arranca sin sesión.** Sin linger, se inicia con la sesión del usuario.
- **Creer que `enable` arranca el servicio.** Habilitar solo prepara el enlace para el próximo inicio; `enable --now` habilita y arranca en el momento.
- **Probar cambios de arranque en la máquina real.** Usa una VM o un disco desechable y ten claro cómo recuperar el acceso.

## Cómo comprobar lo aprendido

1. En una VM Linux, ejecuta `cat /proc/cmdline`, `findmnt /` y `systemctl get-default`. Escribe la cadena completa desde firmware hasta systemd usando los datos de tu VM.
2. Ejecuta `systemd-analyze blame | head` y explica por qué un servicio de usuario que tú no creaste puede aparecer en la lista. Respuesta esperada: hay servicios del sistema que se inician en el arranque; la lista muestra unidades, no solo las creadas por ti.
3. Copia el ejemplo de unidad a `~/.config/systemd/user/practica-servicio.service` en la VM, ejecuta `systemd-analyze --user verify ~/.config/systemd/user/practica-servicio.service` si está disponible o `systemctl --user daemon-reload` y comprueba que no hay errores de sintaxis. (La práctica completa se hace en [Práctica — servicio local](practica-servicio-local.html).)
4. ¿Qué diferencia hay entre `multi-user.target` y `graphical.target`? Respuesta esperada: el segundo incluye lo necesario para iniciar un entorno gráfico y suele depender del primero.
5. ¿Por qué un sistema con los controladores de disco compilados dentro del kernel podría arrancar sin initramfs? Respuesta esperada: el kernel ya puede montar la raíz por sí mismo, sin cargar módulos desde una imagen temporal.
6. Si un USB con raíz Linux produce «VFS: Unable to mount root fs», ¿qué parámetro de la línea de comandos revisarías primero? Respuesta esperada: `root=` o `root=PARTUUID=` correcto y `rootwait` si el USB tarda en aparecer.

Esta cadena de arranque se complementa con [Memoria virtual y sistemas de archivos](memoria-virtual-y-sistemas-de-archivos.html) y con el caso DatherX [Recurso compartido al arrancar](recurso-compartido-arranque.html). El servicio que crearás en [Práctica — servicio local](practica-servicio-local.html) se usa después en [Proyecto de Nivel 3](proyecto-nivel-3.html).

## Preguntas para seguir explorando

- ¿Qué guarda exactamente la partición EFI y por qué debe estar en formato FAT?
- ¿Qué ocurre si el kernel no encuentra el sistema de archivos raíz o el initramfs no puede cargar un módulo de disco?
- ¿Cómo se relaciona `init=/bin/sh` con las herramientas de recuperación de contraseña y con la seguridad física?
- ¿Qué diferencia hay entre un servicio de sistema y uno de usuario además del archivo donde viven?
