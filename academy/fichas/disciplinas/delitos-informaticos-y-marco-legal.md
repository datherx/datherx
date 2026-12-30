---
titulo: "Delitos informáticos, políticas y marco legal"
slug: delitos-informaticos-y-marco-legal
tipo: disciplina
disciplina: Informática
tema: Fraude, malware, ingeniería social, infraestructura crítica y marco legal
nivel: inicial
estado: verificado
fecha_revision: 2026-12-29
resumen: Qué conductas se consideran delitos informáticos, cómo operan el malware, el fraude y la ingeniería social, qué dice a grandes rasgos el marco legal mexicano e internacional, y cómo responder y protegerte sin confundir la ética con la ley.
prerrequisitos:
  - Haber leído Seguridad en sistemas o estar dispuesto a consultarla
  - Conocer la idea de evidencia y cadena de custodia
fundamentos:
  - Un delito informático usa sistemas o redes como medio, objeto o escenario
  - El eslabón más débil suele ser la persona, no la máquina
  - La evidencia digital es volátil y debe preservarse con procedimiento
  - La ley cambia por país y por fecha; no es asesoría legal individual
  - El hacking ético y la divulgación responsable trabajan con autorización y límites
relaciones:
  - prerrequisito:seguridad-en-sistemas
  - relacionado_con:etica-licencias-y-profesion
  - relacionado_con:datos-y-ciclo-de-vida
  - relacionado_con:redes-tcp-ip
  - relacionado_con:computacion-sostenible
  - parte_de:informatica-mapa
fuentes:
  - Cámara de Diputados de México — «Código Penal Federal» (texto vigente) — https://www.diputados.gob.mx/LeyesBiblio/pdf/CPF.pdf
  - Cámara de Diputados de México — «Ley Federal de Protección de Datos Personales en Posesión de Particulares» — https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPDPPP.pdf
  - Guardia Nacional de México — «CERT-MX» — https://www.gob.mx/gncertmx
  - Oficina de las Naciones Unidas contra la Droga y el Delito — «Programa mundial contra la ciberdelincuencia» (marco internacional y Convenio de Budapest) — https://www.unodc.org/unodc/en/cybercrime/global-programme-cybercrime.html
  - OWASP — «Top Ten» — https://owasp.org/www-project-top-ten/
limites:
  - No es asesoría legal. Las conductas y penas cambian según el código penal federal, los códigos estatales y las reformas vigentes.
  - No cubre todos los delitos relacionados con tecnología (propiedad intelectual, contenidos, suplantación, acoso, etc.) ni el procedimiento penal completo.
  - No enseña técnicas de ataque ni hacking; se limita a conceptos defensivos y al marco conceptual.
  - Las cifras de incidentes y los nombres de instituciones pueden cambiar; se citan fuentes oficiales para consultar el estado actual.
---

## Qué es un delito informático

Un **delito informático** es una conducta ilícita en la que sistemas, redes o datos digitales son el medio, el objeto o el escenario. No es una categoría única: abarca desde el acceso no autorizado a una cuenta hasta el fraude con tarjetas, la extorsión con ransomware, la difusión de malware o el ataque a infraestructura crítica. La ley suele tipificar conductas concretas —acceso ilícito, modificación de datos, fraude— más que un «delito informático» genérico.

Hay que distinguir tres planos que a veces se confunden: lo **ilegal** (lo que sanciona la ley), lo **antojadizo o poco ético** (lo que daña aunque no esté tipificado) y lo **técnicamente posible** (lo que un sistema permite). Un acto puede ser legal y éticamente cuestionable, o ilegal aunque la tecnología lo facilite.

## Amenazas frecuentes y cómo operan

| Amenaza | Qué busca | Señal de alerta | Respuesta básica |
|---|---|---|---|
| Phishing y suplantación | Credenciales o pagos | Urgencia, enlaces raros, remitente falso | No hacer clic; verificar por otro canal |
| Malware y ransomware | Control o extorsión | Archivos cifrados, avisos extraños | Aislar el equipo; no pagar; restaurar respaldo |
| Fraude en línea | Dinero o datos bancarios | Ofertas irreales, pagos por adelantado | Reportar al banco y a la autoridad |
| DDoS | Tumbar un servicio | Tráfico anómalo masivo | Mitigación del proveedor; denunciar |
| Ingeniería social | Convencer a una persona | Presión, autoridad falsa, premio | Regla de verificación y pausa |

La **ingeniería social** explota la confianza, la prisa y la autoridad. Un mensaje que dice «soy del área de sistemas, necesito tu contraseña para actualizar tu cuenta» no es un fallo técnico: es un intento de manipulación. La defensa es organizativa —protocolos de verificación, formación, cultura de reportar sin miedo— más que una herramienta.

## Infraestructura crítica y evidencia digital

Hospitales, redes eléctricas, bancos, transporte y servicios de agua dependen de sistemas informáticos. Un ataque contra ellos puede causar daños físicos y sociales que van más allá de la pérdida de datos. Por eso existen marcos de protección de infraestructuras críticas y obligaciones de notificación de incidentes en muchos países.

Cuando ocurre un incidente, la **evidencia digital** (registros, capturas de memoria, discos, tráfico de red) es volátil y fácil de alterar. Se recomienda documentar, aislar y conservar copias con **cadena de custodia** antes de reiniciar o borrar; si el caso va a denuncia, conviene seguir las indicaciones de las autoridades y del equipo de respuesta.

## Marco legal: México y contexto internacional

En México, el **Código Penal Federal** tipifica delitos relacionados con el acceso ilícito a sistemas y datos, la modificación o destrucción de información y el fraude, entre otros; los códigos estatales pueden añadir tipos. La **Ley Federal de Protección de Datos Personales en Posesión de Particulares** obliga a tratar datos personales con base en los principios de licitud, finalidad, lealtad, consentimiento, calidad, proporcionalidad, información y responsabilidad. El **Código Nacional de Procedimientos Penales** regula la investigación, incluida la obtención de datos y comunicaciones con control judicial.

En el plano internacional, el **Convenio de Budapest** (2001) armoniza tipos penales y cooperación; el **RGPD** europeo y otras leyes de protección de datos sirven como referencia comparada. Las leyes cambian: antes de actuar en un caso concreto hay que consultar el texto vigente y buscar asesoría profesional.

## Hacking ético, divulgación responsable y respuesta

El **hacking ético** es la evaluación de seguridad con autorización escrita, alcance definido y reglas claras: sin permiso, las mismas técnicas son intrusión. La **divulgación responsable** consiste en informar al fabricante o proveedor del fallo, darle un plazo razonable para corregirlo y acordar la publicación. Publicar una vulnerabilidad antes de que exista parche puede facilitar abusos.

Para responder a un incidente: preservar evidencia, aislar los sistemas afectados, restablecer desde respaldos confiables, cambiar credenciales y revisar cómo entró el atacante. En México se puede reportar a **CERT-MX** y, según el caso, a la Comisión Nacional Bancaria y de Valores, a la CONDUSEF, a la Fiscalía correspondiente o a la policía cibernética estatal.

## Lo que esta ficha no resuelve

- No es un manual jurídico ni sustituye la consulta de la ley vigente y la asesoría de una persona profesional del derecho.
- No enseña a atacar, explotar vulnerabilidades ni operar malware.
- No cubre todos los delitos digitales ni el procedimiento penal paso a paso.
- No describe protocolos internos de respuesta a incidentes de una organización concreta.

## Preguntas para seguir explorando

- ¿Por qué el mismo acto técnico puede ser un delito o una auditoría legítima según el permiso?
- Si recibes un correo sospechoso en tu institución, ¿qué pasos concretos seguirías y a quién avisarías?
- ¿Qué diferencia hay entre cifrar un disco para proteger datos y negarse a dar la clave a una autoridad con orden judicial?
- ¿Por qué la cadena de custodia importa en un caso que depende de registros digitales?
