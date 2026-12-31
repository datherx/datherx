---
titulo: "Seguridad en sistemas: permisos, aislamiento, criptografía práctica y riesgos"
slug: seguridad-en-sistemas
tipo: disciplina
disciplina: Informática
tema: Modelo de amenazas, permisos, aislamiento, secretos, criptografía práctica y validación
nivel: profundo
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo pensar en activos, amenazas y mitigaciones, aplicar mínimo privilegio y permisos, aislar servicios, manejar secretos con cuidado, distinguir hash, cifrado y derivación de contraseñas, y evitar errores comunes como inyección y exposición de datos.
prerrequisitos:
  - Entender permisos de archivos y directorios
  - Comprender cómo funcionan HTTP, TCP y los sockets locales
  - Saber qué es una base de datos relacional y una consulta SQL
fundamentos:
  - La seguridad parte de identificar activos, amenazas y mitigaciones razonables según el riesgo
  - El mínimo privilegio reduce el daño: cada proceso y usuario debe tener solo los permisos necesarios
  - Los secretos no se hardcodean ni se registran; se guardan con permisos restrictivos y se rotan
  - Hash, cifrado y derivación de contraseñas son herramientas distintas que no se sustituyen entre sí
  - La validación de entradas, el aislamiento y los registros de auditoría reducen ataques comunes
relaciones:
  - prerrequisito:memoria-virtual-y-sistemas-de-archivos
  - prerrequisito:redes-tcp-ip
  - prerrequisito:http-y-web-estatica
  - parte_de:informatica-mapa
  - relacionado_con:bases-de-datos-relacionales
  - relacionado_con:concurrencia-y-paralelismo
  - relacionado_con:practica-servicio-local
  - relacionado_con:proyecto-nivel-3
  - relacionado_con:criptografia-moderna-y-criptoanalisis
  - relacionado_con:memoria-y-punteros-en-c
  - relacionado_con:privacidad-tecnologia-y-libertades-civiles
  - relacionado_con:etica-licencias-y-profesion

fuentes:
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Security — https://csed.acm.org/security/
  - ArchWiki — «Security» — https://wiki.archlinux.org/title/Security
  - OWASP — «OWASP Top 10» — https://owasp.org/www-project-top-ten/
  - Linux man-pages — credentials(7) — https://man7.org/linux/man-pages/man7/credentials.7.html
  - Linux man-pages — capabilities(7) — https://man7.org/linux/man-pages/man7/capabilities.7.html
  - Linux man-pages — namespaces(7) — https://man7.org/linux/man-pages/man7/namespaces.7.html
  - Linux man-pages — user_namespaces(7) — https://man7.org/linux/man-pages/man7/user_namespaces.7.html
  - Python Software Foundation — «hashlib — Secure hashes and message digests» — https://docs.python.org/es/3/library/hashlib.html
  - Python Software Foundation — «secrets — Generate secure random numbers for managing secrets» — https://docs.python.org/es/3/library/secrets.html
  - Python Software Foundation — «ssl — TLS/SSL wrapper for socket objects» — https://docs.python.org/es/3/library/ssl.html
  - IETF — RFC 8446, «The Transport Layer Security (TLS) Protocol Version 1.3» — https://www.rfc-editor.org/rfc/rfc8446
  - MDN Web Docs — «Seguridad web» — https://developer.mozilla.org/es/docs/Web/Security
limites:
  - Esta ficha introduce conceptos y prácticas defensivas; no enseña a explotar sistemas ni sustituye una auditoría o asesoría de seguridad profesional.
  - La criptografía matemática y los modelos formales de seguridad se amplían en Criptografía moderna y criptoanálisis; no se cubre PKI completa, normas sectoriales ni respuesta a incidentes avanzada.
  - Todas las prácticas se hacen en una VM o carpeta temporal con datos inventados; no uses credenciales reales ni pruebes ataques contra sistemas ajenos.
  - Las recomendaciones son generales y deben adaptarse al riesgo del sistema; no existe una configuración «100 % segura».
---

## Objetivo de aprendizaje

Al terminar podrás describir un modelo básico de amenazas para un servicio local, aplicar permisos y mínimo privilegio, guardar secretos de forma razonable, usar correctamente funciones hash, derivación de contraseñas y números aleatorios seguros, reconocer los ataques web y de bases de datos más comunes y explicar para qué sirve una bitácora de auditoría.

## Pensar en riesgos antes de las herramientas

La seguridad no empieza con un comando, sino con preguntas:

1. **¿Qué activos tengo?** Datos de eventos, credenciales, disponibilidad del servicio, integridad de la bitácora, reputación.
2. **¿Quién podría atacarlos y cómo?** Un usuario local sin privilegios, otro proceso, un cliente malicioso en `127.0.0.1`, un archivo robado, una dependencia comprometida.
3. **¿Qué impacto tendría?** Fuga de datos, suplantación, denegación de servicio, pérdida de confianza en los registros.
4. **¿Qué mitigación reduce el riesgo de forma proporcionada?** Permisos restrictivos, validación, límites de tamaño, aislamiento, respaldos, registros, actualizaciones.

Un **modelo de amenazas** no pretende preverlo todo: ordena las decisiones. Si un servicio local solo escucha en `127.0.0.1` y guarda datos inventados, el riesgo de exposición a internet es bajo; si mañana se publica en una red, habrá que añadir autenticación, TLS, límites de tasa y revisión de entradas. La **defensa en profundidad** combina varias capas para que un fallo no comprometa todo.

## Permisos, mínimo privilegio y aislamiento

El principio de **mínimo privilegio** dice que cada proceso, usuario o servicio debe tener solo los permisos necesarios para su tarea y durante el menor tiempo posible. Ejemplos concretos:

- No ejecutes servicios de práctica como `root`; usa tu usuario normal.
- Los archivos con datos o registros deben ser `600` (lectura y escritura solo del propietario) y su carpeta `700`.
- No des `chmod 777` ni `umask 000` a carpetas compartidas; el modo mínimo suele ser suficiente.
- Un servicio que solo debe atender en la misma máquina escucha en `127.0.0.1`, no en `0.0.0.0`.
- Si un servicio no necesita red externa ni elevar privilegios, decláralo en su unidad de systemd con opciones como `NoNewPrivileges=yes`, `PrivateTmp=yes` o límites de sistema de archivos cuando estén disponibles.
- Los **namespaces** de Linux y los contenedores aíslan procesos, red, montajes y usuarios; las máquinas virtuales añaden otra frontera. No son una garantía absoluta, pero reducen el alcance de un error.

Puedes comprobar permisos con:

```sh
umask
stat -c '%a %U:%G %n' archivo carpeta
```

Para archivos nuevos dentro de una subshell segura:

```sh
( umask 077; : > privado.txt )
stat -c '%a %n' privado.txt
```

La salida esperada es `600 privado.txt`. La `umask 077` quita todos los permisos para grupo y otros en archivos nuevos; es una buena base para archivos que contendrán datos o secretos. Ten presente que `umask` no cambia archivos que ya existen: para eso se usa `chmod`.

## Secretos: no hardcodear ni filtrar

Un **secreto** es cualquier dato cuya divulgación permitiría acceder a un recurso: una contraseña, un token de API, una llave privada, una frase de recuperación. Reglas prácticas:

- **Nunca los pongas en el código fuente**, en capturas de pantalla, en el chat ni en el historial de Git. Si se filtran, considéralos comprometidos y cámbialos.
- **No los escribas en registros.** Una bitácora de auditoría debe saber qué pasó sin guardar contraseñas ni tokens completos.
- **Guárdalos con permisos restrictivos** (`600` en un archivo de usuario, nunca en un repositorio público) o en un gestor de secretos cuando el proyecto crezca.
- **No los pases por argumentos de línea de comandos** si puedes usar archivos, variables de entorno controladas o entrada estándar; los argumentos son visibles en la lista de procesos de otros usuarios del mismo sistema.
- **Rota credenciales** si sospechas filtración y usa contraseñas largas y únicas con verificación en dos pasos donde aplique.
- **Verifica antes de publicar:** revisa que no haya archivos `.env`, llaves ni configuraciones locales con datos reales en el repositorio o en una carpeta estática.

En el proyecto de este nivel, el servicio no necesita credenciales externas; si un ejercicio futuro requiere configuración sensible, guarda la configuración en un archivo con permisos `600` fuera del repositorio.

## Criptografía práctica: hash, cifrado y contraseñas

Tres herramientas se confunden a menudo:

| Herramienta | Qué hace | Para qué se usa |
|---|---|---|
| Hash criptográfico (SHA-256, SHA-3) | Transforma datos en una huella de longitud fija; no se invierte | Integridad, cadenas de bloques de registros, firmas, contraseñas solo con KDF |
| Cifrado simétrico (AES, ChaCha20) | Oculta datos con una llave compartida y permite descifrarlos | Proteger datos en reposo o en tránsito |
| Cifrado asimétrico (RSA, ECC) | Usa llave pública y privada; firmas y acuerdo de llaves | TLS, firmas digitales, intercambio de llaves |
| KDF de contraseñas (scrypt, Argon2, PBKDF2, bcrypt) | Deriva una llave lenta y con sal a partir de una contraseña | Guardar contraseñas de usuarios o derivar llaves de una frase |

Un **hash** como SHA-256 sirve para detectar cambios: si cambias un bit del mensaje, el hash cambia por completo. No sirve para ocultar información (cualquiera puede calcular hashes de mensajes comunes) ni para guardar contraseñas por sí solo: los atacantes usan tablas de hashes y GPUs. Para contraseñas se usa un **KDF lento con sal aleatoria**; la sal evita tablas precalculadas y el costo (iteraciones y memoria) encarece los intentos.

Prueba en tu VM:

```python
import hashlib
import hmac
import secrets

material = b"frase-demo"
sal = secrets.token_bytes(16)
derivada = hashlib.scrypt(material, salt=sal, n=2**14, r=8, p=1, dklen=32)
print("longitud scrypt:", len(derivada))
print("sha256 hola:", hashlib.sha256(b"hola").hexdigest())
aleatorio = secrets.token_hex(16)
print("token_hex longitud:", len(aleatorio))
print("comparación segura:", hmac.compare_digest(derivada, derivada))
```

La salida es:

```text
longitud scrypt: 32
sha256 hola: b221d9dbb083a7f33428d7c2a3c3198ae925614d70210e28716ccaa7cd4ddb79
token_hex longitud: 32
comparación segura: True
```

También puedes comprobar el hash de un archivo o texto desde la terminal:

```sh
printf 'hola' | sha256sum
```

Debe mostrar el mismo valor `b221d9db...` que en Python. Fíjate en el uso de `secrets` en lugar de `random`: el módulo `random` está pensado para simulación y no es criptográficamente seguro; para tokens, sales y contraseñas se usa `secrets` (o `os.urandom`). `hmac.compare_digest` compara en tiempo constante para reducir ataques de temporización; no compares firmas o tokens con `==` en código sensible.

### TLS y HTTPS

Cuando dos programas se comunican por internet, **TLS** (la capa que usa HTTPS) cifra el canal, autentica al servidor con un certificado y protege contra escucha y modificación en tránsito. En Python, `ssl` envuelve sockets; en aplicaciones web, el hosting suele encargarse de TLS. TLS no protege contra un servidor malicioso, contra código vulnerable en el servidor ni contra un cliente que guarda datos de forma insegura: es una capa, no una solución completa. No inventes tu propio esquema de cifrado o de firmas; usa bibliotecas revisadas y protocolos estándar como TLS 1.3. [Criptografía moderna y criptoanálisis](criptografia-moderna-y-criptoanalisis.html) explica los modelos de seguridad y los ataques que justifican estas decisiones.

## Validación de entradas y ataques comunes

Todo dato que entra a un sistema es sospechoso hasta que se valida: longitud máxima, tipo, formato permitido y rango. La **lista blanca** (aceptar solo lo que cumple el formato) es más segura que intentar enumerar todo lo malo.

- **Inyección SQL:** ocurre cuando se concatenan entradas en consultas. En [Bases de datos relacionales](bases-de-datos-relacionales.html) se mostró cómo los marcadores `?` tratan el dato como valor y evitan que `'' OR '1'='1'` cambie la consulta. Usa parametrización siempre, incluso en consultas que parecen internas.
- **Cross-Site Scripting (XSS):** si una página inserta texto del usuario en HTML sin escapar, un atacante puede inyectar scripts. En un sitio estático sin entrada de usuarios no ocurre por formularios, pero sí si cargas scripts de terceros o usas `innerHTML` con datos no confiables. Escapa o usa APIs seguras del DOM y una política de seguridad de contenido (CSP) cuando corresponda.
- **Inyección de comandos:** ejecutar un comando del sistema con texto del usuario (`os.system("ls " + nombre)`) permite encadenar comandos. Evita el shell cuando puedas, pasa argumentos como listas (`subprocess.run(["ls", nombre])`) y valida el nombre.
- **Path traversal:** un parámetro como `../../etc/passwd` intenta salir de una carpeta permitida. Normaliza la ruta y comprueba que el destino resuelto permanece dentro de la carpeta base antes de abrir un archivo.
- **Deserialización insegura:** no uses `pickle` ni formatos que ejecuten código para leer datos de origen no confiable; prefiere JSON con validación de esquema.
- **Recursos agotados:** un cuerpo de petición gigantesco, conexiones infinitas o un bucle costoso pueden tumbar el servicio. Limita tamaño, tiempo y concurrencia; en un servicio HTTP corta la lectura y devuelve `413` cuando corresponda.
- **Control de acceso roto:** no basta con autenticar; cada operación debe comprobar que el usuario tiene permiso sobre el recurso. En servicios locales sin cuentas, el control de acceso se apoya en el aislamiento de la máquina y los permisos del archivo.
- **Registros y errores:** no devuelvas trazas internas ni detalles de configuración al cliente; responde con mensajes claros y guarda el detalle en registros locales con permisos restringidos.

Un buen hábito es revisar siempre los límites del sistema: tamaño de entrada, número de registros que devuelve una consulta, puerto donde escucha y usuario con el que corre. Los ataques de denegación de servicio más simples consisten justamente en abusar de límites ausentes.

## Registros y bitácora de auditoría

Una **bitácora de auditoría** registra quién hizo qué y cuándo. Para que sea útil:

- Incluye marca de tiempo, método o acción, ruta o recurso, código de resultado y usuario si existe.
- No guarda secretos ni datos personales innecesarios.
- Los archivos de registro tienen permisos restrictivos y, si importa detectar manipulación, se puede encadenar cada entrada con un hash del registro anterior. Así, si alguien edita o borra una línea sin recalcular toda la cadena, la verificación falla.
- Rota y conserva los registros según su utilidad; un registro que crece sin límite llena el disco.

El [Proyecto de Nivel 3](proyecto-nivel-3.html) implementa exactamente esa idea: una base SQLite para los eventos, una bitácora en texto con cadena de hashes y permisos `600`, además de validación y límites de tamaño.

## Autenticación, autorización y principios de diseño

**Autenticación** responde «¿quién eres?»; **autorización**, «¿qué puedes hacer?». Confundirlas es un error clásico: un usuario autenticado como alumno no debe poder modificar las calificaciones de otro.

- **Factores de autenticación:** algo que sabes (contraseña, PIN), algo que tienes (llave hardware, token, teléfono) y algo que eres (huella, rostro). La autenticación multifactor combina al menos dos categorías distintas; dos contraseñas no son dos factores. Las contraseñas se guardan con KDF lentos con sal; los tokens de sesión, en cookies `HttpOnly`, `Secure` y `SameSite` cuando el navegador lo permite.
- **Protocolos modernos:** OAuth 2.0 y OpenID Connect delegan el inicio de sesión a un proveedor sin compartir la contraseña; los tokens de acceso deben ser de corta vida y con alcance limitado. Los JWT se validan (firma, emisor, audiencia, expiración), no solo se decodifican.
- **Modelos de autorización:** listas de control de acceso (ACL), roles (RBAC: alumno, docente, administrador), atributos (ABAC: departamento, hora, recurso) y principio de mínimo privilegio. La comprobación se hace en el servidor para cada recurso, no solo al ocultar un botón.
- **Zero trust:** no se confía automáticamente en la red interna ni en el dispositivo por estar «dentro»; cada acceso se verifica según identidad, dispositivo, contexto y mínimo privilegio. En redes planas, un equipo infectado alcanza a todos los demás; segmentar y verificar reduce el movimiento lateral.

Principios de diseño de seguridad que siguen vigentes (Saltzer y Schroeder, 1975):

- **Mínimo privilegio:** cada proceso y usuario tiene solo los permisos necesarios, y por el tiempo necesario.
- **Valores por defecto seguros (*fail-safe defaults*):** lo que no está explícitamente permitido se deniega; ante un error, el sistema se cierra en vez de abrirse. Un firewall que permite todo si falla la regla es un mal ejemplo.
- **Diseño abierto (*open design*):** la seguridad no reside en ocultar el mecanismo (principio de Kerckhoffs) sino en la llave y en la implementación revisable. Los algoritmos y protocolos públicos resisten el escrutinio; la «seguridad por oscuridad» se rompe al filtrarse el diseño. Esto no significa publicar contraseñas ni configuraciones internas.
- **Separación de privilegios y de funciones:** dos personas o dos mecanismos deben cooperar para una acción sensible (aprobar un pago, firmar un certificado); separar quién desarrolla de quién despliega reduce abuso.
- **Mecanismo mínimo y mediación completa:** cada acceso pasa por un punto de control verificable y se usan los mecanismos más simples que basten.
- **Defensa en profundidad:** varias capas independientes (validación, permisos, aislamiento, cifrado, monitoreo) para que un fallo no comprometa todo.

La **inteligencia artificial** cambia el panorama en ambos lados. Los atacantes generan *phishing* más convincente, *deepfakes* de voz y video para fraude o ingeniería social, y automatizan la búsqueda de vulnerabilidades; los defensores usan IA para detectar anomalías, clasificar alertas y responder más rápido. Riesgos específicos: modelos que memorizan datos sensibles y los filtran, *prompt injection* en asistentes conectados a herramientas, dependencias de modelos de terceros sin revisión. La regla sigue siendo desconfiar de la entrada no confiable y verificar la identidad por canales alternos en operaciones críticas.

## Seguridad del código: tipos, enteros y desbordamientos

La seguridad no empieza en el firewall: muchos fallos nacen en el código.

- **Seguridad de tipos y de memoria:** los lenguajes con gestión de memoria y tipos fuertes (Rust, Java, C#, Python en gran medida) eliminan o reducen errores de desbordamiento y uso después de liberar. En C y C++ el programador debe validar tamaños, inicializar punteros y respetar límites; las herramientas (ASan, Valgrind, cadenas de compilación endurecidas) ayudan pero no vuelven seguro un código descuidado.
- **Desbordamiento de enteros:** los enteros tienen rango finito. En C, `int` de 32 bits con signo va de -2 147 483 648 a 2 147 483 647; sumar 1 al máximo puede ser comportamiento indefinido (o dar vuelta en aritmética sin signo). Un cálculo de tamaño `ancho * alto` que desborda puede reservar un búfer pequeño y luego copiar una imagen grande encima. En lenguajes como Python los enteros crecen solos, pero al pasar a C o a SQL hay que comprobar límites. Mitigación: validar rangos antes de calcular, usar tipos sin signo con comprobaciones explícitas o funciones seguras (`__builtin_add_overflow`, `checked` en Rust).
- **Stack smashing (desbordamiento de pila):** copiar más datos de los que caben en un búfer local (por ejemplo, con `strcpy` sin límite) sobrescribe la dirección de retorno y el atacante puede intentar redirigir la ejecución. Se evita con funciones que reciben el tamaño (`snprintf`, `strlcpy`), validando longitudes y usando canarios de pila, ASLR y NX (ver [Memoria virtual y sistemas de archivos](memoria-virtual-y-sistemas-de-archivos.html)). [Memoria y punteros en C](memoria-y-punteros-en-c.html) explica la pila y el montículo.
- **Errores lógicos y de validación:** inyecciones, control de acceso roto, condiciones de carrera (TOCTOU: comprobar un archivo y usarlo después de que cambió) y autenticación mal implementada no los atrapa el compilador. Se cubren con revisión, pruebas adversariales y minimizar el código de seguridad propio.

## Ingeniería de seguridad: privacidad, riesgo y retorno

La seguridad es un proceso de ingeniería, no una lista de herramientas:

- **Metas de privacidad:** minimizar datos recogidos, definir finalidad y retención, anonimizar o seudonimizar cuando sea posible, limitar accesos y permitir al titular consultar, corregir y borrar. La privacidad se diseña desde el requisito, no se añade como aviso legal al final.
- **Análisis situacional y modelado de amenazas:** identificar activos, actores, capacidades, superficies de exposición y escenarios. Metodologías como STRIDE (suplantación, manipulación, repudio, divulgación, denegación de servicio, elevación de privilegios) o árboles de ataque ayudan a priorizar. La pregunta no es «¿es seguro?» sino «¿contra qué, con qué probabilidad y con qué impacto?».
- **Compromisos:** toda medida cuesta tiempo, dinero, usabilidad y complejidad. Cifrar todo y pedir MFA en cada clic puede ser inviable; no hacerlo en datos de salud es negligencia. El **retorno de inversión en seguridad (ROI)** se estima comparando costo de la medida con reducción esperada de pérdidas (fraude, multas, interrupción, reputación). No es una fórmula exacta: es una conversación documentada con los responsables del sistema.
- **Ciclo de vida:** requisitos de seguridad, diseño, codificación segura, pruebas (incluidas pruebas de penetración autorizadas), despliegue endurecido, monitoreo, respuesta y mejora. Las dependencias se inventarían y actualizan; los secretos se rotan.

## Forense, gobernanza y respuesta a incidentes

Cuando algo falla hace falta responder con orden: **preparación**, **detección y análisis**, **contención**, **erradicación**, **recuperación** y **lecciones aprendidas** (NIST SP 800-61). En la fase forense importa preservar la evidencia: imágenes de disco y volcados de memoria antes de reiniciar, hashes para demostrar integridad, cadena de custodia documentada y registros de auditoría protegidos. Sin evidencia confiable no se puede determinar el alcance ni aprender del incidente.

La **gobernanza de seguridad** define políticas, roles, normas y controles de cumplimiento; marcos como ISO/IEC 27001 (sistema de gestión), NIST Cybersecurity Framework (identificar, proteger, detectar, responder, recuperar) y controles CIS orientan a organizaciones. En proyectos pequeños basta con empezar por lo esencial: inventario, actualizaciones, copias de seguridad probadas, mínimos privilegios, registros y un plan de qué hacer si se filtra un secreto. La ética profesional y los marcos legales de privacidad se conectan en [Ética, licencias y profesión](etica-licencias-y-profesion.html) y [Privacidad, tecnología y libertades civiles](privacidad-tecnologia-y-libertades-civiles.html).

## Errores frecuentes

- **Pensar que HTTPS es suficiente.** TLS protege el canal; no evita inyección SQL, XSS, contraseñas débiles ni un servicio expuesto con permisos amplios.
- **Guardar contraseñas con SHA-256 o MD5 simple.** Se necesitan KDF lentos con sal (scrypt, Argon2, bcrypt o PBKDF2 con parámetros adecuados).
- **Usar `random` para tokens.** No es criptográfico; usa `secrets`.
- **Inventar criptografía.** Un algoritmo casero o modos de cifrado sin autenticación suelen romperse; usa bibliotecas estándar y TLS.
- **Hardcodear secretos o subirlos a Git.** Un secreto publicado sigue viviendo en el historial aunque lo borres del último commit; rótalo.
- **Ejecutar como root o dar permisos 777.** Amplía el daño de cualquier error; aplica mínimo privilegio.
- **Confiar en validaciones del cliente.** El usuario controla su navegador y puede enviar peticiones directamente; valida en el servidor y en la base de datos.
- **Olvidar actualizar dependencias.** Las vulnerabilidades conocidas en bibliotecas son una vía común de entrada; mantén actualizado tu entorno y revisa avisos.
- **Ignorar los registros o no protegerlos.** Sin auditoría no puedes detectar abusos; con registros legibles por todos o sin control de integridad, tampoco puedes confiar en ellos.
- **Registrar contraseñas o tokens completos.** Un registro filtrado se convierte en una filtración de credenciales.

## Cómo comprobar lo aprendido

1. Ejecuta el ejemplo de `hashlib` y `secrets`. Comprueba que `len(derivada) == 32`, que `sha256sum` de `hola` coincide con el valor mostrado y que `token_hex(16)` produce 32 caracteres. ¿Por qué no usar `hashlib.sha256(b"frase-demo")` directamente para guardar una contraseña? Respuesta esperada: es demasiado rápido y no tiene sal; se usa un KDF lento con sal.
2. Ejecuta en una carpeta temporal `( umask 077; : > privado.txt )` y comprueba con `stat` que el modo es `600`. Explica qué había pasado si hubieras creado el archivo antes con `umask 022`.
3. Escribe una función de validación para un campo `usuario` que acepte de 1 a 32 caracteres `[a-z0-9_-]` y rechace mayúsculas, espacios y caracteres raros. Prueba con `ana`, `ana-2`, `Ana` y `ana;rm`. Respuesta esperada: solo los dos primeros pasan.
4. Explica por qué `subprocess.run(["ls", nombre])` es más seguro que `os.system("ls " + nombre)` si `nombre` viene del usuario. Respuesta esperada: sin shell no se interpretan metacaracteres como `;`, `|` o `$()`; además se debe validar la ruta.
5. Imagina que editas una línea de la bitácora de auditoría del proyecto para ocultar un evento. ¿Cómo detectarías el cambio? Respuesta esperada: la verificación recalcula cada hash encadenado; editar una línea cambia su hash y rompe la cadena de las siguientes.
6. Menciona tres medidas que aplicarías antes de exponer un servicio local a una red compartida. Respuesta esperada: escuchar solo en la interfaz necesaria, exigir autenticación, usar TLS, limitar tamaño y tasa de peticiones, ejecutar con usuario sin privilegios, actualizar dependencias y revisar registros.

Aplica estas ideas en [Práctica — servicio local](practica-servicio-local.html) con permisos y bitácora, y en el [Proyecto de Nivel 3](proyecto-nivel-3.html) con validación, límites, cadena de hashes y aislamiento en `127.0.0.1`. Para el manejo de entradas en sitios web, repasa [HTTP y web estática](http-y-web-estatica.html).

## Preguntas para seguir explorando

- ¿Qué diferencia hay entre autenticación y autorización, y por qué un servicio local sin cuentas aún necesita permisos de archivos?
- ¿Cómo funciona una firma digital usando hash y criptografía asimétrica?
- ¿Qué riesgos añade una dependencia de terceros y cómo se revisan sus versiones?
- ¿Cómo cambiarías el modelo de amenazas de un servicio si pasara de escuchar en `127.0.0.1` a hacerlo en una red pública?
