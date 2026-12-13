# Plan 0.4.0 — primera versión oficial

Fecha: 11-12-2026 · Base: 0.3.4 (commit `7c3d122`) · Responsable: DatherX

## Objetivo

Que la 0.4.0 sea la primera versión que se pueda recomendar sin asteriscos:
instala, arranca con la identidad correcta y **se actualiza sin reinstalar**.
Nada de funciones nuevas grandes; lo que ya funciona se queda estable.

## Criterios de aceptación (gate)

1. Instalación desde USB en hardware real: arranca, panel dice «DatherX»,
   fondo ónix en el monitor real, Calamares completa sin errores.
2. En el sistema **instalado**: `apt update && apt upgrade` termina sin errores
   y no rompe la marca (os-release, fondo, menú).
3. `datherx-actualizaciones` informa el estado real (0 pendientes tras
   actualizar; aviso cuando haya paquetes).
4. `/usr/share/doc/datherx-os/copyright` y `/LICENSE` presentes en la ISO.
5. `/etc/os-release` dice `VERSION_ID="0.4.0"` y el `iso-publisher` apunta a un
   dominio que sí resuelve.
6. SHA-256 publicado y coincide con el archivo subido a Archive.org.

## Cambios concretos

| Archivo | Cambio |
|---|---|
| `config/includes.chroot/usr/share/doc/datherx-os/copyright` | Nuevo. Aviso de licencia (ya escrito, sin commit). |
| `auto/config` | `LB_VERSION=0.4.0`; `--iso-publisher` deja `datherx.mx` (no resuelve) y usa `https://datherx.github.io/datherx`. |
| `hooks/normal/0100-branding` | Versión 0.4.0 y fecha en `/etc/datherx-release`. |
| `hooks/normal/0500-actualizaciones` (nuevo) | `unattended-upgrades` (2.14 en trixie) solo para `trixie-security`; `datherx-actualizaciones` en `/usr/local/bin`; lanzador «Buscar actualizaciones» en el menú. |
| `hooks/normal/0960-licencia` (nuevo) o copia en `includes.chroot` | Deja `LICENSE` dentro de la ISO. |
| `includes.chroot/usr/share/themes/DatherX/gtk-3.0` y `gtk-4.0` | Tema GTK propio: base Arc-Dark con acentos oro (lo usan el escritorio, el login y el bloqueo). |
| `includes.chroot/usr/share/icons/DatherX` | Juego de iconos propio (13 nombres x 9 tamaños): terminal, archivos, navegador, instalar, actualizaciones, buscador y ajustes. |
| `includes.chroot/usr/share/backgrounds/datherx` | Tres fondos: oscuro, oro y limpio (este último para el login). |
| `hooks/normal/0300-desktop` + `datherx-autologin.service` | El autologin ya no se hereda al instalar: un servicio lo activa solo cuando existe `/run/live`. |
| `usr/local/bin/datherx-bienvenida` y `datherx-acerca` | Ventana de bienvenida (instalar, ayuda, actualizaciones, sitio) y un «Acerca de DatherX» propio. |
| `usr/share/doc/datherx-os/ayuda.html` | Guía rápida en español dentro del sistema, abierta en el navegador. |
| `hooks/normal/9999-verifica` (nuevo) | Gate automático: el build falla si falta licencia, tema, iconos, bloqueador, versión o si quedó autologin estático. |
| `datherx-bloqueo` (corregido) | Deja Ctrl+Alt+L en `commands/custom` al iniciar sesión. Un archivo propio de atajos borraba TODOS los de Xfce. |
| `datherx-bloquear` (nuevo) | Ctrl+Alt+L: bloquea solo en el sistema instalado; en la viva avisa que está desactivado. |
| `base.list` + `hooks/normal/0700-bloqueo` | Bloqueador propio: `xfce4-screensaver` en lugar de `light-locker`, con Ctrl+Alt+L y bloqueo por inactividad solo en el sistema instalado. |
| `hooks/normal/0300-desktop` | El login usa tema, iconos y fondo propios en vez de Adwaita. |
| `hooks/normal/0600-marca-menus` (nuevo) | Quita «Xfce» del menú y del selector de sesión: terminal, preferencias, descripciones, «Acerca de Xfce» oculto y sesión `datherx`. |
| `datherx-instalar` (corregido el 11-12) | Pasa `LANG`/`LANGUAGE` explícitos a Calamares: sin ellos el instalador salía en catalán, finés o alemán (Qt elegía una traducción al azar). El gate exige ese `LANG`. |
| `hooks/normal/9100-locale` (renumerado el 12-12) | Idioma, teclado y zona horaria. Debe correr después de los hooks de live-build: `1020-create-locales-files` escribe `LANG=C.UTF-8` en `/etc/default/locale` (enlace a `/etc/locale.conf`) y si corriéramos antes lo borraría. El gate `9999-verifica` corre al final por la misma razón. |
| `web/index.html` | Versión, SHA, tamaño, bitácora, botón principal e item nuevo de Archive. |

`unattended-upgrades` viene instalado pero **deshabilitado en la ISO**: se
activa en el sistema instalado, para no gastar RAM ni red durante la sesión
viva. En `trixie` ya no existe `update-notifier`, por eso el aviso lo hace un
script propio con `notify-send` y `apt-get -s upgrade`.

## Riesgos y cómo se cubren

- **Aviso molesto o falso**: el script sale en silencio sin red y solo avisa si
  hay paquetes pendientes; se puede desactivar con una línea en la config.
- **Actualización que rompe la marca**: la marca vive en `/etc` y `/usr/share`,
  no en paquetes de Debian; el gate 2 lo comprueba explícitamente.
- **Dominio**: `datherx.mx` no existe todavía; se cambia el texto a la URL real
  hasta que se compre el dominio (fase 0.5).

## Fuera de la 0.4.0

- Repo DXB propio y actualizaciones desde servidor de DatherX (0.5 «Ámbar»,
  nombre acordado el 12-12).
- Kernel propio (sigue en pausa hasta que el proyecto facture).
- Edición KDE: está en `auto/config` pero nunca se probó; se decide si se
  mantiene como experimental o se retira.
- Capturas del escritorio en la web: faltan hasta cerrar la identidad visual.

## Esfuerzo estimado

1 build de ISO (~35-50 min), 1 prueba en QEMU, 1 prueba en hardware, 1 subida a
Archive. Sin gasto: todo corre en GitHub Actions y Archive.org.

## Ajustes del 11-12 (después del primer build)

- **Idioma del instalador**: `datherx-instalar` pasa `LANG`/`LANGUAGE` a
  Calamares. Sin eso Qt elegía una traducción al azar (catalán, finés,
  alemán). Probado en la viva: con `LANG=es_MX.UTF-8` la primera pantalla
  dice «Bienvenido». El gate exige ese `LANG`.
- **Menú sin «Xfce»**: faltaba `xfce4-screensaver-preferences.desktop`
  («Salvapantallas de Xfce»). Ahora se llama «Salvapantallas» y el gate
  falla si cualquier programa visible del menú vuelve a mostrar «Xfce».
- **«Acerca de» con el nombre clave bien**: leía `VERSION_ID` (sin paréntesis)
  y caía al codename en minúsculas («obsidiana»). Ahora saca «Obsidiana» de
  `VERSION` y, si faltara, capitaliza el codename.
- **Touchpad: tocar = clic** (pedido del 12-12). `40-datherx-touchpad.conf`
  activa `Tapping` y `TappingDrag` de libinput; sin eso hay que presionar el
  touchpad hasta oír el clic. El gate exige el archivo y la opción.
- **El instalador no podía instalar el arranque** (fallo real del 12-12 en una
  partición). Calamares sólo arrastra `grub-common`: faltaban `grub-efi-amd64`,
  `grub-pc` y `efibootmgr`, así que `grub-install` moría con «/usr/lib/grub/
  x86_64-efi/modinfo.sh doesn't exist» al final (el sistema ya copiado, sin
  arranque). Se añaden a `auto/config` como `grub-efi-amd64-bin`, `grub-pc-bin`,
  `efibootmgr` y `mtools` (los paquetes sin `-bin` se declaran en conflicto
  entre sí, y el primer intento de build lo demostró); el gate exige `grub-install`,
  los dos directorios de GRUB y `efibootmgr`, y `tools/verifica-iso.sh` los
  busca en `filesystem.packages`.
- **Doble arranque visible**: `/etc/default/grub` lleva
  `GRUB_DISABLE_OS_PROBER=false` (Debian lo apaga desde GRUB 2.06). Al instalar
  junto a Arch o Windows, el menú del sistema instalado ya los lista.
- `grub-*-bin` no trae `/etc/default/grub`: el hook lo crea si falta (con
  `GRUB_DISABLE_OS_PROBER=false`), y el gate lo exige.

## Ajustes del 12-12 (segunda pasada: idioma y menú de arranque)

- **Idioma del sistema instalado**: live-build `1:20250505+deb13u1` ejecuta
  su hook `1020-create-locales-files` **después** de los hooks propios y
  escribe `LANG=C.UTF-8` en `/etc/default/locale`. Como `0200-locale` había
  convertido ese archivo en enlace a `/etc/locale.conf`, el idioma se perdía
  al final del build y la ISO arrancaba en inglés. Los hooks propios ahora se
  numeran después de los de live-build: `9100-locale`, `9500-iconos`,
  `9999-verifica`. Regla: cualquier hook propio que deba sobrevivir va con
  número **mayor a 9020**.
- **Menú de arranque (GRUB)**: fondo de 1920×1080 (antes 800×600, que GRUB
  estiraba y se veía suave), `gfxmode` prueba `1920x1080,1600x900,1280x720,
  1024x768,auto`, y tipografía DejaVu Sans 24 (`dejavu24.pf2`) en lugar de
  Unifont de mapa de bits. Los .pf2 y el fondo viven en
  `config/includes.binary/boot/grub/` (ISO) y
  `config/includes.chroot/boot/grub/themes/datherx/` (sistema instalado).
  Se regeneran con `tools/genera-menus.sh`.
- **Sistema instalado con el mismo tema**: `0400-calamares` añade
  `GRUB_THEME`, `GRUB_GFXMODE` y `GRUB_TIMEOUT_STYLE` a `/etc/default/grub`;
  el gate `9999-verifica` exige el tema, el fondo, la fuente y ambas líneas.
