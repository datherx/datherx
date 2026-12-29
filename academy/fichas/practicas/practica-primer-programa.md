---
titulo: "Práctica — calculadora de presupuesto con validación y pruebas"
slug: practica-primer-programa
tipo: practica
disciplina: Informática
tema: Programa en Python con funciones, listas, validación y pruebas
nivel: inicial
estado: verificado
fecha_revision: 2026-12-28
resumen: Práctica guiada para escribir una calculadora de presupuesto en Python que rechaza montos inválidos, calcula totales y pasa pruebas automáticas dentro de un entorno aislado.
prerrequisitos:
  - Haber leído Primer programa en Python y Control de flujo
  - Saber definir funciones sencillas con parámetros y return
  - Tener Python 3 en una máquina virtual, contenedor o entorno desechable
fundamentos:
  - Separar cálculo de entrada/salida hace que el programa se pueda probar
  - Las entradas del usuario se validan antes de usarlas
  - Los casos límite incluyen cero, montos negativos, texto y números no finitos
  - Una prueba automática comprueba resultados esperados y falla si algo se rompe
  - Redondear al presentar evita mostrar artefactos de punto flotante
relaciones:
  - prerrequisito:control-de-flujo
  - prerrequisito:funciones-y-modularidad
  - aplicacion_de:primer-programa-python
  - aplicacion_de:control-de-flujo
  - aplicacion_de:funciones-y-modularidad
  - aplicacion_de:colecciones-basicas
  - aplicacion_de:representacion-de-datos
  - parte_de:informatica-mapa
  - relacionado_con:proyecto-nivel-1
fuentes:
  - Python Software Foundation — «El tutorial de Python: Introducción informal a Python» — https://docs.python.org/es/3/tutorial/introduction.html
  - Python Software Foundation — «Errores y excepciones» — https://docs.python.org/es/3/tutorial/errors.html
  - Python Software Foundation — «Más herramientas para controlar el flujo: Definir funciones» — https://docs.python.org/es/3/tutorial/controlflow.html#defining-functions
  - Harvard University — CS50's Introduction to Programming with Python — https://cs50.harvard.edu/python/
limites:
  - Práctica de bajo riesgo: se ejecuta en una VM o contenedor de prueba con una carpeta temporal y datos inventados; no usa cuentas bancarias ni montos reales.
  - No cubre interfaz gráfica, persistencia en archivos, impuestos reales ni asesoría financiera. Los montos son un ejercicio de programación.
  - Usa float y redondeo a dos decimales porque es suficiente para practicar; en software financiero real se usan enteros en centavos o tipos decimales exactos.
  - Las pruebas incluidas cubren la lógica pedida; no garantizan que el programa esté libre de todos los errores posibles.
---

## Qué vas a construir

Un programa de línea de comandos en Python, `presupuesto.py`, que pide un presupuesto mensual y una lista de gastos inventados, valida cada entrada y muestra el total, el promedio, el gasto mayor y si se excedió el presupuesto. Lo importante no es la calculadora en sí, sino hacer que funcione también con entradas raras y poder demostrarlo con pruebas.

Esta práctica integra lo visto en [Representación de datos](representacion-de-datos.html), [Tu primer programa en Python](primer-programa-python.html), [Control de flujo](control-de-flujo.html), [Funciones y modularidad](funciones-y-modularidad.html) y [Colecciones básicas](colecciones-basicas.html).

## Materiales y entorno

- Una máquina virtual, un contenedor o una sesión en vivo desechable con Python 3.
- Una terminal y un editor de texto dentro de ese entorno.
- Datos inventados (por ejemplo, presupuesto 1000 y gastos 250.50, 120, 80.25). No uses información financiera real.
- No se necesita instalar nada adicional ni permisos de administrador.

Comprueba Python antes de empezar:

```sh
python3 --version
mkdir -p /tmp/practica-presupuesto
cd /tmp/practica-presupuesto
pwd
```

Trabaja únicamente dentro de esa carpeta temporal. Si quieres repasar por qué, lee [Práctica aislada](laboratorio-aislado-verificacion.html).

## Contrato de las funciones

Escribe las funciones con estos nombres y comportamiento; las pruebas las llaman directamente:

| Función | Entrada | Qué devuelve |
|---|---|---|
| `validar_monto(texto)` | texto recibido del usuario | un `float` mayor o igual a 0; lanza `ValueError` si no es número, es negativo, es `nan` o es infinito |
| `total_gastos(gastos)` | lista de números | la suma redondeada a dos decimales (`round(sum(gastos), 2)`) |
| `estado_presupuesto(presupuesto, gastos)` | presupuesto y lista de gastos | `"Dentro del presupuesto"` si el total es menor o igual al presupuesto; si no, `"Excedido en $X.XX"` con la diferencia a dos decimales |

Reglas:

- `validar_monto("12.50")` devuelve `12.5`; `" 0 "` es válido.
- `validar_monto("nan")`, `validar_monto("inf")`, `validar_monto("-5")` y `validar_monto("abc")` lanzan `ValueError`.
- El presupuesto y cada gasto se piden por teclado con `input()`. Si algo es inválido, se muestra un mensaje claro y se vuelve a pedir sin cerrar el programa.
- La cantidad de gastos debe ser un entero entre 1 y 50. Si no lo es, se informa y el programa termina sin calcular nada.
- El total, el promedio y el mayor gasto se muestran con dos decimales y símbolo `$`.

Pista útil: el redondeo a dos decimales en `estado_presupuesto` debe aplicarse antes de comparar y de restar, para que `total_gastos` y el mensaje usen el mismo valor.

## Procedimiento

### Paso 1: separar lógica y teclado

No pongas todo dentro de `main()`. Las tres funciones de cálculo deben recibir datos y devolver resultados sin llamar a `input()` ni a `print()`. Así se pueden probar de forma automática. `main()` se encarga de pedir, mostrar y llamar a las funciones.

Comprueba que las funciones no imprimen nada: si una función de cálculo imprime, tus pruebas se llenarán de texto y será más difícil reutilizarla.

### Paso 2: escribir las funciones de cálculo

Empieza por `validar_monto`. Convierte con `float(texto)`. Si la conversión falla, Python lanza `ValueError` y tú puedes dejar que se propague. Después comprueba los casos especiales:

- `valor < 0` → lanza `ValueError`.
- `valor` no es finito: `math.isfinite(valor)` es falso para `nan`, `inf` y `-inf`. Puedes usar `math.isfinite` o comparaciones; importa `math` si lo necesitas.

Luego implementa `total_gastos` y `estado_presupuesto` según la tabla.

### Paso 3: escribir el flujo de consola

En `main()`:

1. Pide el presupuesto con un ciclo hasta que `validar_monto` no falle.
2. Pide la cantidad de gastos. Si `int(...)` falla o el número no está entre 1 y 50, muestra un mensaje y sal del programa con un código distinto de cero o simplemente sin calcular.
3. Pide cada gasto con un bucle `for` de 1 a la cantidad; si es inválido, repite solo ese gasto.
4. Calcula total, promedio y máximo con las funciones y `max()`. Muestra el resultado con `f"{valor:.2f}"`.
5. Muestra el estado con `estado_presupuesto`.

Puedes estructurar el programa así:

```python
if __name__ == "__main__":
    main()
```

Esa línea evita que las pruebas pidan datos por teclado al importar el módulo. Recuerda que `import presupuesto` ejecuta el archivo; si `main()` estuviera fuera de esa guarda, las pruebas se quedarían esperando entrada.

### Paso 4: escribir las pruebas

Crea `pruebas_presupuesto.py` con este contenido exacto. No necesitas instalar nada; solo usa `assert` y `math.isclose`:

```python
import math
from presupuesto import validar_monto, total_gastos, estado_presupuesto

assert validar_monto("12.50") == 12.5
assert validar_monto(" 0 ") == 0.0
for malo in ("abc", "-5", "nan", "inf"):
    try:
        validar_monto(malo)
    except ValueError:
        pass
    else:
        raise AssertionError(f"Debió rechazar {malo!r}")

assert total_gastos([]) == 0.0
assert total_gastos([100, 50.25]) == 150.25
assert math.isclose(total_gastos([0.1, 0.2]), 0.3)
assert estado_presupuesto(1000, [500, 300]) == "Dentro del presupuesto"
assert estado_presupuesto(1000, [500, 600]) == "Excedido en $100.00"
print("Pruebas de presupuesto: OK")
```

Ejecuta:

```sh
python3 pruebas_presupuesto.py
```

Debe imprimir `Pruebas de presupuesto: OK` y terminar sin errores. Si una prueba falla, lee la línea del `assert` que se rompió y corrige primero la función correspondiente.

### Paso 5: probar la consola a mano

Añade también pruebas manuales con `python3 presupuesto.py`. Prueba al menos estos casos y anota la salida:

| Entrada | Qué debe pasar |
|---|---|
| Presupuesto `1000`, 2 gastos `250.50` y `120` | Total `$370.50`, promedio `$185.25`, mayor `$250.50`, «Dentro del presupuesto» |
| Presupuesto `100`, 2 gastos `60` y `50` | Total `$110.00`, «Excedido en $10.00» |
| Presupuesto `abc` y luego `500`; cantidad `0` y luego `2`; gasto `-3`, luego `10`, luego `20` | Rechaza `abc`, rechaza cantidad `0` y termina; si vuelves a ejecutar, rechaza `-3` y acepta `10` y `20` |
| Un gasto `0` | Es válido; no debe confundirse con una entrada vacía |

Cuando algo falle, comprueba si el error está en la función o en cómo la llama `main()`. Prueba una cosa a la vez.

### Paso 6: limpiar

Cuando termines, sal de la carpeta y borra solo la carpeta de práctica:

```sh
cd /tmp
pwd
ls -d /tmp/practica-presupuesto
rm -r /tmp/practica-presupuesto
[ -d /tmp/practica-presupuesto ] && echo "Aún existe" || echo "Limpieza OK"
```

Si `pwd` no muestra `/tmp` o la ruta no es exactamente `/tmp/practica-presupuesto`, no borres nada y revisa.

## Evidencia que debes guardar

1. El archivo `presupuesto.py` y el archivo `pruebas_presupuesto.py`.
2. La salida de `python3 pruebas_presupuesto.py`.
3. Una captura o copia de tres ejecuciones de consola: una dentro del presupuesto, una excedida y una con entrada inválida corregida.
4. Tres oraciones en tus notas: qué te costó más, qué error encontraste y cómo lo detectaste.

Puedes anotarlo en el cuaderno de [Prácticas](practicas.html) o en tus notas de [Mi aprendizaje](mi-aprendizaje.html). Recuerda que esos datos se guardan solo en tu navegador.

## Cómo se evalúa

| Criterio | Puntos |
|---|---:|
| Las tres funciones cumplen el contrato | 35 |
| `pruebas_presupuesto.py` pasa completo | 25 |
| Entradas inválidas se rechazan sin cerrar el programa en los puntos pedidos | 15 |
| Cálculos y formato de salida correctos (`$`, dos decimales) | 15 |
| Evidencia y explicación breve de un error corregido | 10 |
| **Total** | **100** |

Aprueba con 70 o más y con las pruebas automáticas en verde. Esta rúbrica es para autoevaluarte; no es una calificación oficial ni sustituye la revisión de una persona competente.

## Errores frecuentes

- **Llamar a `input()` dentro de las funciones de cálculo.** Las pruebas se bloquean; mantén la lógica separada.
- **Aceptar `nan` o `inf`.** `float("nan")` y `float("inf")` no lanzan error por sí solos; hay que comprobar que el número sea finito.
- **Redondear solo al imprimir.** El total puede ser `109.99999999999999`; redondea antes de comparar con el presupuesto.
- **Usar `if cantidad <= 0` sin comprobar el `ValueError` de `int()`.** Si escriben `dos`, el programa se cae con un error crudo; conviértelo y valida.
- **Dividir entre cero con lista vacía.** En el flujo normal la cantidad mínima es 1, pero una función bien hecha también debe funcionar si se prueba con `[]`.
- **Creer que `assert` está activo siempre.** En Python normal sí; si ejecutas con `python3 -O`, los `assert` se omiten. Para esta práctica ejecuta normal, sin `-O`.

## Preguntas para seguir explorando

- ¿Por qué es útil que `validar_monto` lance `ValueError` en lugar de imprimir el error y devolver `None`?
- ¿Cómo cambiarías el programa para que acepte montos con coma decimal, como `12,50`?
- ¿Qué prueba agregarías para un presupuesto de `0` con gastos de `0`?
- Si tuvieras que guardar los gastos en un archivo, ¿qué parte del programa cambiaría y cuál se quedaría igual?

Cuando domines esta práctica, el [Proyecto de Nivel 1](proyecto-nivel-1.html) te pide construir una herramienta completa con pruebas, README e historial en Git.

¿Quieres practicar antes con ejercicios cortos? En [DatherX Códice](https://datherx.github.io/codice/) hay 16 ejercicios interactivos de las seis primeras fichas de Informática Nivel 1; también puedes ver cómo funciona en [Laboratorios](laboratorios.html).
