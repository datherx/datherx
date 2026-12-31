---
titulo: "Circuitos secuenciales y diseño digital: relojes, flip-flops, máquinas de estados y minimización"
slug: circuitos-secuenciales-y-diseno-digital
tipo: disciplina
disciplina: Informática
tema: Relojes, latches y flip-flops, máquinas de estados finitos, minimización y diseño de circuitos
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo un circuito digital recuerda información usando relojes y flip-flops, cómo se diseñan máquinas de estados finitos para controlar un sistema, cómo simplificar funciones booleanas con Karnaugh y cómo se construye un sumador y un contador a partir de compuertas.
prerrequisitos:
  - Haber hecho Práctica — tablas de verdad, compuertas y un sumador binario
  - Entender la representación binaria y las tablas de verdad
fundamentos:
  - Un circuito combinacional depende solo de sus entradas actuales; uno secuencial depende también del estado almacenado
  - El reloj sincroniza los cambios y los flip-flops guardan un bit entre ciclos
  - Una máquina de estados finitos modela el comportamiento secuencial con estados, entradas y salidas
  - La minimización de funciones booleanas reduce compuertas y por tanto área, consumo y retardo
  - Registros, contadores y memorias se construyen encadenando flip-flops con lógica combinacional
relaciones:
  - prerrequisito:practica-logica-digital
  - prerrequisito:representacion-de-datos
  - relacionado_con:arquitectura-de-computadoras
  - relacionado_con:modelos-formales-de-computo
  - relacionado_con:rendimiento-y-evaluacion-de-sistemas
  - relacionado_con:representacion-del-conocimiento-y-razonamiento
  - parte_de:informatica-mapa
fuentes:
  - MIT OpenCourseWare — «6.004 Computation Structures» — https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/
  - Nand2Tetris — «Build a Modern Computer from First Principles» — https://www.nand2tetris.org/
  - SparkFun Learn — «Digital Logic» — https://learn.sparkfun.com/tutorials/digital-logic
  - Harris y Harris, «Digital Design and Computer Architecture» (referencia bibliográfica, sin enlace)
limites:
  - Es una introducción de nivel digital; no cubre diseño con lenguajes HDL (Verilog/VHDL), FPGA ni temporización física detallada.
  - No desarrolla hazards, sincronización de señales asíncronas ni diseño de bajo nivel transistor.
  - La minimización se enseña con Karnaugh para pocas variables; Quine-McCluskey y herramientas automáticas solo se mencionan.
  - Los circuitos se presentan de forma lógica, sin voltajes, corrientes ni familias lógicas.
---

## Lo que cambia cuando hay memoria

Un **circuito combinacional** como el sumador de [Práctica — tablas de verdad, compuertas y un sumador binario](practica-logica-digital.html) calcula su salida únicamente a partir de las entradas actuales. Si se quita la entrada, la salida desaparece: no recuerda nada.

Un **circuito secuencial** tiene estado interno. Su salida depende de las entradas actuales **y** del estado guardado. Esa memoria es lo que permite construir contadores, registros, máquinas de control, memorias y, en última instancia, la unidad de control de una computadora. La diferencia entre un montón de compuertas y un procesador está, en gran medida, en la realimentación y el reloj.

La idea de máquina de estados finitos ya apareció como modelo formal en [Modelos formales de cómputo](modelos-formales-de-computo.html). Aquí la bajamos a circuitos: estados representados por bits, transiciones con compuertas y salidas que controlan otros componentes.

## Reloj, latches y flip-flops

El **reloj** es una señal que alterna entre 0 y 1 de forma periódica. Sincroniza cuándo se actualizan los elementos de memoria: en un diseño síncrono, todos los flip-flops capturan su nueva entrada en el flanco del reloj (de subida o de bajada). Entre flancos, las señales se propagan por la lógica combinacional y se estabilizan antes del siguiente flanco.

Un **latch** es un elemento de memoria sensible a nivel: mientras la señal de habilitación está activa, la salida sigue a la entrada (transparente); cuando se desactiva, mantiene el último valor. Un **flip-flop** es sensible a flanco: solo cambia en el instante del flanco y es el elemento estándar para diseñar circuitos síncronos predecibles.

Tipos comunes de flip-flop:

| Tipo | Entradas | Comportamiento | Uso |
|---|---|---|---|
| SR | S, R | Set y reset; estado prohibido si S=R=1 en algunas versiones | Base didáctica |
| D | D | En el flanco, Q pasa a ser D | Registros y pipelines |
| JK | J, K | Como SR sin estado prohibido; con J=K=1 alterna | Contadores |
| T | T | Con T=1 alterna en cada flanco | Divisores de frecuencia y contadores |

El flip-flop **D** es el más usado en computadoras: con un bit de entrada y una señal de reloj almacena ese bit. Un **registro** de n bits es un banco de n flip-flops D que comparten el reloj; un **registro de desplazamiento** encadena la salida de uno con la entrada del siguiente.

Construir un flip-flop D a partir de compuertas requiere realimentación (cruzar la salida con la entrada). Esa realimentación es justo lo que un circuit combinacional no tenía. Y es también la fuente de riesgos: si dos flip-flops se leen y escriben en momentos distintos pueden aparecer condiciones de carrera; por eso se usan relojes, enable y, en sistemas reales, análisis de tiempos.

## Máquinas de estados finitos

Una **máquina de estados finitos (FSM)** tiene un conjunto finito de estados, un estado inicial, entradas y una función de transición. Puede tener salidas:

- **Modelo de Moore:** la salida depende solo del estado actual.
- **Modelo de Mealy:** la salida depende del estado actual y de la entrada.

Ejemplo cotidiano: un detector de secuencia que enciende una luz cuando detecta `101` seguido en una entrada serial. Estados posibles: `inicio` (nada), `uno` (vio 1), `diez` (vio 10) y `encontrado` (vio 101). Cada bit nuevo mueve de estado; en `encontrado` se enciende la salida. La tabla de transiciones deja claro qué hacer en cada caso y es más fácil de verificar que una red de compuertas improvisada.

Pasos para diseñar una máquina de estados:

1. Definir las entradas y salidas.
2. Dibujar o tabular los estados y las transiciones; decidir si es Moore o Mealy.
3. Asignar códigos binarios a los estados (con `n` bits hay hasta `2ⁿ` estados).
4. Construir la tabla de verdad de la lógica de siguiente estado y de salida.
5. Simplificar las funciones y dibujar el circuito con flip-flops y compuertas.
6. Verificar con simulaciones y casos límite: entradas que faltan, reinicio, estados no usados.

Las FSM aparecen en controladores de tráfico, echadores de monedas, protocolos de comunicación, parsers y en la unidad de control de una CPU. En la práctica se escriben en HDL o en lenguajes como C con `switch`, pero el modelo mental es el mismo.

## Diseño de circuitos y minimización

Simplificar una función booleana reduce compuertas, área, consumo y retardo. Las herramientas básicas:

- **Álgebra booleana:** aplicar identidades como `A + A·B = A`, `A + ¬A = 1`, `A·(A + B) = A` y De Morgan.
- **Mapa de Karnaugh:** una cuadrícula de 2, 3 o 4 variables (o más con cuidado) que agrupa unos adyacentes en potencias de dos para obtener la expresión más simple en suma de productos. Es visual y muy útil para pocas variables.
- **Quine-McCluskey y métodos automáticos:** algoritmos que sistematizan la minimización para más variables; son la base de los optimizadores en herramientas de síntesis.

Un ejemplo con dos variables: `F(A,B) = A·B + A·¬B = A`. El mapa agrupa dos unos adyacentes y elimina B. Para tres variables, agrupar cuatro unos puede eliminar dos variables.

La minimización tiene un límite práctico: en un circuito real con cientos de miles de compuertas, nadie dibuja mapas de Karnaugh; se usan herramientas de síntesis que también consideran retardos, consumo y disponibilidad de celdas. Pero entender por qué `A + A·B = A` ayuda a leer código y a entender que más compuertas no siempre es más claro ni más rápido.

### Sumadores y circuitos aritméticos

Un **semisumador** suma dos bits `A` y `B` y da suma `S = A XOR B` y acarreo `C = A AND B`. Un **sumador completo** añade tres bits (A, B y acarreo de entrada) y produce suma y acarreo de salida:

- `S = A ⊕ B ⊕ Cin`
- `Cout = (A·B) + (Cin·(A ⊕ B))`

Encadenando n sumadores completos (el acarreo de cada uno entra al siguiente) se obtiene un **sumador con propagación de acarreo**. Es simple, pero el acarreo tarda en propagarse de un extremo a otro; por eso los procesadores usan sumadores con acarreo anticipado (*carry-lookahead*) o técnicas de prefijos paralelos para reducir el retardo. Ahí se ve la conexión directa entre el diseño lógico y el rendimiento que estudia [Rendimiento y evaluación de sistemas](rendimiento-y-evaluacion-de-sistemas.html).

**Contadores:** un contador binario de n bits encadena flip-flops de tipo T o JK con la señal de reloj (o usa lógica de incremento con flip-flops D). Un contador módulo 10, por ejemplo, cuenta de 0 a 9 y vuelve a 0; necesita lógica que detecte el estado 9 y reinicie el siguiente. Los contadores se usan para direcciones, temporizadores, divisores de frecuencia y relojes de sistema.

**Registros y memoria:** agrupar flip-flops D con un mismo reloj forma un registro de n bits. Añadir un multiplexor por celda permite escribir solo cuando se selecciona, lo que lleva a las memorias RAM síncronas: dirección, dato, reloj y señal de escritura. A gran escala, la memoria se organiza en celdas y decodificadores; el principio es el mismo que un registro.

## Del circuito a la computadora

[Arquitectura de computadoras](arquitectura-de-computadoras.html) usa estos bloques para construir la ruta de datos y la unidad de control:

- El **contador de programa (PC)** es un registro con lógica de incremento y carga.
- El **banco de registros** es un arreglo de flip-flops con puertos de lectura y escritura.
- La **ALU** combina sumadores, compuertas y multiplexores para operar sobre datos.
- La **unidad de control** es una FSM (o microcódigo) que interpreta la instrucción y genera señales de habilitación.
- El **reloj** global coordina las etapas; la frecuencia máxima depende del camino más lento entre flip-flops.

Un **pipeline** es dividir la ruta de datos en etapas separadas por registros. Cada etapa hace una parte de la instrucción por ciclo; aunque una instrucción tarda varios ciclos, se completan varias en paralelo (idealmente una por ciclo). Eso aumenta el rendimiento siempre que las etapas estén balanceadas y se manejen los riesgos (dependencias de datos, saltos). El costo en área y complejidad es real; no todo se paraleliza gratis.

El **escalamiento** (más núcleos, más frecuencia, más memoria) no es lineal: la frecuencia choca con el consumo y el calor, y más núcleos solo ayudan si el programa tiene paralelismo. La ley de Amdahl y la evaluación de rendimiento se tratan en [Rendimiento y evaluación de sistemas](rendimiento-y-evaluacion-de-sistemas.html).

## Errores frecuentes

- **Confundir combinacional con secuencial.** Si la salida depende del historial, necesitas estado y reloj.
- **Usar un latch transparente donde se espera un flip-flop.** Puede dejar pasar cambios durante todo el nivel y crear carreras.
- **No asignar código a estados no usados.** En una FSM, los estados inválidos deben llevar a un estado seguro.
- **Olvidar el reinicio.** Un contador o controlador debe poder volver a un estado conocido al arrancar.
- **Pensar que simplificar siempre es mejor.** Menos compuertas puede aumentar el retardo si aumenta el abanico o la profundidad lógica.
- **Ignorar el tiempo de propagación.** Un circuito lógico correcto puede fallar si el reloj es más rápido que el camino crítico.

## Cómo comprobar lo aprendido

1. Dibuja la tabla de transiciones de una FSM que detecta la secuencia `110` y diseñada como Moore. ¿Cuántos estados necesitas como mínimo? Respuesta esperada: cuatro estados: inicio, vio 1, vio 11 y encontró 110; con solapamiento se puede reutilizar el estado de «vio 1» tras el último 0.
2. Simplifica `F(A,B,C) = Σm(1,3,5,7)` con Karnaugh. Respuesta esperada: los cuatro unos forman un grupo de 4, la variable que cambia es A, queda `F = C`.
3. Construye un sumador completo con compuertas y verifica todas las combinaciones de A, B y Cin. ¿Cuándo Cout es 1? Respuesta esperada: cuando al menos dos entradas son 1.
4. ¿Cuántos flip-flops D necesitas para un registro de 32 bits? ¿Y para un contador que cuenta hasta 100? Respuesta esperada: 32 flip-flops; para 0..100 hacen falta 7 bits (2⁷=128), así que 7 flip-flops con lógica de reinicio en 100.
5. Explica por qué un flip-flop D necesita realimentación para almacenar. Respuesta esperada: sin realimentación la salida solo refleja la entrada actual; con realimentación el valor capturado se mantiene entre flancos.
6. ¿Qué ventaja y qué costo tiene dividir la ruta de datos en pipeline? Respuesta esperada: más rendimiento por ciclo al solapar instrucciones; costo en área, complejidad de riesgos y latencia individual.

## Lo que esta ficha no resuelve

- No enseña Verilog/VHDL ni flujo de FPGA; solo el modelo lógico.
- No cubre análisis de tiempos estáticos, metastabilidad ni diseño asíncrono.
- No entra en tecnología de transistores, voltajes, consumo eléctrico ni familias lógicas.
- No implementa una CPU completa; eso se ve en arquitectura de computadoras y en proyectos prácticos.

## Preguntas para seguir explorando

- ¿Por qué un contador módulo 10 necesita lógica extra y un contador binario de 4 bits no?
- ¿Cómo se convertiría una FSM de Moore a Mealy y qué cambia en las salidas?
- ¿Qué es un riesgo de datos en un pipeline y cómo lo resolverías sin detener todo?
- ¿Por qué los procesadores modernos tienen varios niveles de caché y relojes por dominio?
- ¿Cómo se relaciona el mapa de Karnaugh con la minimización de expresiones lógicas en programación?
