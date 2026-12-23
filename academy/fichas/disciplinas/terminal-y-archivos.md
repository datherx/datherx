---
titulo: "Terminal y archivos: rutas, permisos y flujos estándar"
slug: terminal-y-archivos
tipo: disciplina
disciplina: Informática
tema: Rutas, comandos de archivos, permisos, redirección y tuberías
nivel: inicial
estado: verificado
fecha_revision: 2026-12-22
resumen: Cómo moverte por el sistema de archivos, crear y borrar archivos con cuidado, entender los permisos y combinar comandos con redirecciones y tuberías dentro de un entorno de práctica.
prerrequisitos:
  - Tener acceso a una terminal Linux en una máquina virtual, contenedor o sesión en vivo desechable
  - No se requiere experiencia previa con la línea de comandos
fundamentos:
  - El sistema de archivos es un árbol que cuelga de la raíz /
  - Una ruta absoluta empieza en /; una relativa se interpreta desde el directorio actual
  - Cada archivo pertenece a un usuario y un grupo, y tiene permisos de lectura, escritura y ejecución
  - Los flujos estándar permiten separar salida normal, errores y entrada
  - Las tuberías conectan la salida de un comando con la entrada de otro
relaciones:
  - parte_de:informatica-mapa
  - prerrequisito:investigar-y-verificar
  - relacionado_con:primer-programa-python
  - fundamenta:practica-terminal-segura
fuentes:
  - MIT — The Missing Semester of Your CS Education 2020: «Course overview + the shell» — https://missing.csail.mit.edu/2020/course-shell/
  - MIT — The Missing Semester of Your CS Education 2020: «Command-line environment» — https://missing.csail.mit.edu/2020/command-line/
  - Matthews, Newhall y Webb — Dive into Systems, Apéndice 2 «Using Unix» — https://diveintosystems.org/book/Appendix2/index.html
  - Matthews, Newhall y Webb — Dive into Systems, «Command Line Basics» — https://diveintosystems.org/book/Appendix2/cmdln_basics.html
  - Matthews, Newhall y Webb — Dive into Systems, «I/O Redirection» — https://diveintosystems.org/book/Appendix2/ioredirect.html
  - GNU Project — GNU Coreutils Manual: «wc: Print newline, word, and byte counts» — https://www.gnu.org/software/coreutils/manual/html_node/wc-invocation.html
  - GNU Project — GNU Coreutils Manual: «File permissions» — https://www.gnu.org/software/coreutils/manual/html_node/File-permissions.html
limites:
  - Se enfoca en Linux con shell Bash o compatible; otros sistemas usan rutas, permisos y comandos distintos.
  - No cubre administración del sistema, instalación de paquetes, usuarios, servicios ni endurecimiento de seguridad.
  - Los ejemplos se hacen en una carpeta temporal de práctica, no en archivos personales ni en el sistema real.
  - Los permisos UNIX son más amplios que lo visto aquí: no cubre ACL, atributos extendidos ni SELinux/AppArmor.
---

## Objetivo de aprendizaje

Al terminar podrás orientarte por el sistema de archivos con rutas claras, crear una carpeta de trabajo aislada, copiar y mover archivos, borrar de forma segura, explicar qué significa un permiso como `rwxr-xr-x`, redirigir la salida y encadenar comandos con tuberías.

## La terminal y el directorio actual

La **terminal** abre una sesión con un shell, normalmente Bash en Linux. El shell lee comandos, los ejecuta y muestra el resultado. El símbolo `$` al inicio de la línea es el prompt; no se escribe.

Cuando abres una terminal estás parado en un **directorio actual**. Los comandos que usan rutas relativas se interpretan desde ahí.

```sh
pwd        # muestra el directorio actual
whoami     # muestra tu usuario
ls         # lista el contenido del directorio actual
```

`pwd` significa *print working directory*. Si ejecutas `ls -la`, ves también archivos ocultos que empiezan con punto y más detalles como permisos, dueño, tamaño y fecha.

## Rutas absolutas y relativas

El sistema de archivos forma un árbol que empieza en la raíz `/`. Una **ruta absoluta** empieza con `/`, por ejemplo `/usr/bin/python3`. Una **ruta relativa** se interpreta desde el directorio actual, por ejemplo `notas/tarea.txt`.

| Símbolo | Significado |
|---|---|
| `.` | el directorio actual |
| `..` | el directorio padre |
| `~` | tu directorio personal |
| `/` | la raíz del sistema |

Prueba a moverte:

```sh
cd ~          # vuelve a tu directorio personal
cd ..         # sube un nivel
cd -          # vuelve al directorio anterior
```

En una VM o contenedor de práctica, crea una zona de trabajo temporal:

```sh
mkdir -p /tmp/practica-terminal
cd /tmp/practica-terminal
pwd
```

`mkdir -p` crea la carpeta y, si hace falta, sus directorios intermedios; no falla si ya existe. Trabajar en `/tmp` o en una VM evita tocar tus documentos reales.

## Crear, ver, copiar y mover

```sh
mkdir -p notas/borradores
printf 'Primera línea\nSegunda línea\n' > notas/nota.txt
cp notas/nota.txt notas/borradores/copia.txt
mv notas/borradores/copia.txt notas/copia.txt
cat notas/nota.txt
```

- `>` crea el archivo o **sobrescribe** su contenido. Si te equivocas de archivo, el contenido anterior se pierde.
- `>>` agrega al final sin borrar lo anterior.
- `cp origen destino` copia; `mv origen destino` mueve o renombra.
- `cat` muestra el contenido de un archivo corto. Para archivos largos usa `less archivo` (sales con `q`).

Otros comandos útiles:

```sh
head -n 3 archivo.txt     # primeras 3 líneas
tail -n 3 archivo.txt     # últimas 3 líneas
wc -l archivo.txt         # cuenta líneas
wc -w archivo.txt         # cuenta palabras
wc -c archivo.txt         # cuenta bytes
sort archivo.txt          # ordena líneas
grep "texto" archivo.txt  # busca líneas que contienen texto
```

`wc -l`, `-w` y `-c` cuentan líneas, palabras y bytes respectivamente. Con un archivo que contiene `Hola mundo\nPython es claro\n`, `wc -l` da 2, `wc -w` da 5 y `wc -c` da 27. Recuerda que en UTF-8 un carácter como `ñ` puede ocupar más de un byte.

## Borrar sin sustos

`rm` borra archivos y `rm -r` borra carpetas con su contenido. No hay papelera cuando usas `rm` desde la terminal: lo que borras desaparece. Por eso hay que revisar la ruta antes de ejecutarlo.

```sh
touch temporal.txt        # crea un archivo vacío
ls temporal.txt
rm temporal.txt
```

Antes de borrar una carpeta temporal, comprueba que la variable apunta a donde crees:

```sh
cd /tmp/practica-terminal
pwd
rm -r notas
```

Nunca ejecutes `rm -rf /` ni borres rutas que no hayas verificado. Un espacio de más puede cambiar el significado de un comando; entrecomilla las rutas con espacios: `rm "mi archivo.txt"`.

## Permisos

Cada archivo tiene permisos de lectura (`r`), escritura (`w`) y ejecución (`x`) para tres grupos: dueño, grupo y otros. `ls -l` muestra algo como:

```
-rw-r--r-- 1 ana estudiantes 128 dic 22 10:00 nota.txt
-rwx------ 1 ana estudiantes  20 dic 22 10:05 saludo.sh
```

El primer bloque `-rw-r--r--` tiene un carácter para el tipo (`-` archivo, `d` directorio) y nueve para permisos. Se leen en grupos de tres:

- `rwx` para el dueño.
- `r-x` para el grupo.
- `r-x` para los demás.

`chmod` cambia permisos con notación simbólica u octal. En notación octal, cada grupo suma valores: lectura = 4, escritura = 2, ejecución = 1. Por eso `700` significa `rwx------` y `644` significa `rw-r--r--`.

```sh
printf '#!/bin/sh\necho hola\n' > saludo.sh
chmod 700 saludo.sh
./saludo.sh
chmod 644 saludo.sh
./saludo.sh   # falla con Permission denied
```

Un script necesita permiso de ejecución para correr directamente como `./saludo.sh`. También puedes ejecutarlo con `sh saludo.sh` sin dárselo. No uses `chmod 777` por comodidad: da escritura y ejecución a todo el mundo y es una mala práctica.

## Flujos estándar y redirección

Cada proceso tiene tres flujos numerados:

| Número | Flujo | Uso |
|---|---|---|
| 0 | entrada estándar (`stdin`) | datos que recibe, normalmente del teclado |
| 1 | salida estándar (`stdout`) | resultado normal |
| 2 | error estándar (`stderr`) | mensajes de error |

La redirección cambia el destino de esos flujos:

```sh
ls notas/no-existe.txt > salida.txt 2> errores.txt
echo "código de salida: $?"
wc -c salida.txt      # 0 bytes: el error no se escribió aquí
wc -l errores.txt     # 1 línea: aquí sí está el error
```

- `>` y `>>` redirigen la salida estándar.
- `2>` redirige solo los errores.
- `<` manda un archivo a la entrada estándar.
- `2>&1` junta los errores con la salida estándar.

`$?` guarda el código de salida del último comando: `0` suele significar éxito y distinto de cero un error. Con `&&` ejecutas el siguiente comando solo si el anterior salió bien; con `||` lo ejecutas solo si falló.

## Tuberías

Una **tubería** (`|`) conecta la salida de un comando con la entrada del siguiente:

```sh
printf 'banana\nmanzana\npera\n' > frutas.txt
sort frutas.txt | head -n 2
grep "a" frutas.txt | wc -l
```

La primera línea muestra las dos primeras frutas ordenadas (`banana` y `manzana`). La segunda cuenta cuántas líneas contienen la letra `a`. Cada comando hace una cosa y los encadenas; esa es una de las ideas más potentes del shell.

## Errores frecuentes

- **Usar `>` en un archivo importante.** Sobrescribe sin avisar. Para agregar usa `>>` o primero prueba con `cat` o `echo`.
- **Cambiar de directorio sin darse cuenta.** Usa `pwd` antes de operar con rutas relativas.
- **Rutas con espacios sin comillas.** Escribe `"mis notas/nota.txt"` o valora el riesgo de un espacio suelto.
- **Borrar con una variable vacía.** Si `${carpeta}` no existe y escribes `rm -r "$carpeta"/`, puedes apuntar a otro sitio; verifica antes de borrar.
- **Confundir permisos con contraseñas.** Que un archivo sea ilegible para otros no lo cifra; los permisos controlan acceso dentro del sistema.
- **Suponer que la salida y los errores van al mismo sitio.** Si quieres guardar ambos, redirige los dos flujos explícitamente.
- **Escribir en el sistema real lo que era una prueba.** Usa una carpeta temporal o una VM.

## Cómo comprobar lo aprendido

1. Crea `/tmp/practica-terminal`, entra, crea `notas/borradores`, escribe una nota con `printf`, cópiala a `borradores/copia.txt` y muévela a `notas/copia.txt`. Comprueba con `ls -l notas`.
2. Ejecuta `ls notas/no-existe.txt > salida.txt 2> errores.txt || true`. Verifica con `wc -c salida.txt` y `wc -l errores.txt` que la salida está vacía y el error no. Explica por qué.
3. Crea un script `saludo.sh` con `chmod 700`, ejecútalo como `./saludo.sh`, luego cambia a `chmod 644` y comprueba que ya no se ejecuta directamente. Explica qué permiso le faltó.
4. Con un archivo de cinco frutas, escribe una tubería que muestre solo las que empiezan con `m`, ordenadas y sin repetir. Pista: `grep`, `sort`, `uniq`.
5. Antes de borrar una carpeta temporal, verifica su ruta con `pwd` y `ls`. Si no es la ruta de práctica, no borres nada.

## Nivel de riesgo y límites

Riesgo bajo si se usa una VM, contenedor o carpeta temporal propia. No requiere permisos de administrador y no debe ejecutarse en directorios personales con datos reales. La práctica completa con registro está en [Práctica — sesión segura en la terminal](practica-terminal-segura.html). Si quieres repasar el aislamiento antes, lee [Laboratorio aislado](laboratorio-aislado-verificacion.html).

## Preguntas para seguir explorando

- ¿Por qué un archivo ejecutable necesita el bit `x` para correr como programa y no para leerse con `cat`?
- ¿Qué diferencia hay entre `>` y `>>` cuando el archivo ya existe?
- ¿Cómo encadenarías comandos para saber cuántas líneas de un archivo no contienen cierta palabra?

Continúa con [Control de versiones](control-de-versiones.html) para guardar el historial de tus cambios.
