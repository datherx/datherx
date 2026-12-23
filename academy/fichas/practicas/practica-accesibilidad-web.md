---
titulo: "Práctica — página de inscripción accesible y auditoría WCAG"
slug: practica-accesibilidad-web
tipo: practica
disciplina: Informática
tema: HTML semántico, formulario accesible, contraste WCAG, teclado, reflujo y auditoría con evidencia
nivel: profundo
estado: verificado
fecha_revision: 2026-12-22
resumen: Práctica guiada para construir una página estática de inscripción a un taller con estructura semántica, formulario etiquetado, errores en texto, foco visible y contraste medido, y para auditarla con validador HTML, cálculo de contraste, revisión de teclado, zoom y herramientas automáticas.
prerrequisitos:
  - Haber leído HCI y accesibilidad y HTTP y web estática
  - Saber editar HTML, CSS y JavaScript básicos
  - Tener un navegador actual, Python 3, Node si está disponible y tidy (o el validador del W3C en línea)
fundamentos:
  - El HTML semántico da estructura y roles que las tecnologías de apoyo pueden interpretar
  - Cada campo de formulario necesita una etiqueta visible asociada y errores descritos con texto
  - El contraste mínimo AA es 4.5:1 para texto normal y 3:1 para componentes e indicadores de foco
  - Todo control debe funcionar con teclado, con foco visible y orden lógico
  - El diseño debe refluir sin desplazamiento horizontal a 320 px y soportar zoom del 200 %
  - Las herramientas automáticas detectan parte de los problemas; la revisión manual y con personas es necesaria
relaciones:
  - prerrequisito:hci-y-accesibilidad
  - prerrequisito:http-y-web-estatica
  - aplicacion_de:hci-y-accesibilidad
  - aplicacion_de:http-y-web-estatica
  - parte_de:informatica-mapa
  - relacionado_con:graficos-e-interaccion
  - relacionado_con:proyecto-integrador-informatica
fuentes:
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Human-Computer Interaction — https://csed.acm.org/human-computer-interaction/
  - W3C — «Web Content Accessibility Guidelines (WCAG) 2.2» — https://www.w3.org/TR/WCAG22/
  - W3C — «WCAG 2.2 Quick Reference» — https://www.w3.org/WAI/WCAG22/quickref/
  - W3C — «Understanding Contrast (Minimum)» — https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
  - W3C — «Understanding Non-text Contrast» — https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
  - W3C — «Understanding Reflow» — https://www.w3.org/WAI/WCAG22/Understanding/reflow.html
  - W3C — «Understanding Target Size (Minimum)» — https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
  - W3C — «Forms Tutorial» — https://www.w3.org/WAI/tutorials/forms/
  - W3C — «Tables Tutorial» — https://www.w3.org/WAI/tutorials/tables/
  - W3C — «Page Structure Tutorial» — https://www.w3.org/WAI/tutorials/page-structure/
  - W3C — «Evaluating Web Accessibility Overview» — https://www.w3.org/WAI/test-evaluate/
  - W3C — «How People with Disabilities Use the Web» — https://www.w3.org/WAI/people-use-web/
  - MDN Web Docs — «Accesibilidad» — https://developer.mozilla.org/es/docs/Web/Accessibility
  - MDN Web Docs — «<label>» — https://developer.mozilla.org/es/docs/Web/HTML/Element/label
  - MDN Web Docs — «prefers-reduced-motion» — https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
  - WebAIM — «Contrast Checker» — https://webaim.org/resources/contrastchecker/
  - WebAIM — «WAVE Web Accessibility Evaluation Tool» — https://wave.webaim.org/
  - Deque — «axe: Accessibility Testing Tools and Software» — https://www.deque.com/axe/
  - W3C — «The W3C Markup Validation Service» — https://validator.w3.org/
limites:
  - Práctica de bajo riesgo: la página es local, usa datos inventados y no envía información a ningún servidor ni servicio externo.
  - La auditoría guiada no certifica conformidad legal con WCAG ni sustituye una evaluación completa con personas con discapacidad.
  - Las herramientas automáticas como WAVE, axe o el validador del W3C detectan solo una parte de los problemas; si no puedes instalar extensiones, usa la revisión manual y documenta la limitación.
  - El ejemplo se validó con tidy (0 errores), node --check y una prueba en Firefox headless; la revisión con lector de pantalla y a 320 px depende de tu entorno y debes hacerla tú.
  - La rúbrica es de autoevaluación; no es una calificación oficial ni sustituye revisión por una persona competente.
---

## Qué vas a construir

Una página estática de inscripción a un taller de lectura con tres archivos:

- `inscripcion.html`: estructura semántica, encabezados jerárquicos, tabla de talleres con encabezados y formulario con etiquetas visibles.
- `estilos.css`: tema oscuro con contraste medido, foco visible, objetivos táctiles de al menos 44 px y adaptación a pantallas estrechas.
- `validar.js`: validación en el navegador que muestra errores en texto, los asocia a cada campo con `aria-describedby`, mueve el foco al primer campo inválido y, cuando todo está bien, muestra una confirmación sin enviar datos.

Después medirás el contraste con un script, validarás el HTML y el JavaScript, recorrerás la página con teclado y zoom, y documentarás una auditoría con evidencia y límites.

La práctica aplica [HCI y accesibilidad](hci-y-accesibilidad.html) y [HTTP y web estática](http-y-web-estatica.html).

## Materiales y entorno

- Un navegador actual (Firefox, Chromium o similar) con herramientas de desarrollo.
- Python 3 para el servidor local opcional y el cálculo de contraste.
- `node` y `tidy` si están disponibles en tu VM o equipo; si no, puedes usar el validador del W3C para el HTML y revisar el JavaScript con la consola del navegador.
- **Nivel de riesgo: bajo.** Todo se ejecuta en una carpeta temporal o VM, con datos inventados y sin `sudo`. La página no tiene backend y no se publica.

Prepara la carpeta:

```sh
mkdir -p /tmp/practica-accesibilidad-web
cd /tmp/practica-accesibilidad-web
pwd
```

Si `pwd` no muestra `/tmp/practica-accesibilidad-web`, detente y revisa.

## Procedimiento

### Paso 1: escribir inscripcion.html

Crea `inscripcion.html` con el siguiente contenido. Fíjate en el enlace para saltar al contenido, el idioma declarado, el único `<h1>`, las etiquetas asociadas con `for`, los campos obligatorios indicados con texto además del asterisco oculto a lectores (`aria-hidden`), el `fieldset` con `legend`, y la tabla con `caption` y `scope`.

```html
<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Inscripción al taller de lectura — Práctica de accesibilidad</title>
  <link rel="stylesheet" href="estilos.css">
</head>
<body>
  <a class="saltar" href="#contenido">Saltar al contenido</a>

  <header>
    <p>Práctica de accesibilidad web</p>
    <p>Página local de ejemplo con datos inventados; no envía información a ningún servidor.</p>
  </header>

  <main id="contenido">
    <h1>Inscripción al taller de lectura</h1>
    <p>Completa el formulario para reservar un lugar en uno de los talleres de ejemplo. Los campos marcados como obligatorios deben llenarse.</p>

    <section class="tarjeta" aria-labelledby="titulo-talleres">
      <h2 id="titulo-talleres">Talleres disponibles</h2>
      <div class="tabla-envoltura" role="region" aria-label="Tabla de talleres disponibles, desplazable horizontalmente" tabindex="0">
        <table>
          <caption>Horarios y cupo de los talleres de lectura</caption>
          <thead>
            <tr>
              <th scope="col">Taller</th>
              <th scope="col">Día</th>
              <th scope="col">Hora</th>
              <th scope="col">Cupo</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <th scope="row">Cuento breve</th>
              <td>Martes</td>
              <td>17:00</td>
              <td>12 personas</td>
            </tr>
            <tr>
              <th scope="row">Poesía en voz alta</th>
              <td>Jueves</td>
              <td>18:00</td>
              <td>10 personas</td>
            </tr>
            <tr>
              <th scope="row">Club de novela</th>
              <td>Sábado</td>
              <td>10:00</td>
              <td>15 personas</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <section class="tarjeta" aria-labelledby="titulo-formulario">
      <h2 id="titulo-formulario">Formulario de inscripción</h2>

      <div id="resumen-errores" role="alert" tabindex="-1" hidden>
        <strong>Revisa los siguientes campos:</strong>
        <ul id="lista-errores"></ul>
      </div>

      <div id="confirmacion" role="status" tabindex="-1" hidden></div>

      <noscript>
        <p class="mensaje-error">Este ejemplo necesita JavaScript para validar y mostrar los errores; no envía datos a ningún servidor.</p>
      </noscript>

      <form id="formulario" action="#contenido" method="get" novalidate>
        <div class="campo">
          <label for="nombre">Nombre completo <span aria-hidden="true">*</span></label>
          <span class="ayuda" id="ayuda-nombre">Escribe un nombre inventado de al menos 2 caracteres.</span>
          <input type="text" id="nombre" name="nombre" autocomplete="name" required minlength="2" aria-describedby="ayuda-nombre error-nombre">
          <span class="mensaje-error" id="error-nombre"></span>
        </div>

        <div class="campo">
          <label for="correo">Correo electrónico <span aria-hidden="true">*</span></label>
          <span class="ayuda" id="ayuda-correo">Usa un correo inventado, por ejemplo ana@example.invalid.</span>
          <input type="email" id="correo" name="correo" autocomplete="email" required aria-describedby="ayuda-correo error-correo">
          <span class="mensaje-error" id="error-correo"></span>
        </div>

        <div class="campo">
          <label for="taller">Taller <span aria-hidden="true">*</span></label>
          <select id="taller" name="taller" required aria-describedby="error-taller">
            <option value="">Elige un taller</option>
            <option value="cuento">Cuento breve</option>
            <option value="poesia">Poesía en voz alta</option>
            <option value="novela">Club de novela</option>
          </select>
          <span class="mensaje-error" id="error-taller"></span>
        </div>

        <fieldset aria-describedby="error-modalidad">
          <legend>Modalidad <span aria-hidden="true">*</span></legend>
          <label><input type="radio" name="modalidad" value="presencial"> Presencial en la biblioteca</label>
          <label><input type="radio" name="modalidad" value="linea"> En línea</label>
          <span class="mensaje-error" id="error-modalidad"></span>
        </fieldset>

        <div class="campo">
          <label>
            <input type="checkbox" id="acepto" name="acepto" required aria-describedby="error-acepto">
            Acepto el aviso de privacidad de esta práctica (los datos no se envían ni se guardan).
          </label>
          <span class="mensaje-error" id="error-acepto"></span>
        </div>

        <button type="submit">Enviar inscripción</button>
      </form>
    </section>
  </main>

  <footer>
    <p>Página de práctica: los datos son inventados y el formulario no se conecta a ningún servicio.</p>
  </footer>

  <script src="validar.js"></script>
</body>
</html>
```

Notas de accesibilidad del marcado:

- El formulario lleva `novalidate` para que la validación y los mensajes los controle nuestro JavaScript; los atributos `required`, `type="email"` y `minlength` siguen presentes y el script consulta `checkValidity()`. Sin JavaScript, el `<noscript>` avisa que el ejemplo no validará; la página no envía datos de todos modos.
- Los mensajes de error son elementos con texto, no solo un borde de color. `role="alert"` anuncia el resumen cuando aparece; `role="status"` anuncia la confirmación.
- El `fieldset` con `legend` agrupa los dos botones de radio para que el lector de pantalla anuncie «Modalidad» al recorrerlos.
- La tabla usa `scope="col"` y `scope="row"`; el contenedor desplazable tiene `tabindex="0"` y un nombre accesible para que también se pueda recorrer con teclado.

### Paso 2: escribir estilos.css

Crea `estilos.css`. Los colores están elegidos para superar el contraste AA; más adelante lo medirás con un script.

```css
:root {
  color-scheme: dark;
  --fondo: #0b0b0c;
  --tarjeta: #15151a;
  --texto: #f2f0eb;
  --secundario: #c7c7ce;
  --acento: #e0bc48;
  --boton: #c9a227;
  --error: #ff9b91;
  --borde: #8a8a96;
}

* { box-sizing: border-box; }

body {
  margin: 0;
  font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
  line-height: 1.6;
  background: var(--fondo);
  color: var(--texto);
}

.saltar {
  position: absolute;
  left: -9999px;
  top: 0;
  padding: 0.75rem 1rem;
  background: var(--boton);
  color: var(--fondo);
  font-weight: 700;
  z-index: 10;
}

.saltar:focus {
  left: 0.5rem;
  top: 0.5rem;
}

header, main, footer {
  max-width: 52rem;
  margin: 0 auto;
  padding: 1rem 1.25rem;
}

header {
  border-bottom: 1px solid #2a2a33;
}

header p {
  color: var(--secundario);
  margin: 0.25rem 0 0;
}

h1, h2 {
  line-height: 1.25;
}

.tarjeta {
  background: var(--tarjeta);
  border: 1px solid #2a2a33;
  border-radius: 0.75rem;
  padding: 1.25rem;
  margin: 1.5rem 0;
}

.tabla-envoltura {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
  min-width: 30rem;
}

caption {
  text-align: left;
  font-weight: 700;
  padding-bottom: 0.75rem;
}

th, td {
  border: 1px solid #3a3a45;
  padding: 0.5rem 0.75rem;
  text-align: left;
}

thead th {
  background: #202027;
}

a {
  color: var(--acento);
}

a:focus-visible,
button:focus-visible,
input:focus-visible,
select:focus-visible,
.tabla-envoltura:focus-visible {
  outline: 3px solid var(--acento);
  outline-offset: 3px;
}

.campo {
  margin: 0 0 1.25rem;
}

label, legend {
  display: block;
  font-weight: 700;
  margin-bottom: 0.35rem;
}

.ayuda {
  display: block;
  color: var(--secundario);
  font-size: 0.95rem;
  margin-bottom: 0.35rem;
}

input[type="text"],
input[type="email"],
select {
  width: 100%;
  min-height: 44px;
  padding: 0.5rem 0.65rem;
  font: inherit;
  color: var(--texto);
  background: var(--fondo);
  border: 2px solid var(--borde);
  border-radius: 0.4rem;
}

fieldset {
  min-width: 0;
  border: 1px solid #3a3a45;
  border-radius: 0.4rem;
  padding: 0.75rem;
  margin: 0 0 1.25rem;
}

fieldset label {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-weight: 400;
  min-height: 44px;
  margin: 0;
}

input[type="radio"],
input[type="checkbox"] {
  width: 1.25rem;
  height: 1.25rem;
  accent-color: var(--boton);
  flex: 0 0 auto;
}

input[aria-invalid="true"],
select[aria-invalid="true"] {
  border-color: var(--error);
}

.mensaje-error {
  display: block;
  color: var(--error);
  font-weight: 700;
  margin-top: 0.35rem;
}

.mensaje-error:empty {
  display: none;
}

button {
  min-height: 44px;
  padding: 0.65rem 1.25rem;
  font: inherit;
  font-weight: 700;
  color: var(--fondo);
  background: var(--boton);
  border: 0;
  border-radius: 0.5rem;
  cursor: pointer;
}

#resumen-errores {
  border: 2px solid var(--error);
  border-radius: 0.5rem;
  padding: 0.75rem 1rem;
  margin: 0 0 1.25rem;
  color: var(--error);
}

#resumen-errores ul {
  margin: 0.25rem 0 0;
  padding-left: 1.25rem;
}

#confirmacion {
  border: 2px solid var(--acento);
  border-radius: 0.5rem;
  padding: 0.75rem 1rem;
  margin: 0 0 1.25rem;
}

footer {
  border-top: 1px solid #2a2a33;
  color: var(--secundario);
  font-size: 0.95rem;
}

@media (prefers-reduced-motion: no-preference) {
  a, button, input, select {
    transition: background-color 120ms ease;
  }
}

@media (prefers-reduced-motion: reduce) {
  * {
    animation: none !important;
    transition: none !important;
    scroll-behavior: auto !important;
  }
}
```

Decisiones que conviene entender: `:focus-visible` con contorno de 3 px en lugar de quitar el foco; `min-height: 44px` en campos y botones; `min-width: 0` en el `fieldset` para que no desborde en pantallas estrechas; la tabla puede desplazarse dentro de su contenedor, pero el resto del contenido refluye; las transiciones se desactivan si el sistema pide reducir movimiento.

### Paso 3: escribir validar.js

Crea `validar.js`. El script evita enviar el formulario, valida los campos, escribe los errores con `textContent` (sin insertar HTML del usuario) y mueve el foco.

```js
const formulario = document.getElementById("formulario");
const resumen = document.getElementById("resumen-errores");
const listaErrores = document.getElementById("lista-errores");
const confirmacion = document.getElementById("confirmacion");

const campos = [
  { id: "nombre", error: "error-nombre", mensaje: "Escribe tu nombre (al menos 2 caracteres)." },
  { id: "correo", error: "error-correo", mensaje: "Escribe un correo válido, por ejemplo ana@example.invalid." },
  { id: "taller", error: "error-taller", mensaje: "Elige un taller de la lista." },
];

function radioSeleccionado() {
  return formulario.querySelector('input[name="modalidad"]:checked');
}

function validarModalidad() {
  return radioSeleccionado() !== null;
}

function limpiarErrores() {
  for (const campo of campos) {
    const input = document.getElementById(campo.id);
    document.getElementById(campo.error).textContent = "";
    input.removeAttribute("aria-invalid");
  }
  document.getElementById("error-modalidad").textContent = "";
  document.querySelector('input[name="modalidad"]').closest("fieldset").removeAttribute("aria-invalid");
  document.getElementById("error-acepto").textContent = "";
  document.getElementById("acepto").removeAttribute("aria-invalid");
  listaErrores.textContent = "";
  resumen.hidden = true;
}

function validar() {
  const problemas = [];
  limpiarErrores();

  for (const campo of campos) {
    const input = document.getElementById(campo.id);
    if (!input.checkValidity()) {
      document.getElementById(campo.error).textContent = campo.mensaje;
      input.setAttribute("aria-invalid", "true");
      problemas.push({ campo: input, mensaje: campo.mensaje });
    }
  }

  const fieldsetModalidad = document.querySelector('input[name="modalidad"]').closest("fieldset");
  if (!validarModalidad()) {
    const mensaje = "Elige una modalidad: presencial o en línea.";
    document.getElementById("error-modalidad").textContent = mensaje;
    fieldsetModalidad.setAttribute("aria-invalid", "true");
    problemas.push({ campo: formulario.querySelector('input[name="modalidad"]'), mensaje });
  }

  const acepto = document.getElementById("acepto");
  if (!acepto.checked) {
    const mensaje = "Marca la casilla para confirmar que aceptas el aviso.";
    document.getElementById("error-acepto").textContent = mensaje;
    acepto.setAttribute("aria-invalid", "true");
    problemas.push({ campo: acepto, mensaje });
  }

  return problemas;
}

formulario.addEventListener("submit", (evento) => {
  evento.preventDefault();
  confirmacion.hidden = true;
  confirmacion.textContent = "";

  const problemas = validar();
  if (problemas.length > 0) {
    for (const problema of problemas) {
      const item = document.createElement("li");
      item.textContent = problema.mensaje;
      listaErrores.appendChild(item);
    }
    resumen.hidden = false;
    problemas[0].campo.focus();
    return;
  }

  const nombre = document.getElementById("nombre").value.trim();
  const taller = document.getElementById("taller").selectedOptions[0].textContent;
  confirmacion.textContent = `Inscripción de ejemplo confirmada para ${nombre} en el taller «${taller}». No se envió ningún dato.`;
  confirmacion.hidden = false;
  confirmacion.focus();
  formulario.reset();
});
```

### Paso 4: validar sintaxis y abrir la página

Comprueba el JavaScript y el HTML:

```sh
node --check validar.js && echo "JS OK"
tidy -qe inscripcion.html
```

`node --check` no ejecuta el script, solo revisa la sintaxis. `tidy -qe` muestra errores y avisos; debe haber **0 líneas con `Error:`** (los avisos por atributos ARIA o etiquetas HTML5 son frecuentes y no son errores de sintaxis; si tu versión marca algo como error, corrígelo). Si no tienes tidy, puedes subir el archivo al [validador del W3C](https://validator.w3.org/) o revisar la consola del navegador.

Sirve la página localmente para que el navegador se comporte como en un sitio real:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Abre `http://127.0.0.1:8000/inscripcion.html` en el navegador. Prueba tres situaciones:

1. Envía el formulario vacío: debe aparecer el resumen con cinco errores, el foco debe ir a «Nombre completo» y cada campo debe mostrar su mensaje en texto.
2. Corrige solo el nombre y envía: el foco debe ir al siguiente campo inválido y el resumen debe listar solo los errores pendientes.
3. Llena todo con datos inventados y envía: debe aparecer la confirmación, el foco pasa al mensaje de confirmación y el formulario se limpia; no debe viajar ninguna petición a un servidor externo.

Detén el servidor con `Ctrl+C` cuando termines.

### Paso 5: medir el contraste con un script

Crea `contraste.py` con la fórmula de luminancia relativa de WCAG y comprueba los pares de colores de tu página:

```python
"""Calcula la relación de contraste WCAG entre dos colores hexadecimales."""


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
        ("#F2F0EB", "#0B0B0C", "texto sobre fondo"),
        ("#F2F0EB", "#15151A", "texto sobre tarjeta"),
        ("#C7C7CE", "#15151A", "texto secundario sobre tarjeta"),
        ("#E0BC48", "#15151A", "enlace sobre tarjeta"),
        ("#FF9B91", "#15151A", "error sobre tarjeta"),
        ("#8A8A96", "#15151A", "borde de campo sobre tarjeta"),
        ("#0B0B0C", "#C9A227", "texto de botón sobre botón"),
    ]
    for frente, fondo, nombre in pares:
        r = contraste(frente, fondo)
        minimo = 3.0 if "borde" in nombre else 4.5
        veredicto = "cumple AA" if r >= minimo else "insuficiente"
        print(f"{nombre}: {frente} sobre {fondo} = {r:.2f}:1 ({veredicto})")
```

Ejecuta `python3 contraste.py`. La salida esperada es:

```text
texto sobre fondo: #F2F0EB sobre #0B0B0C = 17.27:1 (cumple AA)
texto sobre tarjeta: #F2F0EB sobre #15151A = 15.98:1 (cumple AA)
texto secundario sobre tarjeta: #C7C7CE sobre #15151A = 10.82:1 (cumple AA)
enlace sobre tarjeta: #E0BC48 sobre #15151A = 9.93:1 (cumple AA)
error sobre tarjeta: #FF9B91 sobre #15151A = 8.97:1 (cumple AA)
borde de campo sobre tarjeta: #8A8A96 sobre #15151A = 5.33:1 (cumple AA)
texto de botón sobre botón: #0B0B0C sobre #C9A227 = 8.13:1 (cumple AA)
```

Los criterios aplicados: 4.5:1 para texto normal (1.4.3) y 3:1 para el borde de los campos y el indicador de foco (1.4.11). El borde `#8A8A96` sobre la tarjeta `#15151A` da 5.33:1, por encima del mínimo. Si cambias un color, vuelve a ejecutar el script antes de dar por bueno el cambio; también puedes contrastar con el [Contrast Checker de WebAIM](https://webaim.org/resources/contrastchecker/).

### Paso 6: revisión manual de teclado, zoom y reflujo

Haz esta revisión en el navegador y anota lo que observas:

1. **Teclado:** recorre la página solo con `Tab` y `Shift+Tab`. Debe enfocarse primero el enlace «Saltar al contenido», luego el formulario en orden lógico y la tabla desplazable. El foco debe ser siempre visible (contorno dorado). Activa los botones de radio con flechas, la casilla con `Espacio` y el envío con `Enter`.
2. **Errores con teclado:** envía vacío; el foco debe moverse al primer campo inválido y el mensaje de error debe estar asociado (puedes inspeccionar `aria-describedby` en las herramientas de desarrollo).
3. **Zoom al 200 %:** en el menú del navegador amplía al 200 % (o usa `Ctrl` + `+`). El texto no debe cortarse ni superponerse y debe poder leerse sin desplazamiento horizontal de la página (la tabla puede desplazarse dentro de su contenedor).
4. **Ventana estrecha:** reduce el ancho a 320 px con las herramientas de desarrollo (modo responsive). El contenido debe refluir sin desplazamiento horizontal general; los botones y campos deben seguir siendo cómodos.
5. **Movimiento reducido:** activa `prefers-reduced-motion` en las herramientas del navegador (si están disponibles) o del sistema; las transiciones deben desactivarse.
6. **Lector de pantalla (si está disponible):** activa el lector de tu sistema (por ejemplo Orca en Linux, NVDA en Windows, VoiceOver en macOS) y recorre la página. Comprueba que se anuncian el idioma, los encabezados, la tabla y las etiquetas de cada campo. Si no tienes lector, indícalo como limitación de tu auditoría; no inventes que lo probaste.

### Paso 7: herramientas automáticas y evidencia de auditoría

Si puedes instalar extensiones o usar herramientas en línea, ejecuta WAVE o axe sobre la página servida en `127.0.0.1` (no envíes datos personales a servicios externos). Anota cuántos errores y alertas reporta y revisa cada uno: algunas alertas son avisos que requieren revisión humana. Compara lo que detecta la herramienta con lo que encontraste en la revisión manual.

Escribe un archivo `auditoria.md` con:

- Fecha y entorno (navegador, sistema, herramientas y versiones).
- Resultado de `node --check`, `tidy -qe` y `contraste.py`.
- Tabla de comprobaciones manuales: teclado, foco, zoom 200 %, 320 px, movimiento reducido, lector de pantalla (o por qué no se probó).
- Qué detectó WAVE/axe o por qué no se usó.
- Al menos dos problemas que hayas encontrado o mejorado y cómo los corregiste.
- Límites de tu auditoría: qué no probaste y qué haría falta para una evaluación completa.

## Evidencia que debes guardar

1. Los cuatro archivos: `inscripcion.html`, `estilos.css`, `validar.js` y `contraste.py`.
2. La salida de `node --check validar.js && echo "JS OK"` y de `tidy -qe inscripcion.html` sin líneas `Error:`.
3. La salida de `python3 contraste.py` con todos los pares en «cumple AA».
4. Capturas o descripción de los tres estados del formulario: vacío con errores, error parcial y confirmación sin envío.
5. La salida de la revisión manual de teclado, zoom y 320 px, y el resultado de WAVE/axe si lo usaste.
6. `auditoria.md` con evidencia y límites honestos.

Puedes guardar tu registro en [Laboratorios](laboratorios.html) o en [Mi aprendizaje](mi-aprendizaje.html); esos datos quedan solo en tu navegador.

## Cómo se evalúa

| Criterio | Puntos |
|---|---:|
| HTML semántico: idioma, un `h1`, encabezados jerárquicos, tabla con `caption` y `scope`, regiones y enlace de salto | 15 |
| Formulario accesible: etiquetas visibles asociadas, `fieldset`/`legend`, obligatoriedad en texto, errores textuales asociados y foco al primer error | 25 |
| Contraste medido con script: texto ≥ 4.5:1 y componentes/foco ≥ 3:1, con salida guardada | 15 |
| Teclado, foco visible, zoom 200 %, reflujo a 320 px y objetivos táctiles de 44 px | 15 |
| Validación automática (`node --check`, `tidy` 0 errores, WAVE/axe o justificación) y tres estados del formulario comprobados | 15 |
| `auditoria.md` con evidencia real, al menos dos mejoras y límites honestos | 10 |
| No se envían datos, no se usan datos reales y se declara lo que no se pudo probar | 5 |
| **Total** | **100** |

La rúbrica es de autoevaluación; se considera lograda con 70 o más puntos y las comprobaciones automáticas en verde. Si no puedes marcar un criterio con evidencia, no te des los puntos.

## Limpieza

Detén el servidor local si sigue corriendo y borra solo tu carpeta temporal tras comprobar la ruta:

```sh
cd /tmp
pwd
ls -d /tmp/practica-accesibilidad-web
rm -rf /tmp/practica-accesibilidad-web
[ -d /tmp/practica-accesibilidad-web ] && echo "Aún existe" || echo "Limpieza OK"
```

Si usaste una VM desechable, puedes apagarla. No borres nada fuera de la carpeta de práctica.

## Límites y honestidad

- Esta práctica evalúa una página estática pequeña; no cubre aplicaciones dinámicas completas, video, audio, PDF, autenticación ni flujos de pago.
- Pasar `tidy`, el script de contraste y una extensión automática **no** demuestra conformidad con WCAG: hay criterios que requieren revisión humana y pruebas con personas con discapacidad.
- La auditoría que escribas es una evaluación de aprendizaje, no una certificación legal ni profesional. Si el sitio fuera para una institución o servicio público, haría falta una evaluación completa y asesoría sobre las obligaciones legales aplicables.
- Los ejemplos se probaron en Firefox headless: al enviar vacío aparecen cinco errores y el foco va a «Nombre completo»; con un solo error de correo el foco va al correo; con datos válidos se muestra la confirmación sin enviar nada. La prueba con lector de pantalla, zoom y 320 px depende de tu navegador y debe hacerla cada estudiante.
- Si usas ayuda de otra persona o de una herramienta de IA, decláralo y asegúrate de poder explicar cada decisión de accesibilidad.

## Preguntas para seguir explorando

- ¿Cómo probarías el formulario con una persona que usa lector de pantalla y qué observarías?
- ¿Qué mensaje de error darías al campo «correo» si el valor está vacío frente a si tiene formato inválido?
- ¿Qué cambiarías en la página para que funcione sin JavaScript y siga siendo comprensible?
- ¿Cómo se aplica el criterio de contraste no textual a los botones de radio y a la casilla de verificación?
- ¿Qué diferencia hay entre una auditoría de accesibilidad, una prueba de usabilidad y una certificación legal?
