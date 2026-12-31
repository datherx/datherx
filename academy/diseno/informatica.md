# Diseño de la disciplina piloto: Informática

> **Estado:** diseño aprobado por delegación del usuario, Bloques A, B, C y D
> (niveles 1 a 4) **publicados el 2026-12-23**, **segunda pasada publicada el
> 2026-12-29** y **tercera pasada publicada el 2026-12-30**: 1 mapa, 55 fichas
> de disciplina, 13 prácticas y 4 proyectos (3 de nivel y 1 integrador), más
> los 4 casos, 1 conexión y el mapa: 78 artículos de Informática. La
> **auditoría CS2023 de escritorio** del 2026-12-30 (ver
> [`auditoria-cs2023.md`](auditoria-cs2023.md)) evaluó los 85 KUs del CS Core:
> 85 Cubierta, 0 Parcial y 0 Ausente, con 77 KUs fuera del CS Core. Veredicto:
> cobertura temática completa en auditoría de escritorio, pero **no cumple
> todavía** el criterio de «Informática completa»; sigue «en construcción».
> Objetivo: definir qué significa «Informática completa» en DatherX Academia y
> qué falta para llegar ahí con honestidad.

## 1. Decisión de alcance

El piloto no intenta cubrir de golpe todas las especialidades de una carrera de
Computación (IA avanzada, gráficos, videojuegos, cómputo científico, etc.).
Propone una **formación general en Informática con orientación a sistemas y
desarrollo de software**, alineada con el núcleo de ACM/IEEE-CS/AAAI CS2023 y
con la línea de DatherX (Linux, software libre, web estática, español).

**Referencia principal:** ACM/IEEE-CS/AAAI, *Computer Science Curricula 2023
(CS2023)*, informe final endosado en 2024:
- <https://csed.acm.org/>
- Áreas de conocimiento: <https://csed.acm.org/knowledge-areas/>
- Documento completo: <https://dl.acm.org/doi/book/10.1145/3664191>

**Resultado esperado:** al completar la ruta con sus prácticas y proyectos, la
persona tendrá una base de conocimientos y práctica comparable a la formación
profesional inicial en Informática. No es un título oficial ni una licencia
profesional; la experiencia y la responsabilidad se ganan ejerciendo.

## 2. Perfil de egreso

Al terminar la disciplina completa, la persona podrá:

1. **Pensar con rigor:** plantear problemas, formalizar algoritmos, usar lógica
   y matemáticas discretas básicas y estimar complejidad.
2. **Programar con criterio:** escribir programas legibles y probados en Python
   y en C, usar la terminal y control de versiones con Git.
3. **Elegir estructuras:** seleccionar y usar listas, pilas, colas, árboles,
   grafos y tablas hash según el problema y sus costos.
4. **Entender la máquina:** explicar representación binaria, arquitectura,
   procesos, memoria virtual, sistemas de archivos y arranque de un sistema.
5. **Conectar sistemas:** describir y practicar redes TCP/IP, HTTP, servicios
   locales y bases de datos relacionales.
6. **Construir software completo:** pasar de requisitos a diseño, código,
   pruebas, documentación y despliegue estático o local, con seguridad básica.
7. **Profesionalismo:** investigar con fuentes, documentar, revisar código,
   respetar licencias y privacidad, y reconocer los límites de lo que sabe.

**Evidencias de egreso:** 4 proyectos de nivel, 1 proyecto integrador final,
prácticas con resultado comprobable y un portafolio exportable desde
«Mi aprendizaje» (notas y evidencias locales).

## 3. Mapa contra CS2023

CS2023 organiza el currículo en 17 áreas de conocimiento. Este piloto las
clasifica así:

| Área CS2023 | Clave | Tratamiento en el piloto |
|---|---|---|
| Software Development Fundamentals | SDF | Núcleo — niveles 1 y 2 |
| Algorithmic Foundations | AL | Núcleo — niveles 1 y 2 |
| Foundations of Programming Languages | FPL | Núcleo — niveles 2 y 3 |
| Mathematical and Statistical Foundations | MSF | Núcleo — coordinado con Matemáticas |
| Architecture and Organization | AR | Núcleo — niveles 1 y 3 |
| Systems Fundamentals | SF | Núcleo — niveles 1 y 3 |
| Operating Systems | OS | Núcleo — nivel 3 |
| Networking and Communication | NC | Núcleo — nivel 3 |
| Data Management | DM | Núcleo — nivel 3 |
| Security | SEC | Núcleo — niveles 1, 3 y 4 |
| Software Engineering | SE | Núcleo — niveles 1 y 4 |
| Society, Ethics, and the Profession | SEP | Transversal — nivel 4 |
| Parallel and Distributed Computing | PDC | Núcleo — nivel 3 |
| Artificial Intelligence | AI | Introducción — nivel 4 |
| Human-Computer Interaction | HCI | Introducción — nivel 4 |
| Graphics and Interactive Techniques | GIT | Introducción — nivel 4 |
| Specialized Platform Development | SPD | Conexiones optativas (web local, estáticos) |

La auditoría de escritorio del 2026-12-30 de los 85 KUs del CS Core (detalle en
[`auditoria-cs2023.md`](auditoria-cs2023.md)) encontró 85 KUs `Cubierta`, 0
`Parcial` y 0 `Ausente` (el 2026-12-23 eran 3, 70 y 12; el 2026-12-29, 17, 68
y 0); los 77 KUs sin CS Core se documentan aparte con su acercamiento KA Core
o Non-core. La segunda pasada añadió 9 fichas de disciplina y 4 prácticas de
Informática, más 3 fichas de Matemáticas que apoyan MSF. La tercera pasada
añadió 12 fichas de disciplina y amplió 26, más 1 ficha de Matemáticas de apoyo
para MSF-Discrete. La cobertura temática del CS Core está completa en
escritorio, pero el piloto **no cumple todavía** el criterio de cobertura
completa: faltan la revisión por persona competente y la prueba con
estudiantes, varias secciones tienen profundidad introductoria y no hay
prácticas nuevas para todos los temas (ver §6).

Las cinco fichas previas de Informática son **casos DatherX y una conexión**,
no contenido de disciplina. Se conservan como evidencia y se enlazarán con la
ruta; no cuentan como cobertura del núcleo:

- `orden-ejecucion-idioma` → SF / SDF
- `recurso-compartido-arranque` → OS / SF
- `dos-versiones-mismo-archivo` → SE / herramientas
- `academy-sin-backend` → SE / SDF
- `coordinacion-kernel-corazon` → conexión interdisciplinaria

## 4. Ruta propuesta

Cada nivel cierra con un proyecto evaluable. Los slugs son propuestas; se fijan
al crear la ficha.

### Nivel 0 — Entrada (compartido con Academia)

- `como-usar-academy`, `investigar-y-verificar` (ya existen).
- `practica-terminal-segura` (nueva práctica, en entorno aislado).

### Nivel 1 — Fundamentos de programación y entorno (8 fichas + 2 prácticas + 1 proyecto)

| Slug propuesto | Tema | Área |
|---|---|---|
| `representacion-de-datos` | Bits, bytes, binario, texto, imágenes y errores de redondeo | AR/SDF |
| `algoritmos-y-pseudocodigo` | Secuencia, decisión, iteración y primera noción de costo | AL/SDF |
| `primer-programa-python` | Variables, tipos, entrada/salida y leer errores | SDF |
| `control-de-flujo` | Condicionales, ciclos y casos límite | SDF |
| `funciones-y-modularidad` | Parámetros, retorno, ámbito y descomposición | SDF |
| `colecciones-basicas` | Listas, diccionarios, cadenas y recorridos | SDF |
| `terminal-y-archivos` | Shell, rutas, permisos, flujos estándar | SF/OS |
| `control-de-versiones` | Git local: commits, diff, ramas y recuperación | SE |

- Prácticas: `practica-primer-programa`, `practica-terminal-segura`.
- Proyecto: `proyecto-nivel-1` — utilidad de línea de comandos pequeña con
  pruebas y README.

### Nivel 2 — Algoritmos, estructuras y programación (8 fichas + 2 prácticas + 1 proyecto)

| Slug propuesto | Tema | Área |
|---|---|---|
| `complejidad-algoritmica` | Conteo de operaciones, Big-O y medición | AL |
| `recursion` | Caso base, pila de llamadas y ejemplos | AL/SDF |
| `busqueda-y-ordenamiento` | Búsqueda lineal/binaria y ordenamientos básicos | AL |
| `listas-pilas-y-colas` | Tipos abstractos de dato y sus usos | SDF/AL |
| `arboles-y-grafos` | Recorridos, árboles binarios y representación de grafos | AL |
| `tablas-hash` | Funciones hash, colisiones y costo promedio | AL/SDF |
| `memoria-y-punteros-en-c` | Stack/heap, direcciones, `malloc`/`free`, errores comunes | FPL/SF |
| `paradigmas-de-programacion` | Imperativo, orientado a objetos y funcional | FPL |

- Prácticas: `practica-complejidad`, `practica-estructuras`.
- Proyecto: `proyecto-nivel-2` — almacén por línea de comandos con tabla hash
  propia con encadenamiento, pila de deshacer, validación de entradas, pruebas,
  README e historial en Git.

### Nivel 3 — Sistemas, redes, datos y seguridad (10 fichas + 3 prácticas + 1 proyecto)

| Slug propuesto | Tema | Área |
|---|---|---|
| `arquitectura-de-computadoras` | CPU, registros, memoria y jerarquía | AR |
| `sistemas-operativos-procesos` | Procesos, hilos, planificación y llamadas al sistema | OS |
| `memoria-virtual-y-sistemas-de-archivos` | Paginación, inodos, permisos y montaje | OS |
| `arranque-de-un-sistema` | Firmware, GRUB, kernel, initramfs y systemd | OS/SF |
| `redes-tcp-ip` | Capas, IP, TCP/UDP, DNS y diagnóstico | NC |
| `http-y-web-estatica` | HTTP, HTML/CSS/JS y publicación estática | NC/SPD |
| `bases-de-datos-relacionales` | Modelado, SQL, transacciones e índices | DM |
| `concurrencia-y-paralelismo` | Condiciones de carrera, locks y procesos distribuidos | PDC/OS |
| `seguridad-en-sistemas` | Permisos, aislamiento, criptografía práctica y riesgos | SEC |
| `lenguajes-y-compilacion` | Intérpretes, compiladores, AST y enlace | FPL |

- Prácticas: `practica-sql`, `practica-red-local`, `practica-servicio-local`
  (en VM o contenedor aislado, sin datos reales).
- Proyecto: `proyecto-nivel-3` — servicio local pequeño con almacenamiento,
  permisos, pruebas y bitácora de seguridad.

### Nivel 4 — Ingeniería, interacción y profesión (8 fichas + 2 prácticas + 1 proyecto integrador)

| Slug propuesto | Tema | Área |
|---|---|---|
| `ingenieria-de-software` | Requisitos, diseño, ciclos, deuda técnica y mantenimiento | SE |
| `pruebas-de-software` | Unitarias, integración, regresión y límites de las pruebas | SE |
| `documentacion-y-colaboracion` | README, commits, revisión de código y trabajo en equipo | SE/SEP |
| `compilacion-despliegue-y-ci` | Construcción reproducible, empaquetado y validación automática | SE/SF |
| `hci-y-accesibilidad` | Usabilidad, accesibilidad WCAG y diseño centrado en personas | HCI |
| `inteligencia-artificial-fundamentos` | Datos, modelos, evaluación, sesgos y límites | AI |
| `graficos-e-interaccion` | Raster/vector, canvas, animación y rendimiento | GIT |
| `etica-licencias-y-profesion` | Software libre, privacidad, seguridad e impacto social | SEP |

- Prácticas: `practica-pruebas-unitarias`, `practica-accesibilidad-web`.
- Proyecto integrador: `proyecto-integrador-informatica` — sistema completo
  (CLI o web local) con requisitos, diseño, código, pruebas, documentación,
  seguridad y presentación; rúbrica explícita.

**Resumen de la ruta base:** 34 fichas de disciplina, 9 prácticas y 4 proyectos
(3 de nivel + 1 integrador), más las fichas de entrada y los 5 casos/conexión
existentes.

**Ampliaciones de la tercera pasada (2026-12-30):** 12 fichas nuevas de
disciplina (`estructuras-de-datos-avanzadas`, `paradigmas-algoritmicos`,
`complejidad-computacional-p-np`, `agentes-y-busqueda-en-ia`,
`circuitos-secuenciales-y-diseno-digital`,
`rendimiento-y-evaluacion-de-sistemas`,
`criptografia-moderna-y-criptoanalisis`,
`diseno-y-evaluacion-de-interaccion`, `computacion-distribuida-y-nube`,
`depuracion-y-herramientas-de-desarrollo`,
`privacidad-tecnologia-y-libertades-civiles` y
`sistemas-moviles-embebidos-y-robotica`), más 1 ficha de Matemáticas de apoyo
(`matematica-discreta-demostraciones-y-conteo`). Se ampliaron 26 fichas de la
ruta base para cerrar los KUs parciales; no se añadieron prácticas ni
proyectos nuevos. Al 2026-12-30 el piloto tiene **55 fichas de disciplina, 13
prácticas y 4 proyectos**: 78 artículos de Informática.

## 5. Estándar de contenido

Cada ficha de disciplina debe incluir, como mínimo:

- Metadatos válidos según `academy/esquema.md` (`tipo: disciplina`, nivel,
  estado, fuentes, límites, relaciones).
- **Objetivo de aprendizaje** observable («al terminar podrás…»).
- Desarrollo con ejemplo trabajado en español; sin saltos injustificados.
- **Práctica o comprobación** con resultado esperado, no solo lectura.
- Errores frecuentes y cómo detectarlos.
- Fuentes reales y verificables; límites explícitos.
- Relaciones `prerrequisito` y `parte_de` que alimenten el grafo y las rutas.

Cada práctica debe declarar materiales, entorno aislado, nivel de riesgo y
límites (regla ya existente en `esquema.md`). Los proyectos usan el tipo
`practica` mientras no haga falta un tipo nuevo; antes de añadirlo se revisa si
el generador y el esquema lo necesitan de verdad.

## 6. Criterios para declarar «Informática completa»

Se considera completa solo cuando:

- [ ] Las 12 áreas de núcleo tienen al menos una ficha `disciplina` en estado
      `verificado` (o `experiencia` cuando corresponda) y una práctica asociada.
- [ ] Las 5 áreas introductorias tienen ficha y su límite explícito.
- [ ] Existen los 4 proyectos de nivel y el integrador, con rúbrica y evidencia.
- [ ] El grafo no tiene ciclos y `rutas.json` genera la ruta completa por niveles.
- [ ] La matriz de cobertura contra CS2023 no tiene huecos inexplicados.
- [ ] `genera-academy.py --check`, `valida-web.py`, `tidy` y las pruebas pasan.
- [ ] Una persona competente en la materia revisa el contenido antes de publicar
      y se declara como revisión, no como certificación.
- [ ] El sitio muestra «completa» solo después de cumplir lo anterior; mientras
      tanto se muestra «en construcción» y qué falta.

**Resultado de la auditoría del 2026-12-30:** la cobertura temática del CS Core
está completa en auditoría de escritorio (85 de 85 KUs `Cubierta`, 0 `Parcial`,
0 `Ausente`), con 55 fichas de disciplina, 13 prácticas y 4 proyectos; las
cinco áreas que no tenían práctica asociada (FPL, MSF, AR, SEC y PDC) ya
cuentan con una. Aun así, la disciplina **no está completa**: la revisión por
persona competente y la prueba con estudiantes siguen pendientes, varias
secciones tienen profundidad introductoria y las prácticas nuevas para los KUs
recién cubiertos aún no existen. El sitio debe permanecer en «en
construcción».

## 7. Plan de ejecución

1. **Aprobación de este diseño** (alcance, perfil de egreso y criterios).
2. **Bloque A — Nivel 1:** 8 fichas + 2 prácticas + proyecto; validar y revisar.
   *Estado 22-12-2026:* escrito en local (más `informatica-mapa`); validado con
   el generador; pendiente revisión competente y prueba con estudiantes.
3. **Bloque B — Nivel 2:** 8 fichas + 2 prácticas + proyecto; validar y revisar.
   *Estado 22-12-2026:* escrito y validado en local (más
   `proyecto-nivel-2`, con tabla hash propia, pila de deshacer y pruebas);
   pendiente revisión competente y prueba con estudiantes.
4. **Bloque C — Nivel 3:** 10 fichas + 3 prácticas + proyecto; validar y revisar.
   *Estado 22-12-2026:* escrito y validado en local (con `practica-sql`,
   `practica-red-local`, `practica-servicio-local` y `proyecto-nivel-3`, un
   servicio local con SQLite, concurrencia y bitácora encadenada con hashes);
   pendiente revisión competente y prueba con estudiantes.
5. **Bloque D — Nivel 4 y cierre:** 8 fichas + 2 prácticas + integrador.
   *Estado 22-12-2026:* escrito y validado en local (con `practica-pruebas-unitarias`,
   `practica-accesibilidad-web` y `proyecto-integrador-informatica`, además de las
   8 fichas del Nivel 4); pendiente revisión competente y prueba con estudiantes.
6. **Auditoría final de cobertura** y, con autorización expresa, commit/push y
   publicación de la marca «completa». El contenido de los cuatro bloques está
   escrito, pero la disciplina sigue «en construcción» hasta cumplir los
   criterios de la sección 6.
7. **Tercera pasada — cierre de cobertura CS2023 (2026-12-30):** 12 fichas
   nuevas de disciplina y 26 ampliadas; la auditoría de escritorio sube a 85
   de 85 KUs `Cubierta`, 0 `Parcial` y 0 `Ausente`, con 77 KUs fuera del CS
   Core documentados. Sin prácticas nuevas; pendiente revisión competente,
   prueba con estudiantes y profundización. Publicada el 2026-12-30.

Cada bloque se trabaja en local, se valida con las herramientas del repo y no se
publica ni se hace push sin autorización; los commits locales forman parte del
trabajo acordado.

## 8. Decisiones abiertas

- **Lenguajes de ejemplo:** propuesta: Python para los niveles 1–2, C y shell
  para sistemas; práctica siempre en VM/contenedor aislado.
- **Matemáticas:** acordar con la disciplina de Matemáticas qué fichas cubren
  MSF (lógica, conjuntos, funciones, discreta, probabilidad básica).
- **Revisor externo:** definir quién revisa el contenido antes de llamarlo
  completo.
- **Evidencias:** decidir si «Mi aprendizaje» basta para portafolio o si se
  añade una ficha de evidencia exportable por proyecto.
