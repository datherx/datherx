---
titulo: Dos versiones tocan el mismo archivo: el mapa del sitio que perdió quince páginas
slug: dos-versiones-mismo-archivo
tipo: caso
disciplina: Software y web
tema: Conflictos entre copias de trabajo y archivos generados
nivel: intermedio
estado: experiencia
fecha_revision: 2026-12-13
proyecto: DatherX OS y DatherX Academia
version: 0.4.0 «Obsidiana» (en preparación) y Academia (13-12)
commit: 92603cb
resumen: La web del OS se estaba actualizando en una copia de trabajo vieja mientras Academia añadía páginas al mismo mapa del sitio. El archivo quedó con una URL donde la versión publicada tiene quince, y un script de actualización asumía que solo había una.
prerrequisitos:
  - Saber que un repositorio guarda versiones de archivos
  - Haber visto alguna vez un archivo XML o una lista de direcciones
fundamentos:
  - Un archivo generado por dos herramientas distintas se pelea consigo mismo
  - Trabajar en una copia vieja no da error; da una versión incompleta
  - Un script escrito cuando había un solo registro puede fallar en silencio cuando hay quince
  - Antes de publicar hay que comparar con la versión remota, no solo con la propia
relaciones:
  - evidencia_de:investigar-y-verificar
  - relacionado_con:orden-ejecucion-idioma
  - relacionado_con:academy-sin-backend
fuentes:
  - DatherX (2026-12-13) — Commit 92603cb, mapa del sitio con quince direcciones — https://github.com/datherx/datherx/commit/92603cb
  - DatherX (2026-12-13) — Commit dc8acdf, validación obligatoria antes de publicar — https://github.com/datherx/datherx/commit/dc8acdf
  - Archivo generado — web/sitemap.xml en la rama academy del repositorio
  - Archivo del repositorio — tools/actualiza-web.py (copia de trabajo del OS, sin publicar al 2026-12-13)
limites:
  - Este caso quedó abierto el 2026-12-13. Describe lo observado y la solución propuesta; no afirma que ya esté resuelto.
  - Los números (una URL frente a quince, siete commits de diferencia) son de ese día y cambian con cada publicación.
  - Los detalles de git y de GitHub Pages no se generalizan a otros sistemas sin revisar cómo guardan versiones.
  - No se publica ninguna ruta local ni credencial; solo nombres de archivo y commits del repositorio.
---

## Qué pertenece a DatherX y qué puedes llevarte

- **Contexto original (DatherX):** la web del sistema operativo se actualizaba en una copia de trabajo detenida en el tiempo, mientras Academia, en otra rama, agregaba páginas y reescribía el mapa del sitio.
- **Idea transferible:** cuando dos trabajos distintos escriben **el mismo archivo generado**, el resultado no depende de quién tuvo mejor intención, sino de qué copia se publique al final. Y si la copia es vieja, el archivo no sale con error: sale incompleto.

## Qué es un mapa del sitio y por qué importa

Un `sitemap.xml` es una lista de las direcciones de un sitio, pensada para que los buscadores sepan qué páginas existen. No cambia lo que ve una persona al entrar, pero sí lo que un buscador encuentra y vuelve a revisar.

En la web de DatherX, ese archivo lo genera un programa: `tools/genera-academy.py`. Cada vez que se añade una ficha, el programa lo reescribe con la portada, la visión y todas las fichas publicadas.

## Qué se observó

El 2026-12-13, al revisar el estado de la copia de trabajo del OS antes de continuar con la versión 0.4.0, apareció esto:

| Dónde | Direcciones en el mapa |
|---|---|
| Rama publicada (`origin/main`) | 15 |
| Copia de trabajo del OS | 1 |

La copia de trabajo estaba **siete commits atrás**: no tenía ninguno de los cambios de Academia. Su archivo no estaba «roto»; era el archivo correcto de una versión anterior, cuando el sitio todavía tenía una sola página. El problema es que, al commitear esa copia tal como estaba, el mapa habría vuelto a una sola dirección y las catorce páginas de Academia habrían desaparecido del mapa aunque siguieran existiendo y respondiendo.

## La parte que casi nadie mira

El script que actualiza la web del OS, `tools/actualiza-web.py`, hace un reemplazo para poner la fecha del día en el mapa:

```python
s = re.sub(r"<lastmod>[^<]*</lastmod>", f"<lastmod>{dia.isoformat()}</lastmod>", s)
```

Ese `re.sub` sin límite **reemplaza todas las apariciones**, no solo la primera. Funcionaba perfecto cuando el mapa tenía un solo registro. Con quince, habría puesto la misma fecha en las quince páginas, incluidas las fichas que no se tocaron ese día.

No es un error de sintaxis: el programa no se rompe. Es un programa que fue correcto para el mundo en que se escribió y dejó de serlo cuando el archivo creció. Ese tipo de fallo no avisa.

## La decisión propuesta (todavía sin ejecutar)

Antes de publicar la 0.4.0, la copia de trabajo tiene que **traer primero los siete commits de Academia** y luego aplicar sus propios cambios. El mapa no se resuelve eligiendo una de las dos versiones: se resuelve dejando que el generador lo reescriba con todas las fichas y comprobando que la fecha de la portada sea la correcta.

Además, el script del OS debería dejar de suponer cuántos registros hay. La forma sana es que la fecha solo se cambie en la entrada de la portada, o que el mapa lo genere un solo programa para todas las páginas.

Esto **no está hecho**. Al 2026-12-13 la copia sigue como se describió.

## Por qué importa fuera de Linux

- **En un trabajo escolar en equipo:** si dos personas editan el mismo documento desde copias distintas, la que se entregue al final define lo que existe. La otra no «falló»: simplemente no se entregó.
- **En un taller:** si dos personas anotan en la misma hoja de inventario y una usa una hoja vieja, el conteo final puede ser correcto en su hoja y falso en el almacén.
- **En biología (analogía limitada):** dos señales que escriben sobre el mismo proceso no se suman; la última en llegar define el estado. La analogía falla porque los sistemas vivos tienen memoria y compensación, cosa que un archivo de texto no tiene.

## Cómo comprobar lo aprendido

1. Abre el mapa publicado de un sitio que conozcas y cuenta cuántas direcciones tiene. Después busca una página del sitio que no aparezca en la lista: eso también enseña.
2. Explica con tus palabras qué significa que una copia de trabajo esté «siete commits atrás» sin usar la palabra «vieja». ¿Qué cambió y qué no?
3. Escribe un caso cotidiano donde dos personas actualicen la misma lista y una no se entera de lo que hizo la otra. Indica cómo lo detectarías antes de entregar.

## Preguntas para seguir explorando

- ¿Conviene que los archivos generados se guarden en el repositorio o que se generen al publicar?
- ¿Qué comprobación automática habría avisado de este problema **antes** de publicar?
- Si dos programas pueden escribir el mismo archivo, ¿quién debería tener la última palabra y por qué?
