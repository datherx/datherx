---
titulo: "El dato y su ciclo de vida: de la captura a la eliminación"
slug: datos-y-ciclo-de-vida
tipo: disciplina
disciplina: Informática
tema: Dato, información, ciclo de vida, calidad, custodia y privacidad
nivel: inicial
estado: verificado
fecha_revision: 2026-12-30
resumen: Qué es un dato, en qué se diferencia de la información y del conocimiento, cómo se organiza su ciclo de vida desde la captura hasta la eliminación, y por qué la calidad, la procedencia, la custodia y la privacidad se deciden en cada etapa.
prerrequisitos:
  - Ninguno; conviene saber qué es una tabla o una hoja de cálculo
fundamentos:
  - Un dato es un registro; la información es un dato con contexto y el conocimiento permite decidir
  - Los datos pueden ser estructurados, semiestructurados o no estructurados
  - El ciclo de vida del dato guía desde la captura hasta la eliminación
  - La calidad y los metadatos determinan si un dato sirve para tomar decisiones
  - Seguridad y privacidad no son lo mismo: una protege el sistema y la otra a las personas
relaciones:
  - relacionado_con:bases-de-datos-relacionales
  - relacionado_con:seguridad-en-sistemas
  - relacionado_con:etica-licencias-y-profesion
  - relacionado_con:estadistica-descriptiva-e-inferencial
  - relacionado_con:metodos-de-investigacion-cuantitativos-y-cualitativos
  - parte_de:informatica-mapa
  - relacionado_con:computacion-distribuida-y-nube
  - relacionado_con:privacidad-tecnologia-y-libertades-civiles

fuentes:
  - NIST — «Privacy Framework» — https://www.nist.gov/privacy-framework
  - OWASP — «Top Ten» — https://owasp.org/www-project-top-ten/
  - OpenStax — «Principles of Data Science» (si está disponible en tu catálogo) — https://openstax.org/subjects
  - ACM, IEEE-CS y AAAI — «CS2023: Knowledge Areas» — https://csed.acm.org/knowledge-areas/
limites:
  - Es una ficha introductoria: presenta la escala y la propiedad de los datos como conceptos; no enseña ETL, streaming ni gobierno de datos a nivel empresarial.
  - No da asesoría legal sobre protección de datos personales ni sobre plazos de retención concretos.
  - La distinción entre seguridad y privacidad se presenta de forma general; cada marco regulatorio tiene sus matices.
  - Las herramientas y formatos mencionados son ejemplos, no una guía exhaustiva.
---

## Dato, información y conocimiento

Un **dato** es una representación mínima de un hecho: «23», «Ana», «2026-12-29», «aprobado». Por sí solo no dice mucho. La **información** aparece cuando el dato se interpreta con contexto: «Ana obtuvo 23 puntos de 30 en el examen del 29 de diciembre y aprobó». El **conocimiento** es lo que permite usar esa información para decidir o explicar: «Ana necesita reforzar los temas 4 y 5 antes de la siguiente evaluación».

Esta distinción parece obvia, pero se olvida en cuanto hay una tabla grande. Un sistema puede tener millones de filas y no saber nada si las columnas no tienen definición, unidad, fecha ni responsable.

## Tipos de datos y formatos

Los datos **estructurados** encajan en un esquema fijo: tablas con filas y columnas, como una hoja de cálculo o una base relacional. Los **semiestructurados** tienen una organización flexible y etiquetas: JSON, XML, CSV con convenciones. Los **no estructurados** no tienen un esquema predefinido: texto libre, imágenes, audio, video.

| Tipo | Ejemplo | Facilidad para consultar | Riesgo frecuente |
|---|---|---|---|
| Estructurado | Tabla de calificaciones | Alta con SQL | Esquema rígido y cambios costosos |
| Semiestructurado | JSON de una API | Media | Campos inconsistentes y anidados |
| No estructurado | Correos, fotos, notas | Baja sin procesamiento | Volumen y privacidad |

## El ciclo de vida del dato

El **ciclo de vida** describe las etapas por las que pasa un dato desde que se origina hasta que se destruye. No es una línea recta: un dato puede volver a procesarse, corregirse o combinarse.

1. **Captura o generación.** Se produce en un formulario, un sensor, una compra, una encuesta o una conversación. Hay que definir qué se recoge y qué no.
2. **Validación.** Se comprueba formato, rango, integridad y duplicados. Una fecha imposible o una calificación de 120 deben rechazarse en la entrada, no después.
3. **Almacenamiento.** Se elige base de datos, archivo, copia de seguridad y permisos. Aquí entran la retención y la cifra.
4. **Procesamiento y análisis.** Se limpia, transforma, agrega y cruza. La calidad de esta etapa depende de la anterior.
5. **Uso y intercambio.** El dato se consulta, se comparte con otras áreas o se publica. Hay que saber con quién, para qué y bajo qué condiciones.
6. **Archivo y eliminación.** Cuando ya no se necesita se archiva o se borra de forma verificable, incluidas las copias.

Un error clásico es pensar que la etapa más importante es el análisis. Si la captura es ambigua o la validación no existe, ningún análisis la arregla.

## Calidad, metadatos y procedencia

La **calidad del dato** se evalúa con dimensiones como exactitud, completitud, consistencia, actualidad y unicidad. Un dato de calidad suficiente para una decisión puede no serlo para otra: para un promedio de grupo basta una precisión razonable; para un historial clínico, no.

Los **metadatos** son datos sobre los datos: quién los creó, cuándo, con qué instrumento, con qué definición de cada campo y bajo qué licencia. Sin metadatos, una columna llamada «edad» puede ser edad al inicio del curso, al final o autodeclarada. La **procedencia** responde de dónde viene cada dato y qué transformaciones sufrió; es imprescindible para auditar resultados y para reproducir un análisis.

## Custodia, privacidad y seguridad

**Seguridad** de datos significa proteger la confidencialidad, integridad y disponibilidad del sistema: controles de acceso, cifrado, respaldos, registro de auditoría. **Privacidad** significa respetar a las personas a las que los datos describen: limitar la recolección, usarlos solo para fines anunciados, permitir el acceso o la corrección y evitar que se reidentifiquen.

Un dato personal identificable (PII) es cualquier dato que permita identificar directa o indirectamente a una persona: nombre, CURP, número de teléfono, matrícula, dirección IP combinada con otros registros. La **seudonimización** sustituye identificadores por códigos, pero no garantiza el anonimato si otros campos permiten reidentificar; la **anonimización** busca que ninguna persona sea razonablemente identificable, algo más difícil de lo que parece.

La custodia define quién responde por el dato a lo largo de su ciclo de vida: quién puede leerlo, quién lo modifica, cuánto se conserva y cómo se elimina. [Seguridad en sistemas](seguridad-en-sistemas.html) profundiza en los mecanismos técnicos; [Ética, licencias y profesión](etica-licencias-y-profesion.html) en las obligaciones profesionales.

## Escala y propiedad de los datos

Cuando el volumen crece de una hoja de cálculo a millones o billones de registros aparecen problemas de **escala**: una máquina ya no alcanza para almacenar o procesar; el costo de mover datos por la red supera al de calcular; los esquemas rígidos estorban cuando las fuentes cambian. Se habla de **datos masivos** (*big data*) cuando el volumen, la velocidad de llegada o la variedad de formatos desbordan las herramientas tradicionales; a veces se añade la veracidad (calidad) y el valor como dimensiones. Las respuestas técnicas incluyen **almacenes de datos** para analítica integrada, **lagos de datos** para guardar crudos en su formato original, procesamiento distribuido (MapReduce, Spark) y muestreo cuando no hace falta leer todo. [Computación distribuida y nube](computacion-distribuida-y-nube.html) explica por qué particionar y replicar es difícil.

La escala también multiplica los riesgos de privacidad: combinar dos bases grandes puede reidentificar a personas aunque cada una esté «anonimizada»; por eso la **minimización** y la **privacidad diferencial** cobran más importancia cuanto más datos se acumulan. [Privacidad, tecnología y libertades civiles](privacidad-tecnologia-y-libertades-civiles.html) desarrolla estas técnicas.

La **propiedad de los datos** es una pregunta distinta de quién los custodia: ¿a quién pertenecen los registros generados por una escuela, una app, un sensor o una red social? La respuesta mezcla ley, contrato y ética. Quien genera un dato (una persona que llena un formulario, una empresa con sus ventas) no siempre es quien lo controla después; los términos de servicio pueden licenciar su uso, y los datos agregados pueden venderse o compartirse. Conviene distinguir:

- **Titularidad:** la persona o entidad a la que se refieren los datos y que conserva derechos (acceso, corrección, supresión en muchos marcos).
- **Custodia:** quien los almacena y responde técnicamente por su seguridad y disponibilidad.
- **Licencia o cesión de uso:** qué permite hacer el titular o el contrato con esos datos, durante cuánto tiempo y con qué fines.
- **Valor derivado:** quién se beneficia de los análisis y modelos entrenados con los datos, y si hubo consentimiento o compensación.

Un ejemplo: una escuela recoge datos de asistencia con un lector biométrico. El alumnado es titular de sus datos; la escuela es custodia; la empresa que provee el lector no debería quedarse con la base para fines publicitarios sin autorización. Documentar propiedad, finalidad y caducidad desde el inicio evita conflictos legales y pérdida de confianza.

## Un ejemplo: datos de una escuela

Imagina un sistema de inscripciones. En la captura se piden nombre, CURP, correo, talla de camiseta y promedio. Antes de guardar, se valida el formato de CURP y correo, se marca la talla como opcional y se explica para qué se usará. En el almacenamiento se separan los datos académicos de los datos de contacto, con permisos distintos. En el uso, la dirección solo ve promedios, nunca CURP. Al egresar, se conserva el expediente el tiempo que exige la normativa y se eliminan los datos que ya no tienen finalidad.

Cada decisión anterior es de diseño, no solo técnica. Quien construye el sistema está decidiendo qué riesgos acepta.

## Conexión con otras disciplinas

[Estadística descriptiva e inferencial](estadistica-descriptiva-e-inferencial.html) parte de datos bien definidos; [Métodos de investigación cuantitativos y cualitativos](metodos-de-investigacion-cuantitativos-y-cualitativos.html) discute cómo recogerlos; [Bases de datos relacionales](bases-de-datos-relacionales.html) muestra cómo estructurarlos y consultarlos.

## Lo que esta ficha no resuelve

- No es un manual de gobierno de datos ni de cumplimiento normativo (LFPDPPP, GDPR u otras leyes).
- No cubre técnicas avanzadas de limpieza, integración de fuentes ni calidad automatizada.
- No enseña a implementar cifrado, control de accesos ni borrado seguro.
- No resuelve dilemas éticos concretos: da criterios para identificarlos y preguntarlos.

## Preguntas para seguir explorando

- ¿Puedes dar un ejemplo de dato que sea útil para una decisión y engañoso para otra?
- ¿Qué diferencia hay entre borrar un registro de una base y borrarlo de todas las copias?
- ¿Por qué sustituir nombres por números no basta para anonimizar?
- ¿Qué metadatos harían falta para auditar la nota final de un curso?
