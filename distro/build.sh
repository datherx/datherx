#!/bin/sh
# DatherX OS — construcción de la ISO con live-build
#
# Uso:
#   ./build.sh --check          solo verifica dependencias
#   ./build.sh                  construye edición xfce
#   ./build.sh --edition kde    construye edición kde
#   ./build.sh --sin-educacion  omite gcompris/tuxpaint
#   ./build.sh --clean          borra todo lo generado
#
# Requiere Debian/Ubuntu (o un contenedor Debian). live-build necesita root.
set -eu

cd "$(dirname "$0")"

EDITION="${LB_EDITION:-xfce}"
EDUCACION="${LB_EDUCACION:-1}"
ACCION=build

while [ $# -gt 0 ]; do
  case "$1" in
    --check) ACCION=check ;;
    --clean) ACCION=clean ;;
    --edition) EDITION="$2"; shift ;;
    --sin-educacion) EDUCACION=0 ;;
    -h|--help) sed -n '2,12p' "$0"; exit 0 ;;
    *) echo "Opción desconocida: $1" >&2; exit 1 ;;
  esac
  shift
done

faltan=""
for c in lb debootstrap xorriso mksquashfs mkfs.vfat; do
  command -v "$c" >/dev/null 2>&1 || faltan="$faltan $c"
done

if [ -n "$faltan" ]; then
  cat <<EOF
Faltan herramientas:$faltan

Esta máquina no puede construir la ISO todavía. Tres caminos:

1) Debian/Ubuntu (ideal):
     sudo apt install live-build debootstrap xorriso squashfs-tools \\
       dosfstools mtools grub-efi-amd64-bin syslinux-common isolinux

2) Arch (AUR, requiere sudo):
     sudo pacman -S --needed xorriso squashfs-tools dosfstools mtools cdrtools
     yay -S --needed live-build debootstrap
     # y luego: sudo LB_EDITION=$EDITION ./build.sh

3) Sin instalar nada: sube el repo a GitHub y usa
     .github/workflows/build-iso.yml
   (contenedor Debian, minutos gratis en repos públicos)

EOF
  exit 1
fi

case "$ACCION" in
  check)
    echo "OK: dependencias presentes. Edición por defecto: $EDITION"
    ;;
  clean)
    sudo lb clean --purge
    rm -rf cache binary chroot config/binary config/chroot config/bootstrap
    rm -rf config/includes.chroot/usr/share/datherx/web
    echo "Limpieza lista."
    ;;
  build)
    echo "== DatherX OS · edición $EDITION · $(date +%F' '%T) =="
    sudo LB_EDITION="$EDITION" LB_EDUCACION="$EDUCACION" lb config
    python3 ../tools/sincroniza-academy-iso.py
    sudo LB_EDITION="$EDITION" LB_EDUCACION="$EDUCACION" lb build

    ISO=$(ls -1t ./*.iso 2>/dev/null | head -1 || true)
    if [ -z "$ISO" ]; then
      echo "No se generó ninguna ISO. Revisa binary.log / chroot.log." >&2
      exit 1
    fi
    sha256sum "$ISO" | tee "$ISO.sha256"
    ls -lh "$ISO"
    echo "Listo: $(readlink -f "$ISO")"
    ;;
esac
