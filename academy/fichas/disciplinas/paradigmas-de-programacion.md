---
titulo: "Paradigmas de programación: imperativo, orientado a objetos y funcional"
slug: paradigmas-de-programacion
tipo: disciplina
disciplina: Informática
tema: Estilos para organizar programas, estado, objetos y funciones puras
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo se diferencian los estilos imperativo, orientado a objetos y funcional, qué problemas enfoca cada uno y cómo elegir sin convertirlos en dogmas.
prerrequisitos:
  - Escribir funciones, ciclos y condicionales en Python
  - Manejar listas y diccionarios
  - Haber entendido la recursión y las funciones que devuelven valores
fundamentos:
  - Un paradigma es un estilo de organizar el cómputo y los datos
  - El estilo imperativo describe pasos y cambios de estado; el funcional enfatiza funciones puras y composición
  - La orientación a objetos agrupa estado y comportamiento en objetos con interfaces
  - La mayoría de los lenguajes modernos, incluido Python, mezclan varios paradigmas
  - Elegir un paradigma es una decisión de diseño según el problema, el equipo y el mantenimiento
relaciones:
  - prerrequisito:funciones-y-modularidad
  - prerrequisito:colecciones-basicas
  - prerrequisito:recursion
  - parte_de:informatica-mapa
  - relacionado_con:memoria-y-punteros-en-c
  - relacionado_con:proyecto-nivel-2
  - relacionado_con:lenguajes-y-compilacion
  - relacionado_con:programacion-paralela
  - relacionado_con:diseno-y-evaluacion-de-interaccion
  - relacionado_con:depuracion-y-herramientas-de-desarrollo

fuentes:
  - Python Software Foundation — «9. Clases» — https://docs.python.org/es/3/tutorial/classes.html
  - Python Software Foundation — «Functional programming guide» — https://docs.python.org/es/3/howto/functional.html
  - Python Software Foundation — «functools — Higher-order functions and operations on callable objects» — https://docs.python.org/es/3/library/functools.html
  - Allen Downey — Think Python (3.ª edición) — https://allendowney.github.io/ThinkPython/
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Software Development Fundamentals — https://csed.acm.org/software-development-fundamentals/
limites:
  - Es una comparación introductoria; el diseño orientado a objetos, los sistemas de tipos y los modelos reactivos se presentan conceptualmente, sin teoría de categorías ni patrones avanzados.
  - Los ejemplos usan Python, que permite mezclar estilos; en lenguajes como Haskell o Smalltalk algunos estilos son más obligatorios.
  - No se afirma que un paradigma sea superior a otro; se explican sus énfasis y compromisos.
  - No se cubren paradigmas lógicos ni programación concurrente con actores; los monitores y el estilo dirigido por eventos se introducen y se amplían en las fichas de paralelismo y gráficos.
---

## Objetivo de aprendizaje

Al terminar podrás reconocer el estilo imperativo, orientado a objetos y funcional en fragmentos de código, explicar qué gana y qué sacrifica cada uno y justificar una elección de diseño para un problema pequeño.

## Qué es un paradigma

Un **paradigma de programación** es una forma de pensar y organizar un programa: qué se considera unidad básica (instrucciones, objetos, funciones), cómo se representa el estado y cómo se compone el comportamiento. No es una regla de sintaxis ni una religión; es una lente para estructurar soluciones.

Tres estilos muy presentes en la formación inicial:

| Paradigma | Idea central | Pregunta típica |
|---|---|---|
| Imperativo / procedimental | Pasos que cambian variables y estado | ¿Qué instrucciones ejecuto en qué orden? |
| Orientado a objetos | Objetos que combinan datos y comportamiento | ¿Qué responsabilidades tiene cada objeto? |
| Funcional | Composición de funciones, evitando estado mutable | ¿Qué función transforma esta entrada en esta salida? |

Python permite escribir código con los tres estilos en el mismo programa. Lo importante es saber **por qué** eliges uno en cada parte.

## Estilo imperativo

El estilo imperativo describe el cómputo como una secuencia de instrucciones que modifican el estado: asignaciones, condicionales y ciclos. Es el estilo más cercano a cómo funciona una máquina y suele ser directo para algoritmos paso a paso.

Problema: obtener los cuadrados de los números pares de una lista.

```python
numeros = [1, 2, 3, 4, 5, 6]
cuadrados_pares = []
for n in numeros:
    if n % 2 == 0:
        cuadrados_pares.append(n * n)
print(cuadrados_pares)   # [4, 16, 36]
```

Ventajas: explícito, fácil de depurar paso a paso, control directo del orden y de la memoria. Costos: el estado mutable puede cambiar en muchos lugares; si el programa crece, cuesta rastrear quién modificó qué.

Un estilo intermedio es la **comprensión de listas**, que en Python dice «qué quiero» más que «cómo recorrerlo», aunque por dentro siga construyendo una lista:

```python
cuadrados_pares = [n * n for n in numeros if n % 2 == 0]
```

## Estilo funcional

El estilo funcional trata el programa como una composición de funciones. Sus ideas principales son:

- **Función pura:** con las mismas entradas devuelve siempre la misma salida y no tiene efectos secundarios (no modifica variables externas ni imprime ni escribe archivos).
- **Inmutabilidad:** en lugar de modificar una estructura, se crea una nueva.
- **Funciones de orden superior:** funciones que reciben o devuelven funciones, como `map`, `filter` o `sorted` con `key`.
- **Composición:** resolver problemas grandes encadenando funciones pequeñas y reutilizables.

El mismo ejemplo, escrito con herramientas funcionales de Python:

```python
cuadrados_pares = list(map(lambda n: n * n, filter(lambda n: n % 2 == 0, numeros)))
print(cuadrados_pares)   # [4, 16, 36]
```

Y una suma de todos los elementos con `functools.reduce`:

```python
from functools import reduce

suma = reduce(lambda acumulado, n: acumulado + n, numeros, 0)
print(suma)   # 21
```

Observa que `map` y `filter` no modifican `numeros`; devuelven iteradores que se transforman en lista con `list(...)`. Una función pura como esta es fácil de probar:

```python
def cuadrado(n):
    return n * n

assert cuadrado(4) == 16
```

El estilo funcional brilla en transformaciones de datos, procesamiento de listas y razonamiento matemático, y enlaza con [Recursión](recursion.html). En Python no es obligatorio eliminar todo efecto secundario: imprimir, leer teclado o escribir archivos son efectos necesarios. La idea es aislar esos efectos en los bordes y mantener el núcleo de lógica puro y comprobable.

## Orientación a objetos

La orientación a objetos (OO) agrupa **estado** (atributos) y **comportamiento** (métodos) en **objetos** que son instancias de una **clase**. Sus conceptos habituales:

- **Encapsulación:** exponer una interfaz pública y ocultar detalles internos.
- **Herencia:** crear una clase nueva a partir de otra reutilizando comportamiento.
- **Polimorfismo:** distintos objetos responden al mismo método de maneras adecuadas a su tipo.
- **Composición:** un objeto contiene a otros y delega responsabilidades.

Ejemplo de una cuenta bancaria sencilla:

```python
class CuentaBancaria:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self._saldo = saldo

    def depositar(self, monto):
        if monto <= 0:
            raise ValueError("El monto debe ser positivo")
        self._saldo += monto

    def saldo(self):
        return self._saldo

cuenta = CuentaBancaria("Ana", 100)
cuenta.depositar(50)
print(cuenta.saldo())   # 150
```

En Python, el guion bajo de `_saldo` es una convención de uso interno; no impide el acceso desde fuera como otros modificadores de acceso. La interfaz pública son `depositar` y `saldo`, y las reglas del depósito viven junto al estado que protegen. La OO es útil cuando hay varias entidades con estado y responsabilidades claras (una cuenta, un pedido, un archivo, un botón de interfaz), aunque abusar de jerarquías de herencia puede complicar más de lo que ayuda. En muchos casos, **composición** resulta más flexible que herencia profunda.

### OOP avanzada: despacho dinámico, herencia múltiple, excepciones e interfaces

La orientación a objetos básica esconde varios mecanismos que conviene nombrar:

- **Despacho dinámico (*dynamic dispatch*):** cuando se llama `animal.hablar()`, el lenguaje decide **en tiempo de ejecución** qué implementación ejecutar según el objeto real, no según el tipo declarado de la variable. Eso permite tratar una lista de `Perro` y `Gato` como `Animal` y que cada uno responda a su manera; es la base del polimorfismo de subtipo. En Python o Java el método se busca en la clase del objeto; en C++ hay que declararlo `virtual`.
- **Herencia múltiple:** una clase puede heredar de varias. C++ la permite; Python también, resolviendo el orden de búsqueda con el algoritmo **MRO** (C3). El problema clásico es el **diamante**: `A` define un método, `B` y `C` heredan de `A`, y `D` hereda de `B` y `C`; hay que decidir cuál se usa y cómo se combinan constructores. Java y C# evitan la herencia múltiple de clases y ofrecen interfaces; otros lenguajes usan **mixins** o **traits**.
- **Excepciones:** separan el camino normal del manejo de errores. `try`/`except`/`finally` (o `try`/`catch`) permiten deshacer o registrar y propagar; una buena práctica es capturar solo lo que se sabe manejar y relanzar el resto. Las excepciones no reemplazan la validación de datos ni los códigos de error en sistemas embebidos donde el costo de desenrollar la pila importa.
- **Interfaces, protocolos y traits:** definen un contrato de métodos sin imponer una jerarquía de herencia. En Java una `interface` declara métodos que una clase implementa; en Rust un `trait` agrega comportamiento a tipos; en Python el **duck typing** («si camina como pato y grazna como pato...») y `typing.Protocol` permiten aceptar cualquier objeto que cumpla la interfaz. Esto favorece el diseño por **composición** sobre la herencia profunda.
- **Composición frente a herencia:** heredar expone acoplamiento fuerte a la clase base y puede romper el principio de sustitución si el hijo no se comporta como el padre (el clásico `Cuadrado` que hereda de `Rectángulo` y no admite cambiar solo el alto). Componer —tener un objeto `Motor` dentro de `Automóvil`— es más flexible y evita el problema del diamante.
- **Subtipado:** un tipo `B` es subtipo de `A` si donde se espera `A` se puede usar `B` sin romper el programa (principio de sustitución de Liskov). El subtipado **nominal** depende de la declaración (`class B extends A`); el **estructural** depende de que `B` tenga los miembros que exige `A`, como en TypeScript o Go. Confundir jerarquía de herencia con subtipado correcto produce errores difíciles de detectar.

### Funcional: inmutabilidad, estado y protección de datos

El estilo funcional no es solo usar `map` y `filter`. Su apuesta de fondo es **reducir el estado mutable compartido**: si una función no modifica sus argumentos ni variables externas, dos hilos o dos pruebas pueden ejecutarla sin coordinarse. En un lenguaje puro como Haskell la inmutabilidad es obligatoria; en Python, JavaScript o Rust (con `let` frente a `mut`) se elige.

- **Estructuras persistentes:** en lugar de modificar una lista, se crea una nueva que comparte la mayor parte de la estructura con la anterior. En Python, las tuplas y `frozenset` son inmutables; para copias profundas de diccionarios anidados hay que copiar explícitamente o usar bibliotecas. En lenguajes funcionales, estructuras como árboles balanceados comparten nodos y son eficientes.
- **Algoritmos sin estado mutable:** el mismo cálculo se expresa como composición de funciones puras en vez de modificar acumuladores. Por ejemplo, `sum(n * n for n in numeros if n % 2 == 0)` no modifica ninguna lista; una versión recursiva `suma_cuadrados_pares(lista)` devuelve `0` en la lista vacía o `x*x + suma_cuadrados_pares(resto)` si `x` es par. En ambos casos, la entrada queda intacta y el resultado se construye por expresiones más que por asignaciones.
- **Funciones puras y efectos en los bordes:** se calcula con funciones puras y se concentran la entrada/salida, la base de datos y la impresión en una capa delgada. Esto hace que el núcleo sea fácil de probar y razonar.
- **Protección de datos entre enfoques:** el estilo funcional evita modificaciones accidentales de un objeto compartido, pero no protege contra copias incompletas ni contra datos confidenciales que se filtran por parámetros o registros. La OO protege el estado interno con encapsulación, pero puede exponer referencias mutables si devuelve su lista interna. El estilo imperativo es el que más depende de la disciplina del programador. La elección de paradigma no sustituye validar entradas, cifrar datos sensibles y revisar permisos.

### Dirigido por eventos y programación reactiva

En una interfaz gráfica, un servidor web o un cliente de red, el programa no ejecuta una secuencia fija de principio a fin: espera **eventos** (un clic, una petición HTTP, un mensaje de un sensor, un temporizador) y reacciona. El **bucle de eventos** toma cada evento de una cola y llama al *callback* registrado. Ese estilo es natural cuando el sistema interactúa con muchas fuentes externas impredecibles y no puede bloquearse esperando a una en particular.

- **Manejadores de eventos:** `addEventListener("click", fn)` en el navegador o `on_press` en una GUI; el programa registra funciones y cede el control al bucle. Los eventos se encadenan con callbacks, promesas o `async`/`await`.
- **Programación reactiva:** trata los eventos como **flujos** (*streams*) de datos que se pueden transformar, combinar y filtrar. Bibliotecas como RxJS o React (en su modelo de interfaz) describen la vista como función del estado y propagan cambios de forma declarativa, en lugar de actualizar el DOM a mano. En la web, `requestAnimationFrame` y los frameworks reactivos aplican esta idea.
- **Precaución:** los callbacks anidados producen «infierno de callbacks» y los flujos sin cancelación dejan procesos vivos. Hay que liberar suscripciones, quitar listeners y pensar qué ocurre si dos eventos llegan en orden inesperado. [Gráficos e interacción](graficos-e-interaccion.html) y [HTTP y web estática](http-y-web-estatica.html) muestran este estilo en acción; [Diseño y evaluación de interacción](diseno-y-evaluacion-de-interaccion.html) lo conecta con la experiencia de uso.

### Monitores y paralelismo de datos

Dos construcciones que completan el panorama de concurrencia:

- **Monitor:** un módulo que agrupa datos compartidos y procedimientos; el lenguaje garantiza que solo un hilo ejecute un procedimiento del monitor a la vez (**exclusión mutua implícita**). Para esperar condiciones se usan **variables de condición** con `wait` (suelta el monitor y duerme) y `signal`/`notify` (despierta a otro hilo). Los monitores de Hoare ceden el monitor al despertar; los de Mesa (la mayoría de implementaciones prácticas, como `synchronized` en Java o `threading.Condition` en Python) no lo garantizan, así que la espera se hace en un ciclo `while (!condicion)`. [Concurrencia y paralelismo](concurrencia-y-paralelismo.html) desarrolla candados y semáforos.
- **Paralelismo de datos:** en vez de repartir tareas distintas, se aplica la misma operación a muchos elementos. `map` sobre una colección, `array.map` en JavaScript o una operación vectorial NumPy expresan la intención; el sistema la reparte entre hilos, procesos o GPU. El **modelo de actor** (Erlang, Akka) evita memoria compartida: cada actor tiene estado propio y se comunica por mensajes. [Programación paralela](programacion-paralela.html) explica DAG, SIMD, MapReduce y por qué el rendimiento no crece solo con más núcleos.

### Sistemas de tipos

Un **sistema de tipos** asigna un tipo a cada expresión y variable y define cuándo una operación es válida. Sus propiedades:

- **Verificación estática** (en tiempo de compilación, como Java, Rust, Haskell o TypeScript) detecta errores antes de ejecutar; **verificación dinámica** (en tiempo de ejecución, como Python o JavaScript) es más flexible, pero los errores aparecen al correr el programa. Los lenguajes pueden ser **fuertemente tipados** (no convierten implícitamente `"2" + 2` en `"22"` sin aviso) o **débilmente tipados** (JavaScript hace coerción). **Tipado gradual** (TypeScript, Python con anotaciones y `mypy`) permite añadir comprobación estática donde haga falta.
- **Tipos compuestos:** arreglos, tuplas, registros, uniones (`int | str`), enumeraciones y funciones con tipos. `list[int]` o una `struct` en C son tipos compuestos; los genéricos (`list[T]`, `Resultado<T, E>`) permiten escribir código reutilizable sin perder seguridad de tipos.
- **Inferencia y polimorfismo:** el compilador puede inferir `x = 3` como entero sin anotarlo; el polimorfismo paramétrico (genéricos) y el de subtipo (interfaces) permiten una misma función sobre varios tipos.
- **Ejemplo que no verifica tipos:** en TypeScript, `let n: number = "dos";` es rechazado por el compilador antes de ejecutarse; en Python, `"2" + 2` no falla hasta que se ejecuta. Un lenguaje **tipado estáticamente** elimina toda una familia de errores, pero no detecta divisiones por cero, accesos fuera de rango ni errores lógicos. [Lenguajes y compilación](lenguajes-y-compilacion.html) muestra dónde encaja esta comprobación dentro del compilador.

## Comparar los estilos en el mismo problema

| Criterio | Imperativo | Funcional | Orientado a objetos |
|---|---|---|---|
| Unidad principal | instrucciones y variables | funciones puras | objetos con estado y métodos |
| Estado | mutable y explícito | se evita; se crean nuevos valores | encapsulado en objetos |
| Pruebas | se prueba el resultado y los efectos | funciones puras muy fáciles de probar | se prueban métodos e interacciones |
| Reutilización | funciones y módulos | composición de funciones | clases, interfaces y composición |
| Riesgo típico | estado cambiado en muchos lugares | aislamiento excesivo o código críptico | jerarquías rígidas o clases con demasiadas responsabilidades |
| Ejemplo de uso | simulación paso a paso | procesar datos y listas | modelar entidades de un dominio |

Ningún estilo es «el correcto» para todo. Un programa real en Python suele mezclar: clases para las entidades, funciones puras para cálculos, ciclos imperativos en el código de entrada/salida o en optimizaciones locales.

## Errores frecuentes

- **Creer que un lenguaje pertenece a un solo paradigma.** Python, JavaScript, Rust o C++ permiten varios estilos; hasta C tiene programación procedimental y simulaciones de objetos con structs y punteros.
- **Convertir el paradigma en identidad.** Discutir «POO contra funcional» sin mirar el problema suele producir código más complicado. Pregunta qué hace más claro y mantenible tu caso.
- **Usar `lambda` para todo.** Una lambda solo admite una expresión y pierde nombre y documentación; si la lógica es mediana, define una función con `def`.
- **Mutabilidad inesperada.** En estilo funcional, modificar una lista que otra función también referencia rompe la promesa de pureza. Copia o crea estructuras nuevas cuando corresponda.
- **Clases sin responsabilidad clara.** Meter todo en una clase gigantesca o crear jerarquías de herencia para reutilizar dos líneas hace que el código sea difícil de seguir.
- **Confundir orientación a objetos con interfaz gráfica.** Son cosas distintas: se puede programar con objetos en un script de consola y sin clases en una interfaz.

## Cómo comprobar lo aprendido

1. Ejecuta las tres versiones del cálculo de cuadrados de pares y comprueba que todas devuelven `[4, 16, 36]`.
2. Escribe una función pura `es_par(n)` y una función pura `doble(n)`; úsalas para obtener los dobles de los pares de `[1, 2, 3, 4]`. Resultado: `[4, 8]`.
3. Ejecuta el ejemplo de `CuentaBancaria`, comprueba que `saldo()` devuelve `150` después del depósito y que `depositar(-5)` lanza `ValueError`.
4. Para un sistema de biblioteca escolar, propón qué entidades modelarías con clases y qué cálculos harías como funciones puras. Justifica en dos oraciones.
5. Reescribe el ciclo de `depositar` con validación en una función auxiliar pura `validar_monto(monto)` y explica qué se gana y qué se pierde.
6. Explica qué es el despacho dinámico con un ejemplo de dos subclases que sobrescriben un método. Respuesta esperada: el método ejecutado depende del tipo real del objeto en tiempo de ejecución, no del tipo declarado de la variable.
7. Escribe un ejemplo breve de un monitor con variable de condición o de un flujo reactivo con cancelación, y señala qué recurso se libera.

Continúa con [Proyecto de Nivel 2](proyecto-nivel-2.html), donde mezclarás clases, estructuras propias y pruebas. Si vienes de sistemas, compara este control de memoria con [Memoria y punteros en C](memoria-y-punteros-en-c.html).

## Preguntas para seguir explorando

- ¿Por qué las funciones puras son más fáciles de probar de forma automática?
- ¿Qué problema intenta resolver la encapsulación y cuándo puede ser excesiva?
- ¿En qué situaciones la inmutabilidad te ahorra errores y en cuáles te hace gastar más memoria?
