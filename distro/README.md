# DatherX OS — distro

Perfil de `live-build` sobre **Debian 13 (trixie)**. No hay código de distro
propio aquí todavía: lo que hay es la capa de marca, idioma, apariencia y
selección de software. El sistema base se arma con los repos de Debian.

## Estado (versión 0.4.0 «Obsidiana»)

| Pieza | Estado |
|---|---|
| Configuración de live-build (`auto/config`) | lista |
| Lista de paquetes base | lista y compilada |
| Escritorio XFCE | probado en hardware real |
| Escritorio KDE | experimental, no se publica |
| Marca (os-release, tema Calamares, fondos) | lista, versión 0.4.0 «Obsidiana» |
| Idioma `es_MX`, teclado `latam`, TZ `America/Mexico_City` | probado (arranca en español) |
| Autologin de la sesión viva | probado |
| Panel, tema oscuro, tipografía y fondo propios | listo desde la 0.2.0 |
| Splash Plymouth con isotipo y menú de arranque propio | listo desde la 0.2.0 |
| Instalador Calamares | usa el de Debian, con branding propio |
| ISO construida | sí: 0.1.0 a 0.4.0; 0.4.0 publicada en Archive.org |
| Academy sin conexión | copia de `web/` en la ISO (menú y bienvenida), generada con `tools/sincroniza-academy-iso.py` |
| Repo propio de paquetes / updates | pendiente (fase 2) |

## Estructura

```
auto/config                       parámetros de lb config
config/package-lists/             paquetes base; `desktop.list.chroot` lo
                                   genera auto/config (edición activa)
config/hooks/normal/              scripts que corren dentro del chroot
config/includes.chroot/           archivos que se copian tal cual al sistema
  usr/share/datherx/web/            Academy sin conexión (staging generado,
                                     no se versiona; lo crea el build)
  etc/calamares/branding/datherx/   logo, fondo y branding.desc
  etc/xdg/xfce4/                    panel, fondo, tema GTK y xfwm4
  etc/skel/                         home inicial (carpetas en español, iconos)
  usr/share/backgrounds/datherx/   fondos
  usr/share/plymouth/themes/datherx/  splash de arranque
  usr/share/themes/DatherX/        decoración de ventanas propia
  usr/share/icons/hicolor/         icono datherx en todos los tamaños
config/bootloaders/               menú de arranque
  splash.svg                        fondo del menú (syslinux y GRUB)
  syslinux_common/                  textos y colores del menú BIOS
  grub-pc/                          menú y tema de GRUB (UEFI)
build.sh                          construir / limpiar / verificar
```

## Construir la ISO

### Opción 1: GitHub Actions (recomendada, gratis)

El repo tiene un workflow `.github/workflows/build-iso.yml` que corre en un
contenedor Debian 13 con privilegios. No necesitas instalar nada en tu máquina:

1. Sube los cambios a `main`.
2. El workflow se dispara automáticamente (o ejecútalo manualmente desde la
   pestaña *Actions*).
3. Descarga la ISO desde *Actions → Artifacts* (`datherx-os-xfce`).
4. Verifica con `sha256sum -c SHA256SUMS.txt`.

### Opción 2: Máquina local con Debian/Ubuntu

Necesitas `sudo` para live-build (monta `/proc`, `/sys`, `/dev` en el chroot).

```sh
sudo apt install live-build debootstrap xorriso squashfs-tools \
  dosfstools mtools grub-efi-amd64-bin syslinux-common isolinux
cd distro && ./build.sh --check
./build.sh                # edición xfce
./build.sh --edition kde
```

### Opción 3: Arch Linux (AUR)

```sh
sudo pacman -S --needed xorriso squashfs-tools dosfstools mtools cdrtools
yay -S --needed live-build debootstrap
sudo ./build.sh
```

### Si te faltan herramientas

Si `./build.sh --check` dice que faltan `lb`, `debootstrap`, `xorriso` o
`mksquashfs`, usa **Opción 1** (GitHub Actions) o instala los paquetes que
indica el mensaje de error. No intentes saltarte las dependencias: live-build
las requiere todas para generar el chroot y la ISO híbrida.

Salida esperada: `datherx-os-<versión>-amd64.hybrid.iso` + `SHA256SUMS.txt`.

## Probar la ISO

### En QEMU

```sh
qemu-system-x86_64 -m 4096 -enable-kvm -cdrom datherx-os-*.iso
```

### En USB real (destruye su contenido)

```sh
sudo dd if=datherx-os-*.iso of=/dev/sdX bs=4M status=progress oflag=sync
```

Cambia `sdX` por tu USB. Verifica antes con `lsblk` para no borrar el disco
equivocado.

Con **Ventoy** el menú que se ve es el de Ventoy, no el de DatherX; el splash
de Plymouth y el escritorio sí son los de la distro.

## Pendientes reales (en orden)

1. **Probar la ISO 0.4.0** en hardware real: fondo, panel, tema, splash y actualizaciones.
2. Sustituir `calamares-settings-debian` por `settings.conf` propio, cuando
   el branding ya esté probado en la ISO.
3. Publicar la ISO (GitHub Release por partes) con su SHA-256.
4. Tema propio de iconos (hoy Adwaita) y cursores de marca.
5. Repo propio (`reprepro`/`aptly`) y actualizaciones automáticas con
   rollback: eso ya no es live-build, es infraestructura.
