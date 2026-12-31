---
titulo: "Redes TCP/IP: capas, direcciones, puertos, DNS y diagnóstico"
slug: redes-tcp-ip
tipo: disciplina
disciplina: Informática
tema: Capas de red, IP, TCP, UDP, DNS y diagnóstico en loopback
nivel: profundo
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo viajan los datos por capas desde una aplicación hasta la red, qué resuelven IP, TCP, UDP y DNS, cómo se conectan dos procesos con sockets y cómo diagnosticar fallos en una máquina aislada.
prerrequisitos:
  - Entender procesos y llamadas al sistema
  - Saber representar datos en binario y usar puertos y protocolos como conceptos básicos de terminal
  - Manejar la terminal y archivos de configuración
fundamentos:
  - Las redes se organizan en capas; cada capa encapsula los datos de la anterior y añade su encabezado
  - Una dirección IP identifica una interfaz y un puerto identifica un proceso dentro de un protocolo de transporte
  - TCP ofrece un flujo de bytes confiable y ordenado; UDP envía datagramas sin conexión ni garantía de entrega
  - DNS traduce nombres legibles a direcciones IP mediante consultas recursivas y caché
  - Los sockets y las herramientas de diagnóstico permiten observar conexiones y resolver fallos por capas
relaciones:
  - prerrequisito:representacion-de-datos
  - prerrequisito:terminal-y-archivos
  - prerrequisito:sistemas-operativos-procesos
  - parte_de:informatica-mapa
  - relacionado_con:http-y-web-estatica
  - relacionado_con:seguridad-en-sistemas
  - relacionado_con:practica-red-local
  - relacionado_con:practica-servicio-local
  - relacionado_con:proyecto-nivel-3
  - relacionado_con:computacion-distribuida-y-nube
  - relacionado_con:criptografia-moderna-y-criptoanalisis
  - relacionado_con:rendimiento-y-evaluacion-de-sistemas

fuentes:
  - IETF — RFC 791, «Internet Protocol» — https://www.rfc-editor.org/rfc/rfc791
  - IETF — RFC 9293, «Transmission Control Protocol (TCP)» — https://www.rfc-editor.org/rfc/rfc9293
  - IETF — RFC 768, «User Datagram Protocol» — https://www.rfc-editor.org/rfc/rfc768
  - IETF — RFC 1034, «Domain Names - Concepts and Facilities» — https://www.rfc-editor.org/rfc/rfc1034
  - IETF — RFC 1035, «Domain Names - Implementation and Specification» — https://www.rfc-editor.org/rfc/rfc1035
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Networking and Communication — https://csed.acm.org/networking-and-communication/
  - ArchWiki — «Network configuration» — https://wiki.archlinux.org/title/Network_configuration
  - Linux man-pages — ip(8) — https://man7.org/linux/man-pages/man8/ip.8.html
  - Linux man-pages — ss(8) — https://man7.org/linux/man-pages/man8/ss.8.html
  - Python Software Foundation — «socket — Low-level networking interface» — https://docs.python.org/es/3/library/socket.html
  - Python Software Foundation — «Socket Programming HOWTO» — https://docs.python.org/es/3/howto/sockets.html
limites:
  - Las prácticas se hacen solo con la interfaz local (loopback) dentro de una VM o contenedor aislado; no se escanean redes ni dispositivos ajenos.
  - No se profundiza en protocolos de enrutamiento interno, BGP, Wi-Fi, IPv6 avanzado ni en el diseño interno de DNS; se presentan ISP, conmutación, CDN, congestión y movilidad a nivel conceptual.
  - Las salidas de comandos de red varían según la máquina, la distribución y el entorno; se explican las columnas, no valores concretos.
  - No sustituye una certificación de redes ni enseña a administrar un cortafuegos de producción; es una base práctica para programar y diagnosticar servicios locales.
---

## Objetivo de aprendizaje

Al terminar podrás explicar qué añade cada capa de red, distinguir direcciones IP, puertos y nombres de dominio, comparar TCP con UDP, describir la resolución DNS y construir un cliente y un servidor TCP mínimos en loopback usando Python. También podrás usar `ip`, `ss`, `getent` y `curl` para diagnosticar un fallo de red por capas.

## Capas y encapsulación

Una aplicación no coloca sus bytes directamente en el cable ni en el aire. Los entrega a una pila de protocolos que los va envolviendo en capas:

```text
Aplicación      HTTP, DNS, SSH, SMTP...
Transporte      TCP o UDP (puertos)
Red             IP (direcciones)
Enlace          Ethernet, Wi-Fi, loopback (interfaces)
Física          cables, antenas, señales
```

Cuando un navegador pide una página, HTTP produce una petición de texto, TCP la divide en segmentos numerados, IP la empaqueta en paquetes con dirección origen y destino, y la capa de enlace los entrega al siguiente dispositivo. Al recibir, cada capa quita su encabezado y entrega el contenido a la capa superior. En un mismo equipo, la interfaz **loopback** (`lo`, con dirección `127.0.0.1` en IPv4 y `::1` en IPv6) hace este recorrido sin salir a la red física: es ideal para aprender y para servicios internos.

## Direcciones IP y puertos

Una dirección IPv4 se escribe como cuatro números de 0 a 255 separados por puntos y ocupa 32 bits, por ejemplo `192.0.2.10`. IPv6 usa 128 bits y se escribe en hexadecimal, por ejemplo `2001:db8::1`. Algunas direcciones tienen significado especial:

| Rango o dirección | Uso |
|---|---|
| `127.0.0.0/8` (`127.0.0.1`) | Loopback en IPv4 |
| `::1` | Loopback en IPv6 |
| `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` | Redes privadas IPv4 (RFC 1918) |
| `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` | Documentación y ejemplos (RFC 5737) |
| `0.0.0.0` | Al escuchar, significa «todas las interfaces locales»; nunca es una dirección de destino válida |

Un **puerto** es un número de 16 bits (0 a 65535) que distingue un proceso o servicio dentro de una dirección IP. Los puertos bien conocidos (0 a 1023) suelen requerir privilegios para escuchar en ellos; los puertos efímeros se asignan temporalmente a conexiones salientes. La combinación protocolo + IP + puerto se llama **socket** y el archivo `/etc/services` asocia nombres conocidos como `http` (80) o `ssh` (22) con números, aunque muchos servicios modernos usan otros puertos configurados aparte.

En una VM Linux puedes ver tus interfaces y rutas:

```sh
ip -brief addr
ip route
```

La salida varía: en una VM aparecerá `lo` y alguna interfaz como `eth0` o `ens3` con una dirección privada. `ip route` muestra la ruta por defecto (gateway) si hay conexión a una red. En una VM sin red externa seguirás teniendo `lo`, suficiente para las prácticas.

## DNS: de nombres a direcciones

Los humanos recordamos nombres; la red enruta direcciones. El **Sistema de Nombres de Dominio (DNS)** traduce nombres como `ejemplo.org` a direcciones IP. Un cliente pregunta a un resolutor configurado (normalmente en `/etc/resolv.conf` o gestionado por systemd-resolved) y este consulta servidores autoritativos si no tiene la respuesta en caché. Los registros habituales son:

- `A`: dirección IPv4 de un nombre.
- `AAAA`: dirección IPv6.
- `CNAME`: alias hacia otro nombre.
- `MX`, `TXT`, `NS`, `SRV`: correo, texto, servidores de nombres y servicios.

Antes de consultar DNS suele revisarse `/etc/hosts`, una tabla local de nombres. Prueba en tu VM:

```sh
getent hosts localhost
cat /etc/hosts
cat /etc/resolv.conf
```

`getent hosts` usa la misma configuración que las aplicaciones (NSS) y sirve para ver qué resolución obtendría un programa. Los dominios `.invalid` están reservados por la RFC 2606 para ejemplos que nunca deben resolverse; si un ejercicio pide `servicio.example.invalid`, no esperes una IP real.

## Internet como red de redes: ISP, conmutación y capas

Ninguna computadora está conectada directamente a todas las demás. Internet es una **red de redes** interconectadas por **proveedores de servicios de Internet (ISP)**, puntos de intercambio y **sistemas autónomos (AS)**: conjuntos de redes administradas por una misma organización con una política de enrutamiento común. Los AS se comunican con **BGP** (Border Gateway Protocol), que anuncia qué rutas alcanzan y permite decidir por cuál salir; un error de configuración de BGP puede dejar regiones enteras sin acceso. En el hogar, el módem/router traduce direcciones privadas a públicas (**NAT**), asigna IP por DHCP y reenvía el tráfico al ISP.

Dentro de una red, los dispositivos se conectan con **conmutadores** (switches) que reenvían tramas Ethernet según la dirección MAC, o mediante **Wi-Fi** en el mismo dominio de difusión; los **enrutadores** conectan redes distintas y deciden el siguiente salto según la IP. Las **CDN** (*Content Delivery Networks*) replican contenido en servidores cercanos al usuario y en puntos de presencia del ISP para reducir latencia y carga; explican por qué un video se ve fluido aunque el servidor origen esté en otro continente.

La **conmutación** puede ser de circuitos (reservar un camino, como la telefonía clásica), de paquetes (cada paquete viaja por donde conviene, como Internet) o de mensajes; Internet usa conmutación de paquetes porque tolera fallos y comparte enlaces, a cambio de posibles retrasos, pérdidas y reordenamiento. Las **colas** en routers y switches absorben ráfagas; si llegan más paquetes de los que salen, se llenan y descartan paquetes. La **congestión** se gestiona con algoritmos como TCP (que reduce su ventana al detectar pérdidas o retrasos), **AQM** (gestión activa de colas, como CoDel) y **ECN** (marcar congestión en vez de descartar). Las capas (aplicación, transporte, red, enlace) separan responsabilidades: cada nivel ofrece un servicio al de arriba sin exponer sus detalles internos, y encapsula los datos del nivel superior con su propia cabecera.

Los elementos físicos de una red —tarjetas de interfaz, cables, puntos de acceso, módems, switches, routers, firewalls, balanceadores y servidores— tienen costos, capacidades y puntos de fallo distintos. Diseñar una red implica decidir redundancia, segmentación, direccionamiento, calidad de servicio y monitoreo; en una red doméstica basta con poco, en un centro escolar o empresa pequeña ya conviene separar redes y documentar direcciones. Las prácticas de esta ficha usan solo `127.0.0.1` (loopback) para no depender de la red ni escanear equipos ajenos.

## TCP y UDP

Los dos protocolos de transporte más usados tienen objetivos distintos:

| Aspecto | TCP | UDP |
|---|---|---|
| Conexión | Orientado a conexión; handshake de tres pasos | Sin conexión |
| Entrega | Confiable y ordenada (flujo de bytes) | Datagramas sin garantía de orden ni entrega |
| Uso típico | Web (HTTP/1.1, HTTP/2), SSH, correo, bases de datos | DNS, VoIP, juegos, telemetría, streaming en tiempo real |
| Encabezado mínimo | 20 bytes | 8 bytes |
| Fronteras de mensaje | No las conserva: es un flujo continuo | Un datagrama por envío |

TCP establece una conexión con `SYN`, `SYN-ACK` y `ACK`, numera los bytes para reordenar y retransmitir lo que falte, y regula el ritmo con control de flujo y congestión. Al cerrar, pasa por estados como `FIN-WAIT`, `TIME-WAIT` y `CLOSED`. Por eso una aplicación sobre TCP debe definir su propio **protocolo de mensajes** (por ejemplo líneas terminadas en salto de línea o un encabezado con longitud); no puede asumir que cada `recv` devuelve exactamente lo que envió el otro extremo.

UDP no establece conexión ni reintenta: envía un datagrama y se olvida. Eso lo hace ligero y útil cuando la aplicación tolera pérdidas o implementa su propia lógica (DNS usa UDP normalmente y reintenta si no hay respuesta).

## Un socket TCP en loopback

Un **socket** es el punto de comunicación que un proceso usa para enviar y recibir datos. En Python se crea con `socket.socket(familia, tipo)`. El siguiente programa crea un servidor y un cliente en la misma máquina usando un puerto libre asignado por el sistema:

```python
import socket
import threading


def atender(servidor):
    conexion, _ = servidor.accept()
    with conexion:
        datos = conexion.recv(1024)
        conexion.sendall(datos.upper())


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind(("127.0.0.1", 0))
    servidor.listen(1)
    puerto = servidor.getsockname()[1]
    hilo = threading.Thread(target=atender, args=(servidor,))
    hilo.start()
    with socket.create_connection(("127.0.0.1", puerto)) as cliente:
        cliente.sendall(b"hola red\n")
        print(cliente.recv(1024).decode().strip())
    hilo.join()
```

Al ejecutarlo, la salida es:

```text
HOLA RED
```

Puntos clave:

- `bind(("127.0.0.1", 0))` escucha solo en loopback y pide al sistema un puerto libre; `getsockname()` lo devuelve.
- `listen(1)` marca el socket como pasivo, listo para aceptar conexiones. `accept()` espera a que un cliente se conecte y devuelve otro socket para esa conexión.
- `create_connection()` crea un socket cliente y realiza el handshake TCP contra el servidor.
- `recv(1024)` devuelve los bytes disponibles, no necesariamente todo el mensaje; `sendall()` insiste hasta enviar todo.
- Si usaras `connect()`/`accept()` en el mismo hilo sin separar al servidor, el programa se bloquearía esperando; por eso hay un hilo para atender.

En una aplicación real querrás escuchar en `127.0.0.1` si el servicio es solo local, y en una dirección concreta o `0.0.0.0` solo si necesitas que otros equipos se conecten. Exponer sin querer un servicio de desarrollo en todas las interfaces es un riesgo: cualquiera en la red local podría acceder. Eso se relaciona con [Seguridad en sistemas](seguridad-en-sistemas.html).

## Diagnóstico por capas

Cuando algo «no tiene red», conviene revisar de abajo hacia arriba en lugar de adivinar:

| Capa o síntoma | Comando útil | Qué mirar |
|---|---|---|
| Interfaz | `ip -brief addr` | ¿Existe `lo`? ¿La interfaz tiene IP y estado `UP`? |
| Ruta | `ip route` | ¿Hay ruta por defecto o a la red destino? |
| DNS | `getent hosts nombre` | ¿El nombre resuelve? ¿Es un nombre inventado `.invalid`? |
| Puertos locales | `ss -ltn` | ¿El servidor está escuchando en el puerto esperado y en la IP correcta? |
| Conexiones | `ss -tan` | ¿Hay conexiones `ESTABLISHED`, `LISTEN` o `TIME-WAIT`? |
| Aplicación | `curl -v http://127.0.0.1:8765/` | ¿Qué código HTTP, encabezados o error devuelve? |

`ss` muestra sockets; `-l` lista los que escuchan, `-t` los de TCP, `-n` evita traducir nombres y `-p` puede mostrar el proceso si tienes permisos. `curl` puede usar HTTP o HTTPS según la URL; en la práctica solo usarás `http://127.0.0.1:...` para no salir a internet. Observa que un `ping` exitoso no garantiza que un servicio esté disponible, y que un `ping` bloqueado no implica que la máquina esté caída: depende de qué protocolos permita la red.

## Más allá de la red local: P2P, nube, edge y movilidad

- **P2P (*peer-to-peer*):** los nodos actúan a la vez como clientes y servidores; se usan para distribución de archivos, blockchain y mensajería. Evitan un servidor central, pero exigen descubrimiento de pares, tolerancia a nodos que entran y salen, y confianza distribuida.
- **Nube y centros de datos:** los servicios corren en granjas de servidores con **balanceadores de carga** y escalado; desde la red del usuario se accede por HTTPS a un nombre DNS que resuelve a la CDN o al balanceador, no a una sola máquina. [Computación distribuida y nube](computacion-distribuida-y-nube.html) desarrolla modelos de servicio, contenedores y fallos parciales.
- **Edge y niebla (*fog*):** procesar cerca del usuario (en la estación base, el gateway del edificio o el propio dispositivo) reduce latencia y tráfico de subida; es útil en video, vehículos, fábricas y sensores, pero multiplica nodos que administrar y asegurar.
- **Diversidad de demandas:** no todo el tráfico necesita lo mismo. El video en streaming tolera algo de pérdida y prefiere ancho de banda estable; una videollamada prefiere baja latencia; un archivo grande prefiere velocidad; un juego en línea necesita latencia mínima y pocos tirones. Los operadores usan **QoS** y priorización para atenderlos, con el debate sobre neutralidad de la red.
- **Movilidad:** cambiar de red Wi-Fi a datos móviles cambia la IP y puede cortar conexiones TCP; por eso hay mecanismos de handover en redes móviles y protocolos que amortiguan la interrupción. Las redes móviles 4G/5G agregan estaciones base, núcleo de paquetes y gestión de movilidad.
- **Seguridad de red:** firewalls filtran tráfico, VPN cifra el túnel, TLS protege la capa de transporte y los IDS/IPS detectan patrones anómalos. La seguridad extremo a extremo no se logra solo en la red: también cuenta el sistema operativo y la aplicación. [Seguridad en sistemas](seguridad-en-sistemas.html) y [Criptografía moderna y criptoanálisis](criptografia-moderna-y-criptoanalisis.html) amplían estos mecanismos.

## Errores frecuentes

- **Confundir nombre con dirección.** Un dominio no es una IP fija; puede resolver a varias direcciones y cambiar con el tiempo.
- **Confundir puerto con protocolo.** El puerto 53 suele usarse para DNS, pero la combinación de IP, puerto y protocolo es la que identifica al socket; no hay garantía de que un servicio use solo su puerto «oficial».
- **Pensar que `localhost` es accesible desde otra máquina.** `localhost` y `127.0.0.1` apuntan a la propia máquina; si quieres acceso desde otra, el servicio debe escuchar en una interfaz accesible y permitirlo explícitamente.
- **Escuchar en `0.0.0.0` sin querer.** Un servidor de práctica puede quedar expuesto a toda la red local. Usa `127.0.0.1` salvo necesidad concreta y documentada.
- **Asumir que UDP entrega todo.** UDP no garantiza entrega ni orden; la aplicación debe tolerarlo o implementar su propia fiabilidad.
- **Tratar TCP como mensajes.** `recv()` puede devolver fragmentos o varios mensajes juntos; define delimitadores o longitudes.
- **Ignorar que DNS puede fallar o cachear.** Un nombre nuevo puede tardar en propagarse; un error de DNS no se arregla cambiando el código HTTP.
- **Usar `ifconfig` como única herramienta.** En sistemas modernos `ip` y `ss` son las herramientas recomendadas; `ifconfig` puede no estar instalado.

## Cómo comprobar lo aprendido

1. Ejecuta el ejemplo de socket TCP en tu VM. Debe imprimir `HOLA RED`. Cambia el mensaje por `hola datherx` y comprueba que se devuelve en mayúsculas.
2. Ejecuta `ip -brief addr` e identifica `lo` y su dirección. ¿Qué rango de direcciones pertenece a loopback? Respuesta esperada: `127.0.0.0/8` en IPv4 y `::1` en IPv6.
3. ¿Qué comando usarías para saber si un servicio Python escucha en `127.0.0.1:8765`? Respuesta esperada: `ss -ltnp` (o `ss -ltn` si no necesitas el proceso) y buscar esa dirección y puerto.
4. Explica por qué `127.0.0.1` y `0.0.0.0` no significan lo mismo al llamar a `bind`. Respuesta esperada: el primero limita a loopback; el segundo escucha en todas las interfaces locales.
5. ¿Por qué HTTP sobre TCP necesita indicar dónde termina cada mensaje y UDP no? Respuesta esperada: TCP es un flujo de bytes sin fronteras; UDP entrega datagramas individuales, aunque sin garantía de entrega.
6. En una VM sin conexión a internet, ¿puedes practicar red? Respuesta esperada: sí, con la interfaz `lo` y servicios locales en `127.0.0.1`; no podrás resolver dominios externos ni salir a otras redes.

Sigue con [Práctica — red local](practica-red-local.html) para ejecutar un servidor, conectarte por TCP y observar los puertos. Después, [HTTP y web estática](http-y-web-estatica.html) usa esta base para entender las peticiones web.

## Preguntas para seguir explorando

- ¿Qué diferencia hay entre una dirección IP privada y una pública, y qué papel tiene la traducción de direcciones (NAT) en una red doméstica?
- ¿Por qué un servidor puede atender varios clientes con hilos o con un bucle de eventos? Relaciónalo con [Concurrencia y paralelismo](concurrencia-y-paralelismo.html).
- ¿Qué ocurre exactamente durante el handshake de tres pasos de TCP y qué se guarda en cada extremo?
- ¿Cómo puede un atacante en la misma red local aprovechar un servicio que escucha en `0.0.0.0`?
