---
titulo: "Privacidad, tecnología y libertades civiles: datos personales, cifrado y derechos digitales"
slug: privacidad-tecnologia-y-libertades-civiles
tipo: disciplina
disciplina: Informática
tema: Privacidad contextual, anonimización y privacidad diferencial, cifrado de extremo a extremo, biometría, vigilancia, derechos digitales y bienestar
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-30
resumen: Por qué la privacidad es una libertad civil y no solo un ajuste de configuración, cómo se anonimizan datos (k-anonimato, privacidad diferencial), qué protege realmente el cifrado de extremo a extremo y qué queda expuesto en los metadatos, y cómo analizar vigilancia, biometría, redes sociales y derechos digitales con criterio técnico y legal.
prerrequisitos:
  - Haber leído Seguridad en sistemas y Datos y ciclo de vida
  - Conocer conceptos básicos de redes, bases de datos y cifrado
fundamentos:
  - La privacidad es el control sobre cómo se recogen y usan datos personales y el derecho a la intimidad, no el ocultamiento de delitos
  - Anonimizar no es quitar el nombre: la reidentificación por combinación de atributos es frecuente
  - La privacidad diferencial agrega ruido calibrado para limitar la inferencia sobre individuos
  - El cifrado de extremo a extremo protege contenido y claves, pero los metadatos siguen siendo visibles para el intermediario
  - La vigilancia, la biometría y el diseño adictivo afectan libertades civiles y el bienestar; exigen límites técnicos y legales
relaciones:
  - prerrequisito:seguridad-en-sistemas
  - prerrequisito:datos-y-ciclo-de-vida
  - relacionado_con:criptografia-moderna-y-criptoanalisis
  - relacionado_con:etica-licencias-y-profesion
  - relacionado_con:delitos-informaticos-y-marco-legal
  - relacionado_con:diseno-y-evaluacion-de-interaccion
  - relacionado_con:representacion-de-datos
  - relacionado_con:practica-criptografia-modular
  - relacionado_con:informatica-mapa
fuentes:
  - Electronic Frontier Foundation — «Privacy» — https://www.eff.org/issues/privacy
  - NIST — «Privacy Framework» — https://www.nist.gov/privacy-framework
  - W3C — «Privacy Principles» — https://www.w3.org/TR/privacy-principles/
  - Signal — «Signal Protocol» — https://signal.org/docs/
  - Google — «Differential Privacy» — https://github.com/google/differential-privacy
  - Naciones Unidas — «Declaración Universal de Derechos Humanos» — https://www.un.org/en/about-us/universal-declaration-of-human-rights
  - Nissenbaum, «Privacy in Context» (referencia bibliográfica, sin enlace)
limites:
  - Es una introducción conceptual y ética; no sustituye asesoría legal ni una auditoría de cumplimiento.
  - No enseña a implementar criptografía de extremo a extremo ni privacidad diferencial desde cero; solo explica las garantías y sus límites.
  - Los marcos legales se mencionan de forma general y pueden variar por país y fecha; verifica la norma vigente antes de decidir.
  - No cubre a fondo técnicas de anonimización avanzadas como privacidad diferencial local en producción ni pruebas formales de privacidad.
---

## Privacidad no es lo mismo que seguridad

En [Seguridad en sistemas](seguridad-en-sistemas.html) se distinguió proteger los datos frente a atacantes de proteger a las personas frente al mal uso de sus datos. La **privacidad** es el derecho y la práctica de controlar cómo se recogen, usan, comparten y conservan los datos personales. La **protección de datos** es el conjunto de reglas y garantías legales y técnicas que hacen efectiva esa privacidad. La **seguridad** (cifrado, control de accesos) es una herramienta para lograrla, pero un sistema puede ser técnicamente seguro para el proveedor y aun así recopilar y vender datos sin consentimiento.

El artículo 12 de la Declaración Universal de Derechos Humanos establece que nadie será objeto de injerencias arbitrarias en su vida privada, familia, domicilio o correspondencia. En el entorno digital, la privacidad protege también la **libertad de pensamiento, expresión y asociación**: sin privacidad en las comunicaciones, la gente puede autocensurarse. Por eso se habla de **libertades civiles**.

**Privacidad contextual** (Helen Nissenbaum): la información fluye de forma aceptable según el contexto y las normas sociales. Dar tu dirección a una tienda para una entrega es razonable; que esa tienda la comparta con anunciantes o la use para perfilar tu salud no lo es. La privacidad no es solo «secreto», sino **flujo adecuado de información**.

## Datos personales y su ciclo de vida

Un **dato personal** identifica o hace identificable a una persona. Puede ser **directo** (nombre, CURP, correo, teléfono) o **indirecto** (dirección IP, identificador de dispositivo, ubicación, historial de compras). Los **datos sensibles** (salud, origen étnico, religión, orientación sexual, biometría, datos financieros) tienen protección reforzada.

Como se vio en [Datos y ciclo de vida](datos-y-ciclo-de-vida.html), los datos atraviesan captura, almacenamiento, procesamiento, intercambio, archivo y eliminación. Los principios técnicos y legales que limitan ese ciclo:

- **Minimización:** recoger solo lo necesario para una finalidad concreta.
- **Limitación de finalidad:** usar los datos solo para aquello para lo que se obtuvieron.
- **Limitación de conservación:** borrar cuando la finalidad se cumple o cuando ya no son necesarios.
- **Exactitud:** corregir datos erróneos; el derecho de rectificación.
- **Seguridad y responsabilidad proactiva:** medidas técnicas y organizativas y capacidad de demostrar cumplimiento.

## Anonimización, k-anonimato y privacidad diferencial

**Anonimizar** es procesar datos para que no permitan identificar a una persona. Quitar el nombre no basta: una tabla con código postal, fecha de nacimiento y sexo suele reidentificar a muchas personas. Investigadores históricos demostraron reidentificaciones cruzando bases de datos públicas; el caso de la exgobernadora de Massachusetts por suscripciones de salud es un ejemplo clásico.

- **k-anonimato:** cada combinación de atributos cuasi-identificadores aparece en al menos `k` registros, de modo que un individuo se confunde con `k-1` personas. Rompe el enlace directo, pero no protege contra ataques de homogeneidad (todos los de un grupo comparten el mismo valor sensible) ni de diferencia (comparar dos tablas casi iguales).
- **Generalización y supresión:** convertir edades exactas en rangos, redondear códigos postales o borrar columnas. Se pierde utilidad a cambio de privacidad.
- **Agregación:** publicar solo sumas o promedios con un mínimo de individuos por grupo.
- **Privacidad diferencial:** garantiza formalmente que la presencia o ausencia de un individuo cambie la probabilidad de cualquier resultado de una consulta en un factor acotado por `e^ε`. Se logra añadiendo ruido controlado (mecanismo de Laplace o gaussiano) o mediante respuesta aleatorizada en encuestas. `ε` pequeño significa más privacidad y menos precisión; se debe llevar un **presupuesto de privacidad** acumulado entre consultas. Es la base de estadísticas oficiales y funciones de sistemas operativos y teclados.
- **Datos sintéticos:** generan registros artificiales con propiedades estadísticas similares; útiles para pruebas, pero no garantizan privacidad automáticamente, porque un modelo puede memorizar datos de entrenamiento.

Regla práctica: define tu **modelo de adversario** (¿quién quiere identificar a quién y con qué información auxiliar?) y evalúa el riesgo de reidentificación con datos reales antes de publicar. No hay anonimato absoluto; hay riesgo gestionado.

## Cifrado de extremo a extremo y metadatos

El **cifrado de extremo a extremo (E2EE)** garantiza que solo emisor y receptor puedan leer el contenido. La aplicación intermediaria no tiene las claves y no puede descifrar aunque quiera. Es distinto de **TLS** (HTTPS): TLS cifra el tramo entre cliente y servidor, pero el servidor ve el contenido en claro. En un mensajero con E2EE, ni el servidor de mensajería lee los mensajes.

Cómo funciona a grandes rasgos (por ejemplo, en los protocolos usados por Signal y WhatsApp):

- Cada dispositivo tiene pares de claves de larga duración y claves efímeras.
- Un intercambio de claves (como X3DH) deriva un secreto compartido a partir de claves públicas del destinatario; el **doble ratchet** rota claves por cada mensaje para dar **forward secrecy** (si se compromete una clave, los mensajes pasados siguen seguros) y *post-compromise security* (el sistema se recupera tras compromiso).
- La verificación de identidad (comparar números de seguridad o códigos QR) evita ataques de intermediario.

Lo que E2EE **no** protege:

- **Metadatos:** el servidor sabe quién habla con quién, cuándo, desde qué IP y con qué frecuencia; los metadatos pueden ser muy reveladores.
- **Copias de seguridad:** si se respalda en la nube sin cifrado de extremo a extremo, el respaldo puede leerse.
- **Contenido en los extremos:** notificaciones, capturas de pantalla, malware o un dispositivo desbloqueado exponen los mensajes.
- **Grupos y funciones:** cifrar grupos o adjuntos grandes tiene costos y a veces se degrada (por ejemplo, servidores que guardan de forma no cifrada ciertos metadatos).

La **confianza cero (*zero trust*)** encaja aquí: no confiar en la red ni en el servidor por defecto; verificar identidades y permisos continuamente.

## Biometría, vigilancia y vida cívica

La **biometría** usa rasgos físicos o conductuales (huella, reconocimiento facial, iris, voz, forma de caminar) para identificar o verificar a una persona. Ventaja: cómoda, difícil de olvidar. Riesgos: no se puede cambiar como una contraseña; una base filtrada de plantillas biométricas deja a las personas expuestas de por vida; los errores (falsos positivos y negativos) no se reparten igual (sesgos por tono de piel, género o edad si los datos de entrenamiento no son diversos). El **reconocimiento facial masivo** en espacios públicos plantea preguntas de proporcionalidad, consentimiento y vigilancia; su uso legal varía por país y requiere evaluación de impacto.

La **vigilancia** puede ser masiva (recopilar todos los datos) o dirigida (contra una persona con orden). Aunque «no tengas nada que esconder», la vigilancia produce **efecto enfriador**: la gente evita buscar ciertos temas, asistir a protestas o consultar servicios de salud. Los **programas de espionaje** y la compraventa de datos por intermediarios (*data brokers*) amplían el alcance sin control ciudadano.

**Redes sociales y vida cívica:** las plataformas permiten organizarse, denunciar y acceder a información, pero también moderan contenido con reglas opacas, amplifican desinformación y diseñan algoritmos de recomendación para maximizar tiempo de uso. La **economía de la atención** y los **patrones oscuros** afectan el bienestar individual y colectivo. Soluciones técnicas (cifrado, seudonimización, controles de permiso) deben acompañarse de transparencia, rendición de cuentas, alfabetización mediática y marcos legales.

## Derechos digitales y marcos legales

El derecho internacional y las legislaciones nacionales reconocen protección de datos personales, acceso a la información, privacidad de las comunicaciones y libertad de expresión. Ejemplos de marcos:

- **Unión Europea — RGPD (GDPR):** principios de licitud, minimización, limitación de finalidad, exactitud, limitación del plazo y responsabilidad proactiva; derechos de acceso, rectificación, supresión («derecho al olvido» con matices), portabilidad y oposición; obligación de notificar brechas y evaluaciones de impacto.
- **México — LFPDPPP:** obligaciones de los responsables del tratamiento de datos personales, aviso de privacidad, derechos ARCO (acceso, rectificación, cancelación y oposición), medidas de seguridad y autoridad garante (INAI). [Delitos informáticos y marco legal](delitos-informaticos-y-marco-legal.html) revisa el marco penal y el Convenio de Budapest.
- **Estados Unidos:** enfoque sectorial (leyes de salud, finanzas, niños) y leyes estatales de privacidad.
- **Estándares técnicos:** los *Privacy Principles* del W3C y marcos como el NIST Privacy Framework ayudan a traducir principios legales a prácticas de ingeniería.

Principios de **privacidad desde el diseño** y por defecto: minimizar, proteger datos personales con seudonimización o cifrado, dar visibilidad y control, no asumir consentimiento, y considerar toda la vida del dato. El **consentimiento** es necesario en muchos casos, pero debe ser informado, específico y fácil de retirar; cuando hay una relación de poder o datos sensibles, no basta como única base.

## Bienestar digital y sostenibilidad

El diseño técnico influye en el bienestar: notificaciones agresivas, recompensas variables intermitentes, rachas y autoplay mantienen la atención en beneficio del negocio. El **bienestar digital** propone alternativas: límites de uso, notificaciones agrupadas, diseño ético, transparencia sobre el tiempo en pantalla y datos minimizados. La sostenibilidad también es un asunto de privacidad-eficiencia: recoger menos datos reduce el consumo de almacenamiento y cómputo.

## Cómo comprobar lo aprendido

1. Explica la diferencia entre anonimizar y seudonimizar con un ejemplo de una tabla de estudiantes. Respuesta esperada: seudonimizar reemplaza el nombre por un código reversible con llave; anonimizar elimina o generaliza atributos para que no se pueda reidentificar, aunque hay que considerar cuasi-identificadores.
2. Un sistema publica el número de personas con cierta enfermedad por código postal y grupo de edad. ¿Qué riesgo ves y cómo lo mitigarías? Respuesta esperada: en zonas pequeñas se identifica a individuos; aplicar k-anonimato/agregación o privacidad diferencial y suprimir celdas pequeñas.
3. ¿Qué protege TLS y qué protege E2EE? Respuesta esperada: TLS protege el tramo cliente-servidor; E2EE impide que el servidor de mensajería lea el contenido.
4. Menciona tres metadatos que expone un servicio de mensajería con E2EE. Respuesta esperada: quién habla con quién, hora y frecuencia, dirección IP o tamaño de los mensajes.
5. Un sistema decide contratar o no a alguien con reconocimiento facial. Enumera tres preguntas éticas y técnicas antes de aceptarlo. Respuesta esperada: precisión y sesgos por grupos, proporcionalidad/consentimiento y vía de recurso, seguridad de las plantillas y base legal.
6. ¿Por qué el «derecho al olvido» tiene límites? Respuesta esperada: entra en conflicto con libertad de información, interés público y archivo histórico; los tribunales ponderan caso por caso.
7. Aplica el principio de minimización a una app de una cafetería que solo quiere un programa de lealtad. ¿Qué datos pedirías y cuáles no? Respuesta esperada: un identificador de lealtad o correo si se necesita; no ubicación, contactos ni fecha de nacimiento.

## Lo que esta ficha no resuelve

- No sustituye asesoría jurídica ni una evaluación de impacto de privacidad formal.
- No enseña a implementar privacidad diferencial ni protocolos E2EE desde cero.
- No cubre a fondo vigilancia estatal, análisis forense ni ciberseguridad de redes; se mencionan límites.
- Los marcos legales cambian; no debe usarse como guía de cumplimiento sin verificar la norma vigente.

## Preguntas para seguir explorando

- ¿Cuándo el consentimiento individual no es suficiente para proteger la privacidad?
- ¿Qué datos cederías a una red social y cuáles te parecería inaceptable que se recojan aunque estén cifrados?
- ¿Qué impacto tiene el cifrado de extremo a extremo en la moderación de contenido y en la investigación criminal?
- ¿Cómo podría una ciudad usar datos de movilidad sin convertirlos en vigilancia?
- ¿Qué responsabilidad tienen las personas que diseñan software sobre el tiempo de pantalla de sus usuarios?
