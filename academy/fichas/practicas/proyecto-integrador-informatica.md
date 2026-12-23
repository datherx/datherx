---
titulo: "Proyecto integrador de Informática — sistema local completo con calidad verificable"
slug: proyecto-integrador-informatica
tipo: practica
disciplina: Informática
tema: Proyecto final integrador: requisitos, diseño, código, pruebas, documentación, CI, accesibilidad, seguridad y ética
nivel: profundo
estado: verificado
fecha_revision: 2026-12-22
resumen: Proyecto final del piloto de Informática para construir, en una VM o entorno aislado, un sistema local completo de gestión de talleres y reservas (CLI o web local) con requisitos verificables, diseño documentado, validación estricta, SQLite, pruebas automatizadas, documentación, integración continua, accesibilidad si es web, licencia y presentación con rúbrica.
prerrequisitos:
  - Haber leído Ingeniería de software, Pruebas de software, Documentación y colaboración y Compilación, despliegue y CI
  - Haber leído HCI y accesibilidad y Ética, licencias y profesión; Seguridad en sistemas para el manejo de datos y permisos
  - Haber completado el Proyecto de Nivel 3 o demostrar experiencia equivalente con SQLite, HTTP local, pruebas y Git
  - Tener Python 3.8 o superior, Git, un editor, y tidy, node y un navegador si eliges la opción web
fundamentos:
  - Un requisito se puede verificar con una prueba o una observación documentada
  - Separar dominio, persistencia e interfaz permite probar y cambiar cada parte sin romper las demás
  - SQLite con restricciones y transacciones protege la integridad de los datos
  - Una suite de pruebas unitarias, de integración y de sistema es la red de seguridad del proyecto
  - La accesibilidad y la seguridad son requisitos, no extras al final
  - Documentación, versiones, licencia y una presentación honesta hacen que el trabajo sea evaluable y mantenible
relaciones:
  - parte_de:informatica-mapa
  - prerrequisito:ingenieria-de-software
  - prerrequisito:pruebas-de-software
  - prerrequisito:documentacion-y-colaboracion
  - prerrequisito:compilacion-despliegue-y-ci
  - prerrequisito:hci-y-accesibilidad
  - prerrequisito:etica-licencias-y-profesion
  - prerrequisito:seguridad-en-sistemas
  - prerrequisito:control-de-versiones
  - aplicacion_de:ingenieria-de-software
  - aplicacion_de:pruebas-de-software
  - aplicacion_de:documentacion-y-colaboracion
  - aplicacion_de:compilacion-despliegue-y-ci
  - aplicacion_de:hci-y-accesibilidad
  - aplicacion_de:etica-licencias-y-profesion
  - relacionado_con:proyecto-nivel-1
  - relacionado_con:proyecto-nivel-2
  - relacionado_con:proyecto-nivel-3
  - relacionado_con:practica-pruebas-unitarias
  - relacionado_con:practica-accesibilidad-web
  - relacionado_con:inteligencia-artificial-fundamentos
  - relacionado_con:graficos-e-interaccion
fuentes:
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Software Engineering — https://csed.acm.org/software-engineering/
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Society, Ethics, and Professionalism — https://csed.acm.org/society-ethics-and-professionalism/
  - IEEE Computer Society — «Software Engineering Body of Knowledge (SWEBOK)» — https://www.computer.org/education/bodies-of-knowledge/software-engineering
  - Beck et al. (2001) — «Manifiesto por el Desarrollo Ágil de Software» — https://agilemanifesto.org/iso/es/manifesto.html
  - Chacon y Straub — Pro Git (2.ª edición) — https://git-scm.com/book/es/v2
  - Diátaxis — «A systematic framework for technical documentation» — https://diataxis.fr/
  - Semantic Versioning — «Versionado Semántico 2.0.0» — https://semver.org/lang/es/
  - Keep a Changelog — https://keepachangelog.com/es-ES/1.1.0/
  - W3C — «WCAG 2.2 Quick Reference» — https://www.w3.org/WAI/WCAG22/quickref/
  - W3C — «Forms Tutorial» — https://www.w3.org/WAI/tutorials/forms/
  - W3C — «The W3C Markup Validation Service» — https://validator.w3.org/
  - MDN Web Docs — «Accesibilidad» — https://developer.mozilla.org/es/docs/Web/Accessibility
  - The Twelve-Factor App — https://12factor.net/es/
  - Reproducible Builds — «Reproducible builds» — https://reproducible-builds.org/
  - SLSA — «Supply-chain Levels for Software Artifacts» — https://slsa.dev/
  - GitHub Docs — «Security hardening for GitHub Actions» — https://docs.github.com/es/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions
  - Python Software Foundation — «unittest — Unit testing framework» — https://docs.python.org/es/3/library/unittest.html
  - Python Software Foundation — «sqlite3 — DB-API 2.0 interface for SQLite databases» — https://docs.python.org/es/3/library/sqlite3.html
  - Open Source Initiative — «The Open Source Definition» — https://opensource.org/osd
  - Free Software Foundation — «Preguntas frecuentes sobre la Licencia Pública General de GNU (GPL)» — https://www.gnu.org/licenses/gpl-faq.es.html
  - Association for Computing Machinery — «ACM Code of Ethics and Professional Conduct» — https://www.acm.org/code-of-ethics
limites:
  - Proyecto de bajo riesgo: se realiza en una VM, contenedor o carpeta temporal con datos inventados; no usa datos personales reales, no se publica en internet y no conecta con servicios externos.
  - Si eliges la opción web, el servicio escucha solo en 127.0.0.1; no incluye autenticación, TLS ni protección para redes compartidas y no sirve para producción.
  - SQLite es local a una máquina; no hay replicación, respaldo automático ni varios nodos. El proyecto es de una sola persona o equipo pequeño y no cubre infraestructura en la nube.
  - La rúbrica es de autoevaluación y no otorga una calificación oficial ni certifica competencia profesional; requiere revisión por una persona competente y todavía no se ha aplicado a estudiantes.
  - Si usas ayuda de otra persona o de una herramienta de IA, debes declararla en `entrega.md` y poder explicar y sostener cada parte del trabajo.
---

## El proyecto

Construir **Agenda de talleres**, un sistema local para administrar talleres comunitarios inventados y sus reservas. Debes elegir **una** de dos opciones y cumplir el mismo núcleo de reglas:

- **Opción A — CLI:** un programa `agenda.py` en Python que se maneja desde la terminal con subcomandos y guarda los datos en SQLite.
- **Opción B — Web local:** el mismo núcleo y persistencia, más un servicio HTTP que escucha solo en `127.0.0.1`, una API JSON y una interfaz web estática accesible para listar talleres, reservar y cancelar.

El propósito es integrar todo el piloto de Informática: requisitos verificables, diseño con responsabilidades separadas, código legible, validación estricta, SQLite, pruebas automatizadas, documentación, control de versiones, integración continua, accesibilidad (si es web), seguridad, licencia y una presentación honesta de resultados y límites. No se evalúa solo que el caso feliz funcione: se evalúa la calidad del proceso y la evidencia.

## Qué demuestra cada opción

| Aspecto | Opción A (CLI) | Opción B (Web local) |
|---|---|---|
| Núcleo y SQLite | Obligatorio | Obligatorio |
| Interfaz | Subcomandos con `argparse` y salida JSON | API HTTP + página accesible en el navegador |
| Pruebas de sistema | `subprocess` ejecutando `agenda.py` | `subprocess` del servidor y peticiones HTTP locales |
| Accesibilidad | Usabilidad de terminal: ayuda clara, errores en texto, códigos de salida | WCAG AA básico: etiquetas, teclado, foco, contraste, reflujo |
| Riesgo adicional | Bajo | Bajo, si se mantiene en `127.0.0.1` y sin datos reales |
| Tiempo orientativo | 25–35 horas | 35–45 horas |

La opción web agrega más trabajo; no elijas la más ambiciosa si no vas a poder terminar con calidad. Un CLI muy bien probado y documentado vale más que una web a medias.

## Materiales y entorno

- Una VM Linux o contenedor desechable con Python 3.8 o superior, Git y un editor.
- Si eliges la web: un navegador actual, `node` y `tidy` si están disponibles.
- Para la integración continua: un archivo de workflow local; si publicas el repositorio en un hospedador, puedes ejecutarlo, pero no es obligatorio publicar. No uses credenciales ni secretos.
- **Nivel de riesgo: bajo.** Trabaja en `/tmp/proyecto-integrador` o en una carpeta de tu VM, sin `sudo`, sin datos reales, sin cuentas personales y sin publicar el sitio en internet.

Prepara el espacio e inicializa Git con identidad local de ejemplo:

```sh
python3 --version
git --version
mkdir -p /tmp/proyecto-integrador
cd /tmp/proyecto-integrador
pwd
git init -b main
git config user.name "Estudiante Prueba"
git config user.email "estudiante@example.invalid"
```

Si `pwd` no muestra `/tmp/proyecto-integrador`, detente y revisa. No uses `git config --global` si compartes la máquina.

## Requisitos funcionales mínimos

Estas reglas aplican a ambas opciones. Los nombres de campos y rutas son un contrato mínimo; puedes agregar más, pero no quitar ni cambiar el comportamiento de lo indicado.

### Dominio

- **Taller:** `id` entero asignado por el sistema; `titulo` de 3 a 80 caracteres, sin caracteres de control; `fecha` válida en formato `AAAA-MM-DD`; `cupo` entero entre 1 y 40; `lugar` de 3 a 80 caracteres, sin caracteres de control.
- **Reserva:** `id` entero asignado por el sistema; `taller_id` existente; `nombre` de 2 a 80 caracteres; `correo` de 6 a 120 caracteres con formato básico de correo (una `@` y un punto después); `estado` `activa` o `cancelada`.
- **Crear reserva:** solo si el taller existe, la reserva no duplica una reserva `activa` del mismo correo en el mismo taller y queda cupo disponible. El cupo disponible es `cupo - reservas activas`.
- **Cancelar reserva:** una reserva `activa` pasa a `cancelada` y libera su lugar; cancelar una reserva inexistente es un error de «no encontrada»; cancelar una ya cancelada es un error de «conflicto».
- **Consulta:** listar talleres con su `cupo_disponible` y listar las reservas de un taller (activas y canceladas, indicando el estado).
- **Datos inventados:** usa nombres como `Ana Prueba`, correos `@example.invalid` y fechas de ejemplo; no pidas ni guardes datos de personas reales.

### Persistencia

- SQLite en un archivo `agenda.db` dentro del directorio de datos indicado.
- Restricciones `CHECK`, `FOREIGN KEY` activada con `PRAGMA foreign_keys = ON` y transacciones para crear y cancelar reservas.
- Operaciones parametrizadas (marcadores `?`), nunca concatenación de SQL con entradas.
- Permisos `700` para el directorio de datos y `600` para la base; si la base no existe, se crea con permisos restrictivos (por ejemplo, `umask` o `chmod`).
- Los datos sobreviven al reinicio del programa: crear, cerrar y volver a abrir conserva talleres y reservas.

### Opción A — contrato de la CLI

```sh
python3 agenda.py --db DATOS/agenda.db taller-crear --titulo "Cuento breve" --fecha 2027-03-10 --cupo 12 --lugar "Biblioteca"
python3 agenda.py --db DATOS/agenda.db listar-talleres
python3 agenda.py --db DATOS/agenda.db reservar --taller 1 --nombre "Ana Prueba" --correo ana@example.invalid
python3 agenda.py --db DATOS/agenda.db listar-reservas --taller 1
python3 agenda.py --db DATOS/agenda.db cancelar --reserva 1
```

- En caso de éxito, imprime un objeto JSON en la salida estándar (por ejemplo, `{"id": 1, ...}` o la lista consultada) y devuelve código `0`.
- En errores de validación, taller o reserva inexistente, duplicado o cupo lleno, imprime un mensaje claro que empieza con `error:` en la salida de error y devuelve código `2`. No muestres trazas de Python.
- `--help` y la ayuda de cada subcomando explican las opciones y un ejemplo.

### Opción B — contrato del servicio web local

- Arranque: `python3 servidor.py --db DATOS/agenda.db --puerto 0` escucha siempre en `127.0.0.1`. Si el puerto es `0`, el sistema elige uno libre; al iniciar imprime `Servicio en http://127.0.0.1:PUERTO` con el puerto real y vacía el búfer.
- La página principal `/` se sirve desde `web/` (HTML, CSS y JavaScript estáticos propios, sin bibliotecas externas ni peticiones a terceros).
- API JSON con `Content-Type: application/json; charset=utf-8` en solicitudes y respuestas, cuerpo máximo de 16 KiB y rechazo de `Content-Type` incorrecto con `415`:

| Método y ruta | Entrada | Éxito | Errores |
|---|---|---|---|
| `GET /salud` | — | `200 {"estado":"ok"}` | — |
| `GET /talleres` | — | `200` lista de talleres con `cupo_disponible` | — |
| `POST /talleres` | JSON con `titulo`, `fecha`, `cupo`, `lugar` | `201` taller creado | `400` validación, `413` cuerpo grande |
| `GET /reservas?taller=ID` | ID de taller | `200` lista de reservas del taller | `400` ID inválido, `404` taller inexistente |
| `POST /reservas` | JSON con `taller_id`, `nombre`, `correo` | `201` reserva activa | `400` validación, `404` taller inexistente, `409` duplicado o sin cupo |
| `DELETE /reservas/ID` | ID de reserva | `200` reserva cancelada | `400` ID inválido, `404` inexistente, `409` ya cancelada |

- Las respuestas de error usan JSON con una forma consistente, por ejemplo `{"error": "mensaje claro"}`. No devuelvas trazas internas.
- La interfaz web permite listar talleres con su cupo disponible, crear una reserva mediante un formulario accesible y cancelar una reserva activa. Debe cumplir los criterios esenciales de [Práctica — accesibilidad web](practica-accesibilidad-web.html): HTML semántico, etiquetas visibles, errores en texto, teclado, foco visible, contraste medido ≥ 4.5:1 para texto y ≥ 3:1 para componentes, reflujo a 320 px sin desplazamiento horizontal general y respeto por `prefers-reduced-motion` si hay animaciones. El texto dinámico se inserta con `textContent` o escape adecuado, nunca concatenando HTML con datos del usuario.
- El servidor debe servir solo archivos dentro de `web/` y rechazar rutas con `..` o fuera de esa carpeta.

## Requisitos de calidad

### Pruebas

- Una suite automatizada ejecutable con un solo comando (`make probar` o el comando documentado en el README) que termina en verde y devuelve código `0`.
- **Mínimo 28 comprobaciones** distribuidas así (puedes tener más):
  - Al menos 8 unitarias del dominio: validaciones de títulos, fechas, cupos, nombres, correos y reglas de cancelación.
  - Al menos 10 de integración o dominio con SQLite: persistencia, restricciones, transacción de reserva, cupo lleno, duplicado, cancelación que libera lugar y reapertura de la base.
  - Al menos 8 de sistema: `subprocess` para la CLI o peticiones HTTP reales al servidor en un puerto libre para la web, incluyendo errores `400`/`404`/`409` y al menos un `delete` o `cancelar`.
  - Al menos 2 de regresión: reproduce un fallo real que encontraste durante el desarrollo (o un fallo que introduzcas a propósito y documentes), con una prueba que falla antes de corregir y pasa después; deja evidencia en `entrega.md` o en la bitácora de commits.
- Las pruebas usan directorios temporales, puertos libres y datos inventados; no dependen de la red ni del orden de ejecución. Si usan fechas, no dependen del día real.
- Si eliges la web, la suite o `make validar` debe comprobar también `node --check` del JavaScript, `tidy -qe` del HTML con 0 errores y la salida del script de contraste; las pruebas manuales de teclado, zoom y 320 px se documentan en la auditoría.

### Documentación

El repositorio debe incluir, como mínimo:

- `README.md`: qué hace, estado, requisitos, instalación o preparación, uso con ejemplos reales, cómo ejecutar las pruebas, estructura, límites y licencia.
- `docs/requisitos.md`: tabla de requisitos con identificador, requisito, criterio de aceptación, prueba que lo demuestra y estado; apartado de fuera de alcance.
- `docs/decisiones.md`: al menos tres registros de decisión (ADR) breves: contexto, decisión, alternativas y consecuencias. Por ejemplo, SQLite frente a archivos JSON, biblioteca estándar frente a dependencias, opción CLI frente a web.
- `docs/arquitectura.md`: módulos, responsabilidades, esquema de la base, flujo de una reserva y un diagrama sencillo (puede ser texto o SVG propio).
- `docs/presentacion.md`: guion de demostración de 5 minutos con comandos o pasos, qué problema resuelve, decisiones, pruebas, seguridad, accesibilidad si aplica, límites y trabajo futuro.
- `docs/auditoria.md` si eliges la web: evidencia de accesibilidad, teclado, zoom 200 %, 320 px, contraste y herramientas automáticas.
- `CHANGELOG.md` con al menos una versión registrada, `LICENSE` con el texto completo de la licencia elegida, `CREDITOS.md` con recursos de terceros (si los hay) y `entrega.md` con la autoevaluación, evidencia y declaración de ayuda externa o de IA.
- `herramientas/validar.py` o equivalente: script de validación que ejecute las comprobaciones del proyecto y devuelva código distinto de cero si algo falla.

### Git, versiones y CI

- Al menos 10 commits con mensajes claros y un tema por commit; usa una rama corta (`mejora/...`) y fusiónala a `main` para practicar el flujo de trabajo.
- Una etiqueta anotada de versión (`v0.1.0` o superior) y el `CHANGELOG.md` actualizado.
- Un `Makefile` (o justfile/script documentado) con objetivos `probar`, `validar` y `limpiar`; `limpiar` solo borra archivos generados.
- Un workflow de integración continua en `.github/workflows/validar.yml` aunque no lo ejecutes en un servidor: permisos mínimos (`contents: read`), versión fija de Python, pasos de pruebas y validación, sin secretos ni publicación automática. Si publicas el repositorio, el workflow debe correr en verde; si no, valida su YAML localmente y documenta que no se ejecutó en la plataforma.

Ejemplo de `Makefile` mínimo (las líneas de receta llevan tabulador, no espacios):

```makefile
.PHONY: probar validar limpiar

probar:
	python3 -m unittest discover -s pruebas -v

validar: probar
	python3 herramientas/validar.py

limpiar:
	rm -rf __pycache__ pruebas/__pycache__ .coverage htmlcov
```

### Seguridad, ética y licencia

- Escucha en `127.0.0.1` (web), permisos `700`/`600`, sin `sudo`, sin secretos ni credenciales en el repositorio, sin datos personales reales, sin dependencias externas innecesarias.
- Sin `eval`, sin ejecución de comandos desde entradas, sin concatenar SQL, sin HTML sin escapar; los errores no filtran rutas internas ni trazas.
- Elige una licencia explícita (por ejemplo GPL-3.0-or-later, MIT o Apache-2.0), incluye su texto en `LICENSE` y explica por qué la elegiste; revisa [Ética, licencias y profesión](etica-licencias-y-profesion.html). Si usas fuentes, iconos o fragmentos de terceros, documenta autor, fuente y licencia en `CREDITOS.md`.
- Si incorporas una función de recomendación o clasificación, aplica los límites de [Fundamentos de inteligencia artificial](inteligencia-artificial-fundamentos.html): datos inventados, métricas y límites documentados, sin decisiones de alto impacto. Si agregas una visualización o animación, sigue [Gráficos e interacción](graficos-e-interaccion.html) y no conviertas el gráfico en la única forma de acceder a la información.

## Plantillas útiles

### Tabla de requisitos

| ID | Requisito | Criterio de aceptación | Prueba | Estado |
|---|---|---|---|---|
| REQ-01 | Crear taller con cupo válido | Un cupo 0 o 41 se rechaza con error y no crea fila | `test_validacion.py::test_cupo` | Hecho |
| REQ-02 | Reservar con cupo disponible | La reserva queda `activa` y `cupo_disponible` baja en 1 | `test_sistema.py::test_reserva` | Hecho |
| REQ-03 | Evitar duplicados activos | Segunda reserva del mismo correo en el mismo taller devuelve conflicto | `test_integracion.py::test_duplicado` | Hecho |
| REQ-04 | Cancelar libera lugar | Cancelar una reserva activa permite una nueva reserva | `test_integracion.py::test_cancelar` | Hecho |
| REQ-05 | Persistencia | Cerrar y reabrir la base conserva talleres y reservas | `test_integracion.py::test_persistencia` | Hecho |

Agrega todos los requisitos que tu proyecto necesite y marca con honestidad los que estén en curso o no funcionen.

### Registro de decisión (ADR)

```markdown
## ADR-001: usar SQLite para la persistencia

**Contexto.** Proyecto local de una sola máquina, con pocas tablas y necesidad de integridad.
**Decisión.** Usar SQLite con restricciones CHECK, llave foránea y transacciones.
**Alternativas.** Archivos JSON (más simples, pero sin integridad referencial ni transacciones);
un servidor de base de datos (más instalación y operación de las necesarias).
**Consecuencias.** Fácil de probar y copiar; no hay concurrencia entre máquinas ni réplica;
las migraciones futuras deben planearse con respaldos.
```

### Contrato de pruebas

Documenta en tu README cómo correr las pruebas y qué salida esperar. Por ejemplo:

```sh
make probar
```

Debe ejecutar la suite completa en pocos segundos, sin red, y mostrar el resumen de pruebas en verde. Si una prueba requiere el navegador o herramientas externas, márcala como comprobación manual en `docs/auditoria.md` en lugar de fingir que es automática.

## Fases de trabajo

Trabaja en iteraciones cortas y deja un commit por fase o por tema. Si algo cambia, vuelve a la fase anterior y actualiza la documentación.

1. **Requisitos y alcance.** Escribe `docs/requisitos.md` con al menos 8 requisitos verificables (de ellos, al menos 5 funcionales y 2 no funcionales) y una lista de lo que queda fuera de alcance. Commit: `docs(requisitos): define alcance y criterios de aceptación`.
2. **Diseño y esqueleto.** Decide CLI o web, separa dominio, persistencia e interfaz, define el esquema SQLite y escribe `docs/decisiones.md` con al menos 3 ADR. Crea el `Makefile` y una prueba trivial que pase. Commit: `feat(estructura): crea esqueleto y decisiones de diseño`.
3. **Núcleo y persistencia.** Implementa las validaciones y operaciones de talleres y reservas con SQLite y pruebas unitarias e integración. Verifica permisos y transacciones. Commit: `feat(dominio): implementa talleres y reservas con SQLite`.
4. **Interfaz.** Implementa la CLI o la API y la página web accesible. Agrega pruebas de sistema con `subprocess` o peticiones HTTP locales. Commit: `feat(interfaz): añade CLI` o `feat(web): añade API y página accesible`.
5. **Calidad.** Revisa casos límite, escribe al menos 2 pruebas de regresión, mide cobertura si tienes la herramienta y corrige lo que encuentres. Revisa el código como si fuera de otra persona. Commit: `test(calidad): cubre límites y regresiones`.
6. **Documentación y entrega.** Completa `README.md`, `docs/arquitectura.md`, `docs/presentacion.md`, `CHANGELOG.md`, `LICENSE`, `CREDITOS.md`, `herramientas/validar.py` y el workflow de CI. Limpia archivos temporales y verifica `git status`. Commit: `docs(entrega): documenta uso, arquitectura y licencia`; crea la etiqueta `v0.1.0`.
7. **Auditoría y presentación.** Haz una demo de 5 minutos siguiendo `docs/presentacion.md`, ensaya mostrar un error de validación y una prueba fallando/corrigiendo si es posible, y completa `entrega.md` con la rúbrica autoevaluada y evidencia. Commit: `docs(entrega): agrega autoevaluación y evidencia`.

## Entregables

```text
proyecto-integrador/
├── README.md
├── Makefile
├── LICENSE
├── CREDITOS.md
├── CHANGELOG.md
├── entrega.md
├── agenda.py o servidor.py
├── nucleo/                  (módulos del dominio, persistencia o utilidades)
├── web/                     (solo opción web: HTML, CSS y JS propios)
├── pruebas/
├── herramientas/validar.py
├── docs/
│   ├── requisitos.md
│   ├── decisiones.md
│   ├── arquitectura.md
│   ├── presentacion.md
│   └── auditoria.md         (solo opción web)
└── .github/workflows/validar.yml
```

La estructura exacta puede variar, pero cualquier persona debe poder encontrar los documentos y ejecutar el proyecto siguiendo el README.

## Rúbrica de autoevaluación

| Criterio | Puntos |
|---|---:|
| Requisitos verificables con trazabilidad a pruebas, alcance y al menos 3 ADR con consecuencias | 15 |
| Funcionalidad completa del dominio (talleres, reservas, cancelación, cupo, duplicados) y validación estricta de entradas | 20 |
| Persistencia SQLite con restricciones, llaves, transacciones, parametrización y permisos `700`/`600`; escucha solo en `127.0.0.1` si es web | 15 |
| Suite de al menos 28 comprobaciones (unitarias, integración, sistema y 2 regresiones), determinista, en verde y con un solo comando | 20 |
| Documentación completa y verdadera (README, requisitos, arquitectura, presentación), Git con 10 commits y rama fusionada, versión etiquetada, CHANGELOG | 10 |
| `Makefile` funcional, `validar.py` y workflow de CI con permisos mínimos y sin secretos; construcción repetible | 5 |
| Accesibilidad web (tidy 0 errores, contraste, teclado, foco, 320 px, auditoría) u usabilidad de CLI (ayuda, errores claros, códigos de salida) | 10 |
| Licencia explícita y compatible, créditos, declaración honesta de ayuda de IA, límites declarados y presentación clara | 5 |
| **Total** | **100** |

Se considera terminado con **70 o más puntos**, todas las pruebas en verde y la entrega reproducible. Si no puedes marcar un criterio con evidencia, no te des los puntos; anota la evidencia que falta en `entrega.md`.

## Definición de terminado

- [ ] `make probar` (o el comando documentado) ejecuta al menos 28 comprobaciones y termina en verde sin red.
- [ ] Están implementadas las reglas de talleres, reservas, cupo, duplicados y cancelación; los errores devuelven mensajes claros y códigos correctos.
- [ ] La base SQLite tiene restricciones y llaves; los datos sobreviven al reinicio; los permisos son `700`/`600`.
- [ ] El README permite ejecutar el proyecto a otra persona sin preguntar; las salidas de ejemplo son reales.
- [ ] `docs/requisitos.md` enlaza cada requisito con al menos una prueba; `docs/decisiones.md` tiene 3 ADR.
- [ ] Hay 10 o más commits con mensajes claros, una rama fusionada, una etiqueta de versión y `CHANGELOG.md`.
- [ ] `.github/workflows/validar.yml` es YAML válido, sin secretos y con `permissions: contents: read`; si no se ejecutó en la plataforma, se indica.
- [ ] `herramientas/validar.py` devuelve código distinto de cero si una comprobación falla.
- [ ] Si es web: `tidy -qe` sin errores, contraste medido con script, teclado y foco comprobados, 320 px sin desborde general, `docs/auditoria.md` con evidencia y límites.
- [ ] Si es CLI: `--help` de todos los subcomandos es claro, los errores no muestran trazas y los códigos de salida son consistentes.
- [ ] `LICENSE` contiene el texto completo y es compatible con lo usado; `CREDITOS.md` documenta recursos de terceros.
- [ ] `entrega.md` incluye la rúbrica con evidencia, declaración de ayuda de IA o externa y límites del trabajo.
- [ ] No hay datos personales reales, credenciales, `sudo` ni publicación en internet; la limpieza está hecha.
- [ ] La presentación de 5 minutos se puede seguir con `docs/presentacion.md` y muestra también un error controlado.

## Cómo guardar y limpiar

Conserva el proyecto en tu VM o en una copia de la carpeta si quieres seguir mejorándolo. Si trabajaste en `/tmp/proyecto-integrador`, comprueba la ruta y detén cualquier servidor local antes de borrar:

```sh
cd /tmp
pwd
ls -d /tmp/proyecto-integrador
ss -ltn | grep -E '8000|8765|8787' || echo "puertos libres"
```

Solo si la ruta es exactamente `/tmp/proyecto-integrador`, ya guardaste tus evidencias y no hay servicios tuyos escuchando, puedes eliminarla con `rm -rf /tmp/proyecto-integrador`. Si tienes dudas, no borres.

## Límites y honestidad

- Este proyecto demuestra integración práctica de requisitos, diseño, código, pruebas, documentación, CI, accesibilidad o usabilidad CLI, seguridad y ética en un sistema local pequeño; no sustituye experiencia profesional supervisada ni una revisión competente.
- La opción web no tiene autenticación, TLS, límite de tasa ni protección para redes compartidas; debe quedarse en `127.0.0.1`. La opción CLI no es multiusuario ni concurrente entre máquinas.
- SQLite y los archivos locales no se respaldan automáticamente; si el proyecto creciera, harían falta respaldos, migraciones y estrategia de reversión.
- Una suite en verde, un validador y una auditoría de accesibilidad no demuestran ausencia de errores ni conformidad legal. Las pruebas con personas y la revisión por alguien competente siguen pendientes.
- Si usaste un asistente de IA para redactar código, pruebas o documentación, decláralo en `entrega.md`, verifica cada parte e intégrala solo si puedes explicarla y mantenerla.
- La rúbrica es de autoevaluación; no es una calificación oficial ni certifica competencia profesional.

## Preguntas para seguir explorando

- ¿Qué cambiarías en el diseño para manejar dos procesos escribiendo la misma base al mismo tiempo?
- ¿Cómo migrarías el esquema para añadir lista de espera sin perder reservas existentes?
- ¿Qué pruebas añadirías para una función de recomendación de talleres y cómo medirías sesgos?
- ¿Cómo expondrías la API a otro equipo de forma responsable (autenticación, TLS, límites, documentación)?
- ¿Qué parte del proyecto te costó más y qué harías distinto en una segunda iteración?
