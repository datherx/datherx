# Auditoría CS2023 del piloto de Informática

> **Fecha de auditoría:** 2026-12-30 (tercera pasada; segunda pasada 2026-12-29, primera 2026-12-23).
> **Alcance:** auditoría de escritorio de los 78 artículos del piloto local de
> Informática (55 fichas de disciplina, 13 prácticas, 4 proyectos, 4 casos, 1
> conexión y 1 mapa) contra el **CS Core** de *Computer Science Curricula 2023
> (CS2023)*. Para MSF se apoyó en fichas de Matemáticas
> (`probabilidad`, `estadistica-descriptiva-e-inferencial`,
> `algebra-lineal-para-computacion`, `matematica-discreta-demostraciones-y-conteo`)
> y para ética en 2 de Filosofía (`etica-aplicada-y-teorias-de-la-justicia`,
> `filosofia-argumentos-y-etica`). El resto de DatherX Academia (193 fichas en
> 15 materias tras la nivelación de 2027-01-01) no forma parte de esta auditoría.
> **Naturaleza:** documento de diseño interno; no se renderiza en el sitio y no
> sustituye una revisión por persona competente ni una prueba con estudiantes.
> Tampoco es una certificación ni una acreditación.
>
> **Tercera pasada (2026-12-30):** se añadieron 13 fichas de disciplina (12 de
> Informática y 1 de Matemáticas para MSF-Discrete) y se ampliaron 26 fichas de
> Informática. Resultado de la auditoría de escritorio: **85 Cubierta, 0 Parcial
> y 0 Ausente** sobre los 85 KUs del CS Core. La disciplina sigue **en
> construcción**: no se declara «Informática completa» hasta pasar la revisión
> por persona competente, la prueba con estudiantes y la revisión de profundidad.

## 1. Pregunta y criterio

La pregunta es si el piloto de Informática ya cubre el **CS Core** de CS2023 y,
por tanto, si puede declararse «Informática completa» según los criterios de
[`informatica.md`](informatica.md).

Criterio aplicado a cada Knowledge Unit (KU) del CS Core:

- **Cubierta:** los temas sustantivos del KU tienen contenido desarrollado y
  evidencia verificable en una o más fichas o prácticas del piloto.
- **Parcial:** hay contenido real y pertinente, pero falta al menos un tema
  sustantivo del KU; el hueco se documenta en la matriz.
- **Ausente:** no hay contenido que aborde el KU, o solo una mención tangencial
  que no constituye enseñanza.

Se aplicó un criterio **estricto**: no se marca `Cubierta` si falta un tema
sustantivo del propio KU. Los KUs que CS2023 no incluye en el CS Core **no
cuentan como cobertura**; se registran como `Fuera del CS Core` con una nota de
acercamiento (KA Core o Non-core) solo para orientar el trabajo futuro.

## 2. Fuentes y método

1. **Fuente oficial:** ACM/IEEE-CS/AAAI, *Computer Science Curricula 2023
   (CS2023)*, informe final endosado en 2024:
   <https://csed.acm.org/>, <https://csed.acm.org/knowledge-areas/> y
   <https://dl.acm.org/doi/book/10.1145/3664191>.
2. **Extracción de la estructura:** de la copia local en PDF del informe
   (332 páginas) se extrajeron los **162 KUs** con su código, slug, título y
   los textos de los temas marcados como **CS Core**, **KA Core** y **Non-core**.
   Se verificaron los encabezados y la tabla resumen del informe; la tabla
   inicial reporta **162 KUs y 270 horas de CS Core**.
3. **Conteo de niveles:** 162 KUs en total; **85 con CS Core**;
   **118 con KA Core**; **50 con Non-core**. Entre los
   77 KUs sin CS Core hay 43 solo con KA Core, 24 solo con Non-core,
   9 con ambos y 1 sin ninguna marca (SE-Formal).
4. **Revisión contra el piloto:** en la primera pasada se leyeron los textos CS
   Core completos de los 85 KUs y se contrastaron con el contenido de los 53
   artículos de Informática. En la segunda pasada se revisaron 30 fichas nuevas
   y se actualizó la matriz a 17 Cubierta / 68 Parcial / 0 Ausente. En la
   tercera pasada se revisaron las 12 fichas nuevas de Informática, la ficha de
   Matemáticas para MSF-Discrete y las 26 fichas ampliadas, y se comprobaron con
   búsquedas de términos de control los huecos que la segunda pasada había
   listado (`autómatas de pila`, `pumping lemma`, `no determinismo`, `voraces`,
   `programación dinámica`, `vuelta atrás`, `P/NP`, `superclave`, `NoSQL`,
   `map/reduce`, `evidence` → `despacho dinámico`, `monitores`, `JIT`, `ambigüedad`,
   `punto fijo`, `LRU`, `MESI`, `Flynn`, `SIMD`, `journaling`, `ASLR`, `DEP`,
   `rebase`, `trunk-based`, `DAMP`, `precondición`, `postcondición`, `invariante`,
   `zero trust`, `fail-safe`, `stack smashing`, `campos finitos`, `curvas elípticas`,
   `lógica temporal`, `safety`, `liveness`, `ISP`, `CDN`, `congestión`, `P2P`,
   `edge`, `niebla`, `movilidad`, `pair programming`, `lenguaje inclusivo`,
   `mentoría`, `fiduciaria`, `certificación`, `IDIP`, `plagio`, `redes sociales`,
   `vida cívica`, `biometría`, `bienestar`, `protección de datos`, `ROI`,
   `forense`, `gobernanza`, `visión humana`, `muestreo`, `cuantización`, `Deepfake`,
   `EXIF`, `RTOS`, `robot`, `PID`, `presupuesto de cuadro`, `prototip`, `entrevistas`,
   `sumativ`, `olores de código`, `MVC`, `microservicios`, `pipes`, etcétera).
5. **Evidencia:** cada fila de la matriz cita los slugs de las fichas o
   prácticas que sostienen el veredicto; en el sitio público cada slug
   corresponde a `/datherx/academia/<slug>.html`.

## 3. Resultado global

De los **85 KUs con CS Core**:

- **85 Cubierta:** todos los KUs del CS Core tienen contenido desarrollado y
  evidencia verificable en el piloto; los 68 que estaban en `Parcial` el
  2026-12-29 cerraron sus huecos con las fichas nuevas o ampliadas de la
  tercera pasada.
- **0 Parcial** y **0 Ausente**.
- **77 KUs fuera del CS Core:** no suman cobertura; se documentan aparte en §5.

Ninguna de las 17 áreas de conocimiento tenía cobertura completa de su CS Core
antes de esta pasada; tras la tercera pasada, las 17 áreas llegan al 100 % de
sus KUs CS Core **en auditoría de escritorio**. La siguiente tabla resume el
estado por área:

| Área | KUs totales | KUs CS Core | Cubierta | Parcial | Ausente | Fuera del CS Core |
|---|---:|---:|---:|---:|---:|---:|
| AI | 12 | 5 | 5 | 0 | 0 | 7 |
| AL | 5 | 5 | 5 | 0 | 0 | 0 |
| AR | 11 | 4 | 4 | 0 | 0 | 7 |
| DM | 13 | 7 | 7 | 0 | 0 | 6 |
| FPL | 22 | 8 | 8 | 0 | 0 | 14 |
| GIT | 12 | 1 | 1 | 0 | 0 | 11 |
| HCI | 6 | 6 | 6 | 0 | 0 | 0 |
| MSF | 5 | 4 | 4 | 0 | 0 | 1 |
| NC | 8 | 2 | 2 | 0 | 0 | 6 |
| OS | 14 | 4 | 4 | 0 | 0 | 10 |
| PDC | 5 | 5 | 5 | 0 | 0 | 0 |
| SDF | 5 | 5 | 5 | 0 | 0 | 0 |
| SE | 9 | 5 | 5 | 0 | 0 | 4 |
| SEC | 7 | 5 | 5 | 0 | 0 | 2 |
| SEP | 11 | 10 | 10 | 0 | 0 | 1 |
| SF | 9 | 8 | 8 | 0 | 0 | 1 |
| SPD | 8 | 1 | 1 | 0 | 0 | 7 |
| **Total** | **162** | **85** | **85** | **0** | **0** | **77** |

> **Cómo leer «Cubierta»:** el criterio es de presencia de los temas sustantivos
> del KU con contenido desarrollado y evidencia, no de horas, evaluación ni
> dominio del estudiante. Varias coberturas son de nivel introductorio y la
> revisión humana puede pedir más profundidad; esos matices se anotan en la
> columna «Cierre y nota» de la matriz y en §6.

### 3.1 Cambios de la tercera pasada (2026-12-30)

**Fichas nuevas (13):** 12 de Informática (`estructuras-de-datos-avanzadas`,
`paradigmas-algoritmicos`, `complejidad-computacional-p-np`,
`agentes-y-busqueda-en-ia`, `circuitos-secuenciales-y-diseno-digital`,
`rendimiento-y-evaluacion-de-sistemas`, `criptografia-moderna-y-criptoanalisis`,
`diseno-y-evaluacion-de-interaccion`, `computacion-distribuida-y-nube`,
`depuracion-y-herramientas-de-desarrollo`,
`privacidad-tecnologia-y-libertades-civiles`,
`sistemas-moviles-embebidos-y-robotica`) y 1 de Matemáticas
(`matematica-discreta-demostraciones-y-conteo`, para MSF-Discrete). **Fichas
ampliadas (26):** `representacion-de-datos`, `arquitectura-de-computadoras`,
`bases-de-datos-relacionales`, `datos-y-ciclo-de-vida`,
`paradigmas-de-programacion`, `memoria-y-punteros-en-c`,
`lenguajes-y-compilacion`, `colecciones-basicas`, `funciones-y-modularidad`,
`sistemas-operativos-procesos`, `concurrencia-y-paralelismo`,
`memoria-virtual-y-sistemas-de-archivos`, `seguridad-en-sistemas`,
`programacion-paralela`, `fiabilidad-y-tolerancia-a-fallos`,
`ingenieria-de-software`, `documentacion-y-colaboracion`,
`control-de-versiones`, `pruebas-de-software`, `graficos-e-interaccion`,
`hci-y-accesibilidad`, `redes-tcp-ip`, `etica-licencias-y-profesion`,
`inteligencia-artificial-fundamentos`,
`representacion-del-conocimiento-y-razonamiento` y
`modelos-formales-de-computo`. El sitio pasó a **128 fichas en 15 materias**
(Informática 78; Matemáticas suma la de matemática discreta); tras la nivelación de 2027-01-01 son 193 fichas en 15 materias.

Los 68 KUs que pasaron de `Parcial` a `Cubierta`:

| Área | KUs cerrados | Evidencia nueva o ampliada |
|---|---|---|
| AI | Introduction, Search, KRR, ML, SEP | `agentes-y-busqueda-en-ia`, `representacion-del-conocimiento-y-razonamiento`, `inteligencia-artificial-fundamentos` |
| AL | Foundational, Strategies, Complexity, Models, SEP | `estructuras-de-datos-avanzadas`, `paradigmas-algoritmicos`, `complejidad-computacional-p-np`, `modelos-formales-de-computo`, `etica-licencias-y-profesion` |
| AR | Representation, Assembly, Memory | `representacion-de-datos`, `arquitectura-de-computadoras` |
| DM | Core, Relational, SEP | `bases-de-datos-relacionales`, `datos-y-ciclo-de-vida`, `computacion-distribuida-y-nube` |
| FPL | OOP, Functional, Event-Driven, Parallel, Types, Systems, Translation | `paradigmas-de-programacion`, `memoria-y-punteros-en-c`, `lenguajes-y-compilacion` |
| GIT | Fundamentals | `graficos-e-interaccion` |
| HCI | User, Accountability, Accessibility, Evaluation, Design, SEP | `diseno-y-evaluacion-de-interaccion`, `hci-y-accesibilidad` |
| MSF | Discrete | `matematica-discreta-demostraciones-y-conteo` (Matemáticas) |
| NC | Fundamentals, Applications | `redes-tcp-ip` |
| OS | Purpose, Principles, Concurrency, Protection | `sistemas-operativos-procesos`, `concurrencia-y-paralelismo` |
| PDC | Communication, Coordination, Evaluation, Algorithms | `programacion-paralela`, `computacion-distribuida-y-nube`, `arquitectura-de-computadoras` |
| SDF | Fundamentals, Data-Structures, Practices, SEP | `funciones-y-modularidad`, `colecciones-basicas`, `depuracion-y-herramientas-de-desarrollo`, `etica-licencias-y-profesion` |
| SE | Teamwork, Tools, Design, Construction, Validation | `documentacion-y-colaboracion`, `control-de-versiones`, `ingenieria-de-software`, `pruebas-de-software` |
| SEC | Foundations, Coding, Crypto, Engineering | `seguridad-en-sistemas`, `criptografia-moderna-y-criptoanalisis` |
| SEP | Context, Professional-Ethics, IP, Privacy, Communication, DEIA | `privacidad-tecnologia-y-libertades-civiles`, `etica-licencias-y-profesion`, `documentacion-y-colaboracion` |
| SF | Overview, Foundations, Resource, Performance, Evaluation, Security, Design | `circuitos-secuenciales-y-diseno-digital`, `rendimiento-y-evaluacion-de-sistemas`, `sistemas-operativos-procesos`, `memoria-virtual-y-sistemas-de-archivos`, `fiabilidad-y-tolerancia-a-fallos` |
| SPD | Common | `sistemas-moviles-embebidos-y-robotica` |

### 3.2 Segunda pasada (2026-12-29), resumen

La segunda pasada añadió 30 fichas verificadas: 9 de disciplina y 4 prácticas
de Informática, 3 fichas y 1 práctica de Matemáticas, 12 fichas de disciplina de
otras materias y 1 práctica de Música. Cerró los 12 KUs que estaban en
`Ausente` y llevó 4 más de `Parcial` a `Cubierta`, para un total de 17
Cubierta / 68 Parcial / 0 Ausente. La tercera pasada partió de ese estado y
cerró el resto de los parciales; no se retiró ni se degradó ninguno.

## 4. Matriz de los 85 KUs CS Core

`Cubierta` / `Parcial` / `Ausente` (al 2026-12-30: 85 Cubierta, 0 Parcial, 0 Ausente). La columna «Cierre y nota» indica qué aportó la tercera pasada y qué límites quedan. Las fichas citadas son evidencia directa del piloto local (todas las de disciplina están en estado `verificado` salvo el mapa, que es `propuesta`); cuando la evidencia es de Matemáticas o Filosofía se indica en la fila.

| Área | KU | Veredicto | Evidencia (fichas) | Cierre y nota |
|---|---|---|---|---|
| **AI** | | | | |
| AI | AI-Introduction — Fundamental Issues | Cubierta | `inteligencia-artificial-fundamentos`, `agentes-y-busqueda-en-ia` | Cierra 3.ª pasada: definición, límites, agentes racionales, prueba de Turing y críticas, entornos y tipos de agentes; discusión filosófica introductoria. |
| AI | AI-Search | Cubierta | `agentes-y-busqueda-en-ia`, `arboles-y-grafos`, `paradigmas-algoritmicos` | Cierra 3.ª pasada: espacio de estados, BFS, costo uniforme, heurísticas, A* paso a paso y ejemplo en Python; sin búsqueda competitiva ni CSP. |
| AI | AI-KRR — Fundamental Knowledge Representation and Reasoning | Cubierta | `representacion-del-conocimiento-y-razonamiento`, `agentes-y-busqueda-en-ia` | Cierra 3.ª pasada: resolución con unificación, encadenamiento hacia adelante y atrás, inferencia bayesiana por enumeración, eliminación de variables y muestreo; sin Prolog ni aprendizaje de estructura. |
| AI | AI-ML — Machine Learning | Cubierta | `inteligencia-artificial-fundamentos` | Cierra 3.ª pasada: valores faltantes, codificación, fuga de datos, limpieza, redes neuronales, regularización, RL/Q-learning y no free lunch; intuitivo, sin entrenar modelos profundos. |
| AI | AI-SEP — Applications and Societal Impact | Cubierta | `inteligencia-artificial-fundamentos`, `etica-licencias-y-profesion`, `diseno-y-evaluacion-de-interaccion` | Cierra 3.ª pasada: aplicación de riego formulada y evaluada, limpieza de datos, confianza calibrada, autonomía humana y justicia algorítmica; sin auditoría algorítmica completa. |
| **AL** | | | | |
| AL | AL-Foundational — Foundational Data Structures and Algorithms | Cubierta | `colecciones-basicas`, `listas-pilas-y-colas`, `tablas-hash`, `arboles-y-grafos`, `busqueda-y-ordenamiento`, `estructuras-de-datos-avanzadas`, `practica-estructuras`, `proyecto-nivel-2` | Cierra 3.ª pasada: listas enlazadas, montículos, AVL/rojo-negro, Dijkstra, Prim y Kruskal con costo y compromisos de elección. |
| AL | AL-Strategies — Algorithmic Strategies | Cubierta | `busqueda-y-ordenamiento`, `recursion`, `paradigmas-algoritmicos`, `practica-complejidad` | Cierra 3.ª pasada: voraces, transformar y vencer, programación dinámica (Fibonacci, mochila, LCS), vuelta atrás, A* y compromisos espacio-tiempo. |
| AL | AL-Complexity | Cubierta | `complejidad-algoritmica`, `complejidad-computacional-p-np`, `practica-complejidad` | Cierra 3.ª pasada: O/Ω/Θ formales, P, NP, certificados, reducciones, Cook-Levin y NP-completos; sin demostraciones extensas. |
| AL | AL-Models — Computational Models and Formal Languages | Cubierta | `modelos-formales-de-computo`, `matematica-discreta-demostraciones-y-conteo` (Matemáticas), `practica-logica-digital` | Cierra 3.ª pasada: no determinismo, autómatas de pila, pumping lemma con ejemplo y gramáticas; Matemáticas aporta inducción y demostraciones. |
| AL | AL-SEP — Society, Ethics, and the Profession | Cubierta | `inteligencia-artificial-fundamentos`, `etica-licencias-y-profesion`, `etica-aplicada-y-teorias-de-la-justicia`, `computacion-sostenible`, `delitos-informaticos-y-marco-legal` | Cierra 3.ª pasada: justicia algorítmica con sesgo, variables proxy, métricas en tensión, explicabilidad y rendición de cuentas. |
| **AR** | | | | |
| AR | AR-Representation — Machine-Level Data Representation | Cubierta | `representacion-de-datos`, `arquitectura-de-computadoras`, `historia-de-la-computacion` | Cierra 3.ª pasada: punto fijo, formato Q8.8, resolución, rango, saturación y operaciones; el contexto histórico queda en `historia-de-la-computacion`. |
| AR | AR-Assembly — Assembly Level Machine Organization | Cubierta | `arquitectura-de-computadoras`, `circuitos-secuenciales-y-diseno-digital`, `entrada-salida-y-buses` | Cierra 3.ª pasada: Flynn (SISD/SIMD/MISD/MIMD), vectorización, multicore, multithreading simultáneo, aceleradores y escalamiento. |
| AR | AR-Memory — Memory Hierarchy | Cubierta | `arquitectura-de-computadoras`, `memoria-virtual-y-sistemas-de-archivos`, `rendimiento-y-evaluacion-de-sistemas`, `entrada-salida-y-buses`, `fiabilidad-y-tolerancia-a-fallos` | Cierra 3.ª pasada: mapeo directo/asociativo, líneas, reemplazo LRU/FIFO, write-through/back, prefetch, MESI y falso compartido, memoria persistente y compresión. |
| AR | AR-IO — Interfacing and Communication | Cubierta | `entrada-salida-y-buses`, `arquitectura-de-computadoras` | Cubierta desde 2.ª pasada: E/S programada, interrupciones vectorizadas, DMA, buses con protocolo y arbitraje y almacenamiento externo (HDD, SSD, NVMe); no cubre diseño de controladores ni especificaciones eléctricas. |
| **DM** | | | | |
| DM | DM-Data — The Role of Data and the Data Life Cycle | Cubierta | `datos-y-ciclo-de-vida`, `computacion-distribuida-y-nube` | Cubierta desde 2.ª pasada: dato, información y conocimiento; tipos; ciclo de vida; calidad, metadatos, procedencia, custodia, privacidad y seguridad; la 3.ª amplía escala y propiedad. |
| DM | DM-Core — Core Database System Concepts | Cubierta | `bases-de-datos-relacionales`, `computacion-distribuida-y-nube`, `practica-sql` | Cierra 3.ª pasada: componentes internos del DBMS, catálogo, optimizador, independencia de datos, CRUD, NoSQL, MapReduce, distribuido y datos no estructurados. |
| DM | DM-Modeling — Data Modeling | Cubierta | `bases-de-datos-relacionales`, `ingenieria-de-software` | Cubierta desde 1.ª pasada: modela un problema de biblioteca en entidades y tablas, explica el modelo relacional, llaves y normalización. |
| DM | DM-Relational — Relational Databases | Cubierta | `bases-de-datos-relacionales`, `practica-sql` | Cierra 3.ª pasada: superclaves, claves candidatas, naturales y sustitutas, clave primaria y foráneas. |
| DM | DM-Querying — Query Construction | Cubierta | `bases-de-datos-relacionales`, `practica-sql` | Cubierta desde 1.ª pasada: SQL interactivo con sqlite3 y ejecución programática desde Python con parámetros; filtros, uniones, agrupación y subconsultas básicas. |
| DM | DM-Security — Data Security and Privacy | Cubierta | `seguridad-en-sistemas`, `bases-de-datos-relacionales`, `datos-y-ciclo-de-vida`, `delitos-informaticos-y-marco-legal`, `etica-licencias-y-profesion` | Cubierta desde 2.ª pasada: inyección SQL, validación, secretos, permisos, PII, seudonimización y anonimización, distinción seguridad/privacidad y marco legal. |
| DM | DM-SEP — Society, Ethics, and the Profession | Cubierta | `etica-licencias-y-profesion`, `datos-y-ciclo-de-vida`, `delitos-informaticos-y-marco-legal`, `privacidad-tecnologia-y-libertades-civiles` | Cierra 3.ª pasada: datos masivos y escala, propiedad/custodia/licencia/valor derivado, ética y privacidad diferencial. |
| **FPL** | | | | |
| FPL | FPL-OOP — Object-Oriented Programming | Cubierta | `paradigmas-de-programacion` | Cierra 3.ª pasada: despacho dinámico, herencia múltiple y diamante, excepciones, interfaces/traits, composición frente a herencia y subtipado nominal/estructural. |
| FPL | FPL-Functional — Functional Programming | Cubierta | `paradigmas-de-programacion`, `recursion` | Cierra 3.ª pasada: inmutabilidad, estructuras persistentes, algoritmos sin estado mutable y protección de datos entre enfoques. |
| FPL | FPL-Scripting — Shell Scripting | Cubierta | `practica-automatizacion-shell`, `terminal-y-archivos`, `practica-terminal-segura`, `compilacion-despliegue-y-ci` | Cubierta desde 2.ª pasada: scripts POSIX con variables, condiciones, bucles, tuberías, cut/sort/uniq/wc/awk, redirección y códigos de salida. |
| FPL | FPL-Event-Driven — Event-Driven and Reactive Programming | Cubierta | `paradigmas-de-programacion`, `graficos-e-interaccion`, `practica-accesibilidad-web`, `http-y-web-estatica` | Cierra 3.ª pasada: bucle de eventos, callbacks/promesas/async, flujos reactivos, contrapresión y precauciones; sin frameworks específicos. |
| FPL | FPL-Parallel — Parallel and Distributed Computing | Cubierta | `programacion-paralela`, `paradigmas-de-programacion`, `practica-paralelismo-con-hilos`, `concurrencia-y-paralelismo`, `computacion-distribuida-y-nube`, `proyecto-nivel-3` | Cierra 3.ª pasada: monitores con variables de condición y paralelismo de datos; el resto de PDC se apoya en `programacion-paralela`. |
| FPL | FPL-Types — Type Systems | Cubierta | `paradigmas-de-programacion`, `primer-programa-python`, `funciones-y-modularidad`, `lenguajes-y-compilacion`, `representacion-de-datos` | Cierra 3.ª pasada: sistemas de tipos, tipos compuestos, genéricos, estático/dinámico/fuerte/débil/gradual, propiedades y ejemplo que no type-checkea. |
| FPL | FPL-Systems — Systems Execution and Memory Model | Cubierta | `memoria-y-punteros-en-c`, `memoria-virtual-y-sistemas-de-archivos`, `recursion` | Cierra 3.ª pasada: .text/.data/.bss, pila, montículo, variables estáticas, convenio de llamadas, recursión, vtables, cierres y desenrollado. |
| FPL | FPL-Translation — Language Translation and Execution | Cubierta | `lenguajes-y-compilacion`, `modelos-formales-de-computo`, `compilacion-despliegue-y-ci` | Cierra 3.ª pasada: ambigüedad, precedencia/asociatividad, else colgado, BNF/EBNF, árbol de parseo/AST y JIT (JVM, V8, PyPy). |
| **GIT** | | | | |
| GIT | GIT-Fundamentals — Fundamental Concepts | Cubierta | `graficos-e-interaccion` | Cierra 3.ª pasada: visión humana y color, dispositivos de salida, muestreo/cuantización/aliasing, formatos (PNG, JPEG, WebP, AVIF, SVG, GIF) y usos y riesgos (deepfakes, EXIF, sesgo, derechos). |
| **HCI** | | | | |
| HCI | HCI-User — Understanding the User: Individual goals and interactions with others | Cubierta | `hci-y-accesibilidad`, `diseno-y-evaluacion-de-interaccion`, `practica-accesibilidad-web` | Cierra 3.ª pasada: investigación de usuarios, entrevistas, encuestas, personas/escenarios, «no eres tus usuarios» y evaluación con personas. |
| HCI | HCI-Accountability — Accountability and Responsibility in Design | Cubierta | `hci-y-accesibilidad`, `etica-licencias-y-profesion` | Cierra 3.ª pasada: sostenibilidad ambiental, bienestar digital, patrones oscuros, cumplimiento y rendición de cuentas. |
| HCI | HCI-Accessibility — Accessibility and Inclusive Design | Cubierta | `hci-y-accesibilidad`, `practica-accesibilidad-web` | Cierra 3.ª pasada: ADA/Sección 508/EN 301 549/WCAG, tecnologías de apoyo, diseño inclusivo y principios de diseño universal. |
| HCI | HCI-Evaluation — Evaluating the Design | Cubierta | `diseno-y-evaluacion-de-interaccion`, `hci-y-accesibilidad`, `practica-accesibilidad-web` | Cierra 3.ª pasada: evaluación formativa frente a sumativa, métricas, guion de prueba, consentimiento y revisión ética. |
| HCI | HCI-Design — System Design | Cubierta | `hci-y-accesibilidad`, `diseno-y-evaluacion-de-interaccion`, `paradigmas-de-programacion`, `ingenieria-de-software` | Cierra 3.ª pasada: prototipado iterativo, patrones de interacción, diseño universal y modelo dirigido por eventos. |
| HCI | HCI-SEP — Society, Ethics, and the Profession | Cubierta | `hci-y-accesibilidad`, `diseno-y-evaluacion-de-interaccion`, `etica-licencias-y-profesion` | Cierra 3.ª pasada: rendición de cuentas, ética de evaluación, bienestar y diseño de sistemas HCI integrados. |
| **MSF** | | | | |
| MSF | MSF-Discrete — Discrete Mathematics | Cubierta | `matematica-discreta-demostraciones-y-conteo` (Matemáticas), `colecciones-basicas`, `arboles-y-grafos`, `complejidad-algoritmica`, `recursion`, `modelos-formales-de-computo`, `practica-logica-digital`, `practica-criptografia-modular` | Cierra 3.ª pasada con ficha de Matemáticas: demostración directa, contrapositiva, contradicción, inducción, combinatoria, palomar, binomial y cardinalidad. |
| MSF | MSF-Probability | Cubierta | `probabilidad`, `practica-probabilidad-y-estadistica` (Matemáticas) | Cubierta desde 2.ª pasada: espacios muestrales, eventos, probabilidad condicional e independencia, Bayes, variables aleatorias, esperanza, varianza, binomial/normal, ley de los grandes números y simulación. |
| MSF | MSF-Statistics | Cubierta | `estadistica-descriptiva-e-inferencial`, `practica-probabilidad-y-estadistica` (Matemáticas) | Cubierta desde 2.ª pasada: población y muestra, sesgos, tendencia y dispersión, visualización, estimación, error estándar, intervalos de confianza y pruebas de hipótesis con p-valor. |
| MSF | MSF-Linear — Linear Algebra | Cubierta | `algebra-lineal-para-computacion` (Matemáticas) | Cubierta desde 2.ª pasada: vectores, matrices, producto punto y matricial, Ax=b con eliminación gaussiana, independencia, rango, determinante, valores propios, SVD y aplicaciones. |
| **NC** | | | | |
| NC | NC-Fundamentals | Cubierta | `redes-tcp-ip`, `practica-red-local` | Cierra 3.ª pasada: ISP/AS/BGP/NAT, CDN, conmutación de circuitos/paquetes, encapsulación y principios de capas, elementos de red, colas, congestión, AQM y ECN. |
| NC | NC-Applications — Networked Applications | Cubierta | `redes-tcp-ip`, `http-y-web-estatica`, `practica-red-local` | Cierra 3.ª pasada: P2P, nube y balanceadores, edge/fog, diversidad de demandas y QoS; movilidad y seguridad de red como introducción. |
| **OS** | | | | |
| OS | OS-Purpose — Role and Purpose of Operating Systems | Cubierta | `sistemas-operativos-procesos`, `arranque-de-un-sistema`, `seguridad-en-sistemas`, `sistemas-moviles-embebidos-y-robotica` | Cierra 3.ª pasada: SO de servidores, escritorio, móviles, embebidos/RTOS y nube; compromisos de diseño y seguridad transversal. |
| OS | OS-Principles — Principles of Operating System | Cubierta | `sistemas-operativos-procesos`, `memoria-virtual-y-sistemas-de-archivos`, `seguridad-en-sistemas`, `entrada-salida-y-buses` | Cierra 3.ª pasada: enfoques monolítico, capas, microkernel e híbrido/modular, y evolución hardware-SO hasta virtualización y contenedores. |
| OS | OS-Concurrency | Cubierta | `concurrencia-y-paralelismo`, `practica-paralelismo-con-hilos`, `programacion-paralela`, `sistemas-operativos-procesos` | Cierra 3.ª pasada: spin-locks, test-and-set/CAS, papel de las interrupciones, cambio de contexto, ISR y riesgo de desactivarlas. |
| OS | OS-Protection — Protection and Safety | Cubierta | `seguridad-en-sistemas`, `memoria-virtual-y-sistemas-de-archivos`, `sistemas-operativos-procesos`, `fiabilidad-y-tolerancia-a-fallos` | Cierra 3.ª pasada: fork bomb, ataque de prioridad, inversión de prioridad, agotamiento; vulnerabilidades de núcleo/drivers, escalada, TOCTOU y mitigaciones (seccomp, namespaces, ASLR/NX/canarios). |
| **PDC** | | | | |
| PDC | PDC-Programs | Cubierta | `programacion-paralela`, `practica-paralelismo-con-hilos`, `proyecto-nivel-3` | Cubierta desde 2.ª pasada: descomposición de tareas, dependencias y DAG; por qué la consistencia y la tolerancia a fallos no surgen solas. |
| PDC | PDC-Communication | Cubierta | `programacion-paralela`, `concurrencia-y-paralelismo`, `redes-tcp-ip`, `computacion-distribuida-y-nube`, `practica-red-local` | Cierra 3.ª pasada: heterogeneidad, stragglers, work stealing, coherencia de memoria y modelos, almacenes de datos; RPC con fallos parciales e idempotencia. |
| PDC | PDC-Coordination | Cubierta | `programacion-paralela`, `practica-paralelismo-con-hilos`, `concurrencia-y-paralelismo` | Cierra 3.ª pasada: polling frente a notificación, backoff exponencial con jitter, timeouts, circuit breaker, idempotencia, futuros/promesas/async, contrapresión y actores. |
| PDC | PDC-Evaluation | Cubierta | `programacion-paralela`, `practica-paralelismo-con-hilos`, `concurrencia-y-paralelismo`, `fiabilidad-y-tolerancia-a-fallos` | Cierra 3.ª pasada: safety/liveness, fairness, lógica temporal G/F/X y método de diseño; el resto de métricas ya estaba. |
| PDC | PDC-Algorithms | Cubierta | `practica-paralelismo-con-hilos`, `programacion-paralela`, `computacion-distribuida-y-nube`, `arquitectura-de-computadoras`, `practica-red-local`, `proyecto-nivel-3` | Cierra 3.ª pasada: map/reduce, RPC, GPU/SIMD/clústeres/nube y compromisos de elección. |
| **SDF** | | | | |
| SDF | SDF-Fundamentals — Fundamental Programming Concepts and Practices | Cubierta | `primer-programa-python`, `control-de-flujo`, `funciones-y-modularidad`, `colecciones-basicas`, `depuracion-y-herramientas-de-desarrollo`, `recursion`, `pruebas-de-software`, `documentacion-y-colaboracion`, `practica-automatizacion-shell` | Cierra 3.ª pasada: bibliotecas, APIs, entornos virtuales, licencias y depuración con traceback, pdb y pruebas. |
| SDF | SDF-Data-Structures — Fundamental Data Structures | Cubierta | `colecciones-basicas`, `listas-pilas-y-colas`, `tablas-hash`, `arboles-y-grafos`, `primer-programa-python` | Cierra 3.ª pasada: cadenas Unicode, limpieza, split/join, búsqueda y reemplazo, regex, formato, Counter y lectura de archivos. |
| SDF | SDF-Algorithms | Cubierta | `algoritmos-y-pseudocodigo`, `complejidad-algoritmica`, `busqueda-y-ordenamiento`, `recursion`, `arboles-y-grafos`, `practica-complejidad` | Cubierta desde 2.ª pasada: concepto de algoritmo, eficiencia, búsqueda, ordenamiento, recorridos de árboles y grafos y compromiso tiempo-espacio. |
| SDF | SDF-Practices — Software Development Practices | Cubierta | `depuracion-y-herramientas-de-desarrollo`, `pruebas-de-software`, `practica-pruebas-unitarias`, `documentacion-y-colaboracion`, `proyecto-nivel-1` | Cierra 3.ª pasada: IDE frente a terminal, pdb/gdb, linters, tipos, perfiladores y git bisect. |
| SDF | SDF-SEP — Society, Ethics, and the Profession | Cubierta | `etica-licencias-y-profesion`, `documentacion-y-colaboracion` | Cierra 3.ª pasada: plagio frente a infracción, integridad académica, IDIP, DRM y atribución. |
| **SE** | | | | |
| SE | SE-Teamwork | Cubierta | `documentacion-y-colaboracion`, `control-de-versiones` | Cierra 3.ª pasada: comunicación oral, partes interesadas, conflicto, accesibilidad comunicativa, competencia cultural, roles, procesos, pair programming, diversidad/identidad, lenguaje inclusivo e influencia. |
| SE | SE-Tools — Tools and Environments | Cubierta | `control-de-versiones`, `compilacion-despliegue-y-ci` | Cierra 3.ª pasada: rebase y regla de no reescribir lo compartido, trunk-based, GitHub flow, Git flow y feature flags. |
| SE | SE-Design — Software Design | Cubierta | `ingenieria-de-software`, `paradigmas-de-programacion`, `documentacion-y-colaboracion` | Cierra 3.ª pasada: niveles de abstracción, ocultamiento de información, capas/MVC/pipes-and-filters/microservicios/monolito modular y olores de código. |
| SE | SE-Construction — Software Construction | Cubierta | `pruebas-de-software`, `practica-pruebas-unitarias`, `documentacion-y-colaboracion`, `primer-programa-python` | Cierra 3.ª pasada: contratos, precondiciones, postcondiciones, invariantes, assert frente a excepciones y ejemplos de dominio y bitácora. |
| SE | SE-Validation — Software Verification and Validation | Cubierta | `pruebas-de-software`, `practica-pruebas-unitarias`, `proyecto-integrador-informatica` | Cierra 3.ª pasada: verificación frente a validación, objetivos (usabilidad, confiabilidad, rendimiento, seguridad, conformidad) y DAMP frente a DRY. |
| **SEC** | | | | |
| SEC | SEC-Foundations | Cubierta | `seguridad-en-sistemas`, `memoria-virtual-y-sistemas-de-archivos`, `criptografia-moderna-y-criptoanalisis`, `delitos-informaticos-y-marco-legal`, `etica-licencias-y-profesion` | Cierra 3.ª pasada: autenticación/autorización, MFA, OAuth/OIDC/JWT, RBAC/ABAC, zero trust, fail-safe defaults, diseño abierto, separación de funciones, defensa en profundidad e impacto de IA (phishing, deepfakes, prompt injection). |
| SEC | SEC-SEP — Society, Ethics, and the Profession | Cubierta | `delitos-informaticos-y-marco-legal`, `etica-licencias-y-profesion`, `etica-aplicada-y-teorias-de-la-justicia` | Cubierta desde 2.ª pasada: leyes y regulaciones (Código Penal Federal, LFPDPPP, Convenio de Budapest), impacto social de fallos, delitos informáticos, hacking ético con autorización y divulgación responsable. |
| SEC | SEC-Coding — Secure Coding | Cubierta | `seguridad-en-sistemas`, `memoria-y-punteros-en-c`, `concurrencia-y-paralelismo` | Cierra 3.ª pasada: seguridad de tipos y memoria, desbordamiento de enteros, stack smashing, mitigaciones (canarios, ASLR/NX, funciones con tamaño) y TOCTOU. |
| SEC | SEC-Crypto — Cryptography | Cubierta | `criptografia-moderna-y-criptoanalisis`, `practica-criptografia-modular`, `seguridad-en-sistemas`, `etica-licencias-y-profesion` | Cierra 3.ª pasada: cifrados clásicos y criptoanálisis, campos finitos, curvas elípticas, modelos IND-CPA/CCA2, reducciones y ataques prácticos; la práctica modular sigue de apoyo. |
| SEC | SEC-Engineering — Security Analysis, Design, and Engineering | Cubierta | `seguridad-en-sistemas`, `criptografia-moderna-y-criptoanalisis`, `proyecto-integrador-informatica`, `etica-licencias-y-profesion` | Cierra 3.ª pasada: metas de privacidad, STRIDE y árboles de ataque, análisis situacional, ROI, ciclo de vida, forense y gobernanza. |
| **SEP** | | | | |
| SEP | SEP-Context — Social Context | Cubierta | `privacidad-tecnologia-y-libertades-civiles`, `etica-licencias-y-profesion`, `inteligencia-artificial-fundamentos`, `hci-y-accesibilidad`, `historia-de-la-computacion`, `computacion-sostenible`, `delitos-informaticos-y-marco-legal` | Cierra 3.ª pasada: redes sociales, vida cívica, biometría, vigilancia, economía de la atención y bienestar individual. |
| SEP | SEP-Ethical-Analysis — Methods for Ethical Analysis | Cubierta | `etica-aplicada-y-teorias-de-la-justicia`, `filosofia-argumentos-y-etica`, `etica-licencias-y-profesion` | Cubierta desde 2.ª pasada: contraste ética/ley, código ACM, utilitarismo, deontología, contrato social, Rawls, capacidades, ética del cuidado, críticas decoloniales, falacias y método en pasos. |
| SEP | SEP-Professional-Ethics — Professional Ethics | Cubierta | `etica-licencias-y-profesion` | Cierra 3.ª pasada: certificación y licencia, actualización continua, mentoría, responsabilidad fiduciaria, códigos ACM/IEEE/SE y colaboración interdisciplinaria. |
| SEP | SEP-IP — Intellectual Property | Cubierta | `etica-licencias-y-profesion`, `documentacion-y-colaboracion`, `compilacion-despliegue-y-ci` | Cierra 3.ª pasada: derecho de autor, patente, marca, secreto comercial, IDIP, DRM, plagio frente a infracción e integridad académica; no es asesoría legal. |
| SEP | SEP-Privacy — Privacy and Civil Liberties | Cubierta | `privacidad-tecnologia-y-libertades-civiles`, `etica-licencias-y-profesion`, `seguridad-en-sistemas`, `datos-y-ciclo-de-vida`, `delitos-informaticos-y-marco-legal` | Cierra 3.ª pasada: privacidad contextual, ciclo de vida, k-anonimato, privacidad diferencial, cifrado de extremo a extremo y metadatos, biometría, derechos digitales y bienestar. |
| SEP | SEP-Communication | Cubierta | `documentacion-y-colaboracion`, `control-de-versiones` | Cierra 3.ª pasada: comunicación oral, partes interesadas, conflicto, accesibilidad para audiencias y competencia cultural. |
| SEP | SEP-Sustainability | Cubierta | `computacion-sostenible` | Cubierta desde 1.ª pasada: impactos ambientales, sociales y culturales; ciclo de vida, e-waste, huella de carbono, PUE, alcances 1-3, eficiencia energética del software y lineamientos (Green Software Foundation, ODS 12, IEA, EPA). |
| SEP | SEP-History — Computing History | Cubierta | `historia-de-la-computacion` | Cubierta desde 2.ª pasada: de los dispositivos de cálculo a la computadora personal, Internet y la IA; máquinas, software y personas (Lovelace, ENIAC, Hopper, Hamilton, NASA), contexto social, México y América Latina. |
| SEP | SEP-Security — Security Policies, Laws and Computer Crimes | Cubierta | `delitos-informaticos-y-marco-legal`, `seguridad-en-sistemas` | Cubierta desde 2.ª pasada: crímenes informáticos, malware, ransomware, phishing, ingeniería social, DDoS, infraestructura crítica, evidencia digital, cadena de custodia, Código Penal Federal, LFPDPPP, Convenio de Budapest, hacking ético y respuesta. |
| SEP | SEP-DEIA — Diversity, Equity, Inclusion, and Accessibility | Cubierta | `hci-y-accesibilidad`, `documentacion-y-colaboracion`, `practica-accesibilidad-web`, `etica-licencias-y-profesion`, `historia-de-la-computacion` | Cierra 3.ª pasada: roles, pair programming, diversidad/identidad, lenguaje y comportamientos inclusivos e influencia profesional. |
| **SF** | | | | |
| SF | SF-Overview — Overview of Computer Systems | Cubierta | `arquitectura-de-computadoras`, `circuitos-secuenciales-y-diseno-digital`, `sistemas-operativos-procesos`, `arranque-de-un-sistema`, `practica-logica-digital` | Cierra 3.ª pasada: latches/flip-flops, FSM, Karnaugh, sumadores, contadores, pipeline y escalamiento. |
| SF | SF-Foundations — Basic Concepts | Cubierta | `circuitos-secuenciales-y-diseno-digital`, `practica-logica-digital`, `concurrencia-y-paralelismo`, `representacion-de-datos`, `modelos-formales-de-computo` | Cierra 3.ª pasada: relojes, circuitos secuenciales, FSM, diseño y minimización de circuitos. |
| SF | SF-Resource — Resource Management | Cubierta | `sistemas-operativos-procesos`, `concurrencia-y-paralelismo` | Cierra 3.ª pasada: recursos de CPU, memoria, disco, red y descriptores; round robin, fair share, lotería, límites y cgroups; ataques y mitigaciones. |
| SF | SF-Performance — System Performance | Cubierta | `rendimiento-y-evaluacion-de-sistemas`, `arquitectura-de-computadoras`, `complejidad-algoritmica`, `programacion-paralela`, `practica-paralelismo-con-hilos` | Cierra 3.ª pasada: CPI, efectos de caché y coherencia, benchmarks y metodología; la arquitectura desarrolla la jerarquía. |
| SF | SF-Evaluation — Performance Evaluation | Cubierta | `rendimiento-y-evaluacion-de-sistemas`, `complejidad-algoritmica`, `programacion-paralela`, `practica-paralelismo-con-hilos` | Cierra 3.ª pasada: CPI, benchmarks SPEC, figuras de mérito, leyes de escala y metodología de medición. |
| SF | SF-Reliability — System Reliability | Cubierta | `fiabilidad-y-tolerancia-a-fallos`, `programacion-paralela`, `proyecto-nivel-3` | Cubierta desde 2.ª pasada: fallo, error y defecto; fiabilidad y disponibilidad; MTBF/MTTF/MTTR; fallos fail-stop, bizantinos y partición; redundancia activa/pasiva/TMR; paridad, CRC, ECC, Hamming; RAID 0/1/5/6/10; réplicas, respaldos y recuperación probada; la 3.ª añade safety/liveness y método de diseño. |
| SF | SF-Security — System Security | Cubierta | `seguridad-en-sistemas`, `memoria-virtual-y-sistemas-de-archivos`, `criptografia-moderna-y-criptoanalisis`, `delitos-informaticos-y-marco-legal`, `etica-licencias-y-profesion` | Cierra 3.ª pasada: ASLR, NX/DEP, canarios de pila, W^X/KPTI, aislamiento y protección de memoria del SO. |
| SF | SF-Design — System Design | Cubierta | `fiabilidad-y-tolerancia-a-fallos`, `ingenieria-de-software`, `seguridad-en-sistemas`, `concurrencia-y-paralelismo`, `programacion-paralela` | Cierra 3.ª pasada: safety/liveness como propiedades formales, modelo de fallos, RTO/RPO/MTBF/MTTR, método de diseño en seis pasos y fail-fast. |
| **SPD** | | | | |
| SPD | SPD-Common — Common Aspects/Shared Concerns | Cubierta | `sistemas-moviles-embebidos-y-robotica`, `http-y-web-estatica`, `practica-accesibilidad-web`, `graficos-e-interaccion` | Cierra 3.ª pasada: móviles/permisos/ciclo de vida/PWA, MCU/RTOS/Linux embebido, sensores/actuadores/buses, robótica/ROS 2/PID, juegos y presupuesto de cuadro. |

## 5. KUs fuera del CS Core (77)

No se evalúan como cobertura. Se incluyen para dejar constancia de lo que
CS2023 recomienda como KA Core o Non-core según las áreas de enfoque y de qué
tanto se acerca el piloto. «Sin KA/NC» indica que el KU no tiene marca de
profundidad en la extracción (SE-Formal).

| Área | KU | Nivel CS2023 | Acercamiento en el piloto / hueco |
|---|---|---|---|
| **AI** | | | |
| AI | AI-LRR — Logical Representation and Reasoning | Non-core | Lógica proposicional y de predicados, reglas, ontologías, redes bayesianas, resolución y encadenamiento (`representacion-del-conocimiento-y-razonamiento`, `agentes-y-busqueda-en-ia`) |
| AI | AI-Probability — Probabilistic Representation and Reasoning | Non-core | Redes bayesianas, inferencia por enumeración, eliminación de variables y muestreo (`representacion-del-conocimiento-y-razonamiento`); probabilidad (`probabilidad`) |
| AI | AI-Planning | Non-core | Planificación como búsqueda en espacio de estados (`agentes-y-busqueda-en-ia`); sin planificación clásica STRIPS ni PDDL |
| AI | AI-Agents — Agents and Cognitive Systems | Non-core | Agentes racionales, entornos, tipos de agentes, prueba de Turing (`agentes-y-busqueda-en-ia`) |
| AI | AI-NLP — Natural Language Processing | Non-core | Mención de modelos de lenguaje e IA generativa (`inteligencia-artificial-fundamentos`) |
| AI | AI-Robotics | Non-core | Robótica: sensores, actuadores, ROS 2, control PID (`sistemas-moviles-embebidos-y-robotica`); sin robótica avanzada |
| AI | AI-Vision — Perception and Computer Vision | Non-core | Visión humana, formato de imagen y riesgos de visión por computadora (`graficos-e-interaccion`, `inteligencia-artificial-fundamentos`); sin visión por computadora avanzada |
| **AR** | | | |
| AR | AR-Logic — Digital Logic and Digital Systems | KA Core | Tablas de verdad, compuertas, equivalencias, sumador, latches/flip-flops, FSM, Karnaugh, contadores y pipeline (`practica-logica-digital`, `circuitos-secuenciales-y-diseno-digital`, `representacion-de-datos`) |
| AR | AR-Organization — Functional Organization | KA Core | Von Neumann, registros, ciclo de instrucción y ALU (`arquitectura-de-computadoras`) |
| AR | AR-Performance-Energy — Performance and Energy Efficiency | KA Core | Jerarquía de memoria, latencias, mediciones empíricas, eficiencia energética y PUE (`arquitectura-de-computadoras`, `complejidad-algoritmica`, `computacion-sostenible`) |
| AR | AR-Heterogeneity — Heterogeneous Architectures | KA Core | Flynn, SIMD/vectorización, multicore, multithreading, aceleradores y escalamiento (`arquitectura-de-computadoras`); heterogeneidad y work stealing (`programacion-paralela`); sin memoria heterogénea física |
| AR | AR-Security — Secure Processor Architectures | KA Core | Permisos, aislamiento, arranque seguro y jerarquía de privilegios (`seguridad-en-sistemas`, `memoria-virtual-y-sistemas-de-archivos`, `arranque-de-un-sistema`) |
| AR | AR-Quantum — Quantum Architectures | KA Core | — |
| AR | AR-SEP — Sustainability Issues | Non-core | Ciclo de vida, residuos electrónicos, energía y eficiencia (`computacion-sostenible`) |
| **DM** | | | |
| DM | DM-Processing — Query Processing | KA Core | Analizador, planificador, optimizador basado en costos, catálogo, EXPLAIN QUERY PLAN e índices (`bases-de-datos-relacionales`, `practica-sql`) |
| DM | DM-Internals — DBMS Internals | KA Core + Non-core | Motor, búfer, gestor de transacciones, log/WAL, catálogo, independencia de datos (`bases-de-datos-relacionales`, `practica-sql`) |
| DM | DM-NoSQL — NoSQL Systems | KA Core + Non-core | Clave-valor, documentales, columnares y de grafos; CAP y consistencia eventual (`bases-de-datos-relacionales`) |
| DM | DM-Analytics — Data Analytics | KA Core | Resumen y exploración de datos, visualización y estimación (`estadistica-descriptiva-e-inferencial`, `datos-y-ciclo-de-vida`); sin analítica de datos a gran escala |
| DM | DM-Distributed — Distributed Databases/Cloud Computing | Non-core | Réplicas, particiones, CAP, almacenes distribuidos y MapReduce (`bases-de-datos-relacionales`, `computacion-distribuida-y-nube`) |
| DM | DM-Unstructured — Semi-structured and Unstructured Databases | Non-core | JSON, XML, texto, imágenes y logs en documentos, objetos o almacenes especializados (`bases-de-datos-relacionales`, `datos-y-ciclo-de-vida`) |
| **FPL** | | | |
| FPL | FPL-Logic — Logic Programming | KA Core + Non-core | Lógica proposicional y de predicados, reglas y ontologías (`representacion-del-conocimiento-y-razonamiento`); sin programación lógica (Prolog) |
| FPL | FPL-Aspect — Aspect-Oriented Programming | Non-core | — |
| FPL | FPL-Abstraction — Program Abstraction and Representation | KA Core + Non-core | Funciones, modularidad y comparación de paradigmas (`funciones-y-modularidad`, `paradigmas-de-programacion`) |
| FPL | FPL-Syntax — Syntax Analysis | Non-core | Autómatas, expresiones regulares, gramáticas, BNF, jerarquía de Chomsky y árboles de derivación (`modelos-formales-de-computo`, `lenguajes-y-compilacion`) |
| FPL | FPL-Semantics — Compiler Semantic Analysis | Non-core | Análisis semántico y errores de sintaxis; sin semántica formal (`lenguajes-y-compilacion`) |
| FPL | FPL-Analysis — Program Analysis and Analyzers | Non-core | Advertencias del compilador, ASan, UBSan, Valgrind y pruebas (`memoria-y-punteros-en-c`, `pruebas-de-software`) |
| FPL | FPL-Code — Code Generation | Non-core | Compilación en C, enlace y artefacto reproducible (`lenguajes-y-compilacion`, `compilacion-despliegue-y-ci`) |
| FPL | FPL-Run-Time — Run-time Behavior and Systems | Non-core | Intérprete/bytecode, pila, montículo y errores en tiempo de ejecución (`lenguajes-y-compilacion`, `memoria-y-punteros-en-c`) |
| FPL | FPL-Constructs — Advanced Programming Constructs | Non-core | Funciones de orden superior, colecciones, futuros, actores y barreras (`paradigmas-de-programacion`, `colecciones-basicas`, `programacion-paralela`) |
| FPL | FPL-Pragmatics — Language Pragmatics | Non-core | Comparación Python/C y de paradigmas; sin pragmática de lenguajes (`paradigmas-de-programacion`, `lenguajes-y-compilacion`) |
| FPL | FPL-Formalism — Formal Semantics | Non-core | Invariantes y decidibilidad (`modelos-formales-de-computo`); sin semántica formal |
| FPL | FPL-Methodologies — Formal Development Methodologies | Non-core | — |
| FPL | FPL-Design — Design Principles of Programming Languages | Non-core | Comparación de paradigmas e interpretación/compilación; sin diseño de lenguajes (`paradigmas-de-programacion`, `lenguajes-y-compilacion`) |
| FPL | FPL-SEP — Society, Ethics, and the Profession | Non-core | Ética aplicada, sostenibilidad y marco legal (`etica-aplicada-y-teorias-de-la-justicia`, `computacion-sostenible`, `delitos-informaticos-y-marco-legal`) |
| **GIT** | | | |
| GIT | GIT-Visualization | KA Core | Visión humana, color, canvas/SVG, formatos y animación (`graficos-e-interaccion`) |
| GIT | GIT-Rendering — Applied Rendering and Techniques | KA Core | Raster/vector, canvas/SVG/WebGL, requestAnimationFrame, muestreo/aliasing y compresión (`graficos-e-interaccion`) |
| GIT | GIT-Modeling — Geometric Modeling | KA Core | — |
| GIT | GIT-Shading — Shading and Advanced Rendering | KA Core | — |
| GIT | GIT-Animation — Computer Animation | KA Core | Animación con requestAnimationFrame y pausa accesible (`graficos-e-interaccion`) |
| GIT | GIT-Simulation | KA Core | — |
| GIT | GIT-Immersion | KA Core | — |
| GIT | GIT-Interaction | KA Core + Non-core | Eventos DOM, interacción y accesibilidad (`graficos-e-interaccion`, `hci-y-accesibilidad`, `practica-accesibilidad-web`) |
| GIT | GIT-Image — Image Processing | KA Core | Imágenes como números, muestreo/cuantización, formatos PNG/JPEG/WebP/AVIF/SVG/GIF, color y riesgos (`representacion-de-datos`, `graficos-e-interaccion`) |
| GIT | GIT-Physical — Tangible/Physical Computing | KA Core | — |
| GIT | GIT-SEP — Society, Ethics, and the Profession | KA Core | Propiedad intelectual, privacidad, ética, sostenibilidad y marco legal (`etica-licencias-y-profesion`, `computacion-sostenible`, `delitos-informaticos-y-marco-legal`, `graficos-e-interaccion`) |
| **MSF** | | | |
| MSF | MSF-Calculus | KA Core | — |
| **NC** | | | |
| NC | NC-Reliability — Reliability Support | KA Core | TCP confiable, control de flujo, integridad SHA-256 y tolerancia a fallos (`redes-tcp-ip`, `proyecto-nivel-3`, `fiabilidad-y-tolerancia-a-fallos`) |
| NC | NC-Routing — Routing and Forwarding | KA Core | ISP, sistemas autónomos, BGP, conmutadores, enrutadores y CDN (`redes-tcp-ip`); sin configuración de enrutamiento dinámico |
| NC | NC-SingleHop — Single Hop Communication | KA Core | Encapsulación y capa de enlace; sin comunicación de un salto en detalle (`redes-tcp-ip`) |
| NC | NC-Security — Network Security | KA Core | TLS/HTTPS, firewalls, VPN, IDS/IPS, DDoS y ataque/servicios (`seguridad-en-sistemas`, `redes-tcp-ip`, `delitos-informaticos-y-marco-legal`); sin administración de seguridad perimetral |
| NC | NC-Mobility | KA Core | Cambio de red/IP, handover móvil (4G/5G) y su efecto en TCP (`redes-tcp-ip`); sin protocolos de movilidad en detalle |
| NC | NC-Emerging — Emerging Topics | KA Core | — |
| **OS** | | | |
| OS | OS-Scheduling | KA Core | Planificación de CPU por turnos y prioridad (`sistemas-operativos-procesos`) |
| OS | OS-Process — Process Model | KA Core | Procesos, estados, fork/wait/exec, zombis, hilos y llamadas al sistema (`sistemas-operativos-procesos`) |
| OS | OS-Memory — Memory Management | KA Core | Pila, montículo, mmap, memoria virtual y páginas (`memoria-virtual-y-sistemas-de-archivos`, `memoria-y-punteros-en-c`) |
| OS | OS-Devices — Device management | KA Core | E/S programada, interrupciones, DMA, buses y almacenamiento externo (`entrada-salida-y-buses`, `arquitectura-de-computadoras`, `sistemas-operativos-procesos`) |
| OS | OS-Files — File Systems API and Implementation | KA Core | Inodos, bloques, montaje, permisos, umask y flujos estándar (`memoria-virtual-y-sistemas-de-archivos`, `terminal-y-archivos`) |
| OS | OS-Advanced-Files — Advanced File systems | KA Core | Journaling ext3/4, XFS, NTFS, copy-on-write (Btrfs/ZFS), LVM, cuotas, NFS/SMB y sistemas distribuidos (`memoria-virtual-y-sistemas-de-archivos`, `fiabilidad-y-tolerancia-a-fallos`) |
| OS | OS-Virtualization | KA Core + Non-core | Memoria virtual, hipervisores, contenedores, namespaces y orquestación (`memoria-virtual-y-sistemas-de-archivos`, `seguridad-en-sistemas`, `computacion-distribuida-y-nube`) |
| OS | OS-Real-time — Real-time and Embedded Systems | KA Core | Embebidos, RTOS, plazos deterministas, Linux embebido y presupuesto energético (`sistemas-moviles-embebidos-y-robotica`, `sistemas-operativos-procesos`) |
| OS | OS-Faults — Fault tolerance | KA Core | Fallos, redundancia, detección/corrección de errores, RAID, réplicas, respaldos y checkpoints (`fiabilidad-y-tolerancia-a-fallos`, `programacion-paralela`, `proyecto-nivel-3`) |
| OS | OS-SEP — Society, Ethics, and the Profession | KA Core | Ética profesional, sostenibilidad y seguridad general (`etica-licencias-y-profesion`, `computacion-sostenible`, `seguridad-en-sistemas`); sin ética específica de SO |
| **SE** | | | |
| SE | SE-Requirements — Product Requirements | KA Core + Non-core | Requisitos verificables, trazabilidad, alcance y tabla de requisitos (`ingenieria-de-software`, `proyecto-integrador-informatica`) |
| SE | SE-Refactoring — Refactoring and Code Evolution | KA Core | Deuda técnica, mantenimiento, refactorización y red de pruebas (`ingenieria-de-software`, `pruebas-de-software`, `documentacion-y-colaboracion`) |
| SE | SE-Reliability — Software Reliability | KA Core | Fallos, disponibilidad, redundancia, respaldos y recuperación probada (`fiabilidad-y-tolerancia-a-fallos`, `pruebas-de-software`, `proyecto-nivel-3`) |
| SE | SE-Formal — Formal Methods | Sin KA/NC | Invariantes formales, modelos de cómputo y decidibilidad (`modelos-formales-de-computo`); sin métodos formales de especificación y verificación |
| **SEC** | | | |
| SEC | SEC-Forensics — Digital Forensics | KA Core | Evidencia digital, imágenes de disco/volcados, hashes, cadena de custodia y fases de respuesta NIST (`delitos-informaticos-y-marco-legal`, `seguridad-en-sistemas`); sin herramientas forenses en profundidad |
| SEC | SEC-Governance — Security Governance | KA Core | Políticas, roles, ISO/IEC 27001, NIST CSF, CIS, marco legal mexicano/internacional y protección de datos (`delitos-informaticos-y-marco-legal`, `seguridad-en-sistemas`, `etica-licencias-y-profesion`) |
| **SEP** | | | |
| SEP | SEP-Economies — Economies of Computing | KA Core | Costos e impactos del ciclo de vida, eficiencia y sostenibilidad (`computacion-sostenible`); sin economía de la computación desarrollada |
| **SF** | | | |
| SF | SF-SEP — Society, Ethics, and the Profession | KA Core | Ética aplicada, sostenibilidad y confiabilidad social (`etica-aplicada-y-teorias-de-la-justicia`, `computacion-sostenible`, `etica-licencias-y-profesion`); sin dilemas específicos de sistemas |
| **SPD** | | | |
| SPD | SPD-Web — Web Platforms | KA Core + Non-core | HTTP, sitio estático, publicación, HTML/CSS/JS y accesibilidad web (`http-y-web-estatica`, `practica-accesibilidad-web`, `hci-y-accesibilidad`) |
| SPD | SPD-Mobile — Mobile Platforms | KA Core + Non-core | Apps móviles, permisos, ciclo de vida, PWA, energía y almacenamiento (`sistemas-moviles-embebidos-y-robotica`) |
| SPD | SPD-Robot — Robot Platforms | KA Core | Sensores, actuadores, buses, ROS 2, control PID y percepción/planeación (`sistemas-moviles-embebidos-y-robotica`) |
| SPD | SPD-Embedded — Embedded Platforms | KA Core | Microcontroladores, RTOS, Linux embebido, memoria/energía y tiempo real (`sistemas-moviles-embebidos-y-robotica`) |
| SPD | SPD-Game — Game Platforms | KA Core | Bucle de juego, canvas, animación, presupuesto de cuadro y motores (`graficos-e-interaccion`, `sistemas-moviles-embebidos-y-robotica`); sin motor completo |
| SPD | SPD-Interactive — Interactive Computing Platforms | Non-core | Canvas interactivo, eventos y HCI (`graficos-e-interaccion`, `hci-y-accesibilidad`) |
| SPD | SPD-SEP — Society, Ethics, and the Profession for Specialized Platforms | Non-core | Sostenibilidad, ética y marco legal (`computacion-sostenible`, `etica-aplicada-y-teorias-de-la-justicia`) |

## 6. Cobertura lograda y límites de profundidad (2026-12-30)

La matriz ya no tiene KUs `Parcial` ni `Ausente` en el CS Core. Esto significa
que **cada KU tiene contenido desarrollado y evidencia**, no que el piloto
equivalga a una carrera ni que un estudiante domine cada tema. Límites que la
revisión humana debe considerar:

- **AI:** agentes, búsqueda, KRR y ML están cubiertos con ejemplos y límites;
  planificación clásica, NLP, visión por computadora y robótica avanzada siguen
  fuera del CS Core y solo tienen acercamientos.
- **AL y MSF:** los algoritmos, la complejidad, los modelos formales y la
  matemática discreta tienen desarrollo y ejemplos; las demostraciones formales
  son introductorias y no sustituyen un curso de matemáticas.
- **AR y SF:** circuitos, jerarquía de memoria, rendimiento y fiabilidad se
  explican con tablas y ejemplos; no se simulan circuitos ni se ejecutan suites
  SPEC. La práctica de laboratorio de electrónica queda fuera.
- **DM y NC:** el gestor de bases de datos, NoSQL, CAP, Internet, congestión y
  nube se presentan conceptualmente; no hay administración de servidores ni
  redes reales.
- **FPL, OS, PDC y SEC:** hay contenido sustantivo de tipos, traducción,
  memoria, SO, paralelismo y seguridad; la profundidad es introductoria y varios
  temas (verificación formal, criptografía avanzada, forense técnico) son
  visiones generales.
- **HCI, GIT y SPD:** investigación de usuarios, accesibilidad, imagen y
  plataformas especializadas tienen primera versión; falta práctica de
  laboratorio con hardware, usuarios y motores reales.
- **SE y SEP:** los temas de equipo, diseño, pruebas, ética, propiedad
  intelectual y privacidad están desarrollados; son marcos para razonar, no
  asesoría legal ni certificación profesional.
- **Prácticas y proyectos:** las 13 prácticas y los 4 proyectos siguen siendo
  los mismos de la segunda pasada; la tercera pasada añadió contenido de
  disciplina y no prácticas nuevas. Alinear prácticas adicionales con los KUs
  nuevos es trabajo de la siguiente iteración.

## 7. Relación con los criterios de `informatica.md`

El diseño de la disciplina fija en `informatica.md` §6 ocho condiciones para
declarar «Informática completa». Estado actual:

- **Cumplido:** las áreas de núcleo e introductorias tienen ficha en estado
  `verificado` (salvo el mapa, en `propuesta`); existen 13 prácticas, 4 proyectos
  (3 de nivel y el integrador), el grafo no tiene ciclos y las validaciones
  automáticas están en verde. La matriz CS2023 ya no tiene huecos inexplicados:
  85 de 85 KUs CS Core en `Cubierta` y 77 KUs fuera del CS Core documentados.
- **No cumplido todavía:** la revisión por persona competente y la prueba con
  estudiantes. Además, la cobertura es de escritorio y la profundidad de varios
  KUs es introductoria; la revisión humana puede pedir más desarrollo o
  prácticas asociadas antes de aceptar «completa».
- **Pendiente:** declarar la revisión como revisión (no certificación) y mostrar
  «completa» solo después de cumplir todo.

Por tanto, **el sitio sigue mostrando «en construcción»** y el mapa
`informatica-mapa` conserva `estado: propuesta`. La auditoría no cambia el
estado de las fichas ni convierte el piloto en formación completa.

## 8. Veredicto

**Cobertura temática del CS Core completa en auditoría de escritorio; «Informática
completa» sigue pendiente de revisión humana y prueba con estudiantes.** El
piloto de 78 artículos es una base amplia y honesta de introducción a la
informática, con 13 prácticas y 4 proyectos. Frente al CS Core de CS2023:

- **85 de 85 KUs** están cubiertos en la matriz (antes 17/68/0 el 29-12 y
  3/70/12 el 23-12);
- **0** parciales y **0** ausentes;
- las fichas de Matemáticas y Filosofía apoyan KUs de MSF y SEP, y el resto de
  áreas tiene contenido propio de Informática;
- **77 KUs fuera del CS Core** no suman cobertura; muchos tienen acercamientos
  (KA Core/Non-core) documentados en §5, pero no se declaran cubiertos.

Es una **evaluación de escritorio** basada en el texto publicado del CS2023 y
en el contenido local del piloto; no sustituye la revisión de una persona
competente, la prueba con estudiantes ni una eventual evaluación externa.

## 9. Plan de remediación: estado

La tercera pasada ejecutó el plan R1–R4 que quedó pendiente el 29-12:

1. **R1 — Fundamentos algorítmicos y discretos:** cerrado con
   `estructuras-de-datos-avanzadas`, `paradigmas-algoritmicos`,
   `complejidad-computacional-p-np`, `matematica-discreta-demostraciones-y-conteo`,
   `modelos-formales-de-computo` y `etica-licencias-y-profesion`.
2. **R2 — Lenguajes, sistemas y paralelismo:** cerrado con las ampliaciones de
   `paradigmas-de-programacion`, `memoria-y-punteros-en-c`,
   `lenguajes-y-compilacion`, `arquitectura-de-computadoras`,
   `representacion-de-datos`, `circuitos-secuenciales-y-diseno-digital`,
   `rendimiento-y-evaluacion-de-sistemas`, `sistemas-operativos-procesos`,
   `concurrencia-y-paralelismo`, `programacion-paralela`,
   `seguridad-en-sistemas`, `criptografia-moderna-y-criptoanalisis`,
   `memoria-virtual-y-sistemas-de-archivos` y `fiabilidad-y-tolerancia-a-fallos`.
3. **R3 — Datos, redes y software:** cerrado con las ampliaciones de
   `bases-de-datos-relacionales`, `datos-y-ciclo-de-vida`,
   `redes-tcp-ip`, `ingenieria-de-software`, `documentacion-y-colaboracion`,
   `control-de-versiones`, `pruebas-de-software`, `colecciones-basicas`,
   `funciones-y-modularidad`, `depuracion-y-herramientas-de-desarrollo` y
   `etica-licencias-y-profesion`.
4. **R4 — Sociedad, interacción, gráficos, IA y plataformas:** cerrado con
   `diseno-y-evaluacion-de-interaccion`, `hci-y-accesibilidad`,
   `graficos-e-interaccion`, `agentes-y-busqueda-en-ia`,
   `inteligencia-artificial-fundamentos`,
   `representacion-del-conocimiento-y-razonamiento`,
   `privacidad-tecnologia-y-libertades-civiles`,
   `computacion-distribuida-y-nube` y `sistemas-moviles-embebidos-y-robotica`.

Siguientes pasos (no bloquean la publicación de esta pasada, sí la declaración
de «completa»):

1. **Revisión por persona competente** de las 12 fichas nuevas y las 26
   ampliadas, con foco en profundidad y exactitud; registrar quién revisó y
   cuándo.
2. **Prueba con estudiantes** de una muestra representativa de fichas y
   prácticas; ajustar según resultados.
3. **Prácticas y proyectos nuevos** para los KUs que hoy solo tienen contenido
   de disciplina (por ejemplo, circuitos, criptografía moderna, HCI y
   accesibilidad, datos distribuidos, móvil/embebido).
4. **Segunda iteración de profundidad** en las áreas con cobertura introductoria
   (IA, gráficos, plataformas especializadas, verificación formal).
5. Solo entonces actualizar `informatica-mapa` a `verificado` y el sitio a
   «completa».

## 10. Límites de esta auditoría

- Es una auditoría **de escritorio** hecha con la versión final de CS2023 y el
  contenido local del 2026-12-30; no es una evaluación oficial de ACM/IEEE-CS.
- La clasificación es **por artículo**: no se auditó lección por lección ni se
  midió el tiempo de estudio; una ficha extensa puede cubrir varios temas y una
  mención aislada no cuenta como cobertura. Varias secciones nuevas tienen
  extensión y ejemplos suficientes para el criterio, pero su profundidad es
  introductoria.
- Para MSF y SEP se usaron fichas de Matemáticas y Filosofía como apoyo; se
  indica en cada fila y no implica que toda la disciplina de Informática las
  incluya en su ruta.
- Las búsquedas de términos sirven como evidencia de apoyo, no como prueba
  definitiva: podrían existir sinónimos no detectados o temas tratados de forma
  demasiado breve.
- **No hubo revisión por persona competente ni prueba con estudiantes.** Esa
  revisión humana es el siguiente filtro y puede ajustar veredictos.
- Los conteos de KUs y horas provienen de la extracción del informe; se usó la
  tabla inicial (162 KUs, 270 horas CS Core) y los encabezados de KU. La tabla
  resumen de competencias del PDF tiene discrepancias menores de conteo por
  área; no se usó para esta matriz.
- La auditoría no toca DatherX OS, la ISO ni el trabajo de LFS.

## 11. Cómo actualizar esta auditoría

Cuando se agreguen o amplíen fichas de Informática:

1. Revisar los KUs afectados en el PDF oficial y actualizar la clasificación.
2. Regenerar las tablas de esta matriz y los conteos (la fuente de trabajo de
   esta pasada fue un script local temporal; el resultado revisado quedó en la
   tabla de este documento).
3. No cambiar «en construcción» a «completa» sin cumplir todos los criterios
   de `informatica.md` §6, incluida la revisión humana y la prueba con
   estudiantes.
