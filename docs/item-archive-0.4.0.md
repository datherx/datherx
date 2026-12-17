# Item de Archive.org — DatherX OS 0.4.0 «Obsidiana»

## Identificador del item

```
datherx-os-0.4.0-obsidiana-amd64.hybrid
```

## Archivo a subir

```
datherx-os-0.4.0-obsidiana-amd64.hybrid.iso
```

Tamaño: 2 494 922 752 bytes (2,49 GB)
SHA-256: `fd6d6acee9c0a55a432d6c7cc9d8db4976bf146d13ee0a5dc8d9bdc55f8663e6`

Build: commit `f857202`, run de GitHub Actions `49690134099`, artifact `16951104667`.
Verificada el 15-12-2026 con `tools/verifica-iso.sh`: todo conforme.

## Título

```
DatherX OS 0.4.0 «Obsidiana» — distribución Linux mexicana (amd64)
```

## Descripción

```
DatherX OS 0.4.0 «Obsidiana» es la primera versión oficial de esta
distribución Linux hecha en México.

Está basada en Debian 13 (trixie), usa el escritorio Xfce con tema, iconos y
fondos propios, y viene en español de México. Arranca desde el USB sin
instalar nada, y desde el mismo USB se puede instalar en el disco.

Novedades de la 0.4.0:
- Primera versión pensada para instalarse y quedarse: se actualiza sin
  reinstalar y las actualizaciones de seguridad se aplican solas.
- Instalador (Calamares) en español de México, con marca propia.
- Menú y escritorio sin referencias al escritorio base: se presenta como
  DatherX OS.
- El instalador solo aparece en la sesión viva: al instalar se quita del
  escritorio, del menú y del panel.
- Touchpad: un toque hace clic, dos dedos hacen clic derecho.
- Si se instala junto a otro sistema (por ejemplo Arch Linux o Windows), el
  menú de arranque los muestra.
- Bloqueo de pantalla por inactividad a los 10 minutos en el sistema
  instalado; el autologin solo existe en la sesión viva.
- Herramientas propias: bienvenida, ayuda, «Acerca de DatherX», diagnóstico,
  apariencia y buscador de actualizaciones.

Probada en hardware real el 15-12-2026: Sempron 145, 2 GB de RAM, instalación
en disco completo.

Requisitos: procesador de 64 bits, 2 GB de RAM (4 GB recomendados), 20 GB de
disco y un USB de 4 GB o más (su contenido se borra). Secure Boot debe estar
desactivado.

Licencia: GNU GPL v3 o posterior.

Descarga y verificación:
  SHA-256: fd6d6acee9c0a55a432d6c7cc9d8db4976bf146d13ee0a5dc8d9bdc55f8663e6
  Tamaño:  2494922752 bytes

Sitio: https://datherx.github.io/datherx
Código: https://github.com/datherx/datherx
Dudas y reportes: https://github.com/datherx/datherx/issues
```

## Etiquetas

```
Linux, debian, xfce, distro, live-cd, spanish, mexico, datherx
```

## Licencia en el item

GPL-3.0-or-later (subir también `LICENSE.txt`).

## Pendiente antes de publicar

- Subir la ISO y `LICENSE.txt` (el archivo `LICENSE` del repo) al item de Archive.org.
- Instalación en hardware real: hecha el 15-12-2026 en un Sempron 145 con
  2 GB (disco completo). Falta repetirla con la ISO final corregida para
  comprobar que ya no aparece el instalador.
- Después de subir y verificar tamaño/SHA en Archive: pushear `web/**` (ya está
  parcheado con este SHA) y mergear `0.4.0-publicacion` sobre `main`.
