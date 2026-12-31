---
titulo: "Documentación y colaboración: README, commits, revisión de código y equipo"
slug: documentacion-y-colaboracion
tipo: disciplina
disciplina: Informática
tema: Documentación técnica, mensajes de commit, revisión de código y colaboración
nivel: profundo
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo escribir documentación que otra persona pueda usar, organizar README y guías, redactar mensajes de commit y cambios revisables, revisar código con respeto y criterios claros y documentar decisiones y versiones en un proyecto de software.
prerrequisitos:
  - Haber leído Control de versiones
  - Haber leído Ingeniería de software o entender requisitos y diseño
  - Haber publicado o compartido algún proyecto pequeño
fundamentos:
  - La documentación es parte del producto, no un adorno que se escribe al final si sobra tiempo
  - Cada documento sirve a una necesidad: aprender, resolver, consultar o entender
  - Un buen mensaje de commit explica el porqué y facilita revertir o revisar
  - La revisión de código mejora el producto y comparte conocimiento; no es una auditoría punitiva
  - Los cambios pequeños, con un solo tema, son más fáciles de revisar y de corregir
  - El control de versiones, el changelog y las decisiones registradas conservan la memoria del proyecto
relaciones:
  - parte_de:informatica-mapa
  - prerrequisito:control-de-versiones
  - prerrequisito:ingenieria-de-software
  - relacionado_con:etica-licencias-y-profesion
  - relacionado_con:compilacion-despliegue-y-ci
  - relacionado_con:proyecto-integrador-informatica
  - relacionado_con:diseno-y-evaluacion-de-interaccion
  - relacionado_con:hci-y-accesibilidad
  - relacionado_con:ingenieria-de-software

fuentes:
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Software Engineering — https://csed.acm.org/software-engineering/
  - Diátaxis — «A systematic framework for technical documentation» — https://diataxis.fr/
  - Write the Docs — «Guide» — https://www.writethedocs.org/guide/index.html
  - Chacon y Straub — Pro Git (2.ª edición) — https://git-scm.com/book/es/v2
  - Conventional Commits — «Especificación de Conventional Commits» — https://www.conventionalcommits.org/es/v1.0.0/
  - Keep a Changelog — «Keep a Changelog» — https://keepachangelog.com/es-ES/1.1.0/
  - Semantic Versioning — «Versionado Semántico 2.0.0» — https://semver.org/lang/es/
  - GitHub Docs — «GitHub flow» — https://docs.github.com/es/get-started/using-github/github-flow
  - W3C — «Style Guide for Online Hypertext» — https://www.w3.org/Provider/Style/URI
limites:
  - La ficha se enfoca en documentación técnica y colaboración en repositorios Git; no cubre manuales de usuario extensos, documentación regulada ni gestión de proyectos de una organización grande.
  - Se mencionan GitHub y sus flujos como ejemplo; los principios aplican a otros hospedadores y a trabajo local con ramas.
  - Las plantillas son mínimas y deben adaptarse al tamaño del proyecto; un proyecto personal no necesita la burocracia de uno con decenas de colaboradores.
  - Los ejemplos usan datos y autores inventados; la comunicación oral, la dinámica de equipos y la diversidad se presentan como prácticas, no se incluye información personal real ni credenciales.
---

## Objetivo de aprendizaje

Al terminar podrás escribir un README que permita ejecutar tu proyecto sin ayuda, distinguir los tipos de documentación técnica y cuándo usar cada uno, redactar mensajes de commit claros con un estilo consistente, preparar un cambio pequeño para revisión, revisar el código de otra persona con comentarios accionables y respetuosos, y mantener un changelog y registro de decisiones.

## Por qué documentar y para quién

Escribir documentación es una forma de **pensar más claro** y de respetar el tiempo de quien llega después, que muchas veces serás tú mismo en unas semanas. Un proyecto sin documentación obliga a leer todo el código para descubrir cómo se ejecuta, qué datos necesita y qué no hace. Con documentación, cualquier persona puede evaluarlo, usarlo o colaborar.

Antes de escribir, responde:

- **¿Quién es la persona lectora?** ¿Alguien que solo quiere usar el programa, alguien que va a instalarlo, alguien que va a modificarlo o tu yo del futuro?
- **¿Qué necesita hacer?** ¿Aprender desde cero, resolver una tarea concreta, consultar una función o entender por qué se tomó una decisión?
- **¿Cuándo la leerá?** La guía de inicio se lee una vez; la referencia se consulta muchas veces; las decisiones se leen cuando alguien quiere cambiar algo.

La documentación que no responde a una necesidad concreta se vuelve ruido. Y la que miente es peor que la que falta: si cambias el código y no actualizas la guía, la próxima persona perderá tiempo confiando en ella.

## Tipos de documentación

El marco **Diátaxis** propone cuatro tipos según dos ejes: estudiar frente a trabajar, y entender frente a hacer.

| Tipo | Para qué sirve | Ejemplo en un proyecto |
|---|---|---|
| Tutorial | Guiar a una persona novata paso a paso en un primer aprendizaje | «Primeros pasos: crea tu primera reserva en 5 minutos» |
| Guía práctica (*how-to*) | Resolver una tarea concreta sin enseñar todo desde cero | «Cómo importar datos desde un archivo CSV» |
| Referencia | Describir con precisión la interfaz, opciones, códigos y formatos | Tabla de subcomandos, formato de la base, códigos HTTP |
| Explicación | Aclarar conceptos, decisiones y por qué el sistema funciona así | «Por qué el servicio escucha solo en 127.0.0.1» |

No todas las fichas de un proyecto necesitan los cuatro tipos. Lo importante es no mezclarlos en un solo archivo interminable: un tutorial no debería ser también una referencia completa, y una referencia no debería obligar a leer un tutorial. Para un proyecto personal, un buen **README** y una guía de uso suelen cubrir el 80 % de las necesidades.

### Estructura de un buen README

Un README es la puerta de entrada al repositorio. Para que otra persona pueda ejecutar tu proyecto sin preguntarte, incluye:

1. **Nombre y una frase** que diga qué hace el proyecto y para quién.
2. **Estado** (versión, en desarrollo, limitaciones conocidas).
3. **Requisitos** (versión de Python, sistema operativo, herramientas necesarias).
4. **Instalación o preparación** con comandos copiables y rutas de ejemplo.
5. **Uso** con un ejemplo real y su salida esperada.
6. **Cómo correr las pruebas** y qué debe aparecer si todo va bien.
7. **Estructura del proyecto** (breve) y decisiones relevantes.
8. **Límites y seguridad** (qué no hace, qué datos no debe recibir).
9. **Licencia** y cómo citar o contribuir.

Evita:

- Instrucciones que asumen que la otra persona tiene tu mismo usuario, carpeta o sistema. Usa rutas relativas o `/tmp/...` y explica cómo adaptarlas.
- Copiar salidas inventadas. Mejor pegar una salida real y breve.
- Un README que promete funciones que aún no están; si algo está planeado, márcalo como «planificado» o déjalo fuera.
- Credenciales, rutas personales, direcciones de servidores internos ni nombres de personas sin permiso.

## Documentación dentro del código

El código bien escrito ya dice **qué** hace; los comentarios deben decir **por qué** o advertir consecuencias:

```python
# Mal: repite lo que el código ya dice
# suma uno al contador
contador += 1

# Mejor: explica una decisión que no se deduce del código
# El límite es 999 por la restricción CHECK de la base;
# cambiarlo aquí exige migrar la tabla.
if cantidad > 999:
    raise ValueError("cantidad fuera de rango")
```

Convenciones útiles:

- **Nombres claros:** `calcular_total`, `reservas_activas`, `validar_fecha`; evita `x`, `aux`, `cosa2`.
- **Docstrings** en funciones públicas y módulos: qué hace, parámetros, retorno y errores que lanza. No sustituyen a las pruebas, pero ayudan a usar la interfaz.
- **Ejemplos en docstrings** con `doctest` cuando son estables; si el ejemplo se desactualiza, se convierte en ruido.
- **Comentarios de bloque** para explicar una decisión, una fórmula, un formato externo o una restricción; no para narrar cada línea.
- **Registro de decisiones** (ADR) para lo arquitectónico: contexto, decisión, alternativas y consecuencias, como se explica en [Ingeniería de software](ingenieria-de-software.html).

## Mensajes de commit y cambios revisables

Un **commit** es una unidad de cambio con un mensaje que explica por qué existe. Un buen mensaje permite a otra persona (o a ti dentro de un mes) entender qué se hizo, sin abrir el diff completo.

Características de un buen mensaje:

- **Asunto breve** (idealmente 50-72 caracteres), en imperativo: «Añade validación de cupo», no «Añadí validación» ni «cambios».
- **Por qué**, si no es obvio: «Evita reservas duplicadas», «Corrige el redondeo de centavos».
- **Un solo tema por commit.** Mezclar un arreglo, una refactorización y un cambio de estilo en un commit dificulta revisar y revertir.
- **Cuerpo opcional** cuando hace falta contexto, enlaces o una decisión pendiente.

Un estilo muy extendido es **Conventional Commits**: `tipo(alcance): descripción`, con tipos como `feat`, `fix`, `docs`, `test`, `refactor`, `build`, `ci` y `chore`. Un ejemplo:

```text
feat(reservas): rechaza cursos duplicados por persona

Evita que una misma persona ocupe dos lugares del mismo taller.
Añade una restricción UNIQUE y una prueba de integración.
```

No es obligatorio usar Conventional Commits en un proyecto personal, pero sí lo es que los mensajes sean claros y consistentes. Los mensajes pueden enlazar una incidencia o un ADR.

### Ramas, cambios pequeños y GitHub flow

El flujo **GitHub flow** es sencillo:

1. `main` siempre debe estar en estado funcional.
2. Para cada cambio, crea una rama corta (`mejora/validar-cupo`).
3. Haz commits pequeños y claros.
4. Abre una propuesta de cambio (*pull request* o *merge request*) cuando quieras retroalimentación.
5. Solicita revisión, ajusta si hace falta y ejecuta las pruebas.
6. Fusiona en `main` cuando esté aprobado y las validaciones pasen; borra la rama.

En proyectos locales sin plataforma remota, el mismo ciclo se puede hacer con ramas y una revisión propia cuidadosa, o pidéndole a otra persona que lea el diff. Los principios son:

- **Cambios pequeños:** más fáciles de revisar y de revertir.
- **Un tema por rama:** si la rama crece demasiado, divídela.
- **Integración frecuente:** no dejes una rama meses sin fusionar; los conflictos crecen.
- **Mensajes que expliquen:** un título de PR debe resumir el cambio; la descripción dice qué se probó y qué queda pendiente.

## Revisión de código

Revisar código no es buscar culpables. Es una conversación sobre el cambio: ¿resuelve el problema?, ¿es claro?, ¿tiene pruebas?, ¿introduce riesgos?, ¿respeta el estilo y los límites del proyecto? Una buena revisión mejora el producto y comparte conocimiento en ambas direcciones.

### Para quien revisa

- **Empieza por lo importante:** corrección, seguridad, pruebas, datos y compatibilidad; después estilo y detalles.
- **Sé específico y accionable:** «En `reservar`, si el taller no existe se lanza `KeyError`; ¿qué código HTTP debería devolver?» es mejor que «esto está mal».
- **Separa bloqueantes de sugerencias:** marca lo que impide fusionar y lo que es una idea opcional; no todo comentario tiene la misma urgencia.
- **Explica el porqué:** cita el requisito, el caso límite o la convención que motiva el comentario.
- **Reconoce lo bueno:** si una prueba cubre un caso difícil o el código queda más simple, dilo; la revisión no es solo una lista de defectos.
- **No reescribas todo a tu gusto:** distingue «esto es un error» de «yo lo haría distinto». Las preferencias de estilo deben estar en una guía o dejarse pasar.
- **Vuelve a revisar** después de los cambios y cierra las conversaciones cuando estén resueltas.

### Para quien recibe la revisión

- **No lo tomes como algo personal:** el comentario es sobre el código, no sobre ti.
- **Pregunta si algo no está claro** y propón alternativas con argumentos.
- **Responde cada comentario** con lo que hiciste o por qué no lo aplicaste.
- **Agrupa tus respuestas** en commits nuevos; evita reescribir la historia de una rama ya compartida sin necesidad.
- **Agradece:** revisar lleva tiempo y beneficia al proyecto.

### Lista de comprobación para revisar un cambio

1. ¿El título y la descripción explican qué problema resuelve?
2. ¿El cambio hace lo que dice sin romper lo anterior?
3. ¿Hay pruebas para el caso normal, los límites y los errores?
4. ¿Los datos se validan y las consultas están parametrizadas?
5. ¿Se manejan los errores sin filtrar información interna?
6. ¿La documentación y el changelog se actualizaron si hace falta?
7. ¿Hay secretos, rutas personales o datos reales?
8. ¿Los nombres y la estructura son coherentes con el resto del proyecto?
9. ¿El cambio es suficientemente pequeño y está en el lugar correcto?
10. ¿Quedan pendientes declarados y se puede revertir con facilidad?

## Versiones, changelog y memoria del proyecto

El **versionado semántico** propone `MAYOR.MENOR.PARCHE`:

- `MAYOR`: cambios incompatibles en la interfaz o el formato de datos.
- `MENOR`: funcionalidad nueva compatible.
- `PARCHE`: correcciones compatibles.

Un proyecto de práctica puede quedarse en `0.x` mientras su interfaz cambia; el número debe ser coherente con lo que prometes. Cuando publiques una versión, etiqueta el commit (`git tag -a v0.3.0 -m "Versión 0.3.0"`) y registra los cambios.

Un **CHANGELOG** legible (por ejemplo, siguiendo *Keep a Changelog*) agrupa los cambios por versión y por tipo: añadido, cambiado, corregido, eliminado, seguridad. No es una copia de `git log`; es un resumen para personas que usan el proyecto. Ejemplo:

```markdown
## [0.3.0] - 2026-12-20

### Añadido
- Comando `listar` con filtro por fecha y taller.

### Corregido
- El cupo vuelve a estar disponible al cancelar una reserva.
```

Junto con los commits, las etiquetas, los ADR y las incidencias, el changelog forma la **memoria del proyecto**. Sin ella, las decisiones se pierden y se repiten discusiones ya resueltas.

## Documentar la colaboración y los límites

Si trabajas con otras personas, acuerda de forma explícita:

- **Dónde se discute:** incidencias para tareas y errores, propuestas de cambio para revisar código, chat solo para lo urgente o informal.
- **Cómo se decide:** quién puede fusionar, cuándo se necesita revisión, cómo se resuelven desacuerdos técnicos.
- **Reglas de conducta:** trato respetuoso, sin acoso ni comentarios despectivos; si el proyecto es público, conviene un archivo de contribución y un código de conducta.
- **Licencia y propiedad:** quién es titular de los derechos, bajo qué licencia se publica y cómo se atribuyen contribuciones externas (ver [Ética, licencias y profesión](etica-licencias-y-profesion.html)).
- **Declaración de ayuda de IA:** si usas asistentes de IA para escribir código o documentación, indícalo y asegúrate de poder explicar y mantener cada línea que entregas.

En un proyecto individual también aplican algunas de estas reglas: documenta tus decisiones, escribe para tu yo futuro y pide revisión cuando puedas. La colaboración empieza por hacer que otra persona pueda entender tu trabajo sin interrogarte.

## Comunicación, audiencias y conflictos

Documentar es una forma de comunicación; también hay que hablar. En un proyecto real hay **partes interesadas** (*stakeholders*) con intereses distintos: quien solicita una función, quien la va a usar, quien mantiene el sistema, quien paga, quien tendrá que auditar. Un mismo cambio se explica de forma distinta a cada audiencia:

- **Personas usuarias:** qué pueden hacer ahora, cómo, qué cambió y qué hacer si algo falla; sin jerga innecesaria.
- **Personas desarrolladoras:** decisiones, contratos, cómo probar, cómo extender; sí con detalles técnicos.
- **Quien dirige o patrocina:** problema, alcance, riesgos, costo/tiempo estimado y valor esperado.
- **Auditoría o cumplimiento:** controles, trazabilidad, licencias y manejo de datos.

Buenas prácticas de comunicación oral y escrita: presentar el contexto antes del detalle, decir qué se decidió y por qué, escuchar sin interrumpir, comprobar que se entendió pidiendo a la otra persona que lo reformule, y distinguir hechos de opiniones. La **accesibilidad** también aplica a la comunicación: ofrecer subtítulos y transcripciones en reuniones grabadas, material en texto legible por lector de pantalla, buen contraste, sin depender del color o de solo audio. La **competencia cultural** implica adaptar ejemplos, idioma, horarios y formas de trabajo a personas de distintas regiones, edades, géneros, niveles educativos y contextos; no asumir que todo el mundo usa las mismas metáforas o referencias.

Los **conflictos** son normales: dos personas pueden querer una solución distinta por información o prioridades diferentes, no por maldad. Estrategias útiles: centrarse en el problema y no en la persona, separar hechos de interpretaciones, buscar intereses compartidos (calidad, plazo, claridad), documentar acuerdos y escalar cuando haga falta. Un desacuerdo técnico en una revisión no es un ataque; la crítica debe ser específica y sobre el código o la decisión.

## Equipos, roles y colaboración inclusiva

En un equipo de software se reparten roles y responsabilidades. Algunos modelos clásicos: **propietario del producto** (prioriza qué construir), **líder técnico o arquitecto** (cuida decisiones técnicas), **desarrolladores**, **personas encargadas de pruebas o calidad**, **operaciones** (despliegue y confiabilidad) y **seguridad**. No son compartimentos rígidos; en equipos pequeños se combinan, pero conviene explicitar quién decide qué, cómo se revisa y cómo se informa un bloqueo.

Procesos de equipo que funcionan:

- **Acuerdos visibles:** cómo se nombran ramas y commits, qué revisión se exige, tiempos de respuesta, horario de reuniones, canal para urgentes.
- **Reuniones cortas con propósito:** sincronización diaria o semanal para detectar bloqueos, no para reportar horas; actas breves de decisiones.
- **Revisión por pares:** nadie integra sus propios cambios sin revisión cuando el proyecto lo permite. La revisión se hace con respeto y hechos; [Revisión de código](#revision-de-codigo) ya da listas concretas.
- **Programación por parejas (*pair programming*):** dos personas escriben código juntas, una conduce el teclado y otra revisa, piensa en casos límite y propone. Alternar roles evita que una dependa de la otra y acelera el traspaso de conocimiento. En remoto funciona con pantalla compartida y turnos cortos. No es obligatoria todo el tiempo: se usa con ventaja en tareas complejas o cuando alguien está aprendiendo.
- **Retrospectivas:** al final de un ciclo, qué funcionó, qué no y qué se probará distinto. Sin culpar a individuos.
- **Reconocimiento y crédito:** registrar autoría en commits y documentos, agradecer contribuciones, no apropiarse del trabajo ajeno. En proyectos abiertos, respetar el código de conducta y las normas de contribución.

**Diversidad e identidad:** equipos con personas diversas (formación, género, origen, edad, experiencia, neurodivergencia) suelen detectar mejor los supuestos ocultos, por ejemplo en accesibilidad, sesgos o usos no previstos. Para que esa diversidad rinda hace falta un entorno seguro: **lenguaje y comportamiento inclusivos**, sin bromas discriminatorias, sin interrumpir sistemáticamente a quien habla distinto, usando nombres y pronombres que cada persona prefiera, evitando chistes que refuercen estereotipos y dando espacio para opiniones que no son la mayoría. La **influencia profesional** no se ejerce por cargo: se construye con argumentos, evidencia, confianza ganada, mentoría y consistencia. Un equipo inclusivo también decide con transparencia y documenta por qué se tomó una decisión.

## Errores frecuentes

- **README desactualizado.** Cambias un comando y la guía sigue mostrando el anterior; incluir el README en la lista de comprobación de los cambios evita que se seque.
- **Documentación que repite el código.** Comentar cada línea con lo que ya dice el código agrega ruido; comenta el porqué, las restricciones y los casos raros.
- **Commits gigantes con mensajes como «varios cambios».** No se pueden revisar ni revertir bien; divide por tema.
- **Pull requests eternos.** Ramas abiertas semanas acumulan conflictos y pierden contexto; integra con frecuencia.
- **Revisión como ataque personal.** Comentarios vagos o sarcásticos desalientan; critica el código con argumentos y ofrece alternativas.
- **Ignorar la revisión.** Fusionar sin leer cuando otro pidió cambios rompe la confianza y deja pasar errores.
- **Sin changelog ni versiones.** Quien usa el proyecto no sabe qué cambió ni si puede actualizar sin romper flujos.
- **Ocultar límites.** Un README que presenta el proyecto como «seguro» o «completo» cuando falta autenticación o revisión engaña a quien confía en él.
- **Publicar datos personales en ejemplos.** Usa datos inventados y correos en `example.invalid`; nunca copies registros reales en documentación o capturas.

## Cómo comprobar lo aprendido

1. Reescribe este mensaje de commit para que sea útil: `cambios`. Respuesta esperada: uno que diga el tema y el porqué, por ejemplo `fix(reservas): libera el cupo al cancelar una reserva`.
2. Enumera los cuatro tipos de documentación de Diátaxis y da un ejemplo de cada uno para tu proyecto. Respuesta esperada: tutorial (primeros pasos), guía práctica (cómo importar datos), referencia (subcomandos), explicación (por qué se usa SQLite).
3. Toma una función tuya sin docstring y escribe uno que explique parámetros, retorno y errores. Respuesta esperada: docstring breve y veraz; no debe redundar con el nombre ni prometer lo que no hace.
4. Escribe tres comentarios de revisión para un cambio que añade una ruta HTTP sin validar el tamaño del cuerpo. Respuesta esperada: uno bloqueante sobre el límite de tamaño, uno que pida una prueba para el 413 y una sugerencia sobre el mensaje de error; todos específicos y con el porqué.
5. ¿Por qué un changelog no debe ser simplemente la salida de `git log`? Respuesta esperada: porque quien lo lee busca qué cambió en cada versión y su impacto, no la lista de commits internos.
6. Explica qué información nunca debería aparecer en un README público. Respuesta esperada: credenciales, tokens, rutas personales, datos de personas reales, direcciones internas que faciliten ataques y cualquier información confidencial.

Aplica estas ideas en el [Proyecto integrador de Informática](proyecto-integrador-informatica.html) y revisa [Compilación, despliegue y CI](compilacion-despliegue-y-ci.html) para automatizar las comprobaciones.

## Preguntas para seguir explorando

- ¿Cómo decidirías si una decisión merece un ADR o basta un comentario en el código?
- ¿Qué diferencia hay entre una guía de contribución y un código de conducta?
- ¿Cómo documentarías una API para que otra persona pueda usarla sin leer el código fuente?
- ¿Qué riesgos tiene copiar documentación generada por una herramienta sin revisarla?
- ¿Cómo medirías si tu documentación sirve sin preguntar directamente a todas las personas que la usan?
