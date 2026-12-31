---
titulo: "Complejidad computacional: notación asintótica formal, P, NP y NP-completos"
slug: complejidad-computacional-p-np
tipo: disciplina
disciplina: Informática
tema: Cotas asintóticas, clases de complejidad, reducciones y problemas NP-completos
nivel: profundo
estado: verificado
fecha_revision: 2026-12-30
resumen: Qué significan formalmente las cotas O, Ω y Θ, qué son las clases P, NP y NP-completo, cómo se relaciona un problema con otro mediante reducciones y por qué la pregunta P frente a NP sigue abierta y qué consecuencias prácticas tiene.
prerrequisitos:
  - Haber leído Complejidad algorítmica y Modelos formales de cómputo
  - Manejar grafos, conjuntos y demostraciones sencillas
fundamentos:
  - O, Ω y Θ describen cómo crece una función respecto a otra en el límite
  - P es la clase de problemas decidibles en tiempo polinomial
  - NP es la clase de problemas cuya solución se verifica en tiempo polinomial
  - Un problema es NP-completo si está en NP y todo problema de NP se reduce a él en tiempo polinomial
  - Si P = NP o no es una pregunta abierta con consecuencias prácticas y teóricas
relaciones:
  - prerrequisito:complejidad-algoritmica
  - prerrequisito:modelos-formales-de-computo
  - relacionado_con:paradigmas-algoritmicos
  - relacionado_con:estructuras-de-datos-avanzadas
  - relacionado_con:criptografia-moderna-y-criptoanalisis
  - relacionado_con:matematica-discreta-demostraciones-y-conteo
  - parte_de:informatica-mapa
fuentes:
  - Stanford Encyclopedia of Philosophy — «Computability and Complexity» — https://plato.stanford.edu/entries/computability/
  - MIT OpenCourseWare — «6.045J Automata, Computability and Complexity» — https://ocw.mit.edu/courses/6-045j-automata-computability-and-complexity-spring-2011/
  - Clay Mathematics Institute — «P vs NP» — https://www.claymath.org/millennium/p-vs-np/
  - Garey y Johnson, «Computers and Intractability» (referencia bibliográfica, sin enlace)
  - Arora y Barak, «Computational Complexity: A Modern Approach» (referencia bibliográfica, sin enlace)
limites:
  - Es una introducción conceptual; no construye la reducción de Cook-Levin ni demuestra NP-completitud de cada problema citado.
  - No cubre clases más finas como NL, PSPACE, BPP, coNP ni jerarquías de tiempo y espacio.
  - No enseña técnicas avanzadas de aproximación, parametrización ni algoritmos aleatorizados.
  - Los ejemplos de reducción son esquemas, no pruebas formales completas.
---

## De Big-O a cotas formales

En [Complejidad algorítmica](complejidad-algoritmica.html) se usó Big-O de forma intuitiva: «este algoritmo es O(n²)». Para razonar sobre clases de problemas hace falta precisión.

Sean `f(n)` y `g(n)` funciones de los naturales a reales no negativos:

- **`f(n) = O(g(n))`** si existen constantes `c > 0` y `n₀` tales que `0 ≤ f(n) ≤ c·g(n)` para todo `n ≥ n₀`. Es una **cota superior**: `f` no crece más rápido que `g`.
- **`f(n) = Ω(g(n))`** si existen `c > 0` y `n₀` tales que `f(n) ≥ c·g(n)` para todo `n ≥ n₀`. Es una **cota inferior**: `f` crece al menos como `g`.
- **`f(n) = Θ(g(n))`** si `f(n) = O(g(n))` y `f(n) = Ω(g(n))`. Las dos funciones crecen al mismo orden.

Ejemplos:

- `3n² + 5n + 2 = Θ(n²)` y también `= O(n³)`, pero no `= O(n)`.
- `log₂ n = Ω(1)` y `n log n = Ω(n)`, pero `n log n` no es `Θ(n)`.
- `2ⁿ = Ω(nᵏ)` para cualquier `k` fijo: ningún polinomio alcanza a una exponencial.

Estas definiciones comparan comportamiento **asintótico** (para n grande), no tiempos exactos. Un algoritmo O(n²) con constante pequeña puede ser más rápido que uno O(n log n) con constante enorme para n moderada; por eso la medición empírica y el análisis asintótico se complementan. Las cotas inferiores son más difíciles: demostrar que **ningún** algoritmo puede resolver un problema más rápido que Ω(f(n)) requiere un modelo de cómputo preciso, como la máquina de Turing o el árbol de decisión.

## Tiempo, espacio y modelos de cómputo

Las clases de complejidad agrupan problemas según los recursos que necesitan. Tomamos como modelo una máquina de Turing determinista o, de forma equivalente, una computadora con memoria ilimitada y operaciones elementales de costo constante.

- **Tiempo polinomial:** O(nᵏ) para alguna constante k.
- **Tiempo exponencial:** O(2^(nᵏ)) o peor.
- **Espacio:** memoria adicional usada durante el cálculo.

Cuando decimos que un problema es **tratable** en la práctica, solemos referirnos a que existe un algoritmo polinomial con constante razonable. Un problema puede tener un algoritmo exponencial y seguir siendo decidible: la **indecidibilidad** de [Modelos formales de cómputo](modelos-formales-de-computo.html) es un límite más fuerte, porque ni siquiera termina siempre.

## La clase P

**P** es el conjunto de problemas de decisión que se pueden resolver en tiempo polinomial. Ejemplos:

- ¿Una cadena contiene un patrón? (KMP o expresiones regulares acotadas)
- ¿Hay camino entre dos vértices de un grafo? (BFS)
- ¿Un número es primo? (AKS es polinomial, aunque en la práctica se usan pruebas probabilísticas)
- ¿Se puede ordenar una lista con comparaciones? (merge sort)
- ¿Hay un árbol de expansión mínimo? (Prim/Kruskal)
- ¿Dos cadenas tienen LCS de longitud al menos k? (programación dinámica)

P contiene los problemas que consideramos «fáciles» desde el punto de vista teórico. Eso no significa que todo algoritmo P sea simple ni que su constante sea pequeña; significa que el crecimiento es manejable cuando n crece.

## La clase NP y los certificados

**NP** es el conjunto de problemas de decisión para los que una respuesta **«sí»** se puede **verificar en tiempo polinomial** si alguien nos da un certificado (una pista o solución). Formalmente, existe un verificador polinomial `V` y un certificado `c` de tamaño polinomial tal que la respuesta es «sí» si y solo si `V(x, c)` acepta.

Ejemplos:

- **SAT:** ¿existe una asignación de verdad que haga verdadera una fórmula booleana? El certificado es la asignación; verificar lleva tiempo lineal en el tamaño de la fórmula.
- **Camino hamiltónico:** ¿hay un recorrido que visite todos los vértices una vez? El certificado es el orden de los vértices; verificar que cada consecutivo tenga arista es polinomial.
- **Clique de tamaño k:** ¿hay k vértices todos conectados entre sí? El certificado es el conjunto; verificar toma O(k²).
- **Mochila 0/1:** ¿hay una selección con peso ≤ C y valor ≥ V? El certificado es el subconjunto.
- **3-coloración de grafos:** ¿se pueden colorear los vértices con 3 colores sin que dos adyacentes compartan color? El certificado es la coloración.

Todo problema de P está en NP: si puedes resolverlo en tiempo polinomial, también puedes verificar una solución (ignorando el certificado). No se conoce si P = NP; es el famoso **problema P vs NP**, uno de los siete Problemas del Milenio del Clay Mathematics Institute. La intuición mayoritaria es que P ≠ NP, pero nadie lo ha demostrado.

Un matiz importante: NP **no significa «no polinomial»** ni «imposible». Significa «verificable en tiempo polinomial». Un problema NP puede ser fácil o difícil; la pregunta es si también tiene un algoritmo polinomial para encontrarlo.

## Reducciones y NP-completitud

Una **reducción polinomial** de un problema A a un problema B es un algoritmo que transforma cualquier instancia de A en una instancia de B en tiempo polinomial, de modo que la respuesta es la misma: A tiene solución «sí» si y solo si B la tiene.

Si A se reduce a B, resolver B resuelve A con el mismo costo más la transformación. En notación: `A ≤ₚ B`. Esto permite comparar dificultades: B es al menos tan difícil como A.

Un problema es **NP-completo** si:

1. Pertenece a NP, y
2. Todo problema de NP se reduce a él en tiempo polinomial.

**Teorema de Cook-Levin (1971):** SAT es NP-completo. La demostración traduce el funcionamiento de una máquina de Turing no determinista que verifica una instancia a una fórmula booleana grande pero polinomial. A partir de SAT se demostró que muchos otros problemas son NP-completos por reducción:

| Problema | Reducción típica | Ejemplo de uso |
|---|---|---|
| 3-SAT | Caso especial de SAT | Verificación de fórmulas |
| Clique | Desde 3-SAT o independiente | Detección de grupos densos |
| Conjunto independiente | Desde clique (grafo complemento) | Selección sin conflictos |
| Cubrimiento de vértices | Desde independiente | Monitoreo de redes |
| Camino hamiltónico | Desde 3-SAT o ciclo hamiltónico | Rutas que pasan por todos |
| Viajante (TSP de decisión) | Desde hamiltónico | Logística |
| Mochila 0/1 | Desde partición/SAT | Selección con presupuesto |
| 3-coloración | Desde 3-SAT | Planificación de horarios |

Para demostrar que un problema nuevo X es NP-completo, el camino habitual es:

1. Mostrar que X está en NP (describir el certificado y cómo verificarlo en tiempo polinomial).
2. Elegir un problema Y ya conocido como NP-completo.
3. Construir una reducción polinomial de Y a X y demostrar que conserva la respuesta «sí» en ambos sentidos.

No basta con decir «X se parece a un problema NP-completo»: hay que construir la transformación y justificarla. En esta ficha no desarrollamos las construcciones completas; se citan como orientación y se recomienda estudiar las pruebas en Garey y Johnson o en Arora y Barak.

## Consecuencias prácticas de NP-completitud

Si un problema es NP-completo:

- **No se espera un algoritmo polinomial general** salvo que P = NP.
- En instancias pequeñas la fuerza bruta o la programación dinámica pueden ser suficientes.
- En instancias grandes se usan **algoritmos de aproximación** (con garantía de cuán cerca del óptimo), **heurísticas** (buenas soluciones sin garantía), **algoritmos parametrizados** (exponenciales solo en un parámetro pequeño como k) o **restricciones** (resolver un caso especial que sí es P).
- Los solucionadores modernos (SAT, programación entera, restricciones) resuelven instancias reales grandes aprovechando estructura, aunque su peor caso sea exponencial.

La NP-completitud no es una excusa para rendirse: es una guía para elegir la estrategia correcta y no perder semanas buscando un algoritmo mágico que probablemente no existe.

## Más allá de NP

Menciones breves para ubicar el mapa:

- **coNP:** problemas cuyo «no» se verifica en tiempo polinomial (como comprobar que una fórmula es siempre verdadera). Se cree que NP ≠ coNP, pero no está demostrado.
- **PSPACE:** resolubles con memoria polinomial; incluye a NP y a juegos como las damas generalizadas.
- **Problemas indecidibles:** no tienen algoritmo que siempre termine (parada, equivalencia de programas); son un límite distinto y más fuerte que la dificultad de tiempo.
- **Clases probabilísticas (BPP):** algoritmos aleatorizados que aciertan con alta probabilidad; las pruebas de primalidad de Miller-Rabin son un ejemplo práctico.

## Errores frecuentes

- **Decir «NP significa no polinomial».** Falso: significa verificable en tiempo polinomial.
- **Afirmar que un problema es NP-completo sin demostrar la reducción.** La fama no es prueba.
- **Confundir Θ con O.** O es cota superior; Θ es ajustada.
- **Creer que un algoritmo exponencial práctico demuestra P = NP.** Los datos reales suelen ser pequeños o tener estructura.
- **Olvidar el tamaño de entrada.** Un algoritmo O(n²) es polinomial; uno O(2ⁿ) no.
- **Confundir reducción con «resolver B y luego adaptar».** La reducción debe ser polinomial y conservar exactamente la respuesta.

## Cómo comprobar lo aprendido

1. Demuestra que `2n² + 3n = Θ(n²)` encontrando `c₁`, `c₂` y `n₀`. Respuesta esperada: para n ≥ 1, `2n² ≤ 2n² + 3n ≤ 5n²`, así que `c₁=2`, `c₂=5`, `n₀=1`.
2. ¿Por qué el problema de decidir si un número es primo está en P y en NP? Respuesta esperada: existe un algoritmo polinomial (AKS) y también un certificado verificable (la factorización o una prueba de primalidad) aunque en la práctica se usen pruebas probabilísticas.
3. Describe un certificado polinomial para el problema de la mochila 0/1 y explica cómo verificar la respuesta «sí» en tiempo polinomial. Respuesta esperada: el subconjunto de objetos; se suman pesos y valores y se comprueba que no superen la capacidad y alcancen el valor pedido.
4. Si un problema A se reduce a B y B es P, ¿qué sabes de A? Respuesta esperada: A está en P, porque se resuelve transformando a B y ejecutando el algoritmo de B.
5. ¿Qué consecuencias tendría para la criptografía que P = NP? Respuesta esperada: los problemas base de RSA o Diffie-Hellman se resolverían en tiempo polinomial si estuvieran en NP y la reducción existiera; muchos esquemas actuales quedarían rotos. (Nota: no se sabe si esos problemas están en NP; es una intuición de por qué importa.)
6. Elige un problema NP-completo de la tabla y explica por qué una heurística puede ser aceptable aunque no garantice el óptimo. Respuesta esperada: porque en la práctica se busca una buena solución en tiempo razonable y no la óptima absoluta, si el contexto lo permite.

## Lo que esta ficha no resuelve

- No sustituye un curso formal de teoría de la complejidad ni enseña a construir reducciones completas.
- No cubre clases avanzadas, jerarquías, ni demostraciones de cotas inferiores para problemas concretos.
- No da una receta mágica para decidir si un problema nuevo es NP-completo; eso requiere práctica y lectura de pruebas.
- No evalúa el rendimiento empírico de solucionadores SAT ni de algoritmos de aproximación.

## Preguntas para seguir explorando

- ¿Por qué demostrar P ≠ NP es tan difícil si la intuición dice que debería ser cierto?
- ¿Qué diferencia hay entre una reducción polinomial y una reducción que tarda tiempo exponencial?
- Si un problema es NP-completo, ¿qué estrategia usarías para una instancia de tu trabajo?
- ¿Cómo se relaciona la verificación de pruebas de primalidad con la clase NP?
- ¿Por qué el problema de la parada no es un problema de NP?
