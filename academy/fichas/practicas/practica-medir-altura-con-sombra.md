---
titulo: Práctica — medir una altura con sombra y triángulos semejantes
slug: practica-medir-altura-con-sombra
tipo: practica
disciplina: Matemáticas
tema: Triángulos semejantes y medición indirecta
nivel: inicial
estado: verificado
fecha_revision: 2026-12-15
resumen: Calcular la altura de un poste o árbol usando su sombra, una regla y una proporción, sin subirte ni usar instrumentos especiales.
prerrequisitos:
  - Saber multiplicar y dividir
  - Conocer la idea de razón/proporción (ver «Razones y fracciones equivalentes»)
fundamentos:
  - Dos triángulos semejantes tienen la misma forma: ángulos iguales y lados en la misma proporción
  - Si el sol pega con el mismo ángulo, el objeto y su sombra forman triángulos semejantes
  - Una medición indirecta se calcula; conviene comprobar si el resultado tiene sentido
  - Un error de medición pequeño se multiplica al escalar
relaciones:
  - aplicacion_de:razones-y-fracciones-equivalentes
  - fundamenta:investigar-y-verificar
  - relacionado_con:practica-octava-con-regla
fuentes:
  - OpenStax, Prealgebra 2e (Marecek, Anthony-Smith, Mathis, 2020) — «9.3 Use Properties of Angles, Triangles, and the Pythagorean Theorem» (Similar Triangles) — https://openstax.org/books/prealgebra-2e/pages/9-3-use-properties-of-angles-triangles-and-the-pythagorean-theorem
  - CK-12 / LibreTexts (K12 Geometry) — «7.6: Indirect Measurement Applications» (similar triangles and shadows) — https://k12.libretexts.org/Bookshelves/Mathematics/Geometry/07%3A_Similarity/7.06%3A_Indirect_Measurement_Applications
limites:
  - Funciona cuando el suelo es razonablemente plano y el sol produce sombras claras. Con nubes, sombra difusa o terreno inclinado, la medida se vuelve poco confiable.
  - Asume que el objeto está vertical y que la sombra se mide en línea recta desde su base.
  - El resultado es una aproximación. Unos centímetros de error al medir la sombra chica se amplifican en el objeto grande.
  - No uses esta técnica para decisiones de seguridad (distancias eléctricas, construcción, poda cerca de cables). Para eso se requieren instrumentos y personal calificado.
---

## La idea

No puedes medir un poste alto con una regla escolar. Pero sí puedes medir su sombra en el suelo. Si al mismo tiempo mides la sombra de un objeto de altura conocida (tú, una escoba, un palo medido), obtienes dos triángulos de la misma forma.

OpenStax lo resume así: si dos triángulos son semejantes, sus ángulos correspondientes son iguales y sus lados correspondientes están en la misma proporción.

## Montaje

Necesitas:
- un día soleado con sombras definidas
- una cinta métrica o regla larga
- un objeto de referencia vertical cuya altura conozcas (por ejemplo, un palo de 1 m) o tu propia estatura
- algo para anotar

## Procedimiento

1. **Mide la referencia.** Anota la altura del objeto de referencia (llamémosla `h_ref`). Ejemplo: 1,00 m.
2. **Mide su sombra.** Coloca la referencia vertical en el suelo y mide su sombra (`s_ref`) desde la base hasta la punta de la sombra. Ejemplo: 0,80 m.
3. **Mide la sombra del objeto alto.** Mide la sombra del poste/árbol (`s_obj`) en el mismo momento. Ejemplo: 4,80 m.
4. **Plantea la proporción.** Los lados correspondientes guardan la misma razón:

```
altura_objeto / sombra_objeto = altura_referencia / sombra_referencia

h_obj / s_obj = h_ref / s_ref
```

5. **Despeja y calcula.**

```
h_obj = s_obj * (h_ref / s_ref)
h_obj = 4,80 * (1,00 / 0,80) = 6,00 m
```

## Registro

| Dato | Valor |
|---|---|
| Altura referencia (`h_ref`) |  |
| Sombra referencia (`s_ref`) |  |
| Sombra objeto (`s_obj`) |  |
| Altura calculada (`h_obj`) |  |
| ¿El resultado tiene sentido a simple vista? |  |

## Comprobación (no te quedes con el número)

- **Prueba de sentido:** ¿un poste de 6 m se ve más o menos así comparado con una persona? Si te da 60 m o 0,6 m, algo falló.
- **Repite la sombra de referencia** dos veces. Si cambia mucho, la luz o tu medición no están estables.
- **Revisa unidades:** no mezcles cm con m en la misma proporción (o conviértelo todo).

## Por qué funciona (y cuándo deja de funcionar)

El sol está tan lejos que sus rayos llegan prácticamente paralelos. Eso hace que el ángulo de la luz sea el mismo para el poste y para el palo en ese momento. Ambos forman un triángulo rectángulo (objeto vertical, sombra horizontal, rayo del sol). Mismo ángulo + ángulo recto = triángulos semejantes.

Deja de funcionar bien cuando:
- el suelo está inclinado (la “base” ya no es comparable),
- la sombra es borrosa (nubes) y no puedes marcar la punta,
- mides la sombra en momentos distintos (el ángulo del sol cambió),
- el objeto no está vertical.

## Preguntas para seguir

- Si mides la sombra 30 minutos después, ¿cambia `s_ref/s_obj`? ¿Por qué?
- ¿Qué pasa si mides en centímetros en vez de metros? (pista: la razón no cambia).
- ¿Cómo comprobarías la altura por otro método para comparar?
