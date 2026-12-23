---
titulo: "Práctica — sesión segura en la terminal"
slug: practica-terminal-segura
tipo: practica
disciplina: Informática
tema: Archivos, permisos, redirección, tuberías y limpieza en carpeta temporal
nivel: inicial
estado: verificado
fecha_revision: 2026-12-22
resumen: Sesión guiada en una carpeta temporal para crear, copiar, mover y borrar archivos, comprobar permisos, separar errores de salida y encadenar comandos con tuberías sin tocar archivos personales.
prerrequisitos:
  - Haber leído Terminal y archivos
  - Tener acceso a una terminal Linux en una VM, contenedor o sesión en vivo desechable
fundamentos:
  - Una carpeta temporal aislada evita dañar archivos reales durante el aprendizaje
  - Las rutas se verifican antes de copiar, mover o borrar
  - Los permisos se leen en grupos de dueño, grupo y otros
  - La salida estándar y el error estándar son flujos distintos
  - Las tuberías combinan comandos pequeños para resolver una tarea
relaciones:
  - prerrequisito:terminal-y-archivos
  - aplicacion_de:terminal-y-archivos
  - aplicacion_de:representacion-de-datos
  - parte_de:informatica-mapa
  - relacionado_con:laboratorio-aislado-verificacion
  - relacionado_con:proyecto-nivel-1
fuentes:
  - MIT — The Missing Semester of Your CS Education 2020: «Course overview + the shell» — https://missing.csail.mit.edu/2020/course-shell/
  - MIT — The Missing Semester of Your CS Education 2020: «Command-line environment» — https://missing.csail.mit.edu/2020/command-line/
  - Matthews, Newhall y Webb — Dive into Systems, «Command Line Basics» — https://diveintosystems.org/book/Appendix2/cmdln_basics.html
  - Matthews, Newhall y Webb — Dive into Systems, «I/O Redirection» — https://diveintosystems.org/book/Appendix2/ioredirect.html
  - Matthews, Newhall y Webb — Dive into Systems, «Pipes» — https://diveintosystems.org/book/Appendix2/pipe.html
  - Matthews, Newhall y Webb — Dive into Systems, «Viewing and Changing File Permissions» — https://diveintosystems.org/book/Appendix2/chmod.html
  - GNU Project — GNU Coreutils Manual: «wc: Print newline, word, and byte counts» — https://www.gnu.org/software/coreutils/manual/html_node/wc-invocation.html
limites:
  - Práctica de bajo riesgo: se hace en una carpeta temporal nueva y no usa sudo, datos personales ni archivos del sistema.
  - No cubre administración de usuarios, paquetes, servicios, cortafuegos ni endurecimiento de seguridad.
  - Los códigos de salida y mensajes exactos pueden variar ligeramente entre distribuciones y versiones de coreutils.
  - No sustituye una sesión de laboratorio supervisada ni enseña a recuperar archivos borrados (en la terminal no hay papelera).
---

## Qué vas a practicar

Vas a recorrer una sesión corta de terminal dentro de una carpeta temporal propia: crear un árbol de notas, copiar y mover archivos, provocar un error controlado, encadenar tuberías, probar permisos de un script y limpiar de forma verificada. El objetivo es que cada comando tenga una razón y que nunca borres algo sin comprobar antes la ruta.

Esta práctica aplica [Terminal y archivos](terminal-y-archivos.html) y se apoya en el aislamiento de [Laboratorio aislado](laboratorio-aislado-verificacion.html).

## Materiales y nivel de riesgo

- Una VM, un contenedor o una terminal Linux desechable. También sirve una carpeta temporal en tu equipo, pero la VM es más segura para experimentar.
- Un editor de texto no es obligatorio: todo se puede escribir con `printf`.
- **Nivel de riesgo: bajo**, siempre que trabajes en `/tmp/practica-terminal-<tu-id>` y no uses `sudo`.
- No uses archivos personales, fotos, documentos ni configuraciones del sistema. No ejecutes los comandos en `~` ni en `/`.

## Preparar la carpeta aislada

Abre una terminal y escribe:

```sh
taller="/tmp/practica-terminal-$(id -u)"
printf 'Carpeta de práctica: %s\n' "$taller"
mkdir -p "$taller"
cd "$taller"
pwd
```

`pwd` debe mostrar una ruta que empiece con `/tmp/practica-terminal-`. Si no es así, detente y revisa antes de seguir. Comprueba que la variable no está vacía:

```sh
[ -n "$taller" ] && echo "Variable OK"
```

## Parte 1: crear, copiar y mover

1. Crea la estructura de notas y escribe un archivo de dos líneas:

```sh
mkdir -p notas/borradores proyectos
printf 'linea uno\nlinea dos\n' > notas/nota.txt
wc -l notas/nota.txt
```

El resultado debe ser `2 notas/nota.txt`.

2. Copia el archivo a `borradores` y luego muévelo a `notas`:

```sh
cp notas/nota.txt notas/borradores/copia.txt
mv notas/borradores/copia.txt notas/copia.txt
ls -l notas
```

Deben aparecer `nota.txt`, `copia.txt` y la carpeta `borradores`. El archivo ya no está en `borradores`: lo moviste. Comprueba con `ls notas/borradores` que está vacía.

3. Muestra el contenido con `cat notas/nota.txt` y comprueba que ambas líneas siguen ahí.

## Parte 2: separar salida y errores

1. Provoca un error controlado intentando listar un archivo que no existe:

```sh
ls notas/no-existe.txt > salida.txt 2> errores.txt
echo "código de salida: $?"
```

2. Comprueba dónde quedó cada cosa:

```sh
wc -c salida.txt
wc -l errores.txt
cat errores.txt
```

Resultado esperado: `salida.txt` pesa 0 bytes y `errores.txt` tiene 1 línea con el aviso de que el archivo no existe. El código de salida es distinto de 0 (normalmente 2). Eso demuestra que el error no se mezcló con la salida normal.

3. Prueba una redirección de entrada y una de agregar:

```sh
printf 'linea tres\n' >> notas/nota.txt
wc -l notas/nota.txt
wc -l < notas/nota.txt
```

Ambos deben mostrar 3. `>>` agregó sin borrar lo anterior; `<` mandó el archivo como entrada estándar de `wc`. Piensa qué habría pasado si usaras `>` en lugar de `>>`.

## Parte 3: tuberías

Crea una lista de frutas y responde las preguntas con tuberías de una línea:

```sh
printf 'banana\nmanzana\npera\nmanzana\n' > frutas.txt
```

1. Muestra las dos primeras frutas ordenadas alfabéticamente:
   ```sh
   sort frutas.txt | head -n 2
   ```
   Debe mostrar `banana` y `manzana`.

2. Cuenta cuántas frutas distintas hay:
   ```sh
   sort frutas.txt | uniq | wc -l
   ```
   Resultado esperado: 3.

3. Encuentra la fruta que más aparece y cuántas veces:
   ```sh
   sort frutas.txt | uniq -c | sort -nr | head -n 1
   ```
   Debe mostrar `2 manzana`.

4. Cuenta cuántas líneas empiezan con `m`:
   ```sh
   grep '^m' frutas.txt | wc -l
   ```
   Resultado esperado: 2.

Anota qué hace cada comando de la tubería. Si quitas un tramo, ¿el resultado cambia?

## Parte 4: permisos y script

1. Crea un script pequeño y dale permisos solo para el dueño:

```sh
printf '#!/bin/sh\necho "Hola desde el script"\n' > saludo.sh
chmod 700 saludo.sh
ls -l saludo.sh
./saludo.sh > hola.txt
cat hola.txt
```

`ls -l` debe mostrar permisos que empiezan con `-rwx------`. El script imprime `Hola desde el script` y esa salida se guarda en `hola.txt`.

2. Quita permisos de ejecución y comprueba que falla:

```sh
chmod 644 saludo.sh
ls -l saludo.sh
./saludo.sh 2> permiso.txt
echo "código: $?"
cat permiso.txt
```

Los permisos ahora son `-rw-r--r--`; el código de salida es distinto de 0 (normalmente 126) y `permiso.txt` contiene un aviso de permiso denegado. Explica por qué antes funcionaba y ahora no.

3. Restaura el permiso de ejecución y confirma que vuelve a funcionar:

```sh
chmod 700 saludo.sh
./saludo.sh
```

## Parte 5: limpieza verificada

Antes de borrar, comprueba dónde estás y qué carpeta vas a eliminar:

```sh
cd /tmp
printf 'Se borrará: %s\n' "$taller"
```

La ruta impresa debe empezar con `/tmp/practica-terminal-`. Si está vacía o es otra, **no borres nada**. Si es correcta, usa esta comprobación:

```sh
case "$taller" in
  /tmp/practica-terminal-[0-9]*) rm -r -- "$taller" ;;
  *) echo "Ruta inesperada; no se borra nada." ;;
esac
[ -d "$taller" ] && echo "Aún existe" || echo "Limpieza OK"
```

Debe aparecer `Limpieza OK`. El patrón `case` evita borrar si la variable se vació o apunta a otro sitio. En una terminal real no hay papelera: la verificación es parte de la práctica.

## Evidencia y autoevaluación

Guarda una salida o captura de cada parte y completa una tabla como esta:

| Parte | Evidencia | ¿Coincidió con lo esperado? |
|---|---|---|
| 1. Archivos | salida de `ls -l notas` | |
| 2. Flujos | `wc -c salida.txt`, `wc -l errores.txt` | |
| 3. Tuberías | 4 salidas de las tuberías | |
| 4. Permisos | `ls -l saludo.sh`, `hola.txt`, `permiso.txt` | |
| 5. Limpieza | salida de la comprobación final | |

| Criterio | Puntos |
|---|---:|
| Creaste y moviste archivos sin salir de la carpeta temporal | 20 |
| Separaste salida y errores y explicaste por qué | 20 |
| Cuatro tuberías correctas con explicación breve | 25 |
| Permisos `700` y `644` comprobados y explicados | 20 |
| Limpieza verificada y evidencia completa | 15 |
| **Total** | **100** |

Aprueba con 70 o más y con la limpieza confirmada. Puedes registrar tus observaciones en [Laboratorios](laboratorios.html).

## Errores frecuentes

- **Trabajar en `~` o en `/`.** Usa solo la carpeta temporal; si `pwd` no empieza con `/tmp/practica-terminal-`, detente.
- **Borrar antes de comprobar.** Revisa `pwd`, la variable y el patrón antes de `rm -r`.
- **Olvidar las comillas en `"$taller"`.** Si la ruta tuviera espacios o la variable estuviera vacía, el comando cambiaría de significado.
- **Pensar que `2>` guarda también la salida normal.** `2>` redirige solo errores; la salida normal sigue en la terminal si no la rediriges.
- **Confundir `>` con `>>`.** `>` sobrescribe; `>>` agrega.
- **Usar `chmod 777` para «arreglar» permisos.** Es innecesariamente inseguro; aquí usamos `700` y `644`.
- **Creer que borrar con `rm` es reversible.** No hay papelera ni `deshacer` en la terminal.

## Preguntas para seguir explorando

- ¿Qué otro comando usarías para ver las últimas líneas de `notas/nota.txt`?
- ¿Por qué `wc -l < archivo` no muestra el nombre del archivo y `wc -l archivo` sí?
- ¿Qué diferencia hay entre `chmod 600`, `644` y `700` para un archivo que solo tú debes leer?
- ¿Cómo comprobarías que una tubería no está ocultando un error del primer comando?

Cuando termines, puedes avanzar a [Control de versiones](control-de-versiones.html) o aplicar lo aprendido en el [Proyecto de Nivel 1](proyecto-nivel-1.html).
