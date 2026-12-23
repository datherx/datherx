---
titulo: "Compilación, despliegue y CI: de las fuentes a un artefacto verificable"
slug: compilacion-despliegue-y-ci
tipo: disciplina
disciplina: Informática
tema: Construcción reproducible, empaquetado, versionado, despliegue e integración continua
nivel: profundo
estado: verificado
fecha_revision: 2026-12-22
resumen: Cómo convertir las fuentes de un proyecto en un artefacto reproducible, por qué fijar dependencias y versiones, cómo automatizar validaciones con integración continua, cómo desplegar un sitio estático o un servicio local con mínimos privilegios y cómo comprobar que lo publicado coincide con lo construido.
prerrequisitos:
  - Haber leído Ingeniería de software, Pruebas de software y Documentación y colaboración
  - Haber leído Control de versiones y HTTP y web estática
  - Saber usar la terminal y un archivo de configuración en texto
fundamentos:
  - Un artefacto debe poder reconstruirse a partir de fuentes y versiones fijadas
  - La integración continua ejecuta validaciones automáticas sobre cada cambio
  - Separar configuración, secretos y código evita filtraciones y facilita el despliegue
  - Un despliegue seguro es repetible, verificable y reversible
  - Los permisos del pipeline y de las acciones externas son superficie de ataque
  - Publicar solo lo revisado y comparar hashes asegura que el sitio coincide con lo construido
relaciones:
  - parte_de:informatica-mapa
  - prerrequisito:ingenieria-de-software
  - prerrequisito:pruebas-de-software
  - prerrequisito:documentacion-y-colaboracion
  - prerrequisito:control-de-versiones
  - relacionado_con:http-y-web-estatica
  - relacionado_con:seguridad-en-sistemas
  - relacionado_con:proyecto-integrador-informatica
fuentes:
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Software Engineering — https://csed.acm.org/software-engineering/
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Systems Fundamentals — https://csed.acm.org/knowledge-areas/
  - GitHub Docs — «GitHub Actions» — https://docs.github.com/es/actions
  - GitHub Docs — «Quickstart para GitHub Actions» — https://docs.github.com/es/actions/writing-workflows/quickstart
  - GitHub Docs — «Using secrets in GitHub Actions» — https://docs.github.com/es/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions
  - GitHub Docs — «Security hardening for GitHub Actions» — https://docs.github.com/es/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions
  - GitHub Docs — «¿Qué es GitHub Pages?» — https://docs.github.com/es/pages/getting-started-with-github-pages/what-is-github-pages
  - GitHub Docs — «Configurar origen de publicación para GitHub Pages» — https://docs.github.com/es/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
  - GNU Make — «GNU Make Manual» — https://www.gnu.org/software/make/manual/make.html
  - Reproducible Builds — «Reproducible builds» — https://reproducible-builds.org/
  - SLSA — «Supply-chain Levels for Software Artifacts» — https://slsa.dev/
  - The Twelve-Factor App — https://12factor.net/es/
  - Semantic Versioning — «Versionado Semántico 2.0.0» — https://semver.org/lang/es/
  - Keep a Changelog — https://keepachangelog.com/es-ES/1.1.0/
  - SPDX — «Handling license info» — https://spdx.dev/learn/handling-license-info/
limites:
  - La ficha enseña fundamentos y ejemplos con Python estándar, Make y GitHub Actions; no cubre Kubernetes, infraestructura como código, contenedores en producción ni despliegues multi-región.
  - Los ejemplos de CI no se ejecutan contra un repositorio real ni usan credenciales; el workflow se valida como YAML y debe adaptarse al proyecto.
  - Un pipeline en verde no prueba que el software sea correcto ni seguro: solo que las comprobaciones configuradas pasaron.
  - La construcción reproducible perfecta exige controlar compiladores, rutas, fechas y sistema operativo; aquí se explican las condiciones mínimas y sus límites.
---

## Objetivo de aprendizaje

Al terminar podrás describir el recorrido de las fuentes al artefacto, escribir un `Makefile` con objetivos de prueba y limpieza, fijar dependencias y versiones, explicar el papel de la integración continua, redactar un workflow básico con permisos mínimos, distinguir construcción de despliegue y comprobar que un sitio estático publicado coincide con los archivos generados.

## De las fuentes al artefacto

**Construir** es transformar las fuentes (código, configuración, plantillas, recursos) en un **artefacto** que se puede ejecutar o servir: un paquete, un binario, una imagen, una carpeta de sitio estático, un archivo `.tar.gz` con su hash. **Desplegar** es poner ese artefacto en el lugar donde se usa: un servidor, un sitio estático, una máquina de práctica.

Separar construcción y despliegue tiene ventajas:

- Si la construcción es **repetible**, se puede reconstruir exactamente lo que está en producción.
- Si el artefacto se construye una vez y se promueve entre entornos, se reduce la diferencia entre lo probado y lo publicado.
- Si algo falla, se puede volver a la versión anterior y comprobar su hash.

En un proyecto Python pequeño, el «artefacto» puede ser un archivo ZIP o una carpeta con el código y un archivo de dependencias. En un sitio estático, el artefacto es la carpeta `web/` completa. En un proyecto con compilador, es el binario o paquete resultante. En todos los casos conviene saber:

1. **Qué entra:** fuentes, versiones de dependencias, recursos, licencias.
2. **Cómo se genera:** comando único, sin pasos manuales ocultos.
3. **Cómo se verifica:** pruebas, validadores, suma SHA-256.
4. **Dónde se publica:** qué archivos, con qué permisos y qué no debe subirse.

### Construcción reproducible

Una construcción es **reproducible** cuando, partiendo de las mismas fuentes y el mismo entorno declarado, produce un artefacto idéntico bit a bit o con diferencias controladas. En la práctica esto exige:

- **Fijar versiones:** `requirements.txt` con versiones exactas o un archivo de bloqueo. «Instalar la última versión» no es reproducible.
- **Fijar el entorno:** versión de Python y del sistema operativo en la documentación y en el CI.
- **Evitar rutas y fechas incrustadas:** muchas herramientas incluyen la marca de tiempo o la ruta absoluta en los paquetes; algunas aceptan `SOURCE_DATE_EPOCH` o banderas para fijarlas.
- **Ordenar entradas:** al empaquetar un directorio, un orden no determinista cambia el hash del archivo comprimido.
- **Separar lo generado de lo fuente:** no editar a mano `web/academy/*.html` si se regenera desde Markdown; se cambia la fuente y se reconstruye.
- **Registrar el proceso:** un `Makefile`, un script o un workflow que ejecuta todos los pasos, sin instrucciones sueltas en la cabeza de alguien.

El proyecto **Reproducible Builds** documenta técnicas y herramientas; para proyectos pequeños basta empezar por fijar versiones, tener un comando único de construcción y probar que dos ejecuciones seguidas dan el mismo hash del artefacto.

### Un Makefile mínimo

**Make** ejecuta recetas declaradas en un `Makefile`. Es útil como interfaz única de tareas, aunque el proyecto sea Python puro. Ejemplo:

```makefile
.PHONY: probar cobertura limpiar

probar:
	python3 -m unittest discover -s pruebas -v

cobertura:
	python3 -m coverage run -m unittest discover -s pruebas
	python3 -m coverage report -m

limpiar:
	rm -rf __pycache__ .coverage htmlcov
```

Notas importantes:

- Las líneas de las recetas se indentan con **tabulador**, no con espacios; es el error más común al copiar un Makefile.
- `.PHONY` declara objetivos que no son archivos: `probar` siempre debe ejecutarse aunque exista una carpeta llamada `probar`.
- `make probar` corre las pruebas y devuelve un código de salida distinto de cero si fallan; eso es lo que aprovecha la integración continua.
- Los comandos muestran la línea ejecutada antes de correrla; si quieres ocultarla, antepon `@` (útil para comandos como `echo`, pero puede dificultar depurar).

Puedes probar que el Makefile hace lo que dice creando una carpeta con una prueba trivial y ejecutando `make probar`; el objetivo `limpiar` debe borrar solo archivos generados, nunca fuentes ni datos.

## Versionado y empaquetado

El **versionado semántico** (`MAYOR.MENOR.PARCHE`) comunica expectativas de compatibilidad. En proyectos en desarrollo (`0.x.y`), la interfaz puede cambiar; cuando llegue a `1.0.0`, conviene asumir compromisos:

- Un cambio incompatible incrementa `MAYOR`.
- Una funcionalidad compatible incrementa `MENOR`.
- Una corrección compatible incrementa `PARCHE`.

Al publicar una versión:

1. Actualiza `CHANGELOG.md` con la fecha y los cambios agrupados.
2. Cambia la versión en los archivos que la declaren.
3. Haz commit y crea una etiqueta anotada (`git tag -a v0.4.0 -m "Versión 0.4.0"`).
4. Genera el artefacto desde esa etiqueta.
5. Calcula y publica su hash (`sha256sum archivo`), para que quien lo descargue pueda verificar que no se alteró.

No hace falta publicar artefactos si el proyecto se instala desde el repositorio; en ese caso, el commit y la etiqueta ya son la referencia. Si publicas artefactos, evita llenar el repositorio con copias binarias que se pueden reconstruir; añádelas a `.gitignore` y publícalas como *releases* o artefactos de CI.

### Dependencias y licencias

Cada dependencia es código de terceros que se ejecuta en tu proyecto: tienes que:

- **Fijar su versión** y saber por qué la usas; revisa sus avisos de seguridad antes de actualizar.
- **Conocer su licencia** y verificar que es compatible con la licencia de tu proyecto (ver [Ética, licencias y profesión](etica-licencias-y-profesion.html)).
- **Registrar la procedencia** de recursos externos (fuentes, iconos, imágenes, fragmentos de código) en un archivo de créditos o licencias.

Para biblioteca estándar de Python no hay dependencias que descargar; en proyectos con paquetes de terceros, usa un archivo de requisitos y en el CI instala solo lo necesario, sin credenciales.

## Despliegue: configuración, secretos y reversión

**Desplegar** es entregar el artefacto a quien lo usa. Tres buenas prácticas de *The Twelve-Factor App* aplican a cualquier tamaño:

- **Configuración en el entorno o archivos externos:** la misma build debe funcionar en desarrollo y práctica cambiando variables o archivos de configuración, no editando el código.
- **Secretos fuera del código:** claves, tokens y credenciales nunca se versionan; se guardan en un gestor de secretos o variables protegidas del CI, con permisos restrictivos y rotación.
- **Procesos sin estado local o con estado explícito:** si el servicio guarda datos en SQLite o archivos, define dónde y cómo se respaldan; no asumas que la máquina es efímera sin querer.

### Sitio estático

En un sitio estático, el despliegue suele ser copiar la carpeta generada al hosting (por ejemplo, una rama `gh-pages` o un flujo que publica `web/`). Antes de publicar, comprueba:

- La carpeta contiene solo lo que debe servirse: sin `.git`, sin archivos de configuración local, sin secretos ni datos personales.
- Los enlaces internos y recursos existen; los validadores del proyecto pasan.
- Las rutas funcionan en la URL pública (mayúsculas, rutas relativas y barra final).
- Hay una forma de volver atrás: el commit anterior o una etiqueta permite reconstruir la versión previa.

Para comprobar que lo servido coincide con lo construido, compara hashes: descarga unos archivos representativos y compáralos con `sha256sum` contra los locales. La caché del navegador o de un CDN puede servir una versión anterior un tiempo; para archivos estáticos se puede añadir un parámetro de versión en la URL del CSS o de los datos, como se hace en Academia con `portal.css?v=...` o `academy.css?v=...`.

### Servicio local o servidor

En un servicio local, el despliegue puede ser una unidad de `systemd --user` o un script de arranque. Cuida:

- **Permisos:** usuario sin privilegios, archivos `600`, directorios `700`, puerto local.
- **Configuración:** rutas de datos y puerto por argumentos o archivo de configuración, no hardcodeados.
- **Arranque y parada:** `Restart=on-failure`, detención limpia, sin dejar procesos huérfanos.
- **Migraciones de datos:** si el esquema cambia, escribe una migración probada y un respaldo previo; nunca borres la base para «arreglar» un despliegue.
- **Reversión:** guarda la versión anterior del paquete o del commit y comprueba que puede volver a arrancar con los datos actuales. Si el formato de datos cambió de forma incompatible, la reversión necesita también restaurar el respaldo.

No hay despliegue seguro sin **plan de vuelta atrás**. Antes de aplicar un cambio que puede fallar, escribe cómo lo detectarás y cómo lo revertirás.

## Integración continua (CI)

La **integración continua** consiste en integrar cambios pequeños con frecuencia y validar cada integración automáticamente. En la práctica: cada vez que se sube un cambio o se abre una propuesta, un servidor ejecuta las pruebas, los validadores y la construcción del artefacto. Si algo falla, el cambio no se fusiona.

Un pipeline típico de un proyecto pequeño tiene estos pasos:

1. **Obtener el código** en un entorno limpio.
2. **Preparar el entorno** con la versión de Python o herramientas declaradas.
3. **Instalar dependencias** fijadas, solo si hacen falta.
4. **Ejecutar pruebas** y validadores (en Academia: `genera-academy.py --check`, `valida-web.py`, `node --check`, `tidy`).
5. **Construir el artefacto** y guardarlo si se va a publicar.
6. **Publicar** solo si todas las validaciones pasaron y existe autorización para hacerlo.

### Ejemplo de workflow de GitHub Actions

```yaml
name: validar

on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  pruebas:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Ejecutar pruebas
        run: python3 -m unittest discover -s pruebas -v
      - name: Validar enlaces y documentos
        run: python3 herramientas/validar.py
```

Lo importante de este ejemplo no son las versiones exactas de las acciones, que deben revisarse y preferiblemente fijarse a un SHA de commit verificado, sino la estructura:

- **Disparadores claros:** se ejecuta en `push` a `main` y en propuestas de cambio.
- **Permisos mínimos:** `contents: read`; el trabajo no necesita escribir en el repositorio.
- **Entorno limpio y versión fijada:** no se asume la versión de Python de la máquina de quien programa.
- **Sin secretos** si no son necesarios; el workflow de ejemplo no los usa.
- **Un paso falla, todo falla:** el CI debe devolver error si una prueba o un validador falla, para que no se fusione un cambio roto.

El archivo va en `.github/workflows/validar.yml`. Puedes validar la sintaxis YAML localmente antes de subirlo (por ejemplo, con `yq` o un parser de YAML); aun así, la ejecución real solo se comprueba cuando corre en la plataforma. No publiques directamente desde un `pull_request` de un repositorio público sin revisar el código, ni uses `pull_request_target` con código no confiable: es una vía conocida de robo de secretos.

### Seguridad del pipeline

Los archivos de CI son código que se ejecuta con los permisos del repositorio. Buenas prácticas:

- **Permisos mínimos** en el token del workflow (`permissions: contents: read` por defecto; concede escritura solo al trabajo que la necesite).
- **Fijar acciones de terceros** a una versión o, mejor, a un SHA completo revisado; una etiqueta como `@v1` puede cambiar de contenido.
- **No ejecutar código no confiable con secretos:** separa trabajos, revisa quién puede disparar despliegues y protege las ramas principales.
- **No imprimir secretos** ni usarlos en la línea de comandos si puedes pasarlos por archivo o variable de entorno; revisa las opciones de enmascarado.
- **Revisar dependencias:** activa avisos de seguridad y actualizaciones automáticas, y revisa los cambios antes de mezclarlos.
- **Registrar artefactos y hashes:** el pipeline que construye debe publicar el artefacto y su hash; el que publica debe comprobar que coincide.

**SLSA** es un marco de niveles para la integridad de la cadena de suministro de software: describe cómo pasar de builds no verificados a builds con procedencia firmada y políticas más estrictas. Para un proyecto personal, empezar por permisos mínimos, dependencias fijadas, revisión de cambios y hashes ya aporta mucho; los niveles superiores son un horizonte.

## Un flujo completo en un proyecto pequeño

1. **Desarrollo local:** rama corta, cambios pequeños, pruebas con `make probar`.
2. **Antes de subir:** `make probar`, validadores, revisar `git diff`, confirmar que no hay secretos ni datos reales.
3. **Propuesta de cambio:** el CI ejecuta pruebas y validadores; se revisa el diff.
4. **Fusión en `main`:** solo con validaciones en verde y revisión.
5. **Construcción:** `make construir` o el generador producen el artefacto desde el commit etiquetado.
6. **Publicación:** se publica el artefacto en el destino, se comprueba con hashes y una prueba de humo (abrir la portada, pedir `/salud`, verificar un enlace).
7. **Reversión si falla:** se vuelve a la etiqueta anterior o al commit previo y se comprueba de nuevo.

Este flujo se aplica a [DatherX Academia](arquitectura.html): el sitio se genera desde Markdown, se valida con `genera-academy.py --check` y `valida-web.py`, y solo con autorización se publica; después se comparan hashes entre lo local y lo servido. El [Proyecto integrador de Informática](proyecto-integrador-informatica.html) te pide algo equivalente a pequeña escala.

## Errores frecuentes

- **No fijar versiones.** «Funciona en mi máquina» deja de ser cierto cuando una dependencia se actualiza; fija versiones y prueba la actualización de forma controlada.
- **Construir a mano y documentar pasos sueltos.** Si el proceso vive solo en la cabeza de una persona, no es reproducible; deja un comando o un Makefile.
- **Publicar la carpeta de trabajo completa.** Arrastra archivos temporales, bases de datos, `.env` o secretos; publica solo el artefacto generado.
- **Guardar secretos en el repositorio o en el CI.** Un secreto filtrado debe rotarse; no basta con borrarlo del último commit.
- **Dar permisos de escritura a todos los workflows.** Un token con permisos amplios en un workflow disparado por código externo es peligroso.
- **Usar acciones sin versión fija o de fuentes no confiables.** Revisa el origen y fija el commit o la versión.
- **CI solo para que «se vea verde».** Si el pipeline no ejecuta las pruebas o validadores que importan, no protege nada.
- **Olvidar el plan de reversión.** Un despliegue que no se puede deshacer convierte un error pequeño en una caída larga.
- **Confundir reproducibilidad con corrección.** Un build idéntico puede contener un error; la reproducibilidad asegura que sabes qué construiste, no que sea bueno.

## Cómo comprobar lo aprendido

1. Escribe los comandos para probar y limpiar tu proyecto con `make` y explica por qué usas `.PHONY`. Respuesta esperada: un `Makefile` con recetas indentadas con tabulador; `.PHONY` evita que un archivo con el nombre del objetivo impida ejecutarlo.
2. ¿Qué tres condiciones mínimas harían falta para reconstruir un proyecto Python dentro de un mes? Respuesta esperada: código en un commit o etiqueta, versiones exactas de dependencias y versión de Python (y del sistema) documentada.
3. Explica la diferencia entre construir y desplegar, y da un ejemplo de cada uno en un sitio estático. Respuesta esperada: construir es generar la carpeta `web/` desde las fuentes; desplegar es publicar esa carpeta en el hosting y verificar los archivos servidos.
4. ¿Qué revisarías antes de fusionar un cambio que modifica el workflow de CI de un repositorio público? Respuesta esperada: permisos del token, disparadores, acciones externas fijadas y revisadas, que no ejecute secretos con código no confiable, que las pruebas sean las correctas y que no publique sin autorización.
5. ¿Cómo comprobarías que el archivo publicado en un servidor es el mismo que generaste? Respuesta esperada: descargar el archivo y comparar su SHA-256 con el local, y repetir con unos archivos representativos.
6. Un despliegue falla después de actualizar el servicio. Describe un plan de reversión concreta. Respuesta esperada: detener la versión nueva, restaurar el artefacto/commit anterior (y el respaldo de datos si hubo migración incompatible), arrancar, comprobar con una prueba de humo y documentar el incidente.

Aplica lo aprendido en el [Proyecto integrador de Informática](proyecto-integrador-informatica.html), donde necesitarás un comando único de verificación y un historial de versiones. Repasa [Seguridad en sistemas](seguridad-en-sistemas.html) para el manejo de secretos y permisos.

## Preguntas para seguir explorando

- ¿Qué diferencia hay entre un archivo de requisitos con versiones exactas y un archivo de bloqueo con hashes?
- ¿Cómo afecta la zona horaria o la marca de tiempo a la reproducibilidad de un paquete?
- ¿Qué riesgos introduce una acción de GitHub de terceros en tu pipeline?
- ¿Cuándo conviene un despliegue azul-verde o canario y cuándo basta una reversión simple?
- ¿Cómo firmarías un artefacto y por qué un hash publicado en el mismo servidor no siempre basta?
