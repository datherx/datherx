---
titulo: "Criptografía moderna y criptoanálisis: de los cifrados clásicos a curvas elípticas y modelos de seguridad"
slug: criptografia-moderna-y-criptoanalisis
tipo: disciplina
disciplina: Informática
tema: Cifrados clásicos, criptografía simétrica y asimétrica, campos finitos, curvas elípticas y modelos de ataque
nivel: profundo
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo evolucionó la criptografía de los cifrados clásicos a AES, RSA, Diffie-Hellman y curvas elípticas, qué papel juegan los campos finitos y los números primos, qué significa demostrar seguridad con modelos de ataque y por qué la criptografía mal usada se rompe aunque el algoritmo sea bueno.
prerrequisitos:
  - Haber leído Seguridad en sistemas y Practica — aritmética modular, Diffie-Hellman y RSA de juguete
  - Manejar aritmética modular, potencias y congruencias básicas
fundamentos:
  - La criptografía moderna se basa en problemas computacionales difíciles, no en secretos sobre el algoritmo
  - Los cifrados simétricos usan la misma clave para cifrar y descifrar; los asimétricos usan pares de claves
  - Los campos finitos y las curvas elípticas permiten construir grupos donde el problema del logaritmo discreto es difícil
  - El criptoanálisis formal define modelos de ataque y demuestra seguridad reduciendo a problemas difíciles
  - Un buen algoritmo con mal uso (nonce repetido, padding, clave débil) sigue siendo inseguro
relaciones:
  - prerrequisito:seguridad-en-sistemas
  - prerrequisito:practica-criptografia-modular
  - relacionado_con:complejidad-computacional-p-np
  - relacionado_con:representacion-de-datos
  - relacionado_con:matematica-discreta-demostraciones-y-conteo
  - relacionado_con:delitos-informaticos-y-marco-legal
  - parte_de:informatica-mapa
fuentes:
  - Crypto101 — «Crypto101» — https://www.crypto101.io/
  - NIST — «FIPS 197: Advanced Encryption Standard (AES)» — https://csrc.nist.gov/pubs/fips/197/final
  - NIST — «FIPS 186-5: Digital Signature Standard» — https://csrc.nist.gov/pubs/fips/186-5/final
  - SafeCurves — «SafeCurves: choosing safe curves for elliptic-curve cryptography» — https://safecurves.cr.yp.to/
  - MIT OpenCourseWare — «6.875 Cryptography and Cryptanalysis» — https://ocw.mit.edu/courses/6-875-cryptography-and-cryptanalysis-spring-2018/
  - Singh, «The Code Book» (referencia bibliográfica, sin enlace)
  - Boneh y Shoup, «A Graduate Course in Applied Cryptography» (referencia bibliográfica, sin enlace)
limites:
  - Es una introducción conceptual y matemática; no demuestra teoremas de seguridad ni construye reducciones completas.
  - No cubre criptografía post-cuántica, pruebas de conocimiento cero, cifrado homomórfico ni protocolos avanzados.
  - No enseña a romper implementaciones reales ni a explotar vulnerabilidades; los ejemplos de ataque son educativos y sobre datos propios.
  - No sustituye las recomendaciones de bibliotecas criptográficas auditadas ni asesoría profesional.
---

## Qué es la criptografía y qué no

La **criptografía** es la disciplina que estudia cómo proteger información frente a adversarios: confidencialidad (que no la lean), integridad (que no la alteren), autenticidad (que sepan quién la envió) y disponibilidad (que el sistema siga funcionando). Se apoya en matemáticas y en teoría de la complejidad, y se usa a diario en TLS, mensajería, pagos, discos cifrados y firmas digitales.

Un principio clave es la **ley de Kerckhoffs**: la seguridad de un sistema debe residir en la clave, no en mantener secreto el algoritmo. Los algoritmos modernos se publican, se analizan durante años y se estandarizan; el atacante conoce el diseño y el único secreto es la clave. «Seguridad por obscuridad» (un algoritmo inventado y escondido) suele fallar cuando alguien lo descubre o lo filtra.

La criptografía no resuelve todos los problemas: no elimina la ingeniería social, no protege contra malware que ya controla tu dispositivo, no arregla una aplicación que filtra datos por otro lado y no garantiza que la clave no se guarde en un lugar inseguro. Es una capa dentro de un sistema, no una capa mágica.

## Cifrados clásicos y su criptoanálisis

Antes de las computadoras, los cifrados se hacían a mano:

- **César:** desplaza cada letra un número fijo de posiciones; la clave es el desplazamiento. Se rompe probando 26 posibles o por análisis de frecuencia.
- **Sustitución monoalfabética:** asigna cada letra a otra de forma arbitraria. El espacio de claves es grande, pero las frecuencias de letras y bigramas del idioma delatan la sustitución.
- **Vigenère:** suma una palabra clave repetida; durante siglos se creyó irrompible. El **análisis de Kasiski** y el índice de coincidencia descubren la longitud de la clave y luego rompen cada columna como un César.
- **Máquina Enigma:** cifrado polialfabético con rotores; su ruptura en Bletchley Park combinó matemáticas, procedimientos operativos y esfuerzo humano. Fue un hito histórico y una lección de que los errores de uso importan tanto como el diseño.

Estos cifrados tienen una **clave corta o estructura estadística** y no sirven para seguridad actual. Su valor es didáctico: enseñan que el criptoanálisis no adivina, explota regularidades y errores. Un principio que sigue vigente es que el texto cifrado no debe revelar patrones del texto claro.

## Seguridad perfecta y criptografía simétrica

El **cifrado de Vernam** (one-time pad) usa una clave aleatoria tan larga como el mensaje, usada una sola vez. Shannon demostró que ofrece **secreto perfecto**: el texto cifrado no da ninguna información sobre el mensaje. Es inutilizable a gran escala porque repartir claves tan largas y no reutilizarlas es carísimo. Si la clave se repite, se rompe: dos mensajes cifrados con la misma clave filtran la diferencia entre ambos.

La criptografía simétrica práctica relaja la exigencia: usa una clave corta (128 o 256 bits) y una función segura que resiste ataques computacionales. **AES** (Advanced Encryption Standard, FIPS 197) es un cifrado de bloque de 128 bits con claves de 128, 192 o 256 bits; se usa en modo (GCM, CBC, CTR, entre otros) porque cifrar bloques sueltos no basta. En cifrado autenticado (AEAD), como AES-GCM, se cifra y se autentica a la vez con un nonce/tag.

Reglas críticas de uso:

- **Nunca reutilices un nonce** con la misma clave en AES-GCM: permite forjar mensajes y recuperar información.
- **Usa IVs/nonces aleatorios** cuando el modo lo requiere; un IV predecible puede filtrar datos en CBC.
- **No uses ECB** para datos con estructura: bloques iguales producen salida igual y el patrón del texto claro se ve.
- **Deriva claves** de contraseñas con Argon2, scrypt o PBKDF2, no con un hash rápido.
- **Prefiere bibliotecas y construcciones estándar** (libsodium, OpenSSL, NaCl) a implementar primitivas desde cero. La criptografía es fácil de hacer mal.

Los **hashes criptográficos** (SHA-256, SHA-3) producen una huella de tamaño fijo resistente a preimagen y colisiones. Un **MAC** (HMAC) autentica mensajes con clave; una **firma digital** autentica y da no repudio usando clave pública.

## Campos finitos y matemáticas para criptografía

Los cifrados asimétricos usan grupos matemáticos donde ciertas operaciones son fáciles y otras difíciles.

Un **cuerpo finito** (o campo) `GF(p)` con `p` primo es el conjunto `{0, 1, ..., p-1}` con suma y multiplicación módulo `p`. Todo elemento distinto de cero tiene inverso multiplicativo, calculable con el algoritmo extendido de Euclides. También existen campos de `2^m` elementos, `GF(2^m)`, que se usan en criptografía de hardware y en ciertos esquemas basados en códigos.

En `GF(p)`, para un generador `g` y un primo `p` grande:

- **Exponenciación modular:** calcular `g^a mod p` es rápido, incluso con `a` de miles de bits, usando exponenciación por cuadrados (O(log a) multiplicaciones).
- **Logaritmo discreto:** dado `g` y `h = g^a mod p`, hallar `a` se cree difícil cuando `p` es grande y está bien elegido. No se conoce algoritmo polinomial clásico.

Esa asimetría sostiene a Diffie-Hellman y a DSA/ECDSA. La **factorización de enteros** es el problema análogo que sostiene a RSA: multiplicar dos primos grandes es fácil, factorizar su producto se cree difícil. Ojo: no se sabe si estos problemas son NP-completos ni si están en NP; son problemas con propiedad de trampa (*trapdoor*) o de un solo sentido que la comunidad cree difíciles por evidencia acumulada.

### Curvas elípticas

Una **curva elíptica** sobre un campo finito es el conjunto de puntos `(x, y)` que satisfacen una ecuación como `y² = x³ + ax + b` (más el punto en el infinito). Los puntos forman un grupo con una operación de suma geométrica; repetir la suma de un punto genera múltiplos `kP`.

La **criptografía de curva elíptica (ECC)** usa el problema del logaritmo discreto en el grupo de puntos: dado `P` y `Q = kP`, hallar `k` se cree difícil. La ventaja es que se obtiene la misma seguridad con claves mucho más cortas que RSA o Diffie-Hellman de campo finito: una clave de 256 bits en Curve25519 equivale aproximadamente a 3072 bits de RSA en seguridad práctica. Eso ahorra memoria, ancho de banda y tiempo.

No todas las curvas son seguras: hay curvas con propiedades raras o suaves. **SafeCurves** documenta criterios para elegir curvas resistentes (como Curve25519 y Curve448, usadas en TLS y Signal). Implementar ECC desde cero es especialmente peligroso por ataques de canal lateral (tiempo, caché, consumo) y por la necesidad de validar puntos; por eso se usan bibliotecas auditadas.

## Criptografía asimétrica en práctica

- **Diffie-Hellman:** dos partes acuerdan un secreto compartido sobre un canal público. Cada una elige un exponente secreto, intercambia `g^a` y `g^b`, y calcula `g^(ab)`. Un observador no puede calcular el secreto sin resolver el logaritmo discreto. En la práctica se usa DH efímero (ECDHE) para dar *forward secrecy*: si la clave privada se filtra mañana, las sesiones de ayer siguen siendo seguras.
- **RSA:** se genera `n = p·q`, se elige `e` coprimo con `φ(n)` y se calcula `d = e⁻¹ mod φ(n)`. Cifrar es `c = m^e mod n`; descifrar `m = c^d mod n`. Solo funciona con **padding seguro** (OAEP para cifrado, PSS para firma); el RSA de libro de texto es determinista y vulnerable. RSA también se usa para firmas digitales.
- **Firmas digitales (ECDSA, Ed25519, RSA-PSS):** firman un hash del mensaje con la clave privada; cualquiera verifica con la pública. Ed25519 es una opción moderna, rápida y determinista.
- **Intercambio de claves y certificados:** TLS combina ECDHE para el acuerdo de claves, certificados X.509 firmados por una autoridad de certificación para autenticar el servidor y AEAD (AES-GCM o ChaCha20-Poly1305) para cifrar y autenticar los datos. La confianza en TLS depende de la PKI, de que el cliente valide el certificado y de que no haya errores de configuración.

### Generadores aleatorios

La aleatoriedad es un ingrediente de seguridad. Los generadores **pseudoaleatorios criptográficos (CSPRNG)** toman una semilla secreta (entropía del sistema) y producen una secuencia impredecible; `/dev/urandom` en Linux es un ejemplo. Usar `random` de Python (que es predecible) para generar tokens, claves o nonces es un error clásico. Un generador con estado filtrado o con semilla débil puede comprometer todo el sistema aunque el cifrado sea AES.

## Criptoanálisis formal: modelos y demostraciones

Decir «este esquema es seguro» exige precisión. El criptoanálisis formal define:

1. **Modelo de adversario:** qué puede hacer el atacante (ver texto cifrado, elegir mensajes, adaptarse, corromper partes, medir tiempo).
2. **Objetivo:** distinguir el cifrado de un texto aleatorio (IND), recuperar la clave, falsificar una firma (EUF-CMA), etc.
3. **Modelo de seguridad:** por ejemplo **IND-CPA** (indistinguibilidad ante ataque de texto plano elegido) o **IND-CCA2** (también puede pedir descifrados de otros textos cifrados).
4. **Reducción:** se demuestra que si un adversario rompe el esquema, entonces se usa ese adversario para resolver el problema matemático difícil subyacente (factorizar RSA, romper el logaritmo discreto, romper AES). Como se cree que el problema es difícil, el esquema es seguro en el modelo.

AES o SHA-256 no tienen una demostración de seguridad desde problemas matemáticos porque los criptógrafos desconfían de reducciones basadas en su propia estructura; su confianza viene de años de análisis público. En cambio, protocolos de clave pública y construcciones como OAEP, PSS, GCM o los esquemas de firma sí tienen pruebas bajo supuestos. Las demostraciones tienen límites: no cubren fallos de implementación, canales laterales ni errores de uso.

### Ataques que importan en la práctica

- **Fuerza bruta:** depende del tamaño de clave; 128 bits es inalcanzable con tecnología clásica, pero una contraseña de 8 caracteres no.
- **Ataque del cumpleaños:** con un hash de n bits, encontrar una colisión cuesta ~2^(n/2). Por eso SHA-256 tiene 128 bits de seguridad de colisión, no 256.
- **Padding oracles:** un servidor que responde distinto ante un padding inválido puede filtrar el texto claro (caso histórico de CBC en SSL/TLS).
- **Nonce repetido:** en AES-GCM o ECDSA repetir el nonce permite recuperar la clave o falsificar; es un fallo devastador.
- **Canales laterales:** tiempos de ejecución, caché, consumo o radiación electromagnética pueden filtrar claves aunque el algoritmo sea correcto. Las implementaciones de tiempo constante importan.
- **Errores de protocolo y configuración:** aceptar versiones viejas de TLS, no verificar el nombre del certificado, usar HTTP en lugar de HTTPS o confiar en un RNG predecible rompe el sistema sin romper la matemática.
- **Computación cuántica (futuro):** el algoritmo de Shor resolvería factorización y logaritmo discreto en tiempo polinomial si existiera una computadora cuántica a escala suficiente. Por eso se investiga criptografía post-cuántica (basada en retículos, códigos, hashes) y se recomienda migrar a largo plazo; AES y SHA-256 adelgazan su seguridad pero siguen siendo útiles con claves más grandes.

## Errores frecuentes

- **Inventar tu propio cifrado.** La regla es usar construcciones estándar y bibliotecas auditadas.
- **Reutilizar clave o nonce.** Un nonce repetido puede romper AES-GCM, ECDSA o un one-time pad.
- **Usar ECB.** Filtra patrones; nunca es adecuado para datos estructurados.
- **Guardar contraseñas con hash rápido o cifrado reversible.** Usa Argon2 o scrypt con sal única; nunca guardes contraseñas en texto claro.
- **Creer que RSA es seguro con clave de 1024 bits.** Está deprecado; usa al menos 2048 o mejor ECC.
- **Usar un algoritmo seguro con un generador aleatorio inseguro.** La entropía es parte del sistema.
- **Implementar criptografía en software de producción sin necesidad.** La probabilidad de un error sutil es alta; usa TLS y bibliotecas bien mantenidas.
- **Confundir cifrar con autenticar.** El cifrado sin integridad puede ser manipulado; usa AEAD.

## Cómo comprobar lo aprendido

1. Cifra «HOLA» con César desplazamiento 3 y descífralo. ¿Por qué un atacante con el texto cifrado puede recuperarlo sin saber el desplazamiento? Respuesta esperada: «KROD»; solo hay 26 claves y por fuerza bruta o frecuencia se encuentra el desplazamiento.
2. En RSA de juguete con `p=61`, `q=53`, `e=17`, calcula `n`, `φ(n)` y `d`. Respuesta esperada: `n=3233`, `φ(3233)=3120`, `d=2753` (17×2753 mod 3120 = 1).
3. Explica por qué repetir el nonce en AES-GCM es catastrófico. Respuesta esperada: el flujo de clave se reutiliza para cifrar dos mensajes; su XOR filtra la diferencia de textos y se pueden forjar tags.
4. ¿Por qué se dice que Curve25519 da la misma seguridad que RSA con claves mucho más cortas? Respuesta esperada: porque el problema del logaritmo discreto en el grupo de la curva es difícil y las estimaciones de seguridad sitúan 256 bits de ECC a la altura de ~3072 bits de RSA.
5. ¿Qué significa que un esquema sea IND-CCA2? Respuesta esperada: que un atacante con acceso a un oráculo de descifrado (salvo el reto) no puede distinguir entre cifrados de dos mensajes que eligió.
6. ¿Por qué un hash de 256 bits ofrece 128 bits contra colisiones? Respuesta esperada: por el ataque del cumpleaños, que encuentra colisión en ~2^(n/2) intentos.

## Lo que esta ficha no resuelve

- No enseña a implementar AES, RSA, ECC ni TLS desde cero; hacerlo bien es un proyecto especializado.
- No cubre criptografía post-cuántica, pruebas de conocimiento cero, firmas agregadas ni protocolos avanzados.
- No trata criptoanálisis ofensivo ni explotación de sistemas reales; es material educativo.
- No sustituye las guías de seguridad de bibliotecas ni una auditoría profesional.

## Preguntas para seguir explorando

- ¿Por qué la criptografía simétrica y la asimétrica se usan juntas en TLS en lugar de usar solo una?
- ¿Qué diferencia hay entre un hash, un MAC y una firma digital?
- ¿Qué pasaría con tus contraseñas si mañana se rompiera SHA-256?
- ¿Cómo diseñarías un sistema que no necesite confiar en un servidor central de claves?
- ¿Por qué una implementación de tiempo constante puede ser necesaria aunque el algoritmo sea seguro?
