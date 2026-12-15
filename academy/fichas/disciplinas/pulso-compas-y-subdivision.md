---
titulo: Pulso, compás y subdivisión: por qué 6/8 no es lo mismo que 3/4
slug: pulso-compas-y-subdivision
tipo: disciplina
disciplina: Música
tema: Métrica y compás en la notación occidental
nivel: inicial
estado: verificado
fecha_revision: 2026-12-13
resumen: Cómo se organiza el tiempo en la notación musical occidental, por qué el número de arriba del compás no lo dice todo, y cómo comprobarlo contando y marcando el pulso sin instrumentos.
prerrequisitos:
  - Saber contar del 1 al 12
  - No hace falta saber leer partituras ni tocar un instrumento
fundamentos:
  - El pulso es la referencia sobre la que se mide el tiempo
  - El compás agrupa pulsos; la subdivisión parte cada pulso
  - El número de arriba indica la agrupación; el de abajo, qué figura cuenta
  - Dos compases distintos pueden tener el mismo número de corcheas
relaciones:
  - fundamenta:investigar-y-verificar
  - relacionado_con:coordinacion-kernel-corazon
fuentes:
  - Open Music Theory, versión 2 (2023) — «Simple Meter and Time Signatures», Mark Gotham, Chelsey Hamm y Kris Shaffer — https://viva.pressbooks.pub/openmusictheory/chapter/simple-meter-and-time-signatures/
  - Open Music Theory, versión 2 (2023) — «Compound Meter and Time Signatures», Mark Gotham y Chelsey Hamm — https://viva.pressbooks.pub/openmusictheory/chapter/compound-meters-and-time-signatures/
  - Open Music Theory, versión 2 (2023) — «Notating Rhythm», Mark Gotham, Chelsey Hamm y Bryn Hughes — https://viva.pressbooks.pub/openmusictheory/chapter/notating-rhythm/
  - Open Music Theory, primera edición — «Meter and time signatures» — http://openmusictheory.github.io/meter.html (licencia CC BY-SA 4.0)
limites:
  - Cubre la métrica de la tradición escrita occidental (métrica regular simple y compuesta). No explica métricas asimétricas, amétricas ni polimetrías, que la misma fuente trata aparte.
  - No enseña a tocar, cantar ni afinar; describe cómo se organiza el tiempo, no cómo se interpreta una obra.
  - No afirma que esta forma de contar sea universal: otras tradiciones musicales organizan el tiempo de manera distinta y con otros nombres.
  - Las cifras y ejemplos provienen de las fuentes citadas y de la versión revisada el 2026-12-13.
---

## Qué pertenece a DatherX y qué puedes llevarte

- **Contexto original:** entender por qué dos compases con el mismo número total de corcheas se sienten distintos, y por qué «el número de arriba» no basta para describir un compás.
- **Idea transferable:** un mismo dato puede significar cosas distintas según la unidad que se toma como referencia. Antes de comparar dos casos hay que preguntar qué se está contando y con qué unidad.

## Qué es el pulso

Casi toda la música que escuchas tiene un **pulso**: una serie de golpes regulares que sirven de referencia, como el tic de un reloj. Cuando sigues una canción con el pie, normalmente estás marcando el pulso.

Sobre ese pulso se construyen dos cosas:

1. **Agrupación (hacia arriba):** los pulsos se agrupan en bloques de dos, tres o cuatro. Cada bloque es un **compás**.
2. **División (hacia abajo):** cada pulso se parte en partes iguales, normalmente dos o tres.

De esas dos decisiones salen los nombres de los compases:

| | Se divide en 2 | Se divide en 3 |
|---|---|---|
| **Grupos de 2** | simple duple (2/4) | compuesto duple (6/8) |
| **Grupos de 3** | simple triple (3/4) | compuesto triple (9/8) |
| **Grupos de 4** | simple cuádruple (4/4) | compuesto cuádruple (12/8) |

## Lo que dice y lo que no dice el número de arriba

En un compás escrito como `6/8` o `3/4`, el número de arriba indica **solo** la agrupación:

- `2`, `3` y `4` corresponden a compases simples.
- `6`, `9` y `12` corresponden a compases compuestos.

El número de abajo cambia de significado según el tipo:

- En un compás **simple**, indica qué figura vale un pulso. En `3/4`, la negra vale un pulso.
- En un compás **compuesto**, indica qué figura vale **una subdivisión** del pulso. En `6/8`, la corchea es la subdivisión; el pulso es la negra con puntillo, que dura tres corcheas.

Por eso `6/8` y `3/4` no son intercambiables aunque sumen lo mismo: los dos caben en seis corcheas por compás, pero uno se siente en dos pulsos de tres y el otro en tres pulsos de dos.

```
3/4:  [1] [2] [3]        cada pulso = 2 corcheas
6/8:  [1 . .] [2 . .]    cada pulso = 3 corcheas
```

## Cómo comprobarlo sin instrumentos

No necesitas partitura ni metrónomo para notar la diferencia. Haz esto:

1. Elige un pulso cómodo y cuenta en voz alta: «1, 2, 3, 1, 2, 3…». Marca cada número con un golpe en la mesa.
2. Entre golpe y golpe, di dos sílabas iguales: «1-y, 2-y, 3-y». Eso es una división en dos: se siente como un compás simple de tres pulsos.
3. Ahora cuenta en dos y di tres sílabas entre golpes: «1-y-a, 2-y-a». Eso es una división en tres: se siente como un compás compuesto de dos pulsos.
4. Compara las dos sensaciones. Los dos ejemplos usan seis subdivisiones por ciclo, pero ninguno se siente igual.

Si quieres un caso conocido, la propia fuente propone estos: «The Stars and Stripes Forever» de Sousa para el compás simple duple, el «Minueto en fa mayor» K. 2 de Mozart para el simple triple, «Formation» de Beyoncé para el simple cuádruple, «Godzilla» de Kesha para el compuesto duple, el minueto de la Sonata n.º 42 en sol mayor de Haydn para el compuesto triple, y «Exogenesis: Symphony Part III» de Muse para el compuesto cuádruple.

## La analogía y su límite

Decir que el compás es «como los compases de un reloj» ayuda a entender la agrupación regular. Pero la analogía falla en dos puntos:

- Un reloj no tiene acentos: todos sus tics son iguales. En música, el primer pulso de cada grupo suele sentirse más fuerte.
- Un reloj no admite subdivisiones distintas según la pieza. La métrica musical cambia de una obra a otra, y a veces dentro de la misma obra.

La analogía sirve para entrar; no sustituye entender agrupación, división y unidad de referencia.

## Por qué esto se parece a otros problemas

En un sistema operativo, dos tareas pueden ejecutarse «al mismo tiempo» sin compartir la misma unidad de tiempo: una puede avanzar por interrupciones y otra por ciclos de reloj. Comparar solo el número total de operaciones no dice cómo se agrupan ni con qué frecuencia ocurren.

Es la misma trampa que con `6/8` y `3/4`: **un total igual no implica una estructura igual**. La conexión es conceptual; no afirma que un compás sea un planificador de procesos. Si se lleva demasiado lejos, deja de explicar y empieza a inventar.

## Lo que esta ficha no resuelve

- No te enseña a leer una partitura completa.
- No cubre compases irregulares como `7/8`, ni cambios de compás dentro de una obra.
- No dice qué compás «debería» llevar una canción que estés componiendo.

## Cómo comprobar lo aprendido

1. Sin mirar la tabla, explica con tus palabras qué indica el número de arriba y qué indica el de abajo en un compás simple y en uno compuesto.
2. Marca con la mano un ciclo de dos pulsos con división en tres, y luego uno de tres pulsos con división en dos. Describe la diferencia sin usar la palabra «compás».
3. Toma una canción que conozcas y decide si su pulso se agrupa en dos, tres o cuatro. Después trata de identificar si cada pulso se divide en dos o en tres. Anota tu conclusión y en qué te basaste.

## Preguntas para seguir explorando

- ¿Por qué `6/8` se escribe con un `6` si el pulso real son dos golpes?
- ¿Qué tendría que pasar para que un compás de `7/8` se sintiera regular?
- Si dos piezas tienen el mismo número de corcheas por compás, ¿qué otras cosas habría que comparar para saber si se parecen?
