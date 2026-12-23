---
titulo: Informática en DatherX Academia: mapa de la disciplina (en construcción)
slug: informatica-mapa
tipo: fundamento
disciplina: Informática
tema: Mapa y ruta de la disciplina
nivel: inicial
estado: propuesta
fecha_revision: 2026-12-22
resumen: Qué cubre la disciplina piloto de Informática, cómo se organiza en cuatro niveles y qué falta para poder llamarla completa. El Nivel 1 es la primera parte escrita; los niveles 2 a 4 siguen en construcción.
prerrequisitos:
  - Ninguno para leer el mapa
  - Para recorrer el Nivel 1 conviene empezar por las fichas base que se enlazan abajo
fundamentos:
  - Informática se organiza en cuatro niveles con prácticas y proyectos evaluables
  - El alcance se compara con las áreas de conocimiento de CS2023, con orientación a sistemas y software
  - Completar la ruta no equivale a un título oficial ni sustituye la práctica supervisada
  - Lo que falta se declara como pendiente y no se presenta como terminado
relaciones:
  - prerrequisito:como-usar-academy
  - prerrequisito:investigar-y-verificar
  - relacionado_con:ruta-de-entrada
fuentes:
  - ACM, IEEE-CS y AAAI (2024) — Computer Science Curricula 2023 (CS2023), informe final — https://csed.acm.org/
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Knowledge Areas — https://csed.acm.org/knowledge-areas/
  - DatherX Academia (2026-12-22) — Diseño de la disciplina piloto: Informática — academy/diseno/informatica.md
limites:
  - Este mapa es una propuesta en construcción; no existe todavía una disciplina completa ni una evaluación de egreso probada con estudiantes.
  - No es un plan de estudios oficial ni un título; no promete empleo, licencia profesional ni certificación.
  - La comparación con CS2023 es de cobertura temática general y orientada a sistemas y software, no una equivalencia con una carrera completa.
  - La revisión por una persona experta y la prueba del proyecto con estudiantes están pendientes.
---

## Qué es este mapa

Informática es la disciplina piloto de DatherX Academia. Este artículo no enseña un tema concreto: es el **mapa** de lo que la disciplina quiere cubrir, en qué orden se puede recorrer y qué falta para poder llamarla completa.

El objetivo es ambicioso pero concreto: que una persona que estudie la ruta, haga las prácticas y complete los proyectos tenga una base de conocimientos y práctica comparable a la formación profesional inicial en Informática. La diferencia la pone el aprendizaje real: practicar, equivocarse, construir y recibir retroalimentación. Este mapa solo describe el camino; no sustituye ese trabajo.

Si es tu primera vez en Academia, empieza por [Cómo usar Academia](como-usar-academy.html) y por [Investigar antes de asumir](investigar-y-verificar.html). Este mapa se apoya en esas dos fichas.

## Alcance del piloto

El piloto no intenta cubrir de golpe todas las especialidades de una carrera de Computación, como inteligencia artificial avanzada, gráficos, videojuegos o cómputo científico. Propone una **formación general en Informática con orientación a sistemas y desarrollo de software**, alineada con el núcleo de ACM/IEEE-CS/AAAI CS2023 y con la línea de DatherX: Linux, software libre, web estática y español.

La referencia principal es *Computer Science Curricula 2023 (CS2023)*, informe final endosado en 2024. El diseño completo, con la tabla de correspondencia entre áreas y niveles, vive en `academy/diseno/informatica.md` del repositorio.

### Perfil de egreso

Al completar los cuatro niveles, la persona debería poder:

1. **Pensar con rigor:** plantear problemas, formalizar algoritmos, usar lógica y matemáticas discretas básicas y estimar complejidad.
2. **Programar con criterio:** escribir programas legibles y probados en Python y en C, usar la terminal y control de versiones con Git.
3. **Elegir estructuras:** seleccionar y usar listas, pilas, colas, árboles, grafos y tablas hash según el problema y sus costos.
4. **Entender la máquina:** explicar representación binaria, arquitectura, procesos, memoria virtual, sistemas de archivos y arranque de un sistema.
5. **Conectar sistemas:** describir y practicar redes TCP/IP, HTTP, servicios locales y bases de datos relacionales.
6. **Construir software completo:** pasar de requisitos a diseño, código, pruebas, documentación y despliegue estático o local, con seguridad básica.
7. **Actuar con profesionalismo:** investigar con fuentes, documentar, revisar código, respetar licencias y privacidad, y reconocer los límites de lo que sabe.

## Cómo se organiza la ruta

La ruta tiene cuatro niveles. Cada uno combina fichas de contenido, prácticas en un entorno aislado y un proyecto final con rúbrica.

| Nivel | Enfoque | Estado al 22-12-2026 |
|---|---|---|
| Nivel 1 | Fundamentos de programación y entorno | Primera versión escrita: 8 fichas, 2 prácticas y 1 proyecto; pendiente de revisión y prueba con estudiantes |
| Nivel 2 | Algoritmos, estructuras y programación | En diseño; todavía sin fichas |
| Nivel 3 | Sistemas, redes, datos y seguridad | En diseño; todavía sin fichas |
| Nivel 4 | Ingeniería, interacción y profesión | En diseño; todavía sin fichas |

Los temas previstos para los niveles siguientes son:

- **Nivel 2:** complejidad algorítmica, recursión, búsqueda y ordenamiento, listas, pilas y colas, árboles y grafos, tablas hash, memoria y punteros en C, y paradigmas de programación.
- **Nivel 3:** arquitectura de computadoras, procesos e hilos, memoria virtual y sistemas de archivos, arranque de un sistema, redes TCP/IP, HTTP y web estática, bases de datos relacionales, concurrencia y paralelismo, seguridad en sistemas y lenguajes y compilación.
- **Nivel 4:** ingeniería de software, pruebas, documentación y colaboración, compilación, despliegue y CI, HCI y accesibilidad, fundamentos de inteligencia artificial, gráficos e interacción, y ética, licencias y profesión.

## Nivel 1: qué hay y en qué orden

El Nivel 1 es la base para escribir programas pequeños, entender qué hace la máquina con los datos y trabajar con la terminal y Git. Puedes empezar por cualquiera de las dos fichas base:

1. [Representación de datos](representacion-de-datos.html): bits, bytes, texto, imágenes y errores de redondeo.
2. [Algoritmos y pseudocódigo](algoritmos-y-pseudocodigo.html): cómo describir y comprobar una solución antes de programar.

Después siguen, en este orden sugerido:

3. [Tu primer programa en Python](primer-programa-python.html): variables, tipos, entrada y salida, y cómo leer un error.
4. [Control de flujo](control-de-flujo.html): decisiones, ciclos, validación de entrada y casos límite.
5. [Funciones y modularidad](funciones-y-modularidad.html): parámetros, retorno, ámbito y módulos.
6. [Colecciones básicas](colecciones-basicas.html): listas, tuplas, diccionarios y conjuntos.
7. [Terminal y archivos](terminal-y-archivos.html): rutas, comandos, permisos y flujos estándar. Puedes estudiarla antes o en paralelo con Python.
8. [Control de versiones](control-de-versiones.html): Git local, ramas y recuperación.

Las prácticas y el proyecto integrador cierran el nivel:

- [Práctica — primer programa](practica-primer-programa.html): calculadora de presupuesto con validación y pruebas.
- [Práctica — sesión segura en la terminal](practica-terminal-segura.html): archivos, permisos, redirección y tuberías en un entorno aislado.
- [Proyecto de Nivel 1](proyecto-nivel-1.html): contador de texto por línea de comandos con pruebas, README y historial en Git.

Cada ficha declara sus prerrequisitos y sus límites. El orden es una sugerencia: si ya dominas un tema, puedes demostrarlo con la práctica o el proyecto y seguir adelante.

## Qué significa que esté completa

La disciplina solo se podrá presentar como **completa** cuando se cumplan estos criterios:

- Las áreas de núcleo de CS2023 tienen al menos una ficha de disciplina y una práctica asociada.
- Las áreas introductorias tienen ficha y límites explícitos.
- Existen los cuatro proyectos de nivel y el proyecto integrador, con rúbrica y evidencia.
- El grafo no tiene ciclos y las rutas por nivel se generan correctamente.
- La matriz de cobertura contra CS2023 no tiene huecos sin explicar.
- El generador y los validadores pasan sin errores.
- Una persona competente revisa el contenido antes de publicarlo y se declara como revisión, no como certificación.
- El sitio muestra «completa» solo después de cumplir lo anterior; mientras tanto se muestra «en construcción» y dice qué falta.

## Estado real al 22 de diciembre de 2026

| Aspecto | Estado |
|---|---|
| Nivel 1 | 8 fichas de contenido, 2 prácticas y 1 proyecto escrito en primera versión |
| Niveles 2 a 4 | En diseño; sin fichas publicadas |
| Fichas anteriores de Informática | 5 casos y conexiones de DatherX, que se conservan como evidencia y no cuentan como cobertura del núcleo |
| Revisión por una persona experta externa | Pendiente |
| Prueba del proyecto con estudiantes | Pendiente |

Esta tabla se actualizará cuando cambie el estado. Si una entrada dice «pendiente», no está terminada aunque el texto exista.

## Cómo usar el mapa

1. Empieza por [Investigar antes de asumir](investigar-y-verificar.html) y [Cómo usar Academia](como-usar-academy.html) si aún no las leíste.
2. Elige una ficha del Nivel 1 y sigue los enlaces de prerrequisitos. En Aprender (`aprender.html`) puedes ver la ruta calculada para cualquier artículo.
3. Haz las prácticas dentro de una máquina virtual o un contenedor desechable, nunca en tu sistema principal con datos reales.
4. Guarda tus notas y evidencias en [Mi aprendizaje](mi-aprendizaje.html). Recuerda que esos datos viven solo en tu navegador; exporta un respaldo si quieres conservarlos.
5. Cuando termines el proyecto, aplícale la rúbrica y anota qué te costó, qué probaste y qué cambiarías.

## Lo que este mapa no promete

- No convierte a nadie en profesional por leer fichas. La práctica sostenida, la retroalimentación y la responsabilidad se ganan fuera del texto.
- No cubre todas las especialidades de la Computación. Es una base general con orientación a sistemas y software.
- No es un título, una licencia ni una certificación oficial. En áreas reguladas se necesita formación acreditada y supervisión.
- No está terminado. Las partes que faltan están dichas como faltantes.

## Cómo comprobar lo aprendido

1. Antes de empezar, escribe en una libreta qué esperas saber al terminar el Nivel 1. Al cerrar el proyecto, compara lo que escribiste con lo que puedes explicar y hacer.
2. Explica en tres oraciones qué diferencia hay entre «cubrir los temas» y «tener práctica profesional». Da un ejemplo de cada una.
3. Elige una de las áreas CS2023 que aparecen en el diseño y di qué ficha del Nivel 1 se acerca más a ella y qué le falta para cubrirla.

## Preguntas para seguir explorando

- ¿Qué área de CS2023 te interesa más y por qué?
- Si ya sabes programar, ¿qué evidencia mostrarías para saltarte el Nivel 1 sin engañarte?
- ¿Qué debería incluir el proyecto integrador final para que demuestre algo más que haber leído?
