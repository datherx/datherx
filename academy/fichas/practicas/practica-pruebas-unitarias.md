---
titulo: "Práctica — pruebas unitarias, cobertura y TDD en Python"
slug: practica-pruebas-unitarias
tipo: practica
disciplina: Informática
tema: Pruebas unitarias con unittest, casos límite, cobertura y ciclo rojo-verde-refactor
nivel: profundo
estado: verificado
fecha_revision: 2026-12-22
resumen: Práctica guiada para escribir un módulo de cálculo de totales con reglas de validación y redondeo, probarlo con unittest usando casos normales, límite y de error, comprobar que las pruebas detectan un error introducido a propósito y agregar una función nueva siguiendo el ciclo rojo-verde-refactor de TDD.
prerrequisitos:
  - Haber leído Pruebas de software, Funciones y modularidad y Control de flujo
  - Saber usar la terminal, crear archivos y ejecutar scripts de Python
  - Tener Python 3.8 o superior en una VM, contenedor o carpeta temporal desechable
fundamentos:
  - Una prueba prepara un estado, ejecuta una acción y compara el resultado con lo esperado
  - Las particiones de equivalencia y los valores frontera eligen casos útiles con pocos ejemplos
  - Las pruebas de error comprueban que una entrada inválida falla con la excepción correcta
  - Una prueba debe poder ejecutarse sola, en cualquier orden y sin depender del entorno
  - La cobertura mide líneas ejecutadas, no la calidad de las afirmaciones
  - En TDD se escribe primero una prueba que falla, luego el código mínimo y después se refactoriza
relaciones:
  - prerrequisito:pruebas-de-software
  - prerrequisito:funciones-y-modularidad
  - prerrequisito:control-de-flujo
  - aplicacion_de:pruebas-de-software
  - parte_de:informatica-mapa
  - relacionado_con:practica-primer-programa
  - relacionado_con:proyecto-nivel-1
  - relacionado_con:proyecto-nivel-2
  - relacionado_con:proyecto-integrador-informatica
fuentes:
  - Python Software Foundation — «unittest — Unit testing framework» — https://docs.python.org/es/3/library/unittest.html
  - Python Software Foundation — «doctest — Test interactive Python examples» — https://docs.python.org/es/3/library/doctest.html
  - pytest — «Documentación de pytest» — https://docs.pytest.org/en/stable/
  - Coverage.py — «Coverage.py documentation» — https://coverage.readthedocs.io/en/latest/
  - Hypothesis — «What is Hypothesis?» — https://hypothesis.readthedocs.io/en/latest/
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Software Engineering — https://csed.acm.org/software-engineering/
  - Martin Fowler — «Test Pyramid» — https://martinfowler.com/bliki/TestPyramid.html
limites:
  - Práctica de bajo riesgo: se ejecuta en una carpeta temporal o VM con datos inventados; no usa red, servicios externos ni datos personales.
  - Se usa solo la biblioteca estándar de Python; coverage, pytest y Hypothesis son opcionales y sirven para ampliar lo aprendido.
  - El módulo de descuentos es un ejemplo didáctico, no un sistema de facturación: no cubre impuestos, monedas, concurrencia ni redondeos legales.
  - La rúbrica es de autoevaluación; no es una calificación oficial ni sustituye revisión por una persona competente.
  - Los ejemplos y sus pruebas se ejecutaron con Python 3 en una carpeta temporal antes de publicar esta ficha; los resultados que se muestran son reales.
---

## Qué vas a construir

Un módulo `descuentos.py` con dos funciones:

- `calcular_total(precio_centavos, cantidad, descuento_pct=0)`: devuelve el total en centavos aplicando el descuento y redondeando **hacia arriba** al centavo.
- `agregar_envio(total_centavos, envio_centavos=499, umbral_gratis=5000)`: suma el envío solo si el total es menor al umbral.

Ambas validan sus entradas y lanzan `ValueError` si algo es inválido. Después escribirás una suite `test_descuentos.py` con `unittest` que cubra casos normales, fronteras, errores y un caso de redondeo que engaña fácilmente. Medirás la cobertura (opcional), comprobarás que las pruebas detectan un error sembrado a propósito y agregarás `agregar_envio` siguiendo el ciclo **rojo → verde → refactor** de TDD.

La práctica aplica [Pruebas de software](pruebas-de-software.html) y se apoya en [Funciones y modularidad](funciones-y-modularidad.html).

## Materiales y entorno

- Una VM Linux, un contenedor o una carpeta temporal desechable con Python 3.8 o superior.
- Terminal y editor de texto.
- No necesitas instalar paquetes: todo funciona con la biblioteca estándar. Opcionalmente, si tienes `coverage` instalado en la VM, puedes medir cobertura.
- **Nivel de riesgo: bajo.** No hay red, ni `sudo`, ni datos reales; precios, cantidades y nombres son inventados.

Prepara el espacio:

```sh
python3 --version
mkdir -p /tmp/practica-pruebas-unitarias
cd /tmp/practica-pruebas-unitarias
pwd
```

Si `pwd` no muestra `/tmp/practica-pruebas-unitarias`, detente y revisa.

## Procedimiento

### Paso 1: escribir la primera versión de descuentos.py

Crea `descuentos.py` con la función `calcular_total`. Las reglas del contrato son:

- `precio_centavos`: entero entre 0 y 10 000 000 (incluidos).
- `cantidad`: entero entre 1 y 999 (incluidos).
- `descuento_pct`: entero entre 0 y 50 (incluidos).
- Los valores booleanos (`True`, `False`) y los números flotantes se rechazan con `ValueError`; en Python `bool` es una subclase de `int` y es fácil aceptarlo por error.
- El total se redondea hacia arriba al centavo: `(precio * cantidad * (100 - descuento) + 99) // 100`.

```python
"""Cálculo de totales de un carrito con redondeo hacia arriba al centavo."""

PRECIO_MAXIMO = 10_000_000
CANTIDAD_MAXIMA = 999
DESCUENTO_MAXIMO = 50


def _entero(valor, nombre):
    if isinstance(valor, bool) or not isinstance(valor, int):
        raise ValueError(f"{nombre} debe ser un entero")
    return valor


def calcular_total(precio_centavos, cantidad, descuento_pct=0):
    precio_centavos = _entero(precio_centavos, "precio_centavos")
    cantidad = _entero(cantidad, "cantidad")
    descuento_pct = _entero(descuento_pct, "descuento_pct")
    if not (0 <= precio_centavos <= PRECIO_MAXIMO):
        raise ValueError("precio_centavos fuera de rango")
    if not (1 <= cantidad <= CANTIDAD_MAXIMA):
        raise ValueError("cantidad fuera de rango")
    if not (0 <= descuento_pct <= DESCUENTO_MAXIMO):
        raise ValueError("descuento_pct fuera de rango")
    bruto = precio_centavos * cantidad
    con_descuento = bruto * (100 - descuento_pct)
    return (con_descuento + 99) // 100
```

Prueba rápida antes de escribir la suite:

```sh
python3 -c "from descuentos import calcular_total; print(calcular_total(1000, 3, 10), calcular_total(6, 1, 25))"
```

Debe imprimir `2700 5`. La segunda salida es la clave del ejercicio: `6 × 1 × 0.75 = 4.5` centavos, y el contrato exige redondear hacia arriba a `5`; si alguien usa división entera simple (`// 100`), obtiene `4`.

### Paso 2: escribir las pruebas de calcular_total

Crea `test_descuentos.py`. Incluye casos normales, fronteras, una tabla con `subTest` y una lista de entradas inválidas. Observa que cada prueba tiene un nombre descriptivo y no depende de las demás.

```python
import unittest

from descuentos import calcular_total


class TestCalcularTotal(unittest.TestCase):
    def test_caso_normal_sin_descuento(self):
        self.assertEqual(calcular_total(1000, 3, 0), 3000)

    def test_caso_normal_con_descuento(self):
        self.assertEqual(calcular_total(1000, 3, 10), 2700)

    def test_redondeo_hacia_arriba_en_media_unidad(self):
        self.assertEqual(calcular_total(6, 1, 25), 5)

    def test_cantidad_minima_y_maxima(self):
        self.assertEqual(calcular_total(1000, 1, 0), 1000)
        self.assertEqual(calcular_total(1, 999, 0), 999)

    def test_precio_cero_es_valido(self):
        self.assertEqual(calcular_total(0, 1, 0), 0)

    def test_descuento_maximo_permitido(self):
        self.assertEqual(calcular_total(1000, 1, 50), 500)

    def test_tabla_de_casos(self):
        casos = [
            ((1000, 3, 10), 2700),
            ((999, 1, 0), 999),
            ((6, 1, 25), 5),
            ((1, 1, 50), 1),
        ]
        for entrada, esperado in casos:
            with self.subTest(entrada=entrada):
                self.assertEqual(calcular_total(*entrada), esperado)

    def test_entradas_invalidas(self):
        invalidas = [
            (-1, 1, 0),
            (10_000_001, 1, 0),
            (1000, 0, 0),
            (1000, 1000, 0),
            (1000, 1, -1),
            (1000, 1, 51),
            (1000, True, 0),
            (1000, 1.5, 0),
            ("1000", 1, 0),
        ]
        for entrada in invalidas:
            with self.subTest(entrada=entrada):
                with self.assertRaises(ValueError):
                    calcular_total(*entrada)


if __name__ == "__main__":
    unittest.main()
```

### Paso 3: ejecutar la suite

Desde la carpeta del proyecto:

```sh
python3 -m unittest discover -s . -p "test_*.py" -v
```

Debe terminar con algo equivalente a:

```text
Ran 8 tests in 0.000s

OK
```

`discover` busca archivos que empiecen con `test_`; `-v` muestra el nombre de cada prueba. Si alguna falla, lee el mensaje: indica la entrada, el valor esperado y el obtenido. Corrige el código o la prueba según corresponda, nunca borres una prueba solo porque falla.

### Paso 4: comprobar que las pruebas detectan errores

Una suite que siempre pasa no demuestra nada. Haz una **mutación manual**: cambia temporalmente la línea de redondeo de `descuentos.py` por división entera simple y vuelve a ejecutar:

```sh
cp descuentos.py descuentos.py.bak
sed -i 's/return (con_descuento + 99) \/\/ 100/return con_descuento \/\/ 100/' descuentos.py
python3 -m unittest discover -s . -p "test_*.py"
mv descuentos.py.bak descuentos.py
python3 -m unittest discover -s . -p "test_*.py"
```

Con el error sembrado deben fallar `test_redondeo_hacia_arriba_en_media_unidad` y dos subcasos de `test_tabla_de_casos` (`(6, 1, 25)` y `(1, 1, 50)`). Al restaurar el archivo, la suite vuelve a `OK`. Si ninguna prueba hubiera fallado, el caso de redondeo no estaría protegido.

### Paso 5: medir cobertura (opcional)

Si tu VM tiene `coverage` instalado (por ejemplo, con el paquete de tu distribución o `python3 -m pip install --user coverage`), ejecuta:

```sh
python3 -m coverage run -m unittest discover -s . -p "test_*.py"
python3 -m coverage report -m
```

Verás una tabla por archivo con columnas de sentencias, no cubiertas, porcentaje y líneas faltantes. En este módulo, casi todas las líneas se ejecutan; si alguna rama no se cubre, pregúntate si es código muerto o un caso que dejaste fuera. Recuerda que la cobertura mide **ejecución**, no calidad de las afirmaciones: una prueba sin `assert` también suma cobertura. Si no tienes `coverage`, puedes saltar este paso y explicar en tu evidencia qué limitación tiene la métrica.

### Paso 6: agregar agregar_envio con TDD

Ahora agregarás una función nueva siguiendo el ciclo **rojo → verde → refactor**:

- Regla: `agregar_envio(total_centavos, envio_centavos=499, umbral_gratis=5000)` devuelve `total_centavos` si el total es mayor o igual al umbral; si es menor, devuelve `total_centavos + envio_centavos`. Los tres argumentos deben ser enteros no negativos (sin booleanos); si no, lanza `ValueError`.

**Rojo.** Primero agrega las pruebas en `test_descuentos.py`. Cambia la línea de importación para incluir `agregar_envio` y añade esta clase:

```python
from descuentos import agregar_envio, calcular_total


class TestAgregarEnvio(unittest.TestCase):
    def test_envio_normal_bajo_el_umbral(self):
        self.assertEqual(agregar_envio(4999), 5498)

    def test_sin_envio_al_alcanzar_el_umbral(self):
        self.assertEqual(agregar_envio(5000), 5000)
        self.assertEqual(agregar_envio(7500), 7500)

    def test_parametros_personalizados(self):
        self.assertEqual(agregar_envio(1000, envio_centavos=200, umbral_gratis=1500), 1200)

    def test_importes_negativos(self):
        with self.assertRaises(ValueError):
            agregar_envio(-1)
        with self.assertRaises(ValueError):
            agregar_envio(100, envio_centavos=-1)
        with self.assertRaises(ValueError):
            agregar_envio(100, umbral_gratis=-1)
```

Ejecuta la suite: como `agregar_envio` aún no existe, debe fallar con un `ImportError`. Es el rojo esperado: la prueba describe el comportamiento antes de que exista el código.

**Verde.** Agrega la implementación al final de `descuentos.py`:

```python
def agregar_envio(total_centavos, envio_centavos=499, umbral_gratis=5000):
    total_centavos = _entero(total_centavos, "total_centavos")
    envio_centavos = _entero(envio_centavos, "envio_centavos")
    umbral_gratis = _entero(umbral_gratis, "umbral_gratis")
    if total_centavos < 0 or envio_centavos < 0 or umbral_gratis < 0:
        raise ValueError("los importes no pueden ser negativos")
    if total_centavos >= umbral_gratis:
        return total_centavos
    return total_centavos + envio_centavos
```

Vuelve a ejecutar:

```sh
python3 -m unittest discover -s . -p "test_*.py" -v
```

Debe mostrar `Ran 12 tests` y `OK`.

**Refactor.** Revisa el código con calma: ¿los nombres explican la intención?, ¿hay duplicación?, ¿las validaciones se pueden compartir sin volverlas confusas? Por ejemplo, `_entero` ya concentra el rechazo de booleanos y no enteros. Si haces un cambio, vuelve a correr la suite después de cada paso pequeño. No es obligatorio cambiar algo; el refactor es para mejorar claridad sin alterar comportamiento.

### Paso 7: reto opcional con propiedades

Si quieres ir más allá, escribe una prueba que recorra muchos valores válidos y compruebe propiedades como:

- Con descuento 0, `calcular_total(precio, cantidad, 0) == precio * cantidad`.
- Con descuento 50, el total es el techo de la mitad del bruto.
- El total con descuento nunca es menor que el total con más descuento.

Puedes hacerlo con bucles y `random.Random(42)` (semilla fija para que sea reproducible) o instalar `Hypothesis` en la VM. Lo importante es que la propiedad capture el contrato; una prueba de propiedad mal pensada puede ser tan débil como una prueba de ejemplo mal elegida.

## Evidencia que debes guardar

1. `descuentos.py` y `test_descuentos.py` finales.
2. La salida de la suite inicial con `Ran 8 tests` y `OK`.
3. La salida de la mutación manual donde fallen las pruebas de redondeo, y la salida posterior con `Ran 12 tests` y `OK`.
4. La salida del ciclo TDD: el fallo rojo por `ImportError` (o prueba fallida) antes de implementar `agregar_envio` y el verde después.
5. Si hiciste cobertura, la tabla de `coverage report -m`; si no, una nota explicando que es opcional y qué mide.
6. Un párrafo breve sobre qué caso te costó más pensar y por qué.

Puedes registrar la evidencia en [Laboratorios](laboratorios.html) o en [Mi aprendizaje](mi-aprendizaje.html); esos datos quedan solo en tu navegador.

## Cómo se evalúa

| Criterio | Puntos |
|---|---:|
| `descuentos.py` implementa el contrato con validación estricta de tipos, rangos y booleanos | 20 |
| Suite con casos normales, límites, errores y redondeo hacia arriba; `Ran 8 tests` inicial en verde | 20 |
| Mutación manual: las pruebas detectan el redondeo incorrecto y vuelven a verde al restaurar | 15 |
| Ciclo TDD documentado (rojo por prueba que falla, verde con 12 pruebas, refactor o revisión) | 20 |
| `agregar_envio` con umbral, parámetros personalizados y rechazo de negativos | 15 |
| Pruebas independientes, con nombres descriptivos y sin red, tiempos ni azar sin semilla | 10 |
| **Total** | **100** |

La rúbrica es de autoevaluación; se considera lograda con 70 o más puntos y todas las pruebas en verde. Si no puedes marcar un criterio con evidencia, no te des los puntos.

## Limpieza

Cuando termines, comprueba la ruta y borra la carpeta temporal:

```sh
cd /tmp
pwd
ls -d /tmp/practica-pruebas-unitarias
rm -rf /tmp/practica-pruebas-unitarias
[ -d /tmp/practica-pruebas-unitarias ] && echo "Aún existe" || echo "Limpieza OK"
```

Si trabajaste en una VM desechable, puedes apagarla. No borres nada fuera de la carpeta de práctica.

## Límites y honestidad

- La práctica demuestra cómo diseñar pruebas unitarias, interpretar cobertura y aplicar TDD en un módulo pequeño; no sustituye una suite de integración, pruebas de sistema ni revisión profesional.
- Las pruebas solo muestran que los casos probados pasan en ese entorno; no demuestran que el módulo sea correcto para toda entrada posible ni que cumpla requisitos no escritos.
- La cobertura de líneas no mide la calidad de las afirmaciones; una suite con 100 % de cobertura puede seguir teniendo huecos importantes.
- El redondeo hacia arriba es una decisión del contrato didáctico; en un sistema real habría que acordar la regla contable o legal aplicable.
- Si usas ayuda de una persona o de una herramienta de IA, decláralo y asegúrate de poder explicar cada prueba y cada línea del código que entregas.

## Preguntas para seguir explorando

- ¿Qué casos probarías si mañana se añadiera un impuesto a `calcular_total`?
- ¿Cómo harías que las pruebas detecten automáticamente mutaciones como la del Paso 4?
- ¿Cuándo conviene escribir la prueba después del código y cuándo antes?
- ¿Qué diferencia hay entre una prueba unitaria de `agregar_envio` y una prueba de integración del carrito completo?
- ¿Cómo probarías que el redondeo funciona para precios y cantidades grandes sin escribir miles de casos?
