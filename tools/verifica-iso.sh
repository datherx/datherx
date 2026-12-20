#!/bin/sh
# DatherX OS — revisión de una ISO publicada, sin instalarla.
# Uso: verifica-iso.sh /ruta/a/datherx-os-0.4.0-obsidiana-amd64.hybrid.iso
#
# Monta la ISO en solo lectura, saca del squashfs solo lo que importa y
# comprueba marca, licencia, bloqueador, bienvenida y autologin.
set -u

ISO="${1:-}"
if [ -z "$ISO" ] || [ ! -f "$ISO" ]; then
  echo "uso: $0 /ruta/a/la.iso"
  exit 2
fi

VERSION_ESPERADA="${VERSION_ESPERADA:-0.4.0}"
TMP_BASE="${TMPDIR:-/tmp}"
TMP_ISO=$(mktemp -d "$TMP_BASE/datherx-verifica-iso.XXXXXX") || {
  echo "no se pudo crear un directorio temporal seguro" >&2
  exit 2
}
MNT="$TMP_ISO/mnt"
RAIZ="$TMP_ISO/root"
fallos=0
PRUEBA=""

limpiar() {
  umount "$MNT" 2>/dev/null || true
  rm -rf "$TMP_ISO"
}
trap limpiar EXIT INT TERM

echo "== DatherX · verificación de ISO =="
echo "archivo: $ISO"
echo "bytes:   $(stat -c %s "$ISO")"
echo "sha256:  $(sha256sum "$ISO" | cut -d' ' -f1)"
echo

mkdir -p "$MNT"
if ! mount -o loop,ro "$ISO" "$MNT" 2>/dev/null; then
  echo "necesito permisos para montar. Reintenta con:"
  echo "  printf '%s\\n' 'CLAVE' | sudo -S -p '' $0 $ISO"
  exit 2
fi

echo "-- contenido de la ISO --"
for f in live/filesystem.squashfs live/filesystem.packages live/vmlinuz live/initrd.img; do
  if [ -e "$MNT/$f" ]; then printf '  ok    %s\n' "$f"; else
    printf '  FALTA %s\n' "$f"; fallos=$((fallos + 1)); fi
done
[ -e "$MNT/.disk/info" ] && sed 's/^/  info: /' "$MNT/.disk/info"

mkdir -p "$RAIZ"
echo
echo "-- extrayendo del squashfs (solo lo necesario) --"
unsquashfs -q -d "$RAIZ" "$MNT/live/filesystem.squashfs" \
  etc/os-release usr/lib/os-release etc/lsb-release etc/datherx-release \
  etc/issue etc/lightdm \
  etc/xdg/autostart etc/xdg/xfce4/xfconf/xfce-perchannel-xml \
  usr/share/doc/datherx-os usr/share/themes/DatherX usr/share/icons/DatherX \
  usr/share/backgrounds/datherx usr/share/applications usr/share/xsessions \
  usr/local/bin etc/calamares/modules etc/calamares/settings.conf etc/skel \
  etc/default/grub etc/default/keyboard \
  etc/locale.conf boot/grub/themes >/dev/null 2>&1

ok()   { printf '  ok    %s\n' "$1"; }
mal()  { printf '  FALLA %s\n' "$1"; fallos=$((fallos + 1)); }
hay()  { [ -e "$RAIZ/$1" ] && ok "$2" || mal "$2 ($1)"; }
dice() { grep -q -- "$2" "$RAIZ/$1" 2>/dev/null && ok "$3" || mal "$3"; }

echo
echo "-- sistema --"
dice etc/os-release "VERSION_ID=\"$VERSION_ESPERADA\"" "os-release en $VERSION_ESPERADA"
dice etc/os-release "^ID=datherx" "os-release se identifica como datherx"
dice etc/os-release "obsidiana\|Obsidiana" "nombre clave Obsidiana"
dice etc/issue "github.io/datherx" "/etc/issue con la URL real"
grep -q 'datherx\.mx' "$RAIZ/etc/os-release" "$RAIZ/etc/issue" 2>/dev/null \
  && mal "quedan referencias a datherx.mx" || ok "sin referencias a datherx.mx"

echo
echo "-- marca --"
hay usr/share/themes/DatherX/gtk-3.0/gtk.css "tema GTK propio"
hay usr/share/themes/DatherX/gtk-4.0/gtk.css "tema GTK4 propio"
hay usr/share/themes/DatherX/xfwm4 "decoración de ventanas"
hay usr/share/icons/DatherX/index.theme "juego de iconos propio"
hay usr/share/backgrounds/datherx/datherx-limpio.png "fondo del login"
hay usr/share/xsessions/datherx.desktop "sesión llamada DatherX"
hay usr/share/applications/datherx-bienvenida.desktop "lanzador de bienvenida"
hay usr/share/applications/datherx-acerca.desktop "lanzador de Acerca de"
hay usr/share/applications/datherx-ayuda.desktop "lanzador de ayuda"
hay usr/share/applications/datherx-academy.desktop "lanzador de Aprende (Academy)"
if [ -f "$RAIZ/usr/share/xsessions/datherx.desktop" ]; then
  sed 's/^/  sesión: /' "$RAIZ/usr/share/xsessions/datherx.desktop"
fi

echo
echo "-- licencia y documentos --"
hay usr/share/doc/datherx-os/LICENSE "licencia GPL-3 dentro del sistema"
hay usr/share/doc/datherx-os/copyright "aviso de copyright"
hay usr/share/doc/datherx-os/ayuda.html "guía rápida en HTML"
dice usr/share/doc/datherx-os/LICENSE "GNU GENERAL PUBLIC LICENSE" "la licencia es la GPL"

# Academy sin conexión: portada, catálogo, recursos y acceso desde el menú.
# La 0.4.0 publicada no la traía; se exige a partir de la siguiente versión.
case "$VERSION_ESPERADA" in
  0.4.*) ;;
  *)
    for a in index.html catalogo.json grafo.json conexiones.html; do
      hay "usr/share/datherx/web/academy/$a" "Academy sin conexión: $a"
    done
    if [ -f "$RAIZ/usr/share/datherx/web/academy/index.html" ] \
       && [ -f "$RAIZ/usr/share/datherx/web/academy/catalogo.json" ]; then
      if grep -Eq 'DatherX (Academia|Academy)' "$RAIZ/usr/share/datherx/web/academy/index.html"; then
        ok "la portada sin conexión es la de Academia"
      else
        mal "la portada sin conexión no parece la de Academia"
      fi
    fi
    if [ -f "$RAIZ/usr/share/applications/datherx-academy.desktop" ] \
       && grep -q '/usr/share/datherx/web/academy/index.html' \
            "$RAIZ/usr/share/applications/datherx-academy.desktop"; then
      ok "el lanzador Aprende apunta a Academy sin conexión"
    else
      mal "el lanzador de Academy no apunta a la copia local"
    fi
    dice usr/share/doc/datherx-os/ayuda.html "Academy sin conexión" "la ayuda explica Academy sin conexión"
    ;;
esac

echo
echo "-- programas propios --"
for s in datherx-bienvenida datherx-acerca datherx-actualizaciones \
         datherx-bloqueo datherx-autologin datherx-instalar datherx-diagnostico \
         datherx-apariencia datherx-limpia-instalador; do
  if [ -x "$RAIZ/usr/local/bin/$s" ]; then ok "$s"; else mal "$s"; fi
done

echo
echo "-- arranque de sesión --"
hay etc/xdg/autostart/datherx-bienvenida.desktop "bienvenida automática"
hay etc/xdg/autostart/datherx-bloqueo.desktop "bloqueo por inactividad"
hay etc/xdg/xfce4/xfconf/xfce-perchannel-xml/xfce4-screensaver.xml "configuración del bloqueador"
grep -q 'autologin-user=' "$RAIZ"/etc/lightdm/lightdm.conf.d/*.conf 2>/dev/null \
  && mal "autologin estático (se heredaría al instalar)" \
  || ok "sin autologin estático"

echo
echo "-- menú de arranque --"
if grep -q 'Iniciar DatherX OS' "$MNT/boot/grub/grub.cfg" 2>/dev/null; then
  ok "el menú arranca DatherX directo, en español"
else
  mal "el menú de GRUB no trae la entrada «Iniciar DatherX OS»"
fi
grep -q 'Iniciar DatherX OS' "$MNT/isolinux/live.cfg" 2>/dev/null \
  && ok "el menú de BIOS también" || mal "el menú de BIOS no trae la entrada"
grep -q 'gfxmode=1920x1080' "$MNT/boot/grub/config.cfg" 2>/dev/null \
  && ok "el menú pide 1920x1080 (16:9) antes de caer a otras" \
  || mal "el menú no pide 1920x1080"
for a in theme.cfg splash.png dejavu16.pf2 dejavu24.pf2; do
  [ -e "$MNT/boot/grub/$a" ] && ok "menú: $a" || mal "menú: falta $a"
done
if [ -e "$MNT/boot/grub/splash.png" ]; then
  medida=$(identify -format '%wx%h' "$MNT/boot/grub/splash.png" 2>/dev/null || true)
  [ "$medida" = "1920x1080" ] && ok "fondo del menú en 1920x1080" \
    || mal "fondo del menú mide ${medida:-?}, se esperaba 1920x1080"
fi
grep -q 'GRUB_THEME="/boot/grub/themes/datherx/theme.txt"' "$RAIZ/etc/default/grub" 2>/dev/null \
  && ok "el instalado usa el tema DatherX en GRUB" \
  || mal "el instalado no trae GRUB_THEME"
grep -q 'GRUB_GFXMODE=1920x1080' "$RAIZ/etc/default/grub" 2>/dev/null \
  && ok "el instalado arranca el menú en 1920x1080" \
  || mal "el instalado no fija GRUB_GFXMODE"
grep -q 'GRUB_TIMEOUT_STYLE=menu' "$RAIZ/etc/default/grub" 2>/dev/null \
  && ok "el instalado muestra el menú sin pulsar teclas" \
  || mal "el instalado oculta el menú"
hay boot/grub/themes/datherx/theme.txt "tema del menú dentro del sistema"
hay boot/grub/themes/datherx/background.png "fondo del menú dentro del sistema"
hay boot/grub/themes/datherx/dejavu24.pf2 "fuente del menú dentro del sistema"

echo
echo "-- instalación junto a otro sistema --"
grep -q 'installEFIFallback: false' "$RAIZ/etc/calamares/modules/bootloader.conf" 2>/dev/null \
  && ok "no pisa el cargador de respaldo del otro sistema" \
  || mal "installEFIFallback sigue activo"
grep -q 'efiBootloaderId: "DatherX_OS"' "$RAIZ/etc/calamares/modules/bootloader.conf" 2>/dev/null \
  && ok "carpeta propia EFI/DatherX_OS" || mal "sin carpeta propia en la partición de arranque"
grep -q 'GRUB_DISABLE_OS_PROBER=false' "$RAIZ/etc/default/grub" 2>/dev/null \
  && ok "el menú incluirá los otros sistemas" || mal "os-prober desactivado"

echo
echo "-- sistema instalado sin accesos al instalador --"
hay etc/calamares/modules/shellprocess.conf "limpieza posterior (shellprocess)"
hay usr/local/bin/datherx-limpia-instalador "limpiador del instalador"
dice etc/calamares/modules/shellprocess.conf 'dontChroot: false' \
  "la limpieza corre dentro del sistema instalado"
dice etc/calamares/modules/shellprocess.conf 'datherx-limpia-instalador' \
  "shellprocess llama al limpiador"
if awk '
  /^[[:space:]]*-[[:space:]]*shellprocess[[:space:]]*$/ { s = NR }
  /^[[:space:]]*-[[:space:]]*umount[[:space:]]*$/ { u = NR }
  END { exit !(s && u && s < u) }
' "$RAIZ/etc/calamares/settings.conf" 2>/dev/null; then
  ok "shellprocess va en la secuencia antes de umount"
else
  mal "shellprocess no está antes de umount en settings.conf"
fi
if [ -x "$RAIZ/usr/local/bin/datherx-limpia-instalador" ] \
   && [ -f "$RAIZ/etc/xdg/xfce4/xfconf/xfce-perchannel-xml/xfce4-panel.xml" ]; then
  PRUEBA=$(mktemp -d "$TMP_ISO/verifica-limpieza.XXXXXX")
  mkdir -p "$PRUEBA/usr/share/applications" "$PRUEBA/usr/local/bin" \
    "$PRUEBA/etc/skel/Escritorio" \
    "$PRUEBA/etc/xdg/xfce4/xfconf/xfce-perchannel-xml" \
    "$PRUEBA/home/prueba/Escritorio" \
    "$PRUEBA/home/prueba/.config/xfce4/xfconf/xfce-perchannel-xml"
  : > "$PRUEBA/usr/share/applications/datherx-instalar.desktop"
  : > "$PRUEBA/usr/local/bin/datherx-instalar"
  : > "$PRUEBA/etc/skel/Escritorio/Instalar DatherX OS.desktop"
  : > "$PRUEBA/home/prueba/Escritorio/Instalar DatherX OS.desktop"
  cp "$RAIZ/etc/xdg/xfce4/xfconf/xfce-perchannel-xml/xfce4-panel.xml" \
    "$PRUEBA/etc/xdg/xfce4/xfconf/xfce-perchannel-xml/"
  cp "$RAIZ/etc/xdg/xfce4/xfconf/xfce-perchannel-xml/xfce4-panel.xml" \
    "$PRUEBA/home/prueba/.config/xfce4/xfconf/xfce-perchannel-xml/"
  if "$RAIZ/usr/local/bin/datherx-limpia-instalador" "$PRUEBA" \
     && [ ! -e "$PRUEBA/usr/share/applications/datherx-instalar.desktop" ] \
     && [ ! -e "$PRUEBA/usr/local/bin/datherx-instalar" ] \
     && [ ! -e "$PRUEBA/etc/skel/Escritorio/Instalar DatherX OS.desktop" ] \
     && [ ! -e "$PRUEBA/home/prueba/Escritorio/Instalar DatherX OS.desktop" ] \
     && ! grep -q 'datherx-instalar.desktop' \
          "$PRUEBA/etc/xdg/xfce4/xfconf/xfce-perchannel-xml/xfce4-panel.xml" \
     && ! grep -q 'value="14"' \
          "$PRUEBA/etc/xdg/xfce4/xfconf/xfce-perchannel-xml/xfce4-panel.xml" \
     && grep -q 'datherx-terminal.desktop' \
          "$PRUEBA/etc/xdg/xfce4/xfconf/xfce-perchannel-xml/xfce4-panel.xml"; then
    ok "prueba del limpiador: quita el instalador y conserva lo demás"
  else
    mal "la prueba del limpiador del instalador falló"
  fi
  rm -rf "$PRUEBA"
  PRUEBA=""
else
  mal "no se pudo probar el limpiador del instalador"
fi

echo
echo "-- idioma y teclado --"
grep -q 'LANG=es_MX.UTF-8' "$RAIZ/etc/locale.conf" 2>/dev/null \
  && ok "idioma es_MX.UTF-8" || mal "el idioma no es es_MX"
grep -q 'XKBLAYOUT="latam"' "$RAIZ/etc/default/keyboard" 2>/dev/null \
  && ok "teclado latam" || mal "el teclado no es latam"

echo
echo "-- paquetes --"
for p in xfce4-screensaver zenity grub-efi-amd64-bin grub-pc-bin efibootmgr; do
  grep -qE "^$p[[:space:]]" "$MNT/live/filesystem.packages" 2>/dev/null \
    && ok "$p instalado" || mal "$p no está en la ISO"
done
grep -qE '^light-locker[[:space:]]' "$MNT/live/filesystem.packages" 2>/dev/null \
  && mal "light-locker sigue instalado" || ok "light-locker retirado"

echo
if [ "$fallos" -gt 0 ]; then
  echo "RESULTADO: $fallos problema(s). NO publicar todavía."
  exit 1
fi
echo "RESULTADO: todo conforme."
