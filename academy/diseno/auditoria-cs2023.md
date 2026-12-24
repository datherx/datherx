# Auditoría CS2023 del piloto de Informática

> **Fecha de auditoría:** 2026-12-23.
> **Alcance:** auditoría de escritorio de los 53 artículos del piloto local de
> Informática (34 fichas de disciplina, 9 prácticas, 4 proyectos, 4 casos, 1
> conexión y 1 mapa) contra el **CS Core** de *Computer Science Curricula 2023
> (CS2023)*. El resto de DatherX Academia (79 fichas en 12 materias en local;
> publicación vigente: 71 fichas en 8 materias) no forma parte de esta auditoría.
> **Naturaleza:** documento de diseño interno; no se renderiza en el sitio y no
> sustituye una revisión por persona competente ni una prueba con estudiantes.
> Tampoco es una certificación ni una acreditación.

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
4. **Revisión contra el piloto:** se leyeron los textos CS Core completos de los
   85 KUs y se contrastaron con el cuerpo y los metadatos de las 53 fichas de
   Informática (frontmatter, objetivos, secciones, ejemplos, límites). Se
   hicieron búsquedas de términos de control para confirmar ausencias
   (`autómata`, `BNF`, `invariante`, `P vs NP`, `greedy`, `backtracking`,
   `DAG`, `async`, `await`, `RAID`, `forense`, `malware`, `phishing`, `PII`,
   `diversidad`, `sostenibilidad`, `e-waste`, `entrevista`, `sumativ`,
   `depurador`, `plagio`, entre otros).
5. **Evidencia:** cada fila de la matriz cita los slugs de las fichas o
   prácticas que sostienen el veredicto; en el sitio público cada slug
   corresponde a `/datherx/academy/<slug>.html`.

## 3. Resultado global

De los **85 KUs con CS Core**:

- **3 Cubierta:** DM-Modeling, DM-Querying y
  SDF-Algorithms.
- **70 Parcial:** hay base real, pero falta al menos un
  tema sustantivo del KU.
- **12 Ausente:** AI-KRR, AL-Models, AR-IO, DM-Data,
  MSF-Probability, MSF-Statistics, MSF-Linear, PDC-Programs, SEP-History,
  SEP-Sustainability, SEP-Security y SF-Reliability.
- **77 KUs fuera del CS Core:** no suman cobertura; se documentan
  aparte.

Ninguna de las 17 áreas de conocimiento alcanza cobertura completa de su CS
Core. La siguiente tabla resume el estado por área:

| Área | KUs totales | KUs CS Core | Cubierta | Parcial | Ausente | Fuera del CS Core |
|---|---:|---:|---:|---:|---:|---:|
| AI | 12 | 5 | 0 | 4 | 1 | 7 |
| AL | 5 | 5 | 0 | 4 | 1 | 0 |
| AR | 11 | 4 | 0 | 3 | 1 | 7 |
| DM | 13 | 7 | 2 | 4 | 1 | 6 |
| FPL | 22 | 8 | 0 | 8 | 0 | 14 |
| GIT | 12 | 1 | 0 | 1 | 0 | 11 |
| HCI | 6 | 6 | 0 | 6 | 0 | 0 |
| MSF | 5 | 4 | 0 | 1 | 3 | 1 |
| NC | 8 | 2 | 0 | 2 | 0 | 6 |
| OS | 14 | 4 | 0 | 4 | 0 | 10 |
| PDC | 5 | 5 | 0 | 4 | 1 | 0 |
| SDF | 5 | 5 | 1 | 4 | 0 | 0 |
| SE | 9 | 5 | 0 | 5 | 0 | 4 |
| SEC | 7 | 5 | 0 | 5 | 0 | 2 |
| SEP | 11 | 10 | 0 | 7 | 3 | 1 |
| SF | 9 | 8 | 0 | 7 | 1 | 1 |
| SPD | 8 | 1 | 0 | 1 | 0 | 7 |
| **Total** | **162** | **85** | **3** | **70** | **12** | **77** |

**Lectura rápida:** el piloto es más fuerte en los fundamentos de programación
y algoritmos básicos (SDF), en consulta y modelado relacional (DM) y en algunas
prácticas de ingeniería; es más débil en fundamentos matemáticos (MSF),
modelos formales de algoritmos (AL-Models), arquitectura de E/S (AR-IO),
fundamentos de sistemas (SF) y sociedad/historia/sostenibilidad (SEP). Las
áreas con más KUs fuera del CS Core (FPL, GIT, OS, SPD, AI, AR) muestran
además que el piloto apenas roza su profundidad de KA Core.

## 4. Matriz de los 85 KUs CS Core

`Cubierta` / `Parcial` / `Ausente`; la columna «Hueco principal» documenta lo
que falta para no maquillar el veredicto. Las fichas citadas son evidencia
directa del piloto local (todas las de disciplina están en estado `verificado`
salvo el mapa, que es `propuesta`).

| Área | KU | Veredicto | Evidencia (fichas) | Hueco principal |
|---|---|---|---|---|
| **AI** | | | | |
| AI | AI-Introduction — Fundamental Issues | Parcial | `inteligencia-artificial-fundamentos` | Cubre definición, ejemplos y límites de la IA; faltan agentes, prueba de Turing, características del problema y tipos de agentes. |
| AI | AI-Search | Parcial | `arboles-y-grafos` | Solo recorridos BFS/DFS como exploración de grafos; faltan espacio de estados, búsqueda con costo uniforme, heurísticas, A* y complejidad. |
| AI | AI-KRR — Fundamental Knowledge Representation and Reasoning | Ausente | — | Sin representación simbólica o lógica, redes bayesianas ni inferencia; solo datos y características para aprendizaje supervisado. |
| AI | AI-ML — Machine Learning | Parcial | `inteligencia-artificial-fundamentos` | Cubre aprendizaje supervisado, k-NN, métricas, sobreajuste y sesgo; faltan RL, no free lunch, valores faltantes, codificación, redes neuronales y regularización. |
| AI | AI-SEP — Applications and Societal Impact | Parcial | `inteligencia-artificial-fundamentos`, `etica-licencias-y-profesion` | Cubre sesgos, privacidad, responsabilidad, IA generativa y modelos de lenguaje; faltan una aplicación concreta formulada y evaluada, limpieza de datos, confianza y autonomía humana. |
| **AL** | | | | |
| AL | AL-Foundational — Foundational Data Structures and Algorithms | Parcial | `colecciones-basicas`, `listas-pilas-y-colas`, `tablas-hash`, `arboles-y-grafos`, `busqueda-y-ordenamiento`, `practica-estructuras`, `proyecto-nivel-2` | Cubre arreglos, listas, pilas, colas, hash, árboles BST, grafos, conjuntos, búsqueda y ordenamiento; faltan listas enlazadas, cola de prioridad con montículo, árboles balanceados (AVL/rojo-negro), Dijkstra, Prim y Kruskal. |
| AL | AL-Strategies — Algorithmic Strategies | Parcial | `busqueda-y-ordenamiento`, `recursion`, `practica-complejidad` | Cubre fuerza bruta, disminución y conquista, dividir y vencer (merge sort) e iteración frente a recursión; faltan voraces, transformar y vencer, programación dinámica, vuelta atrás, A* y compromisos espacio-tiempo. |
| AL | AL-Complexity | Parcial | `complejidad-algoritmica`, `practica-complejidad` | Cubre Big-O, clases comunes, complejidad espacial y medición empírica; faltan Ω/Θ formales, P/NP/NP-completos y reducciones. |
| AL | AL-Models — Computational Models and Formal Languages | Ausente | — | Sin autómatas, gramáticas, jerarquía de Chomsky, máquina de Turing, decidibilidad ni invariantes formales. |
| AL | AL-SEP — Society, Ethics, and the Profession | Parcial | `inteligencia-artificial-fundamentos`, `etica-licencias-y-profesion`, `seguridad-en-sistemas` | Cubre sesgo algorítmico, ética y seguridad de forma general; faltan justicia algorítmica desarrollada, privacidad diferencial, rendición de cuentas y sostenibilidad. |
| **AR** | | | | |
| AR | AR-Representation — Machine-Level Data Representation | Parcial | `representacion-de-datos`, `arquitectura-de-computadoras` | Cubre bits, bases, enteros con signo, complemento a dos, punto flotante, texto/UTF, arreglos e imágenes; faltan historia de la arquitectura y punto fijo. |
| AR | AR-Assembly — Assembly Level Machine Organization | Parcial | `arquitectura-de-computadoras` | Cubre von Neumann, ciclo de instrucción y base de ensamblador; faltan SIMD/MIMD, taxonomía de Flynn y organización multiprocesador/multicore. |
| AR | AR-Memory — Memory Hierarchy | Parcial | `arquitectura-de-computadoras`, `memoria-virtual-y-sistemas-de-archivos` | Cubre jerarquía, localidad, latencias, caché como concepto y memoria virtual; faltan mapeo de direcciones, bloques, reemplazo, prefetch, coherencia, memoria persistente y ECC/compresión. |
| AR | AR-IO — Interfacing and Communication | Ausente | — | Solo se mencionan buses y llamadas read/write; sin E/S programada, interrupciones vectorizadas, almacenamiento externo, protocolos de bus ni DMA. |
| **DM** | | | | |
| DM | DM-Data — The Role of Data and the Data Life Cycle | Ausente | — | No se desarrolla el ciclo de vida de los datos; solo se mencionan retención y eliminación al hablar de privacidad. |
| DM | DM-Core — Core Database System Concepts | Parcial | `bases-de-datos-relacionales`, `practica-sql` | Cubre propósito, transacciones, normalización, SQL declarativo e índices; faltan componentes internos del gestor, independencia de datos, NoSQL/MapReduce, CRUD, distribuido y datos no estructurados. |
| DM | DM-Modeling — Data Modeling | Cubierta | `bases-de-datos-relacionales`, `ingenieria-de-software` | Modela un problema de biblioteca en entidades y tablas, explica el modelo relacional, llaves y normalización. |
| DM | DM-Relational — Relational Databases | Parcial | `bases-de-datos-relacionales`, `practica-sql` | Cubre integridad de entidad y referencial, llaves primarias/foráneas, restricciones y diseño; faltan claves candidatas y superclaves explícitas. |
| DM | DM-Querying — Query Construction | Cubierta | `bases-de-datos-relacionales`, `practica-sql` | SQL interactivo con sqlite3 y ejecución programática desde Python con parámetros; cubre filtros, uniones, agrupación y subconsultas básicas. |
| DM | DM-Security — Data Security and Privacy | Parcial | `seguridad-en-sistemas`, `bases-de-datos-relacionales`, `etica-licencias-y-profesion` | Cubre inyección SQL, validación, secretos, permisos y privacidad; falta distinguir explícitamente seguridad y privacidad de datos y tratar PII como concepto propio. |
| DM | DM-SEP — Society, Ethics, and the Profession | Parcial | `etica-licencias-y-profesion` | Cubre privacidad desde el diseño, retención y usos previstos/no previstos; faltan problemas de escala, propiedad/custodia de datos y anonimato como tema propio. |
| **FPL** | | | | |
| FPL | FPL-OOP — Object-Oriented Programming | Parcial | `paradigmas-de-programacion` | Cubre clases, objetos, encapsulación, herencia y polimorfismo básicos; faltan despacho dinámico, herencia múltiple, excepciones, interfaces/traits, composición frente a herencia y subtipado. |
| FPL | FPL-Functional — Functional Programming | Parcial | `paradigmas-de-programacion`, `recursion` | Cubre estilo funcional, funciones de orden superior y comparación de paradigmas; faltan algoritmos sin estado mutable y comparación de protección de datos entre enfoques. |
| FPL | FPL-Scripting — Shell Scripting | Parcial | `terminal-y-archivos`, `practica-terminal-segura`, `compilacion-despliegue-y-ci` | Cubre terminal, tuberías, redirección y un script básico de tareas; faltan scripts de automatización y procesamiento de texto desarrollados. |
| FPL | FPL-Event-Driven — Event-Driven and Reactive Programming | Parcial | `graficos-e-interaccion`, `practica-accesibilidad-web`, `http-y-web-estatica` | Usa manejadores de eventos, DOM y requestAnimationFrame; falta examinar por qué el estilo dirigido por eventos es natural y modelos reactivos. |
| FPL | FPL-Parallel — Parallel and Distributed Computing | Parcial | `concurrencia-y-paralelismo`, `proyecto-nivel-3` | Cubre hilos, condiciones de carrera, candados, memoria compartida frente a mensajes y sistemas distribuidos; faltan consistencia secuencial explícita, actores, futuros, monitores, data-parallel y protocolos de mensajes. |
| FPL | FPL-Types — Type Systems | Parcial | `primer-programa-python`, `funciones-y-modularidad`, `lenguajes-y-compilacion`, `representacion-de-datos` | Cubre tipos primitivos, errores de tipo y algo de estático/dinámico; faltan sistemas de tipos, valores de tipos compuestos, propiedades estáticas frente a dinámicas y un ejemplo que no type-checkea. |
| FPL | FPL-Systems — Systems Execution and Memory Model | Parcial | `memoria-y-punteros-en-c`, `memoria-virtual-y-sistemas-de-archivos`, `recursion` | Cubre pila, montículo, recursión, fugas y punteros colgantes; faltan secciones de texto/global y explicación de ejecución de abstracciones de control. |
| FPL | FPL-Translation — Language Translation and Execution | Parcial | `lenguajes-y-compilacion`, `compilacion-despliegue-y-ci` | Cubre lexer, parser, AST, intérprete/bytecode, compilación y enlace; faltan BNF/EBNF, árboles de parseo formales, ambigüedad desarrollada y JIT. |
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
| MSF | MSF-Discrete — Discrete Mathematics | Parcial | `colecciones-basicas`, `arboles-y-grafos`, `complejidad-algoritmica`, `recursion` | Cubre conjuntos, grafos, notación asintótica y definiciones recursivas; faltan demostraciones (inducción, contradicción), conteo, aritmética modular, lógica y cardinalidad. |
| MSF | MSF-Probability | Ausente | — | Sin espacios muestrales, probabilidad condicional, Bayes, variables aleatorias ni distribuciones. |
| MSF | MSF-Statistics | Ausente | — | Solo métricas de clasificación y partición train/test en la ficha de IA; sin población/muestra, estimación, varianza ni intervalos de confianza. |
| MSF | MSF-Linear — Linear Algebra | Ausente | — | Sin vectores, operaciones matriciales ni interpretación de Ax=b; las matrices solo aparecen como arreglos o imágenes. |
| **NC** | | | | |
| NC | NC-Fundamentals | Parcial | `redes-tcp-ip`, `practica-red-local` | Cubre capas, encapsulación, IP, puertos, DNS, TCP/UDP y diagnóstico; faltan organización de Internet (ISP/AS/CDN), conmutación, principios de capas, elementos de red y colas/congestión. |
| NC | NC-Applications — Networked Applications | Parcial | `redes-tcp-ip`, `http-y-web-estatica`, `practica-red-local` | Cubre DNS/URI, cliente-servidor, HTTP y sockets TCP/UDP; faltan P2P, nube, edge/fog y diversidad de demandas (latencia, ancho de banda, pérdida). |
| **OS** | | | | |
| OS | OS-Purpose — Role and Purpose of Operating Systems | Parcial | `sistemas-operativos-procesos`, `arranque-de-un-sistema`, `seguridad-en-sistemas` | Cubre mediación, procesos, interfaces, persistencia y arranque; faltan funciones especializadas (embebidos, servidores), compromisos de diseño y preocupación transversal de seguridad. |
| OS | OS-Principles — Principles of Operating System | Parcial | `sistemas-operativos-procesos`, `memoria-virtual-y-sistemas-de-archivos`, `seguridad-en-sistemas` | Cubre abstracciones, llamadas al sistema y protección; el cambio de contexto solo se menciona; faltan enfoques de diseño (monolítico, capas, microkernel), evolución hardware-SO e interrupciones. |
| OS | OS-Concurrency | Parcial | `concurrencia-y-paralelismo`, `sistemas-operativos-procesos` | Cubre hilos, regiones críticas, candados, interbloqueos e inanición; faltan spin-locks, reentrancia, multiprocesador frente a multihilo y papel de las interrupciones. |
| OS | OS-Protection — Protection and Safety | Parcial | `seguridad-en-sistemas`, `memoria-virtual-y-sistemas-de-archivos`, `sistemas-operativos-procesos` | Cubre permisos, aislamiento, mínimo privilegio y modelo de amenazas; faltan ataques a la planificación, vulnerabilidades reales de SO y estrategias de mitigación/backups. |
| **PDC** | | | | |
| PDC | PDC-Programs | Ausente | — | Sin DAG de paralelización ni explicación de por qué consistencia y tolerancia a fallos no surgen en programas secuenciales. |
| PDC | PDC-Communication | Parcial | `concurrencia-y-paralelismo`, `redes-tcp-ip`, `practica-red-local` | Cubre memoria compartida, mensajes y sockets; faltan MPI, RPC, heterogeneidad, almacenes de datos, jerarquías de memoria y coherencia. |
| PDC | PDC-Coordination | Parcial | `concurrencia-y-paralelismo` | Cubre candados, exclusión mutua e interbloqueos; faltan barreras/joins, productor-consumidor, operaciones atómicas, polling/retry/backoff, construcciones reactivas y granularidad de candados. |
| PDC | PDC-Evaluation | Parcial | `concurrencia-y-paralelismo` | Cubre condiciones de carrera, atomicidad e interbloqueos/inanición; faltan lógica temporal safety/liveness, métricas de rendimiento, impacto de decisiones y escalabilidad/Amdahl. |
| PDC | PDC-Algorithms | Parcial | `practica-red-local`, `concurrencia-y-paralelismo`, `proyecto-nivel-3` | Cubre hilos, candados y sockets en ejercicios; faltan map/reduce, barreras, RPC y dominios (GPU/SIMD, clúster, nube). |
| **SDF** | | | | |
| SDF | SDF-Fundamentals — Fundamental Programming Concepts and Practices | Parcial | `primer-programa-python`, `control-de-flujo`, `funciones-y-modularidad`, `colecciones-basicas`, `recursion`, `pruebas-de-software`, `documentacion-y-colaboracion` | Cubre variables, tipos, expresiones, flujo, funciones, alcance, colecciones, recursión, errores y documentación; faltan E/S de archivos y APIs, bibliotecas y depuración. |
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
| SEC | SEC-Foundations | Parcial | `seguridad-en-sistemas`, `memoria-virtual-y-sistemas-de-archivos`, `etica-licencias-y-profesion` | Cubre modelo de amenazas, mínimo privilegio, defensa en profundidad, permisos e inyección; faltan DoS/DDoS, autenticación/autorización desarrollada, zero trust, fail-safe defaults, open design e impacto de IA. |
| SEC | SEC-SEP — Society, Ethics, and the Profession | Parcial | `etica-licencias-y-profesion`, `seguridad-en-sistemas` | Cubre privacidad, responsabilidad y divulgación responsable; faltan leyes y regulaciones aplicables, impacto social de fallos y hacking ético desarrollado. |
| SEC | SEC-Coding — Secure Coding | Parcial | `seguridad-en-sistemas`, `memoria-y-punteros-en-c`, `concurrencia-y-paralelismo` | Cubre inyección SQL, XSS, validación, errores de memoria en C y carreras; faltan seguridad de tipos y desbordamientos de enteros/stack smashing sistemáticos. |
| SEC | SEC-Crypto — Cryptography | Parcial | `seguridad-en-sistemas`, `etica-licencias-y-profesion` | Cubre hash, cifrado simétrico/asimétrico, KDF, TLS y comparación en tiempo constante; faltan matemáticas (modular, campos, número primo), criptosistemas clásicos y análisis criptográfico. |
| SEC | SEC-Engineering — Security Analysis, Design, and Engineering | Parcial | `seguridad-en-sistemas`, `proyecto-integrador-informatica`, `etica-licencias-y-profesion` | Cubre modelo de amenazas, riesgo, defensa en profundidad y mínimo privilegio; faltan metas de ingeniería de privacidad, análisis situacional formal y tradeoffs tiempo/costo/riesgo/ROI. |
| **SEP** | | | | |
| SEP | SEP-Context — Social Context | Parcial | `etica-licencias-y-profesion`, `inteligencia-artificial-fundamentos`, `hci-y-accesibilidad` | Cubre impacto social, IA, sesgos y accesibilidad; faltan redes sociales, vida cívica, biometría y bienestar individual. |
| SEP | SEP-Ethical-Analysis — Methods for Ethical Analysis | Parcial | `etica-licencias-y-profesion` | Cubre contraste ética/ley, preguntas prácticas y código ACM; faltan teorías éticas, falacias, papel de la cultura y método de análisis. |
| SEP | SEP-Professional-Ethics — Professional Ethics | Parcial | `etica-licencias-y-profesion` | Cubre código ACM, responsabilidad, honestidad, límites y privacidad; faltan certificación, actualización profesional, mentoría, responsabilidad fiduciaria y otros códigos. |
| SEP | SEP-IP — Intellectual Property | Parcial | `etica-licencias-y-profesion`, `documentacion-y-colaboracion`, `compilacion-despliegue-y-ci` | Cubre licencias permisivas/copyleft/contenido, compatibilidad, patentes, atribución y autoría con IA; faltan bases legales de la propiedad intelectual, IDIP y plagio/integridad académica como tema explícito. |
| SEP | SEP-Privacy — Privacy and Civil Liberties | Parcial | `etica-licencias-y-profesion`, `seguridad-en-sistemas` | Cubre minimización, finalidad, retención, anonimización y transparencia; faltan anonimato/seudonimato, privacidad diferencial, cifrado extremo a extremo y libertades civiles. |
| SEP | SEP-Communication | Parcial | `documentacion-y-colaboracion`, `control-de-versiones` | Cubre comunicación escrita técnica (README, docstrings, commits, revisión); faltan comunicación oral, stakeholders, conflicto, accesibilidad para audiencias y competencia cultural. |
| SEP | SEP-Sustainability | Ausente | — | Sin impactos ambientales/sociales/culturales, e-waste, huella de carbono, eficiencia energética ni lineamientos de sostenibilidad. |
| SEP | SEP-History — Computing History | Ausente | — | Sin historia de la computación (hardware, software, personas) ni su relación con el presente. |
| SEP | SEP-Security — Security Policies, Laws and Computer Crimes | Ausente | — | Solo se roza la divulgación responsable y el marco legal en ética; sin crímenes informáticos, malware, ingeniería social, fraude ni infraestructura crítica. |
| SEP | SEP-DEIA — Diversity, Equity, Inclusion, and Accessibility | Parcial | `hci-y-accesibilidad`, `practica-accesibilidad-web`, `etica-licencias-y-profesion` | Cubre accesibilidad e inclusión desde el diseño; faltan identidad, equipos diversos, lenguaje inclusivo, comportamientos inclusivos y influencia profesional. |
| **SF** | | | | |
| SF | SF-Overview — Overview of Computer Systems | Parcial | `arquitectura-de-computadoras`, `sistemas-operativos-procesos`, `arranque-de-un-sistema` | Cubre bloques del modelo von Neumann, abstracciones y relación SO/aplicación; faltan compuertas/flip-flops, lógica y minimización, pipeline y escalamiento. |
| SF | SF-Foundations — Basic Concepts | Parcial | `concurrencia-y-paralelismo`, `representacion-de-datos` | Cubre procesamiento secuencial frente a paralelo y representación digital; faltan lógica booleana, compuertas, relojes, máquinas de estados finitos y circuitos. |
| SF | SF-Resource — Resource Management | Parcial | `sistemas-operativos-procesos`, `concurrencia-y-paralelismo` | Cubre planificación de CPU por turnos/prioridad y recursos compartidos; faltan tipos de recursos (memoria, disco, red) y algoritmos de asignación justos/apropiativos. |
| SF | SF-Performance — System Performance | Parcial | `arquitectura-de-computadoras`, `complejidad-algoritmica` | Cubre jerarquía de memoria, latencias por orden de magnitud, localidad y Big-O; faltan efectos de caché y coherencia, y análisis de rendimiento del sistema. |
| SF | SF-Evaluation — Performance Evaluation | Parcial | `complejidad-algoritmica` | Cubre orden de magnitud (Big-O); faltan figuras de mérito, benchmarks, CPI y ley de Amdahl. |
| SF | SF-Reliability — System Reliability | Ausente | — | Solo hay integridad de bitácora con SHA-256 y menciones aisladas de respaldo; sin fallos/errores, disponibilidad, redundancia, ECC/CRC/RAID ni replicación. |
| SF | SF-Security — System Security | Parcial | `seguridad-en-sistemas`, `etica-licencias-y-profesion` | Cubre amenazas, inyección, TLS, criptografía práctica y defensa en profundidad; faltan malware, ataques de red y mecanismos del sistema operativo. |
| SF | SF-Design — System Design | Parcial | `ingenieria-de-software`, `seguridad-en-sistemas`, `concurrencia-y-paralelismo` | Cubre criterios de diseño, separación de responsabilidades, seguridad e inanición/interbloqueo; faltan liveness/safety, robustez y escalabilidad explícitas. |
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
| AI | AI-LRR — Logical Representation and Reasoning | Non-core | — |
| AI | AI-Probability — Probabilistic Representation and Reasoning | Non-core | — |
| AI | AI-Planning | Non-core | — |
| AI | AI-Agents — Agents and Cognitive Systems | Non-core | — |
| AI | AI-NLP — Natural Language Processing | Non-core | Mención de modelos de lenguaje e IA generativa (`inteligencia-artificial-fundamentos`) |
| AI | AI-Robotics | Non-core | — |
| AI | AI-Vision — Perception and Computer Vision | Non-core | — |
| **AR** | | | |
| AR | AR-Logic — Digital Logic and Digital Systems | KA Core | Solo representación de bits y CPU/ALU como bloques; sin compuertas ni lógica digital (`representacion-de-datos`, `arquitectura-de-computadoras`) |
| AR | AR-Organization — Functional Organization | KA Core | Von Neumann, registros, ciclo de instrucción y ALU (`arquitectura-de-computadoras`) |
| AR | AR-Performance-Energy — Performance and Energy Efficiency | KA Core | Jerarquía de memoria, latencias y mediciones empíricas; sin métricas de energía (`arquitectura-de-computadoras`, `complejidad-algoritmica`) |
| AR | AR-Heterogeneity — Heterogeneous Architectures | KA Core | Menciones de hilos/procesos y GPU como contexto; sin SIMD, aceleradores ni memoria heterogénea (`concurrencia-y-paralelismo`) |
| AR | AR-Security — Secure Processor Architectures | KA Core | Permisos, aislamiento, arranque seguro y jerarquía de privilegios (`seguridad-en-sistemas`, `memoria-virtual-y-sistemas-de-archivos`, `arranque-de-un-sistema`) |
| AR | AR-Quantum — Quantum Architectures | KA Core | — |
| AR | AR-SEP — Sustainability Issues | Non-core | — |
| **DM** | | | |
| DM | DM-Processing — Query Processing | KA Core | Índice y plan de consulta con EXPLAIN QUERY PLAN (`bases-de-datos-relacionales`, `practica-sql`) |
| DM | DM-Internals — DBMS Internals | KA Core + Non-core | Transacciones ACID, índices y SQLite como gestor (`bases-de-datos-relacionales`, `practica-sql`) |
| DM | DM-NoSQL — NoSQL Systems | KA Core + Non-core | — |
| DM | DM-Analytics — Data Analytics | KA Core | Métricas y evaluación de modelos en IA; sin analítica de datos (`inteligencia-artificial-fundamentos`) |
| DM | DM-Distributed — Distributed Databases/Cloud Computing | Non-core | Mención de CAP, replicación y consenso en concurrencia; sin bases distribuidas (`concurrencia-y-paralelismo`) |
| DM | DM-Unstructured — Semi-structured and Unstructured Databases | Non-core | — |
| **FPL** | | | |
| FPL | FPL-Logic — Logic Programming | KA Core + Non-core | — |
| FPL | FPL-Aspect — Aspect-Oriented Programming | Non-core | — |
| FPL | FPL-Abstraction — Program Abstraction and Representation | KA Core + Non-core | Funciones, modularidad y comparación de paradigmas (`funciones-y-modularidad`, `paradigmas-de-programacion`) |
| FPL | FPL-Syntax — Syntax Analysis | Non-core | Lexer, parser, gramática y AST; sin análisis sintáctico formal (`lenguajes-y-compilacion`) |
| FPL | FPL-Semantics — Compiler Semantic Analysis | Non-core | Análisis semántico y errores de sintaxis; sin semántica formal (`lenguajes-y-compilacion`) |
| FPL | FPL-Analysis — Program Analysis and Analyzers | Non-core | Advertencias del compilador, ASan, UBSan, Valgrind y pruebas (`memoria-y-punteros-en-c`, `pruebas-de-software`) |
| FPL | FPL-Code — Code Generation | Non-core | Compilación en C, enlace y artefacto reproducible (`lenguajes-y-compilacion`, `compilacion-despliegue-y-ci`) |
| FPL | FPL-Run-Time — Run-time Behavior and Systems | Non-core | Intérprete/bytecode, pila, montículo y errores en tiempo de ejecución (`lenguajes-y-compilacion`, `memoria-y-punteros-en-c`) |
| FPL | FPL-Constructs — Advanced Programming Constructs | Non-core | Funciones de orden superior y colecciones; sin construcciones avanzadas (`paradigmas-de-programacion`, `colecciones-basicas`) |
| FPL | FPL-Pragmatics — Language Pragmatics | Non-core | Comparación Python/C y de paradigmas; sin pragmática de lenguajes (`paradigmas-de-programacion`, `lenguajes-y-compilacion`) |
| FPL | FPL-Formalism — Formal Semantics | Non-core | — |
| FPL | FPL-Methodologies — Formal Development Methodologies | Non-core | — |
| FPL | FPL-Design — Design Principles of Programming Languages | Non-core | Comparación de paradigmas e interpretación/compilación; sin diseño de lenguajes (`paradigmas-de-programacion`, `lenguajes-y-compilacion`) |
| FPL | FPL-SEP — Society, Ethics, and the Profession | Non-core | — |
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
| GIT | GIT-SEP — Society, Ethics, and the Profession | KA Core | Propiedad intelectual, privacidad y ética en gráficos/IA; mención de riesgo (`etica-licencias-y-profesion`, `graficos-e-interaccion`) |
| **MSF** | | | |
| MSF | MSF-Calculus | KA Core | — |
| **NC** | | | |
| NC | NC-Reliability — Reliability Support | KA Core | TCP confiable y control de flujo; integridad con SHA-256 en bitácora (`redes-tcp-ip`, `proyecto-nivel-3`) |
| NC | NC-Routing — Routing and Forwarding | KA Core | Diagnóstico por capas con ip/ss/curl; sin protocolos de enrutamiento (`redes-tcp-ip`, `practica-red-local`) |
| NC | NC-SingleHop — Single Hop Communication | KA Core | Encapsulación y capa de enlace; sin comunicación de un salto en detalle (`redes-tcp-ip`) |
| NC | NC-Security — Network Security | KA Core | TLS/HTTPS, permisos y validación; sin seguridad de red específica (`seguridad-en-sistemas`, `redes-tcp-ip`) |
| NC | NC-Mobility | KA Core | — |
| NC | NC-Emerging — Emerging Topics | KA Core | — |
| **OS** | | | |
| OS | OS-Scheduling | KA Core | Planificación de CPU por turnos y prioridad (`sistemas-operativos-procesos`) |
| OS | OS-Process — Process Model | KA Core | Procesos, estados, fork/wait/exec, zombis, hilos y llamadas al sistema (`sistemas-operativos-procesos`) |
| OS | OS-Memory — Memory Management | KA Core | Pila, montículo, mmap, memoria virtual y páginas (`memoria-virtual-y-sistemas-de-archivos`, `memoria-y-punteros-en-c`) |
| OS | OS-Devices — Device management | KA Core | Buses, E/S y llamadas read/write; sin gestión de dispositivos (`arquitectura-de-computadoras`, `sistemas-operativos-procesos`) |
| OS | OS-Files — File Systems API and Implementation | KA Core | Inodos, bloques, montaje, permisos, umask y flujos estándar (`memoria-virtual-y-sistemas-de-archivos`, `terminal-y-archivos`) |
| OS | OS-Advanced-Files — Advanced File systems | KA Core | Inodos/bloques y montaje; sin journaling, RAID ni volúmenes avanzados (`memoria-virtual-y-sistemas-de-archivos`) |
| OS | OS-Virtualization | KA Core + Non-core | Memoria virtual y menciones de namespaces/contenedores/VMs en seguridad (`memoria-virtual-y-sistemas-de-archivos`, `seguridad-en-sistemas`) |
| OS | OS-Real-time — Real-time and Embedded Systems | KA Core | — |
| OS | OS-Faults — Fault tolerance | KA Core | Integridad de bitácora y respaldos mencionados; sin tolerancia a fallos (`proyecto-nivel-3`, `seguridad-en-sistemas`) |
| OS | OS-SEP — Society, Ethics, and the Profession | KA Core | Ética profesional y seguridad general; sin ética específica de SO (`etica-licencias-y-profesion`) |
| **SE** | | | |
| SE | SE-Requirements — Product Requirements | KA Core + Non-core | Requisitos verificables, trazabilidad, alcance y tabla de requisitos (`ingenieria-de-software`, `proyecto-integrador-informatica`) |
| SE | SE-Refactoring — Refactoring and Code Evolution | KA Core | Deuda técnica, mantenimiento, refactorización y red de pruebas (`ingenieria-de-software`, `pruebas-de-software`, `documentacion-y-colaboracion`) |
| SE | SE-Reliability — Software Reliability | KA Core | Bitácora encadenada, pruebas y respaldos; sin ingeniería de confiabilidad (`proyecto-nivel-3`, `pruebas-de-software`) |
| SE | SE-Formal — Formal Methods | Sin KA/NC | — |
| **SEC** | | | |
| SEC | SEC-Forensics — Digital Forensics | KA Core | Bitácora de auditoría y registro de eventos; sin forense digital (`seguridad-en-sistemas`, `proyecto-nivel-3`) |
| SEC | SEC-Governance — Security Governance | KA Core | Modelo de amenazas, permisos y responsabilidad; sin gobernanza formal (`seguridad-en-sistemas`, `etica-licencias-y-profesion`) |
| **SEP** | | | |
| SEP | SEP-Economies — Economies of Computing | KA Core | — |
| **SF** | | | |
| SF | SF-SEP — Society, Ethics, and the Profession | KA Core | Ética general y responsabilidad profesional; sin dilemas específicos de sistemas (`etica-licencias-y-profesion`) |
| **SPD** | | | |
| SPD | SPD-Web — Web Platforms | KA Core + Non-core | HTTP, sitio estático, publicación, HTML/CSS/JS y accesibilidad web (`http-y-web-estatica`, `practica-accesibilidad-web`, `hci-y-accesibilidad`) |
| SPD | SPD-Mobile — Mobile Platforms | KA Core + Non-core | — |
| SPD | SPD-Robot — Robot Platforms | KA Core | — |
| SPD | SPD-Embedded — Embedded Platforms | KA Core | — |
| SPD | SPD-Game — Game Platforms | KA Core | Canvas, animación e interacción; sin plataformas de juego (`graficos-e-interaccion`) |
| SPD | SPD-Interactive — Interactive Computing Platforms | Non-core | Canvas interactivo, eventos y HCI (`graficos-e-interaccion`, `hci-y-accesibilidad`) |
| SPD | SPD-SEP — Society, Ethics, and the Profession for Specialized Platforms | Non-core | — |

## 6. Huecos críticos por área

- **MSF (Matemáticas y estadística):** casi ausente. Faltan probabilidad
  (espacios muestrales, probabilidad condicional, Bayes, variables aleatorias),
  estadística (población/muestra, estimación, varianza, intervalos) y álgebra
  lineal (vectores, matrices, `Ax=b`); solo se rozan conjuntos, grafos,
  notación asintótica y recursión. Búsquedas de control: `probabilidad` aparece
  2 veces, `estadístic` 0, `álgebra lineal` 0.
- **AL (Fundamentos algorítmicos):** falta el modelo formal (autómatas,
  gramáticas, jerarquía de Chomsky, máquina de Turing, decidibilidad) y buena
  parte de estrategias y complejidad: voraces, vuelta atrás, programación
  dinámica, A*, P/NP/NP-completos y reducciones; en estructuras faltan listas
  enlazadas, montículos, árboles balanceados, Dijkstra, Prim y Kruskal
  (`BNF`:0, `greedy`:0, `backtracking`:0, `P vs NP`:0, `AVL` solo 1 mención).
- **FPL (Lenguajes de programación):** los 8 KUs CS Core quedan parciales.
  Faltan programación orientada a objetos avanzada (despacho dinámico,
  interfaces/traits, subtipado, excepciones), programación funcional sin estado
  mutable, construcción y análisis de lenguajes (BNF, ambigüedad, JIT),
  sistemas de tipos formales, y concurrencia en el lenguaje (consistencia
  secuencial, actores, futuros, monitores, `async`/`await`); tampoco se
  justifica el estilo dirigido por eventos.
- **AR (Arquitectura):** AR-IO está ausente (E/S programada, interrupciones,
  DMA, protocolos de bus, almacenamiento externo); faltan lógica digital y
  taxonomía de Flynn/SIMD/multicore, mapeo y reemplazo de caché, coherencia,
  memoria persistente, ECC y punto fijo.
- **SF (Sistemas):** SF-Reliability ausente (fallos, disponibilidad,
  redundancia, ECC/CRC, RAID, replicación); faltan compuertas, lógica booleana,
  relojes y máquinas de estados finitos, métricas de rendimiento (CPI,
  benchmarks, ley de Amdahl), asignación justa de recursos y seguridad de red.
- **GIT (Gráficos):** el KU CS Core queda parcial con lo básico de
  raster/vector, color, canvas/SVG/WebGL y animación; faltan visión humana,
  dispositivos de salida, formatos de imagen en detalle, muestreo/cuantización
  y los 11 KUs de KA Core (renderizado, modelado, sombreado, simulación,
  inmersión, interacción, imagen, física, etc.).
- **SPD (Plataformas especializadas):** solo se cubre web estática, canvas,
  DOM y accesibilidad; faltan móvil, robótica, embebidos, juegos y
  sensores/actuadores, con sus restricciones de recursos y APIs.
- **DM (Datos):** DM-Data ausente (ciclo de vida de los datos); faltan
  componentes internos del gestor, independencia de datos, NoSQL/MapReduce,
  CRUD, bases distribuidas/en la nube, datos no estructurados, PII como tema
  explícito y diferencias conceptuales entre seguridad y privacidad.
- **NC (Redes):** faltan organización de Internet (ISP, sistemas autónomos,
  CDN), conmutación de circuitos y paquetes, principios de capas, elementos de
  red, colas y congestión; P2P, nube, edge/fog, movilidad y seguridad de red
  específica no se desarrollan.
- **OS (Sistemas operativos):** faltan enfoques de diseño (monolítico,
  microkernel), interrupciones y su papel, virtualización, tiempo real y
  tolerancia a fallos; RAID aparece solo como mención, no hay journaling ni
  estrategias de respaldo desarrolladas; seguridad de procesos y ataques
  específicos al SO quedan superficiales.
- **SEC (Seguridad):** las 5 KUs CS Core quedan parciales; faltan matemáticas
  criptográficas (modular, campos, primalidad), criptosistemas clásicos,
  DoS/DDoS, autenticación/autorización a fondo, seguridad de tipos y
  desbordamientos; forense, gobernanza y malware no aparecen (`forense`:0,
  `malware`:0, `phishing`:0).
- **SE (Ingeniería de software):** las 5 KUs CS Core parciales: faltan
  contratos/pre/postcondiciones/invariantes, verificación y validación como
  conceptos, objetivos de prueba (usabilidad, confiabilidad, conformidad,
  rendimiento, seguridad), DAMP frente a DRY, estrategias de ramas (rebase,
  trunk-based), arquitecturas estándar (MVC, microservicios, pipes-and-filters),
  olores de código, conflicto/roles/procesos de equipo y diversidad. Requisitos,
  refactorización y confiabilidad están fuera del CS Core y solo se rozan.
- **SEP (Sociedad y profesión):** Historia, Sostenibilidad y Seguridad
  (crímenes informáticos) ausentes; faltan teorías éticas y análisis de
  falacias, certificación/mentoría/responsabilidad fiduciaria, anonimato y
  privacidad diferencial, comunicación oral y con stakeholders, conflicto,
  inclusión y diversidad; economía de la computación está fuera del CS Core y
  no se trabaja.
- **HCI (Interacción):** los 6 KUs CS Core parciales; faltan investigación de
  usuarios y entrevistas, evaluación formativa frente a sumativa, prototipado
  y patrones de diseño, marcos legales y tecnologías de apoyo; el diseño
  inclusivo se queda en accesibilidad web.
- **AI (Inteligencia artificial):** AI-KRR ausente; búsqueda sin espacios de
  estados/heurísticas/A*, ML sin refuerzo, valores faltantes, codificación,
  redes neuronales ni regularización; ética de IA sin limpieza de datos,
  confianza y autonomía humana. Los KUs de IA fuera del CS Core (representación
  lógica, probabilidad, planificación, agentes, NLP, robótica, visión) no se
  trabajan.
- **PDC (Paralelo y distribuido):** PDC-Programs ausente; faltan DAG de
  paralelización, lógica temporal de seguridad/vivencia, métricas de
  rendimiento, escalabilidad/Amdahl, MPI/RPC, operaciones atómicas, barreras,
  productor-consumidor y dominios GPU/SIMD/clúster/nube.
- **SDF (Fundamentos de desarrollo):** el más cercano, pero con huecos:
  procesamiento de cadenas, E/S de archivos y APIs, bibliotecas, depuración,
  IDE/depurador (`depurador`:0) y plagio/integridad académica (`plagio`:0).

## 7. Relación con los criterios de `informatica.md`

El diseño de la disciplina fija en `informatica.md` §6 ocho condiciones para
declarar «Informática completa». Estado actual:

- **Cumplido en parte:** las 12 áreas de núcleo y las introductorias tienen
  ficha de disciplina en estado `verificado`; existen 9 prácticas, 4 proyectos
  (3 de nivel y el integrador), el grafo no tiene ciclos y las validaciones
  automáticas están en verde. Sin embargo, la «práctica asociada» por área no
  está completa: no hay práctica dedicada para FPL, MSF, AR, SEC ni PDC (algunas
  áreas comparten prácticas existentes), así que este criterio queda parcial.
- **No cumplido:** «la matriz de cobertura contra CS2023 no tiene huecos
  inexplicados». Esta auditoría ya explica los huecos, pero siguen abiertos:
  solo 3 de 85 KUs CS Core están cubiertas.
- **Pendiente:** revisión por persona competente y prueba con estudiantes.

Por tanto, **el sitio debe seguir mostrando «en construcción»** y el mapa
`informatica-mapa` conserva `estado: propuesta`. La auditoría no cambia el
estado de las fichas ni convierte el piloto en formación completa.

## 8. Veredicto

**No cumple todavía el criterio de «Informática completa».** El piloto de 53
artículos es una base amplia y honesta de introducción a la informática, con
prácticas y proyectos que cubren programación, algoritmos básicos, sistemas,
redes, bases de datos, seguridad práctica, ingeniería de software y ética. Pero
frente al CS Core de CS2023:

- solo **3 de 85 KUs** están cubiertos;
- **70** son parciales y **12** están
  ausentes;
- varias áreas dependen de contenido fuera del CS Core (KA Core/Non-core) que
  tampoco se desarrolla.

Es una **evaluación de escritorio** basada en el texto publicado del CS2023 y
en el contenido local del piloto; no sustituye la revisión de una persona
competente, la prueba con estudiantes ni una eventual evaluación externa.

## 9. Plan de remediación priorizado

El objetivo de salida es que los **85 KUs CS Core** estén al menos en `Cubierta`
(con evidencia y práctica cuando aplique), o que cualquier exclusión se
justifique por escrito si el diseño cambia de alcance. No hace falta una ficha
por KU: varios huecos se cierran ampliando fichas existentes, pero cada KU debe
quedar respaldado por contenido desarrollado.

1. **R1 — Matemáticas y fundamentos formales (cerrar ausencias primero):**
   probabilidad, estadística y álgebra lineal (MSF); autómatas, gramáticas,
   Turing y decidibilidad (AL-Models); voraces, programación dinámica, vuelta
   atrás, A* y compromisos espacio-tiempo (AL-Strategies); Ω/Θ, P/NP,
   NP-completos y reducciones (AL-Complexity); listas enlazadas, montículos,
   AVL/rojo-negro, Dijkstra, Prim y Kruskal (AL-Foundational).
2. **R2 — Lenguajes y sistemas:** OOP avanzada, funcional, tipos, traducción
   (BNF/JIT), dirigido por eventos y concurrencia en el lenguaje (FPL);
   interrupciones/DMA y E/S (AR-IO), SIMD/Flynn/multicore y caché
   (AR); lógica digital/FSM y evaluación de rendimiento/confiabilidad (SF);
   diseño de SO, virtualización y fallos (OS); DAG, coordinación y evaluación
   de paralelismo (PDC); criptografía matemática, autenticación/autorización,
   DoS y programación segura (SEC).
3. **R3 — Datos, redes y software:** ciclo de vida y NoSQL/distribuido (DM);
   organización de Internet, P2P/nube/edge, colas y movilidad (NC); contratos,
   V&V, objetivos de prueba, DAMP/DRY, arquitecturas y trabajo en equipo (SE);
   cadenas, IDE/depurador, bibliotecas y plagio (SDF).
4. **R4 — Sociedad, interacción, gráficos, IA y plataformas:** historia,
   sostenibilidad, seguridad/crímenes, ética aplicada, comunicación y DEIA
   (SEP); investigación de usuarios, evaluación y prototipado (HCI); visión
   humana, formatos, renderizado y modelado (GIT); búsqueda, KRR y ML completo
   (AI); móvil, embebidos, robótica y juegos (SPD).

Cada fase debe terminar con: matriz actualizada, prácticas/proyectos asociados,
validaciones verdes y una nota de qué cambió. La declaración «completa» sigue
bloqueada hasta cerrar R1–R4, pasar la revisión competente y probar con
estudiantes.

## 10. Límites de esta auditoría

- Es una auditoría **de escritorio** hecha con la versión final de CS2023 y el
  contenido local del 2026-12-23; no es una evaluación oficial de ACM/IEEE-CS.
- La clasificación es **por artículo**: no se auditó lección por lección ni se
  midió el tiempo de estudio; una ficha extensa puede cubrir varios temas y una
  mención aislada no cuenta como cobertura.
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
