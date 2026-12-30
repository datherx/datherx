---
titulo: "Representación del conocimiento y razonamiento: cómo razonan las máquinas con símbolos"
slug: representacion-del-conocimiento-y-razonamiento
tipo: disciplina
disciplina: Informática
tema: Lógica, reglas, ontologías, redes bayesianas e inferencia
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-29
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
  - parte_de:informatica-mapa
fuentes:
  - Stanford Encyclopedia of Philosophy — «Logic and Artificial Intelligence» — https://plato.stanford.edu/entries/logic-ai/
  - Russell y Norvig — «Artificial Intelligence: A Modern Approach» (sitio del libro) — https://aima.cs.berkeley.edu/
  - MIT OpenCourseWare — «6.034 Artificial Intelligence» — https://ocw.mit.edu/courses/6-034-artificial-intelligence-fall-2010/
  - ACM, IEEE-CS y AAAI — «Computer Science Curricula 2023: Knowledge Areas» — https://csed.acm.org/knowledge-areas/
limites:
  - Es una introducción conceptual: no demuestra teoremas de completitud, solidez ni cálculo de modelos.
  - No enseña a programar un motor de inferencia ni a usar lenguajes como Prolog, SPARQL o OWL en detalle.
  - Las ontologías y los grafos de conocimiento reales requieren trabajo de dominio, curaduría y gobernanza que esta ficha no cubre.
  - Las redes bayesianas aquí se presentan solo como intuición; sus algoritmos exactos y aproximados son tema de cursos avanzados.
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
