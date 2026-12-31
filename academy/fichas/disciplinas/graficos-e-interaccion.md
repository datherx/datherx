---
titulo: "Gráficos e interacción: raster, vector, canvas, animación y rendimiento"
slug: graficos-e-interaccion
tipo: disciplina
disciplina: Informática
tema: Gráficos 2D, SVG, canvas, animación con requestAnimationFrame, interacción y rendimiento
nivel: profundo
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo distinguir imágenes raster de vectores, elegir entre canvas, SVG y WebGL, animar con requestAnimationFrame y tiempo delta, capturar interacción con puntero y teclado, y mantener el rendimiento y la accesibilidad de una animación web.
prerrequisitos:
  - Haber leído Representación de datos y HTTP y web estática
  - Saber editar HTML, CSS y JavaScript básicos
fundamentos:
  - Raster almacena píxeles; vector almacena formas y se escala sin perder definición
  - Canvas dibuja píxeles con JavaScript; SVG conserva un DOM de elementos accesible y escalable
  - Una animación fluida usa requestAnimationFrame y tiempo delta, no setInterval
  - Las animaciones deben pausarse cuando la pestaña está oculta y respetar prefers-reduced-motion
  - La interacción no puede depender solo del ratón: teclado y foco también deben funcionar
  - El rendimiento se mide: menos operaciones por cuadro y menos repintado suelen ganar
relaciones:
  - parte_de:informatica-mapa
  - prerrequisito:representacion-de-datos
  - prerrequisito:http-y-web-estatica
  - relacionado_con:hci-y-accesibilidad
  - relacionado_con:proyecto-integrador-informatica
  - relacionado_con:diseno-y-evaluacion-de-interaccion
  - relacionado_con:privacidad-tecnologia-y-libertades-civiles
  - relacionado_con:rendimiento-y-evaluacion-de-sistemas

fuentes:
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Graphics and Interactive Techniques — https://csed.acm.org/graphics-and-interactive-techniques/
  - MDN Web Docs — «Canvas API» — https://developer.mozilla.org/es/docs/Web/API/Canvas_API
  - MDN Web Docs — «Canvas API tutorial» — https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial
  - MDN Web Docs — «CanvasRenderingContext2D» — https://developer.mozilla.org/es/docs/Web/API/CanvasRenderingContext2D
  - MDN Web Docs — «Window.requestAnimationFrame()» — https://developer.mozilla.org/es/docs/Web/API/Window/requestAnimationFrame
  - MDN Web Docs — «SVG» — https://developer.mozilla.org/es/docs/Web/SVG
  - MDN Web Docs — «SVG tutorial» — https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorial
  - W3C — «Scalable Vector Graphics (SVG) 2» — https://www.w3.org/TR/SVG2/
  - MDN Web Docs — «WebGL API» — https://developer.mozilla.org/es/docs/Web/API/WebGL_API
  - MDN Web Docs — «Pointer events» — https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events
  - MDN Web Docs — «KeyboardEvent» — https://developer.mozilla.org/es/docs/Web/API/KeyboardEvent
  - MDN Web Docs — «CSS colors» — https://developer.mozilla.org/es/docs/Web/CSS/CSS_colors
  - MDN Web Docs — «prefers-reduced-motion» — https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
limites:
  - La ficha es una introducción a gráficos 2D y animación web; la visión humana, los formatos de imagen y el muestreo se presentan conceptualmente, sin motores de videojuegos, gráficos 3D avanzados ni shaders.
  - Los ejemplos usan canvas y SVG en una página local con datos inventados; no se emplean bibliotecas externas ni recursos de terceros.
  - El rendimiento depende del dispositivo y del navegador; las recomendaciones son cualitativas y deben medirse con herramientas de desarrollo.
  - La accesibilidad de animaciones y controles se complementa con [HCI y accesibilidad](hci-y-accesibilidad.html); una animación vistosa no justifica contenido inaccesible.
---

## Objetivo de aprendizaje

Al terminar podrás explicar las diferencias entre raster y vector, elegir entre canvas, SVG y WebGL según el caso, animar un canvas con `requestAnimationFrame` usando tiempo delta, capturar eventos de puntero y teclado, y aplicar pausas, respeto por `prefers-reduced-motion` y límites de rendimiento en una página web.

## Raster, vector y color

Una imagen **raster** (o mapa de bits) es una rejilla de píxeles: cada píxel guarda un color. Una fotografía es raster. Su ventaja es que representa gran detalle y color; su desventaja es que al ampliarla se ven los píxeles y ocupa más espacio en pantallas de alta densidad. Formatos típicos: PNG (lossless, con transparencia), JPEG (con pérdida, bueno para fotos), WebP o AVIF (modernos, con variantes con y sin pérdida).

Una imagen **vector** describe formas geométricas (trazos, curvas, rellenos) con coordenadas y atributos. Un logotipo, un icono o un diagrama son buenos candidatos. Se escala sin perder definición y suele ocupar menos en gráficos simples; en cambio, no sirve para fotografías complejas. En la web, el formato vectorial estándar es **SVG**.

El **color** en pantalla suele expresarse en RGB (rojo, verde, azul) con canales de 0 a 255, o en HSL (tono, saturación, luminosidad). En CSS puedes usar `#c9a227`, `rgb(201 162 39)`, `hsl(46 73% 47%)` o `oklch(...)`. Al elegir colores para una interfaz, recuerda [HCI y accesibilidad](hci-y-accesibilidad.html): el contraste y no depender solo del color son requisitos, no adornos. Para animaciones con transparencia, recuerda que componer muchas capas translúcidas cuesta más que dibujar colores opacos.

## Visión humana, dispositivos y formatos de imagen

La gráfica por computadora empieza por saber cómo percibimos. El ojo humano tiene tres tipos de conos sensibles a longitudes de onda largas, medias y cortas; de ahí nacen los modelos **RGB** (luces aditivas, pantallas) y **CMY/K** (tintas sustractivas, impresión). La percepción del brillo es no lineal: por eso las imágenes se guardan con **corrección gamma** y los espacios perceptuales como CIELAB buscan que distancias numéricas correspondan a diferencias percibidas. El **contraste** entre texto y fondo y la **paleta** segura no son capricho estético: afectan lectura y accesibilidad (ver [HCI y accesibilidad](hci-y-accesibilidad.html)).

### Dispositivos de salida

- **Pantallas:** LCD, OLED y e-ink difieren en contraste, consumo, ángulo de visión y tiempo de respuesta. La resolución se mide en píxeles (o *ppi* en impresión); la tasa de refresco en hercios; el espacio de color puede ser sRGB, Display P3 o HDR de mayor rango dinámico. El sistema operativo aplica escalado (por ejemplo, 1×, 1.5×, 2×) para que los elementos se vean del mismo tamaño físico.
- **Impresoras:** usan tintas sustractivas CMYK, con gama más estrecha que la pantalla; por eso un color vivo en pantalla puede imprimirse apagado. Resolución en puntos por pulgada (*dpi*), tramado (*halftoning*) para simular tonos con puntos y perfiles ICC para gestionar color.
- **Realidad virtual y aumentada:** dos pantallas o proyecciones por ojo, seguimiento de cabeza y manos, y requisitos estrictos de latencia (< 20 ms) y tasa de refresco (72–120 Hz) para evitar mareo. La percepción de profundidad usa estéreo, paralaje de movimiento, oclusión y sombras.

### Muestreo, cuantización y compresión

Una imagen digital discreta se obtiene **muestreando** una escena continua en una rejilla y **cuantizando** el color a un número finito de niveles. El **aliasing** aparece cuando la rejilla es demasiado gruesa para el detalle (bordes escalonados, patrones que se ven como ruido); se reduce con **supersampling** (tomar varias muestras por píxel y promediar), filtros o *mipmaps* en texturas 3D.

Los **formatos** equilibran calidad, tamaño, transparencia y soporte:

| Formato | Tipo | Transparencia | Uso típico |
|---|---|---|---|
| PNG | Sin pérdida, compresión deflate | Sí (canal alfa) | Logotipos, capturas, gráficos con texto |
| JPEG | Con pérdida (DCT), sin alfa | No | Fotografías; evita bordes duros y texto |
| WebP | Con y sin pérdida, alfa | Sí | Web moderno: buena relación peso/calidad |
| AVIF / HEIF | Con pérdida, códecs modernos (AV1/HEVC) | Sí | Web y móvil; mejor compresión, decodificación más costosa |
| SVG | Vectorial (XML) | Sí | Iconos, diagramas; escala sin pixeles |
| GIF | Paleta 256 colores, animación | Transparencia binaria | Stickers y animaciones simples; peso ineficiente |

Elegir formato es un compromiso: un logotipo como JPEG se ve borroso; una fotografía como PNG pesa demasiado. Los formatos con pérdida descartan información que el ojo nota poco (frecuencias altas), pero recomprimir muchas veces degrada. Guardar originales y generar versiones optimizadas para la web es la práctica habitual.

### Usos y riesgos

Las imágenes y visualizaciones permiten comunicar datos, diagnosticar (imagen médica), diseñar, entrenar modelos y entretener. También plantean riesgos: **manipulación** y *deepfakes* que erosionan la confianza; **privacidad** (fotos con metadatos EXIF de ubicación, capturas que revelan datos, reconocimiento facial); **sesgo** en visión por computadora; **derechos de autor** de imágenes usadas para entrenar o ilustrar; y **accesibilidad** cuando la información solo existe en una imagen sin texto alternativo. La visualización responsable incluye etiquetas claras, escalas honestas, alternativa textual y consentimiento para imágenes de personas.

## Canvas, SVG y WebGL: cuándo usar cada uno

| Tecnología | Qué es | Ventajas | Límites | Buen caso de uso |
|---|---|---|---|---|
| **Canvas 2D** | Superficie de píxeles que se dibuja con JavaScript | Control directo por cuadro, buen rendimiento con muchos elementos dibujados | No tiene DOM por elemento; no es accesible por sí solo; sin eventos por forma | Juegos 2D, simulaciones, gráficas animadas, partículas |
| **SVG** | Documento XML con formas vectoriales en el DOM | Escala sin perder calidad; cada forma es un nodo accesible y con eventos; se puede estilizar con CSS | Muchos nodos animados pueden degradar el rendimiento; no ideal para miles de partículas | Iconos, logotipos, diagramas, mapas interactivos, animaciones sencillas |
| **WebGL** | API de render 3D acelerado por GPU sobre canvas | Gran volumen de geometría y efectos en 3D | Curva de aprendizaje alta, más código, shaders, manejo explícito de contexto y pérdida de contexto | Videojuegos 3D, visualizaciones densas, shaders |

La decisión práctica:

- Si necesitas una imagen que sea parte de la estructura y deba leerse con tecnologías de apoyo, **SVG** o HTML/CSS suelen ser la primera opción.
- Si necesitas dibujar cientos o miles de elementos por cuadro, **canvas** es más adecuado.
- Si necesitas 3D o shaders y el rendimiento importa, **WebGL**; para un proyecto introductorio, probablemente no lo necesites.

Un canvas es un elemento HTML con dos tamaños que suelen confundirse: el **tamaño del búfer** (`width` y `height` como atributos, en píxeles reales) y el **tamaño mostrado** (CSS, en píxeles de layout). Si son distintos, el navegador escala la imagen. Para pantallas de alta densidad (`devicePixelRatio` mayor que 1) se puede multiplicar el tamaño interno y escalar el contexto; si no se hace, el dibujo se ve ligeramente borroso.

## Animación con requestAnimationFrame

La forma correcta de animar en la web es `requestAnimationFrame(callback)`: el navegador llama a tu función antes del siguiente repintado, típicamente 60 veces por segundo (o la tasa de la pantalla). Ventajas sobre `setInterval`:

- Se sincroniza con el refresco de pantalla y evita saltos.
- Se pausa sola cuando la pestaña está oculta en muchos navegadores (aunque conviene ser explícito).
- El callback recibe una marca de tiempo de alta resolución para calcular el **tiempo delta** (`dt`), de modo que la velocidad no dependa de los cuadros por segundo.

Regla de oro: **no muevas las cosas una cantidad fija por cuadro**. Si mueves 2 píxeles por cuadro, a 144 Hz irá más rápido que a 60 Hz. Mueve `velocidad * dt` (con `dt` en segundos o normalizado a 60 fps). Limita `dt` a un máximo (por ejemplo 50 ms) para que, al volver de una pestaña oculta, los objetos no salten de golpe.

### Cuándo detener el bucle

Un bucle `requestAnimationFrame` que sigue corriendo sin dibujar nada consume CPU y batería. Páusalo cuando:

- La animación está en pausa por una acción de la persona.
- La pestaña está oculta (`document.hidden` viaja con el evento `visibilitychange`).
- El canvas no está visible en la pantalla (puedes usar `IntersectionObserver`).
- El sistema pidió reducir movimiento (`prefers-reduced-motion: reduce`).

Al reanudar, reinicia el cálculo de delta para no arrastrar un salto enorme. Y si la persona pausó la animación, el botón debe comunicar el estado con texto y `aria-pressed` o un texto claro («Pausar» / «Reanudar»).

## Ejemplo trabajado: partículas en canvas con pausa accesible

Crea una carpeta temporal con tres archivos: `index.html`, `estilos.css` y `animacion.js`.

`index.html`:

```html
<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Partículas con pausa accesible</title>
  <link rel="stylesheet" href="estilos.css">
</head>
<body>
  <main>
    <h1>Animación de partículas</h1>
    <p>El canvas es decorativo; la información importante está en este texto.</p>
    <canvas id="lienzo" width="640" height="360" aria-hidden="true"></canvas>
    <p><button id="pausar" type="button" aria-pressed="false">Pausar animación</button></p>
  </main>
  <script src="animacion.js"></script>
</body>
</html>
```

`estilos.css`:

```css
:root { color-scheme: dark; }
body { margin: 0; font-family: system-ui, sans-serif; background: #0b0b0c; color: #f2f0eb; }
main { max-width: 42rem; margin: 0 auto; padding: 1rem; }
canvas { display: block; width: 100%; height: auto; background: #15151a; border: 1px solid #2a2a33; }
button { min-height: 44px; padding: 0.5rem 1rem; font: inherit; background: #c9a227; color: #0b0b0c; border: 0; border-radius: 0.5rem; cursor: pointer; }
button:focus-visible { outline: 3px solid #e0bc48; outline-offset: 3px; }
@media (prefers-reduced-motion: reduce) {
  #pausar { display: none; }
}
```

`animacion.js`:

```js
const canvas = document.getElementById("lienzo");
const ctx = canvas.getContext("2d");
const boton = document.getElementById("pausar");
const reducir = window.matchMedia("(prefers-reduced-motion: reduce)");

const puntos = Array.from({ length: 60 }, (_, i) => ({
  x: (i * 97) % canvas.width,
  y: (i * 53) % canvas.height,
  vx: ((i % 5) - 2) * 0.4,
  vy: (((i * 3) % 5) - 2) * 0.3,
}));

let animando = true;
let raf = null;
let ultimo = 0;

function dibujar() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  ctx.fillStyle = "#c9a227";
  for (const p of puntos) {
    ctx.beginPath();
    ctx.arc(p.x, p.y, 3, 0, Math.PI * 2);
    ctx.fill();
  }
}

function actualizar(dt) {
  const factor = dt / 16.67;
  for (const p of puntos) {
    p.x = (p.x + p.vx * factor + canvas.width) % canvas.width;
    p.y = (p.y + p.vy * factor + canvas.height) % canvas.height;
  }
}

function bucle(ts) {
  if (!ultimo) ultimo = ts;
  const dt = Math.min(ts - ultimo, 50);
  ultimo = ts;
  actualizar(dt);
  dibujar();
  raf = requestAnimationFrame(bucle);
}

function activo() {
  return animando && !document.hidden && !reducir.matches;
}

function sincronizar() {
  if (activo()) {
    if (raf === null) {
      ultimo = 0;
      raf = requestAnimationFrame(bucle);
    }
  } else {
    if (raf !== null) {
      cancelAnimationFrame(raf);
      raf = null;
    }
    dibujar();
  }
  boton.hidden = reducir.matches;
  boton.textContent = animando ? "Pausar animación" : "Reanudar animación";
  boton.setAttribute("aria-pressed", String(!animando));
}

boton.addEventListener("click", () => {
  animando = !animando;
  sincronizar();
});
document.addEventListener("visibilitychange", sincronizar);
reducir.addEventListener("change", sincronizar);

sincronizar();
```

Para comprobar que el ejemplo no tiene errores de sintaxis:

```sh
node --check animacion.js && echo "JS OK"
tidy -qe index.html && echo "HTML OK"
```

`node --check` valida la sintaxis de JavaScript sin ejecutarlo; `tidy` marca errores de marcado (puede emitir avisos por atributos ARIA, pero no debería mostrar líneas `Error:`). Abre `index.html` en el navegador: las partículas se mueven, el botón pausa y reanuda, y si cierras la pestaña o la ocultas, el bucle se detiene. Si activas «reducir movimiento» en tu sistema o en las herramientas del navegador, el canvas muestra un fotograma fijo y el botón desaparece.

Observa las decisiones del código:

- **Tamaño fijo del búfer** (640 × 360) y ancho fluido por CSS: el ejemplo no desborda en pantallas estrechas.
- **Delta limitado** a 50 ms: al volver de una pestaña oculta no hay saltos.
- **Un solo `requestAnimationFrame` activo** como máximo (`raf === null` antes de pedir otro).
- **El botón usa `aria-pressed`** y cambia su texto; además es un `<button>` real, alcanzable con teclado.
- **`aria-hidden="true"` en el canvas** porque es decorativo y la información está en el texto. Si el canvas mostrara datos que importan, habría que ofrecer una alternativa textual o una tabla equivalente, no ocultarlo.
- **`prefers-reduced-motion`** se consulta con `matchMedia` y se escucha por si la preferencia cambia mientras la página está abierta.

## SVG e interacción

Un SVG en línea puede ser accesible y escalable:

```html
<svg viewBox="0 0 120 60" width="240" height="120" role="img" aria-labelledby="titulo-svg">
  <title id="titulo-svg">Tanque de agua lleno a la mitad</title>
  <rect x="2" y="2" width="116" height="56" rx="8" fill="none" stroke="#f2f0eb" stroke-width="3"/>
  <rect x="8" y="30" width="104" height="24" rx="4" fill="#c9a227"/>
</svg>
```

- `viewBox` define el sistema de coordenadas; el dibujo se escala al tamaño que le des con CSS o atributos.
- `role="img"` con `<title>` da un nombre accesible; si el SVG es solo decorativo, usa `aria-hidden="true"` y `focusable="false"`.
- Las animaciones CSS dentro de SVG deben respetar `@media (prefers-reduced-motion: reduce)` y no ser imprescindibles para entender.

### Interacción

Para recibir clics y arrastres en canvas o en cualquier elemento, usa **Pointer Events** (`pointerdown`, `pointermove`, `pointerup`, `pointercancel`), que unifican ratón, táctil y lápiz. Para dibujar en el canvas a partir de coordenadas del cliente, convierte con `getBoundingClientRect()` y la escala entre el tamaño CSS y el tamaño del búfer:

```js
canvas.addEventListener("pointerdown", (evento) => {
  const rect = canvas.getBoundingClientRect();
  const x = (evento.clientX - rect.left) * (canvas.width / rect.width);
  const y = (evento.clientY - rect.top) * (canvas.height / rect.height);
  console.log("clic en", Math.round(x), Math.round(y));
});
```

No dependas solo del ratón: si la interacción es esencial, ofrece controles con teclado (botones, campos, enlaces) y asegúrate de que el foco sea visible. Para atajos de teclado, escucha `keydown` en un elemento enfocable y no secuestres teclas del navegador (como `Tab` o el lector de pantalla) sin una buena razón. En gráficos con muchos elementos, separa la lógica de datos del dibujo y guarda solo lo necesario en cada cuadro.

## Rendimiento: medir antes de optimizar

El rendimiento importa especialmente en móviles y equipos modestos. Ideas prácticas:

- **Menos trabajo por cuadro:** dibuja solo lo que cambió o reduce el número de elementos; 60 partículas se dibujan sin esfuerzo, 60 000 no.
- **Reutiliza objetos y evita asignar memoria** dentro del bucle (no crees arrays o funciones nuevas en cada cuadro si puedes evitarlo).
- **Cuidado con las sombras, filtros y transparencias:** son operaciones caras en canvas 2D; úsalas con moderación.
- **Capas:** un canvas para el fondo estático y otro para la animación evita redibujar lo que no cambia.
- **`devicePixelRatio` con tope:** multiplicar por 3 la resolución de un canvas grande cuadruplica los píxeles a procesar; limita a 2 si no necesitas más.
- **Pausa fuera de pantalla:** `IntersectionObserver` para detener animaciones que no se ven; `visibilitychange` para pestañas ocultas.
- **Mide:** usa las herramientas de desarrollo del navegador (rendimiento, FPS, tiempo por cuadro); no optimices a ciegas. Un bucle que consume 2 ms por cuadro está bien; uno que consume 30 ms hace que la página se sienta lenta.
- **Respeta la batería y el movimiento:** pausar y reducir animaciones no es solo accesibilidad; también ahorra energía.

Nada de esto justifica sacrificar claridad. Primero escribe un código comprensible y correcto; después mide dónde está el cuello de botella y optimiza lo que de verdad lo necesita.

## Errores frecuentes

- **Mover con una cantidad fija por cuadro.** La velocidad depende de la frecuencia de pantalla; usa tiempo delta.
- **Usar `setInterval` para animar.** Se desincroniza, sigue corriendo en pestañas ocultas y no se alinea con el refresco.
- **No detener el bucle.** Una animación pausada u oculta que sigue pidiendo cuadros gasta CPU y batería.
- **Confundir tamaño de búfer con tamaño CSS.** El dibujo se ve borroso o deformado; ajusta ambos y considera `devicePixelRatio`.
- **Depender solo del ratón.** Quien usa teclado, táctil o lector de pantalla no puede interactuar; usa Pointer Events y controles nativos.
- **Animar sin alternativa.** El movimiento puede causar mareo; ofrece pausa, respeta `prefers-reduced-motion` y evita parpadeos.
- **Usar canvas para texto o datos que deben ser accesibles.** El canvas no expone texto al lector de pantalla; usa HTML o acompaña con una alternativa equivalente.
- **Copiar un SVG sin `viewBox` ni título.** Se corta al escalar o queda inaccesible; define `viewBox` y nombre accesible cuando corresponde.
- **Optimizar sin medir.** Cambiar código por corazonada puede volverlo más complejo sin mejorar el rendimiento.

## Cómo comprobar lo aprendido

1. ¿Cuándo elegirías SVG en lugar de canvas y cuándo lo contrario? Respuesta esperada: SVG para iconos, diagramas y pocos elementos que necesitan DOM, escalado y accesibilidad; canvas para muchos elementos redibujados por cuadro, simulaciones o juegos 2D.
2. Ejecuta el ejemplo, oculta la pestaña y vuelve a mostrarla. ¿Qué pasa con las partículas y por qué no saltan? Respuesta esperada: el bucle se detiene con `visibilitychange`; al volver se reinicia `ultimo` y `dt` se limita a 50 ms, así que no hay salto gigante.
3. Cambia `const dt = Math.min(ts - ultimo, 50);` por `const dt = 1;` y explica qué ocurre en una pantalla de 60 Hz y en una de 120 Hz. Respuesta esperada: la velocidad se duplica en 120 Hz porque se avanza una cantidad fija por cuadro.
4. ¿Por qué el canvas del ejemplo lleva `aria-hidden="true"` y cuándo no deberías ponerlo? Respuesta esperada: porque es decorativo y la información está en el texto; si el canvas comunica datos necesarios, hay que ofrecer una alternativa textual o una tabla y no ocultarlo sin más.
5. Escribe un manejador `pointerdown` que convierta las coordenadas del evento al sistema del canvas. Respuesta esperada: usar `getBoundingClientRect()` y multiplicar por `canvas.width / rect.width` y `canvas.height / rect.height`.
6. Menciona tres formas de reducir el consumo de una animación con muchas partículas. Respuesta esperada: reducir el número de partículas, pausar cuando la pestaña está oculta o el canvas fuera de pantalla, dibujar en un canvas más pequeño o limitar la resolución, evitar sombras y filtros costosos.

Lleva la animación a una página accesible con [Práctica — accesibilidad web](practica-accesibilidad-web.html) y revisa los principios de interacción en [HCI y accesibilidad](hci-y-accesibilidad.html). Puedes integrar un gráfico o animación en el [Proyecto integrador de Informática](proyecto-integrador-informatica.html) siempre que sea mejora progresiva y no la única forma de acceder a la información.

## Preguntas para seguir explorando

- ¿Cómo cambia el rendimiento de canvas cuando se dibujan 10 000 partículas frente a 100?
- ¿Qué es un shader y para qué se usa en WebGL?
- ¿Cómo harías accesible una gráfica de datos dibujada en canvas?
- ¿Qué diferencia hay entre animar con CSS y animar con JavaScript, y cuándo conviene cada una?
- ¿Cómo manejarías la pérdida de contexto de WebGL (`webglcontextlost`) en una aplicación real?
