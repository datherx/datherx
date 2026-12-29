---
titulo: "Proyecto de Nivel 1 — contador de texto por línea de comandos"
slug: proyecto-nivel-1
tipo: practica
disciplina: Informática
tema: Proyecto integrador: programa en Python, pruebas, README e historial Git
nivel: inicial
estado: verificado
fecha_revision: 2026-12-28
resumen: Proyecto integrador del Nivel 1 para construir en una VM una herramienta de línea de comandos que cuenta líneas, palabras, caracteres y bytes de un archivo UTF-8, con pruebas automáticas, README e historial en Git.
prerrequisitos:
  - Haber leído Funciones y modularidad, Colecciones básicas, Terminal y archivos y Control de versiones
  - Haber completado las prácticas de primer programa y de terminal segura, o demostrar lo equivalente
  - Tener Python 3 y Git en una VM o contenedor de práctica
fundamentos:
  - Un proyecto completo une requisitos, código legible, pruebas, documentación y control de versiones
  - Las funciones puras de conteo se pueden probar sin pedir datos por teclado
  - Una interfaz de línea de comandos debe definir entradas, salidas, errores y códigos de salida
  - Los casos límite se documentan y se prueban, no se dejan al azar
  - El historial de Git y el README son evidencia del proceso, no adornos
relaciones:
  - parte_de:informatica-mapa
  - prerrequisito:funciones-y-modularidad
  - prerrequisito:colecciones-basicas
  - prerrequisito:terminal-y-archivos
  - prerrequisito:control-de-versiones
  - aplicacion_de:practica-primer-programa
  - aplicacion_de:practica-terminal-segura
  - relacionado_con:dos-versiones-mismo-archivo
fuentes:
  - Python Software Foundation — «El tutorial de Python: Entrada y salida» — https://docs.python.org/es/3/tutorial/inputoutput.html
  - Python Software Foundation — «El tutorial de Python: Módulos» — https://docs.python.org/es/3/tutorial/modules.html
  - Python Software Foundation — «Errores y excepciones» — https://docs.python.org/es/3/tutorial/errors.html
  - Python Software Foundation — «unittest: Unit testing framework» — https://docs.python.org/es/3/library/unittest.html
  - Chacon y Straub — Pro Git (2.ª edición), «Fundamentos de Git: Guardando cambios en el Repositorio» — https://git-scm.com/book/es/v2/Fundamentos-de-Git-Guardando-cambios-en-el-Repositorio
  - Chacon y Straub — Pro Git (2.ª edición), «Ramificaciones en Git: Flujos de Trabajo Ramificados» — https://git-scm.com/book/es/v2/Ramificaciones-en-Git-Flujos-de-Trabajo-Ramificados
limites:
  - Proyecto de bajo riesgo: se hace en una VM, contenedor o carpeta temporal con archivos inventados. No toca archivos personales ni datos reales y no requiere publicar en internet.
  - Es un ejercicio de Nivel 1; no cubre expresiones regulares avanzadas, archivos gigantes, binarios, codificaciones distintas de UTF-8 ni rendimiento.
  - La autoevaluación con rúbrica no es una calificación oficial ni certifica competencia profesional; requiere revisión por una persona competente y todavía no se ha aplicado a estudiantes.
  - La herramienta cuenta según reglas explícitas; no pretende sustituir a `wc` ni a editores profesionales.
---

## El proyecto

Construir `contador.py`, una herramienta de línea de comandos en Python que lea un archivo de texto UTF-8 y muestre cuántas líneas, palabras, caracteres y bytes tiene, además de la palabra más frecuente. El proyecto integra el Nivel 1 completo: funciones, colecciones, validación, terminal, pruebas, documentación y Git local.

No es solo «que el programa funcione una vez». La entrega debe demostrar que funciona con casos normales y límite, que los errores se explican sin tracebacks crípticos y que otra persona puede entender y ejecutar el proyecto siguiendo el README.

## Materiales y entorno

- Una VM o contenedor desechable con Python 3 y Git instalados.
- Una terminal y un editor de texto.
- Archivos de prueba inventados: `ejemplo.txt`, `vacio.txt` y casos límite que tú crees.
- **Nivel de riesgo: bajo.** Trabaja en una carpeta temporal o en la VM, sin `sudo`, sin datos personales y sin subir nada a un remoto.

Prepara el espacio:

```sh
python3 --version
git --version
mkdir -p /tmp/proyecto-nivel1
cd /tmp/proyecto-nivel1
git init -b main
git config user.name "Estudiante Prueba"
git config user.email "estudiante@example.invalid"
```

Recuerda que la configuración de identidad de ejemplo es inventada y local al repositorio si usas `git config` sin `--global`. No publiques el repositorio.

## Requisitos funcionales

### Interfaz de línea de comandos

```sh
python3 contador.py ARCHIVO
```

- Si no se pasa exactamente un archivo (cero o más de uno), imprime `Uso: python3 contador.py ARCHIVO` en **error estándar** y termina con código `2`.
- Si el archivo no existe, imprime un error claro en error estándar y termina con código `1`, sin traceback.
- Si el archivo no es UTF-8 válido, imprime un error claro en error estándar y termina con código `1`.
- Si todo sale bien, imprime los resultados en salida estándar y termina con código `0`.

### Contrato de las funciones

El módulo `contador.py` debe definir y poder importarse sin ejecutar el programa:

| Función | Comportamiento |
|---|---|
| `limpiar_palabra(palabra)` | quita de los extremos los signos `.,;:!?¡¿()[]{}"'«»` y convierte a minúsculas con `casefold()` |
| `contar(texto)` | devuelve un diccionario con las claves `lineas`, `palabras`, `caracteres`, `bytes` y `frecuencias` |
| `palabra_mas_frecuente(frecuencias)` | devuelve la palabra con mayor conteo; si hay empate, la alfabéticamente menor; si no hay palabras, `None` |
| `main()` | maneja argumentos, lee el archivo, llama a las funciones e imprime el reporte |

Reglas de conteo:

- **Líneas:** resultado de `len(texto.splitlines())`. Un archivo vacío tiene 0 líneas; un archivo con una línea terminada en salto de línea tiene 1 línea.
- **Palabras:** resultado de `len(texto.split())`: cualquier secuencia de espacios, tabuladores o saltos de línea separa palabras.
- **Caracteres:** `len(texto)`, contando puntos de código, no bytes.
- **Bytes:** `len(texto.encode("utf-8"))`.
- **Frecuencias:** por cada palabra separada por espacios, se normaliza con `limpiar_palabra`; si queda vacía se ignora; las demás se cuentan en un diccionario. La palabra más frecuente se elige con mayor conteo y, en empate, orden alfabético.

### Formato de salida

Para un archivo `ejemplo.txt` con exactamente este contenido:

```
Hola, mundo.
Hola otra vez, mundo.
```

el resultado debe ser:

```
Líneas: 2
Palabras: 6
Caracteres: 35
Bytes: 35
Palabra más frecuente: hola (2)
```

Para `vacio.txt` sin contenido:

```
Líneas: 0
Palabras: 0
Caracteres: 0
Bytes: 0
Palabra más frecuente: (ninguna)
```

Verifica los números: hay 6 palabras separadas por espacios, 35 caracteres y 35 bytes porque todos los caracteres del ejemplo ocupan un byte. Si el archivo tuviera `ñandú` sin salto de línea, tendría 5 caracteres y 7 bytes.

## Entregables

1. `contador.py` con la implementación y la guarda `if __name__ == "__main__":`.
2. `pruebas_contador.py` con al menos 8 pruebas automáticas: las 5 de funciones de abajo y al menos 3 de línea de comandos con `subprocess.run` (caso exitoso, archivo inexistente y uso incorrecto).
3. `ejemplo.txt` y `vacio.txt` con el contenido indicado.
4. `README.md` que explique qué hace, requisitos, cómo ejecutarlo, un ejemplo real de salida, cómo correr las pruebas y qué límites tiene.
5. Repositorio Git local con al menos 6 commits significativos, un `.gitignore` y una rama de mejora fusionada en `main`.
6. `entrega.md` con la evidencia: salida de las pruebas, tres ejecuciones de consola, autoevaluación con la rúbrica y un párrafo sobre el error más útil que encontraste.

## Fases de trabajo

### Fase 1: ejemplos y pruebas primero

Crea `ejemplo.txt`, `vacio.txt` y `pruebas_contador.py` con estas pruebas base:

```python
from contador import contar, palabra_mas_frecuente, limpiar_palabra

assert limpiar_palabra("¡Hola!") == "hola"
assert contar("") == {"lineas": 0, "palabras": 0, "caracteres": 0, "bytes": 0, "frecuencias": {}}
datos = contar("Hola, mundo.\nHola otra vez, mundo.\n")
assert datos["lineas"] == 2
assert datos["palabras"] == 6
assert datos["caracteres"] == 35
assert datos["bytes"] == 35
assert palabra_mas_frecuente(datos["frecuencias"]) == "hola"
assert contar("ñandú")["caracteres"] == 5
assert contar("ñandú")["bytes"] == 7
assert palabra_mas_frecuente({"b": 1, "a": 1}) == "a"
assert palabra_mas_frecuente({}) is None
print("Pruebas de funciones: OK")
```

Al inicio fallarán porque el módulo no existe. Eso es normal: primero defines qué debe pasar. Haz un commit inicial con los archivos de ejemplo o con la especificación en `README.md`.

### Fase 2: funciones de conteo

Implementa `limpiar_palabra`, `contar` y `palabra_mas_frecuente`. Ejecuta las pruebas con:

```sh
python3 pruebas_contador.py
```

Corrige hasta que imprima `Pruebas de funciones: OK`. Haz commits pequeños: uno por función o por corrección, con mensajes que expliquen el cambio.

### Fase 3: interfaz de línea de comandos

Implementa `main()` con `sys.argv`. Revisa que `python3 contador.py` sin argumentos muestre el uso por error estándar y devuelva 2; que un archivo inexistente devuelva 1; y que el caso exitoso devuelva 0. Comprueba los códigos con `echo "código: $?"` o desde Python con `subprocess.run`.

Prueba también un archivo que no sea UTF-8. Puedes crear uno con bytes inválidos y comprobar que se informa el error en lugar de mostrar un traceback.

### Fase 4: pruebas de línea de comandos y casos límite

Agrega al menos tres pruebas que ejecuten el programa como lo haría una persona. Por ejemplo, para el caso exitoso:

```python
import subprocess
import sys

resultado = subprocess.run(
    [sys.executable, "contador.py", "ejemplo.txt"],
    capture_output=True,
    text=True,
    check=False,
)
assert resultado.returncode == 0
assert "Líneas: 2" in resultado.stdout
assert "Palabra más frecuente: hola (2)" in resultado.stdout
assert resultado.stderr == ""
```

Añade las de archivo inexistente (código 1 y mensaje en `stderr`) y uso incorrecto (código 2 y mensaje en `stderr`). Prueba además estos casos límite y anótalos:

| Caso | Qué comprobar |
|---|---|
| Archivo vacío | 0 líneas, 0 palabras, 0 caracteres, 0 bytes, `(ninguna)` |
| Solo un salto de línea | 1 línea, 0 palabras, 1 carácter, 1 byte, `(ninguna)` |
| Texto con `ñ`, `á` o emoji | caracteres distinto de bytes; ambos correctos |
| Varias palabras empatadas | gana la alfabéticamente menor |
| Argumentos de más | código 2 y uso por `stderr` |
| Archivo inexistente | código 1 y mensaje claro por `stderr` |

### Fase 5: rama, README y cierre

1. Crea una rama `mejora`, por ejemplo para manejar el caso de un directorio pasado como argumento con un mensaje claro y una prueba. Haz el cambio, pasa las pruebas, confirma y fusiona en `main` con `git merge mejora`. No borres la rama hasta que confirmes que la fusión quedó bien.
2. Escribe el `README.md` con secciones claras y un ejemplo de ejecución real, no inventado.
3. Crea un `.gitignore` para archivos temporales y `__pycache__/`:
   ```gitignore
   __pycache__/
   *.pyc
   *.tmp
   ```
4. Revisa `git status` y `git log --oneline --graph --decorate`. No debe haber archivos basura ni credenciales.
5. Completa `entrega.md`, ejecuta una última vez todas las pruebas y guarda las salidas.

## Rúbrica de autoevaluación

| Criterio | Puntos |
|---|---:|
| Funcionalidad: conteos, formato y casos límite correctos | 30 |
| Pruebas automáticas: funciones y línea de comandos, todas pasan | 20 |
| Manejo de errores y códigos de salida (0, 1 y 2) | 15 |
| Código legible: funciones separadas, nombres claros, sin `input()` en la lógica | 10 |
| README y `entrega.md` completos y honestos | 10 |
| Git: al menos 6 commits significativos, rama fusionada y `.gitignore` | 15 |
| **Total** | **100** |

Se considera terminado con 70 o más puntos, todas las pruebas automáticas en verde y la limpieza verificada. Si no puedes marcar un criterio con evidencia, no te des los puntos; anota qué falta.

## Definición de terminado

- [ ] `python3 pruebas_contador.py` pasa completo en la VM.
- [ ] Los tres códigos de salida (0, 1 y 2) se comprobaron a mano y con pruebas.
- [ ] Los casos límite de la tabla tienen evidencia.
- [ ] El README permite a otra persona ejecutar el proyecto sin preguntarte.
- [ ] Hay al menos 6 commits con mensajes claros y una rama fusionada.
- [ ] `git status` está limpio o solo muestra archivos temporales ignorados.
- [ ] No se usaron datos reales ni se publicó nada en internet.
- [ ] La autoevaluación tiene evidencia y reconoce lo que falta.

## Cómo guardar y limpiar

Conserva el proyecto dentro de la VM o copia la carpeta a tu espacio de trabajo si quieres seguir mejorándolo; no lo dejes mezclado con archivos del sistema. Si trabajaste en `/tmp/proyecto-nivel1`, comprueba la ruta antes de borrar:

```sh
cd /tmp
pwd
ls -d /tmp/proyecto-nivel1
```

Solo si la ruta es exactamente esa y ya guardaste tus evidencias, puedes eliminarla con `rm -r /tmp/proyecto-nivel1`. Si tienes dudas, no borres.

## Límites y honestidad

- Este proyecto demuestra una base de programación, terminal, pruebas y Git; no demuestra por sí solo nivel profesional ni sustituye una revisión competente.
- La rúbrica es de autoevaluación. Todavía no hay revisión externa ni prueba con estudiantes; queda pendiente y se declara.
- El programa no es un sustituto de `wc` ni una herramienta de producción: no maneja archivos enormes ni codificaciones distintas de UTF-8.
- Si usas ayuda de otra persona o de una herramienta, decláralo en `entrega.md` y asegúrate de poder explicar cada línea que entregas.

## Preguntas para seguir explorando

- ¿Cómo cambiarías el programa para contar palabras sin distinguir mayúsculas también en los conteos por palabra?
- ¿Qué opción agregarías para mostrar las tres palabras más frecuentes?
- ¿Cómo manejarías un archivo enorme sin cargarlo completo en memoria?
- ¿Qué otra prueba de línea de comandos agregarías y por qué?

Al terminar, actualiza tu avance en [Mi aprendizaje](mi-aprendizaje.html) y revisa el mapa de [Informática](informatica-mapa.html) para saber qué sigue en el Nivel 2 y en los niveles posteriores. Si quieres calentar antes con ejercicios cortos, abre [DatherX Códice](https://datherx.github.io/codice/).
