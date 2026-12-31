---
titulo: "Modelos formales de cómputo: autómatas, gramáticas y máquinas de Turing"
slug: modelos-formales-de-computo
tipo: disciplina
disciplina: Informática
tema: Autómatas, lenguajes formales, gramáticas, máquinas de Turing y decidibilidad
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-30
resumen: Qué es un modelo de cómputo, cómo los autómatas, las expresiones regulares, las gramáticas y las máquinas de Turing describen qué se puede calcular, y por qué hay problemas que ningún programa puede resolver siempre.
prerrequisitos:
  - Haber leído Complejidad algorítmica
  - Conocer la idea de algoritmo y de lenguaje de programación
fundamentos:
  - Un modelo de cómputo es una definición precisa de qué pasos puede dar una máquina
  - Los autómatas finitos reconocen lenguajes regulares descritos por expresiones regulares
  - Las gramáticas generan lenguajes y se clasifican en la jerarquía de Chomsky
  - La máquina de Turing captura la noción intuitiva de procedimiento efectivo
  - Hay problemas indecidibles: no existe un algoritmo que siempre termine con la respuesta correcta
relaciones:
  - prerrequisito:complejidad-algoritmica
  - relacionado_con:lenguajes-y-compilacion
  - relacionado_con:algoritmos-y-pseudocodigo
  - relacionado_con:representacion-del-conocimiento-y-razonamiento
  - relacionado_con:complejidad-computacional-p-np
  - relacionado_con:matematica-discreta-demostraciones-y-conteo
  - parte_de:informatica-mapa
fuentes:
  - Stanford Encyclopedia of Philosophy — «Turing Machines» — https://plato.stanford.edu/entries/turing-machine/
  - Stanford Encyclopedia of Philosophy — «Computability and Complexity» — https://plato.stanford.edu/entries/computability/
  - MIT OpenCourseWare — «6.045J Automata, Computability and Complexity» — https://ocw.mit.edu/courses/6-045j-automata-computability-and-complexity-spring-2011/
  - Sipser, «Introduction to the Theory of Computation» (referencia bibliográfica, sin enlace)
limites:
  - Es una introducción conceptual; el pumping lemma se demuestra con un ejemplo y no se cubren todas las técnicas de demostración ni la minimización de autómatas paso a paso.
  - No cubre máquinas de Turing cuánticas, autómatas de pila deterministas frente a no deterministas con detalle formal ni la equivalencia completa de gramáticas.
  - No trata complejidad de circuitos, lógica temporal ni semántica formal de lenguajes; P y NP se desarrollan en Complejidad computacional.
  - Las afirmaciones sobre decidibilidad se presentan sin la construcción completa de la máquina universal.
---

## Para qué sirve un modelo de cómputo

Un programa en Python corre en una máquina física, pero el **poder** del programa —qué puede calcular y qué no— no depende de la marca de la computadora. Los modelos formales de cómputo son máquinas imaginarias muy simples, con reglas exactas, que permiten estudiar qué es calculable y con qué recursos. Suena abstracto, pero gracias a ellos existen los lenguajes de programación, los analizadores sintácticos y las herramientas que detectan expresiones regulares y gramáticas.

La pregunta que guía el área es: **¿qué pueden hacer las máquinas de cómputo y qué no pueden hacer nunca?** La respuesta es sorprendente: hay tantos problemas como para los que hay algoritmos, y muchos más para los que no los habrá jamás.

## Alfabetos, cadenas y lenguajes

Un **alfabeto** es un conjunto finito de símbolos, por ejemplo {0, 1} o {a, b, c}. Una **cadena** es una secuencia finita de símbolos; la cadena vacía se escribe ε. Un **lenguaje** es un conjunto de cadenas. Casi todo lo que hacemos con texto, números o programas se puede ver como un lenguaje: los enteros válidos, las direcciones de correo, los programas que no tienen errores de sintaxis, los programas infinitos.

## Autómatas finitos y expresiones regulares

Un **autómata finito determinista (AFD)** tiene un número finito de estados, una lectura de izquierda a derecha de la cadena y transiciones para cada símbolo. Al terminar, acepta si está en un estado de aceptación. Es la máquina que hay detrás de «¿esta cadena termina en 01?» o «¿este texto tiene un número par de unos?».

Un **autómata finito no determinista (AFN)** permite varias transiciones para el mismo símbolo. Aunque parezca más poderoso, ambos reconocen exactamente los mismos lenguajes: los **regulares**. Las **expresiones regulares** son una notación compacta para esos lenguajes (`[a-z]+@[a-z]+\.[a-z]{2,}`), y por eso los motores de búsqueda, los validadores y los editores las usan. La equivalencia se traduce en algoritmos: convertir una expresión regular a un AFN, luego a un AFD, minimizarlo.

| Modelo | Memoria | Qué reconoce | Uso típico |
|---|---|---|---|
| Autómata finito | Finita (estados) | Lenguajes regulares | Validar formatos, buscar patrones |
| Autómata de pila | Pila | Lenguajes libres de contexto | Analizar expresiones y estructuras anidadas |
| Máquina de Turing | Cinta ilimitada | Lenguajes recursivamente enumerables | Definir qué es calculable |

## Gramáticas y la jerarquía de Chomsky

Una **gramática** es un conjunto de reglas que dicen cómo sustituir símbolos por cadenas. En la **forma normal de Backus-Naur (BNF)** se escribe la sintaxis de un lenguaje de programación:

```text
expr  ::= termino (("+" | "-") termino)*
termino ::= factor (("*" | "/") factor)*
factor  ::= numero | "(" expr ")"
```

La **jerarquía de Chomsky** clasifica gramáticas según el modelo necesario para reconocer su lenguaje: regulares (tipo 3, autómatas finitos), libres de contexto (tipo 2, autómatas de pila), sensibles al contexto (tipo 1) y sin restricciones (tipo 0, máquinas de Turing). Los compiladores usan gramáticas libres de contexto para analizar la sintaxis y construyen un árbol de derivación; los analizadores léxicos suelen usar autómatas finitos.

## No determinismo

Un autómata o una máquina pueden ser **deterministas** (una sola transición posible para cada estado y símbolo) o **no deterministas** (varias alternativas). Un AFN acepta si **existe** algún camino que consume toda la entrada y termina en aceptación. Aunque parezca más poderoso, un AFN se puede convertir en un AFD con la **construcción de subconjuntos**: los estados del AFD son conjuntos de estados del AFN. El precio es que el número de estados puede pasar de `n` a `2ⁿ`, pero el poder de reconocimiento es el mismo.

En las máquinas de Turing, el no determinismo significa que en cada paso puede haber varias configuraciones siguientes; la máquina acepta si alguna rama acepta. Tampoco aumenta el conjunto de problemas decidibles: una máquina determinista puede simular la no determinista explorando el árbol de configuraciones (con costo exponencial). Lo que sí cambia es **cómo se mide el tiempo**: la clase **NP** se define con máquinas de Turing no deterministas que deciden en tiempo polinomial, equivalente a «verificable en tiempo polinomial». El no determinismo modela la idea de adivinar una solución y comprobarla.

## Autómatas de pila y lenguajes libres de contexto

Un **autómata de pila (PDA)** es como un autómata finito con una **pila** de memoria ilimitada LIFO (último en entrar, primero en salir). En cada paso lee un símbolo, cambia de estado y puede apilar o desapilar. No puede leer directamente del fondo o del medio: solo la cima. Los PDA (**no deterministas**) reconocen exactamente los **lenguajes libres de contexto**, los mismos que generan las gramáticas libres de contexto.

Ejemplo clásico: `L = {0ⁿ1ⁿ | n ≥ 0}` (tantos ceros como unos). Un PDA lo reconoce así: por cada `0` apila un símbolo; al ver el primer `1` empieza a desapilar; si la pila se vacía justo al terminar la entrada, acepta. Un autómata finito no puede hacerlo porque necesita recordar cuántos ceros vio, y no tiene memoria ilimitada. La correspondencia con gramáticas se ve en la gramática `S → 0S1 | ε`, que genera esas cadenas; los árboles de derivación son su estructura sintáctica.

Aplicaciones directas: los **analizadores sintácticos** de compiladores usan gramáticas libres de contexto (y PDA) para validar el anidamiento de paréntesis, bloques, expresiones y lenguajes. Los formatos como JSON o XML tienen gramáticas de este tipo; validar si un archivo está bien formado es reconocer un lenguaje libre de contexto. Los PDA deterministas reconocen una subclase (lenguajes deterministas libres de contexto) suficiente para la mayoría de lenguajes de programación; los no deterministas son más generales y por eso los generadores de analizadores usan algoritmos como Earley o CYK, mientras que los analizadores LL y LR restringen la gramática.

## El pumping lemma

Para demostrar que un lenguaje **no** es regular se usa el **pumping lemma (lema de bombeo)**. Si `L` es regular, existe una constante `p` (dependiente de `L`) tal que toda cadena `w ∈ L` con `|w| ≥ p` se puede escribir como `w = xyz` cumpliendo:

1. `|xy| ≤ p` y `|y| ≥ 1` (el segmento que se repite no está vacío y aparece cerca del inicio);
2. para todo `i ≥ 0`, la cadena `x yⁱ z` también pertenece a `L`.

La intuición: el AFD tiene `p` estados, así que cualquier cadena de longitud `p` o más debe repetir un estado; el tramo entre la primera y la segunda visita se puede repetir o quitar sin salir del lenguaje.

**Ejemplo de demostración por contradicción:** supongamos que `L = {0ⁿ1ⁿ | n ≥ 0}` fuera regular y sea `p` su constante. Tomamos `w = 0^p 1^p`, que pertenece a `L` y tiene longitud `2p ≥ p`. El lema dice que `w = xyz` con `|xy| ≤ p` y `|y| ≥ 1`. Como los primeros `p` símbolos son ceros, `y` está formado solo por ceros: `y = 0^k`, `k ≥ 1`. Al bombear con `i = 2` obtenemos `x y² z = 0^(p+k) 1^p`, que tiene más ceros que unos y no pertenece a `L`. Contradicción. Por tanto `L` no es regular.

Cuidados: el pumping lemma es una condición **necesaria**, no suficiente; que un lenguaje lo cumpla no demuestra que sea regular. La versión para lenguajes libres de contexto es más elaborada: `w = uvwxy` con `|vwx| ≤ p`, `|vx| ≥ 1` y `u vⁱ w xⁱ y ∈ L`; sirve, por ejemplo, para demostrar que `{aⁿbⁿcⁿ | n ≥ 0}` no es libre de contexto.

## Dónde encaja

Estos modelos son la base de [Lenguajes y compilación](lenguajes-y-compilacion.html) (léxico con autómatas, sintaxis con gramáticas y PDA), de [Complejidad computacional](complejidad-computacional-p-np.html) (P, NP y el no determinismo) y de [Matemática discreta](matematica-discreta-demostraciones-y-conteo.html) (diagonalización y cardinalidad).

## Máquinas de Turing y los límites del cálculo

Alan Turing propuso en 1936 una máquina con una cinta infinita, una cabeza que lee y escribe y una tabla finita de reglas. Aunque parezca humilde, puede simular cualquier computadora actual: la **máquina universal** toma como entrada la descripción de otra máquina y su cinta, y ejecuta su comportamiento. Esta idea es el fundamento teórico de los lenguajes interpretados y de los sistemas operativos.

De aquí salen dos resultados centrales:

- **No todo es decidible.** El problema de la parada pregunta si un programa termina con una entrada dada. Turing demostró que no existe una máquina de Turing que lo decida siempre. Tampoco existe un algoritmo general que determine si dos programas hacen lo mismo, ni que verifique cualquier propiedad semántica no trivial.
- **La tesis de Church-Turing.** Los modelos razonables de cálculo (máquinas de Turing, cálculo lambda, funciones recursivas, lenguajes de programación) tienen el mismo poder expresivo. Cuando se habla de «computable» se piensa en una máquina de Turing.

Esto no detiene la ingeniería: los problemas concretos se acotan con restricciones, se usan aproximaciones, timeouts y verificadores parciales. Pero sí explica por qué las herramientas de análisis no pueden probar de todo.

## Invariantes formales y por qué importan

Un **invariante** es una propiedad que se conserva en cada paso de un procedimiento. En algoritmos, un invariante de ciclo justifica por qué el resultado final es correcto: por ejemplo, que la parte izquierda de un arreglo ya está ordenada y contiene los elementos menores. La misma idea aparece en los modelos formales: un autómata nunca sale de cierto conjunto de estados alcanzables, y una máquina de Turing puede conservar la propiedad de que la cinta en cierto punto es una configuración válida.

Aprender a pensar con invariantes ayuda a escribir código más seguro y a entender las pruebas de correctitud. No es un adorno matemático: es la diferencia entre «creo que funciona» y «puedo explicar por qué funciona».

## Conexión con otras fichas

[Lenguajes y compilación](lenguajes-y-compilacion.html) lleva estos modelos al proceso real de traducir código. [Complejidad algorítmica](complejidad-algoritmica.html) añade los recursos (tiempo y memoria) que aquí no se miden. [Representación del conocimiento y razonamiento](representacion-del-conocimiento-y-razonamiento.html) usa la lógica como otro formalismo para describir y deducir.

## Lo que esta ficha no resuelve

- No es un curso completo de teoría de autómatas ni de teoría de la computabilidad; las demostraciones completas de equivalencias y minimización requieren desarrollo.
- No cubre lenguajes sensibles al contexto ni la jerarquía con detalle, ni máquinas de Turing no deterministas o cuánticas.
- No trata la complejidad computacional (P, NP, NP-completos), que pertenece a otra ficha.
- No enseña a construir analizadores sintácticos reales, solo la idea de gramática y de árbol de derivación.

## Preguntas para seguir explorando

- ¿Por qué una expresión regular no puede reconocer correctamente paréntesis balanceados de cualquier profundidad?
- ¿Cómo se relaciona una máquina de Turing con una computadora que tiene memoria finita?
- Si el problema de la parada es indecidible, ¿por qué los programadores pueden detectar que un bucle infinito concreto no termina?
- ¿Qué es más fuerte: una gramática libre de contexto o una expresión regular? Da un ejemplo.
