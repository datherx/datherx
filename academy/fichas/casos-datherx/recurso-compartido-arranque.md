---
titulo: Compartir un recurso común sin borrar el de otro
slug: recurso-compartido-arranque
tipo: caso
disciplina: Diseño de sistemas
tema: Convivencia en espacios compartidos
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-13
proyecto: DatherX OS
version: 0.4.0 «Obsidiana»
commit: 472e967
resumen: Cómo instalar un sistema operativo junto a otro compartiendo la misma partición de arranque sin sobrescribir sus archivos, y qué enseña sobre diseño de espacios compartidos.
prerrequisitos:
  - Saber que una computadora guarda archivos en particiones de disco
fundamentos:
  - Separación por espacios de nombres (carpetas propias)
  - No tocar rutas genéricas cuando ya están ocupadas
  - Pruebas de no regresión con sumas de verificación
relaciones:
  - evidencia_de:investigar-y-verificar
  - relacionado_con:orden-ejecucion-idioma
fuentes:
  - DatherX (2026-12-11) — Commit 472e967 — https://github.com/datherx/datherx/commit/472e967
  - Archivo en el repositorio — distro/config/hooks/normal/0400-calamares.hook.chroot
  - Verificación documentada en VM UEFI sobre disco compartido (md5 del cargador previo conservado)
limites:
  - La configuración concreta (installEFIFallback y efiBootloaderId) pertenece a Calamares en sistemas UEFI.
  - Que la carpeta de archivos no se toque no sustituye que la persona usuaria elija «Conservar» en el particionado manual durante la instalación.
---

## Qué pertenece a DatherX y qué es transferible

- **Contexto original:** cómo funciona la partición EFI (ESP) cuando conviven dos sistemas operativos en el mismo disco.
- **Principio transferible:** cuando varios proyectos o personas comparten un recurso único, cada quien debe vivir en su propio espacio identificado y **prohibir** escribir sobre las rutas de respaldo comunes sin permiso.

## El problema real al instalar junto a otro sistema

En equipos modernos con arranque UEFI existe una sola partición común (la partición EFI, en formato FAT32) donde cada sistema operativo guarda su programa de arranque.

Además de su carpeta propia, muchas herramientas copian por defecto un archivo de respaldo en una ruta universal llamada `EFI/BOOT/BOOTX64.EFI`. Si ya tenías otro sistema instalado (por ejemplo, Windows u otro Linux) que usaba ese archivo de respaldo, sobrescribirlo puede dejarlo sin arranque o sustituir su comportamiento.

## Qué se hizo y cómo se comprobó

En el instalador de DatherX (`0400-calamares.hook.chroot`) se fijaron dos reglas:

1. **Espacio propio:** `efiBootloaderId: "DatherX_OS"`, para que todos sus archivos de arranque vivan únicamente dentro de `EFI/DatherX_OS/`.
2. **Prohibir la sobrescritura del respaldo común:** `installEFIFallback: false`, evitando tocar `EFI/BOOT/BOOTX64.EFI`.

Luego se probó una instalación real en una máquina virtual UEFI que ya tenía otro sistema en el disco:

- Antes de instalar se calculó la huella (`md5sum`) del archivo `EFI/BOOT/BOOTX64.EFI` existente.
- Se completó la instalación en modo manual montando la partición EFI sin formatear.
- Después de instalar, se comprobó que `EFI/DatherX_OS/` existía con sus archivos y que el `md5sum` de `EFI/BOOT/BOOTX64.EFI` era exactamente el mismo.

## La idea más allá de los sistemas operativos

Piensa en una biblioteca o en una libreta compartida entre materias:

- Si cada materia usa su propia carpeta o separador (`español/`, `física/`, `música/`), pueden convivir cien temas sin estorbarse.
- Si todo el mundo escribe en «la primera página libre del frente», tarde o temprano alguien borra o tapa el trabajo de otro.
- Verificar no es «creer que no lo borré»: es comprobar antes y después que el trabajo ajeno sigue idéntico.

## Cómo comprobar lo aprendido

1. En un dispositivo o carpeta compartida que uses con alguien más, identifica qué parte debería ser «espacio común» (solo lectura o reglas claras) y qué parte debería tener una carpeta por persona o proyecto.
2. Explica por qué **medir antes y después** (como comparar una suma de verificación) es más confiable que asumir que un programa «no tocó nada».
