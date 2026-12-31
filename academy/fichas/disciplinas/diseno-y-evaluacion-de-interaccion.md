---
titulo: "Diseño y evaluación de interacción: investigación de usuarios, prototipado y evaluación formativa y sumativa"
slug: diseno-y-evaluacion-de-interaccion
tipo: disciplina
disciplina: Informática
tema: Investigación con usuarios, prototipado, patrones de diseño, evaluación formativa y sumativa y ética de estudios
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo se conoce a las personas que usarán un sistema sin confundirlas con nosotros mismos, cómo se pasa de la investigación a prototipos y patrones de diseño, y cómo se diseña una evaluación formativa o sumativa con métricas, consentimiento y ética.
prerrequisitos:
  - Haber leído HCI y accesibilidad
  - Haber hecho Práctica — auditar accesibilidad web
fundamentos:
  - Diseñar para otras personas exige investigar sus tareas, contextos y modelos mentales; quien diseña no representa a sus usuarios
  - Las entrevistas, encuestas y observación producen datos cualitativos y cuantitativos con sesgos que hay que reconocer
  - El diseño iterativo alterna investigación, prototipado, evaluación y refinamiento
  - La evaluación formativa mejora el diseño durante el proceso; la sumativa comprueba el resultado contra objetivos
  - Toda evaluación con personas requiere consentimiento informado, privacidad y equilibrio de riesgos
relaciones:
  - prerrequisito:hci-y-accesibilidad
  - prerrequisito:practica-accesibilidad-web
  - relacionado_con:ingenieria-de-software
  - relacionado_con:etica-licencias-y-profesion
  - relacionado_con:graficos-e-interaccion
  - relacionado_con:privacidad-tecnologia-y-libertades-civiles
  - relacionado_con:sistemas-moviles-embebidos-y-robotica
  - parte_de:informatica-mapa
fuentes:
  - MIT OpenCourseWare — «6.831 User Interface Design and Implementation» — https://ocw.mit.edu/courses/6-831-user-interface-design-and-implementation-spring-2011/
  - Nielsen Norman Group — «Formative vs. Summative Evaluations» — https://www.nngroup.com/articles/formative-vs-summative-evaluations/
  - Nielsen Norman Group — «10 Usability Heuristics for User Interface Design» — https://www.nngroup.com/articles/ten-usability-heuristics/
  - Interaction Design Foundation — «User Interviews» — https://www.interaction-design.org/literature/topics/user-interviews
  - W3C WAI — «Designing for Web Accessibility» — https://www.w3.org/WAI/tips/designing/
  - Deceptive Design — «Deceptive Design» — https://www.deceptive.design/
  - Sharp, Rogers y Preece, «Interaction Design: Beyond Human-Computer Interaction» (referencia bibliográfica, sin enlace)
limites:
  - Es una introducción metodológica; no sustituye una formación completa en investigación cualitativa ni en estadística de estudios con usuarios.
  - No enseña a diseñar estudios experimentales formales ni análisis temático avanzado; los ejemplos son cualitativos y de aula.
  - Las técnicas se presentan para sistemas digitales; la investigación con personas en contextos clínicos, educativos o sensibles requiere revisión ética especializada.
  - No cubre herramientas de diseño concretas ni prototipado en hardware; los prototipos se describen en papel o baja fidelidad.
---

## Por qué no basta la intuición

Un sistema puede compilar, pasar pruebas y verse bien, y aun así ser difícil de usar. La disciplina de **interacción humano-computadora (HCI)** estudia cómo las personas perciben, comprenden y operan sistemas interactivos. [HCI y accesibilidad](hci-y-accesibilidad.html) presentó usabilidad, WCAG y evaluación básica. Esta ficha se concentra en el ciclo de **diseño centrado en las personas**: investigar, idear, prototipar, evaluar y refinar.

La primera regla es incómoda: **tú no eres tus usuarios**. Quien programa un formulario conoce el orden de los campos, la jerga del sistema y los atajos; una persona nueva no. Además, las personas difieren en edad, alfabetización digital, idioma, discapacidad, contexto de uso (móvil en la calle, escritorio en oficina, kiosco con guantes) y metas. Diseñar solo para uno mismo produce interfaces que excluyen a quien no comparte nuestra experiencia.

## Investigación de usuarios

La investigación de usuarios recoge evidencia sobre quién usará el sistema, qué necesita y cómo trabaja hoy. No es una encuesta de opinión al final del proyecto: empieza antes de diseñar.

| Método | Tipo de dato | Cuándo conviene | Cuidado principal |
|---|---|---|---|
| Entrevista | Cualitativo, abierto | Descubrir metas, frustraciones y contexto | Pocas personas; no generalizar a todos |
| Encuesta | Cuantitativo, cerrado | Medir prevalencia y satisfacción en mucha gente | Preguntas sesgadas y baja tasa de respuesta |
| Observación contextual | Cualitativo | Ver cómo se hace una tarea real en su entorno | El observador altera el comportamiento |
| Diario de uso | Cualitativo longitudinal | Registrar hábitos durante días o semanas | Abandono y registros incompletos |
| Prueba de usabilidad | Cualitativo + métrico | Ver dificultades con un prototipo | Guion y tareas mal elegidas |
| Analítica de producto | Cuantitativo observacional | Saber qué se usa y dónde se abandona | Correlación no explica el porqué |

### Entrevistas y encuestas

Una **entrevista** puede ser estructurada (preguntas fijas), semiestructurada (guía con margen para profundizar) o abierta. En HCI suele preferirse semiestructurada: se pregunta por experiencias pasadas concretas («cuéntame la última vez que buscaste un trámite en el sitio») en lugar de hipotéticos («¿usarías una función así?»), porque las personas predicen mal su propia conducta. Reglas prácticas:

- Pregunta abiertas, neutrales y una idea por pregunta; evita «¿no crees que este botón rojo es confuso?».
- Escucha más de lo que hablas; no defiendas el diseño.
- Toma notas o graba con permiso; separa observaciones de interpretaciones.
- Al terminar, agrupa patrones y cita evidencias; distingue lo que dijeron de lo que hicieron.

Una **encuesta** sirve para medir algo concreto en una muestra más grande. Cuidados: redacción clara, opciones exhaustivas y mutuamente excluyentes, escalas consistentes, prueba piloto y tasa de respuesta. Si encuestas a quienes ya usan el sistema, tienes **sesgo de supervivencia**: no estás oyendo a quienes se rindieron.

### Personas, escenarios y modelo mental

Los hallazgos se sintetizan en **personas** (arquetipos basados en datos reales, no estereotipos inventados), **escenarios** (relatos de una tarea en contexto) y **mapas de experiencia**. Un **modelo mental** es la imagen que la persona tiene del sistema; si el diseño no coincide con ella, aparecen errores. Por ejemplo, si alguien espera que «guardar» un borrador lo conserve al cerrar la pestaña y el sistema solo guarda al pulsar «enviar», el fallo es de modelo, no de la persona.

## Diseño iterativo, prototipos y patrones

El **diseño iterativo** repite ciclos cortos: investigar → idear alternativas → prototipar → evaluar → refinar. La meta no es acertar al primer intento, sino descubrir errores cuando son baratos. Un prototipo es una versión simplificada del sistema para responder una pregunta:

| Tipo | Fidelidad | Ventaja | Riesgo |
|---|---|---|---|
| Boceto en papel | Muy baja | Barato, rápido, invita a critique | No prueba interacción real |
| Wireframe digital | Baja | Fácil de compartir y editar | Se confunde con diseño visual |
| Prototipo interactivo | Media | Prueba flujos y navegación | Esfuerzo y costo |
| Maqueta funcional | Alta | Mide rendimiento y viabilidad | Apego y costo de cambio |

**Prototipado en papel:** dibuja pantallas, usa varias hojas para los estados y pide a la persona que «haga clic» con el dedo mientras tú cambias las hojas. Funciona sorprendentemente bien para detectar problemas de flujo antes de escribir código. **Wizard of Oz** simula una función aún inexistente: una persona responde detrás de escena; sirve para probar asistentes o recomendaciones sin construir el sistema.

Los **patrones de diseño de interacción** son soluciones conocidas a problemas recurrentes: navegación con migas, formularios multi-paso, búsqueda con filtros, carrito, retroalimentación de carga, estados vacíos, mensajes de error accionables, confirmación de acciones destructivas con opción de deshacer. Usar un patrón conocido reduce la carga cognitiva, pero aplicarlo sin entender el contexto produce diseño por plantilla. Los heurísticos de Nielsen (visibilidad del estado, correspondencia con el mundo real, control del usuario, consistencia, prevención de errores, reconocimiento sobre recuerdo, flexibilidad, estética y minimalismo, ayuda a reconocer y recuperarse de errores, ayuda y documentación) siguen sirviendo como lista de revisión.

### Accesibilidad desde el diseño

La accesibilidad no es una revisión al final. [Práctica — auditar accesibilidad web](practica-accesibilidad-web.html) enseña a comprobarla; aquí basta recordar que cada prototipo debe considerar teclado, lectores de pantalla, contraste, tamaño de texto, subtítulos y lenguaje claro desde el inicio. Los principios de **diseño universal** proponen siete ideas: uso equitativo, flexibilidad, uso simple e intuitivo, información perceptible, tolerancia al error, bajo esfuerzo físico y tamaño y espacio para aproximación y uso. Son una guía de diseño, no una prueba automática.

## Evaluación: formativa frente a sumativa

**Evaluación formativa** ocurre durante el diseño para mejorar el prototipo. **Evaluación sumativa** ocurre cuando el diseño está más terminado para decidir si cumple objetivos o compararlo contra otra versión. No son opuestas: son momentos distintos.

| Aspecto | Formativa | Sumativa |
|---|---|---|
| Pregunta | ¿Por qué se atoran aquí? | ¿Cumple la meta de usabilidad? |
| Momento | Durante el diseño | Al final o entre versiones estables |
| Muestra | Pocas personas, cualitativo | Más personas, métrico |
| Prototipo | Papel o baja fidelidad | Alta fidelidad o producto |
| Decisión | Cambiar o iterar | Aprobar, lanzar o comparar |

### Métricas de evaluación

- **Tasa de éxito:** porcentaje de tareas completadas sin ayuda.
- **Tiempo por tarea:** mediana y dispersión; menos sensible a valores atípicos que el promedio.
- **Errores y tasa de error:** cuántos y de qué tipo.
- **Eficiencia:** pasos o clics por tarea frente al mínimo posible.
- **Satisfacción percibida:** cuestionarios estandarizados como SUS (*System Usability Scale*) o escalas de carga mental; el NPS mide lealtad, no usabilidad.
- **Accesibilidad y accesibilidad emocional:** tareas completadas con lector de pantalla, teclado o zoom; frustración observada.

Un estudio pequeño con **5 a 8 personas** suele descubrir la mayoría de los problemas graves de usabilidad en un flujo; no sirve para estimar tasas con precisión estadística. Si necesitas comparar dos diseños, un experimento **A/B** asigna al azar a las personas a cada versión y compara una métrica, cuidando el tamaño de muestra, la duración y que no se midan efectos estacionales.

### Cómo redactar un guion de prueba

1. **Objetivo:** qué decisión quieres tomar.
2. **Participantes:** a quién reclutas y cómo (evita solo a colegas).
3. **Tareas:** realistas, con contexto y sin pistas de la interfaz.
4. **Guion de apertura:** «Esto prueba el diseño, no a ti; puedes abandonar cuando quieras; piensa en voz alta si te resulta cómodo».
5. **Observación:** qué mides y qué notas; no ayudes salvo bloqueo total.
6. **Cierre:** preguntas abiertas sobre dificultades y expectativas.

**Ética de la evaluación:** consentimiento informado, explicación del propósito, derecho a retirarse sin consecuencia, protección de datos personales (no grabar de más), pago o compensación justa y revisión ética institucional si el estudio involucra poblaciones vulnerables o riesgos. No se engaña sin razón ni sin informe posterior.

## Responsabilidad, bienestar y límites del diseño

La evaluación no termina en la tarea: hay que preguntar si el sistema respeta a las personas. Los **patrones oscuros** son diseños que Benefician al negocio a costa de la autonomía del usuario: suscripciones difíciles de cancelar, confirmaciones culposas, opciones predeterminadas invasivas, urgencia falsa, cuentas regresivas. Los marcos legales de accesibilidad (por ejemplo ADA en Estados Unidos, EN 301 549 en Europa) y de protección de datos exigen cumplimiento; el bienestar digital (notificaciones compulsivas, uso problemático) es parte del diseño responsable. La sostenibilidad también cuenta: interfaces más ligeras, menos peticiones y menos datos consumen menos energía.

## Cómo comprobar lo aprendido

1. Tu equipo quiere cambiar el menú de navegación porque «a nosotros nos parece confuso». ¿Qué método de investigación usarías antes de cambiarlo y qué preguntarías? Respuesta esperada: entrevistas o prueba de usabilidad con personas del perfil; preguntar por tareas reales y observar dónde buscan, no pedir opinión sobre el menú.
2. Clasifica: probar un boceto en papel con 4 estudiantes para decidir si el flujo se entiende es evaluación ___; medir en 200 personas si el nuevo checkout reduce el abandono es evaluación ___. Respuesta esperada: formativa; sumativa.
3. Escribe una pregunta de entrevista no sesgada sobre la búsqueda de estacionamiento en una app y una versión sesgada de la misma. Respuesta esperada: abierta sobre la última vez que buscó estacionamiento; la sesgada sugiere que la función actual es mala.
4. ¿Por qué 5 personas no bastan para afirmar «el 90 % de los usuarios prefiere la versión A»? Respuesta esperada: muestra pequeña y no aleatoria; para estimar una proporción con precisión hace falta una muestra representativa mucho mayor.
5. Menciona tres elementos que deben aparecer en el consentimiento de una prueba de usabilidad. Respuesta esperada: propósito, voluntariedad y derecho a retirarse, uso de datos/grabaciones, duración y contacto.
6. Un sitio esconde el botón de cancelar suscripción y añade varias pantallas de culpa. ¿Cómo se llama este patrón y qué principio de diseño responsable viola? Respuesta esperada: patrón oscuro; respeta la autonomía, libertad de elección y transparencia.

## Lo que esta ficha no resuelve

- No forma investigadores cualitativos ni enseña análisis estadístico de estudios con usuarios.
- No sustituye pruebas de accesibilidad con tecnologías de apoyo reales ni revisiones de especialistas.
- No cubre diseño visual avanzado, diseño de sonido, realidad aumentada ni investigación en poblaciones clínicas.
- No da plantillas de consentimiento válidas para cualquier país; eso requiere revisión ética e institucional local.

## Preguntas para seguir explorando

- ¿Qué sesgo puede introducir reclutar participantes solo de tu círculo cercano?
- ¿Cómo adaptarías una prueba de usabilidad para una persona que usa lector de pantalla?
- ¿Cuándo un prototipo en papel es mejor que uno interactivo?
- ¿Qué métrica usarías para evaluar una herramienta de accesibilidad y cuál para un videojuego?
- ¿Dónde trazas el límite entre persuasión legítima y patrón oscuro?
