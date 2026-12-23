---
titulo: "Proyecto de Nivel 2 — almacén con tabla hash propia y pila de deshacer"
slug: proyecto-nivel-2
tipo: practica
disciplina: Informática
tema: Proyecto integrador: tabla hash con encadenamiento, pila de deshacer, validación, pruebas y Git
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-22
resumen: Proyecto integrador del Nivel 2 para construir en una VM una herramienta de línea de comandos que gestiona un almacén inventado con una tabla hash propia con encadenamiento, una pila para deshacer ventas, validación estricta de entradas, pruebas automáticas, README e historial en Git.
prerrequisitos:
  - Haber leído Tablas hash, Listas, pilas y colas y Funciones y modularidad
  - Haber completado la práctica de estructuras o demostrar lo equivalente
  - Saber usar la terminal, archivos y Git local
  - Tener Python 3 y Git en una VM o contenedor de práctica
fundamentos:
  - Una tabla hash propia con encadenamiento resuelve colisiones guardando listas de pares en cada cubeta
  - Una pila permite deshacer ventas en orden inverso al que se hicieron
  - Los precios se guardan en centavos para evitar errores de redondeo de punto flotante
  - La entrada se valida antes de modificar el estado; un comando inválido no debe dejar datos a medias
  - Las pruebas cubren colisiones, estados vacíos, errores y códigos de salida
relaciones:
  - parte_de:informatica-mapa
  - prerrequisito:tablas-hash
  - prerrequisito:listas-pilas-y-colas
  - prerrequisito:funciones-y-modularidad
  - prerrequisito:terminal-y-archivos
  - prerrequisito:control-de-versiones
  - aplicacion_de:practica-estructuras
  - relacionado_con:proyecto-nivel-1
  - relacionado_con:complejidad-algoritmica
fuentes:
  - Miller y Ranum — «Hashing» (Problem Solving with Algorithms and Data Structures) — https://runestone.academy/ns/books/published/pythonds/SortSearch/Hashing.html
  - Pat Morin — Open Data Structures (edición Python) — https://opendatastructures.org/
  - Python Software Foundation — «Built-in Types» — https://docs.python.org/es/3/library/stdtypes.html
  - Python Software Foundation — «Errores y excepciones» — https://docs.python.org/es/3/tutorial/errors.html
  - Python Software Foundation — «unittest: Unit testing framework» — https://docs.python.org/es/3/library/unittest.html
  - Chacon y Straub — Pro Git (2.ª edición), «Fundamentos de Git: Guardando cambios en el Repositorio» — https://git-scm.com/book/es/v2/Fundamentos-de-Git-Guardando-cambios-en-el-Repositorio
limites:
  - Proyecto de bajo riesgo: se hace en una VM, contenedor o carpeta temporal con archivos y datos inventados. No usa datos personales ni requiere publicar en internet.
  - La tabla hash tiene capacidad fija y no redimensiona; es un ejercicio para entender colisiones, no una alternativa a dict en producción.
  - No hay persistencia en disco: cada ejecución empieza con un almacén vacío y el estado vive solo en memoria durante el procesamiento del archivo.
  - La autoevaluación con rúbrica no es una calificación oficial ni certifica competencia profesional; requiere revisión por una persona competente y todavía no se ha aplicado a estudiantes.
---

## El proyecto

Construir `almacen.py`, una herramienta de línea de comandos en Python que lee un archivo de comandos y administra el inventario de un almacén inventado: agrega productos, vende unidades, deshace la última venta y lista el inventario con su valor total. Internamente debes usar una **tabla hash propia con encadenamiento** para asociar cada código con su cantidad y precio, y una **pila** para recordar las ventas y poder deshacerlas en orden inverso.

El objetivo es integrar el Nivel 2: estructuras de datos propias, análisis de colisiones, validación de entradas, pruebas automáticas, documentación y Git. No basta con que el programa «funcione» con el ejemplo bonito: debe rechazar entradas inválidas sin corromper el estado y explicar los errores sin tracebacks.

## Materiales y entorno

- Una VM o contenedor desechable con Python 3 y Git instalados.
- Terminal y editor de texto.
- Archivos de comandos inventados: `comandos.txt`, `comandos_con_error.txt` y casos límite que tú agregues.
- **Nivel de riesgo: bajo.** Trabaja en una carpeta temporal o en la VM, sin `sudo`, sin datos reales y sin subir nada a un remoto.

Prepara el espacio:

```sh
python3 --version
git --version
mkdir -p /tmp/proyecto-nivel2
cd /tmp/proyecto-nivel2
git init -b main
git config user.name "Estudiante Prueba"
git config user.email "estudiante@example.invalid"
```

La identidad de ejemplo es inventada y local al repositorio si usas `git config` sin `--global`. No publiques el repositorio.

## Requisitos funcionales

### Interfaz de línea de comandos

```sh
python3 almacen.py ARCHIVO
```

- Si no se pasa exactamente un archivo (cero o más de uno), imprime `Uso: python3 almacen.py ARCHIVO` en **error estándar** y termina con código `2`.
- Si el archivo no existe o no se puede leer como UTF-8, imprime un error claro en error estándar y termina con código `1`, sin traceback.
- Cada línea del archivo es un comando. Las líneas vacías y las que empiezan con `#` después de quitar espacios se ignoran.
- Los comandos válidos escriben su resultado en **salida estándar**. Un comando inválido escribe `Línea N: ERROR: mensaje` en **error estándar** y se continúa con la siguiente línea; no debe modificar el estado.
- Al terminar, si no hubo errores devuelve código `0`; si hubo al menos un error devuelve `1`.

### Comandos

| Comando | Formato | Reglas |
|---|---|---|
| Agregar | `agregar CODIGO CANTIDAD PRECIO` | Código normalizado a mayúsculas, de 1 a 8 letras o dígitos, empieza con letra (`[A-Z][A-Z0-9]{0,7}`). No debe existir ya. Cantidad entera mayor que 0. Precio no negativo con hasta dos decimales. |
| Vender | `vender CODIGO CANTIDAD` | El código debe existir. Cantidad entera mayor que 0 y no mayor que el stock. Descuenta y apila la venta para poder deshacerla. |
| Deshacer | `deshacer` | Sin argumentos. Restaura el stock de la última venta. Si no hay ventas pendientes, error. |
| Listar | `listar` | Sin argumentos. Muestra los productos ordenados por código y el total del inventario. |

Reglas generales:

- Los comandos no distinguen mayúsculas de minúsculas: `agregar` y `AGREGAR` son lo mismo.
- El código se normaliza con `strip().upper()`.
- Las cantidades y precios se leen como texto y se validan con expresiones regulares o comprobaciones equivalentes antes de convertirlos; no uses `float` para el precio.
- Los precios se guardan en **centavos** (entero). `10` son `1000` centavos, `10.5` son `1050` y `10.50` son `1050`.
- El total del inventario es la suma de `cantidad * precio_centavos` de todos los productos.
- Las ventas se deshacen en orden LIFO: la última venta es la primera en restaurarse.
- Un error en una línea no debe dejar el almacén a medias ni afectar las demás líneas.

### Formato de salida

Para `agregar`, `vender` y `deshacer`:

```text
Agregado: A1 (5 unidades a $10.50)
Vendido: A1 x2 (quedan 3)
Deshecho: A1 x2 (quedan 5)
```

Para `listar`, una línea por producto ordenado por código y luego el total:

```text
A1: 3 unidades a $10.50
B2: 2 unidades a $3.00
Total: $37.50
```

Un precio de `0` se muestra `$0.00`; uno de `3` se muestra `$3.00`. El formato siempre lleva signo de pesos y exactamente dos decimales.

Si un comando tiene número incorrecto de argumentos, usa un mensaje de uso claro, por ejemplo `uso: agregar CODIGO CANTIDAD PRECIO` o `uso: deshacer`. Los mensajes exactos de validación pueden variar, pero deben ser en español, claros y no incluir tracebacks.

## Contrato de clases y funciones

El módulo `almacen.py` debe poder importarse sin ejecutar la interfaz de línea de comandos y definir:

| Elemento | Comportamiento |
|---|---|
| `validar_codigo(texto)` | normaliza a mayúsculas y valida; devuelve el código o lanza `ValueError` |
| `validar_cantidad(texto)` | acepta solo dígitos que representen un entero mayor que 0; devuelve el entero o lanza `ValueError` |
| `validar_precio(texto)` | acepta un número no negativo con hasta dos decimales; devuelve centavos como entero o lanza `ValueError` |
| `formato_centavos(centavos)` | devuelve `$X.XX` con dos decimales, por ejemplo `$10.50` |
| `hash_clave(clave, capacidad)` | hash polinómico `total = (total * 31 + ord(caracter)) % capacidad`; devuelve un índice válido |
| `TablaHash(capacidad=17)` | tabla con encadenamiento; métodos `poner(clave, valor)`, `obtener(clave)`, `existe(clave)`, `quitar(clave)`, `claves()`, `__len__()` |
| `Pila()` | pila LIFO con `apilar(valor)`, `desapilar()`, `esta_vacia()`, `__len__()`; lanza `IndexError` al desapilar vacía |
| `Almacen(capacidad=17)` | usa la tabla y la pila; métodos `agregar(codigo, cantidad, precio_centavos)`, `vender(codigo, cantidad)`, `deshacer()`, `listar()`, `valor_total_centavos()`, `reporte()` |
| `procesar_comandos(texto)` | procesa un texto completo y devuelve `(salidas, errores)`, ambas listas de cadenas |
| `main(argv=None)` | maneja la interfaz de línea de comandos y devuelve el código de salida |

Reglas de `TablaHash`:

- Al insertar una clave nueva en una cubeta que ya tiene elementos, se agrega al final de la lista de esa cubeta (encadenamiento).
- Insertar una clave existente **reemplaza** su valor y no aumenta el tamaño.
- `obtener` y `quitar` lanzan `KeyError` si la clave no existe.
- El índice de una clave se calcula siempre con `hash_clave(clave, self.capacidad)`.
- Fuerza una colisión en tus pruebas con capacidad `2` y las claves `"A"` y `"C"`: ambas deben caer en la cubeta `1`.

## Ejemplos verificables

Crea `comandos.txt`:

```text
# Lunes
agregar A1 5 10.50
agregar B2 2 3
vender A1 2
listar
```

Al ejecutar `python3 almacen.py comandos.txt` la salida estándar debe ser exactamente:

```text
Agregado: A1 (5 unidades a $10.50)
Agregado: B2 (2 unidades a $3.00)
Vendido: A1 x2 (quedan 3)
A1: 3 unidades a $10.50
B2: 2 unidades a $3.00
Total: $37.50
```

y el código de salida `0`, sin nada en error estándar.

Crea `comandos_con_error.txt`:

```text
# Prueba con error
agregar A1 5 10.50
agregar B2 2 3
vender A1 2
listar
vender A1 10
deshacer
listar
```

La línea 6 intenta vender más de lo disponible. La salida estándar debe contener los resultados del ejemplo anterior, después:

```text
Deshecho: A1 x2 (quedan 5)
A1: 5 unidades a $10.50
B2: 2 unidades a $3.00
Total: $58.50
```

y el error estándar debe contener:

```text
Línea 6: ERROR: Stock insuficiente para A1
```

El código de salida debe ser `1`. Observa que el error de la línea 6 no detuvo el programa: las líneas 7 y 8 se procesaron normalmente.

Si ejecutas `python3 almacen.py` sin argumentos, debe mostrar `Uso: python3 almacen.py ARCHIVO` en error estándar y devolver `2`. Si pasas un archivo inexistente, debe mostrar un error claro en error estándar, sin traceback, y devolver `1`.

## Entregables

1. `almacen.py` con la implementación completa y la guarda `if __name__ == "__main__":`.
2. `pruebas_almacen.py` con al menos 12 pruebas automáticas que cubran validadores, colisión en la tabla hash, pila, almacén, errores de comandos y línea de comandos con `subprocess.run`. Puedes empezar con la base de la Fase 1 y ampliarla.
3. `comandos.txt` y `comandos_con_error.txt` con el contenido indicado.
4. `README.md` con qué hace el programa, requisitos, cómo ejecutarlo, un ejemplo real de salida, cómo correr las pruebas, formato de comandos y límites.
5. Repositorio Git local con al menos 6 commits significativos, un `.gitignore` y una rama de mejora fusionada en `main`.
6. `entrega.md` con la evidencia: salida de las pruebas, ejecuciones de consola con códigos de salida, autoevaluación con la rúbrica y una explicación de cómo resolviste las colisiones.

## Fases de trabajo

### Fase 1: validadores y pruebas base

Crea `comandos.txt`, `comandos_con_error.txt` y `pruebas_almacen.py` con esta base. Al inicio fallará porque el módulo no existe; eso es esperado. Haz un commit inicial con la especificación o los archivos de ejemplo.

```python
import subprocess
import sys

from almacen import (
    Almacen,
    Pila,
    TablaHash,
    formato_centavos,
    hash_clave,
    procesar_comandos,
    validar_cantidad,
    validar_codigo,
    validar_precio,
)

assert formato_centavos(0) == "$0.00"
assert formato_centavos(1050) == "$10.50"
assert formato_centavos(305) == "$3.05"

assert validar_codigo("a1") == "A1"
for malo in ("", "1A", "A-1", "ABCDEFGHI"):
    try:
        validar_codigo(malo)
    except ValueError:
        pass
    else:
        raise AssertionError(f"código inválido aceptado: {malo!r}")

assert validar_cantidad("5") == 5
for malo in ("0", "-2", "2.5", "abc"):
    try:
        validar_cantidad(malo)
    except ValueError:
        pass
    else:
        raise AssertionError(f"cantidad inválida aceptada: {malo!r}")

assert validar_precio("10") == 1000
assert validar_precio("10.5") == 1050
assert validar_precio("10.50") == 1050
assert validar_precio("0") == 0
for malo in ("-1", "10.555", "10,5", "abc"):
    try:
        validar_precio(malo)
    except ValueError:
        pass
    else:
        raise AssertionError(f"precio inválido aceptado: {malo!r}")

print("Pruebas de validadores: OK")
```

Implementa primero los validadores y `formato_centavos` hasta que este bloque pase. Recuerda que `validar_precio` debe devolver centavos sin usar `float`: separa parte entera y decimales, o multiplica de forma entera.

### Fase 2: tabla hash con encadenamiento

Implementa `hash_clave` y `TablaHash`. Prueba la colisión forzada:

```python
assert hash_clave("A", 2) == hash_clave("C", 2) == 1
tabla = TablaHash(capacidad=2)
tabla.poner("A", 1)
tabla.poner("C", 2)
assert len(tabla) == 2
assert tabla.obtener("A") == 1 and tabla.obtener("C") == 2
assert sorted(tabla.claves()) == ["A", "C"]
tabla.poner("A", 9)
assert len(tabla) == 2 and tabla.obtener("A") == 9
assert tabla.quitar("C") == 2 and not tabla.existe("C")
```

Comprueba también que `obtener("C")` lance `KeyError` después de quitarla. Haz commits pequeños por cada método o corrección.

### Fase 3: pila, almacén y comandos

Implementa `Pila` y luego `Almacen` usando `TablaHash` y `Pila`. Revisa que:

- `agregar` valide y rechace códigos duplicados sin cambiar el estado.
- `vender` verifique existencia, cantidad y stock antes de modificar nada.
- `deshacer` saque la última venta de la pila y reponga el stock; si la pila está vacía, lance `ValueError`.
- `listar` devuelva las tuplas `(codigo, cantidad, precio_centavos)` ordenadas por código.
- `reporte` devuelva líneas de texto con el formato exigido y el total.

Después implementa `procesar_comandos` y `main`. Prueba el ejemplo `comandos.txt` a mano antes de automatizarlo.

### Fase 4: pruebas de integración y casos límite

Agrega a `pruebas_almacen.py` pruebas del almacén, de `procesar_comandos` y de línea de comandos:

```python
# Colisión deliberada con capacidad 2.
assert hash_clave("A", 2) == hash_clave("C", 2)
tabla = TablaHash(capacidad=2)
tabla.poner("A", 1)
tabla.poner("C", 2)
assert len(tabla) == 2
assert tabla.obtener("A") == 1 and tabla.obtener("C") == 2
assert sorted(tabla.claves()) == ["A", "C"]
tabla.poner("A", 9)  # reemplaza sin cambiar el tamaño
assert len(tabla) == 2 and tabla.obtener("A") == 9
assert tabla.quitar("C") == 2 and not tabla.existe("C")
try:
    tabla.obtener("C")
except KeyError:
    pass
else:
    raise AssertionError("obtener una clave ausente debió lanzar KeyError")

pila = Pila()
assert pila.esta_vacia()
pila.apilar("uno")
pila.apilar("dos")
assert pila.desapilar() == "dos"
assert pila.desapilar() == "uno"
try:
    pila.desapilar()
except IndexError:
    pass
else:
    raise AssertionError("desapilar una pila vacía debió lanzar IndexError")

almacen = Almacen()
assert almacen.agregar("a1", 5, 1050) == "Agregado: A1 (5 unidades a $10.50)"
assert almacen.listar() == [("A1", 5, 1050)]
assert almacen.valor_total_centavos() == 5250
assert almacen.vender("A1", 2) == "Vendido: A1 x2 (quedan 3)"
try:
    almacen.vender("A1", 10)
except ValueError:
    pass
else:
    raise AssertionError("vender más de lo disponible debió fallar")
assert almacen.listar() == [("A1", 3, 1050)]
assert almacen.deshacer() == "Deshecho: A1 x2 (quedan 5)"
try:
    almacen.deshacer()
except ValueError:
    pass
else:
    raise AssertionError("deshacer sin ventas debió fallar")
try:
    almacen.agregar("A1", 1, 100)
except ValueError:
    pass
else:
    raise AssertionError("agregar un código duplicado debió fallar")

texto = """# Lunes
agregar A1 5 10.50
agregar B2 2 3
vender A1 2
listar
"""
salidas, errores = procesar_comandos(texto)
assert errores == []
assert salidas == [
    "Agregado: A1 (5 unidades a $10.50)",
    "Agregado: B2 (2 unidades a $3.00)",
    "Vendido: A1 x2 (quedan 3)",
    "A1: 3 unidades a $10.50",
    "B2: 2 unidades a $3.00",
    "Total: $37.50",
]

salidas, errores = procesar_comandos("vender A1 1\nagregar A1 2 1.5\nvender A1 99\nlistar\n")
assert errores[0] == "Línea 1: ERROR: Código no encontrado: A1"
assert errores[1] == "Línea 3: ERROR: Stock insuficiente para A1"
assert salidas == [
    "Agregado: A1 (2 unidades a $1.50)",
    "A1: 2 unidades a $1.50",
    "Total: $3.00",
]
assert len(errores) == 2

resultado = subprocess.run(
    [sys.executable, "almacen.py", "comandos.txt"],
    capture_output=True, text=True, check=False,
)
assert resultado.returncode == 0, resultado
assert resultado.stderr == ""
assert "Total: $37.50" in resultado.stdout

resultado = subprocess.run(
    [sys.executable, "almacen.py", "no-existe.txt"],
    capture_output=True, text=True, check=False,
)
assert resultado.returncode == 1
assert "no se pudo leer" in resultado.stderr and "Traceback" not in resultado.stderr

resultado = subprocess.run(
    [sys.executable, "almacen.py"],
    capture_output=True, text=True, check=False,
)
assert resultado.returncode == 2
assert "Uso:" in resultado.stderr

print("Pruebas de almacén: OK")
```

Puedes separar estas pruebas en funciones o archivos si prefieres; lo importante es que todas se ejecuten con un comando y pasen. Prueba además estos casos límite y anótalos en `entrega.md`:

| Caso | Qué comprobar |
|---|---|
| Dos ventas y luego dos `deshacer` | El stock vuelve al valor inicial en orden inverso |
| `deshacer` sin ventas | Error en esa línea y el almacén no cambia |
| Código duplicado | Error y el stock original se conserva |
| Precio con tres decimales, coma o negativo | Error sin modificar el almacén |
| Línea con comando desconocido | Error con el número de línea y se continúa |
| Comentarios y líneas vacías | Se ignoran sin generar salida ni error |

### Fase 5: README, rama y cierre

1. Crea una rama `mejora`, por ejemplo para aceptar `deshacer N` (deshacer varias ventas) o para mostrar un mensaje claro cuando el archivo es un directorio. Haz el cambio con su prueba, confirma y fusiona en `main` con `git merge mejora`. No borres la rama hasta confirmar la fusión.
2. Escribe el `README.md` con un ejemplo de ejecución real, no inventado.
3. Crea `.gitignore` con `__pycache__/`, `*.pyc` y `*.tmp`.
4. Revisa `git status` y `git log --oneline --graph --decorate`. No debe haber archivos basura ni credenciales.
5. Completa `entrega.md` con la evidencia y ejecuta una última vez todas las pruebas.

## Rúbrica de autoevaluación

| Criterio | Puntos |
|---|---:|
| Funcionalidad: comandos, formato, totales y orden por código correctos | 25 |
| `TablaHash` propia con encadenamiento, colisión forzada y reemplazo sin duplicar tamaño | 20 |
| `Pila` y `deshacer` funcionan en orden LIFO, incluidos errores de vacío y stock | 15 |
| Validación de entradas inválidas sin corromper el estado | 15 |
| Pruebas automáticas (al menos 12) y códigos de salida 0, 1 y 2 comprobados | 15 |
| README, `entrega.md` y Git (6 commits, rama fusionada, `.gitignore`) | 10 |
| **Total** | **100** |

Se considera terminado con 70 o más puntos, todas las pruebas en verde y la limpieza verificada. Si no puedes marcar un criterio con evidencia, no te des los puntos; anota qué falta.

## Definición de terminado

- [ ] `python3 pruebas_almacen.py` pasa completo en la VM.
- [ ] `python3 almacen.py comandos.txt` da la salida exacta y código 0.
- [ ] `python3 almacen.py comandos_con_error.txt` da el código 1, el error en `stderr` y el resto en `stdout`.
- [ ] Los códigos 0, 1 y 2 están comprobados a mano y con pruebas.
- [ ] La colisión de `"A"` y `"C"` con capacidad 2 está probada y explicada.
- [ ] El README permite a otra persona ejecutar el proyecto sin preguntarte.
- [ ] Hay al menos 6 commits con mensajes claros y una rama fusionada.
- [ ] `git status` está limpio o solo muestra archivos temporales ignorados.
- [ ] No se usaron datos reales ni se publicó nada en internet.
- [ ] La autoevaluación tiene evidencia y reconoce lo que falta.

## Cómo guardar y limpiar

Conserva el proyecto dentro de la VM o copia la carpeta si quieres seguir mejorándolo. Si trabajaste en `/tmp/proyecto-nivel2`, comprueba la ruta antes de borrar:

```sh
cd /tmp
pwd
ls -d /tmp/proyecto-nivel2
```

Solo si la ruta es exactamente esa y ya guardaste tus evidencias, puedes eliminarla con `rm -r /tmp/proyecto-nivel2`. Si tienes dudas, no borres.

## Límites y honestidad

- Este proyecto demuestra comprensión práctica de tablas hash con encadenamiento, pilas, validación, pruebas y Git; no demuestra por sí solo nivel profesional ni sustituye una revisión competente.
- La tabla tiene capacidad fija y no redimensiona; en un programa real con claves desconocidas conviene controlar el factor de carga o usar `dict`.
- El programa no guarda datos en disco ni maneja concurrencia, archivos gigantes o varios usuarios.
- La rúbrica es de autoevaluación. Todavía no hay revisión externa ni prueba con estudiantes; queda pendiente y se declara.
- Si usas ayuda de otra persona o de una herramienta, decláralo en `entrega.md` y asegúrate de poder explicar cada línea que entregas.

## Preguntas para seguir explorando

- ¿Qué cambiarías para redimensionar la tabla cuando el factor de carga supere 0.75?
- ¿Cómo modificarías `deshacer` para deshacer las últimas `N` ventas y qué pasaría si hay menos de `N`?
- ¿Por qué es más seguro guardar precios en centavos que en `float`? Da un ejemplo de error de redondeo.
- ¿Qué registra pasarías si tuvieras que guardar el historial del almacén en un archivo de texto?

Al terminar, actualiza tu avance en [Mi aprendizaje](mi-aprendizaje.html) y revisa el mapa de [Informática](informatica-mapa.html) para ver qué hay en el Nivel 3 y qué pendientes siguen en el Nivel 4.
