---
titulo: "Depuración y herramientas de desarrollo: IDE, depuradores, bibliotecas, APIs y calidad"
slug: depuracion-y-herramientas-de-desarrollo
tipo: disciplina
disciplina: Informática
tema: Proceso de depuración, depuradores (pdb/gdb), IDE, bibliotecas y APIs, gestores de paquetes, linters y perfiladores
nivel: inicial
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo se rastrea un error de forma metódica, cómo usar un depurador con puntos de interrupción y pila de llamadas, qué diferencias hay entre IDE y terminal, cómo se integra una biblioteca o API externa y qué herramientas de calidad (linter, formateador, pruebas, perfilador) conviene conocer.
prerrequisitos:
  - Haber leído Funciones y modularidad, Pruebas de software y Terminal y archivos
  - Saber ejecutar y leer un programa en Python o C
fundamentos:
  - Depurar es reproducir, aislar, hipotetizar, probar y corregir; no es adivinar cambios al azar
  - El depurador permite pausar la ejecución, inspeccionar variables y avanzar instrucción por instrucción
  - Un IDE integra edición, construcción, depuración y control de versiones; la terminal sigue siendo portable y automatizable
  - Las bibliotecas y APIs ahorran trabajo pero traen contratos, versiones, licencias y riesgos de suministro
  - Linters, formateadores, tipos, pruebas y perfiladores complementan al depurador para prevenir y localizar errores
relaciones:
  - prerrequisito:funciones-y-modularidad
  - prerrequisito:pruebas-de-software
  - prerrequisito:terminal-y-archivos
  - relacionado_con:control-de-versiones
  - relacionado_con:compilacion-despliegue-y-ci
  - relacionado_con:lenguajes-y-compilacion
  - relacionado_con:documentacion-y-colaboracion
  - relacionado_con:primer-programa-python
  - relacionado_con:memoria-y-punteros-en-c
  - relacionado_con:sistemas-moviles-embebidos-y-robotica
  - parte_de:informatica-mapa
fuentes:
  - MIT OpenCourseWare — «6.005 Software Construction (hoy 6.031)» — https://ocw.mit.edu/courses/6-005-software-construction-spring-2016/
  - MIT — «The Missing Semester of Your CS Education» — https://missing.csail.mit.edu/
  - GDB — «GDB Documentation» — https://sourceware.org/gdb/documentation/
  - Python — «pdb — The Python Debugger» — https://docs.python.org/3/library/pdb.html
  - Visual Studio Code — «Debugging» — https://code.visualstudio.com/docs/debugtest/debugging
  - Real Python — «Python Debugging With pdb» — https://realpython.com/python-debugging-pdb/
  - Git — «git-bisect» — https://git-scm.com/docs/git-bisect
limites:
  - Es una introducción práctica con Python y C; no cubre depuración de kernels, drivers, sistemas distribuidos en producción ni memoria gráfica.
  - No enseña un IDE en particular a fondo; los conceptos de puntos de interrupción, pila e inspección aplican a casi todos.
  - No sustituye la lectura de la documentación oficial de cada herramienta ni la experiencia de depurar proyectos reales.
  - La discusión de APIs y bibliotecas es introductoria; no cubre diseño de API, versionado semántico exhaustivo ni seguridad de la cadena de suministro en profundidad.
---

## Qué es depurar

**Depurar** (*debugging*) es el proceso de encontrar y corregir la causa de un comportamiento incorrecto. Un **bug** no es solo un error de sintaxis: puede ser un cálculo equivocado, un caso límite no previsto, una condición de carrera, un error de integración o una suposición falsa sobre los datos. El objetivo no es «hacer que pase la prueba», sino entender por qué falla y evitarlo en el futuro.

Un método práctico:

1. **Reproducir** el fallo de forma fiable, con el menor ejemplo posible. Si no puedes reproducirlo, no puedes saber si lo arreglaste.
2. **Aislar** dónde ocurre: qué entrada, qué función, qué caso. Reduce el problema dividiendo el espacio (mitad del código, mitad de los datos).
3. **Formular una hipótesis** concreta: «el índice se sale del arreglo cuando la lista está vacía».
4. **Probar la hipótesis** con una observación, no con fe. Si es falsa, vuelve al paso 2.
5. **Corregir la causa**, no el síntoma, y añadir una **prueba de regresión** que falle antes y pase después.
6. **Revisar** si el mismo error puede aparecer en otros lugares.

Errores de proceso frecuentes: cambiar cosas al azar a ver si funciona, culpar al compilador, ignorar la advertencia que ya señalaba el problema o arreglar el síntoma con un `if` especial sin entender el caso general.

## Instrumentos básicos: impresiones, aserciones y registro

La forma más simple de observar un programa es **imprimir** o registrar valores. En Python, `print(valor, type(valor))` en el lugar sospechoso; en C, `printf` con el formato correcto. Es útil al principio, pero se vuelve difícil de administrar si dejas impresiones por todo el código.

**Aserciones:** `assert condicion, "mensaje"` en Python, `assert.h` en C, expresan una invariante que debe cumplirse siempre. Si falla, el programa se detiene y te dice dónde. Se usan para comprobar precondiciones internas, no para validar datos de usuario (esos necesitan manejo de errores).

**Registro (*logging*):** `logging` en Python o `syslog`/bibliotecas en otros lenguajes permiten niveles (depuración, información, advertencia, error), salida a archivo y activar o desactivar el detalle sin editar el código. Un buen mensaje de error incluye qué se intentaba, qué datos lo causaron y qué se esperaba; nunca incluye contraseñas ni datos personales innecesarios.

## El depurador paso a paso

Un **depurador** es un programa que ejecuta otro bajo control: pausa en puntos definidos, muestra el estado interno y deja avanzar de forma controlada. Conceptos comunes a todos:

- **Punto de interrupción (*breakpoint*):** línea donde la ejecución se detiene. Puede ser condicional (`break 42 if i == 0`).
- **Paso a paso:** *step into* entra a la función llamada; *step over* ejecuta la línea completa; *step out* termina la función actual y vuelve a quien la llamó.
- **Pila de llamadas (*call stack*):** la cadena de funciones activas, de la actual hacia atrás; permite ver desde dónde se llegó.
- **Inspección:** ver variables locales, globales, argumentos y expresiones.
- **Punto de observación (*watchpoint*):** se detiene cuando una variable cambia de valor.

### Python: `pdb`

El módulo estándar `pdb` viene con Python. Se puede invocar con `python3 -m pdb programa.py`, o insertar `breakpoint()` (desde Python 3.7) en el código para pausar ahí.

Comandos frecuentes de `pdb`: `n` (siguiente línea), `s` (entrar), `r` (terminar función), `c` (continuar), `l` (listar código), `p expr` (imprimir expresión), `pp expr` (imprimir bonito), `b linea` (breakpoint), `w` (dónde, pila), `q` (salir). Ejemplo:

```python
def promedio(valores):
    total = 0
    for i in range(len(valores) + 1):  # error: se pasa un índice
        total += valores[i]
    return total / len(valores)

notas = [8, 9, 10]
print(promedio(notas))
```

Al ejecutar con `pdb`, coloca `b promedio` y `b 3`, corre y observa: en la segunda iteración `i` vale 3 e `i < len(valores)` es falso, pero el rango lo incluye. La pila y la inspección muestran el error sin adivinar. (Además, si `notas` estuviera vacía, `len(valores)` sería 0 y la división fallaría; vale la pena cubrir ambos casos con pruebas.)

### C: `gdb`

En C, compila con información de depuración: `gcc -g -O0 programa.c -o programa`. Ejecuta `gdb ./programa`, y dentro: `break main` o `break archivo.c:linea`, `run`, `next`, `step`, `print variable`, `backtrace`, `continue`, `watch variable`, `quit`. `valgrind` complementa para fugas de memoria y accesos inválidos; `gdb` también sirve para inspeccionar el núcleo de un programa que abortó (`ulimit -c unlimited` y `gdb ./programa core`).

### Extensiones de navegador y otros entornos

En JavaScript, las herramientas de desarrollo del navegador (F12) ofrecen depuración con puntos de interrupción, pila, inspección del DOM y red. Los IDE como VS Code, PyCharm o CLion integran un depurador gráfico con la misma lógica: clic en el margen para un punto de interrupción, panel de variables, pila y consola. Aprender los conceptos en `pdb` o `gdb` hace que cualquier IDE resulte familiar.

## IDE frente a terminal

Un **IDE** (entorno de desarrollo integrado) reúne editor, autocompletado, navegación de símbolos, construcción, depuración, pruebas y control de versiones en una interfaz. Ventajas: productividad en proyectos grandes, refactorizaciones seguras, integración con el depurador. Costos: consumo de recursos, configuración, dependencia de complementos.

La **terminal** y editores como Vim o VS Code sin extensiones siguen siendo portables, automatizables y fáciles de usar por SSH o en contenedores. En proyectos reales suele haber una mezcla: editor/IDE para el día a día, scripts y herramientas de línea de comandos en integración continua. No hay una única respuesta correcta; conviene saber usar lo básico de ambas.

Herramientas de línea de comandos que ayudan a depurar:

- `git bisect` para encontrar con búsqueda binaria el commit que introdujo un fallo, si tienes una prueba que distingue bueno de malo.
- `git blame` para ver quién y cuándo cambió una línea (con cuidado: sirve para entender contexto, no para culpar).
- `diff`/`git diff` para comparar versiones; `strace`/`ltrace` en Linux para ver llamadas al sistema y de biblioteca; `perf` para perfilar.
- `python -m pdb`, `gdb`, `valgrind`, `sanitizers` (`-fsanitize=address,undefined`) según el lenguaje.

## Bibliotecas, APIs y gestores de paquetes

Una **biblioteca** es código reutilizable con una interfaz estable; una **API** (interfaz de programación de aplicaciones) es el contrato que expone funciones, tipos, errores y formatos. Usar bibliotecas bien mantenidas evita reinventar estructuras de datos, clientes HTTP o criptografía; el costo es aprender su contrato y aceptar sus dependencias.

Buenas prácticas al integrar una biblioteca o servicio externo:

1. **Leer la documentación** y comprobar la versión que usas; las firmas cambian entre versiones mayores.
2. **Aislar la dependencia** detrás de una capa propia si es probable cambiarla; no esparzas sus tipos por todo el código si no hace falta.
3. **Manejar sus errores**: una petición HTTP puede fallar por red, timeout, 4xx (error del cliente) o 5xx (del servidor). No asumas que siempre responde.
4. **Respetar la licencia**: revisa si permite uso comercial, requisitos de atribución o copyleft (ver [Ética, licencias y profesión](etica-licencias-y-profesion.html)).
5. **Fijar versiones y revisar actualizaciones**: `requirements.txt` con versiones fijas o lockfiles (`package-lock.json`, `poetry.lock`); actualizar periódicamente con pruebas.
6. **Cuidado con la cadena de suministro**: un paquete malicioso o abandonado puede comprometer el proyecto; verifica el origen y evita dependencias innecesarias.
7. **APIs web:** documenta claves de API fuera del código (variables de entorno), respeta límites de tasa, maneja reintentos, versiona la integración y nunca registres secretos.

En Python, el entorno virtual (`python3 -m venv .venv`) aísla las dependencias del proyecto; `pip install` instala y `pip freeze` lista. En Node, `npm install` y `package.json`. Los gestores de paquetes no son solo comodidad: reproducen el entorno en otra máquina y en CI.

### Ejemplo de uso de una API con manejo de errores

```python
import json
import urllib.error
import urllib.parse
import urllib.request

def obtiene_temperatura(ciudad):
    url = f"https://api.ejemplo.invalid/clima?ciudad={urllib.parse.quote(ciudad)}"
    try:
        with urllib.request.urlopen(url, timeout=5) as respuesta:
            if respuesta.status != 200:
                return None
            datos = json.load(respuesta)
    except (urllib.error.URLError, TimeoutError, ValueError) as error:
        print(f"No se pudo consultar el clima: {error}")
        return None
    return datos.get("temperatura")
```

El ejemplo es didáctico (el dominio no existe); lo importante es el timeout, el manejo de errores, la validación de la respuesta y no imprimir claves.

## Calidad continua: linters, tipos, pruebas y perfiles

- **Linter:** analiza el código sin ejecutarlo y señala errores probables, variables sin usar, estilos inconsistentes. En Python, `ruff` o `flake8`; en JS, ESLint; en C, `clang-tidy` y advertencias del compilador (`-Wall -Wextra`).
- **Formateador:** aplica un estilo uniforme automáticamente (Black, Prettier, clang-format). Elimina discusiones de estilo y hace los diffs más legibles.
- **Comprobador de tipos:** `mypy` o `pyright` en Python, TypeScript en JS, Rust o Haskell por diseño. Detectan errores antes de ejecutar (ver [Lenguajes y compilación](lenguajes-y-compilacion.html)).
- **Pruebas automatizadas:** unitarias, de integración y de regresión; se ejecutan en cada cambio con `unittest`/`pytest` o el marco del lenguaje (ver [Pruebas de software](pruebas-de-software.html)).
- **Perfilador:** mide dónde se consume el tiempo o la memoria (`cProfile`, `perf`, DevTools Performance). Sirve para optimizar con datos y no por intuición.
- **Sanitizadores:** AddressSanitizer y UndefinedBehaviorSanitizer en C/C++ detectan accesos fuera de límites y comportamiento indefinido.

No todas las herramientas son obligatorias en un proyecto pequeño, pero un flujo sano combina formateo, advertencias, pruebas y revisión. La integración continua (CI) automatiza estas comprobaciones en cada *push* (ver [Compilación, despliegue y CI](compilacion-despliegue-y-ci.html)).

## Cómo comprobar lo aprendido

1. Tienes un programa que falla solo cuando la lista está vacía. Describe los pasos que seguirías para reproducir y aislar el fallo. Respuesta esperada: ejecutar con lista vacía, localizar la función y línea con el depurador o trazas, formular hipótesis sobre la división por cero o índice fuera de rango, corregir y añadir prueba con lista vacía.
2. ¿Qué diferencia hay entre `next` y `step` en un depurador? Respuesta esperada: `next` ejecuta la línea actual sin entrar en funciones llamadas; `step` entra en la función llamada si la hay.
3. En `pdb`, escribe los comandos para poner un punto de interrupción en la línea 10, ejecutar el programa, ver la pila y continuar. Respuesta esperada: `b 10`, `run`, `w`, `c`.
4. ¿Por qué no debes validar datos de usuario con `assert`? Respuesta esperada: las aserciones pueden desactivarse con `python -O` y no son un mecanismo de manejo de errores para entradas externas; usa excepciones y validación explícita.
5. Menciona tres cosas que revisarías antes de añadir una biblioteca de terceros a tu proyecto. Respuesta esperada: licencia compatible, mantenimiento/versión y seguridad/origen; además de si de verdad necesitas la dependencia.
6. ¿Qué ventaja tiene un IDE frente a la terminal y qué ventaja tiene la terminal? Respuesta esperada: IDE integra navegación, depuración y refactorización; la terminal es portable, ligera y automatizable.
7. Explica cómo `git bisect` te ayuda a encontrar un bug que apareció en algún commit de las últimas 50 versiones. Respuesta esperada: marcas una versión buena y una mala y pruebas commits intermedios; la búsqueda binaria encuentra el primero malo en unas 6 pruebas.

## Lo que esta ficha no resuelve

- No sustituye la práctica de depurar proyectos reales ni cubre depuración remota, de kernel o de sistemas distribuidos.
- No enseña a fondo un IDE ni las herramientas de un lenguaje específico; presenta conceptos transferibles.
- No cubre seguridad de la cadena de suministro, firma de paquetes ni auditoría de dependencias en profundidad.
- No aborda perfilado avanzado de memoria ni optimización de rendimiento; eso pertenece a herramientas y rendimiento de sistemas.

## Preguntas para seguir explorando

- ¿Cómo reproducirías un fallo que solo ocurre en producción y no en tu máquina?
- ¿Qué ventaja tiene un punto de interrupción condicional frente a uno normal?
- ¿Cómo comprobarías que una biblioteca no ha cambiado su comportamiento al actualizar la versión?
- ¿Qué información nunca deberías registrar en un mensaje de error?
- ¿Cómo usarías un perfilador para saber si tu optimización vale la pena?
