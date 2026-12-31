---
titulo: "Ética, licencias y profesión: responsabilidad, privacidad y propiedad intelectual"
slug: etica-licencias-y-profesion
tipo: disciplina
disciplina: Informática
tema: Ética profesional, privacidad, licencias de software y contenido, atribución y divulgación responsable
nivel: profundo
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo actuar con responsabilidad profesional en Informática, proteger la privacidad y la seguridad de las personas, distinguir software libre, código abierto y propietario, elegir y cumplir licencias de software, contenido y datos, atribuir fuentes y declarar el uso de IA.
prerrequisitos:
  - Haber leído Investigar antes de asumir, Seguridad en sistemas y Control de versiones
  - Haber publicado o compartido algún proyecto con código y fuentes de terceros
fundamentos:
  - La ética profesional busca minimizar daños y actuar con honestidad, justicia y responsabilidad
  - La privacidad exige minimizar datos, pedir consentimiento cuando corresponde y proteger lo recopilado
  - Sin licencia explícita, el código y el contenido tienen derechos reservados por defecto
  - Software libre y código abierto no son sinónimos exactos, aunque comparten libertades prácticas
  - Las licencias permisivas y las copyleft tienen reglas distintas de atribución y redistribución
  - La divulgación responsable de vulnerabilidades y la transparencia sobre la IA son deberes profesionales
relaciones:
  - parte_de:informatica-mapa
  - prerrequisito:investigar-y-verificar
  - prerrequisito:seguridad-en-sistemas
  - prerrequisito:control-de-versiones
  - relacionado_con:documentacion-y-colaboracion
  - relacionado_con:inteligencia-artificial-fundamentos
  - relacionado_con:hci-y-accesibilidad
  - relacionado_con:proyecto-integrador-informatica
  - relacionado_con:privacidad-tecnologia-y-libertades-civiles
  - relacionado_con:computacion-distribuida-y-nube
  - relacionado_con:diseno-y-evaluacion-de-interaccion

fuentes:
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Society, Ethics, and Professionalism — https://csed.acm.org/society-ethics-and-professionalism/
  - Association for Computing Machinery — «ACM Code of Ethics and Professional Conduct» — https://www.acm.org/code-of-ethics
  - W3C — «Ethical Web Principles» — https://www.w3.org/TR/ethical-web-principles/
  - Free Software Foundation — «La definición de software libre» — https://www.gnu.org/philosophy/free-sw.es.html
  - Free Software Foundation — «Preguntas frecuentes sobre la Licencia Pública General de GNU (GPL)» — https://www.gnu.org/licenses/gpl-faq.es.html
  - Open Source Initiative — «The Open Source Definition» — https://opensource.org/osd
  - Open Source Initiative — «Licenses & Standards» — https://opensource.org/licenses
  - Creative Commons — «Licenses» — https://creativecommons.org/licenses/
  - SPDX — «SPDX License List» — https://spdx.org/licenses/
  - Choose a License — «GNU General Public License v3.0» — https://choosealicense.com/licenses/gpl-3.0/
  - Apache Software Foundation — «Apache License 2.0» — https://www.apache.org/licenses/LICENSE-2.0
  - Open Source Initiative — «The MIT License» — https://opensource.org/license/mit
limites:
  - La ficha introduce ética, licencias y responsabilidad profesional; no es asesoría legal. Para contratos, licencias comerciales, cumplimiento regulatorio o propiedad intelectual conviene consultar a una persona especializada.
  - La compatibilidad de licencias se resume de forma práctica; siempre hay que leer el texto de la licencia y el contexto de uso antes de decidir.
  - La propiedad intelectual se introduce por tipo (derechos de autor, patentes, marcas, secretos, IDIP); no se cubre en detalle legislación laboral ni protección de datos de una jurisdicción concreta.
  - Los ejemplos usan proyectos inventados o el propio proyecto DatherX; las decisiones de licencia de tu proyecto deben adaptarse a tus objetivos y a los derechos de terceros.
---

## Objetivo de aprendizaje

Al terminar podrás explicar qué es la ética profesional en Informática y cómo se relaciona con la ley, aplicar criterios de privacidad y minimización de datos, distinguir software libre, código abierto y propietario, identificar licencias permisivas, copyleft y de contenido, comprobar la compatibilidad básica de licencias, atribuir fuentes y recursos externos y declarar con honestidad el uso de IA y la divulgación de vulnerabilidades.

## Ética, ley y responsabilidad profesional

La **ética** se pregunta qué debería hacerse; la **ley** establece qué es obligatorio en un lugar y un momento. No siempre coinciden: una práctica puede ser legal y dañina, o ilegal y éticamente justificada en un caso extremo. En Informática, la ética profesional ayuda a tomar decisiones cuando el código afecta a personas: datos, accesos, salud, educación, seguridad, empleo, información pública.

El **Código de Ética y Conducta Profesional de la ACM** resume compromisos como:

- Contribuir a la sociedad y al bienestar humano.
- Evitar el daño: no causar lesiones ni perjuicios injustificados.
- Actuar con honestidad y confiabilidad, incluyendo ser honesto sobre las propias capacidades y límites.
- Tratar con justicia y sin discriminación.
- Respetar los derechos de propiedad intelectual, privacidad y confidencialidad.
- Respetar el acceso al trabajo de otras personas y a los recursos compartidos.
- Asumir responsabilidades profesionales y de liderazgo cuando corresponda.

No necesitas memorizar el código para actuar con responsabilidad. Algunas preguntas prácticas antes de publicar un sistema:

1. **¿A quién puede afectar y cómo?** ¿Qué pasa si el sistema falla, se cae o da una recomendación equivocada?
2. **¿Los datos son necesarios y fueron obtenidos de forma justa?** ¿Las personas saben para qué se usan? ¿Se pueden eliminar?
3. **¿Estoy exagerando lo que este sistema hace?** Presentar un prototipo como producto seguro o una práctica como certificación es deshonesto.
4. **¿Puedo explicar y mantener lo que publiqué?** Si no entiendo el código o las decisiones, no debería poner mi nombre ni exponer a otros.
5. **¿Qué haría si mi familia o yo fuéramos la persona afectada por este sistema?**

La responsabilidad profesional incluye **reconocer límites**. Nadie sabe todo; decir «no tengo certeza, hay que consultar a una persona especialista» es mejor que inventar una respuesta. También incluye no participar en proyectos diseñados para dañar, engañar o discriminar, y documentar los riesgos conocidos de lo que se construye.

## Privacidad y protección de datos

La **privacidad** es el derecho de las personas a controlar su información y su vida. En software, se traduce en prácticas concretas:

- **Minimización:** recopila solo los datos necesarios para la finalidad. Si no necesitas la fecha de nacimiento, no la pidas.
- **Finalidad y consentimiento:** explica para qué se usan los datos y pide consentimiento informado cuando corresponde; el consentimiento debe ser libre, específico y revocable.
- **Seguridad:** protege los datos con permisos mínimos, cifrado cuando aplica, sin secretos en el código y con controles de acceso. Una fuga de datos personales puede causar daños reales.
- **Retención:** define cuánto tiempo se guardan y cómo se eliminan; guardar «por si acaso» aumenta el riesgo.
- **Transparencia:** informa qué datos recopilas, para qué y con quién se comparten (incluidas analíticas, cookies y servicios de terceros).
- **Anonimización y agregación:** reducir la identificación directa; aun así, la combinación de datos puede reidentificar a personas, así que hay que evaluar el riesgo.
- **Datos de menores y poblaciones vulnerables:** requieren especial cuidado y, según el país, normas específicas.
- **Diseño:** evita recolectar por defecto; en un sitio estático sin backend, no usar analítica ni cookies es una decisión de privacidad valiosa, como hace esta Academia.

Un buen ejercicio es escribir una ficha de privacidad de tu proyecto: qué datos entran, dónde se guardan, quién puede leerlos, cuánto duran y cómo se borran. Si la respuesta es «no recopilo datos», dilo explícitamente y asegúrate de que sea cierto (sin fuentes externas, sin formularios ocultos, sin registros innecesarios).

## Software libre, código abierto y propietario

Tres categorías que conviene distinguir:

- **Software propietario:** el titular conserva derechos exclusivos; se distribuye con una licencia que limita usar, copiar, modificar o redistribuir. Puede ser gratuito o de pago; «gratis» no significa «libre».
- **Software libre:** según la Free Software Foundation, respeta cuatro libertades: usar el programa para cualquier propósito, estudiarlo y modificarlo, redistribuir copias y distribuir versiones modificadas. Para ejercerlas hace falta acceso al código fuente y una licencia que las garantice.
- **Código abierto:** se define por la *Open Source Definition* de la OSI: acceso al código fuente, redistribución libre, obras derivadas, integridad del código de autoría, no discriminación, distribución de licencia, no restricción a otros programas ni a usos específicos. En la práctica, casi todo el software libre es también código abierto y viceversa; las etiquetas tienen matices filosóficos, pero las licencias concretas son lo que importa jurídicamente.

### Sin licencia, todos los derechos reservados

Un repositorio público sin archivo de licencia **no** es software libre: por defecto, el autor conserva todos los derechos y otras personas no tienen permiso para copiar, modificar ni redistribuir su código, aunque puedan verlo. Si quieres que otros usen tu proyecto, elige y añade una licencia explícita. Si usas código de terceros, revisa su licencia antes de copiarlo, incluso un fragmento pequeño; si no está claro, pregunta al autor o busca una alternativa con licencia compatible.

### Licencias permisivas y copyleft

| Licencia | Tipo | Qué permite | Qué exige |
|---|---|---|---|
| MIT | Permisiva | Usar, modificar, redistribuir, uso comercial | Incluir aviso de derechos de autor y licencia |
| BSD-2-Clause / BSD-3-Clause | Permisiva | Igual, muy flexible | Aviso de copyright y licencia; BSD-3 añade no usar el nombre del autor para promocionar |
| Apache-2.0 | Permisiva con patentes | Uso, modificación, distribución, uso comercial; incluye concesión explícita de patentes | Aviso de copyright, licencia, NOTICE si existe, indicar cambios y cláusulas de patentes/terminación |
| GPL-2.0 / GPL-3.0 | Copyleft fuerte | Usar, modificar, redistribuir | Las obras derivadas distribuidas deben mantenerse bajo la misma licencia GPL y ofrecer el código fuente; GPL-3.0 añade cláusulas de patentes, anti-tivoización y compatibilidad con Apache-2.0 |
| LGPL-2.1 / LGPL-3.0 | Copyleft débil | Uso, modificación, distribución, también en obras más grandes con condiciones | La biblioteca LGPL y sus modificaciones conservan LGPL; se debe permitir enlazar/recopilar una obra mayor |
| AGPL-3.0 | Copyleft de red | Como GPL-3.0, pero activada también al ofrecer el programa por red | Quien usa el servicio en red debe poder obtener el código correspondiente |
| CC0 / BY / BY-SA / BY-NC | Contenido | Según la licencia | CC BY exige atribución; BY-SA exige compartir igual; BY-NC prohíbe uso comercial; CC0 renuncia a derechos en lo posible |

DatherX Academia, por ejemplo, usa **GPL-3.0-or-later** para su código y **SIL OFL 1.1** para las fuentes tipográficas incluidas; las fuentes no se relicencian a GPL, se mantienen en OFL con su atribución. Esa separación por componente es normal: un proyecto puede combinar licencias si son compatibles.

### Compatibilidad de licencias

La **incompatibilidad** ocurre cuando las condiciones de dos licencias no se pueden cumplir a la vez en una obra combinada. Reglas prácticas (consulta siempre el texto y a una persona especializada si el proyecto es comercial):

- El código **MIT, BSD-2/3 y Apache-2.0** se puede incorporar en proyectos **GPL-3.0-or-later**; al distribuir el conjunto, se cumple la GPL y se conservan los avisos de las licencias permisivas. Apache-2.0 es compatible con GPL-3.0, pero no con GPL-2.0 (por la cláusula de patentes).
- El código **GPL** no se puede relicenciar para publicarse como MIT o propietario: las obras derivadas distribuidas deben seguir bajo GPL. Se puede usar junto a otros programas para otros fines, pero si se combinan en una obra derivada, la condición copyleft se aplica a la distribución.
- La **AGPL** añade la obligación a los servicios en red; si no estás dispuesto a liberar el código de tu servicio, no incorpores AGPL.
- Contenido **CC BY-SA** exige licenciar la adaptación bajo BY-SA; contenido **CC BY-NC** no permite uso comercial y no es software libre; **CC0** es la opción más permisiva para renunciar a derechos.
- Mezclar licencias en un mismo archivo o proyecto sin entender las obligaciones es riesgoso; separa componentes y documenta cada licencia.

### Cómo añadir una licencia y atribuir

1. **Elige el archivo `LICENSE`** con el texto completo de la licencia (no solo el nombre). En proyectos propios, incluye la licencia elegida y no borres los avisos de copyright de terceros.
2. **Declara la licencia en el `README`** y, si tu proyecto lo usa, en el frontmatter de cada archivo fuente: `SPDX-License-Identifier: GPL-3.0-or-later`. SPDX es un estándar de identificadores que facilita la revisión automática.
3. **Guarda los textos de licencias de terceros** (por ejemplo, `LICENSES/OFL-1.1.txt`) y atribuye autor, fuente y licencia en un archivo `CREDITOS.md` o similar.
4. **Registra recursos externos:** iconos, imágenes, fuentes, datos, fragmentos de código, incluso si son de dominio público o CC0. Así se puede revisar la procedencia más adelante.
5. **Revisa las dependencias:** si usas paquetes de terceros, conoce sus licencias. Un proyecto GPL-3.0-or-later puede usar dependencias MIT; un proyecto propietario no debería incorporar bibliotecas GPL si no quiere cumplir sus obligaciones.

Un ejemplo de cabecera y créditos:

```text
# SPDX-License-Identifier: GPL-3.0-or-later
# SPDX-FileCopyrightText: 2026 Tu Nombre
```

```markdown
## Créditos y licencias

- Código del proyecto: GPL-3.0-or-later (ver `LICENSE`).
- Fuentes Space Grotesk e Inter: SIL Open Font License 1.1 (ver `LICENSES/OFL-1.1.txt`).
- Icono del proyecto: obra propia, CC BY-SA 4.0.
- Fragmento de ejemplo tomado de la documentación de Python: PSF License.
```

## Divulgación responsable de vulnerabilidades

Si encuentras una vulnerabilidad en un sistema de otra persona o institución:

- **No la explotes** para acceder a datos ajenos, dañar el sistema ni demostrar impacto a terceros.
- **Repórtala de forma privada** al equipo o persona responsable (correo de seguridad, formulario de divulgación, contacto del proyecto) con pasos para reproducirla, impacto potencial y una propuesta de mitigación si la tienes.
- **Da un plazo razonable** para corregir antes de publicar detalles; acuerda un calendario si hace falta y no publiques datos personales de otras personas.
- **Si es tu propio sistema**, corrige, prueba, avisa a las personas afectadas si hubo acceso no autorizado y documenta el incidente sin ocultar lo ocurrido.
- **En pruebas de seguridad**, trabaja solo en sistemas propios o con autorización explícita por escrito, en un entorno aislado y con datos inventados. Las prácticas de esta Academia siguen esa regla.

## IA, transparencia y responsabilidad

La IA añade preguntas éticas concretas:

- **Veracidad:** un modelo generativo puede inventar datos, citas o código; no presentes salidas como hechos sin verificar. La responsabilidad final es de quien publica o decide.
- **Sesgos y daño:** revisa si el modelo o los datos perjudican a grupos concretos y evita usarlo en decisiones de alto impacto sin evaluación, supervisión y mecanismos de impugnación.
- **Privacidad:** no envíes datos personales, secretos ni información confidencial a servicios de IA sin autorización y sin entender cómo se almacenan y usan; minimiza lo que compartes.
- **Autoría y atribución:** si usas ayuda de IA para escribir código, texto o imágenes, decláralo cuando corresponda y respeta las licencias de los contenidos de entrenamiento o de las salidas; no copies estilos o obras protegidas sin permiso.
- **Accesibilidad e inclusión:** una interfaz automatizada o generada también debe cumplir criterios de accesibilidad y no excluir a personas.
- **Transparencia:** explica cuándo una decisión o contenido tiene apoyo de IA, qué datos se usaron y qué límites tiene. En Academia, el proveedor de IA es opcional, requiere consentimiento, se filtra la información sensible y solo puede proponer borradores en estado `propuesta`.

## Accesibilidad e impacto social

La accesibilidad también es una cuestión ética: si un sitio público, un trámite o una herramienta educativa excluye a personas con discapacidad, su derecho a participar se ve afectado aunque el código sea legal. Diseñar con accesibilidad y usabilidad (ver [HCI y accesibilidad](hci-y-accesibilidad.html)) es parte de hacer software justo.

Piensa también en el **impacto social** de lo que construyes:

- ¿Automatiza una tarea y afecta el trabajo de personas? ¿Se les avisó y se les ofreció transición?
- ¿Refuerza desigualdades o vigila a poblaciones vulnerables?
- ¿Facilita desinformación, acoso o daño?
- ¿Se puede usar de forma diferente a la prevista? ¿Qué límites y salvaguardas hay?
- ¿Quién se beneficia y quién carga con los riesgos?

No hay una fórmula para responder; la ética profesional consiste en hacerse las preguntas antes y durante el desarrollo, documentar las decisiones y no esconder los límites.

## Profesión, actualización y mentoría

Ser profesional de la computación no termina al graduarse. Los códigos de ética más citados —ACM Code of Ethics, IEEE Code of Ethics, SE Code of Ethics y los principios de ACM/IEEE-CS— comparten obligaciones: **no dañar**, ser honesto, respetar la privacidad, dar crédito, mantener competencia y actuar en interés del público. Varios añaden deberes de **responsabilidad fiduciaria** cuando se administran sistemas, datos o recursos de otra persona: el interés del cliente o del usuario prevalece sobre el beneficio propio.

- **Certificación y licencia:** algunas jurisdicciones (por ejemplo, ingeniería profesional en varios estados de EE. UU. o colegios profesionales en otros países) regulan ciertas prácticas con licencia; en software la certificación es habitualmente voluntaria (exámenes de proveedor, certificaciones de asociaciones). No sustituye la formación ni garantiza calidad, pero documenta competencia en un área.
- **Actualización continua:** los lenguajes, herramientas y marcos cambian. Mantenerse al día implica leer documentación oficial, practicar, estudiar fuentes primarias, participar en comunidades y revisar lo que ya no se usa. Aprender a aprender y saber desaprender es parte del oficio.
- **Mentoría:** quien tiene más experiencia guía a quien empieza con retroalimentación concreta, revisión de código, preguntas abiertas y un espacio seguro para equivocarse. La mentoría no es resolverle todo al novato ni tolerar maltrato; es transferir criterio. También existe la mentoría inversa: las personas nuevas traen herramientas y perspectivas que el equipo mayor necesita.
- **Colaboración interdisciplinaria:** los proyectos reales incluyen a personas de otras áreas (salud, derecho, educación, diseño). Escuchar y traducir requisitos sin arrogancia técnica es una competencia profesional.

## Propiedad intelectual: patentes, marcas, secretos e IDIP

El software toca varias ramas de la **propiedad intelectual (PI)**, y no todas protegen lo mismo:

| Figura | Qué protege | Ejemplo en software | Duración y notas |
|---|---|---|---|
| Derecho de autor | La expresión concreta del código, textos, imágenes y música | Un archivo `.py` o un manual | Larga (en México, vida del autor + 100 años); protege la expresión, no la idea |
| Patente | Una invención nueva, no obvia y con aplicación industrial | Un algoritmo técnico novedoso implementado de forma concreta | 20 años desde la solicitud; territorial y costosa |
| Marca | Signos distintivos que identifican productos o servicios | El nombre y logotipo de una aplicación | Renovable; evita confusión del público |
| Secreto comercial | Información confidencial con valor económico | El código fuente propietario o una fórmula | Mientras se mantenga secreta y con medidas razonables |
| IDIP | *Intangible Digital Intellectual Property*: derechos sobre recursos digitales intangibles (bases de datos, modelos, contenido digital, licencias de uso) | Un modelo entrenado, un conjunto de datos curado, una biblioteca digital | Concepto de CS2023 para razonar sobre lo digital; las reglas concretas dependen del marco legal |

Los **algoritmos puros** suelen no ser patentables como tales en muchas jurisdicciones, pero su implementación técnica sí puede serlo; las **ideas** no se protegen por derecho de autor, solo su expresión. Por eso copiar una idea y reescribir el código no es plagio, pero copiar un archivo, un texto o una tabla sí. Las licencias de software (MIT, GPL, Apache) se apoyan en el derecho de autor: el autor concede permisos bajo condiciones.

Los **sistemas de gestión de derechos digitales (DRM)** intentan controlar copias y usos (candados de contenido, activaciones, marcas de agua). Pueden proteger ingresos legítimos, pero también restringir usos lícitos (préstamo, accesibilidad, investigación), fallar y bloquear al usuario legítimo, y a veces entrar en conflicto con leyes de excepciones. Discutirlos exige distinguir infracción real de medidas técnicas que afectan derechos.

El **plagio** es presentar como propio el trabajo ajeno; es una falta académica y profesional distinta de la infracción de derechos de autor (se puede plagiar algo de dominio público, y se puede infringir sin plagio). En ingeniería, las consecuencias son graves: código copiado sin licencia, tesis robadas, datos fabricados. Las herramientas de detección de similitud ayudan, pero el criterio y la cita correcta los pone la persona. [Investigación y verificación](investigar-y-verificar.html) enseña a citar y contrastar fuentes.

## Justicia algorítmica y rendición de cuentas

Cuando un sistema decide a quién contratar, a quién prestar dinero, qué estudiante recibe apoyo o qué persona es sospechosa, sus errores no son neutrales. La **justicia algorítmica** estudia cómo medir y corregir daños distributivos y de trato:

- **Sesgo en datos:** si los datos históricos reflejan discriminación, el modelo la aprende. Un sistema de reconocimiento facial entrenado con piel clara puede fallar en otras pieles; uno de contratación entrenado con contrataciones pasadas puede perpetuar desequilibrios.
- **Variables proxy:** aunque se excluya explícitamente el sexo o la etnia, un código postal, un nombre o la escuela pueden correlacionar con ellos y actuar como sustituto.
- **Métricas en tensión:** no hay una única definición de justicia; paridad demográfica, igualdad de oportunidades, calibración y justicia individual pueden no cumplirse a la vez. Elegir una métrica es una decisión política, no solo técnica.
- **Explicabilidad y derecho a una explicación:** una decisión automatizada relevante debería poder cuestionarse ante una persona y comprender sus motivos razonables. Los modelos opacos dificultan la revisión.
- **Auditoría y rendición de cuentas:** registrar decisiones, probar subgrupos, documentar limitaciones (por ejemplo, una tarjeta de modelo) y asignar una persona responsable de revisar alertas. La responsabilidad no se delega a «la IA».

Los marcos legales varían: el RGPD europeo habla de decisiones automatizadas y datos sensibles; en México la LFPDPPP trata datos personales y derechos ARCO. [Diseño y evaluación de interacción](diseno-y-evaluacion-de-interaccion.html) conecta esto con la evaluación con usuarios reales y [Privacidad, tecnología y libertades civiles](privacidad-tecnologia-y-libertades-civiles.html) con la protección de datos.

## Errores frecuentes

- **Confundir «gratis» con «libre».** Un programa gratuito puede prohibir modificar o redistribuir; revisa la licencia, no el precio.
- **Publicar código sin licencia.** Un repositorio público sin licencia no autoriza a otros a usarlo; añade una licencia explícita y compatible con tus objetivos.
- **Copiar código de Internet sin revisar su licencia.** Un fragmento de Stack Overflow, un blog o un repositorio sin licencia pueden tener condiciones que no puedes cumplir; busca alternativas y atribuye.
- **Mezclar GPL y propietario.** Si incorporas código GPL a un producto que distribuyes como propietario, incumples la licencia aunque el código esté en un archivo separado; separa componentes o ajusta la licencia.
- **Recolectar datos «por si acaso».** Cada dato adicional es una responsabilidad y un riesgo de fuga; minimiza y elimina cuando no hace falta.
- **Ocultar fallos o vulnerabilidades.** Callar un incidente que afecta a personas suele agravar el daño; informa con transparencia y soluciones.
- **Presentar un prototipo como certificación.** Decir que un proyecto es «accesible», «seguro» o «profesional» sin evidencia engaña a quien confía en él; declara los límites.
- **No atribuir fuentes o recursos.** Usar imágenes, fuentes o textos sin crédito o con licencias incompatibles es una falta ética y legal.
- **No declarar el apoyo de IA.** Ocultar que un texto o código fue generado por IA es deshonesto si el contexto exige autoría; decláralo y verifica lo que entregas.

## Cómo comprobar lo aprendido

1. Un repositorio público no tiene archivo `LICENSE`. ¿Puedes copiar su código en tu proyecto? Respuesta esperada: no, por defecto todos los derechos están reservados; sin licencia no hay permiso de uso, modificación ni redistribución.
2. Explica la diferencia entre una licencia permisiva como MIT y una copyleft como GPL-3.0. Respuesta esperada: MIT permite usar, modificar y redistribuir con aviso de copyright; GPL-3.0 exige que las obras derivadas distribuidas se licencien también bajo GPL y se ofrezca el código fuente.
3. Tienes un proyecto propio que quieres publicar como GPL-3.0-or-later y usas una biblioteca MIT, fuentes OFL y un icono CC BY-SA. ¿Qué debes hacer? Respuesta esperada: mantener el código bajo GPL-3.0-or-later y conservar los avisos MIT; incluir las fuentes con su licencia OFL y su atribución; atribuir el icono CC BY-SA y respetar compartir igual en ese recurso; documentar todas las licencias en `LICENSE`/`CREDITOS.md`.
4. ¿Es aceptable usar GPL-3.0-or-later junto a una biblioteca Apache-2.0? ¿Y junto a GPL-2.0-only? Respuesta esperada: Apache-2.0 es compatible con GPL-3.0 en el sentido habitual de incorporar y distribuir el conjunto bajo GPL-3.0; GPL-2.0-only no es compatible con GPL-3.0 salvo condiciones especiales, así que no debe asumirse.
5. Encuentras una vulnerabilidad en el sitio de una institución. Describe los primeros tres pasos éticos. Respuesta esperada: no explotarla ni acceder a datos ajenos; documentar la reproducción e impacto; reportarla de forma privada a la institución y dar un plazo razonable antes de divulgar.
6. Un modelo de IA sugiere citas y datos para tu trabajo. ¿Qué haces antes de incluirlos? Respuesta esperada: verificarlos con fuentes primarias o confiables; no incluirlos si no se pueden comprobar; declarar el apoyo de IA si corresponde.

Aplica estas decisiones en el [Proyecto integrador de Informática](proyecto-integrador-informatica.html), donde tendrás que elegir una licencia, documentar la procedencia de recursos y declarar la ayuda que hayas recibido. Repasa [Documentación y colaboración](documentacion-y-colaboracion.html) para los créditos y [Fundamentos de inteligencia artificial](inteligencia-artificial-fundamentos.html) para los límites de la IA.

## Preguntas para seguir explorando

- ¿Qué diferencia hay entre una licencia de software y una licencia de contenido, y cuándo necesitas ambas?
- ¿Cómo cambiarías de licencia un proyecto que ya tiene contribuciones de otras personas?
- ¿Qué obligaciones tiene una organización que recopila datos personales según la legislación de tu país?
- ¿Cómo se puede hacer una auditoría de licencias de dependencias en un proyecto grande?
- ¿Qué harías si descubres un sesgo grave en un sistema que ya está en uso?
