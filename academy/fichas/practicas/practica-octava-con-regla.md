---
titulo: Práctica — comprobar una octava con una regla
slug: practica-octava-con-regla
tipo: practica
disciplina: Física
tema: Ondas estacionarias en una cuerda
nivel: inicial
estado: verificado
fecha_revision: 2026-12-13
resumen: Un experimento de mesa para comprobar que al reducir a la mitad la longitud vibrante de una cuerda su frecuencia se duplica, usando una regla y un instrumento de cuerda o una liga estirada.
prerrequisitos:
  - Saber dividir entre dos y calcular un porcentaje
  - Tener una regla y algo de cuerda: un instrumento de cuerda o una liga gruesa
fundamentos:
  - La frecuencia fundamental de una cuerda fija en ambos extremos es f = v / (2L)
  - Si la tensión y la cuerda no cambian, reducir L a la mitad duplica f
  - Una octava corresponde a duplicar la frecuencia
  - Una medición se juzga por su desviación respecto al valor esperado, no por si «se siente bien»
relaciones:
  - aplicacion_de:musica-ondas-y-proporciones
  - aplicacion_de:razones-y-fracciones-equivalentes
  - fundamenta:investigar-y-verificar
fuentes:
  - OpenStax College Physics 2e (2022) — «16.10 Superposition and Interference» — https://openstax.org/books/college-physics-2e/pages/16-10-superposition-and-interference
  - OpenStax University Physics Volume 1 (2023) — «16.6 Standing Waves and Resonance» — https://openstax.org/books/university-physics-volume-1/pages/16-6-standing-waves-and-resonance
  - Forinash y Christian, Sound: An Interactive eBook (Physics LibreTexts) — «14.1.1 The Pythagorean Scale» — https://phys.libretexts.org/Bookshelves/Waves_and_Acoustics/Sound_-_An_Interactive_eBook_(Forinash_and_Christian)/14%3A_Musical_Scales/14.01%3A_Musical_Scales/14.1.01%3A_The_Pythagorean_Scale
limites:
  - Esta práctica comprueba una relación física conocida; no descubre nada nuevo. Lo que varía es la calidad de tu medición.
  - Comparar dos notas de oído no es medir frecuencia. Con una regla verificas longitudes, no hercios.
  - Las cuerdas reales no son ideales: tienen rigidez, y al pisarlas cambias un poco la tensión. Por eso la octava real se desvía unos milímetros de la mitad exacta.
  - La diferencia entre una quinta temperada y una quinta pura es de unos 2 cents; en una cuerda de 65 cm son menos de 0,5 mm, así que una regla no alcanza para distinguirlas.
  - No desarmes el instrumento, no ajustes el alma ni tense la liga al límite. No uses recipientes de vidrio ni herramientas filosas.
---

## La hipótesis, escrita antes de empezar

Si una cuerda vibra con una frecuencia fundamental `f = v / (2L)`, y la tensión y la cuerda no cambian, entonces al reducir la longitud vibrante a la mitad la frecuencia debe duplicarse. Duplicar la frecuencia es exactamente subir una octava.

Dicho de forma comprobable: **el traste 12 de una guitarra debe quedar a la mitad de la distancia entre el puente y la cejuela, y sonar como la misma nota al aire, una octava más aguda.**

Escríbelo así antes de medir. Si después mides y solo dices «sí, suena bien», no tienes evidencia: tienes una impresión.

## Materiales

**Opción A (con instrumento de cuerda):** guitarra, ukulele, violín o cualquier instrumento con trastes o con un punto marcado a la octava. Una regla de 30 cm o un metro.

**Opción B (sin instrumento):** una liga gruesa, una caja o recipiente rígido, y una regla. La liga se estira alrededor de la caja; la parte libre entre los bordes es la longitud vibrante.

## Procedimiento A: el traste 12

1. Mide `L₀`: la distancia entre la cejuela (donde termina el mástil junto a la cabeza) y el puente. Anótala en milímetros.
2. Mide `L₁₂`: la distancia entre la cejuela y el traste 12.
3. Calcula la proporción `L₁₂ / L₀`. El valor esperado es `0,500`.
4. Toca la cuerda al aire y luego en el traste 12. Deben ser la misma nota, una octava aparte.
5. Repite las mediciones dos veces más. Una sola medición no dice nada sobre tu error.

## Procedimiento B: la liga

1. Estira la liga alrededor de la caja, sin forzarla. Marca con un lápiz los dos puntos donde la liga queda libre.
2. Mide esa distancia `L₀`.
3. Pellizca la liga justo en el punto medio y vuelve a pulsarla. La nota debe ser una octava más aguda que al aire.
4. Repite con el punto medio calculado con la regla, no «a ojo».

## Registro de datos

Copia esta tabla y llénala. No la completes después de memoria.

| Medición | L₀ (mm) | L a la octava (mm) | Proporción | Desviación de 0,500 |
|---|---|---|---|---|
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |

Desviación porcentual respecto a 0,5:

```
desviación % = |(proporción medida − 0,5) / 0,5| · 100
```

## Cómo saber si funcionó

- La proporción medida debe quedar **cerca de 0,500**. En un instrumento real, unos pocos milímetros de diferencia son normales.
- La nota del traste 12 debe ser la **misma clase de nota** que la cuerda al aire: si al aire es Mi, en el traste 12 también es Mi, más agudo.
- Si el resultado se aleja mucho, primero revisa la medición (¿mediste desde la cejuela o desde el borde del mástil?) antes de culpar a la física.

## Si no coincide

Causas posibles, en orden de probabilidad:

1. **Error de medición.** La cejuela tiene grosor; el puente no está donde parece. Mide desde el mismo punto las dos veces.
2. **El instrumento está compensado.** El puente no se coloca exactamente a la mitad de la escala: se ajusta para que la nota del traste 12 quede afinada. Por eso la proporción se acerca a 0,5 sin ser exacta.
3. **Rigidez de la cuerda.** Una cuerda real no es perfectamente flexible; sus armónicos no son múltiplos exactos del fundamental. Es el mismo fenómeno que obliga a compensar el puente.
4. **Cambio de tensión al pisar.** Al presionar la cuerda contra el traste, la estiras un poco y la tensión sube. El efecto es pequeño, pero existe.

## Extensión: la quinta

La misma relación permite comprobar otra proporción. Una quinta pura multiplica la frecuencia por `3/2`, así que la longitud debería ser `2/3` de la original. En temperamento igual, la quinta son siete semitonos y la longitud es `2^(-7/12) ≈ 0,6674`.

En una escala de 65 cm:

```
quinta pura:        65 · 2/3      = 43,33 cm
quinta temperada:   65 · 0,66742  = 43,38 cm
diferencia:          0,05 cm ≈ 0,5 mm
```

Mide el traste 7 y compara. Vas a encontrar que está cerca de las dos, y que una regla no distingue entre ellas. Esa es una lección sobre los instrumentos de medición: **la herramienta tiene que ser más fina que la diferencia que quieres detectar.**

## Lo que esta práctica no demuestra

- No mide frecuencias en hercios. Para eso hace falta un equipo de medición, y ese equipo tiene su propio error.
- No prueba que el temperamento igual sea «mejor». Solo muestra que las proporciones se pueden comprobar y que tienen límites.
- No se generaliza a instrumentos de viento: en un tubo la relación entre longitud y frecuencia depende de si está abierto o cerrado en los extremos.

## Preguntas para seguir explorando

- Si duplicas la tensión de la cuerda, ¿qué pasa con la frecuencia? ¿Se duplica también?
- ¿Por qué el traste 12 está a la mitad y no el traste 6 o el 7?
- ¿Qué medirías para comprobar la octava en un tubo en lugar de una cuerda?
