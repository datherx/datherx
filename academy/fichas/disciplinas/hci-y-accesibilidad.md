---
titulo: "HCI y accesibilidad: usabilidad, WCAG y diseño centrado en personas"
slug: hci-y-accesibilidad
tipo: disciplina
disciplina: Informática
tema: Interacción humano-computadora, usabilidad, accesibilidad WCAG y medición de contraste
nivel: profundo
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo evaluar si una interfaz es usable y accesible, aplicar los principios de interacción humano-computadora, cumplir los criterios esenciales de WCAG 2.2 en un sitio estático y medir el contraste de color con una fórmula reproducible.
prerrequisitos:
  - Haber leído HTTP y web estática
  - Haber leído Representación de datos o entender color, píxeles y resolución
  - Poder editar HTML y CSS básicos
fundamentos:
  - La usabilidad se evalúa con personas reales en tareas reales, no solo con opiniones del diseñador
  - La accesibilidad beneficia a personas con discapacidad y a cualquier persona en situaciones temporales o entornos limitados
  - WCAG 2.2 se organiza en cuatro principios (perceptible, operable, comprensible, robusto) y niveles A, AA y AAA
  - El contraste mínimo AA es 4.5:1 para texto normal y 3:1 para texto grande y componentes de interfaz
  - El teclado, el foco visible, los nombres accesibles y la estructura semántica son requisitos básicos
  - Las herramientas automáticas detectan una parte de los problemas; la revisión humana sigue haciendo falta
relaciones:
  - parte_de:informatica-mapa
  - prerrequisito:http-y-web-estatica
  - prerrequisito:representacion-de-datos
  - relacionado_con:practica-accesibilidad-web
  - relacionado_con:graficos-e-interaccion
  - relacionado_con:etica-licencias-y-profesion
  - relacionado_con:proyecto-integrador-informatica
  - relacionado_con:diseno-y-evaluacion-de-interaccion
  - relacionado_con:privacidad-tecnologia-y-libertades-civiles
  - relacionado_con:computacion-sostenible

fuentes:
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Human-Computer Interaction — https://csed.acm.org/human-computer-interaction/
  - W3C — «Web Content Accessibility Guidelines (WCAG) 2.2» — https://www.w3.org/TR/WCAG22/
  - W3C — «WCAG 2.2 Quick Reference» — https://www.w3.org/WAI/WCAG22/quickref/
  - W3C — «Understanding Contrast (Minimum)» — https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
  - W3C — «Understanding Non-text Contrast» — https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
  - W3C — «Understanding Reflow» — https://www.w3.org/WAI/WCAG22/Understanding/reflow.html
  - W3C — «Understanding Target Size (Minimum)» — https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
  - W3C — «Understanding Animation from Interactions» — https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html
  - W3C — «ARIA Authoring Practices Guide (APG)» — https://www.w3.org/WAI/ARIA/apg/
  - W3C — «Forms Tutorial» — https://www.w3.org/WAI/tutorials/forms/
  - W3C — «Tables Tutorial» — https://www.w3.org/WAI/tutorials/tables/
  - W3C — «Images Tutorial» — https://www.w3.org/WAI/tutorials/images/
  - W3C — «Page Structure Tutorial» — https://www.w3.org/WAI/tutorials/page-structure/
  - W3C — «How People with Disabilities Use the Web» — https://www.w3.org/WAI/people-use-web/
  - W3C — «Accessibility Fundamentals Overview» — https://www.w3.org/WAI/fundamentals/accessibility-intro/
  - W3C — «Evaluating Web Accessibility Overview» — https://www.w3.org/WAI/test-evaluate/
  - MDN Web Docs — «Accesibilidad» — https://developer.mozilla.org/es/docs/Web/Accessibility
  - MDN Web Docs — «prefers-reduced-motion» — https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
  - MDN Web Docs — «<label>» — https://developer.mozilla.org/es/docs/Web/HTML/Element/label
  - WebAIM — «Contrast Checker» — https://webaim.org/resources/contrastchecker/
  - Nielsen Norman Group — «10 Usability Heuristics for User Interface Design» — https://www.nngroup.com/articles/ten-usability-heuristics/
  - WebAIM — «Screen Reader User Survey» / «Designing for Screen Reader Compatibility» — https://webaim.org/techniques/screenreader/
limites:
  - La ficha cubre accesibilidad web y evaluación de interfaces de forma introductoria; no sustituye una auditoría de accesibilidad formal ni una certificación legal de conformidad.
  - Las pruebas automáticas y el cálculo de contraste detectan problemas objetivos, pero no reemplazan las pruebas con personas con discapacidad ni la revisión de usabilidad con personas reales.
  - Los ejemplos usan una página estática local con datos inventados; no se recopilan datos personales ni se publica nada.
  - WCAG es un estándar técnico; ADA, EN 301 549 y otras normas se mencionan como marcos, pero las obligaciones legales varían por país y organización y requieren asesoría especializada cuando apliquen.
---

## Objetivo de aprendizaje

Al terminar podrás explicar qué estudia la interacción humano-computadora, aplicar las heurísticas de usabilidad a una interfaz concreta, identificar los criterios esenciales de WCAG 2.2 para un sitio estático, medir el contraste de colores con la fórmula oficial y planear una revisión que combine herramientas automáticas, teclado y pruebas con personas.

## Interacción humano-computadora y usabilidad

La **interacción humano-computadora** (HCI) estudia cómo las personas usan sistemas interactivos y cómo diseñarlos para que sean eficaces, eficientes, seguros y satisfactorios. No se limita a la apariencia: abarca la tarea que alguien quiere completar, el contexto (pantalla pequeña, poca luz, prisa, discapacidad temporal o permanente), los modelos mentales de quien usa el sistema, la retroalimentación y los errores.

Tres medidas clásicas de usabilidad:

- **Eficacia:** ¿la persona logra completar la tarea con éxito?
- **Eficiencia:** ¿cuánto tiempo, pasos o esfuerzo le cuesta?
- **Satisfacción:** ¿cómo se siente al usarla? ¿confía en lo que pasa?

Un sitio puede verse «bonito» y ser inutilizable: botones sin etiqueta clara, un formulario que borra lo escrito al fallar, un mensaje de error que no dice cómo corregirlo. La usabilidad se evalúa observando personas que intentan tareas reales, no preguntándoles solo si les gusta el diseño.

### Heurísticas de Nielsen

Las diez heurísticas de Jakob Nielsen son una lista práctica para revisar interfaces. No son leyes; son preguntas que ayudan a detectar problemas:

1. **Visibilidad del estado del sistema:** el usuario debe saber qué está pasando (cargando, guardado, error).
2. **Correspondencia con el mundo real:** habla el idioma de las personas, no jerga interna.
3. **Control y libertad:** deshacer, cancelar, volver sin perder datos.
4. **Consistencia y estándares:** mismos nombres, mismos colores, mismas acciones.
5. **Prevención de errores:** valida antes de que el error ocurra; confirma acciones destructivas.
6. **Reconocer mejor que recordar:** muestra opciones y contexto en lugar de obligar a memorizar.
7. **Flexibilidad y eficiencia:** atajos para quien ya sabe, caminos simples para quien empieza.
8. **Diseño estético y minimalista:** cada elemento compite por atención; quita ruido.
9. **Ayuda a reconocer, diagnosticar y recuperarse de errores:** mensajes claros, con causa y siguiente paso.
10. **Ayuda y documentación:** accesible cuando hace falta, orientada a la tarea.

Estas heurísticas se conectan con [Documentación y colaboración](documentacion-y-colaboracion.html) y con la evaluación de accesibilidad: un mensaje de error claro sirve a cualquier persona, incluida una que use lector de pantalla.

## Accesibilidad: para quién y por qué

La **accesibilidad** busca que las interfaces sean usables por personas con discapacidad: visual (baja visión, ceguera, daltonismo), auditiva (sordera, hipoacusia), motriz (dificultad para usar ratón o pantalla táctil), cognitiva (dislexia, dificultad de atención o memoria) y del habla, entre otras. También ayuda a personas sin discapacidad en situaciones temporales: un brazo lesionado, pantalla bajo el sol, conexión lenta, ruido ambiental, edad avanzada.

En la web, el estándar de referencia es **WCAG 2.2** (*Web Content Accessibility Guidelines*) del W3C. Se organiza en cuatro principios, conocidos como **POUR**:

- **Perceptible:** la información se puede percibir por los sentidos disponibles (texto alternativo, subtítulos, contraste suficiente, no depender solo del color).
- **Operable:** se puede usar con teclado, con ratón, con táctil y con tecnologías de apoyo; hay tiempo suficiente; no hay contenido que provoque convulsiones.
- **Comprensible:** el idioma se declara, los flujos son predecibles, los errores se explican y se ofrecen ayudas.
- **Robusto:** el código es semántico y funciona con navegadores y tecnologías de apoyo actuales y futuros.

Cada criterio tiene un **nivel de conformidad**: A (mínimo), AA (el objetivo habitual para sitios públicos) y AAA (mejoras avanzadas, no siempre alcanzables para todo el contenido). La práctica se centra en AA y en los criterios más frecuentes en un sitio estático:

| Criterio | Nivel | Qué exige en un sitio estático |
|---|---|---|
| 1.1.1 Contenido no textual | A | Imágenes informativas con texto alternativo; decorativas con `alt=""` o marcadas como decoración |
| 1.3.1 Información y relaciones | A | Encabezados jerárquicos, listas, tablas con encabezados, formularios con `label` asociados |
| 1.4.1 Uso del color | A | No usar solo el color para transmitir información (errores con texto, no solo borde rojo) |
| 1.4.3 Contraste (mínimo) | AA | 4.5:1 para texto normal; 3:1 para texto grande (≥24 px o ≥18.66 px en negrita) |
| 1.4.4 Redimensionar texto | AA | El texto se puede ampliar al 200 % sin pérdida de contenido ni funcionalidad |
| 1.4.10 Reflujo | AA | Sin desplazamiento horizontal a 320 px de ancho (equivalente a 1280 px con 400 % de zoom) |
| 1.4.11 Contraste no textual | AA | Componentes de interfaz y estados de foco con contraste mínimo 3:1 frente a su fondo |
| 2.1.1 Teclado | A | Todas las funciones se pueden operar con teclado; sin trampas de foco |
| 2.4.3 Orden del foco | A | El foco sigue un orden lógico que coincide con el contenido |
| 2.4.7 Foco visible | AA | Cualquier elemento enfocable por teclado muestra un indicador de foco visible |
| 2.4.6 Encabezados y etiquetas | AA | Los encabezados y etiquetas describen el tema o propósito |
| 2.5.8 Tamaño del objetivo | AA | Objetivos táctiles de al menos 24 × 24 px (o espacio suficiente); en móvil se recomienda 44 × 44 px |
| 3.1.1 Idioma de la página | A | `<html lang="es">` u otro idioma correcto |
| 3.3.2 Etiquetas o instrucciones | A | Campos de formulario con etiquetas visibles y asociadas |
| 3.3.1 Identificación de errores | A | Errores descritos con texto y asociados al campo |
| 4.1.2 Nombre, función, valor | A | Controles con nombre accesible, rol y estado; `aria-*` solo cuando el HTML nativo no basta |

Para una consulta más completa, usa la [guía rápida de WCAG 2.2](https://www.w3.org/WAI/WCAG22/quickref/) y los tutoriales del WAI. `aria-label`, `aria-describedby` o `role` son útiles, pero la primera opción es usar elementos HTML nativos con su semántica: un enlace es `<a href>`, un botón es `<button>`, un campo tiene su `<label for="...">`.

## Medir contraste: fórmula y ejemplo

El contraste entre dos colores se calcula con la **luminancia relativa** de cada color según la definición de WCAG. Para un canal de color (rojo, verde o azul) con valor normalizado `c` en `[0, 1]`:

- Si `c <= 0.03928`: `canal = c / 12.92`
- Si no: `canal = ((c + 0.055) / 1.055) ** 2.4`

La luminancia es `0.2126 * R + 0.7152 * G + 0.0722 * B`. La relación de contraste entre dos colores es `(L_claro + 0.05) / (L_oscuro + 0.05)`, siempre con la luminancia mayor en el numerador. El resultado mínimo es 1 (mismo color) y máximo 21 (negro contra blanco).

Puedes comprobarlo con este script:

```python
def lin(canal):
    c = canal / 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminancia(hexa):
    h = hexa.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contraste(color_a, color_b):
    la, lb = luminancia(color_a), luminancia(color_b)
    claro, oscuro = max(la, lb), min(la, lb)
    return (claro + 0.05) / (oscuro + 0.05)


if __name__ == "__main__":
    pares = [
        ("#0B0B0C", "#F2F0EB", "hueso sobre ónix"),
        ("#C9A227", "#0B0B0C", "oro sobre ónix"),
        ("#C9A227", "#F2F0EB", "oro sobre hueso"),
        ("#6B6B73", "#F2F0EB", "gris sobre hueso"),
        ("#767680", "#F2F0EB", "gris más claro sobre hueso"),
    ]
    for a, b, nombre in pares:
        r = contraste(a, b)
        veredicto = "AA texto normal" if r >= 4.5 else ("AA texto grande" if r >= 3 else "insuficiente")
        print(f"{nombre}: {a} sobre {b} = {r:.2f}:1 ({veredicto})")
```

La salida es:

```text
hueso sobre ónix: #F2F0EB sobre #0B0B0C = 17.27:1 (AA texto normal)
oro sobre ónix: #C9A227 sobre #0B0B0C = 8.13:1 (AA texto normal)
oro sobre hueso: #C9A227 sobre #F2F0EB = 2.12:1 (insuficiente)
gris sobre hueso: #6B6B73 sobre #F2F0EB = 4.64:1 (AA texto normal)
gris más claro sobre hueso: #767680 sobre #F2F0EB = 3.95:1 (AA texto grande)
```

Observa que un color puede funcionar como texto sobre un fondo y fallar sobre otro: el oro `#C9A227` sobre ónix cumple con holgura, pero sobre hueso no sirve para texto normal; para un enlace sobre hueso habría que oscurecerlo o usar otro color. También puedes comprobar pares con el [Contrast Checker de WebAIM](https://webaim.org/resources/contrastchecker/); la fórmula es la misma.

## Accesibilidad en la práctica: formularios, estructura y movimiento

### Estructura y semántica

- Declara el idioma: `<html lang="es">`.
- Usa un solo `<h1>` por página y no saltes niveles (`h1` → `h2` → `h3`). Los encabezados no son solo estilos: permiten navegar por la página a quien usa lector de pantalla.
- Usa `<header>`, `<nav>`, `<main>`, `<footer>` y enlaces con texto descriptivo («Ver programa del taller»), no «haz clic aquí».
- Las imágenes informativas llevan `alt` con la información necesaria; las decorativas llevan `alt=""` para que el lector no las anuncie. Un SVG decorativo puede llevar `aria-hidden="true"`.
- Las tablas de datos tienen `<caption>`, `<thead>`, `<tbody>` y celdas de encabezado con `scope="col"` o `scope="row"`. No uses tablas solo para maquetar.

### Formularios

- Cada campo tiene un `<label for="id-del-campo">` visible y asociado; el `placeholder` no sustituye la etiqueta porque desaparece al escribir.
- Los campos obligatorios se indican en texto, no solo con un asterisco o color.
- Los errores se muestran en texto claro cerca del campo y se asocian con `aria-describedby`; el foco puede moverse al primer error.
- Los campos agrupados (por ejemplo, elección de taller) usan `<fieldset>` con `<legend>`.
- Los botones tienen texto descriptivo («Enviar inscripción»), no solo un icono.

### Teclado y foco

- Todo lo interactivo debe poder alcanzarse con `Tab` y activarse con `Enter` o `Espacio`.
- No elimines el contorno de foco (`outline: none`) sin reemplazarlo por un indicador claro de al menos 3:1 de contraste.
- El orden del foco debe seguir el orden visual y lógico.
- Los menús desplegables, diálogos y componentes personalizados necesitan manejo explícito de foco y teclas (consulta los patrones de ARIA APG); si puedes usar un `<details>` nativo o un enlace normal, mejor.
- Una ventana modal debe atrapar el foco mientras está abierta y devolverlo al botón que la abrió al cerrarse.

### Movimiento, tiempo y adaptación

- Respeta `prefers-reduced-motion`: si el sistema pide reducir movimiento, evita animaciones largas o parallax.
- No uses contenido que parpadee o destelle más de tres veces por segundo; puede provocar convulsiones.
- El contenido no debe depender de una animación para ser entendido; la animación es mejora progresiva.
- Diseña para reflujo: a 320 px de ancho sin desplazamiento horizontal; usa unidades relativas (`rem`, `%`, `max-width`) y `flex`/`grid` con `minmax`.
- Permite zoom del 200 % sin que se corte texto ni se superpongan controles.
- Los objetivos táctiles deben ser cómodos: al menos 24 × 24 px (AA), idealmente 44 × 44 px en móvil.

### Pruebas: automáticas y humanas

Las herramientas automáticas como [WAVE](https://wave.webaim.org/), [axe](https://www.deque.com/axe/) o el validador del W3C detectan una parte de los problemas: imágenes sin `alt`, contrastes bajos, etiquetas faltantes, encabezados vacíos. No detectan si el texto alternativo es útil, si el orden de foco tiene sentido, si un mensaje es comprensible o si una persona puede completar la tarea. Plan de revisión mínimo:

1. **Automático:** validador HTML, contraste calculado, extensión como WAVE o axe.
2. **Teclado:** recorre toda la página con `Tab`, `Shift+Tab`, `Enter` y `Espacio` sin tocar el ratón; comprueba que el foco siempre se vea y nunca quede atrapado.
3. **Zoom y ventana estrecha:** amplía al 200 % y prueba a 320 px de ancho; revisa reflujo, cortes y solapamientos.
4. **Lector de pantalla:** si está disponible, activa el lector del sistema y recorre la página; escucha si los encabezados, enlaces y campos se anuncian con sentido.
5. **Personas:** si puedes, pide a alguien que use la página para una tarea real y observa dónde duda. Nada sustituye esa prueba, especialmente con personas con discapacidad.

La práctica guiada está en [Práctica — accesibilidad web](practica-accesibilidad-web.html), donde construirás una página de inscripción a un taller y harás una auditoría con evidencia.

## Marcos legales, tecnologías de apoyo y diseño inclusivo

La accesibilidad no es solo buena práctica: en muchos contextos es obligación legal. Los marcos más citados:

- **ADA (Estados Unidos, 1990):** prohíbe discriminación por discapacidad en lugares públicos y servicios; en la web se aplica especialmente a entidades gubernamentales y negocios abiertos al público. Las pautas técnicas se apoyan en WCAG.
- **Sección 508 (EE. UU.):** exige accesibilidad en tecnología que compra el gobierno federal; referencia WCAG y otras normas.
- **EN 301 549 (Unión Europea):** norma armonizada para contratación pública de TIC; incorpora WCAG 2.1/2.2 nivel AA y requisitos de hardware y documentos.
- **WCAG (W3C):** estándar técnico internacional con cuatro principios —perceptible, operable, comprensible, robusto— y niveles A, AA y AAA. Las leyes suelen exigir AA.
- **Otros países:** leyes de inclusión digital en Canadá (AODA en Ontario), Brasil (LBI), México (NOM y lineamientos de accesibilidad) y convenciones de la ONU sobre derechos de las personas con discapacidad.

Las **tecnologías de apoyo** son herramientas que compensan barreras: lectores de pantalla (NVDA, JAWS, VoiceOver, TalkBack), ampliadores, líneas braille, conmutadores y control por voz, subtítulos y transcripciones, lectores de texto, tableros de comunicación aumentativa. Un sitio accesible no «hace funcionar» el lector por sí solo: le da información y estructura correctas (etiquetas, roles, orden de foco, texto alternativo, contraste).

El **diseño inclusivo** y el **diseño universal** buscan que el mayor número de personas use un producto sin adaptaciones especiales. Sus principios clásicos (los 7 de Center for Universal Design) incluyen uso equitativo, flexibilidad, uso simple e intuitivo, información perceptible, tolerancia al error, bajo esfuerzo físico y tamaño y espacio apropiados. En la práctica se combina con **ajustes razonables** individuales y con la participación de personas con discapacidad en el diseño y las pruebas, no solo al final. [Diseño y evaluación de interacción](diseno-y-evaluacion-de-interaccion.html) desarrolla métodos de investigación y evaluación con usuarios.

## Sostenibilidad, bienestar y rendición de cuentas

La interacción también tiene costos ambientales y humanos. **Sostenibilidad:** cada página pesada, cada animación y cada modelo consumen energía en servidores y dispositivos; el diseño puede reducir peso (imágenes optimizadas, carga diferida, tipografías locales), favorecer equipos viejos y evitar obsolescencia por software. [Computación sostenible](computacion-sostenible.html) amplía el tema.

**Bienestar digital:** las interfaces persuasivas pueden generar uso compulsivo (notificaciones infinitas, *scroll* infinito, recompensas variables, rachas que castigan pausas). El diseño ético incluye límites claros, opciones de desconexión, ausencia de patrones oscuros (suscripciones ocultas, confirmación engañosa) y respeto a la atención de las personas.

**Cumplimiento y rendición de cuentas:** documentar la accesibilidad (declaración de accesibilidad, auditorías, método y fecha), tener un canal para reportar barreras, asignar responsables y medir resultados con personas reales. El incumplimiento puede traer reclamos legales, pero sobre todo excluye usuarios. Un equipo maduro publica lo que sabe que falta en lugar de declarar «100 % accesible» sin evidencia.

## Errores frecuentes

- **Quitar el foco por estética.** `outline: none` sin reemplazo deja a quienes navegan con teclado sin saber dónde están.
- **Confiar solo en el color.** Un borde rojo sin texto de error no sirve para daltonismo ni para lectores de pantalla; incluye siempre un mensaje textual.
- **Usar `placeholder` como etiqueta.** Desaparece al escribir y muchos lectores no lo leen de forma fiable; usa `<label>` visible.
- **Contraste insuficiente en texto secundario o enlaces.** El gris claro sobre blanco suele estar por debajo de 4.5:1; mide, no adivines.
- **Imágenes decorativas con `alt` descriptivo inútil o sin `alt`.** Un `alt="fondo"` no aporta; un `alt` ausente hace que el lector anuncie el nombre del archivo.
- **Saltos de encabezado por estilo.** Elegir `<h4>` porque se ve más pequeño rompe la navegación por encabezados; usa CSS para el tamaño.
- **Componentes propios sin teclado.** Un `div` con `onclick` no recibe foco ni responde a `Enter`; usa `<button>`.
- **Animaciones sin respeto por el movimiento reducido.** Pueden causar mareo o molestias; aplica `prefers-reduced-motion`.
- **Creer que una herramienta automática da «accesibilidad 100 %».** Detecta solo parte de los criterios; la revisión humana es imprescindible.
- **Presentar conformidad legal sin auditoría.** WCAG es un estándar técnico; la conformidad legal depende de la ley aplicable y de una evaluación completa.

## Cómo comprobar lo aprendido

1. Calcula el contraste de `#C9A227` sobre `#F2F0EB` con la fórmula y decide si sirve para texto normal. Respuesta esperada: 2.12:1, insuficiente para AA de texto normal (necesitaría 4.5:1).
2. Enumera los cuatro principios POUR y da un ejemplo de un criterio de cada uno. Respuesta esperada: perceptible (texto alternativo), operable (teclado), comprensible (idioma declarado), robusto (nombre, función y valor correctos).
3. Un formulario marca los campos obligatorios solo en rojo. ¿Qué criterios de WCAG podrían incumplirse? Respuesta esperada: uso del color (1.4.1) y etiquetas o instrucciones (3.3.2); debe haber texto que indique obligatoriedad y etiquetas asociadas.
4. Describe una prueba de teclado para un menú y un formulario. Respuesta esperada: tabular por todos los controles, comprobar foco visible, activar con Enter/Espacio, comprobar que el foco no queda atrapado y que los errores se pueden alcanzar y corregir.
5. ¿Por qué un validador automático no basta para evaluar accesibilidad? Respuesta esperada: detecta problemas estructurales objetivos, pero no la calidad del texto alternativo, del orden de lectura, de los mensajes ni de la experiencia real.
6. ¿Qué cambios harías en una página con animación de partículas para respetar `prefers-reduced-motion` y el rendimiento? Respuesta esperada: mostrar una versión estática o menos movimiento cuando la preferencia está activa, pausar fuera de pantalla o con la pestaña oculta y evitar animaciones innecesarias.

Continúa con [Práctica — accesibilidad web](practica-accesibilidad-web.html) y revisa [Gráficos e interacción](graficos-e-interaccion.html) para animación y rendimiento. El [Proyecto integrador de Informática](proyecto-integrador-informatica.html) incluye accesibilidad si eliges la interfaz web.

## Preguntas para seguir explorando

- ¿Qué diferencia hay entre accesibilidad y usabilidad, y por qué un sitio puede ser accesible pero poco usable?
- ¿Cómo diseñarías una prueba de usabilidad con tres personas y qué observarías?
- ¿Qué criterios de WCAG 2.2 son nuevos respecto a 2.1 y por qué se añadieron?
- ¿Cómo se audita la accesibilidad de un documento PDF o de una aplicación de escritorio?
- ¿Qué obligaciones legales de accesibilidad aplican en tu país y quién debe asesorarte?
