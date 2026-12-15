---
titulo: Música, ondas y proporciones: por qué una octava es el doble
slug: musica-ondas-y-proporciones
tipo: conexion
origen: Música
destino: Física (acústica) y matemáticas
disciplina: Física
tema: Frecuencia, proporciones e intervalos musicales
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-13
resumen: Cómo una idea musical (la octava) se explica con una proporción matemática (2:1) y una magnitud física (la frecuencia), y por qué el sistema de afinación moderno no usa proporciones exactas.
prerrequisitos:
  - Conocer qué es una fracción y qué es una razón
  - Saber que el sonido es una vibración que se propaga
fundamentos:
  - El sonido es una onda longitudinal con frecuencia, longitud de onda y rapidez
  - La rapidez, la frecuencia y la longitud de onda se relacionan con v = f·λ
  - Una octava corresponde a duplicar la frecuencia
  - Al encadenar intervalos, las proporciones se multiplican, no se suman
  - La afinación moderna (temperamento igual) divide la octava en 12 pasos iguales en proporción, no en frecuencia
relaciones:
  - analogia_con:pulso-compas-y-subdivision
  - prerrequisito:razones-y-fracciones-equivalentes
  - fundamenta:investigar-y-verificar
fuentes:
  - OpenStax College Physics 2e (2022) — «17.2 Speed of Sound, Frequency, and Wavelength» — https://openstax.org/books/college-physics-2e/pages/17-2-speed-of-sound-frequency-and-wavelength
  - OpenStax College Physics 2e (2022) — «17.1 Sound» — https://openstax.org/books/college-physics-2e/pages/17-1-sound
  - Abbott, Understanding Sound (Physics LibreTexts) — «2.4 Musical intervals and temperament» — https://phys.libretexts.org/Bookshelves/Waves_and_Acoustics/Understanding_Sound_(Abbot)/02%3A_Perception_of_sound/2.04%3A_Musical_intervals_and_temperament
  - Forinash y Christian, Sound: An Interactive eBook (Physics LibreTexts) — «14.1.1 The Pythagorean Scale» — https://phys.libretexts.org/Bookshelves/Waves_and_Acoustics/Sound_-_An_Interactive_eBook_(Forinash_and_Christian)/14%3A_Musical_Scales/14.01%3A_Musical_Scales/14.1.01%3A_The_Pythagorean_Scale
limites:
  - Explica la relación entre frecuencia e intervalos en la tradición occidental. No afirma que las mismas proporciones definan la música de otras culturas.
  - No cubre timbre, armonía, ritmo, psicoacústica ni acústica de salas; cada uno es un tema aparte.
  - Las fórmulas describen casos ideales (aire a una temperatura dada, cuerda ideal). Un instrumento real tiene resonancias, materiales e imperfecciones.
  - El temperamento igual es una convención histórica, no una verdad física; hay otros sistemas de afinación y siguen usándose.
  - No se abordan niveles de volumen, audición ni protección auditiva; esta ficha no evalúa salud.
---

## Qué ilumina esta conexión

Una idea que en música se aprende de oído —«esta nota es la misma, pero más aguda»— tiene una explicación medible: la frecuencia se duplicó. Una idea que en matemáticas se aprende como fracción —`2/1`— describe exactamente esa relación. Y una idea de física —una onda con frecuencia y longitud de onda— explica por qué el doble de frecuencia ocupa la mitad de espacio en el aire.

Ninguna de las tres sustituye a las otras. La música aporta el fenómeno perceptible; la física, la magnitud medible; las matemáticas, la estructura que permite comparar y predecir.

## La cadena de hechos

1. **El sonido es una onda.** En el aire es una onda longitudinal: zonas de mayor y menor presión que se propagan desde la fuente. Su frecuencia `f` es cuántas veces por segundo se repite el patrón.
2. **La rapidez, la frecuencia y la longitud de onda se relacionan:**

```
v = f · λ
```

   donde `v` es la rapidez del sonido, `f` la frecuencia y `λ` la longitud de onda. La misma relación vale para todas las ondas, no solo el sonido.
3. **La rapidez del sonido en el aire depende de la temperatura.** A 0 °C es de unos 331 m/s; a 20 °C, de unos 343 m/s. Varía poco con la frecuencia en el rango audible.
4. **El oído humano percibe aproximadamente de 20 Hz a 20 000 Hz.** La percepción de la frecuencia se llama altura o tono.
5. **Una octava corresponde a duplicar la frecuencia.** Si una nota vibra a 220 Hz, la misma nota una octava arriba vibra a 440 Hz, y dos octavas arriba a 880 Hz.

Ese último punto es el puente: la octava es la proporción `2:1`.

## Las proporciones se multiplican

Aquí es donde la música obliga a pensar con cuidado. Al **sumar** intervalos no se suman las proporciones: se multiplican.

Si subes una octava, multiplicas por 2. Si subes otra octava, multiplicas otra vez por 2, y el total es `2 · 2 = 4`. Tres octavas son `2³ = 8`: la frecuencia se multiplica por ocho, no por seis.

```
octava        ×2
dos octavas   ×2·2 = ×4
tres octavas  ×2·2·2 = ×8
```

Es la misma regla de los exponentes que aparece al multiplicar fracciones equivalentes: factores iguales se acumulan. Por eso los intervalos se miden en una escala multiplicativa y no en una suma de hercios.

## El problema que resolvió el temperamento igual

Una quinta perfecta tiene una proporción de `3:2`, es decir, multiplicar por 1,5. La octava es `2:1`. El sistema pitagórico construye las notas encadenando quintas, y funciona bien mientras no cambies de tonalidad.

El problema: si divides la octava en doce semitonos **iguales en proporción**, cada semitono debe multiplicar la frecuencia por el mismo factor `r`. Doce semitonos deben dar una octava:

```
r¹² = 2   →   r = 2^(1/12) ≈ 1,05946
```

Ese número no es exacto ni bonito: es irracional. Y una quinta de siete semitonos en este sistema vale:

```
2^(7/12) ≈ 1,4983
```

mientras que la quinta «pura» vale `1,5`. La diferencia es de alrededor de 2 cents (un cent es la centésima parte de un semitono). Es tan pequeña que casi nadie la nota al escuchar, pero se acumula si comparas muchas notas.

El temperamento igual no es «el correcto»: es un **acuerdo** que permite tocar en cualquier tonalidad sin reafinar el instrumento. Otros sistemas, como la entonación justa, conservan proporciones exactas como `3:2` pero pierden esa libertad.

## Cómo comprobarlo con una calculadora

No necesitas instrumentos. Con una calculadora común:

1. Empieza en **440 Hz** (la nota La).
2. Súbele una octava: `440 · 2 = 880`. Es la misma nota, más aguda.
3. Súbele una quinta en temperamento igual: `440 · 2^(7/12) ≈ 659,26`. Esa es la nota Mi.
4. Compara con la quinta pura: `440 · 1,5 = 660`. La diferencia es de menos de un hercio.
5. Calcula la longitud de onda del La de 440 Hz en aire a 20 °C: `λ = 343 / 440 ≈ 0,78 m`. La del La de 880 Hz es la mitad, `≈ 0,39 m`.

Si el paso 5 te sorprende, ahí está la física: al duplicar la frecuencia, la onda ocupa la mitad de espacio porque la rapidez del sonido en el aire es prácticamente la misma para ambas.

## Dónde deja de ser válida la analogía

La conexión entre música y matemáticas se rompe si se usa mal:

- **No toda la música usa estas proporciones.** Son la base de la tradición escrita occidental; otras tradiciones afinan y organizan las alturas de otra manera.
- **Una proporción exacta no garantiza que suene «mejor».** La percepción depende de la cultura, el instrumento y el contexto. Decir «3:2 es objetivamente más bello» es una afirmación estética disfrazada de matemática.
- **La frecuencia no es la nota.** Dos sonidos con la misma frecuencia pueden sonar distintos por su timbre, que depende de los armónicos y del envolvente, no de `f`.
- **El modelo de onda ideal no describe una sala.** Rebotes, resonancias y ruido cambian lo que se escucha aunque las fórmulas sigan siendo correctas para la fuente.

## Cómo comprobar lo aprendido

1. Calcula la frecuencia de la nota dos octavas arriba de 220 Hz. Explica qué operación hiciste y por qué no basta con sumar.
2. Si una cuerda produce 110 Hz y otra del mismo material y tensión produce 220 Hz, ¿qué relación tienen sus longitudes? Justifica con la relación entre frecuencia y longitud de onda.
3. Escucha una pieza y trata de identificar un salto de octava. Después explica qué le pasó a la frecuencia, no solo a la sensación.

## Preguntas para seguir explorando

- ¿Por qué doce semitonos y no diez o catorce?
- ¿Qué se gana y qué se pierde al cambiar de sistema de afinación?
- Si la rapidez del sonido cambia con la temperatura, ¿cambia la afinación de un instrumento de viento?
