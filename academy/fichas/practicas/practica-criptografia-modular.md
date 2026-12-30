---
titulo: "Práctica — aritmética modular, Diffie-Hellman y RSA de juguete"
slug: practica-criptografia-modular
tipo: practica
disciplina: Informática
tema: Aritmética modular, inversos, intercambio Diffie-Hellman, RSA con números pequeños, hash y generadores seguros
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-29
resumen: Con Python de biblioteca estándar, calcular potencias modulares e inversos, simular un intercambio Diffie-Hellman y un cifrado RSA con números pequeños, y comprobar por qué estos juguetes no sirven para proteger información real.
prerrequisitos:
  - Haber leído Seguridad en sistemas
  - Saber usar funciones y números enteros grandes en Python
fundamentos:
  - La aritmética modular trabaja con restos de divisiones y permite calcular potencias enormes de forma eficiente
  - El inverso modular existe cuando dos números son coprimos y se calcula con el algoritmo extendido de Euclides
  - Diffie-Hellman permite a dos partes construir un secreto compartido por un canal público usando exponenciación modular
  - RSA se basa en la dificultad de factorizar números grandes; con claves pequeñas es trivial romperlo
  - El hash verifica integridad, pero no cifra; los secretos reales usan generadores criptográficos y bibliotecas revisadas
relaciones:
  - prerrequisito:seguridad-en-sistemas
  - aplicacion_de:seguridad-en-sistemas
  - relacionado_con:delitos-informaticos-y-marco-legal
  - relacionado_con:algebra-lineal-para-computacion
  - relacionado_con:representacion-de-datos
  - parte_de:informatica-mapa
fuentes:
  - Python Software Foundation — «Funciones integradas: pow» (potencia modular e inverso modular) — https://docs.python.org/es/3/library/functions.html
  - Python Software Foundation — «secrets — Generar números aleatorios para gestionar secretos» — https://docs.python.org/es/3/library/secrets.html
  - Python Software Foundation — «hashlib — Funciones de resumen criptográfico» — https://docs.python.org/es/3/library/hashlib.html
  - NIST — «Special Publication 800-175B: Guideline for Using Cryptographic Standards in the Federal Government: Cryptographic Mechanisms» (2020) — https://csrc.nist.gov/pubs/sp/800/175/b/final
  - NIST — «FIPS PUB 197: Advanced Encryption Standard (AES)» (2001) — https://csrc.nist.gov/pubs/fips/197/final
  - IETF — «RFC 8017: PKCS #1: RSA Cryptography Specifications Version 2.2» (2016) — https://www.rfc-editor.org/rfc/rfc8017
  - Electronic Frontier Foundation — «Surveillance Self-Defense» (guías de seguridad digital, consultado 29-12-2026) — https://ssd.eff.org/
  - Khan Academy — «What is modular arithmetic?» (consultado 29-12-2026) — https://www.khanacademy.org/computing/computer-science/cryptography/modarithmetic/a/what-is-modular-arithmetic
limites:
  - Es una práctica educativa con números diminutos; los algoritmos de juguete son inseguros y no deben usarse para cifrar, firmar, autenticar ni almacenar contraseñas reales.
  - No enseña a implementar RSA con relleno OAEP, TLS, certificados, gestión de claves ni auditoría criptográfica.
  - No cubre criptografía de curva elíptica, cifrado simétrico AES en profundidad, firmas digitales ni protocolos modernos.
  - No reemplaza bibliotecas criptográficas profesionales ni las recomendaciones vigentes de NIST, IETF y organismos de seguridad.
---

## Qué vas a practicar

Vas a escribir un script de Python que:

1. Calcula potencias modulares e inversos modulares.
2. Simula un intercambio **Diffie-Hellman** con un primo pequeño y comprueba que ambas partes obtienen el mismo secreto.
3. Cifra y descifra un número con **RSA de juguete** usando primos pequeños.
4. Observa cómo se rompe la clave diminuta y por qué la seguridad real exige números enormes y relleno criptográfico.
5. Distingue **hash** de cifrado y usa `secrets` en lugar de `random` para tokens.

## Materiales y seguridad

Necesitas Python 3 y una terminal. Trabaja en una carpeta temporal propia, sin datos personales ni secretos reales. No uses estos scripts para proteger archivos o contraseñas.

```sh
taller="/tmp/practica-cripto-$(id -u)"
mkdir -p "$taller"
cd "$taller"
python3 --version
```

Riesgo: bajo. Consumo: mínimo. La única precaución es no confundir el ejercicio con criptografía real.

## Experimento 1: aritmética modular e inversos

Guarda este script como `cripto.py` y ejecútalo:

```python
from math import gcd

p, g = 23, 5
a, b = 6, 15
A = pow(g, a, p)
B = pow(g, b, p)
secreto_a = pow(B, a, p)
secreto_b = pow(A, b, p)
print("Diffie-Hellman de juguete:", A, B, secreto_a, secreto_b, "coinciden:", secreto_a == secreto_b)

p, q = 61, 53
n = p * q
phi = (p - 1) * (q - 1)
e = 17
assert gcd(e, phi) == 1
d = pow(e, -1, phi)
m = 65
c = pow(m, e, n)
m_recuperado = pow(c, d, n)
print("RSA de juguete: n=", n, "phi=", phi, "d=", d, "cifrado=", c, "recuperado=", m_recuperado)

import hashlib, secrets
print("token seguro:", secrets.token_hex(8))
print("sha256 de 'hola':", hashlib.sha256(b"hola").hexdigest()[:16], "...")
```

Salida aproximada (el token cambia en cada ejecución):

```text
Diffie-Hellman de juguete: 8 19 2 2 coinciden: True
RSA de juguete: n= 3233 phi= 3120 d= 2753 cifrado= 2790 recuperado= 65
token seguro: 099dc6a3ec895f2f
sha256 de 'hola': b221d9dbb083a7f3 ...
```

Entiende cada línea:

- `pow(g, a, p)` calcula `gᵃ mod p` de forma eficiente aunque el exponente sea enorme; es la operación base de Diffie-Hellman y RSA.
- En el intercambio Diffie-Hellman, Ana elige `a`, calcula `A = gᵃ mod p` y lo envía; Beto elige `b`, calcula `B = gᵇ mod p`. Ana calcula `Bᵃ mod p` y Beto `Aᵇ mod p`; ambos obtienen el mismo valor `g^(a·b) mod p` sin haber enviado sus exponentes.
- En RSA de juguete, `n = p·q`, `φ(n) = (p−1)(q−1)`, `e` es coprimo con `φ` y `d` es el inverso de `e` módulo `φ`. La clave pública es `(n, e)` y la privada `d`. Cifrar es `c = m^e mod n`; descifrar es `m = c^d mod n`.
- `hashlib.sha256` produce una huella de 256 bits; sirve para verificar integridad, no para recuperar el mensaje original.
- `secrets.token_hex(8)` genera un token con aleatoriedad criptográfica; `random` no está diseñado para secretos.

## Experimento 2: rompe la clave de juguete

Con `n = 3233`, factorizar es fácil: prueba divisores enteros desde 2 hasta `√n` y verás que `3233 = 53 × 61`. Escribe un pequeño script:

```python
n = 3233
for d in range(2, int(n**0.5) + 1):
    if n % d == 0:
        print("factor:", d, "y", n // d)
        break
```

Con `p` y `q` recuperas `φ(n)`, el inverso de `e` y puedes descifrar cualquier mensaje. En RSA real, `n` tiene 2048 bits o más (cientos de dígitos), de modo que factorizar es inviable con la tecnología actual. Pero RSA real también requiere **relleno OAEP** (PKCS #1 v2.2, RFC 8017) y protección contra ataques de temporización; cifrar directamente el número del mensaje sin relleno es inseguro. Los cifrados simétricos modernos como AES (FIPS 197) se usan para datos masivos; RSA o curva elíptica suelen usarse para intercambiar claves o firmar.

## Experimento 3: hash, contraseñas y aleatoriedad

Prueba estas ideas:

- Hashear dos veces el mismo texto da el mismo resultado; cambiar un solo carácter produce un hash completamente distinto.
- Un hash no se puede «descifrar», pero contraseñas débiles sí se pueden adivinar probando diccionarios. Por eso las contraseñas no se guardan con SHA-256 simple, sino con funciones lentas y saladas como Argon2, scrypt o bcrypt.
- Cambia `secrets.token_hex(8)` por `random.randbytes(8).hex()` y reflexiona: aunque el formato se parezca, `random` es predecible si se conoce o adivina la semilla. Para claves, tokens, contraseñas y nonces se usa `secrets` o el generador del sistema operativo.

También puedes comprobar el **inverso modular** con `pow(17, -1, 3120)` y verificar que `17 * 2753 % 3120 == 1`.

## Cómo registrar la práctica

Anota en una tabla: operación, entradas, resultado y para qué sirve. Responde:

1. ¿Por qué `pow(g, a, p)` es rápido incluso con exponentes grandes?
2. ¿Por qué dos partes que nunca compartieron un secreto pueden coincidir en `secreto_a == secreto_b`?
3. ¿Cuánto tarda tu script en factorizar `n = 3233`? ¿Por qué no puedes factorizar un `n` de 2048 bits?
4. ¿Por qué no se debe usar `random` para generar claves?
5. ¿Por qué un hash no es un cifrado?

## Errores comunes

- Creer que porque el algoritmo tiene nombre matemático ya es seguro: los parámetros diminutos lo hacen trivial.
- Confundir `pow(a, b)` con `pow(a, b, m)`: sin tercer argumento, `pow` calcula la potencia completa y se vuelve lento con números grandes.
- Usar `e = 3` o moduli pequeños en RSA real: es inseguro; además, sin relleno, RSA es determinista y vulnerable.
- Implementar tu propia criptografía en producción: usa bibliotecas revisadas y protocolos estándar como TLS.
- Guardar contraseñas con SHA-256 o MD5 sin sal ni coste: usa funciones de derivación de contraseñas.
- Escribir tokens o claves en repositorios, chats o variables de entorno compartidas.

## Lo que esta práctica no cubre

- No enseña criptografía moderna completa ni prueba de seguridad de algoritmos.
- No muestra cómo usar TLS, certificados, firmas digitales, AES en modo seguro ni gestión de claves.
- No enseña a cifrar archivos reales ni a configurar discos cifrados o gestores de contraseñas.
- No sustituye asesoría profesional de seguridad ni el cumplimiento de normas aplicables.

## Preguntas para seguir explorando

- Si alguien intercepta `A` y `B` en Diffie-Hellman, ¿por qué no puede calcular el secreto fácilmente?
- ¿Qué pasaría si `p` no fuera primo o si `g` tuviera orden pequeño?
- ¿Por qué se necesita relleno OAEP en RSA?
- ¿Qué diferencia hay entre integridad, confidencialidad y autenticación?
- ¿Por qué las mejores prácticas cambian con los años y quién las recomienda?
