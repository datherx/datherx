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
| `web/` | Sitio público en GitHub Pages (incluye `web/academy/` generado). `./serve.sh` levanta `http://127.0.0.1:8080` localmente. `web/_headers` solo lo aplica Cloudflare Pages; GitHub Pages lo ignora. |
| `kernel/` | Esqueleto de kernel x86_64 para Limine. En pausa. |
| `.github/workflows/build-iso.yml` | Compila la ISO gratis en GitHub Actions (contenedor Debian 13). |
| `.github/workflows/pages.yml` | Valida y publica `web/` en GitHub Pages al hacer push a `main`. |
| `.github/workflows/academy-check.yml` | Valida las fichas y el HTML generado de Academia en pushes y pull requests. |

---

## DatherX Academia

Academia es un sistema estático de conocimiento, aprendizaje e investigación publicado en <https://datherx.github.io/datherx/academy/>. No tiene backend, cuentas ni rastreo; se lee sin JavaScript y los cuadernos personales son opcionales (viven en `localStorage`). Sigue la especificación de diseño interna `academy/vision.md` (56 secciones, no publicada como página) con el principio **algorithm-first, AI-optional**.

> **Reorganización en curso (D-013, 25-12-2026):** la navegación se reducirá a Inicio, Aprender, Investigar, Prácticas y Mi aprendizaje; la mesa de Wiki pasa a Investigar, las relaciones quedan en cada ficha, Línea temporal se sustituye por Cambios y Laboratorios se reserva para DatherX Códice. La auditoría, el mapa de URLs y las fases están en [`academy/diseno/reorganizacion.md`](academy/diseno/reorganizacion.md). R1 (corrección de Aprender) está aplicada en local; R2–R4 están pendientes de ejecución y revisión, sin publicar.

Los artículos fuente están en `academy/fichas/**/*.md`. El sitio incluye:

- **Explorar** (`explorar.html`): catálogo filtrable e índice de conceptos.
- **Wiki** (`wiki.html`): tabla completa filtrable y ordenable con marcas locales, disciplinas, estados, procedencia, búsqueda en el índice local y flujo guiado **tema no documentado → investigación → borrador propuesto** (validación de estados, fuentes y datos sensibles, pegado desde portapapeles y enlaces de búsqueda externa que solo se abren por clic). Incluye mesa de trabajo para notas libres, importar una investigación guardada y armar un borrador con la estructura de `academy/plantilla.md`, vista previa Markdown, copia/descarga `.md` y exportación JSON. Todo lo local vive solo en el navegador y un apoyo de IA es opcional, intercambiable y nunca verifica por sí mismo.
- **Genealogía** (`genealogia.html`): raíces, ramas y cruces entre disciplinas.
- **Conexiones** (`conexiones.html`): relaciones tipadas del grafo.
- **Línea temporal** (`linea-temporal.html`): fechas de revisión e historial en Git.
- **Aprender** (`aprender.html`): rutas calculadas con prerrequisitos declarados.
- **Investigar** (`investigar.html`) y **Laboratorios** (`laboratorios.html`): método y cuadernos locales; Investigar comparte con la Wiki las investigaciones guardadas y sus estados.
- **Mi aprendizaje** (`mi-aprendizaje.html`): progreso, investigaciones, laboratorios, notas y borradores de la Wiki, y respaldo JSON.
- **Arquitectura** (`arquitectura.html`): estado real, pruebas y limitaciones.

La marca visible del sitio es **DatherX Academia**; las rutas `/academy/`, los slugs de artículos y las claves internas `datherx_academy_*` se conservan para no romper enlaces ni datos guardados.

El HTML se genera con Python estándar:

```sh
python3 tools/genera-academy.py          # regenera web/academy/, catálogo, grafo, rutas, experiencias, índice local y sitemap
python3 tools/genera-academy.py --check  # valida fichas, enlaces, ciclos, IDs, seguridad y HTML sincronizado
python3 tools/valida-web.py             # valida enlaces internos, sitemap, canonical y JSON-LD
node --check web/academy/academy.js      # sintaxis del JavaScript progresivo
tidy -qe web/academy/*.html              # errores de marcado HTML
```

Para añadir un artículo, copia `academy/plantilla.md`, respeta `academy/esquema.md` y ejecuta el generador y los validadores. La arquitectura, el modelo de datos, las etapas y las limitaciones conocidas están en [`academy/arquitectura.md`](academy/arquitectura.md). El workflow `pages` ejecuta las validaciones antes de publicar; si algo falla, no se despliega.

**Publicación:** los cambios se integran en `main` y GitHub Pages publica `web/`. Al tocar la portada o `web/sitemap.xml`, conserva las URLs `/academy/` y el enlace a Academia: el sitemap se regenera con el generador y debe mantener las URLs actuales del sitio más las nuevas páginas de Academia.

**Sin conexión:** la ISO incluye una copia de Academia en `/usr/share/datherx/web/academy/`, accesible desde **Aprende** en el menú y desde la bienvenida. `tools/sincroniza-academy-iso.py` la copia al árbol de la ISO antes de construir; no se versiona. Para actualizarla, regenera Academia y vuelve a ejecutar el script.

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
