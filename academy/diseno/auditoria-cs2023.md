# Auditoría CS2023 del piloto de Informática

> **Fecha de auditoría:** 2026-12-29 (segunda pasada; primera pasada 2026-12-23).
> **Alcance:** auditoría de escritorio de los 66 artículos del piloto local de
> Informática (43 fichas de disciplina, 13 prácticas, 4 proyectos, 4 casos, 1
> conexión y 1 mapa) contra el **CS Core** de *Computer Science Curricula 2023
> (CS2023)*. Para MSF se apoyó en 3 fichas de Matemáticas (`probabilidad`,
> `estadistica-descriptiva-e-inferencial`, `algebra-lineal-para-computacion`) y
> para ética en 2 de Filosofía (`etica-aplicada-y-teorias-de-la-justicia`,
> `filosofia-argumentos-y-etica`). El resto de DatherX Academia (115 fichas en
> 15 materias) no forma parte de esta auditoría.
> **Naturaleza:** documento de diseño interno; no se renderiza en el sitio y no
> sustituye una revisión por persona competente ni una prueba con estudiantes.
> Tampoco es una certificación ni una acreditación.
>
> **Segunda pasada (2026-12-29):** se añadieron 9 fichas de disciplina y 4
> prácticas de Informática y 3 fichas de Matemáticas. Resultado: **17 Cubierta,
> 68 Parcial y 0 Ausente** sobre los 85 KUs del CS Core. Sigue **en
> construcción**: no cumple todavía el criterio de «Informática completa».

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
   Core completos de los 85 KUs y se contrastaron con el cuerpo y los metadatos
   de los 53 artículos de Informática (frontmatter, objetivos, secciones,
   ejemplos, límites). En la segunda pasada se revisaron las 9 fichas y 4
   prácticas nuevas, las 3 fichas de Matemáticas y las 2 de Filosofía que
   apoyan KUs de MSF y SEP, y se repitieron búsquedas de términos de control
   para confirmar qué huecos se cerraron y cuáles siguen abiertos
   (`autómata`, `BNF`, `invariante`, `pumping lemma`, `P vs NP`, `greedy`,
   `backtracking`, `DAG`, `consistencia secuencial`, `RAID`, `ECC`, `forense`,
   `malware`, `phishing`, `PII`, `anonimización`, `sostenibilidad`, `e-waste`,
   `entrevista`, `sumativ`, `depurador`, `plagio`, `punto fijo`, `FSM`,
   `polling`, `backoff`, `map/reduce`, entre otros).
5. **Evidencia:** cada fila de la matriz cita los slugs de las fichas o
   prácticas que sostienen el veredicto; en el sitio público cada slug
   corresponde a `/datherx/academy/<slug>.html`.

## 3. Resultado global

De los **85 KUs con CS Core**:

- **17 Cubierta:** AR-IO, DM-Data, DM-Modeling, DM-Querying, DM-Security,
  FPL-Scripting, MSF-Probability, MSF-Statistics, MSF-Linear, PDC-Programs,
  SDF-Algorithms, SEC-SEP, SEP-Ethical-Analysis, SEP-History, SEP-Security,
  SEP-Sustainability y SF-Reliability.
- **68 Parcial:** hay base real, pero falta al menos un tema sustantivo del KU.
- **0 Ausente:** los 12 KUs que estaban ausentes el 2026-12-23 ya tienen
  contenido; AI-KRR y AL-Models quedaron parciales y los otros diez cubiertos.
- **77 KUs fuera del CS Core:** no suman cobertura; se documentan aparte.

Ninguna de las 17 áreas de conocimiento alcanza cobertura completa de su CS
Core. La siguiente tabla resume el estado por área:

| Área | KUs totales | KUs CS Core | Cubierta | Parcial | Ausente | Fuera del CS Core |
|---|---:|---:|---:|---:|---:|---:|
| AI | 12 | 5 | 0 | 5 | 0 | 7 |
| AL | 5 | 5 | 0 | 5 | 0 | 0 |
| AR | 11 | 4 | 1 | 3 | 0 | 7 |
| DM | 13 | 7 | 4 | 3 | 0 | 6 |
| FPL | 22 | 8 | 1 | 7 | 0 | 14 |
| GIT | 12 | 1 | 0 | 1 | 0 | 11 |
| HCI | 6 | 6 | 0 | 6 | 0 | 0 |
| MSF | 5 | 4 | 3 | 1 | 0 | 1 |
| NC | 8 | 2 | 0 | 2 | 0 | 6 |
| OS | 14 | 4 | 0 | 4 | 0 | 10 |
| PDC | 5 | 5 | 1 | 4 | 0 | 0 |
| SDF | 5 | 5 | 1 | 4 | 0 | 0 |
| SE | 9 | 5 | 0 | 5 | 0 | 4 |
| SEC | 7 | 5 | 1 | 4 | 0 | 2 |
| SEP | 11 | 10 | 4 | 6 | 0 | 1 |
| SF | 9 | 8 | 1 | 7 | 0 | 1 |
| SPD | 8 | 1 | 0 | 1 | 0 | 7 |
| **Total** | **162** | **85** | **17** | **68** | **0** | **77** |

### 3.1 Cambios de la segunda pasada (2026-12-29)

Los 12 KUs que el 23-12 estaban en `Ausente`:

| KU | 23-12 | 29-12 | Evidencia principal |
|---|---|---|---|
| AI-KRR | Ausente | Parcial | `representacion-del-conocimiento-y-razonamiento` |
| AL-Models | Ausente | Parcial | `modelos-formales-de-computo` |
| AR-IO | Ausente | Cubierta | `entrada-salida-y-buses` |
| DM-Data | Ausente | Cubierta | `datos-y-ciclo-de-vida` |
| MSF-Probability | Ausente | Cubierta | `probabilidad` (Matemáticas), `practica-probabilidad-y-estadistica` |
| MSF-Statistics | Ausente | Cubierta | `estadistica-descriptiva-e-inferencial` (Matemáticas), `practica-probabilidad-y-estadistica` |
| MSF-Linear | Ausente | Cubierta | `algebra-lineal-para-computacion` (Matemáticas) |
| PDC-Programs | Ausente | Cubierta | `programacion-paralela`, `practica-paralelismo-con-hilos` |
| SEP-History | Ausente | Cubierta | `historia-de-la-computacion` |
| SEP-Sustainability | Ausente | Cubierta | `computacion-sostenible` |
| SEP-Security | Ausente | Cubierta | `delitos-informaticos-y-marco-legal` |
| SF-Reliability | Ausente | Cubierta | `fiabilidad-y-tolerancia-a-fallos` |

Además, **4 KUs que estaban en `Parcial` pasaron a `Cubierta`**:
DM-Security (`datos-y-ciclo-de-vida` y `delitos-informaticos-y-marco-legal`
cierran PII, custodia y la distinción seguridad/privacidad), FPL-Scripting
(`practica-automatizacion-shell`), SEC-SEP (`delitos-informaticos-y-marco-legal`)
y SEP-Ethical-Analysis (`etica-aplicada-y-teorias-de-la-justicia` y
`filosofia-argumentos-y-etica`). Con las 3 Cubierta previas (DM-Modeling,
DM-Querying y SDF-Algorithms), el total es 17.

**Lectura rápida:** tras la segunda pasada, el piloto es más fuerte en
programación y algoritmos básicos (SDF), datos y bases relacionales (DM),
matemáticas de apoyo (MSF vía Matemáticas), E/S y buses (AR-IO), paralelismo
básico (PDC-Programs), fiabilidad (SF-Reliability) y sociedad/historia/
sostenibilidad (SEP). Siguen sin KUs cubiertos AL, FPL, GIT, HCI, NC, OS, SE y
SPD, y la mayoría de sus KUs continúan parciales. Las áreas con más KUs fuera
del CS Core (FPL, GIT, OS, SPD, AI, AR) muestran además que el piloto apenas
roza su profundidad de KA Core.

## 4. Matriz de los 85 KUs CS Core

`Cubierta` / `Parcial` / `Ausente` (al 29-12-2026 ya no hay `Ausente`); la
columna «Hueco principal» documenta lo que falta para no maquillar el
veredicto. Las fichas citadas son evidencia directa del piloto local (todas las
de disciplina están en estado `verificado` salvo el mapa, que es `propuesta`);
cuando la evidencia es de Matemáticas o Filosofía se indica en la fila.

| Área | KU | Veredicto | Evidencia (fichas) | Hueco principal |
|---|---|---|---|---|
| **AI** | | | | |
| AI | AI-Introduction — Fundamental Issues | Parcial | `inteligencia-artificial-fundamentos` | Cubre definición, ejemplos y límites de la IA; faltan agentes, prueba de Turing, características del problema y tipos de agentes. |
| AI | AI-Search | Parcial | `arboles-y-grafos` | Solo recorridos BFS/DFS como exploración de grafos; faltan espacio de estados, búsqueda con costo uniforme, heurísticas, A* y complejidad. |
| AI | AI-KRR — Fundamental Knowledge Representation and Reasoning | Parcial | `representacion-del-conocimiento-y-razonamiento` | Cubre lógica proposicional y de predicados, reglas, ontologías, grafos de conocimiento y redes bayesianas; faltan resolución, encadenamiento formal y algoritmos de inferencia bayesiana. |
| AI | AI-ML — Machine Learning | Parcial | `inteligencia-artificial-fundamentos` | Cubre aprendizaje supervisado, k-NN, métricas, sobreajuste y sesgo; faltan RL, no free lunch, valores faltantes, codificación, redes neuronales y regularización. |
| AI | AI-SEP — Applications and Societal Impact | Parcial | `inteligencia-artificial-fundamentos`, `etica-licencias-y-profesion` | Cubre sesgos, privacidad, responsabilidad, IA generativa y modelos de lenguaje; faltan una aplicación concreta formulada y evaluada, limpieza de datos, confianza y autonomía humana. |
| **AL** | | | | |
| AL | AL-Foundational — Foundational Data Structures and Algorithms | Parcial | `colecciones-basicas`, `listas-pilas-y-colas`, `tablas-hash`, `arboles-y-grafos`, `busqueda-y-ordenamiento`, `practica-estructuras`, `proyecto-nivel-2` | Cubre arreglos, listas, pilas, colas, hash, árboles BST, grafos, conjuntos, búsqueda y ordenamiento; faltan listas enlazadas, cola de prioridad con montículo, árboles balanceados (AVL/rojo-negro), Dijkstra, Prim y Kruskal. |
| AL | AL-Strategies — Algorithmic Strategies | Parcial | `busqueda-y-ordenamiento`, `recursion`, `practica-complejidad` | Cubre fuerza bruta, disminución y conquista, dividir y vencer (merge sort) e iteración frente a recursión; faltan voraces, transformar y vencer, programación dinámica, vuelta atrás, A* y compromisos espacio-tiempo. |
| AL | AL-Complexity | Parcial | `complejidad-algoritmica`, `practica-complejidad` | Cubre Big-O, clases comunes, complejidad espacial y medición empírica; faltan Ω/Θ formales, P/NP/NP-completos y reducciones. |
| AL | AL-Models — Computational Models and Formal Languages | Parcial | `modelos-formales-de-computo`, `practica-logica-digital` | Cubre autómatas finitos, expresiones regulares, gramáticas y jerarquía de Chomsky, BNF, máquinas de Turing, decidibilidad e invariantes; faltan autómatas de pila, máquinas no deterministas y pumping lemma con desarrollo formal. |
| AL | AL-SEP — Society, Ethics, and the Profession | Parcial | `inteligencia-artificial-fundamentos`, `etica-licencias-y-profesion`, `etica-aplicada-y-teorias-de-la-justicia`, `computacion-sostenible`, `delitos-informaticos-y-marco-legal` | Cubre sesgo algorítmico, ética, justicia, sostenibilidad y marco legal; faltan justicia algorítmica como tema propio y rendición de cuentas desarrollada. |
| **AR** | | | | |
| AR | AR-Representation — Machine-Level Data Representation | Parcial | `representacion-de-datos`, `arquitectura-de-computadoras`, `historia-de-la-computacion` | Cubre bits, bases, enteros con signo, complemento a dos, punto flotante, texto/UTF, arreglos, imágenes y contexto histórico; falta punto fijo. |
| AR | AR-Assembly — Assembly Level Machine Organization | Parcial | `arquitectura-de-computadoras`, `entrada-salida-y-buses` | Cubre von Neumann, ciclo de instrucción, base de ensamblador, interrupciones y E/S; faltan SIMD/MIMD, taxonomía de Flynn y organización multiprocesador/multicore. |
| AR | AR-Memory — Memory Hierarchy | Parcial | `arquitectura-de-computadoras`, `memoria-virtual-y-sistemas-de-archivos`, `entrada-salida-y-buses`, `fiabilidad-y-tolerancia-a-fallos` | Cubre jerarquía, localidad, latencias, caché como concepto, memoria virtual y ECC/paridad; faltan mapeo de direcciones, bloques, reemplazo, prefetch, coherencia, memoria persistente y compresión. |
| AR | AR-IO — Interfacing and Communication | Cubierta | `entrada-salida-y-buses`, `arquitectura-de-computadoras` | E/S programada, interrupciones vectorizadas, DMA, buses con protocolo y arbitraje, y almacenamiento externo (HDD, SSD, NVMe); no cubre diseño de controladores ni especificaciones eléctricas. |
| **DM** | | | | |
| DM | DM-Data — The Role of Data and the Data Life Cycle | Cubierta | `datos-y-ciclo-de-vida` | Dato, información y conocimiento; tipos de datos; ciclo de captura, almacenamiento, procesamiento, intercambio, archivo y eliminación; calidad, metadatos, procedencia, custodia, privacidad y seguridad. |
| DM | DM-Core — Core Database System Concepts | Parcial | `bases-de-datos-relacionales`, `practica-sql` | Cubre propósito, transacciones, normalización, SQL declarativo e índices; faltan componentes internos del gestor, independencia de datos, NoSQL/MapReduce, CRUD, distribuido y datos no estructurados. |
| DM | DM-Modeling — Data Modeling | Cubierta | `bases-de-datos-relacionales`, `ingenieria-de-software` | Modela un problema de biblioteca en entidades y tablas, explica el modelo relacional, llaves y normalización. |
| DM | DM-Relational — Relational Databases | Parcial | `bases-de-datos-relacionales`, `practica-sql` | Cubre integridad de entidad y referencial, llaves primarias/foráneas, restricciones y diseño; faltan claves candidatas y superclaves explícitas. |
| DM | DM-Querying — Query Construction | Cubierta | `bases-de-datos-relacionales`, `practica-sql` | SQL interactivo con sqlite3 y ejecución programática desde Python con parámetros; cubre filtros, uniones, agrupación y subconsultas básicas. |
| DM | DM-Security — Data Security and Privacy | Cubierta | `seguridad-en-sistemas`, `bases-de-datos-relacionales`, `datos-y-ciclo-de-vida`, `delitos-informaticos-y-marco-legal`, `etica-licencias-y-profesion` | Cubre inyección SQL, validación, secretos, permisos, PII, seudonimización y anonimización, distinción entre seguridad y privacidad, y marco legal de datos personales. |
| DM | DM-SEP — Society, Ethics, and the Profession | Parcial | `etica-licencias-y-profesion`, `datos-y-ciclo-de-vida`, `delitos-informaticos-y-marco-legal` | Cubre privacidad desde el diseño, retención, usos previstos, custodia, anonimato y marco legal; faltan problemas de escala en datos masivos y propiedad de datos como tema propio. |
| **FPL** | | | | |
| FPL | FPL-OOP — Object-Oriented Programming | Parcial | `paradigmas-de-programacion` | Cubre clases, objetos, encapsulación, herencia y polimorfismo básicos; faltan despacho dinámico, herencia múltiple, excepciones, interfaces/traits, composición frente a herencia y subtipado. |
| FPL | FPL-Functional — Functional Programming | Parcial | `paradigmas-de-programacion`, `recursion` | Cubre estilo funcional, funciones de orden superior y comparación de paradigmas; faltan algoritmos sin estado mutable y comparación de protección de datos entre enfoques. |
| FPL | FPL-Scripting — Shell Scripting | Cubierta | `practica-automatizacion-shell`, `terminal-y-archivos`, `practica-terminal-segura`, `compilacion-despliegue-y-ci` | Scripts POSIX con variables, condiciones, bucles, tuberías, `cut`/`sort`/`uniq`/`wc`/`awk`, redirección y códigos de salida para automatizar y procesar texto. |
| FPL | FPL-Event-Driven — Event-Driven and Reactive Programming | Parcial | `graficos-e-interaccion`, `practica-accesibilidad-web`, `http-y-web-estatica` | Usa manejadores de eventos, DOM y requestAnimationFrame; falta examinar por qué el estilo dirigido por eventos es natural y modelos reactivos. |
| FPL | FPL-Parallel — Parallel and Distributed Computing | Parcial | `programacion-paralela`, `practica-paralelismo-con-hilos`, `concurrencia-y-paralelismo`, `proyecto-nivel-3` | Cubre DAG, memoria compartida y paso de mensajes, consistencia secuencial, actores, futuros, barreras, operaciones atómicas, Amdahl/Gustafson, hilos y procesos con GIL; faltan monitores y paralelismo de datos explícito. |
| FPL | FPL-Types — Type Systems | Parcial | `primer-programa-python`, `funciones-y-modularidad`, `lenguajes-y-compilacion`, `representacion-de-datos` | Cubre tipos primitivos, errores de tipo y algo de estático/dinámico; faltan sistemas de tipos, valores de tipos compuestos, propiedades estáticas frente a dinámicas y un ejemplo que no type-checkea. |
| FPL | FPL-Systems — Systems Execution and Memory Model | Parcial | `memoria-y-punteros-en-c`, `memoria-virtual-y-sistemas-de-archivos`, `recursion` | Cubre pila, montículo, recursión, fugas y punteros colgantes; faltan secciones de texto/global y explicación de ejecución de abstracciones de control. |
| FPL | FPL-Translation — Language Translation and Execution | Parcial | `lenguajes-y-compilacion`, `modelos-formales-de-computo`, `compilacion-despliegue-y-ci` | Cubre lexer, parser, AST, gramáticas BNF, jerarquía de Chomsky, intérprete/bytecode, compilación y enlace; faltan ambigüedad desarrollada, árboles de parseo formales y JIT. |
| **GIT** | | | | |
| GIT | GIT-Fundamentals — Fundamental Concepts | Parcial | `graficos-e-interaccion` | Cubre raster/vector, color, canvas/SVG/WebGL, animación e interacción; faltan usos y riesgos, visión humana, dispositivos de salida, muestreo/cuantización y formatos estándar en detalle. |
| **HCI** | | | | |
| HCI | HCI-User — Understanding the User: Individual goals and interactions with others | Parcial | `hci-y-accesibilidad`, `practica-accesibilidad-web` | Cubre usabilidad y evaluación observando personas; faltan investigación de usuarios, entrevistas, encuestas, estudios formativos y el principio «no eres tus usuarios». |
| HCI | HCI-Accountability — Accountability and Responsibility in Design | Parcial | `hci-y-accesibilidad`, `etica-licencias-y-profesion` | Cubre accesibilidad, privacidad, ética e impacto social; faltan sostenibilidad, marcos legales/cumplimiento y bienestar digital. |
| HCI | HCI-Accessibility — Accessibility and Inclusive Design | Parcial | `hci-y-accesibilidad`, `practica-accesibilidad-web` | Cubre WCAG 2.2, POUR, contraste, teclado, formularios y revisión; faltan marco societal/legal, tecnologías de apoyo, marcos de diseño inclusivo y diseño universal formal. |
| HCI | HCI-Evaluation — Evaluating the Design | Parcial | `hci-y-accesibilidad`, `practica-accesibilidad-web` | Cubre revisión automática, teclado, zoom y prueba con personas; faltan evaluación formativa frente a sumativa, elementos a evaluar y aprobación ética. |
| HCI | HCI-Design — System Design | Parcial | `hci-y-accesibilidad`, `ingenieria-de-software` | Cubre restricciones de diseño, accesibilidad y separación de responsabilidades; faltan técnicas de prototipado, patrones de diseño, diseño iterativo y diseño universal desarrollado. |
| HCI | HCI-SEP — Society, Ethics, and the Profession | Parcial | `hci-y-accesibilidad`, `etica-licencias-y-profesion` | Cubre diseño centrado en personas, accesibilidad y ética; faltan rendición de cuentas, evaluación y diseño de sistemas HCI integrados. |
| **MSF** | | | | |
| MSF | MSF-Discrete — Discrete Mathematics | Parcial | `colecciones-basicas`, `arboles-y-grafos`, `complejidad-algoritmica`, `recursion`, `modelos-formales-de-computo`, `practica-logica-digital`, `practica-criptografia-modular` | Cubre conjuntos, grafos, notación asintótica, definiciones recursivas, lógica booleana, aritmética modular e invariantes; faltan demostraciones formales (inducción, contradicción), conteo combinatorio y cardinalidad. |
| MSF | MSF-Probability | Cubierta | `probabilidad`, `practica-probabilidad-y-estadistica` (Matemáticas) | Espacios muestrales, eventos, probabilidad condicional e independencia, Bayes, variables aleatorias, esperanza, varianza, distribuciones binomial y normal, ley de los grandes números y simulación. |
| MSF | MSF-Statistics | Cubierta | `estadistica-descriptiva-e-inferencial`, `practica-probabilidad-y-estadistica` (Matemáticas) | Población y muestra, sesgos, medidas de tendencia y dispersión, visualización, estimación, error estándar, intervalos de confianza y pruebas de hipótesis con p-valor. |
| MSF | MSF-Linear — Linear Algebra | Cubierta | `algebra-lineal-para-computacion` (Matemáticas) | Vectores, matrices, producto punto, producto matricial, Ax=b con eliminación gaussiana, independencia, rango, determinante, valores propios, SVD y aplicaciones en gráficos y ML. |
| **NC** | | | | |
| NC | NC-Fundamentals | Parcial | `redes-tcp-ip`, `practica-red-local` | Cubre capas, encapsulación, IP, puertos, DNS, TCP/UDP y diagnóstico; faltan organización de Internet (ISP/AS/CDN), conmutación, principios de capas, elementos de red y colas/congestión. |
| NC | NC-Applications — Networked Applications | Parcial | `redes-tcp-ip`, `http-y-web-estatica`, `practica-red-local` | Cubre DNS/URI, cliente-servidor, HTTP y sockets TCP/UDP; faltan P2P, nube, edge/fog y diversidad de demandas (latencia, ancho de banda, pérdida). |
| **OS** | | | | |
| OS | OS-Purpose — Role and Purpose of Operating Systems | Parcial | `sistemas-operativos-procesos`, `arranque-de-un-sistema`, `seguridad-en-sistemas` | Cubre mediación, procesos, interfaces, persistencia y arranque; faltan funciones especializadas (embebidos, servidores), compromisos de diseño y preocupación transversal de seguridad. |
| OS | OS-Principles — Principles of Operating System | Parcial | `sistemas-operativos-procesos`, `memoria-virtual-y-sistemas-de-archivos`, `seguridad-en-sistemas`, `entrada-salida-y-buses` | Cubre abstracciones, llamadas al sistema, protección, cambio de contexto e interrupciones; faltan enfoques de diseño (monolítico, capas, microkernel) y evolución hardware-SO. |
| OS | OS-Concurrency | Parcial | `concurrencia-y-paralelismo`, `practica-paralelismo-con-hilos`, `programacion-paralela`, `sistemas-operativos-procesos` | Cubre hilos, regiones críticas, candados, interbloqueos, inanición, productor-consumidor, GIL y multiproceso; faltan spin-locks y el papel explícito de las interrupciones en la concurrencia. |
| OS | OS-Protection — Protection and Safety | Parcial | `seguridad-en-sistemas`, `memoria-virtual-y-sistemas-de-archivos`, `sistemas-operativos-procesos`, `fiabilidad-y-tolerancia-a-fallos` | Cubre permisos, aislamiento, mínimo privilegio, modelo de amenazas, respaldos y recuperación; faltan ataques a la planificación y vulnerabilidades reales de SO con mitigaciones específicas. |
| **PDC** | | | | |
| PDC | PDC-Programs | Cubierta | `programacion-paralela`, `practica-paralelismo-con-hilos`, `proyecto-nivel-3` | Descomposición de tareas, dependencias y DAG de paralelización; explica por qué la consistencia y la tolerancia a fallos no surgen en programas secuenciales. |
| PDC | PDC-Communication | Parcial | `programacion-paralela`, `concurrencia-y-paralelismo`, `redes-tcp-ip`, `practica-red-local` | Cubre memoria compartida, paso de mensajes, sockets, colas, MPI/RPC como modelos y costos de serialización/latencia; faltan heterogeneidad, almacenes de datos y coherencia de memoria desarrollada. |
| PDC | PDC-Coordination | Parcial | `programacion-paralela`, `practica-paralelismo-con-hilos`, `concurrencia-y-paralelismo` | Cubre candados, exclusión mutua, interbloqueos, barreras, operaciones atómicas, futuros, actores, productor-consumidor y granularidad de candados; faltan polling/retry/backoff y construcciones reactivas. |
| PDC | PDC-Evaluation | Parcial | `programacion-paralela`, `practica-paralelismo-con-hilos`, `concurrencia-y-paralelismo` | Cubre condiciones de carrera, atomicidad, interbloqueo/inanición, speedup, eficiencia, Amdahl/Gustafson, latencia, memoria, energía y medición con hilos/procesos; falta lógica temporal formal de safety/liveness. |
| PDC | PDC-Algorithms | Parcial | `practica-paralelismo-con-hilos`, `programacion-paralela`, `practica-red-local`, `concurrencia-y-paralelismo`, `proyecto-nivel-3` | Cubre hilos, candados, sockets, ThreadPool/ProcessPool y DAG de tareas; faltan map/reduce, RPC en ejercicio y dominios GPU/SIMD/clúster/nube desarrollados. |
| **SDF** | | | | |
| SDF | SDF-Fundamentals — Fundamental Programming Concepts and Practices | Parcial | `primer-programa-python`, `control-de-flujo`, `funciones-y-modularidad`, `colecciones-basicas`, `recursion`, `pruebas-de-software`, `documentacion-y-colaboracion`, `practica-automatizacion-shell` | Cubre variables, tipos, expresiones, flujo, funciones, alcance, colecciones, recursión, errores, documentación y E/S de archivos con shell; faltan APIs, bibliotecas y depuración. |
| SDF | SDF-Data-Structures — Fundamental Data Structures | Parcial | `colecciones-basicas`, `listas-pilas-y-colas`, `tablas-hash`, `arboles-y-grafos`, `primer-programa-python` | Cubre listas, pilas, colas, conjuntos, diccionarios, sus operaciones, selección y costo; las cadenas solo se usan de forma básica (tipo `str`, f-strings, `strip`), sin desarrollar procesamiento de cadenas. |
| SDF | SDF-Algorithms | Cubierta | `algoritmos-y-pseudocodigo`, `complejidad-algoritmica`, `busqueda-y-ordenamiento`, `recursion`, `arboles-y-grafos`, `practica-complejidad` | Cubre concepto de algoritmo, eficiencia, búsqueda, ordenamiento, recorridos de árboles y grafos y compromiso tiempo-espacio. |
| SDF | SDF-Practices — Software Development Practices | Parcial | `pruebas-de-software`, `practica-pruebas-unitarias`, `documentacion-y-colaboracion`, `proyecto-nivel-1` | Cubre pruebas, estilo, documentación y especificación por contratos; faltan IDE y depurador (se trabaja con terminal y herramientas de línea de comandos). |
| SDF | SDF-SEP — Society, Ethics, and the Profession | Parcial | `etica-licencias-y-profesion`, `documentacion-y-colaboracion` | Cubre propiedad intelectual, atribución, responsabilidad y ética profesional; falta desarrollar plagio e integridad académica con ese enfoque explícito. |
| **SE** | | | | |
| SE | SE-Teamwork | Parcial | `documentacion-y-colaboracion`, `control-de-versiones` | Cubre documentación, cambios revisables, revisión de código y colaboración con Git; faltan conflicto, roles, procesos de equipo, pair programming y diversidad. |
| SE | SE-Tools — Tools and Environments | Parcial | `control-de-versiones`, `compilacion-despliegue-y-ci` | Cubre control de versiones, ramas, fusión, builds reproducibles y CI; faltan rebase, trunk-based y otras estrategias de ramas (la ficha declara ese límite). |
| SE | SE-Design — Software Design | Parcial | `ingenieria-de-software`, `documentacion-y-colaboracion` | Cubre separación de responsabilidades, capas, acoplamiento/cohesión y ADR; faltan niveles de abstracción, ocultamiento de información, arquitecturas estándar (MVC, microservicios, pipes-filters) y olores de código. |
| SE | SE-Construction — Software Construction | Parcial | `pruebas-de-software`, `practica-pruebas-unitarias`, `documentacion-y-colaboracion`, `primer-programa-python` | Cubre pruebas unitarias, TDD, docstrings y documentación de implementación; faltan contratos de interfaz, precondiciones, postcondiciones e invariantes. |
| SE | SE-Validation — Software Verification and Validation | Parcial | `pruebas-de-software`, `practica-pruebas-unitarias`, `proyecto-integrador-informatica` | Cubre tipos de prueba, regresión, TDD, cobertura y propiedades; faltan conceptos de verificación/validación, objetivos de prueba (usabilidad, confiabilidad, rendimiento, seguridad) y DAMP frente a DRY. |
| **SEC** | | | | |
| SEC | SEC-Foundations | Parcial | `seguridad-en-sistemas`, `memoria-virtual-y-sistemas-de-archivos`, `delitos-informaticos-y-marco-legal`, `etica-licencias-y-profesion` | Cubre modelo de amenazas, mínimo privilegio, defensa en profundidad, permisos, inyección, DDoS, malware, phishing e ingeniería social; faltan autenticación/autorización desarrollada, zero trust, fail-safe defaults, open design e impacto de IA. |
| SEC | SEC-SEP — Society, Ethics, and the Profession | Cubierta | `delitos-informaticos-y-marco-legal`, `etica-licencias-y-profesion`, `etica-aplicada-y-teorias-de-la-justicia` | Leyes y regulaciones (Código Penal Federal, LFPDPPP, Convenio de Budapest), impacto social de fallos, delitos informáticos, hacking ético con autorización y divulgación responsable. |
| SEC | SEC-Coding — Secure Coding | Parcial | `seguridad-en-sistemas`, `memoria-y-punteros-en-c`, `concurrencia-y-paralelismo` | Cubre inyección SQL, XSS, validación, errores de memoria en C y carreras; faltan seguridad de tipos y desbordamientos de enteros/stack smashing sistemáticos. |
| SEC | SEC-Crypto — Cryptography | Parcial | `practica-criptografia-modular`, `seguridad-en-sistemas`, `etica-licencias-y-profesion` | Cubre hash, cifrado simétrico/asimétrico, KDF, TLS, aritmética modular, inversos, primalidad básica, Diffie-Hellman, RSA de juguete, generadores seguros e intuición de su ruptura; faltan criptosistemas clásicos, campos finitos/curvas elípticas y análisis criptográfico formal. |
| SEC | SEC-Engineering — Security Analysis, Design, and Engineering | Parcial | `seguridad-en-sistemas`, `proyecto-integrador-informatica`, `etica-licencias-y-profesion` | Cubre modelo de amenazas, riesgo, defensa en profundidad y mínimo privilegio; faltan metas de ingeniería de privacidad, análisis situacional formal y tradeoffs tiempo/costo/riesgo/ROI. |
| **SEP** | | | | |
| SEP | SEP-Context — Social Context | Parcial | `etica-licencias-y-profesion`, `inteligencia-artificial-fundamentos`, `hci-y-accesibilidad`, `historia-de-la-computacion`, `computacion-sostenible`, `delitos-informaticos-y-marco-legal` | Cubre impacto social, IA, sesgos, accesibilidad, historia, sostenibilidad y delitos; faltan redes sociales, vida cívica, biometría y bienestar individual. |
| SEP | SEP-Ethical-Analysis — Methods for Ethical Analysis | Cubierta | `etica-aplicada-y-teorias-de-la-justicia`, `filosofia-argumentos-y-etica`, `etica-licencias-y-profesion` | Contraste ética/ley, código ACM, utilitarismo, deontología, contrato social, Rawls, capacidades, ética del cuidado, críticas decoloniales, falacias y método en pasos para analizar dilemas. |
| SEP | SEP-Professional-Ethics — Professional Ethics | Parcial | `etica-licencias-y-profesion` | Cubre código ACM, responsabilidad, honestidad, límites y privacidad; faltan certificación, actualización profesional, mentoría, responsabilidad fiduciaria y otros códigos. |
| SEP | SEP-IP — Intellectual Property | Parcial | `etica-licencias-y-profesion`, `documentacion-y-colaboracion`, `compilacion-despliegue-y-ci` | Cubre licencias permisivas/copyleft/contenido, compatibilidad, patentes, atribución y autoría con IA; faltan bases legales de la propiedad intelectual, IDIP y plagio/integridad académica como tema explícito. |
| SEP | SEP-Privacy — Privacy and Civil Liberties | Parcial | `etica-licencias-y-profesion`, `seguridad-en-sistemas`, `datos-y-ciclo-de-vida`, `delitos-informaticos-y-marco-legal` | Cubre minimización, finalidad, retención, PII, seudonimización, anonimización, transparencia y protección legal de datos; faltan privacidad diferencial, cifrado de extremo a extremo y libertades civiles desarrolladas. |
| SEP | SEP-Communication | Parcial | `documentacion-y-colaboracion`, `control-de-versiones` | Cubre comunicación escrita técnica (README, docstrings, commits, revisión); faltan comunicación oral, stakeholders, conflicto, accesibilidad para audiencias y competencia cultural. |
| SEP | SEP-Sustainability | Cubierta | `computacion-sostenible` | Impactos ambientales, sociales y culturales; ciclo de vida, e-waste, huella de carbono, PUE, alcances 1-3, eficiencia energética del software y lineamientos de sostenibilidad (Green Software Foundation, ODS 12, IEA, EPA). |
| SEP | SEP-History — Computing History | Cubierta | `historia-de-la-computacion` | De los dispositivos de cálculo a la computadora personal, Internet y la IA; máquinas, software y personas (Lovelace, ENIAC, Hopper, Hamilton, NASA), contexto social, México y América Latina, y su relación con el presente. |
| SEP | SEP-Security — Security Policies, Laws and Computer Crimes | Cubierta | `delitos-informaticos-y-marco-legal`, `seguridad-en-sistemas` | Crímenes informáticos, malware, ransomware, phishing, ingeniería social, DDoS, infraestructura crítica, evidencia digital, cadena de custodia, Código Penal Federal, LFPDPPP, Convenio de Budapest, hacking ético y respuesta. |
| SEP | SEP-DEIA — Diversity, Equity, Inclusion, and Accessibility | Parcial | `hci-y-accesibilidad`, `practica-accesibilidad-web`, `etica-licencias-y-profesion`, `historia-de-la-computacion` | Cubre accesibilidad e inclusión desde el diseño y contribuciones de mujeres y grupos excluidos en la historia; faltan identidad, equipos diversos, lenguaje inclusivo, comportamientos inclusivos e influencia profesional. |
| **SF** | | | | |
| SF | SF-Overview — Overview of Computer Systems | Parcial | `arquitectura-de-computadoras`, `sistemas-operativos-procesos`, `arranque-de-un-sistema`, `practica-logica-digital` | Cubre bloques del modelo von Neumann, abstracciones, relación SO/aplicación, compuertas y sumador; faltan flip-flops, minimización, pipeline y escalamiento. |
| SF | SF-Foundations — Basic Concepts | Parcial | `practica-logica-digital`, `concurrencia-y-paralelismo`, `representacion-de-datos`, `modelos-formales-de-computo` | Cubre lógica booleana, compuertas, tablas de verdad, equivalencias, sumador, procesamiento paralelo, representación digital y autómatas finitos como modelo formal; faltan relojes, circuitos secuenciales y diseño de circuitos. |
| SF | SF-Resource — Resource Management | Parcial | `sistemas-operativos-procesos`, `concurrencia-y-paralelismo` | Cubre planificación de CPU por turnos/prioridad y recursos compartidos; faltan tipos de recursos (memoria, disco, red) y algoritmos de asignación justos/apropiativos. |
| SF | SF-Performance — System Performance | Parcial | `arquitectura-de-computadoras`, `complejidad-algoritmica`, `programacion-paralela`, `practica-paralelismo-con-hilos` | Cubre jerarquía de memoria, latencias, localidad, Big-O, speedup y medición con hilos/procesos; faltan efectos de caché, coherencia y metodología de análisis de rendimiento del sistema. |
| SF | SF-Evaluation — Performance Evaluation | Parcial | `complejidad-algoritmica`, `programacion-paralela`, `practica-paralelismo-con-hilos` | Cubre orden de magnitud, speedup, eficiencia, leyes de Amdahl y Gustafson y medición comparativa de hilos/procesos; faltan CPI, benchmarks estandarizados y figuras de mérito formales. |
| SF | SF-Reliability — System Reliability | Cubierta | `fiabilidad-y-tolerancia-a-fallos`, `proyecto-nivel-3` | Fallo, error y defecto; fiabilidad y disponibilidad; MTBF/MTTF/MTTR; fallos fail-stop, bizantinos y partición; redundancia activa/pasiva/TMR; paridad, CRC, ECC, Hamming; RAID 0/1/5/6/10; réplicas, respaldos y recuperación probada. |
| SF | SF-Security — System Security | Parcial | `seguridad-en-sistemas`, `delitos-informaticos-y-marco-legal`, `etica-licencias-y-profesion` | Cubre amenazas, inyección, TLS, criptografía práctica, defensa en profundidad, malware, phishing y ataques de red; faltan mecanismos específicos del SO (aislamiento, ASLR/DEP, protección de memoria) desarrollados. |
| SF | SF-Design — System Design | Parcial | `ingenieria-de-software`, `seguridad-en-sistemas`, `concurrencia-y-paralelismo`, `programacion-paralela`, `fiabilidad-y-tolerancia-a-fallos` | Cubre criterios de diseño, separación de responsabilidades, seguridad, inanición/interbloqueo, escalabilidad, consistencia y tolerancia a fallos; faltan safety/liveness como propiedades formales y un método de diseño de sistemas completo. |
| **SPD** | | | | |
| SPD | SPD-Common — Common Aspects/Shared Concerns | Parcial | `http-y-web-estatica`, `practica-accesibilidad-web`, `graficos-e-interaccion` | Cubre web estática, accesibilidad y canvas interactivo; faltan móvil, juegos, robótica, embebidos, sensores/actuadores, restricciones de recursos y APIs por plataforma. |

## 5. KUs fuera del CS Core (77)

No se evalúan como cobertura. Se incluyen para dejar constancia de lo que
CS2023 recomienda como KA Core o Non-core según las áreas de enfoque y de qué
tanto se acerca el piloto. «Sin KA/NC» indica que el KU no tiene marca de
profundidad en la extracción (SE-Formal).

| Área | KU | Nivel CS2023 | Acercamiento en el piloto / hueco |
|---|---|---|---|
| **AI** | | | |
| AI | AI-LRR — Logical Representation and Reasoning | Non-core | Lógica proposicional y de predicados, reglas, ontologías y redes bayesianas (`representacion-del-conocimiento-y-razonamiento`) |
| AI | AI-Probability — Probabilistic Representation and Reasoning | Non-core | Redes bayesianas como intuición (`representacion-del-conocimiento-y-razonamiento`) y probabilidad básica (`probabilidad`) |
| AI | AI-Planning | Non-core | — |
| AI | AI-Agents — Agents and Cognitive Systems | Non-core | — |
| AI | AI-NLP — Natural Language Processing | Non-core | Mención de modelos de lenguaje e IA generativa (`inteligencia-artificial-fundamentos`) |
| AI | AI-Robotics | Non-core | — |
| AI | AI-Vision — Perception and Computer Vision | Non-core | — |
| **AR** | | | |
| AR | AR-Logic — Digital Logic and Digital Systems | KA Core | Tablas de verdad, compuertas, equivalencias y sumador (`practica-logica-digital`); representación de bits (`representacion-de-datos`) |
| AR | AR-Organization — Functional Organization | KA Core | Von Neumann, registros, ciclo de instrucción y ALU (`arquitectura-de-computadoras`) |
| AR | AR-Performance-Energy — Performance and Energy Efficiency | KA Core | Jerarquía de memoria, latencias, mediciones empíricas, eficiencia energética y PUE (`arquitectura-de-computadoras`, `complejidad-algoritmica`, `computacion-sostenible`) |
| AR | AR-Heterogeneity — Heterogeneous Architectures | KA Core | Modelos de memoria compartida y paso de mensajes, multicore y GIL (`programacion-paralela`, `practica-paralelismo-con-hilos`); sin SIMD, aceleradores ni memoria heterogénea |
| AR | AR-Security — Secure Processor Architectures | KA Core | Permisos, aislamiento, arranque seguro y jerarquía de privilegios (`seguridad-en-sistemas`, `memoria-virtual-y-sistemas-de-archivos`, `arranque-de-un-sistema`) |
| AR | AR-Quantum — Quantum Architectures | KA Core | — |
| AR | AR-SEP — Sustainability Issues | Non-core | Ciclo de vida, residuos electrónicos, energía y eficiencia (`computacion-sostenible`) |
| **DM** | | | |
| DM | DM-Processing — Query Processing | KA Core | Índice y plan de consulta con EXPLAIN QUERY PLAN (`bases-de-datos-relacionales`, `practica-sql`) |
| DM | DM-Internals — DBMS Internals | KA Core + Non-core | Transacciones ACID, índices y SQLite como gestor (`bases-de-datos-relacionales`, `practica-sql`) |
| DM | DM-NoSQL — NoSQL Systems | KA Core + Non-core | — |
| DM | DM-Analytics — Data Analytics | KA Core | Resumen y exploración de datos, visualización y estimación (`estadistica-descriptiva-e-inferencial`, `datos-y-ciclo-de-vida`); sin analítica de datos a gran escala |
| DM | DM-Distributed — Distributed Databases/Cloud Computing | Non-core | Consistencia, réplicas y tolerancia a fallos en sistemas distribuidos (`programacion-paralela`, `fiabilidad-y-tolerancia-a-fallos`); sin bases distribuidas |
| DM | DM-Unstructured — Semi-structured and Unstructured Databases | Non-core | Datos estructurados, semiestructurados y no estructurados, JSON/XML/CSV (`datos-y-ciclo-de-vida`) |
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
| GIT | GIT-Visualization | KA Core | Canvas/SVG, color y animación (`graficos-e-interaccion`) |
| GIT | GIT-Rendering — Applied Rendering and Techniques | KA Core | Raster/vector, canvas/SVG/WebGL y requestAnimationFrame (`graficos-e-interaccion`) |
| GIT | GIT-Modeling — Geometric Modeling | KA Core | — |
| GIT | GIT-Shading — Shading and Advanced Rendering | KA Core | — |
| GIT | GIT-Animation — Computer Animation | KA Core | Animación con requestAnimationFrame y pausa accesible (`graficos-e-interaccion`) |
| GIT | GIT-Simulation | KA Core | — |
| GIT | GIT-Immersion | KA Core | — |
| GIT | GIT-Interaction | KA Core + Non-core | Eventos DOM, interacción y accesibilidad (`graficos-e-interaccion`, `hci-y-accesibilidad`, `practica-accesibilidad-web`) |
| GIT | GIT-Image — Image Processing | KA Core | Imágenes como números, formatos PNG/JPEG/WebP y color (`representacion-de-datos`, `graficos-e-interaccion`) |
| GIT | GIT-Physical — Tangible/Physical Computing | KA Core | — |
| GIT | GIT-SEP — Society, Ethics, and the Profession | KA Core | Propiedad intelectual, privacidad, ética, sostenibilidad y marco legal (`etica-licencias-y-profesion`, `computacion-sostenible`, `delitos-informaticos-y-marco-legal`, `graficos-e-interaccion`) |
| **MSF** | | | |
| MSF | MSF-Calculus | KA Core | — |
| **NC** | | | |
| NC | NC-Reliability — Reliability Support | KA Core | TCP confiable, control de flujo, integridad SHA-256 y tolerancia a fallos (`redes-tcp-ip`, `proyecto-nivel-3`, `fiabilidad-y-tolerancia-a-fallos`) |
| NC | NC-Routing — Routing and Forwarding | KA Core | Diagnóstico por capas con ip/ss/curl; sin protocolos de enrutamiento (`redes-tcp-ip`, `practica-red-local`) |
| NC | NC-SingleHop — Single Hop Communication | KA Core | Encapsulación y capa de enlace; sin comunicación de un salto en detalle (`redes-tcp-ip`) |
| NC | NC-Security — Network Security | KA Core | TLS/HTTPS, permisos, validación, DDoS y ataques de red (`seguridad-en-sistemas`, `redes-tcp-ip`, `delitos-informaticos-y-marco-legal`); sin seguridad de red específica desarrollada |
| NC | NC-Mobility | KA Core | — |
| NC | NC-Emerging — Emerging Topics | KA Core | — |
| **OS** | | | |
| OS | OS-Scheduling | KA Core | Planificación de CPU por turnos y prioridad (`sistemas-operativos-procesos`) |
| OS | OS-Process — Process Model | KA Core | Procesos, estados, fork/wait/exec, zombis, hilos y llamadas al sistema (`sistemas-operativos-procesos`) |
| OS | OS-Memory — Memory Management | KA Core | Pila, montículo, mmap, memoria virtual y páginas (`memoria-virtual-y-sistemas-de-archivos`, `memoria-y-punteros-en-c`) |
| OS | OS-Devices — Device management | KA Core | E/S programada, interrupciones, DMA, buses y almacenamiento externo (`entrada-salida-y-buses`, `arquitectura-de-computadoras`, `sistemas-operativos-procesos`) |
| OS | OS-Files — File Systems API and Implementation | KA Core | Inodos, bloques, montaje, permisos, umask y flujos estándar (`memoria-virtual-y-sistemas-de-archivos`, `terminal-y-archivos`) |
| OS | OS-Advanced-Files — Advanced File systems | KA Core | Inodos/bloques, montaje y RAID (`memoria-virtual-y-sistemas-de-archivos`, `fiabilidad-y-tolerancia-a-fallos`); sin journaling ni volúmenes avanzados |
| OS | OS-Virtualization | KA Core + Non-core | Memoria virtual y menciones de namespaces/contenedores/VMs en seguridad (`memoria-virtual-y-sistemas-de-archivos`, `seguridad-en-sistemas`) |
| OS | OS-Real-time — Real-time and Embedded Systems | KA Core | — |
| OS | OS-Faults — Fault tolerance | KA Core | Fallos, redundancia, detección/corrección de errores, RAID, réplicas, respaldos y checkpoints (`fiabilidad-y-tolerancia-a-fallos`, `programacion-paralela`, `proyecto-nivel-3`) |
| OS | OS-SEP — Society, Ethics, and the Profession | KA Core | Ética profesional, sostenibilidad y seguridad general (`etica-licencias-y-profesion`, `computacion-sostenible`, `seguridad-en-sistemas`); sin ética específica de SO |
| **SE** | | | |
| SE | SE-Requirements — Product Requirements | KA Core + Non-core | Requisitos verificables, trazabilidad, alcance y tabla de requisitos (`ingenieria-de-software`, `proyecto-integrador-informatica`) |
| SE | SE-Refactoring — Refactoring and Code Evolution | KA Core | Deuda técnica, mantenimiento, refactorización y red de pruebas (`ingenieria-de-software`, `pruebas-de-software`, `documentacion-y-colaboracion`) |
| SE | SE-Reliability — Software Reliability | KA Core | Fallos, disponibilidad, redundancia, respaldos y recuperación probada (`fiabilidad-y-tolerancia-a-fallos`, `pruebas-de-software`, `proyecto-nivel-3`) |
| SE | SE-Formal — Formal Methods | Sin KA/NC | Invariantes formales, modelos de cómputo y decidibilidad (`modelos-formales-de-computo`); sin métodos formales de especificación y verificación |
| **SEC** | | | |
| SEC | SEC-Forensics — Digital Forensics | KA Core | Evidencia digital volátil, cadena de custodia, respuesta a incidentes y reporte (`delitos-informaticos-y-marco-legal`, `proyecto-nivel-3`); sin forense digital técnico |
| SEC | SEC-Governance — Security Governance | KA Core | Marco legal mexicano e internacional, protección de datos personales, modelo de amenazas y responsabilidad (`delitos-informaticos-y-marco-legal`, `seguridad-en-sistemas`, `etica-licencias-y-profesion`); sin gobernanza formal |
| **SEP** | | | |
| SEP | SEP-Economies — Economies of Computing | KA Core | Costos e impactos del ciclo de vida, eficiencia y sostenibilidad (`computacion-sostenible`); sin economía de la computación desarrollada |
| **SF** | | | |
| SF | SF-SEP — Society, Ethics, and the Profession | KA Core | Ética aplicada, sostenibilidad y confiabilidad social (`etica-aplicada-y-teorias-de-la-justicia`, `computacion-sostenible`, `etica-licencias-y-profesion`); sin dilemas específicos de sistemas |
| **SPD** | | | |
| SPD | SPD-Web — Web Platforms | KA Core + Non-core | HTTP, sitio estático, publicación, HTML/CSS/JS y accesibilidad web (`http-y-web-estatica`, `practica-accesibilidad-web`, `hci-y-accesibilidad`) |
| SPD | SPD-Mobile — Mobile Platforms | KA Core + Non-core | — |
| SPD | SPD-Robot — Robot Platforms | KA Core | — |
| SPD | SPD-Embedded — Embedded Platforms | KA Core | — |
| SPD | SPD-Game — Game Platforms | KA Core | Canvas, animación e interacción; sin plataformas de juego (`graficos-e-interaccion`) |
| SPD | SPD-Interactive — Interactive Computing Platforms | Non-core | Canvas interactivo, eventos y HCI (`graficos-e-interaccion`, `hci-y-accesibilidad`) |
| SPD | SPD-SEP — Society, Ethics, and the Profession for Specialized Platforms | Non-core | Sostenibilidad, ética y marco legal (`computacion-sostenible`, `etica-aplicada-y-teorias-de-la-justicia`) |

## 6. Huecos pendientes por área (2026-12-29)

Ya no hay KUs **ausentes** en el CS Core. Los 68 KUs que siguen en `Parcial`
tienen huecos concretos y documentados en la matriz:

- **AL (Fundamentos algorítmicos):** los 5 KUs quedan parciales. AL-Models ya
  tiene base sólida en `modelos-formales-de-computo`, pero faltan autómatas de
  pila, máquinas no deterministas y pumping lemma con desarrollo formal;
  AL-Foundational sigue sin listas enlazadas, montículos, árboles balanceados
  (AVL/rojo-negro), Dijkstra, Prim y Kruskal; AL-Strategies sin voraces,
  programación dinámica, vuelta atrás, A* y compromisos espacio-tiempo;
  AL-Complexity sin Ω/Θ formales, P/NP/NP-completos y reducciones; AL-SEP sin
  justicia algorítmica desarrollada ni rendición de cuentas como tema propio.
- **MSF (Matemáticas y estadística):** 3 de 4 KUs CS Core quedan cubiertos con
  las fichas de Matemáticas (`probabilidad`, `estadistica-descriptiva-e-inferencial`,
  `algebra-lineal-para-computacion`) y su práctica; solo MSF-Discrete sigue
  parcial porque faltan demostraciones formales (inducción, contradicción),
  conteo combinatorio y cardinalidad (la lógica booleana, la aritmética modular
  y los invariantes ya aparecen en `practica-logica-digital`,
  `practica-criptografia-modular` y `modelos-formales-de-computo`).
- **FPL (Lenguajes de programación):** 1 de 8 KUs cubiertos (Scripting); los
  otros 7 siguen parciales: OOP avanzada (despacho dinámico, interfaces/traits,
  subtipado, excepciones), funcional sin estado mutable y protección de datos,
  justificación del estilo dirigido por eventos, monitores y paralelismo de
  datos, sistemas de tipos formales, secciones de texto/global y abstracciones
  de control, y ambigüedad/árboles de parseo/JIT en traducción.
- **AR (Arquitectura):** AR-IO queda cubierto con `entrada-salida-y-buses`;
  AR-Representation solo deja punto fijo; AR-Assembly sigue sin SIMD/MIMD,
  taxonomía de Flynn ni organización multiprocesador/multicore; AR-Memory ya
  tiene ECC/paridad y E/S, pero faltan mapeo de direcciones, bloques, reemplazo,
  prefetch, coherencia, memoria persistente y compresión. AR-Logic (KA Core)
  ya se practica en `practica-logica-digital`.
- **SF (Sistemas):** SF-Reliability queda cubierto con
  `fiabilidad-y-tolerancia-a-fallos`; los otros 7 KUs CS Core siguen parciales:
  flip-flops, minimización, pipeline y escalamiento (Overview); relojes,
  circuitos secuenciales y diseño de circuitos (Foundations); tipos de recursos
  y asignación justa (Resource); efectos de caché, coherencia y metodología de
  análisis de rendimiento (Performance); CPI, benchmarks y figuras de mérito
  (Evaluation); mecanismos del SO como ASLR/DEP (Security); safety/liveness
  formales y método de diseño de sistemas (Design).
- **DM (Datos):** DM-Data, DM-Modeling, DM-Querying y DM-Security quedan
  cubiertos; siguen parciales DM-Core (componentes internos del gestor,
  independencia de datos, NoSQL/MapReduce, CRUD, distribuido, no estructurado),
  DM-Relational (claves candidatas y superclaves explícitas) y DM-SEP (escala y
  propiedad de datos a gran escala; custodia y anonimato ya se cubren).
- **SEC (Seguridad):** SEC-SEP queda cubierto con
  `delitos-informaticos-y-marco-legal`; siguen parciales SEC-Foundations
  (autenticación/autorización desarrollada, zero trust, fail-safe defaults, open
  design, impacto de IA), SEC-Coding (seguridad de tipos, desbordamientos de
  enteros y stack smashing sistemáticos), SEC-Crypto (criptosistemas clásicos,
  campos finitos/curvas elípticas y análisis criptográfico formal; la práctica
  nueva ya cubre modular, Diffie-Hellman, RSA de juguete, hash y generadores) y
  SEC-Engineering (metas de privacidad, análisis situacional y compromisos
  tiempo/costo/riesgo/ROI). Forense y gobernanza (KA Core) ya tienen
  acercamiento en `delitos-informaticos-y-marco-legal`.
- **SEP (Sociedad y profesión):** SEP-Ethical-Analysis, SEP-History,
  SEP-Sustainability y SEP-Security quedan cubiertos; siguen parciales
  SEP-Context (redes sociales, vida cívica, biometría, bienestar individual),
  SEP-Professional-Ethics (certificación, actualización, mentoría, responsabilidad
  fiduciaria, otros códigos), SEP-IP (bases legales de la propiedad intelectual,
  IDIP y plagio/integridad académica explícitos), SEP-Privacy (privacidad
  diferencial, cifrado extremo a extremo, libertades civiles), SEP-Communication
  (oralidad, stakeholders, conflicto, accesibilidad para audiencias, competencia
  cultural) y SEP-DEIA (identidad, equipos diversos, lenguaje y comportamientos
  inclusivos, influencia profesional).
- **PDC (Paralelo y distribuido):** PDC-Programs queda cubierto con
  `programacion-paralela` y `practica-paralelismo-con-hilos`; siguen parciales
  PDC-Communication (heterogeneidad, almacenes de datos, coherencia de memoria),
  PDC-Coordination (polling/retry/backoff y construcciones reactivas),
  PDC-Evaluation (lógica temporal formal de safety/liveness) y PDC-Algorithms
  (map/reduce, RPC en ejercicio y dominios GPU/SIMD/clúster/nube).
- **OS (Sistemas operativos):** los 4 KUs CS Core siguen parciales: faltan
  funciones especializadas y compromisos de diseño (Purpose); enfoques de
  diseño monolítico/microkernel y evolución hardware-SO (Principles); spin-locks
  y papel de las interrupciones en concurrencia (Concurrency); ataques a la
  planificación y vulnerabilidades reales de SO con mitigaciones (Protection).
  Los huecos de dispositivos, E/S, RAID y tolerancia a fallos (KA Core) ya
  tienen acercamiento en `entrada-salida-y-buses` y
  `fiabilidad-y-tolerancia-a-fallos`.
- **NC (Redes):** faltan organización de Internet (ISP, sistemas autónomos,
  CDN), conmutación, principios de capas, elementos de red, colas y congestión;
  P2P, nube, edge/fog y diversidad de demandas; movilidad y seguridad de red
  específica siguen fuera del CS Core con acercamiento parcial.
- **SE (Ingeniería de software):** los 5 KUs CS Core siguen parciales: faltan
  contratos/pre/postcondiciones/invariantes, verificación y validación como
  conceptos, objetivos de prueba (usabilidad, confiabilidad, conformidad,
  rendimiento, seguridad), DAMP frente a DRY, estrategias de ramas (rebase,
  trunk-based), arquitecturas estándar (MVC, microservicios, pipes-and-filters),
  olores de código, conflicto/roles/procesos de equipo y diversidad.
- **SDF (Fundamentos de desarrollo):** SDF-Algorithms sigue cubierto; faltan
  APIs, bibliotecas y depuración (Fundamentals); procesamiento de cadenas
  desarrollado (Data-Structures); IDE/depurador (Practices) y
  plagio/integridad académica explícitos (SEP).
- **HCI (Interacción):** los 6 KUs CS Core parciales; faltan investigación de
  usuarios y entrevistas, evaluación formativa frente a sumativa, prototipado
  y patrones de diseño, marcos legales y tecnologías de apoyo; el diseño
  inclusivo se queda en accesibilidad web.
- **AI (Inteligencia artificial):** los 5 KUs CS Core parciales: búsqueda con
  espacios de estados/heurísticas/A*, KRR sin resolución ni inferencia
  bayesiana formal, ML sin refuerzo/redes neuronales/regularización, ética de
  IA sin limpieza de datos ni autonomía humana desarrolladas; los KUs de IA
  fuera del CS Core (representación lógica, probabilidad, planificación,
  agentes, NLP, robótica, visión) no se trabajan.
- **GIT (Gráficos):** el KU CS Core queda parcial con lo básico de
  raster/vector, color, canvas/SVG/WebGL y animación; faltan visión humana,
  dispositivos de salida, formatos de imagen en detalle, muestreo/cuantización
  y los 11 KUs de KA Core (renderizado, modelado, sombreado, simulación,
  inmersión, interacción, imagen, física, etc.).
- **SPD (Plataformas especializadas):** solo se cubre web estática, canvas,
  DOM y accesibilidad; faltan móvil, robótica, embebidos, juegos y
  sensores/actuadores, con sus restricciones de recursos y APIs.

## 7. Relación con los criterios de `informatica.md`

El diseño de la disciplina fija en `informatica.md` §6 ocho condiciones para
declarar «Informática completa». Estado actual:

- **Cumplido en parte:** las 12 áreas de núcleo y las introductorias tienen
  ficha de disciplina en estado `verificado`; existen 13 prácticas, 4 proyectos
  (3 de nivel y el integrador), el grafo no tiene ciclos y las validaciones
  automáticas están en verde. Las cinco áreas que no tenían práctica dedicada
  (FPL, MSF, AR, SEC y PDC) ya cuentan con una:
  `practica-automatizacion-shell` (FPL),
  `practica-probabilidad-y-estadistica` (MSF),
  `practica-logica-digital` (AR/SF),
  `practica-criptografia-modular` (SEC) y
  `practica-paralelismo-con-hilos` (FPL/PDC/OS). La pertinencia de cada
  práctica queda sujeta a la revisión por persona competente.
- **No cumplido:** «la matriz de cobertura contra CS2023 no tiene huecos
  inexplicados». Esta auditoría ya explica los huecos y no quedan KUs
  ausentes, pero 68 de los 85 KUs del CS Core siguen parciales.
- **Pendiente:** revisión por persona competente y prueba con estudiantes.

Por tanto, **el sitio debe seguir mostrando «en construcción»** y el mapa
`informatica-mapa` conserva `estado: propuesta`. La auditoría no cambia el
estado de las fichas ni convierte el piloto en formación completa.

## 8. Veredicto

**No cumple todavía el criterio de «Informática completa».** El piloto de 66
artículos es una base amplia y honesta de introducción a la informática, con
13 prácticas y 4 proyectos que cubren programación, algoritmos básicos,
sistemas, arquitectura, redes, bases de datos, seguridad práctica, ingeniería
de software y ética. Frente al CS Core de CS2023:

- **17 de 85 KUs** están cubiertos;
- **68** son parciales y **0** están ausentes (antes 3/70/12);
- las fichas de Matemáticas y Filosofía apoyan KUs de MSF y SEP, pero el
  resto de áreas depende todavía de contenido pendiente;
- varias áreas dependen de contenido fuera del CS Core (KA Core/Non-core) que
  tampoco se desarrolla.

Es una **evaluación de escritorio** basada en el texto publicado del CS2023 y
en el contenido local del piloto; no sustituye la revisión de una persona
competente, la prueba con estudiantes ni una eventual evaluación externa.

## 9. Plan de remediación priorizado

La segunda pasada cerró las ausencias del CS Core y sumó práctica dedicada en
las cinco áreas que faltaban. El objetivo de salida sigue siendo que los **85
KUs CS Core** estén al menos en `Cubierta` (con evidencia y práctica cuando
aplique), o que cualquier exclusión se justifique por escrito si el diseño
cambia de alcance.

1. **R1 — Completar fundamentos algorítmicos y discretos:** autómatas de pila,
   no determinismo y pumping lemma (AL-Models); voraces, programación dinámica,
   vuelta atrás, A*, compromisos espacio-tiempo (AL-Strategies); Ω/Θ, P/NP,
   NP-completos y reducciones (AL-Complexity); listas enlazadas, montículos,
   AVL/rojo-negro, Dijkstra, Prim y Kruskal (AL-Foundational); demostraciones
   por inducción/contradicción, conteo y cardinalidad (MSF-Discrete).
2. **R2 — Lenguajes, sistemas y paralelismo:** OOP avanzada, funcional, tipos,
   traducción (ambigüedad/JIT), dirigido por eventos y monitores/data-parallel
   (FPL); SIMD/Flynn/multicore, mapeo y reemplazo de caché y punto fijo (AR);
   flip-flops, circuitos secuenciales, rendimiento y métodos de diseño (SF);
   diseño de SO, virtualización, spin-locks y protección (OS); comunicación,
   coordinación, evaluación formal y algoritmos paralelos (PDC); autenticación,
   programación segura, criptosistemas clásicos y ingeniería de seguridad (SEC).
3. **R3 — Datos, redes y software:** internos del gestor, NoSQL/distribuido y
   escala (DM); organización de Internet, P2P/nube/edge, colas y movilidad (NC);
   contratos, V&V, objetivos de prueba, DAMP/DRY, arquitecturas y trabajo en
   equipo (SE); cadenas, APIs/bibliotecas, IDE/depurador y plagio (SDF).
4. **R4 — Sociedad, interacción, gráficos, IA y plataformas:** contexto social,
   ética profesional, propiedad intelectual, privacidad, comunicación y DEIA
   (SEP); investigación de usuarios, evaluación y prototipado (HCI); visión
   humana, formatos, renderizado y modelado (GIT); búsqueda, KRR y ML completo
   (AI); móvil, embebidos, robótica y juegos (SPD).

Cada fase debe terminar con: matriz actualizada, prácticas/proyectos asociados,
validaciones verdes y una nota de qué cambió. La declaración «completa» sigue
bloqueada hasta cerrar los huecos, pasar la revisión competente y probar con
estudiantes.

## 10. Límites de esta auditoría

- Es una auditoría **de escritorio** hecha con la versión final de CS2023 y el
  contenido local del 2026-12-29; no es una evaluación oficial de ACM/IEEE-CS.
- La clasificación es **por artículo**: no se auditó lección por lección ni se
  midió el tiempo de estudio; una ficha extensa puede cubrir varios temas y una
  mención aislada no cuenta como cobertura.
- Para MSF y SEP se usaron fichas de Matemáticas y Filosofía como apoyo; se
  indica en cada fila y no implica que toda la disciplina de Informática las
  incluya en su ruta.
- Las búsquedas de términos sirven como evidencia de apoyo, no como prueba
  definitiva: podrían existir sinónimos no detectados.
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
   de `informatica.md` §6, incluida la revisión humana.
