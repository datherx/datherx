---
titulo: "Pruebas de software: unitarias, integración, regresión y límites"
slug: pruebas-de-software
tipo: disciplina
disciplina: Informática
tema: Pruebas unitarias, integración, regresión, cobertura y propiedades
nivel: profundo
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo diseñar y escribir pruebas que detecten errores de verdad, distinguir pruebas unitarias de integración y regresión, usar casos límite y particiones de equivalencia, interpretar la cobertura sin engañarse y reconocer lo que las pruebas no pueden demostrar.
prerrequisitos:
  - Haber leído Funciones y modularidad y Control de flujo
  - Haber leído Paradigmas de programación o haber escrito funciones y clases con pruebas básicas
  - Saber usar Git y la terminal
fundamentos:
  - Una prueba compara el resultado observado con el resultado esperado en condiciones controladas
  - Las unitarias aíslan una unidad pequeña; las de integración comprueban piezas reales juntas
  - Las particiones de equivalencia y los valores frontera cubren más con menos casos
  - Las pruebas de regresión impiden que un error ya corregido vuelva
  - La cobertura mide líneas ejecutadas, no comportamientos verificados
  - Una prueba debe ser determinista, independiente y fallar por la razón correcta
relaciones:
  - parte_de:informatica-mapa
  - prerrequisito:funciones-y-modularidad
  - prerrequisito:control-de-flujo
  - prerrequisito:control-de-versiones
  - relacionado_con:ingenieria-de-software
  - relacionado_con:paradigmas-de-programacion
  - relacionado_con:practica-pruebas-unitarias
  - relacionado_con:proyecto-nivel-1
  - relacionado_con:proyecto-nivel-2
  - relacionado_con:proyecto-nivel-3
  - relacionado_con:proyecto-integrador-informatica
  - relacionado_con:depuracion-y-herramientas-de-desarrollo
  - relacionado_con:seguridad-en-sistemas
  - relacionado_con:diseno-y-evaluacion-de-interaccion

fuentes:
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Software Engineering — https://csed.acm.org/software-engineering/
  - Python Software Foundation — «unittest — Unit testing framework» — https://docs.python.org/es/3/library/unittest.html
  - Python Software Foundation — «doctest — Test interactive Python examples» — https://docs.python.org/es/3/library/doctest.html
  - pytest — «Documentación de pytest» — https://docs.pytest.org/en/stable/
  - pytest — «About fixtures» — https://docs.pytest.org/en/stable/how-to/fixtures.html
  - Coverage.py — «Coverage.py documentation» — https://coverage.readthedocs.io/en/latest/
  - Hypothesis — «What is Hypothesis?» — https://hypothesis.readthedocs.io/en/latest/
  - Martin Fowler — «Test Pyramid» — https://martinfowler.com/bliki/TestPyramid.html
  - Martin Fowler — «Continuous Integration» — https://martinfowler.com/articles/continuousIntegration.html
limites:
  - No se cubren herramientas comerciales de pruebas, pruebas de carga a gran escala ni automatización de navegador; los objetivos de prueba y los contratos se presentan como criterios y se usan ejemplos con biblioteca estándar.
  - Las pruebas demostrarían presencia de errores en los casos probados, no su ausencia: la ficha insiste en ese límite lógico.
  - Los ejemplos se ejecutan en una VM, contenedor o carpeta temporal con datos inventados; no usan servicios externos ni datos reales.
  - La práctica concreta de pruebas unitarias con cobertura y propiedades está en `practica-pruebas-unitarias`.
---

## Objetivo de aprendizaje

Al terminar podrás escribir pruebas unitarias y de integración con `unittest` o `pytest`, elegir casos normales, límite y de error a partir de particiones de equivalencia, escribir una prueba de regresión antes de corregir un fallo, medir cobertura interpretándola con cuidado y explicar por qué una suite en verde no demuestra que el programa sea correcto.

## Qué es una prueba

Una **prueba** automatizada es código que prepara un estado, ejecuta una acción y compara el resultado con lo que esperabas. Si la comparación falla, la prueba falla. Sirve para cuatro cosas:

1. **Comprobar** que una función o flujo hace lo que dice su contrato.
2. **Documentar** con ejemplos ejecutables cómo se usa el código.
3. **Proteger** el comportamiento existente cuando se cambia algo.
4. **Diseñar:** escribir la prueba antes que el código ayuda a descubrir interfaces incómodas y casos olvidados.

Una prueba tiene tres partes, a veces llamadas *arrange, act, assert*:

```python
def test_promedio_de_tres_notas():
    notas = [8, 9, 10]              # preparar
    resultado = promedio(notas)      # actuar
    assert resultado == 9            # afirmar
```

El ejemplo usa `assert` de estilo `pytest`. Con `unittest` sería `self.assertEqual(promedio(notas), 9)`. Ambos estilos son válidos; elige uno y sé consistente en tu proyecto. Lo importante es que la prueba falle con un mensaje que diga **qué se esperaba** y **qué se obtuvo**.

### Lo que una prueba no puede hacer

Una suite en verde demuestra que los casos probados pasan en ese entorno. **No** demuestra que no haya errores en casos no probados, ni que el programa cumpla requisitos que nadie escribió, ni que funcione en otro sistema operativo o con datos distintos. Esta limitación no vuelve inútil a las pruebas: cambia qué debemos exigirles. Una buena suite ataca los casos donde es más probable equivocarse: fronteras, entradas inválidas, estados vacíos, concurrencia y los errores que ya ocurrieron.

## Verificación, validación y objetivos de prueba

Dos preguntas distintas se confunden a menudo:

- **Verificación:** ¿estamos construyendo el producto **correctamente**? ¿Cumple lo que especificamos, con contratos e invariantes?
- **Validación:** ¿estamos construyendo el producto **correcto**? ¿Resuelve la necesidad real de quien lo usa?

Un sistema puede pasar todas las pruebas unitarias (verificación) y ser inútil si resuelve el problema equivocado (falla de validación). Por eso las pruebas no son solo unitarias: incluyen aceptación con personas usuarias, revisión de requisitos y pruebas de usabilidad.

Las pruebas buscan objetivos distintos; una suite completa cubre varios:

| Objetivo | Pregunta que responde | Cómo se prueba |
|---|---|---|
| Corrección funcional | ¿Hace lo que dice? | Casos funcionales, particiones y fronteras |
| Usabilidad | ¿Se entiende y se puede usar? | Pruebas con usuarios, evaluación heurística, accesibilidad |
| Confiabilidad | ¿Funciona consistentemente bajo fallos y carga? | Pruebas de estrés, inyección de fallos, repetición |
| Rendimiento | ¿Cumple tiempos y recursos? | Medir latencia, throughput, memoria con cargas realistas |
| Seguridad | ¿Resiste entradas maliciosas y accesos indebidos? | Pruebas adversariales, revisión de permisos, escaneo de dependencias |
| Conformidad | ¿Cumple normas, licencias o regulación? | Listas de verificación, auditoría, estándares aplicables |

**DAMP frente a DRY:** DRY («no te repitas») pide evitar duplicación en el código de producción; en las pruebas, en cambio, se recomienda a menudo **DAMP** (*Descriptive And Meaningful Phrases*): cada prueba debe leerse como una historia y ser independiente aunque repita preparación. Un ayudante claro está bien, pero una prueba con demasiada abstracción compartida se vuelve frágil: si el ayudante cambia, fallan cien pruebas y no sabes por qué. La duplicación en pruebas es aceptable cuando hace que cada caso sea explícito. En producción, en cambio, la duplicación es deuda técnica.

## Tipos de prueba

Las pruebas se clasifican por el **alcance** de lo que ejercitan:

| Tipo | Qué prueba | Ejemplo en un servicio local | Velocidad |
|---|---|---|---|
| Unitaria | Una función, clase o módulo aislado | `calcular_total(1000, 3, 10)` devuelve 2700 | Muy rápida |
| Integración | Varias piezas reales juntas | Insertar en SQLite y consultar con el almacén | Rápida o media |
| Sistema o aceptación | El flujo completo como lo usaría una persona | Arrancar el servicio, `POST /eventos`, `GET /eventos` | Media o lenta |
| Regresión | Repetir una prueba que corresponde a un fallo ya corregido | Un descuento del 25 % que redondeaba mal vuelve a comprobarse | Rápida |

La **pirámide de pruebas** de Martin Fowler propone muchas unitarias rápidas, algunas de integración y pocas de sistema o interfaz, porque cuestan más de mantener y suelen ser más frágiles. No es una ley: un proyecto pequeño puede tener más integración que unitarias, y está bien, siempre que la suite sea rápida, confiable y cubra las reglas importantes.

### Qué aislar y qué no

Las unitarias aíslan la unidad de las dependencias lentas o externas: no llaman a internet, no usan la fecha real del sistema, no abren puertos. Las de integración sí usan base de datos, archivos y sockets locales, normalmente con datos temporales. Si una prueba unitaria necesita media aplicación levantada, probablemente es de integración y conviene llamarla así.

## Diseño de casos: particiones y fronteras

No puedes probar todas las entradas posibles. Para elegir una muestra útil:

1. **Particiones de equivalencia:** divide el dominio de entrada en grupos donde el comportamiento debería ser el mismo. Para una cantidad entera entre 1 y 999: `{0 o negativa}` (inválida), `{1..999}` (válida), `{1000 o mayor}` (inválida).
2. **Valores frontera:** los errores se concentran en los extremos. Prueba 0, 1, 999 y 1000, no solo 500.
3. **Casos especiales:** cadena vacía, lista vacía, cero, `None`, mayúsculas y minúsculas, acentos, espacios, valores duplicados, números negativos, tipos incorrectos.
4. **Errores esperados:** una prueba debe comprobar que la entrada inválida **falla** con la excepción o el código de error correcto, no solo que no explota.
5. **Secuencias:** en una cola o un carrito importa el orden y los estados intermedios: agregar, agregar, quitar, agregar; cancelar dos veces; reservar el último lugar y luego otro.

Para la función `calcular_total(precio_centavos, cantidad, descuento_pct)` de [Práctica — pruebas unitarias](practica-pruebas-unitarias.html), una tabla de casos podría ser:

| Caso | Entrada | Esperado |
|---|---|---|
| Normal sin descuento | `(1000, 3, 0)` | `3000` |
| Normal con descuento | `(1000, 3, 10)` | `2700` |
| Frontera de descuento | `(6, 1, 25)` | `5` (4.5 redondea hacia arriba) |
| Cantidad mínima | `(1000, 1, 0)` | `1000` |
| Cantidad máxima | `(1, 999, 0)` | `999` |
| Frontera inválida | `(1000, 0, 0)` | `ValueError` |
| Descuento negativo | `(1000, 1, -1)` | `ValueError` |
| Tipo booleano | `(1000, True, 0)` | `ValueError` |

Fíjate en que un caso de frontera como `(6, 1, 25)` detecta si alguien usó redondeo bancario (`4`) en lugar de redondeo hacia arriba (`5`). Sin ese caso, el error pasa inadvertido.

## Escribir y organizar pruebas

Con `unittest` de la biblioteca estándar, una suite puede verse así:

```python
import unittest


def promedio(notas):
    if not notas:
        raise ValueError("la lista no puede estar vacía")
    return sum(notas) / len(notas)


class TestPromedio(unittest.TestCase):
    def test_lista_normal(self):
        self.assertEqual(promedio([8, 9, 10]), 9)

    def test_lista_vacia(self):
        with self.assertRaises(ValueError):
            promedio([])

    def test_un_solo_elemento(self):
        self.assertEqual(promedio([7]), 7)

    def test_varios_casos(self):
        for notas, esperado in ([[10, 10], 10], [[0, 10], 5], [[5, 5, 5], 5]):
            with self.subTest(notas=notas):
                self.assertEqual(promedio(notas), esperado)


if __name__ == "__main__":
    unittest.main()
```

Recomendaciones prácticas:

- **Un comportamiento por prueba.** El nombre debe leerse como una frase: `test_lista_vacia_lanza_value_error`, no `test_1`.
- **Pruebas independientes.** Cualquier prueba debe poder ejecutarse sola y en cualquier orden. No dependas de que otra prueba haya creado un archivo o una variable global.
- **Fixtures con limpieza.** Usa `tempfile.TemporaryDirectory()` o `setUp`/`tearDown` para crear y borrar datos de prueba; con `pytest`, `tmp_path` y los fixtures hacen lo mismo.
- **Sin fechas ni azar sin control.** Si la lógica depende del tiempo, inyecta una fecha o una función de reloj; si usas aleatoriedad, fija la semilla.
- **Puertos libres.** En pruebas de red usa el puerto `0` y lee el puerto real, como en [Proyecto de Nivel 3](proyecto-nivel-3.html), para que dos ejecuciones no choquen.
- **Mensajes útiles.** `assertEqual(resultado, 2700, "descuento del 10 % sobre 3 unidades")` ayuda cuando la prueba falla dentro de un año.

En `pytest`, el mismo ejemplo se ejecuta con `pytest -q` y los parámetros se expresan con `@pytest.mark.parametrize`. No necesitas migrar todo: el estilo de `unittest` es suficiente y está siempre disponible. Lo importante es la calidad de los casos, no la herramienta.

## Pruebas de regresión y TDD

Una **prueba de regresión** se escribe cuando se encuentra un fallo: primero se reproduce el fallo con una prueba que falla, después se corrige el código hasta que pase. Así el error queda documentado y no puede volver sin que la suite lo note.

El desarrollo guiado por pruebas (**TDD**) sigue un ciclo corto:

1. **Rojo:** escribe una prueba para el siguiente comportamiento mínimo y compruébala fallando. Si pasa sin cambiar el código, la prueba no está probando lo que crees.
2. **Verde:** escribe el código más simple que haga pasar la prueba.
3. **Refactoriza:** mejora nombres, elimina duplicación y vuelve a ejecutar todas las pruebas.

TDD no garantiza un buen diseño por sí solo y no siempre es la mejor estrategia (por ejemplo, al explorar una idea desconocida). Pero es una herramienta excelente para interfaces pequeñas y para evitar código que nunca se usa. Si decides no usarlo, al menos escribe pruebas mientras desarrollas, no solo al final.

## Cobertura: qué mide y qué no

La **cobertura de código** mide qué porcentaje de líneas, ramas o funciones ejecutan las pruebas. Herramientas como `coverage.py` producen un informe:

```text
Name          Stmts   Miss  Cover
---------------------------------
descuentos.py    18      1    94%
---------------------------------
```

La cobertura es útil para encontrar **código nunca ejecutado**, como una rama de error olvidada. No mide la calidad de las verificaciones: una prueba sin `assert` puede dar 100 % de cobertura y no detectar nada. Tampoco dice si faltan casos importantes: una función puede tener 100 % de líneas cubiertas y redondear mal en un único valor frontera.

Buenas reglas al usar cobertura:

- Úsala como **pista**, no como meta ciega. Un 100 % forzado suele llenar la suite de pruebas inútiles.
- Revisa las líneas no cubiertas y pregúntate si son código muerto, ramas imposibles o casos que sí importan.
- Prioriza la cobertura de las reglas de negocio, validaciones y manejo de errores.
- Si quieres evaluar la fuerza de las pruebas, las **pruebas de mutación** modifican el código deliberadamente (cambiar `>` por `>=`, un `+` por `-`) y comprueban cuántas mutaciones detecta la suite. Es una técnica más costosa que vale la pena conocer.

## Pruebas basadas en propiedades

En lugar de comprobar ejemplos concretos, una **prueba de propiedad** afirma algo que debe cumplirse para muchas entradas. Por ejemplo:

- `calcular_total(precio, cantidad, 0) == precio * cantidad` para todo entero válido.
- La suma de dos enteros es conmutativa: `suma(a, b) == suma(b, a)`.
- Ordenar una lista no cambia su longitud ni sus elementos, y el resultado está en orden.
- Serializar y deserializar un objeto devuelve un objeto equivalente.

La biblioteca `Hypothesis` genera muchos ejemplos (incluidos casos raros) a partir de estrategias y, cuando falla, simplifica la entrada para mostrar el contraejemplo mínimo. Puedes empezar sin instalar nada usando bucles sobre una lista de casos; si tu proyecto crece, `Hypothesis` te da más cobertura por menos código. En cualquier caso, una propiedad mal pensada puede ser tan débil como una prueba mal escrita: escribe propiedades que de verdad capturen el contrato.

## Integración, sistema y pruebas frágiles

Las pruebas de **integración** comprueban que las piezas reales encajan: el dominio con SQLite, el servidor HTTP con el almacén, el script de línea de comandos con los archivos. Las pruebas de **sistema** arrancan el servicio o la aplicación completa y hacen peticiones como lo haría una persona o un cliente. En [Proyecto de Nivel 3](proyecto-nivel-3.html), las pruebas arrancan el servidor en un puerto libre, usan un directorio temporal, lanzan diez peticiones concurrentes y comprueban permisos y la bitácora. Ese tipo de prueba es más lenta, pero detecta fallos que ninguna unitaria vería.

Cuidados para que no se vuelvan frágiles:

- **Tiempos:** no uses esperas fijas largas; espera la condición real (por ejemplo, leer la línea «Servicio en http://...» del proceso) con un límite.
- **Recursos compartidos:** cada prueba crea su propio directorio temporal y puerto; borra al terminar aunque falle (`try`/`finally` o context managers).
- **Dependencia de la red:** no llames a servicios reales en pruebas automáticas. Si necesitas simular una API, usa un doble de prueba local o un servidor falso.
- **Pruebas intermitentes (flaky):** una prueba que falla a veces es un problema, no algo normal. Investiga si hay una condición de carrera o una suposición sobre el orden. No la marques como «reintentar hasta que pase» sin entender.

## Contratos, precondiciones e invariantes

Las pruebas verifican un **contrato**: qué promete una función o módulo a quien lo usa. El contrato tiene tres partes:

- **Precondiciones:** lo que quien llama debe garantizar (por ejemplo, `promedio(lista)` exige una lista no vacía de números). Si no se cumple, el comportamiento puede ser una excepción documentada o un error del llamador. `assert` sirve para invariantes internas; para validar datos externos conviene lanzar excepciones (por ejemplo `ValueError`) porque `assert` se desactiva con `-O`.
- **Postcondiciones:** lo que la función garantiza si se cumplieron las precondiciones (devuelve un número entre 0 y 10, deja el archivo con permisos `600`, ordena la lista de entrada o devuelve una nueva sin modificar la original).
- **Invariantes:** condiciones que se cumplen antes y después de cada operación (el saldo de una cuenta nunca es negativo; la suma de las partes de un presupuesto es el total; el índice de una tabla está ordenado). Se pueden violar temporalmente dentro de una operación, pero no entre llamadas.

Escribir el contrato explícitamente —en la documentación, en los tipos o en las pruebas— evita ambigüedades y permite probar fronteras. Ejemplos de contratos que conviene declarar en un pequeño sistema:

- `validar_reserva(fecha_inicio, fecha_fin, cupo)`: precondición `fecha_inicio <= fecha_fin`; postcondición lanza `ValueError` si el cupo es 0 o las fechas se traslapan; invariante: el cupo nunca queda negativo.
- `agregar_evento(bitacora, evento)`: postcondición el archivo termina con una línea válida y la cadena de hashes sigue verificando; si falla la escritura, la bitácora no queda a medias (atomicidad).
- `retirar(cuenta, monto)`: precondición `monto > 0` y saldo suficiente; postcondición el saldo se reduce exactamente por `monto`; invariante la suma de movimientos coincide con el saldo.

Las **pruebas basadas en contratos** se derivan de estas condiciones: un caso con lista vacía, con fechas invertidas, con monto cero, con cupo al límite. Diseño por contrato (*Design by Contract*) lleva la idea más lejos: el lenguaje o una biblioteca comprueba pre/postcondiciones en ejecución o en pruebas. En proyectos pequeños basta con documentar el contrato y convertirlo en pruebas; el hábito detecta errores antes de que se conviertan en incidentes.

## Errores frecuentes

- **Escribir pruebas sin afirmaciones.** Ejecutar código y no comprobar nada puede subir la cobertura sin detectar errores.
- **Probar solo el caso feliz.** Los fallos viven en las fronteras, los errores de validación y los estados vacíos; si no los pruebas, la suite da una falsa sensación de seguridad.
- **Pruebas dependientes del orden o del entorno.** Si una prueba falla cuando se ejecuta sola o en otra máquina, no es confiable; aísla los datos y controla el tiempo y el azar.
- **Depender de la fecha real.** Una prueba que asume que hoy es lunes o que el año es 2026 falla mañana; inyecta la fecha o usa valores fijos lejanos.
- **Mockear todo.** Si sustituyes todas las piezas reales por dobles, terminas probando el doble y no la integración. Usa dobles para lo lento o externo, y pruebas reales para lo que importa.
- **Confiar en el 100 % de cobertura.** Mide ejecución, no corrección; revisa qué casos faltan.
- **Probar la implementación en vez del comportamiento.** Si una prueba se rompe cada vez que refactorizas sin cambiar el comportamiento, está acoplada a detalles internos; prueba resultados observables.
- **No reproducir los errores con una prueba.** Sin regresión, el mismo fallo reaparece en el siguiente cambio.
- **Ignorar las pruebas que fallan.** Una suite que siempre falla o se ignora deja de servir como red de seguridad.

## Cómo comprobar lo aprendido

1. Para una función que recibe una edad entre 0 y 120, escribe al menos cuatro valores frontera y explica por qué. Respuesta esperada: -1, 0, 120 y 121 (o 119/120/121); los extremos y los que están justo fuera son los que detectan condicionales mal escritos.
2. Escribe una prueba con `unittest` para que `dividir(10, 0)` lance `ZeroDivisionError` o una excepción propia. Respuesta esperada: usar `with self.assertRaises(...)`, no atrapar la excepción sin afirmar nada.
3. ¿Qué diferencia hay entre una prueba unitaria y una de integración en un servicio con SQLite? Respuesta esperada: la unitaria prueba una función aislada del almacén; la de integración usa el almacén real, crea la base y comprueba la transacción.
4. Una prueba de `calcular_total` solo comprueba `(1000, 3, 10) == 2700`. ¿Qué caso límite le falta para detectar un redondeo incorrecto? Respuesta esperada: un caso con fracción de centavo como `(6, 1, 25) == 5` que distingue redondeo hacia arriba del bancario.
5. Una prueba pasa al ejecutarla sola, pero falla cuando se ejecuta con las demás. Menciona dos causas probables y cómo lo arreglarías. Respuesta esperada: estado compartido (archivo, variable global, base de datos) o dependencia del orden; aislar con directorios temporales, limpiar en `tearDown` y no asumir orden.
6. Explica por qué 100 % de cobertura no garantiza que el software sea correcto. Respuesta esperada: la cobertura solo mide líneas ejecutadas; las afirmaciones pueden estar ausentes o ser débiles y no prueba casos no contemplados.

Practica lo anterior en [Práctica — pruebas unitarias](practica-pruebas-unitarias.html), donde construirás un módulo con `unittest`, cobertura y una regla nueva guiada por TDD. Después aplica pruebas al [Proyecto integrador de Informática](proyecto-integrador-informatica.html).

## Preguntas para seguir explorando

- ¿Qué son las pruebas de mutación y por qué detectan debilidades que la cobertura de líneas no ve?
- ¿Cómo probarías una función que depende de la fecha actual sin cambiar el sistema?
- ¿Cuándo conviene un mock y cuándo un servidor falso local?
- ¿Qué pruebas automatizarías en un pipeline de integración continua y cuáles dejarías para una ejecución manual?
- ¿Cómo se prueba la accesibilidad de una página de forma automática y qué sigue quedando fuera?
