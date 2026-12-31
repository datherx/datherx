---
titulo: "Control de versiones con Git: historial, ramas y recuperación"
slug: control-de-versiones
tipo: disciplina
disciplina: Informática
tema: Git local, staging, commits, ramas, fusión y deshacer cambios
nivel: inicial
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo usar Git en local para registrar la evolución de un proyecto, comparar cambios, trabajar en ramas y recuperar una versión anterior sin depender de la nube.
prerrequisitos:
  - Haber usado una terminal y saber moverte entre directorios
  - Entender qué es un archivo y una carpeta
fundamentos:
  - Un commit es una instantánea identificada por un hash, con autor, mensaje y padres
  - El área de preparación (staging) permite elegir qué entra en el siguiente commit
  - Las ramas son punteros móviles a commits; fusionar integra historiales
  - Los cambios locales se pueden comparar, restaurar y deshacer con cuidado
  - Un repositorio local no se publica solo; compartir requiere un remoto explícito
relaciones:
  - parte_de:informatica-mapa
  - prerrequisito:terminal-y-archivos
  - relacionado_con:dos-versiones-mismo-archivo
  - fundamenta:proyecto-nivel-1
  - relacionado_con:documentacion-y-colaboracion
  - relacionado_con:compilacion-despliegue-y-ci
  - relacionado_con:ingenieria-de-software

fuentes:
  - Chacon y Straub — Pro Git (2.ª edición), «Fundamentos de Git: Obteniendo un repositorio Git» — https://git-scm.com/book/es/v2/Fundamentos-de-Git-Obteniendo-un-repositorio-Git
  - Chacon y Straub — Pro Git (2.ª edición), «Fundamentos de Git: Guardando cambios en el Repositorio» — https://git-scm.com/book/es/v2/Fundamentos-de-Git-Guardando-cambios-en-el-Repositorio
  - Chacon y Straub — Pro Git (2.ª edición), «Fundamentos de Git: Deshacer Cosas» — https://git-scm.com/book/es/v2/Fundamentos-de-Git-Deshacer-Cosas
  - Chacon y Straub — Pro Git (2.ª edición), «Ramificaciones en Git: ¿Qué es una rama?» — https://git-scm.com/book/es/v2/Ramificaciones-en-Git-%c2%bfQu%c3%a9-es-una-rama%3F
  - Chacon y Straub — Pro Git (2.ª edición), «Ramificaciones en Git: Flujos de Trabajo Ramificados» — https://git-scm.com/book/es/v2/Ramificaciones-en-Git-Flujos-de-Trabajo-Ramificados
  - MIT — The Missing Semester of Your CS Education 2020: «Version control (Git)» — https://missing.csail.mit.edu/2020/version-control/
limites:
  - Cubre Git local y una introducción a remotos; GitHub, GitLab, pull requests y la integración continua se presentan en Documentación y colaboración y Compilación, despliegue y CI.
  - El rebase se explica como idea y comando básico; no cubre reescritura avanzada de historial, rebase interactivo, submodules ni administración de servidores Git.
  - Las reglas de configuración y las rutas de archivos pueden variar según el sistema; los ejemplos usan una carpeta temporal de práctica.
  - Git no cifra el repositorio ni los archivos: no guardes contraseñas, tokens ni datos personales en un repositorio que pueda publicarse.
---

## Objetivo de aprendizaje

Al terminar podrás inicializar un repositorio local, revisar el estado, preparar y hacer commits con mensajes claros, comparar versiones, crear una rama, fusionarla y deshacer un cambio sin perder trabajo importante. También sabrás distinguir lo que queda solo en tu equipo de lo que se comparte con un remoto.

## Qué resuelve Git

Sin control de versiones, es común terminar con archivos como `tarea_final_v2_buena_ahora_si.txt` y no saber qué cambió entre uno y otro. Git guarda **instantáneas** del proyecto a lo largo del tiempo, llamadas *commits*, y te permite:

- Ver qué cambió, cuándo y en qué archivo.
- Volver a una versión anterior sin copias manuales.
- Probar una idea en una rama aparte sin romper la principal.
- Trabajar con otras personas sin pisar sus cambios.

Git es distribuido: cada clon tiene historial completo y puedes trabajar sin conexión. Enviar cambios a un servidor (GitHub, GitLab u otro) es un paso separado que se hace con `push`.

La ficha [Dos versiones del mismo archivo](dos-versiones-mismo-archivo.html) ya mostró por qué guardar copias manuales no basta cuando se trabaja en serio; Git automatiza ese problema.

## Configurar identidad e iniciar

Antes del primer commit, Git necesita saber quién eres. Esta configuración es local para tu usuario del sistema; en una VM de práctica puedes usar datos inventados.

```sh
git config --global user.name "Tu Nombre"
git config --global user.email "tu-correo@example.invalid"
git config --global init.defaultBranch main
```

Para comprobar la configuración:

```sh
git config --list
```

Crea una carpeta temporal de práctica e inicia un repositorio:

```sh
mkdir -p /tmp/practica-git
cd /tmp/practica-git
git init -b main
git status
```

`git init` crea una carpeta oculta `.git` que guarda toda la historia del repositorio. Si borras `.git`, el proyecto queda sin historial; si copias toda la carpeta, copias también el historial.

## El ciclo básico: modificar, preparar, confirmar

Git tiene tres zonas principales:

| Zona | Qué contiene |
|---|---|
| Directorio de trabajo | los archivos que editas |
| Área de preparación (*staging*) | los cambios que entrarán en el próximo commit |
| Repositorio | los commits ya guardados en `.git` |

El ciclo se repite:

```sh
printf 'Primera entrada del diario\n' > diario.txt
git status
git add diario.txt
git commit -m "Agrega primera entrada del diario"
```

- `git status` muestra archivos nuevos, modificados o preparados. Úsalo a menudo.
- `git add archivo` marca el archivo para el siguiente commit. `git add .` agrega todo el contenido modificado del directorio actual; revisa antes con `git status` para no incluir basura.
- `git commit -m "mensaje"` guarda la instantánea.

Un buen mensaje de commit dice **qué** cambia y, si no es obvio, **por qué**. «Arregla» no informa nada; «Corrige el cálculo de IVA cuando el precio es cero» sí. En imperativo o presente es lo habitual.

Si quieres ver el historial:

```sh
git log --oneline --graph --decorate
```

Cada línea muestra el hash corto, el mensaje y, con `--decorate`, dónde apuntan las ramas y `HEAD`.

## Modificar y comparar

Haz un cambio en `diario.txt`:

```sh
printf 'Segunda entrada del diario\n' >> diario.txt
git diff
```

`git diff` muestra los cambios del directorio de trabajo que **aún no** están preparados. Una vez que haces `git add`, ese cambio ya no aparece en `git diff` normal sino en `git diff --staged`. Antes de confirmar, revisa ambos para no incluir algo por accidente.

```sh
git add diario.txt
git diff --staged
git commit -m "Agrega segunda entrada del diario"
```

## Deshacer cambios con cuidado

Git permite deshacer en distintos puntos, y cada comando tiene un efecto diferente. Distingue primero si el cambio ya está en un commit o no.

**Descartar cambios no preparados de un archivo** (se pierden):

```sh
git restore diario.txt
```

**Quitar un archivo del área de preparación sin perder sus cambios:**

```sh
git restore --staged diario.txt
```

**Corregir el último commit** (por ejemplo, olvidaste un archivo o el mensaje estaba mal):

```sh
git add archivo-olvidado.txt
git commit --amend -m "Mensaje corregido"
```

`--amend` reescribe el último commit. Evítalo si ese commit ya lo compartiste con otras personas, porque cambia su hash y complica la fusión.

**Ver qué hizo un commit y recuperar un archivo de una versión anterior:**

```sh
git log --oneline
git show HASH
git restore --source=HASH -- diario.txt
```

**Revertir un commit ya existente creando uno nuevo que deshace sus cambios:**

```sh
git revert HASH
```

`revert` es más seguro que borrar historia cuando el proyecto ya se comparte. `git reset --hard` existe, pero descarta cambios de forma agresiva; no lo uses hasta entenderlo bien y nunca en un repositorio con trabajo sin respaldo.

## Ramas y fusión

Una **rama** es un nombre que apunta a un commit y se mueve con cada nuevo commit. La rama principal suele llamarse `main`. Crear una rama no duplica la carpeta: solo crea otro puntero.

```sh
git switch -c experimento
printf 'Nota del experimento\n' > experimento.txt
git add experimento.txt
git commit -m "Prueba una idea en una rama"
git switch main
```

En `main` el archivo `experimento.txt` ya no aparece, porque el commit vive solo en `experimento`. Puedes volver a `experimento` con `git switch experimento`.

Para integrar el experimento en `main`:

```sh
git switch main
git merge experimento
```

Si `main` no cambió desde que creaste la rama, la fusión avanza el puntero (*fast-forward*). Si ambas ramas tienen commits nuevos, Git intenta combinar los cambios; si dos ramas modificaron la misma línea, se produce un **conflicto** que debes resolver a mano: Git marca el archivo con `<<<<<<<`, `=======` y `>>>>>>>`, editas para dejar el resultado correcto, haces `git add` y terminas con `git commit`.

Buenas prácticas al fusionar:

- Crea una rama por tema o experimento; no mezcles cambios no relacionados en el mismo commit.
- Vuelve a `main` y actualízala antes de fusionar si trabajas con más personas.
- Prueba el resultado **después** de fusionar; que no haya conflictos no significa que el código funcione.

## Rebase y estrategias de ramas

Hay dos formas de integrar una rama. La **fusión** (*merge*) conserva la historia real y crea un commit de unión cuando hace falta. El **rebase** reaplica los commits de una rama sobre otra base, como si se hubieran escrito después:

```sh
git switch experimento
git rebase main
```

Si no hay conflictos, los commits de `experimento` se reescriben (con nuevos hashes) encima de `main`; si los hay, se resuelven uno por uno con `git add` y `git rebase --continue`. El resultado es una historia lineal y fácil de leer. La regla de oro: **no reescribas commits que ya compartiste** (una rama publicada que otros tienen); si lo haces, los demás tendrán que reconciliar historias divergentes. El rebase es para limpiar tu rama local antes de integrarla, no para reescribir `main`.

Las **estrategias de ramas** responden a cómo se organiza el trabajo:

| Estrategia | Cómo funciona | Ventaja | Costo |
|---|---|---|---|
| Trunk-based (*desarrollo basado en tronco*) | Todos integran a `main` con ramas muy cortas (horas o días), a menudo con *feature flags* | Integración continua real, menos conflictos | Disciplina de pruebas y despliegue; requiere equipos maduros |
| GitHub flow | Una rama por cambio, pull request, revisión y fusión a `main` desplegable | Simple, revisión visible | Ramas que viven demasiado se desactualizan |
| Git flow | Ramas `main`, `develop`, `feature/*`, `release/*`, `hotfix/*` | Ordena versiones programadas | Pesado para equipos pequeños o despliegue continuo |

Un **feature flag** (bandera de funcionalidad) es una condición en el código que activa o desactiva una función sin desplegar otra versión; permite integrar cambios incompletos a `main` sin mostrarlos. Requiere limpiar banderas viejas para que no se acumulen. Cualquiera que sea la estrategia, lo importante es que las ramas sean **cortas**, que `main` siempre pase las pruebas y que los cambios se integren pronto: una rama de meses es un conflicto garantizado. Un ayudante útil es `git log --oneline --graph --all` para visualizar la historia y `git fetch --prune` para borrar referencias remotas eliminadas.

## Archivos que no deben entrar

Algunos archivos no deben guardarse en Git: credenciales, claves, archivos temporales, entornos virtuales o resultados generados que se pueden reconstruir. Para eso existe un archivo `.gitignore` en la raíz del repositorio:

```gitignore
__pycache__/
*.pyc
.env
salida/
```

Aun si agregas un archivo a `.gitignore` después, si ya estaba rastreado Git lo seguirá viendo; hay que quitarlo del índice con `git rm --cached archivo` (sin borrar tu copia local). Un archivo ignorado no queda protegido ni cifrado: simplemente Git no lo registra. Si alguna vez subes una contraseña a un remoto público, considérala comprometida y cámbiala; borrar el commit no basta porque puede quedar en otros clones.

## Remotos: solo cuando quieras compartir

Hasta aquí todo es local. Para compartir se agrega un remoto y se sube una rama:

```sh
git remote add origin URL_DEL_REPOSITORIO
git push -u origin main
```

`origin` es solo un alias para la URL. `git clone URL` trae un repositorio completo con su historial. Antes de hacer `push` por primera vez, revisa `git log`, `git status` y `.gitignore`; en las prácticas de esta ruta no se publica nada en internet.

## Errores frecuentes

- **Hacer commit de todo sin revisar.** Revisa `git status` y `git diff --staged`; `git add .` puede incluir archivos temporales o secretos.
- **No configurar identidad.** Git no deja confirmar sin `user.name` y `user.email`; la configuración global es la forma rápida en una VM de práctica.
- **Confundir `git restore` con `git restore --staged`.** El primero descarta cambios del directorio; el segundo solo saca del área de preparación.
- **Usar `--amend` o `reset` en commits compartidos.** Reescribe historia que otros ya tienen; usa `revert` para deshacer de forma pública y segura.
- **Trabajar siempre en `main`.** Para experimentos, crea una rama; así puedes descartar sin ensuciar la línea principal.
- **Creer que un conflicto es un error fatal.** Es una situación normal cuando dos cambios tocan lo mismo; se resuelve editando y confirmando.
- **Subir contraseñas o tokens.** Git no los cifra ni los borra del historial por sí solo.
- **Olvidar que `git commit` solo guarda lo preparado.** Si modificas un archivo después de `git add`, el nuevo cambio queda fuera del commit hasta que vuelvas a prepararlo.

## Cómo comprobar lo aprendido

1. En `/tmp/practica-git`, crea un repositorio, configura identidad de prueba y haz un primer commit con `diario.txt`. Luego agrega una segunda línea, revisa `git diff`, prepara y confirma. Muestra `git log --oneline`.
2. Modifica `diario.txt` sin hacer `git add`. Ejecuta `git restore diario.txt` y explica qué pasó y si se podía recuperar después.
3. Crea una rama `experimento`, agrega `experimento.txt` y confirma. Vuelve a `main` y comprueba con `ls` que el archivo no está. Fusiona la rama y verifica que ahora sí aparece.
4. Prepara un cambio y luego ejecuta `git restore --staged diario.txt`. Comprueba con `git status` que el archivo sigue modificado pero ya no está preparado.
5. Escribe un `.gitignore` que ignore `*.tmp` y comprueba con `git status` que un archivo `prueba.tmp` no aparece. Explica por qué un archivo ignorado no está protegido.

## Preguntas para seguir explorando

- ¿Por qué un commit tiene un hash y qué cambia si reescribes un commit anterior?
- ¿Qué diferencia hay entre fusionar sin conflictos y fusionar con conflictos? ¿Qué implica cada caso?
- ¿Cuándo usarías una rama nueva y cuándo un commit directo en `main`?
- ¿Qué riesgos tiene publicar un repositorio público sin revisar antes lo que contiene?

## Nivel de riesgo y límites

Riesgo bajo en una carpeta temporal de práctica con identidad inventada. No publiques nada en un remoto sin revisar antes el contenido. Si quieres practicar todo el flujo, el [Proyecto de Nivel 1](proyecto-nivel-1.html) pide entregar un repositorio local con historial y pruebas; la práctica de terminal te ayuda a preparar el entorno seguro.
