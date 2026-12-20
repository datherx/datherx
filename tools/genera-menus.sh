#!/bin/sh
# DatherX OS — genera los fondos del menú de arranque y las fuentes del menú.
#
# Uso:
#   ./tools/genera-menus.sh "0.4.0 · Obsidiana"
#
# Necesita:
#   - rsvg-convert (librsvg2-bin)
#   - grub-mkfont (grub-common)
#   - DejaVuSans.ttf (fonts-dejavu-core), por omisión en
#     /usr/share/fonts/truetype/dejavu
#
# Los archivos generados se guardan en el repo y se versionan; este script
# sólo hace falta cuando cambia la versión o el diseño.
set -eu

cd "$(dirname "$0")/.."
VERSION="${1:-0.4.0 · Obsidiana}"
DEJAVU_DIR="${DEJAVU_DIR:-/usr/share/fonts/truetype/dejavu}"
GRUB_MKFONT="${GRUB_MKFONT:-grub-mkfont}"
TMP=$(mktemp -d "${TMPDIR:-/tmp}/datherx-menus.XXXXXX") || {
  echo "falta crear un directorio temporal seguro" >&2
  exit 1
}
trap 'rm -rf "$TMP"' EXIT INT TERM

if ! command -v rsvg-convert >/dev/null 2>&1; then
  echo "falta rsvg-convert (librsvg2-bin)" >&2
  exit 1
fi
if [ ! -f "$DEJAVU_DIR/DejaVuSans.ttf" ]; then
  echo "falta $DEJAVU_DIR/DejaVuSans.ttf (fonts-dejavu-core)" >&2
  exit 1
fi

# 1) Fondo del menú, 16:9 (1920x1080). El mismo archivo sirve para el menú de
#    la ISO viva y para el del sistema instalado: así no se deforma en
#    pantallas modernas. El de BIOS (syslinux) sigue siendo splash.svg 4:3.
cat > "$TMP/fondo.svg" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">
  <rect width="1920" height="1080" fill="#0B0B0C"/>
  <rect x="0" y="0" width="1920" height="7" fill="#C9A227"/>

  <g transform="translate(96,82) scale(0.576)">
    <rect width="256" height="256" rx="56" fill="none" stroke="#C9A227" stroke-opacity="0.35" stroke-width="3"/>
    <path d="M64 64 L192 192" stroke="#C9A227" stroke-width="30" stroke-linecap="butt"/>
    <path d="M192 64 L142 114" stroke="#F2F0EB" stroke-width="30" stroke-linecap="butt"/>
    <path d="M114 142 L64 192" stroke="#F2F0EB" stroke-width="30" stroke-linecap="butt"/>
  </g>

  <text x="270" y="190" font-family="DejaVu Sans" font-size="82" font-weight="bold"
        letter-spacing="-2" fill="#F2F0EB">Dather<tspan fill="#C9A227">X</tspan></text>
  <text x="273" y="250" font-family="DejaVu Sans" font-size="26"
        letter-spacing="8" fill="#6B6B70">EL SISTEMA QUE AÚN NO EXISTE</text>
  <text x="273" y="304" font-family="DejaVu Sans" font-size="29"
        fill="#6B6B70">$VERSION</text>
</svg>
EOF

mkdir -p distro/config/includes.binary/boot/grub
mkdir -p distro/config/includes.chroot/boot/grub/themes/datherx
rsvg-convert --format png --width 1920 --height 1080 \
  "$TMP/fondo.svg" -o distro/config/includes.binary/boot/grub/splash.png
cp -f distro/config/includes.binary/boot/grub/splash.png \
      distro/config/includes.chroot/boot/grub/themes/datherx/background.png

# 2) Fuentes del menú (DejaVu Sans, con suavizado): 24 px para las entradas y
#    16 px para la barra de ayuda. Debian carga solo los .pf2 que estén en la
#    carpeta del tema del sistema instalado.
for _SIZE in 16 24; do
  "$GRUB_MKFONT" -s "$_SIZE" -o "$TMP/dejavu${_SIZE}.pf2" "$DEJAVU_DIR/DejaVuSans.ttf"
  cp -f "$TMP/dejavu${_SIZE}.pf2" distro/config/includes.binary/boot/grub/dejavu${_SIZE}.pf2
  cp -f "$TMP/dejavu${_SIZE}.pf2" distro/config/includes.chroot/boot/grub/themes/datherx/dejavu${_SIZE}.pf2
done

echo "listo:"
ls -l distro/config/includes.binary/boot/grub/splash.png \
      distro/config/includes.binary/boot/grub/dejavu*.pf2 \
      distro/config/includes.chroot/boot/grub/themes/datherx/background.png \
      distro/config/includes.chroot/boot/grub/themes/datherx/dejavu*.pf2
