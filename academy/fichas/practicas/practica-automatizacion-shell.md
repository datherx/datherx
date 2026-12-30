---
titulo: "Práctica — automatizar tareas y procesar texto con shell"
slug: practica-automatizacion-shell
tipo: practica
disciplina: Informática
tema: Scripts de shell, variables, condiciones, bucles, tuberías y códigos de salida
nivel: inicial
estado: verificado
fecha_revision: 2026-12-29
resumen: Escribir y ejecutar un script de shell en una carpeta temporal que ordena una lista de notas, cuenta palabras repetidas y genera un reporte, comprobando cada paso y los códigos de salida.
prerrequisitos:
  - Haber leído Terminal y archivos
  - Tener acceso a una terminal Linux en una VM, contenedor o sesión desechable
fundamentos:
  - Un script de shell es un archivo con comandos que se ejecutan en orden
  - Las variables y la sustitución de comandos permiten reutilizar valores
  - Las condiciones y los bucles automatizan decisiones y repeticiones
  - Las tuberías encadenan programas que hacen una cosa bien
  - Un código de salida distinto de cero indica error y se puede comprobar
relaciones:
  - prerrequisito:terminal-y-archivos
  - relacionado_con:practica-terminal-segura
  - relacionado_con:control-de-versiones
  - relacionado_con:compilacion-despliegue-y-ci
  - parte_de:informatica-mapa
fuentes:
  - MIT — «The Missing Semester of Your CS Education 2020: Shell Tools and Scripting» — https://missing.csail.mit.edu/2020/shell-tools/
  - GNU Project — «GNU Bash Reference Manual» — https://www.gnu.org/software/bash/manual/bash.html
  - GNU Project — «GNU Coreutils Manual» — https://www.gnu.org/software/coreutils/manual/coreutils.html
  - IEEE — «POSIX.1-2017» (especificación de utilidades de shell) — https://pubs.opengroup.org/onlinepubs/9699919799/
limites:
  - Práctica de bajo riesgo: todo ocurre en `/tmp/practica-shell-<tu-id>`; no usa `sudo`, red ni archivos personales.
  - Los ejemplos usan `sh` compatible con POSIX y utilidades comunes; algunas opciones de `grep` o `awk` pueden variar entre sistemas.
  - No cubre programación avanzada en shell (arrays asociativos, procesos, señales) ni administración del sistema.
  - Un script de shell es útil para pegar herramientas, no siempre para programas grandes: esa decisión se discute al final.
---

## Qué vas a practicar

Vas a convertir una tarea manual repetitiva en un script: leer una lista de nombres y calificaciones, ordenarla, contar cuántas veces aparece cada nombre, calcular el promedio con `awk` y escribir un reporte. El objetivo no es memorizar comandos, sino aprender a componerlos y a comprobar que el script hizo lo correcto.

## Preparar la carpeta

Abre una terminal y crea una carpeta temporal:

```sh
taller="/tmp/practica-shell-$(id -u)"
printf 'Carpeta de práctica: %s\n' "$taller"
mkdir -p "$taller/datos" "$taller/salida"
cd "$taller"
pwd
```

Si `pwd` no empieza con `/tmp/practica-shell-`, detente y revisa antes de continuar. Crea los datos de entrada:

```sh
cat > datos/notas.txt <<'EOF'
Ana 8
Luis 7
Ana 9
Sofía 10
Luis 6
Ana 8
EOF
cat datos/notas.txt
```

## Escribir el script

Crea `reporte.sh` con un editor o con `cat`:

```sh
cat > reporte.sh <<'EOF'
#!/bin/sh
set -eu

if [ "$#" -ne 1 ]; then
  echo "Uso: $0 <archivo-de-notas>" >&2
  exit 2
fi

entrada="$1"
if [ ! -f "$entrada" ]; then
  echo "Error: no existe $entrada" >&2
  exit 1
fi

salida="salida/reporte.txt"
mkdir -p salida

{
  echo "== Reporte de notas =="
  echo "Archivo: $entrada"
  echo "Líneas: $(wc -l < "$entrada")"
  echo ""
  echo "-- Promedio general --"
  awk '{ suma += $2; n += 1 } END { if (n > 0) printf "%.2f\n", suma / n }' "$entrada"
  echo ""
  echo "-- Conteo de apariciones --"
  cut -d' ' -f1 "$entrada" | sort | uniq -c | sort -nr
  echo ""
  echo "-- Notas aprobadas (>= 8) --"
  awk '$2 >= 8 { print $1, $2 }' "$entrada"
} > "$salida"

echo "Reporte escrito en $salida"
EOF
chmod +x reporte.sh
./reporte.sh datos/notas.txt
cat salida/reporte.txt
```

## Qué observar

- `set -eu` hace que el script se detenga ante un error o una variable no definida; por eso el script comprueba la entrada antes de usarla.
- `$#` cuenta argumentos y `$1` es el primero; el script devuelve un código de error distinto de cero si falta el archivo. Compruébalo con `./reporte.sh no-existe.txt; echo $?`.
- `awk` recorre cada línea, suma la segunda columna y divide entre el número de líneas; `cut`, `sort` y `uniq -c` cuentan cuántas veces aparece cada nombre.
- Las llaves `{ ...; } > archivo` agrupan varios comandos y redirigen toda su salida junta.

Prueba también cambiar una nota, agregar una línea y volver a ejecutar. Luego ejecuta `sh -n reporte.sh` para revisar la sintaxis sin ejecutar y `./reporte.sh` sin argumentos para ver el mensaje de uso.

## Cómo registrar la práctica

Anota en tu cuaderno: el comando que ejecutaste, qué esperabas, qué salió, el código de salida y una frase sobre qué aprendiste. Si un comando falla, copia el mensaje de error y explica qué lo causó. Al terminar puedes borrar la carpeta con `rm -rf "$taller"` después de verificar que la ruta es la correcta.

## Errores comunes

- Usar `#!/bin/bash` cuando el sistema no lo tiene o al revés; en esta práctica `sh` funciona.
- Olvidar las comillas en `"$entrada"`: si la ruta tiene espacios, el script falla o hace algo inesperado.
- Ejecutar el script en `~` con nombres de archivo reales. No lo hagas: quédate en `/tmp/practica-shell-*`.
- Confundir `>` (sobrescribe) con `>>` (agrega al final).

## Lo que esta práctica no cubre

- No enseña a programar en shell de forma avanzada ni a escribir servicios.
- No cubre administración de paquetes, usuarios, red ni tareas programadas con `cron`.
- No sustituye leer la documentación de cada comando (`man` o `--help`).
- No es la mejor herramienta para programas con estructuras de datos complejas: para eso están Python u otros lenguajes.

## Preguntas para seguir explorando

- ¿Qué diferencia hay entre `$?` y `$$`?
- ¿Por qué conviene validar los argumentos antes de usar un archivo?
- ¿Cómo cambiarías el script para que reciba el umbral de aprobación como segundo argumento?
- ¿En qué caso usarías un script de shell y en cuál preferirías Python?
