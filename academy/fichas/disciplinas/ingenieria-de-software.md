---
titulo: "Ingeniería de software: requisitos, diseño, ciclos, deuda técnica y mantenimiento"
slug: ingenieria-de-software
tipo: disciplina
disciplina: Informática
tema: Requisitos, diseño, ciclos de vida, deuda técnica y mantenimiento
nivel: profundo
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo pasar de una idea vaga a requisitos observables, descomponer un sistema en partes con responsabilidades claras, elegir un ciclo de vida según el riesgo, reconocer y pagar deuda técnica y mantener el software sin romper lo que ya funciona.
prerrequisitos:
  - Haber leído Control de versiones y Paradigmas de programación
  - Haber construido al menos un proyecto pequeño con pruebas, README e historial en Git
fundamentos:
  - El software es un sistema sociotécnico: personas, requisitos, código y operación cambian juntos
  - Un requisito útil es observable y verificable; una lista de deseos no sirve para decidir si está terminado
  - El diseño separa responsabilidades y permite cambiar una parte sin romper todo
  - Los ciclos de vida (cascada, iterativo, ágil) son marcos para gestionar riesgo, no dogmas
  - La deuda técnica es una decisión que se registra y se paga con criterio, no una excusa
  - Mantener cuesta más que escribir; legibilidad, pruebas y documentación son inversión
relaciones:
  - parte_de:informatica-mapa
  - prerrequisito:control-de-versiones
  - prerrequisito:paradigmas-de-programacion
  - relacionado_con:dos-versiones-mismo-archivo
  - relacionado_con:pruebas-de-software
  - relacionado_con:documentacion-y-colaboracion
  - relacionado_con:proyecto-nivel-3
  - relacionado_con:proyecto-integrador-informatica
  - relacionado_con:depuracion-y-herramientas-de-desarrollo
  - relacionado_con:computacion-distribuida-y-nube
  - relacionado_con:diseno-y-evaluacion-de-interaccion

fuentes:
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Software Engineering — https://csed.acm.org/software-engineering/
  - IEEE Computer Society — «Software Engineering Body of Knowledge (SWEBOK)» — https://www.computer.org/education/bodies-of-knowledge/software-engineering
  - Beck et al. (2001) — «Manifiesto por el Desarrollo Ágil de Software» — https://agilemanifesto.org/iso/es/manifesto.html
  - Martin Fowler — «TechnicalDebt» — https://martinfowler.com/bliki/TechnicalDebt.html
  - Martin Fowler — «Test Pyramid» — https://martinfowler.com/bliki/TestPyramid.html
  - Chacon y Straub — Pro Git (2.ª edición) — https://git-scm.com/book/es/v2
  - The Twelve-Factor App — https://12factor.net/es/
  - Diátaxis — «A systematic framework for technical documentation» — https://diataxis.fr/
  - GitHub Docs — «GitHub flow» — https://docs.github.com/es/get-started/using-github/github-flow
limites:
  - La ficha presenta prácticas generales de ingeniería de software; no sustituye experiencia supervisada en equipos, procesos de una empresa ni certificaciones profesionales.
  - Los marcos ágiles se explican a nivel introductorio; los estilos arquitectónicos y los olores de código se presentan como criterios para proyectos pequeños, sin certificaciones, estimación avanzada ni gestión de equipos grandes.
  - Los ejemplos usan proyectos locales pequeños y datos inventados; no se trabaja con sistemas reales de clientes ni con información personal.
  - No hay una única metodología correcta: la elección depende del riesgo, el equipo, el plazo y el contexto legal o regulatorio.
---

## Objetivo de aprendizaje

Al terminar podrás convertir una petición ambigua en requisitos verificables, proponer un diseño con responsabilidades separadas y justificar un ciclo de vida para un proyecto pequeño, reconocer deuda técnica y escribir un plan de mantenimiento que incluya pruebas, documentación y control de versiones.

## Qué es y qué no es la ingeniería de software

Escribir código es una parte de la ingeniería de software. La disciplina completa se ocupa de que el software **resuelva el problema correcto**, sea **mantenible**, se pueda **probar**, **desplegar** sin sorpresas y no genere daño a las personas que lo usan. El programa de ejemplo de [Proyecto de Nivel 3](proyecto-nivel-3.html) es una pieza de software; convertir esa idea en un producto usable por otras personas, con requisitos claros, decisiones documentadas y evolución controlada, es ingeniería de software.

Tres ideas ordenan el resto de la ficha:

1. **El software cambia.** Los requisitos, las dependencias y el entorno se mueven. Un diseño rígido cuesta más cada vez que algo cambia.
2. **Lo que no se puede comprobar no se puede declarar terminado.** «La aplicación debe ser rápida y fácil de usar» no es requisito; «el listado de 1000 registros responde en menos de 2 segundos en la máquina de pruebas» sí lo es.
3. **Las decisiones tienen costo.** Cada atajo deja una factura que se paga manteniendo o corrigiendo. La pregunta no es si habrá deuda, sino si es consciente, pequeña y registrada.

## Requisitos: de la idea vaga a lo verificable

Un **requisito** es una condición que el sistema debe cumplir. Se suelen separar en:

- **Funcionales:** qué debe hacer el sistema («registrar una reserva», «cancelar una reserva», «listar talleres disponibles»).
- **No funcionales:** cómo debe comportarse («funcionar sin conexión», «responder en menos de 2 s», «ser accesible con teclado», «no exponer datos personales»).
- **Restricciones:** condiciones impuestas («solo biblioteca estándar de Python», «datos inventados», «escuchar en 127.0.0.1»).

Un requisito útil tiene **criterios de aceptación**: situaciones concretas que se pueden probar. Compara:

| Petición vaga | Requisito verificable |
|---|---|
| «Que se puedan hacer reservas» | «Una persona con identificador existente puede reservar un taller con fecha futura si quedan lugares; la respuesta incluye el identificador de la reserva» |
| «Que no se repitan reservas» | «Intentar reservar el mismo taller para la misma persona dos veces devuelve un error de conflicto y no crea una segunda reserva» |
| «Que sea seguro» | «Las entradas se validan con listas blancas, las consultas usan marcadores y los archivos de datos tienen permisos 600» |
| «Que se vea bien en celular» | «A 320 px de ancho no hay desplazamiento horizontal y los botones miden al menos 44 × 44 px» |

Los criterios de aceptación alimentan directamente las pruebas. Si un requisito no se puede convertir en una prueba o en una observación documentada, probablemente todavía está incompleto.

### Trazabilidad y alcance

La **trazabilidad** consiste en poder responder: ¿de dónde salió este requisito?, ¿qué código lo implementa?, ¿qué prueba lo demuestra? No hace falta una herramienta carísima: una tabla en `docs/requisitos.md` con columnas `ID`, `Requisito`, `Criterio de aceptación`, `Prueba` y `Estado` basta para un proyecto pequeño.

También hay que decidir qué **no** se hará. Un apartado de «fuera de alcance» evita que el proyecto crezca sin control: por ejemplo, «no habrá autenticación con cuentas en el proyecto integrador», «no se integrará pasarela de pagos», «no se publicará en internet». Lo que queda fuera se documenta como límite o trabajo futuro, no se oculta.

## Diseño: separar responsabilidades

Diseñar no es dibujar diagramas de cajas por obligación. Es decidir **qué pieza hace qué** y **cómo se comunican** para que un cambio no se propague por todo el sistema. Dos criterios prácticos:

- **Cohesión alta:** cada módulo agrupa lo que cambia junto. En un sistema de reservas, la validación de una reserva vive en el dominio, no repartida entre la interfaz y la base de datos.
- **Acoplamiento bajo:** un módulo conoce lo mínimo de los demás. La interfaz web no debería saber cómo se guardan las filas; llama a operaciones del núcleo.

Un diseño inicial razonable para una aplicación pequeña separa cuatro capas o módulos:

| Parte | Responsabilidad | Qué NO debe hacer |
|---|---|---|
| Dominio | Reglas y validaciones: cupo, duplicados, fechas, estados | Escribir HTML, abrir sockets ni decidir rutas HTTP |
| Persistencia | Guardar y leer en SQLite con transacciones | Validar reglas de negocio ni formatear respuestas |
| Interfaz | CLI o HTTP/web: entrada, salida, códigos de estado | Decidir si una reserva es válida |
| Configuración y arranque | Rutas, puertos, permisos, bitácora, señales | Contener reglas del dominio |

Esta separación permite probar el dominio sin levantar un servidor, cambiar de CLI a web sin reescribir las reglas y sustituir SQLite por otra base sin tocar la interfaz.

### Decisiones de arquitectura

Las decisiones importantes se registran en un **ADR** (*Architecture Decision Record*) breve: contexto, decisión, alternativas y consecuencias. Por ejemplo:

- **ADR-001: usar SQLite y no un servidor de base de datos.** Contexto: proyecto local de una sola máquina. Decisión: SQLite con restricciones. Consecuencias: fácil de copiar y probar; no hay acceso concurrente entre varias máquinas.
- **ADR-002: solo biblioteca estándar.** Contexto: el entorno de práctica no siempre tiene internet. Decisión: Python estándar. Consecuencias: menos dependencias por auditar; algunas comodidades se escriben a mano.

No necesitas una plantilla complicada: un archivo `docs/decisiones.md` con un párrafo por decisión es mucho mejor que no dejar rastro de por qué se eligió algo.

### Niveles de abstracción, ocultamiento de información y estilos

Un buen diseño se lee en varios **niveles de abstracción**: la interfaz habla de reservas y cupos, el dominio de reglas de negocio, la persistencia de tablas y transacciones, y el hardware de bytes. Cada nivel esconde los detalles del inferior y ofrece un vocabulario propio. El **ocultamiento de información** (Parnas) no es solo encapsular datos: es esconder las decisiones que probablemente cambien (el formato de archivo, el motor de base de datos, el proveedor de correo) detrás de una interfaz estable, para que un cambio local no se propague.

Estilos de organización frecuentes:

| Estilo | Idea | Cuándo conviene | Riesgo |
|---|---|---|---|
| Capas | Presentación → aplicación → dominio → datos | Aplicaciones con interfaz y reglas claras | Capas ceremoniales que solo reenvían llamadas |
| MVC (*Model-View-Controller*) | Modelo (datos/reglas), vista (presentación) y controlador (coordina entrada) | Interfaces con varias vistas sobre los mismos datos | Controladores gordos con lógica de negocio |
| Tuberías y filtros (*pipes-and-filters*) | Una secuencia de transformaciones sobre flujos de datos | Procesamiento de texto, compiladores, ETL | Difícil de ramificar o de dar retroalimentación |
| Microservicios | Varios servicios desplegables por separado, comunicados por red | Equipos grandes con dominios independientes y escala desigual | Complejidad distribuida: latencia, fallos parciales, versiones y observabilidad |
| Monolito modular | Una sola unidad desplegable con módulos bien separados | Proyectos pequeños y medianos, equipos pequeños | Si no se cuidan fronteras, se vuelve un monolito enredado |

La elección no es ideológica. Un proyecto escolar o un servicio local casi siempre está mejor con un **monolito modular** que con microservicios: desplegar y depurar es mucho más simple, y las fronteras se pueden extraer después si hace falta. [Computación distribuida y nube](computacion-distribuida-y-nube.html) explica los costos reales de lo distribuido.

**Olores de código** (término de Martin Fowler) son señales de que el diseño se está degradando: funciones demasiado largas, parámetros de más, nombres crípticos, duplicación, clases que conocen los detalles de otras («envidia de funciones»), cambios con escopeta que tocan diez archivos, comentarios que explican código confuso. No son errores de compilación, pero anuncian deuda técnica. La respuesta habitual es **refactorizar** en pasos pequeños y con pruebas: extraer función, renombrar, mover, eliminar duplicación. La lista completa no es una religión; si un olor no duele, no hace falta perseguirlo.

## Ciclos de vida: cascada, iterativo y ágil

Un **ciclo de vida** ordena las actividades del proyecto: requisitos, diseño, construcción, pruebas, entrega y mantenimiento. No hay uno universalmente mejor.

- **Cascada:** se hace una fase tras otra, con requisitos y diseño relativamente estables antes de programar. Funciona cuando el problema está muy acotado y el costo de cambiar es alto (por ejemplo, software embebido con certificaciones). Falla si los requisitos cambian tarde, porque la verificación llega al final.
- **Iterativo e incremental:** se construye el sistema en ciclos cortos; cada ciclo entrega una parte probada y se ajusta con lo aprendido. Reduce el riesgo de descubrir tarde que el problema no era el que se pensaba.
- **Ágil:** conjunto de valores y prácticas (entregas frecuentes, colaboración con quien usa el sistema, respuesta al cambio, ritmo sostenible, mejora continua) que suele concretarse en iteraciones cortas, tableros de tareas y revisión al final de cada ciclo. El *Manifiesto Ágil* no es una receta de herramientas; copiar ceremonias sin adaptarlas al contexto no vuelve ágil a un equipo.

Para un proyecto personal de varias semanas, un enfoque **iterativo con entregas semanales** suele funcionar mejor que un plan detallado de cuatro meses: cada semana se elige una porción pequeña, se implementa, se prueba y se demuestra. El plan se ajusta al final de cada semana, no se escribe una sola vez al inicio.

### Riesgo primero

Sin importar el ciclo, conviene atacar primero lo **más incierto o riesgoso**. Si no sabes si la base de datos aguantará el patrón de consultas, haz una prueba de concepto antes de diseñar toda la interfaz. Si no sabes si una API externa responde como promete, compruébalo con una petición mínima. Pregunta: «¿qué es lo que haría fracasar el proyecto si lo descubriéramos en la última semana?». Eso va temprano.

## Deuda técnica: reconocerla y pagarla

La **deuda técnica** es una metáfora útil: un atajo para entregar antes deja un costo futuro. No toda deuda es mala. Es razonable, por ejemplo, dejar una validación simple para la primera iteración y mejorarla cuando el uso lo justifique. Lo que arruina proyectos es la deuda **invisible** o acumulada sin control.

| Situación | ¿Deuda deliberada? | Cómo se paga |
|---|---|---|
| Validación mínima en el primer prototipo, registrada con fecha | Sí | Añadir validación estricta y pruebas antes de usar con datos menos controlados |
| Copiar y pegar la misma consulta en cinco rutas | No | Extraer una función o módulo de persistencia y probar una vez |
| Omitir pruebas «porque hay prisa» en un módulo con reglas de cupo | No | No se paga solo: el primer error de concurrencia obligará a rehacerlo |
| Dependencia sin versión fijada en un proyecto reproducible | No | Fijar versión, registrar quién la actualiza y probar la actualización |
| Atajo por falta de conocimiento que se documenta como «pendiente» | Sí | Estudiarlo, escribir una prueba que capture el comportamiento correcto y reemplazarlo |

Formas concretas de **gestionar la deuda**:

1. **Registrarla visiblemente** en el README, en un archivo `DEUDA.md` o en las incidencias del repositorio, con contexto y disparador para pagarla.
2. **Ponerle límite:** «esta simplificación solo vale para datos de menos de 100 registros locales».
3. **Cubrirla con pruebas** del comportamiento visible, para que al reemplazar la implementación se detecte cualquier regresión.
4. **Reservar tiempo periódico** para refactorizar con red de seguridad, no solo cuando algo estalla.

La deuda técnica no justifica ocultar fallos ni presentar un prototipo como producto terminado. Si eliges un atajo, que sea una decisión explícita con consecuencias conocidas.

## Mantenimiento y evolución

Se estima que mantener un sistema consume más tiempo que escribirlo. El mantenimiento incluye:

- **Correctivo:** arreglar fallos que no se detectaron antes.
- **Adaptativo:** actualizar el sistema cuando cambia el entorno (una versión de Python, un formato de fecha, una plataforma).
- **Perfectivo:** mejorar el rendimiento, la usabilidad, la accesibilidad o la estructura sin cambiar el propósito.
- **Preventivo:** reducir riesgos futuros (actualizar dependencias, mejorar pruebas, documentar decisiones).

Buenas prácticas de mantenimiento para proyectos pequeños y medianos:

- **Cambios pequeños y frequentos:** un cambio por tema, con mensaje claro, revisión y pruebas. Si algo sale mal, es fácil de revertir.
- **Red de seguridad:** pruebas que cubran las reglas de negocio críticas y los flujos de integración.
- **Compatibilidad:** no rompas interfaces que otros usan sin avisar; si cambias un formato de archivo, documenta la migración y, si puedes, mantén una forma de leer los datos anteriores.
- **Trazabilidad de versiones:** etiquetas, `CHANGELOG` y mensajes de commit que expliquen el porqué.
- **Plan de migración:** para un cambio riesgoso, escribe antes cómo volver atrás y cómo comprobar que el sistema sigue correcto.
- **Higiene del entorno:** dependencias actualizadas y fijadas, sin secretos en el repositorio, respaldos verificados.

La evolución sostenible se apoya en [Pruebas de software](pruebas-de-software.html), [Documentación y colaboración](documentacion-y-colaboracion.html) y [Compilación, despliegue y CI](compilacion-despliegue-y-ci.html).

## Ejemplo trabajado: de la petición a un plan

Supón que te piden: «necesito una agenda para talleres del barrio donde la gente se anote y no se llene de más».

1. **Aclarar el alcance.** ¿Quién administra talleres? ¿Quién reserva? ¿Se usará en una sola computadora o en red? ¿Qué datos personales se guardarán? Para nuestro proyecto: una sola máquina local con datos inventados, sin cuentas ni internet.
2. **Separar requisitos funcionales.** Crear taller con cupo; crear persona; reservar; cancelar; listar; consultar cupo disponible.
3. **Escribir criterios de aceptación.** Por ejemplo: «a) Un taller con cupo 2 acepta dos reservas de personas distintas; b) la tercera devuelve error y no crea reserva; c) cancelar una reserva baja el contador de cupo y permite una nueva reserva». Cada uno se convertirá en una prueba.
4. **Elegir diseño.** Dominio `talleres.py` con funciones validadas y errores propios; persistencia SQLite con restricciones y transacciones; interfaz CLI o web; configuración por argumentos; permisos restrictivos.
5. **Elegir ciclo.** Iterativo en cuatro semanas: semana 1 requisitos y diseño; semana 2 dominio, persistencia y pruebas; semana 3 interfaz y más pruebas; semana 4 documentación, accesibilidad, CI y demostración.
6. **Registrar riesgos y deuda.** Riesgo principal: fechas o cupos mal validados. Mitigación: pruebas de frontera y restricciones `CHECK`. Deuda aceptada: sin autenticación ni concurrencia entre varias máquinas; queda documentada.

El resultado no es un documento enorme: es un rumbo comprobable. El proyecto completo está en [Proyecto integrador de Informática](proyecto-integrador-informatica.html).

## Errores frecuentes

- **Confundir requisitos con soluciones.** «Necesito un botón azul» es una solución; el requisito puede ser «quien usa la aplicación debe distinguir la acción principal». Pregunta qué problema se quiere resolver.
- **Aceptar requisitos no verificables.** «Debe ser intuitivo» no se puede comprobar; conviértelo en criterios como «completar el flujo de reserva en menos de dos minutos sin ayuda».
- **Diseñar de más.** Un marco de trabajo con diez capas para una agenda de tres tablas añade complejidad sin valor. Diseña lo suficiente para cambiar con seguridad.
- **Saltarse las pruebas porque «es un prototipo».** Un prototipo sin pruebas sirve para explorar; en cuanto se usa con datos que importan, deja de ser prototipo y exige otra disciplina.
- **Deuda técnica sin registro.** Si no está escrita, nadie la recuerda hasta que causa un fallo; y entonces el arreglo es más caro.
- **Copiar ceremonias ágiles sin entenderlas.** Reuniones diarias, tableros y estimaciones no sustituyen entregas pequeñas, pruebas y conversación con quien usa el sistema.
- **Cambios enormes y con ramas eternas.** Mezclan temas, son difíciles de revisar y de revertir; integra con frecuencia.
- **Ignorar el mantenimiento.** Un proyecto entregado sin README, pruebas ni licencia se vuelve un misterio en pocas semanas.

## Cómo comprobar lo aprendido

1. Convierte «los usuarios deben poder gestionar sus talleres fácilmente» en al menos tres requisitos verificables. Respuesta esperada: cada uno debe tener sujeto, acción observable y condición de aceptación; por ejemplo, «crear un taller con título, fecha y cupo entre 1 y 40; un cupo de 0 o 41 se rechaza con un mensaje».
2. Escribe dos criterios de aceptación para cancelar una reserva: uno del caso feliz y otro de un error. Respuesta esperada: cancelar una reserva activa la marca como cancelada y libera el cupo; cancelar una reserva inexistente devuelve error sin modificar nada.
3. Clasifica las siguientes tareas como funcional, no funcional o restricción: «registrar una persona», «responder en menos de 2 s», «usar solo biblioteca estándar». Respuesta esperada: funcional, no funcional, restricción.
4. Explica con un ejemplo la diferencia entre cohesión y acoplamiento. Respuesta esperada: cohesión = qué tan relacionadas están las responsabilidades de un módulo; acoplamiento = cuánto depende un módulo de los detalles de otro. Un módulo de reservas que conoce el HTML de la interfaz está mal acoplado.
5. Describe una deuda técnica consciente y cómo la pagarías. Respuesta esperada: por ejemplo, validación mínima en un prototipo con fecha y prueba pendiente; se paga con validación estricta y pruebas antes de usar datos reales.
6. Elige un ciclo de vida para un proyecto personal de cuatro semanas y justifica tu elección. Respuesta esperada: no hay una respuesta única; se espera que menciones riesgo, frecuencia de retroalimentación, entregas pequeñas y capacidad de ajustar el plan.

Aplica estas ideas en [Práctica — pruebas unitarias](practica-pruebas-unitarias.html) y en el [Proyecto integrador de Informática](proyecto-integrador-informatica.html). Para profundizar en el trabajo en equipo y la documentación, lee [Documentación y colaboración](documentacion-y-colaboracion.html).

## Preguntas para seguir explorando

- ¿Qué diferencia hay entre verificación y validación, y por qué un sistema puede pasar todas las pruebas y resolver el problema equivocado?
- ¿Cómo decidirías entre construir una funcionalidad y comprarla o usar una biblioteca existente?
- ¿Qué prácticas de un equipo ágil puedes adoptar en un proyecto individual sin simular un equipo que no tienes?
- ¿Cómo sabrías que una deuda técnica ya es tan grande que conviene reescribir un módulo en lugar de seguir parchándolo?
