---
titulo: "Sistemas móviles, embebidos y robótica: sensores, actuadores, tiempo real y recursos"
slug: sistemas-moviles-embebidos-y-robotica
tipo: disciplina
disciplina: Informática
tema: Plataformas móviles, embebidos, robótica y juegos; sensores y actuadores, restricciones de energía, tiempo real y APIs
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-30
resumen: Qué tienen en común los teléfonos, los microcontroladores, los robots y las consolas portátiles, por qué las restricciones de energía, memoria y tiempo real cambian el diseño del software, cómo se leen sensores y se controlan actuadores, y qué particularidades tienen las APIs de cada plataforma.
prerrequisitos:
  - Haber leído Sistemas operativos: procesos, Programación paralela y Redes TCP/IP
  - Conocer representación de datos y circuitos secuenciales básicos
fundamentos:
  - En móviles, embebidos y robótica el software interactúa con el mundo físico y debe responder a tiempo
  - Los sensores convierten magnitudes físicas en datos y los actuadores al revés; se comunican por buses como GPIO, I2C, SPI, UART y ADC
  - Las restricciones de batería, memoria, cómputo y conectividad obligan a diseños eficientes y tolerantes a fallos
  - Los sistemas de tiempo real se juzgan por cumplir plazos deterministas, no solo por su promedio de velocidad
  - Cada plataforma tiene APIs, ciclos de vida, permisos y modelos de actualización propios que condicionan la aplicación
relaciones:
  - prerrequisito:sistemas-operativos-procesos
  - prerrequisito:programacion-paralela
  - prerrequisito:redes-tcp-ip
  - prerrequisito:representacion-de-datos
  - relacionado_con:circuitos-secuenciales-y-diseno-digital
  - relacionado_con:diseno-y-evaluacion-de-interaccion
  - relacionado_con:computacion-distribuida-y-nube
  - relacionado_con:criptografia-moderna-y-criptoanalisis
  - relacionado_con:proyecto-integrador-informatica
  - relacionado_con:graficos-e-interaccion
  - relacionado_con:entrada-salida-y-buses
  - parte_de:informatica-mapa
fuentes:
  - Android Developers — «Application fundamentals» — https://developer.android.com/guide/components/fundamentals
  - Apple Developer — «Human Interface Guidelines» — https://developer.apple.com/design/human-interface-guidelines/
  - Arduino — «Arduino Documentation» — https://docs.arduino.cc/
  - Raspberry Pi — «Product Information Portal (documentación y datasheets)» — https://pip.raspberrypi.com/
  - ROS 2 — «ROS 2 Documentation» — https://docs.ros.org/en/jazzy/index.html
  - FreeRTOS — «FreeRTOS» — https://www.freertos.org/
  - Zephyr Project — «Zephyr Project» — https://www.zephyrproject.org/
  - MDN — «Progressive web apps» — https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps
limites:
  - Es una introducción panorámica; no enseña a programar una app móvil completa ni a configurar un robot real paso a paso.
  - No cubre diseño de hardware, electrónica analógica, control avanzado (LQR/MPC) ni robótica industrial.
  - Las APIs y versiones de plataformas cambian con frecuencia; se explican conceptos y se remite a la documentación oficial.
  - No sustituye prácticas con hardware; los ejemplos de GPIO son esquemáticos y deben probarse con supervisión y equipo adecuado.
---

## Un mismo problema, muchas plataformas especializadas

[HTTP y web estática](http-y-web-estatica.html) y [Gráficos e interacción](graficos-e-interaccion.html) mostraron plataformas generales. Existen **plataformas especializadas** donde el software no solo muestra información, sino que controla dispositivos físicos y depende de recursos limitados:

- **Móviles:** teléfonos y tabletas con pantalla táctil, batería, sensores, conectividad intermitente, permisos y tiendas de aplicaciones.
- **Embebidos:** sistemas dedicados dentro de un electrodoméstico, un coche, un dron o un sensor de campo. Van desde un microcontrolador de unos kilobytes de RAM hasta una Raspberry Pi con Linux.
- **Robótica:** robots que perciben, deciden y actúan en el mundo físico, a menudo con requisitos de tiempo real y seguridad.
- **Juegos y realidad aumentada:** motores gráficos y de física que deben sostener una tasa de cuadros estable y responder al usuario con baja latencia.

El común denominador es que **el software toca el mundo físico**. Un error en una página web puede molestar; un error en un freno ABS o un marcapasos puede matar. Esa diferencia exige otra disciplina de pruebas, documentación y gestión de fallos.

## Sensores, actuadores y buses

Un **sensor** convierte una magnitud física (temperatura, luz, distancia, aceleración, presión, humedad) en una señal eléctrica que un convertidor analogico-digital (ADC) o un chip digital entrega al procesador. Un **actuador** hace lo contrario: un motor, un relé, un LED, un servo o un altavoz convierte una orden del procesador en movimiento o energía.

Los dispositivos se conectan por buses e interfaces con distintos compromisos:

| Interfaz | Tipo | Uso típico | Cuidado |
|---|---|---|---|
| GPIO | Pin digital | Leer botón, encender LED | Sin protección de corriente puede dañar el pin |
| PWM | Modulación por ancho de pulso | Regular brillo, velocidad de motor | Frecuencia y resolución limitadas |
| ADC | Analógico a digital | Leer potenciómetro, sensor analógico | Resolución y referencia de voltaje |
| I2C | Bus de dos hilos | Sensores de temperatura, pantallas OLED | Comparte bus, direcciones fijas |
| SPI | Bus síncrono de alta velocidad | Pantallas, tarjetas SD, radio | Más pines |
| UART | Serie asíncrona | GPS, módulos Bluetooth, consola | Velocidad y niveles de voltaje |
| USB / Ethernet / Wi-Fi | Red | Cámara, conexión a nube | Consumo y complejidad |

Un ejemplo conceptual en Arduino (el boceto real depende de la placa y del pin):

```cpp
// Enciende un LED cuando un sensor analógico supera un umbral.
const int pinSensor = A0;   // entrada analógica
const int pinLed = 9;       // salida PWM
const int umbral = 500;

void setup() {
  pinMode(pinLed, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  int lectura = analogRead(pinSensor);  // 0..1023
  if (lectura > umbral) {
    digitalWrite(pinLed, HIGH);
  } else {
    digitalWrite(pinLed, LOW);
  }
  Serial.println(lectura);
  delay(50);
}
```

`delay(50)` bloquea el bucle: el procesador no hace nada durante 50 ms. En un sistema pequeño puede bastar; si también hay que atender un botón o un motor, el bloqueo se vuelve un problema. Ese es el punto de partida de los **sistemas operativos de tiempo real** y de los eventos.

## Energía, memoria y tiempo real

Un teléfono o un sensor a batería debe durar días o meses. Los consumos se reparten entre CPU, pantalla, radio y sensores; una radio encendida a menudo puede consumir más que el procesador. Técnicas habituales:

- **Dormir en lugar de girar en vacío:** usar modos de bajo consumo e interrupciones en vez de `while` esperando.
- **Agrupar operaciones:** despertar la radio, enviar varios datos juntos y apagar; reducir la frecuencia de muestreo; usar sensores de bajo consumo.
- **Consciencia térmica:** una app que calienta el teléfono provoca limitación de frecuencia y incomodidad; los juegos y la visión por computadora deben vigilar el perfil térmico.
- **Memoria escasa:** en microcontroladores no hay sistema operativo con memoria virtual ni `malloc` generoso; se usan búferes estáticos, se evitan fragmentaciones y se mide la pila.

**Tiempo real** no significa «muy rápido», sino **determinista**: existe un plazo máximo *deadline* que debe cumplirse siempre. Un sistema de tiempo real *hard* (freno de auto, marcapasos) no puede fallar ni una vez; uno *soft* (reproducción de audio, actualización de pantalla) tolera fallos ocasionales con degradación. Las técnicas incluyen:

- Planificación con prioridades y plazos (Rate Monotonic, Earliest Deadline First), frente a un planificador *best effort*.
- **Interrupciones** y manejadores cortos que despiertan tareas; el trabajo pesado se hace fuera de la interrupción.
- **RTOS** (FreeRTOS, Zephyr) con tareas, colas y semáforos; alternativa: bucle principal con máquina de estados no bloqueante.
- **Watchdog:** temporizador que reinicia el sistema si el programa se cuelga.
- **Modelado del peor caso:** medir y acotar el tiempo de ejecución de las rutas críticas, no solo el caso promedio.

Los lenguajes y prácticas de seguridad son clave para evitar asignación dinámica sin control, comprobar desbordamientos de búfer, usar tipos de ancho fijo y validar datos de sensores y comunicaciones.

## Móviles: apps, permisos y ciclo de vida

Una **app móvil** nativa (Kotlin/Java en Android, Swift en iOS) se ejecuta en un sistema operativo con **ciclo de vida** gobernado por el sistema: la app puede pasar a segundo plano, ser suspendida o cerrada por falta de memoria. El código debe guardar estado y restaurarlo, liberar recursos y no bloquear el hilo de interfaz. Los componentes frecuentes en Android son actividades, servicios, receptores y proveedores de contenido; en iOS equivalen a controladores de vista, tareas en segundo plano y extensiones.

Características propias de la plataforma:

- **Permisos en tiempo de ejecución:** cámara, ubicación, contactos, micrófono. El sistema pregunta al usuario y el desarrollador debe pedir solo lo necesario y explicar por qué (minimización de datos).
- **Restricciones de segundo plano:** notificaciones push, trabajos periódicos, ubicación en segundo plano y acceso a red tienen límites para proteger la batería.
- **Interfaz táctil:** áreas de toque de al menos 44×44 puntos, gestos, orientación, tamaños de pantalla y muescas; las guías de diseño (Material Design en Android, Human Interface Guidelines en Apple) recomiendan patrones y accesibilidad.
- **Tiendas de aplicaciones:** revisión, firma del paquete, actualizaciones, política de privacidad obligatoria, compras integradas y comisiones.
- **Alternativa web:** las **PWA** (*Progressive Web Apps*) usan HTML/CSS/JS, service workers para funcionar sin conexión, manifiesto e instalación en la pantalla de inicio. Tienen menos acceso a hardware y APIs nativas, pero un solo código y distribución directa.
- **Fragmentación:** versiones de sistema operativo, tamaños, chips y capas de fabricante obligan a probar en varios dispositivos o emuladores.

En móviles modernos, la **privacidad** y la seguridad de las actualizaciones son críticas: una app que pide ubicación y contactos sin justificación es sospechosa; los permisos amplios aumentan el daño de una vulnerabilidad.

## Embebidos: microcontroladores, RTOS y Linux

Un **microcontrolador** (MCU) integra CPU, memoria flash, RAM y periféricos en un solo chip; ejemplos populares son familias AVR (Arduino Uno), ARM Cortex-M (STM32, Raspberry Pi Pico) y ESP32 con Wi-Fi. Sin sistema operativo se programa un **superloop**:

```c
while (1) {
    leer_boton();
    actualizar_led();
    // nunca bloquearse aquí sin control
}
```

Cuando el sistema crece, se usa un **RTOS** o Linux embebido (Raspberry Pi, BeagleBone). El RTOS ofrece tareas con prioridades, colas de mensajes, semáforos y temporizadores; usa menos recursos que Linux y ofrece tiempos más predecibles. Linux embebido da acceso a pilas de red, sistemas de archivos y Python, a cambio de mayor consumo y un arranque más lento.

Particularidades de los embebidos:

- **Compilación cruzada:** el compilador corre en tu PC pero genera código para la arquitectura del dispositivo (ARM, RISC-V, AVR). Se usa un *toolchain* y un archivo de configuración de placa.
- **Firmware y actualizaciones:** el software se graba en flash; las actualizaciones OTA deben ser seguras (firma, recuperación si falla la instalación) y considerar el riesgo de «ladrillo» (dejar el dispositivo inutilizable).
- **Sin protecciones modernas:** muchos MCU no tienen MMU ni ASLR; un desbordamiento puede ser explotado directamente. Las buenas prácticas de [Memoria y punteros en C](memoria-y-punteros-en-c.html) y [Seguridad en sistemas](seguridad-en-sistemas.html) son imprescindibles.
- **Depuración limitada:** `printf` por UART, LEDs de estado, osciloscopio, emuladores JTAG/SWD y trazas; a veces el dispositivo está en campo y solo puedes actualizar el firmware.

## Robótica: percibir, planear, actuar

Un robot reúne sensores, actuadores, cómputo y energía. El ciclo clásico **percibir → planear → actuar** se ejecuta en bucle:

1. **Percepción:** leer sensores (encoders, IMU, cámara, LIDAR, ultrasónico), filtrar ruido y estimar el estado (posición, orientación, velocidad). La **fusión de sensores** combina mediciones complementarias; el filtro de Kalman es la técnica clásica.
2. **Planificación:** decidir una trayectoria o secuencia de acciones. En robots móviles se usan mapas y algoritmos como A* (vistos en [Agentes y búsqueda en IA](agentes-y-busqueda-en-ia.html)) o planificación de movimiento con obstáculos.
3. **Control:** enviar órdenes a los motores para seguir una trayectoria. El controlador **PID** (proporcional-integral-derivativo) ajusta la señal según el error actual, acumulado y la tasa de cambio; se usa para velocidad, posición y temperatura. Hay que sintonizarlo y considerar saturación y retardo.

**ROS 2** (Robot Operating System) es un conjunto de bibliotecas y convenciones para sistemas robóticos: los programas se organizan en **nodos** que publican y se suscriben a **temas** (mensajes asíncronos), ofrecen **servicios** (petición-respuesta) y **acciones** (tareas largas con retroalimentación y cancelación). Los nodos pueden estar en máquinas distintas; en simulación se usa Gazebo. Para robots reales se añaden consideraciones de seguridad funcional: paradas de emergencia, límites de velocidad, detección de fallos y comportamiento seguro al perder comunicación.

## Juegos y realidad aumentada: presupuesto de cuadro

Un juego interactivo debe dibujar al menos 30 o 60 cuadros por segundo y responder en menos de ~100 ms a la entrada. Ese **presupuesto de cuadro** (16.7 ms a 60 Hz) se reparte entre lógica, simulación física, animación, renderizado y sonido. Si una parte se pasa, hay tirones. Técnicas: agrupar dibujos (*batching*), usar atlas de texturas, limitar partículas, precargar recursos, usar *object pooling* para evitar reservar memoria en cada cuadro y mostrar siempre el fps en desarrollo. En móviles, además, el calor reduce la frecuencia del procesador; los juegos deben ofrecer calidad gráfica ajustable.

Los motores (Godot, Unity, Unreal) aportan escena, física, animación y exportación multiplataforma, pero el rendimiento sigue dependiendo de cómo se usan. La **realidad aumentada** añade seguimiento de cámara y superposición de objetos; requiere calibración, permisos de cámara y cuidado con la seguridad del usuario (no mostrar información que distraiga en movimiento).

## Cómo comprobar lo aprendido

1. ¿Por qué un sistema de tiempo real no es simplemente «un sistema rápido»? Respuesta esperada: porque importa cumplir los plazos en el peor caso; un sistema rápido en promedio pero que a veces se retrasa no es de tiempo real.
2. Clasifica: control de un marcapasos, reproducción de música en un reproductor, actualización de un reloj inteligente. Respuesta esperada: tiempo real duro; tiempo real blando; blando o no crítico.
3. Explica dos diferencias entre un microcontrolador con superloop y uno con RTOS. Respuesta esperada: el superloop es simple pero bloqueante y no tiene prioridades; el RTOS da tareas concurrentes, prioridades y temporización más predecible con más complejidad.
4. ¿Qué ventajas y desventajas tiene una PWA frente a una app nativa? Respuesta esperada: ventaja un código y distribución web sin tienda; desventaja menor acceso a hardware, rendimiento y notificaciones limitadas.
5. Un robot móvil se desvía de su ruta. Describe cómo usarías el ciclo percibir-planear-actuar y qué revisarías primero. Respuesta esperada: revisar percepción (sensores/estimación), luego planificación y control (PID, saturación); medir con datos.
6. Menciona tres técnicas para reducir el consumo de batería en una app móvil. Respuesta esperada: agrupar peticiones de red, reducir frecuencia de ubicación/sensores, evitar trabajo en segundo plano innecesario y usar trabajos diferidos.
7. ¿Por qué es peligroso usar `delay()` dentro de un bucle que también debe atender un botón? Respuesta esperada: porque bloquea el procesador; durante ese tiempo no se leen los eventos y se pierde la respuesta.

## Lo que esta ficha no resuelve

- No forma expertos en electrónica, diseño de PCB, control avanzado ni robótica industrial.
- No enseña un SDK móvil ni un RTOS concretos a fondo; los conceptos se ilustran y se enlaza la documentación oficial.
- No cubre seguridad funcional certificada (ISO 26262, IEC 61508) ni normativas médicas.
- No reemplaza la práctica con hardware real; los ejemplos de código son esquemáticos.

## Preguntas para seguir explorando

- ¿Por qué un sistema de tiempo real blando puede usar un planificador no determinista y uno duro no?
- ¿Cómo diseñarías la actualización remota segura de un sensor agrícola conectado a energía solar?
- ¿Qué sensores usarías para que un robot siga una línea y cómo filtrarías el ruido?
- ¿En qué se parecen los nodos de ROS 2 a los servicios de una arquitectura distribuida?
- ¿Qué implicaciones de privacidad tiene una app que pide acceso permanente a la ubicación?
