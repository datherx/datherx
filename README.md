# DatherX

**DatherX OS** — distro Linux hecha en México, en español de México y sin licencias por equipo.

Hoy es una distro sobre Debian 13 (trixie) con escritorio XFCE, instalador gráfico y todo en español. Mañana es un sistema operativo propio con kernel nuevo — sin herencia de Linux ni de Windows. El kernel propio está en pausa hasta que la distro facture.

---

## Estado actual: 0.4.0 «Obsidiana» (publicada)

| Fase | Qué | Estado |
|---|---|---|
| **Empresa y redes** | Marca, paleta, sitio web, X y YouTube | ✅ Cerrado |
| **Distro Linux** | Debian 13 + perfil `live-build` + marca propia | ✅ 0.4.0 publicada en Archive.org · 0.3.4 como versión anterior |
| **OS propio (kernel)** | Esqueleto x86_64 para Limine | ⏸️ En pausa |

---

## Qué hay en este repositorio

| Carpeta / Archivo | Contenido |
|---|---|
| `distro/` | Perfil de `live-build`: paquetes, hooks, branding, tema de ventanas, fondo, menú de arranque. Ver [`distro/README.md`](distro/README.md). |
| `brand/` | Isotipo, logotipo, paleta ónix/oro/hueso, fondos y hoja de marca. |
| `academy/` | Fichas Markdown de DatherX Academia: `fichas/**/*.md`, `esquema.md`, `plantilla.md` y documentación interna (`vision.md`, `arquitectura.md`). |
| `tools/genera-academy.py` | Generador y validador de Academia (Python estándar, sin Node). Regenera HTML, catálogo, grafo y sitemap; `--check` valida sin escribir. |
| `tools/valida-web.py` | Valida enlaces internos, anclas, sitemap, canonical, descripciones y JSON-LD del sitio. |
| `web/` | Sitio público en GitHub Pages (incluye `web/academia/` generado con la 404 propia, `web/academy/` con redirecciones de la ruta antigua y `web/404.html` de DatherX OS, que delega las rutas de Academia). `./serve.sh` levanta `http://127.0.0.1:8080` localmente. `web/_headers` solo lo aplica Cloudflare Pages; GitHub Pages lo ignora. |
| `kernel/` | Esqueleto de kernel x86_64 para Limine. En pausa. |
| `.github/workflows/build-iso.yml` | Compila la ISO gratis en GitHub Actions (contenedor Debian 13). |
| `.github/workflows/pages.yml` | Valida y publica `web/` en GitHub Pages al hacer push a `main`. |
| `.github/workflows/academy-check.yml` | Valida las fichas y el HTML generado de Academia en pushes y pull requests. |

---

## DatherX Academia

Academia es un sistema estático de conocimiento, aprendizaje e investigación publicado en <https://datherx.github.io/datherx/academia/>. No tiene backend, cuentas ni rastreo; se lee sin JavaScript y los cuadernos personales son opcionales (viven en `localStorage`). Sigue la especificación de diseño interna `academy/vision.md` (56 secciones, no publicada como página) con el principio **algorithm-first, AI-optional**.

> **Reorganización D-013 (R2–R3 publicadas el 26-12-2026; R4 el 28-12-2026):** la navegación queda en Inicio, Aprender, Investigar, Prácticas, Laboratorios y Mi aprendizaje; la mesa de Wiki vive ahora en Investigar, las relaciones quedan en cada ficha y en `grafo.json`, Cambios curados sustituye a Línea temporal y Laboratorios enlaza a **DatherX Códice** ya publicado (`https://datherx.github.io/codice/`, 16 ejercicios de Informática Nivel 1). Explorar, Wiki, Genealogía, Conexiones y Línea temporal quedan como stubs `noindex` con enlace visible. El respaldo general v2 incluye, si existe, el avance de Códice (`datherx_codice_v1`). La auditoría, el mapa de URLs y las fases están en [`academy/diseno/reorganizacion.md`](academy/diseno/reorganizacion.md).

Los artículos fuente están en `academy/fichas/**/*.md` (**193 fichas en 15 materias** tras la nivelación cerrada el 2027-01-01: 8 fichas en cada materia no informática, 11 en Matemáticas y 78 en Informática, que sigue «en construcción» y pendiente de revisión competente y prueba con estudiantes). La auditoría CS2023 de escritorio reporta 85 de 85 KUs del CS Core cubiertos, 0 parciales y 0 ausentes; la cobertura temática completa no equivale a disciplina terminada: faltan revisión humana, prueba con estudiantes y prácticas nuevas para varios temas. El sitio incluye:

- **Inicio** (`index.html`): buscador local por texto y disciplina sobre las 193 fichas, 15 tarjetas de disciplina, ciclo de aprendizaje, principios breves y tarjeta de Laboratorios · DatherX Códice.
- **Aprender** (`aprender.html`): ruta por objetivo calculada al instante con prerrequisitos declarados, rutas por disciplina y raíces.
- **Investigar** (`investigar.html`): proceso de 10 pasos, búsqueda de tema en el índice local, editor único de investigación (validación de estados, fuentes y datos sensibles), notas libres, borradores de artículo con vista previa Markdown, descarga `.md` y apoyo de IA opcional e intercambiable que nunca verifica por sí mismo.
- **Prácticas** (`practicas.html`): catálogo de 61 prácticas guiadas de bajo riesgo, cuaderno local de prácticas y reglas de seguridad.
- **Laboratorios** (`laboratorios.html`): portada de **DatherX Códice** ya publicado, sexta entrada del menú; enlaza a <https://datherx.github.io/codice/> y explica los 16 ejercicios de Informática Nivel 1, el sandbox y la clave local `datherx_codice_v1`.
- **Mi aprendizaje** (`mi-aprendizaje.html`): mochila local única (progreso, investigaciones, prácticas, rutas, notas, borradores y, si existe, avance de Códice) y respaldo general v2 compatible con v1.
- **Cambios curados** (`cambios.html`): hitos del sitio con fecha.

La marca visible del sitio es **DatherX Academia**; la ruta pública es `/academia/`, las direcciones antiguas `/academy/` redirigen a la nueva ruta y los slugs de artículos y las claves internas `datherx_academy_*` se conservan para no romper enlaces ni datos guardados. Las rutas inexistentes de Academia muestran su propia página 404 (`web/academia/404.html`, `noindex`), inyectada desde la 404 del sitio sin cambiar la URL ni el estado HTTP; sin JavaScript se muestra la 404 de DatherX OS.

El HTML se genera con Python estándar:

```sh
python3 tools/genera-academy.py          # regenera web/academia/, JSON, redirecciones de web/academy/ y sitemap
python3 tools/genera-academy.py --check  # valida fichas, enlaces, ciclos, IDs, seguridad y HTML sincronizado
python3 tools/valida-web.py             # valida enlaces internos, sitemap, canonical y JSON-LD
node --check web/academia/academy.js     # sintaxis del JavaScript progresivo
tidy -qe web/academia/*.html web/academy/*.html  # errores de marcado HTML
```

Para añadir un artículo, copia `academy/plantilla.md`, respeta `academy/esquema.md` y ejecuta el generador y los validadores. La documentación de mantenimiento, el modelo de datos, las etapas y las limitaciones conocidas están en [`academy/arquitectura.md`](academy/arquitectura.md) (interna, sin página pública). El workflow `pages` ejecuta las validaciones antes de publicar; si algo falla, no se despliega.

**Publicación:** los cambios se integran en `main` y GitHub Pages publica `web/`. Al tocar la portada o `web/sitemap.xml`, conserva las URLs `/academia/` y el enlace a Academia: el sitemap se regenera con el generador y debe mantener las URLs actuales del sitio más las nuevas páginas de Academia.

**Sin conexión:** la ISO incluye una copia de Academia en `/usr/share/datherx/web/academy/`, accesible desde **Aprende** en el menú y desde la bienvenida. `tools/sincroniza-academy-iso.py` copia `web/academia/` al árbol de la ISO antes de construir; no se versiona. Para actualizarla, regenera Academia y vuelve a ejecutar el script.

---

## Probar la ISO

La 0.4.0 «Obsidiana» ya está publicada en [Archive.org](https://archive.org/details/datherx-os-0.4.0-obsidiana-amd64.hybrid) con su SHA-256. La 0.3.4 «Incienso» sigue disponible como versión anterior. También puedes construir y descargar la última ISO desde GitHub Actions:

1. Ve a **Actions → build-iso** en este repositorio.
2. Descarga el artefacto `datherx-os-xfce` (contiene la ISO y `SHA256SUMS.txt`).
3. Verifica la descarga:

```sh
sha256sum -c SHA256SUMS.txt
```

4. Graba a un USB (destruye su contenido):

```sh
sudo dd if=datherx-os-amd64.hybrid.iso of=/dev/sdX bs=4M status=progress oflag=sync
```

Cambia `sdX` por tu USB. Verifica con `lsblk` antes de ejecutar `dd` para no borrar el disco equivocado.

Con **Ventoy** el menú que ves es el de Ventoy; el splash de Plymouth y el escritorio sí son los de DatherX.

---

## Construir la ISO tú mismo

### En Debian o Ubuntu

```sh
sudo apt install live-build debootstrap xorriso squashfs-tools \
  dosfstools mtools grub-efi-amd64-bin syslinux-common isolinux
cd distro && ./build.sh --check
./build.sh
```

### En Arch Linux (AUR)

```sh
sudo pacman -S --needed xorriso squashfs-tools dosfstools mtools cdrtools
yay -S --needed live-build debootstrap
sudo ./build.sh
```

### Sin instalar nada localmente

Sube el repo a GitHub y el workflow `.github/workflows/build-iso.yml` compila la ISO en un contenedor Debian 13.

---

## Requisitos del sistema

- Procesador de 64 bits (x86_64)
- 2 GB de RAM (4 GB recomendados)
- 20 GB de disco libres
- USB de 4 GB o más (8 GB recomendado)
- Arranque UEFI o BIOS; Secure Boot desactivado

---

## Filosofía

- **Sin telemetría**: no medimos qué abres ni cuánto usas el equipo. La web tampoco usa cookies ni analítica.
- **Código abierto**: todo está en GitHub. Cualquiera puede revisarlo, auditarlo y contribuir.
- **Español de México**: idioma, teclado latinoamericano y zona horaria correctos desde la ISO.
- **Independencia**: sin capital de riesgo, sin intereses publicitarios, sin datos de usuarios.

---

## Licencia

El código propio de DatherX (scripts de build, hooks, marca y sitio) está bajo
**GNU General Public License v3.0 o posterior**. El texto completo está en
[`LICENSE`](LICENSE).

La ISO incluye software de Debian y de terceros con sus propias licencias; cada
paquete conserva su `copyright` en `/usr/share/doc/<paquete>/`. DatherX no
cambia esas licencias ni las sustituye.

---

## Contacto

¿Encontraste un fallo o tienes una sugerencia? [Abre un issue en GitHub](https://github.com/datherx/datherx/issues).

---

© 2026 DatherX · México · DatherX OS 0.4.0 «Obsidiana»
