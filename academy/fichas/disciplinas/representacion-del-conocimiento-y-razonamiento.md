---
titulo: "Representación del conocimiento y razonamiento: cómo razonan las máquinas con símbolos"
slug: representacion-del-conocimiento-y-razonamiento
tipo: disciplina
disciplina: Informática
tema: Lógica, reglas, ontologías, redes bayesianas e inferencia
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-30
resumen: Qué significa representar conocimiento de forma que una máquina pueda usarlo, qué son la lógica, las reglas, las ontologías y las redes bayesianas, y cómo se obtienen conclusiones nuevas con inferencia y sus límites.
prerrequisitos:
  - Haber leído Inteligencia artificial: fundamentos
  - Manejar ideas básicas de lógica proposicional (y, o, no, implica)
fundamentos:
  - Representar conocimiento es elegir una estructura que una máquina pueda consultar y manipular
  - La lógica permite deducir conclusiones que se siguen necesariamente de las premisas
  - Las reglas, ontologías y grafos de conocimiento organizan hechos y relaciones
  - Las redes bayesianas combinan relaciones de dependencia con probabilidades
  - Todo sistema de representación tiene supuestos, sesgos de modelado y límites de escala
relaciones:
  - prerrequisito:inteligencia-artificial-fundamentos
  - relacionado_con:bases-de-datos-relacionales
  - relacionado_con:modelos-formales-de-computo
  - relacionado_con:lenguajes-y-compilacion
  - relacionado_con:probabilidad
  - relacionado_con:agentes-y-busqueda-en-ia
  - relacionado_con:modelos-formales-de-computo
  - parte_de:informatica-mapa
fuentes:
  - Stanford Encyclopedia of Philosophy — «Logic and Artificial Intelligence» — https://plato.stanford.edu/entries/logic-ai/
  - Russell y Norvig — «Artificial Intelligence: A Modern Approach» (sitio del libro) — https://aima.cs.berkeley.edu/
  - MIT OpenCourseWare — «6.034 Artificial Intelligence» — https://ocw.mit.edu/courses/6-034-artificial-intelligence-fall-2010/
  - ACM, IEEE-CS y AAAI — «Computer Science Curricula 2023: Knowledge Areas» — https://csed.acm.org/knowledge-areas/
limites:
  - Es una introducción conceptual: no demuestra teoremas de completitud, solidez ni cálculo de modelos.
  - No enseña a programar un motor de inferencia completo ni a usar Prolog, SPARQL u OWL en profundidad; se muestran las ideas de resolución, encadenamiento e inferencia bayesiana.
  - Las ontologías y los grafos de conocimiento reales requieren trabajo de dominio, curaduría y gobernanza que esta ficha no cubre.
  - La inferencia bayesiana se explica con enumeración y eliminación de variables; el muestreo avanzado, las redes dinámicas y el aprendizaje de estructura quedan fuera.
---

## Qué significa representar conocimiento

Para actuar, una computadora necesita algo más que números: necesita una **representación** de lo que sabe. Un mapa, una tabla de horarios, una base de datos de clientes, una red de conceptos o un conjunto de reglas «si pasa esto, entonces aquello» son formas de representar conocimiento. La pregunta central es qué estructura se elige, qué se gana y qué se pierde.

La inteligencia artificial clásica distingue dos grandes enfoques. El **simbólico** escribe el conocimiento en estructuras explícitas —hechos, reglas, relaciones, probabilidades— y opera sobre ellas con reglas de inferencia. El **subsimbólico** aprende patrones a partir de datos, como las redes neuronales, sin que cada conocimiento esté escrito de forma legible. Ambos enfoques se complementan: un sistema moderno puede usar un grafo de conocimiento para recuperar hechos y un modelo estadístico para ordenar respuestas.

## Lógica: deducir a partir de lo que ya sabemos

La **lógica proposicional** trabaja con proposiciones que pueden ser verdaderas o falsas y conectores como negación (¬), conjunción (∧), disyunción (∨) e implicación (→). De «Llueve» y «Si llueve, la calle se moja» se deduce «La calle se moja». Esa conclusión es válida porque es imposible que las premisas sean verdaderas y la conclusión falsa.

La **lógica de predicados** añade objetos, propiedades y relaciones: «Todo estudiante tiene un número de cuenta», «Ana es estudiante», por tanto «Ana tiene un número de cuenta». Los cuantificadores (para todo, existe) permiten expresar generalizaciones. Con lógica se pueden escribir **reglas de producción** del tipo «si el sensor detecta humo y la alarma está armada, entonces activar aviso», que son la base de muchos sistemas expertos.

La ventaja de la lógica es la transparencia: cada paso se puede explicar. Su límite es la fragilidad: un hecho faltante, una excepción no prevista o una regla contradictoria pueden dejar al sistema sin respuesta o hacerlo deducir algo absurdo.

## Redes semánticas, marcos y ontologías

Una **red semántica** representa conceptos como nodos y relaciones etiquetadas como aristas: «colibrí —es_un→ ave», «ave —tiene→ plumas». Un **grafo de conocimiento** lleva esa idea a gran escala y añade entidades, tipos, fuentes y propiedades; es la estructura que usan muchos buscadores y asistentes para responder preguntas.

Una **ontología** es una especificación explícita de los conceptos de un dominio y de cómo se relacionan: qué es un «pedido», qué diferencia hay entre «cliente» y «usuario», qué relaciones son obligatorias. En la práctica se construyen con vocabularios formales o con esquemas de bases de datos y catálogos. Su riesgo principal es el **cuello de botella del conocimiento**: alguien tiene que acordar definiciones y mantenerlas actualizadas.

| Estructura | Qué guarda | Ejemplo | Punto débil |
|---|---|---|---|
| Lógica y reglas | Hechos y reglas generales | «Si no hay cupo, rechazar inscripción» | Excepciones y mantenimiento |
| Red semántica o grafo | Conceptos y relaciones | Taxonómica de especies, Wikidata | Ambigüedad y calidad de fuentes |
| Ontología | Conceptos y restricciones | Historia clínica, catálogo industrial | Costo de acuerdo y cambio |
| Red bayesiana | Dependencias con probabilidades | Diagnóstico con síntomas | Necesita probabilidades confiables |

## Razonamiento probabilístico: redes bayesianas

No todo el conocimiento es seguro. Un síntoma no determina una enfermedad, una señal débiles no garantiza un fallo. La **red bayesiana** es un grafo dirigido que representa variables y dependencias condicionales: cada nodo guarda una distribución de probabilidad dado el estado de sus padres. Al observar evidencia, se propaga la información y se actualizan las probabilidades.

Con el **teorema de Bayes** se combina lo que ya creíamos con la evidencia nueva. Si una prueba tiene pocos falsos positivos pero la condición es rara, un positivo puede seguir siendo poco probable; esa es la lección que conecta esta ficha con [Probabilidad](probabilidad.html) y con la lectura crítica de estadísticas.

## Resolución y unificación: deducción automática

Para que una máquina deduzca sin intervención humana, la lógica de predicados se transforma en una forma uniforme. El procedimiento tiene pasos mecánicos:

1. Eliminar implicaciones y bicondicionales usando equivalencias (`A → B` equivale a `¬A ∨ B`).
2. Llevar las negaciones hacia adentro con las leyes de De Morgan y eliminar dobles negaciones.
3. Estandarizar las variables para que cada cuantificador use un nombre distinto.
4. **Skolemizar:** sustituir cada variable existencial por una constante o función de Skolem que dependa de las universales que la preceden; así desaparecen los cuantificadores existenciales.
5. Eliminar los cuantificadores universales implícitos (todas las variables que quedan son universales).
6. Distribuir la disyunción sobre la conjunción para obtener una conjunción de **cláusulas**, donde cada cláusula es una disyunción de literales.

La **regla de resolución** dice que de dos cláusulas que contienen literales complementarios (`A ∨ L` y `B ∨ ¬L'`) se puede deducir `A ∨ B`, siempre que exista un **unificador** que haga `L` y `L'` idénticos. Un unificador es una sustitución de variables; el más general (MGU) es el que menos restringe. Por ejemplo, de `¬Perro(x) ∨ Animal(x)` y `Perro(Argos)` se unifica `x = Argos` y se concluye `Animal(Argos)`. Si la cláusula resultante es la cláusula vacía, se ha llegado a una contradicción.

**Resolución por refutación:** para demostrar que una base de conocimiento `KB` implica una fórmula `α`, se añade `¬α` a `KB` en forma clausal y se busca la cláusula vacía mediante resoluciones. El teorema de completitud de la resolución (Robinson, 1965) garantiza que si `KB ∧ ¬α` es insatisfacible, la refutación existe. El problema es que la búsqueda puede ser enorme y, por la indecidibilidad de la lógica de primer orden, el procedimiento es **semicomputable**: si la fórmula es consecuencia lógica, termina encontrando la refutación; si no lo es, puede no terminar. Por eso los motores prácticos usan estrategias de selección de cláusulas, orden y eliminación de tautologías.

## Encadenamiento hacia adelante y hacia atrás

Las **cláusulas de Horn** son cláusulas con a lo sumo un literal positivo. Una regla como `Padre(x, y) ∧ Padre(y, z) → Abuelo(x, z)` se escribe `¬Padre(x, y) ∨ ¬Padre(y, z) ∨ Abuelo(x, z)`, que tiene un solo literal positivo. Con cláusulas de Horn la inferencia es más tratable y aparecen dos estrategias:

- **Encadenamiento hacia adelante (*forward chaining*):** parte de los hechos conocidos y aplica reglas cuyo antecedente ya está satisfecho, añadiendo hechos nuevos hasta que no se pueden derivar más. Es dirigido por los datos y se usa en sistemas de reglas, monitoreo y agentes reactivos; su costo se relaciona linealmente con el tamaño de la base para cada pasada.
- **Encadenamiento hacia atrás (*backward chaining*):** parte de una consulta (meta) y busca reglas que puedan concluirla, reduciéndola a submetas. Es dirigido por objetivos y es la base de Prolog. Puede entrar en ciclos si las reglas son recursivas sin control; Prolog resuelve consultas con resolución SLD y orden de cláusulas, pero no es una lógica de primer orden completa en la práctica.

Ejemplo con hechos `Padre(Ana, Beto)`, `Padre(Beto, Carla)` y la regla anterior: hacia adelante se deriva `Abuelo(Ana, Carla)`; hacia atrás, la consulta `Abuelo(Ana, Carla)` busca un `y` que cumpla `Padre(Ana, y)` y `Padre(y, Carla)`. Ambos caminos llegan a la misma respuesta, pero uno parte de los datos y otro de la pregunta.

| Método | Dirección | Aplicación típica | Riesgo |
|---|---|---|---|
| Resolución | Refutación general | Demostradores de teoremas | Explosión combinatoria |
| Encadenamiento hacia adelante | Datos → conclusiones | Monitoreo, reglas de negocio | Derivar hechos irrelevantes |
| Encadenamiento hacia atrás | Objetivo → subobjetivos | Consultas, Prolog | Ciclos y orden de cláusulas |

## Inferencia en redes bayesianas

Una red bayesiana define una distribución conjunta factorizada: para variables `X₁, …, Xₙ`,

`P(X₁, …, Xₙ) = ∏ P(Xᵢ | Padres(Xᵢ))`.

Inferir es calcular la probabilidad posterior de variables de consulta dadas algunas evidencias. Dos métodos exactos básicos:

- **Enumeración por inferencia:** sumar sobre todas las variables ocultas el producto de las probabilidades condicionales. Es correcto, pero cuesta exponencial en el número de variables ocultas. Para una red pequeña con `Cavidad`, `Dolor` y `Sensor`, se calcula `P(Cavidad | Dolor, Sensor)` sumando los estados de las variables no observadas.
- **Eliminación de variables:** reorganizar las sumas para eliminar una variable a la vez, multiplicando solo los factores que la contienen. El costo depende del **ancho de árbol** de la red: una red muy conectada sigue siendo costosa. Es la base conceptual de algoritmos más avanzados y de bibliotecas probabilísticas.

Cuando la red es grande o muy conectada se usan métodos aproximados por muestreo: muestreo directo de la distribución, rechazo de muestras que no coinciden con la evidencia (ineficiente si la evidencia es rara), **ponderación por verosimilitud** (simular las variables ocultas y ponderar por la probabilidad de la evidencia) y **MCMC** (Gibbs sampling). A cambio de exactitud estadística ganan escalabilidad. Un ejemplo de uso real es el diagnóstico médico asistido: la red no «decide» por sí sola, estima probabilidades que una persona interpreta junto con más evidencia.

Con esto se cierra la parte de razonamiento simbólico y probabilístico; la búsqueda y la planificación se desarrollan en [Agentes y búsqueda en IA](agentes-y-busqueda-en-ia.html), y los límites de la deducción automática se conectan con [Modelos formales de cómputo](modelos-formales-de-computo.html).

## Dónde encaja con el resto de la carrera

Los hechos y las consultas de una base relacional se parecen a las relaciones de un grafo, y las reglas se parecen a las restricciones de integridad. La lógica y los autómatas comparten formalismo con [Modelos formales de cómputo](modelos-formales-de-computo.html), y los analizadores de lenguajes usan representaciones simbólicas de reglas sintácticas. El razonamiento sobre conocimiento también plantea preguntas éticas: si un sistema recomienda una decisión, ¿quién responde por sus premisas y por los datos que omitió?

## Lo que esta ficha no resuelve

- No es un curso de lógica matemática ni cubre demostraciones de completitud, indecidibilidad o teoría de modelos.
- No enseña a implementar un motor de inferencia ni a diseñar una ontología formal completa (OWL, RDF, SPARQL).
- No resuelve el problema del sentido común: la mayoría del conocimiento cotidiano no está escrito en ninguna base y es difícil de formalizar.
- No entra en métodos de aprendizaje de representaciones (embeddings, redes neuronales) ni en sus problemas de interpretabilidad.

## Preguntas para seguir explorando

- ¿Qué conocimiento de tu vida diaria se podría escribir como reglas y cuál se resiste a cualquier formalización?
- ¿Cuál es la diferencia entre una base de datos y un grafo de conocimiento?
- Si una red bayesiana dice que un paciente tiene 80 % de probabilidad de una enfermedad, ¿qué significa exactamente ese número?
- ¿Qué riesgo tiene un sistema experto construido con reglas que nadie revisó desde hace años?
