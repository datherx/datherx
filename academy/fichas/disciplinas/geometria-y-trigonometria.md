---
titulo: "Geometría y trigonometría: medir formas, ángulos y distancias"
slug: geometria-y-trigonometria
tipo: disciplina
disciplina: Matemáticas
tema: Ángulos, triángulos, semejanza, razones trigonométricas y áreas
nivel: inicial
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo usar ángulos, semejanza de triángulos, el teorema de Pitágoras y las razones trigonométricas para medir distancias y alturas inaccesibles, y cómo calcular áreas y volúmenes con unidades consistentes.
prerrequisitos:
  - Manejar razones y fracciones equivalentes
  - Convertir unidades de longitud
fundamentos:
  - Un ángulo mide la abertura entre dos rayos y se puede expresar en grados o radianes
  - En un triángulo rectángulo, el teorema de Pitágoras relaciona los catetos y la hipotenusa
  - Los triángulos semejantes tienen ángulos iguales y lados proporcionales, lo que permite medir indirectamente
  - Las razones trigonométricas (seno, coseno, tangente) relacionan ángulos y lados
  - Áreas y volúmenes escalan de forma distinta: las áreas con el cuadrado y los volúmenes con el cubo de la escala
relaciones:
  - prerrequisito:razones-y-fracciones-equivalentes
  - relacionado_con:practica-medir-altura-con-sombra
  - relacionado_con:funciones-y-cambio
  - relacionado_con:astronomia-escala-cielo-y-observacion
  - relacionado_con:arquitectura-espacio-escala-y-estructura
fuentes:
  - OpenStax — «Prealgebra 2e» (2020) — «9.3 Use Properties of Angles, Triangles, and the Pythagorean Theorem» — https://openstax.org/books/prealgebra-2e/pages/9-3-use-properties-of-angles-triangles-and-the-pythagorean-theorem
  - CK-12 / LibreTexts — «7.6: Indirect Measurement Applications» — https://k12.libretexts.org/Bookshelves/Mathematics/Geometry/07%3A_Similarity/7.06%3A_Indirect_Measurement_Applications
  - OpenStax — «Prealgebra 2e» (2020) — «5.6 Ratios and Rate» — https://openstax.org/books/prealgebra-2e/pages/5-6-ratios-and-rate
limites:
  - Es una introducción de geometría plana y trigonometría básica; no sustituye un curso de geometría analítica, trigonometría esférica ni cálculo.
  - Los métodos de medición indirecta dependen de que los triángulos sean semejantes o rectángulos y de que las mediciones tengan suficiente precisión; el viento, la pendiente del terreno o un instrumento mal calibrado introducen error.
  - No se cubren demostraciones formales de todos los teoremas ni aplicaciones avanzadas de navegación o ingeniería.
---

## Qué vas a encontrar aquí

¿Cómo medir la altura de un árbol sin subir a él? ¿Cómo saber qué tan lejos está un edificio si solo se puede caminar por la banqueta? ¿Cómo calcular cuánta pintura hace falta para una pared o cuánta agua cabe en un tinaco? La geometría y la trigonometría responden preguntas así con ángulos, proporciones y triángulos.

Esta ficha repasa ángulos y triángulos, explica la semejanza y el teorema de Pitágoras, presenta las razones trigonométricas básicas y cierra con áreas, volúmenes y la importancia de las unidades.

## Ángulos y triángulos

Un **ángulo** es la apertura entre dos rayos que comparten un origen. Se mide en grados (°) o en radianes (rad). Una vuelta completa son 360° o `2π` radianes; un ángulo recto son 90° o `π/2` radianes. La conversión es `180° = π rad`.

Tipos de ángulos:

- **Agudo:** menos de 90°.
- **Recto:** exactamente 90°.
- **Obtuso:** entre 90° y 180°.
- **Llano:** exactamente 180°.

En cualquier triángulo, la suma de los ángulos interiores es 180°. En un triángulo rectángulo, uno de los ángulos es de 90°, así que los otros dos suman 90° y se llaman complementarios.

Un triángulo rectángulo tiene nombres especiales para sus lados:

- **Hipotenusa:** el lado opuesto al ángulo recto, siempre el más largo.
- **Catetos:** los dos lados que forman el ángulo recto. Respecto a un ángulo agudo, uno es el **opuesto** y otro el **adyacente**.

## Teorema de Pitágoras

En todo triángulo rectángulo, si los catetos miden `a` y `b` y la hipotenusa `c`:

`a² + b² = c²`

Ejemplo: si los catetos miden 3 m y 4 m, la hipotenusa mide `c = √(3² + 4²) = √25 = 5 m`. La terna 3-4-5 y sus múltiplos (6-8-10, 9-12-15) aparecen mucho en problemas de medición.

El teorema también sirve para comprobar si un triángulo es rectángulo: si el lado más largo al cuadrado es igual a la suma de los cuadrados de los otros dos, lo es. Si el lado más largo al cuadrado es menor, el triángulo es acutángulo; si es mayor, obtusángulo.

## Semejanza e medición indirecta

Dos triángulos son **semejantes** si tienen los mismos ángulos (y por tanto sus lados correspondientes son proporcionales). La semejanza permite medir longitudes inaccesibles con las que sí se pueden medir.

Ejemplo con sombras: una persona de 1.60 m proyecta una sombra de 0.80 m y, al mismo tiempo, un poste proyecta una sombra de 3.0 m. Los rayos del Sol son aproximadamente paralelos, así que los triángulos son semejantes:

`altura del poste / 3.0 m = 1.60 m / 0.80 m`

`altura del poste = 3.0 × 2 = 6.0 m`.

La [Práctica — medir una altura con sombra y triángulos semejantes](practica-medir-altura-con-sombra.html) desarrolla este método con condiciones de medición y una estimación de error.

Los criterios de semejanza más usados son:

- **AA (ángulo-ángulo):** dos ángulos iguales bastan, porque el tercero queda determinado.
- **LAL (lado-ángulo-lado):** dos lados proporcionales y el ángulo entre ellos igual.
- **LLL (lado-lado-lado):** los tres lados proporcionales.

## Razones trigonométricas

En un triángulo rectángulo, para un ángulo agudo `θ`, las razones entre los lados dependen solo del ángulo, no del tamaño del triángulo. Eso las convierte en funciones:

| Razón | Definición | Uso típico |
|---|---|---|
| Seno | `sen θ = opuesto / hipotenusa` | Componente vertical |
| Coseno | `cos θ = adyacente / hipotenusa` | Componente horizontal |
| Tangente | `tan θ = opuesto / adyacente` | Pendiente, altura con base conocida |

Con el triángulo 3-4-5, si `θ` es el ángulo opuesto al cateto de 3: `sen θ = 3/5 = 0.6`, `cos θ = 4/5 = 0.8`, `tan θ = 3/4 = 0.75`. Con una calculadora científica, `θ = sen⁻¹(0.6) ≈ 36.87°`. Verifica que tu calculadora esté en grados o radianes según el problema.

Aplicación: desde un punto a 20 m de la base de un edificio, el ángulo de elevación a la azotea es 35°. La altura es `h = 20 · tan 35° ≈ 20 × 0.7002 = 14.0 m` (suponiendo que el edificio es vertical y el terreno horizontal).

Las identidades fundamentales se derivan de estas definiciones, por ejemplo:

- `sen²θ + cos²θ = 1` (Pitágoras aplicado al triángulo rectángulo).
- `tan θ = sen θ / cos θ`.

## Áreas, volúmenes y escala

Fórmulas básicas:

| Figura | Área | Volumen |
|---|---|---|
| Rectángulo | `A = base × altura` | — |
| Triángulo | `A = (base × altura) / 2` | — |
| Círculo | `A = π r²` | — |
| Cubo / prisma rectangular | — | `V = largo × ancho × alto` |
| Cilindro | — | `V = π r² h` |

Las unidades también se elevan: un área se mide en unidades cuadradas (m², cm²) y un volumen en unidades cúbicas (m³, L). Para convertir, hay que elevar el factor de conversión: `1 m = 100 cm`, por lo que `1 m² = 10,000 cm²` y `1 m³ = 1,000,000 cm³`.

La **escala** afecta de manera distinta a longitudes, áreas y volúmenes: si duplicas todas las longitudes de una figura, el área se multiplica por 4 y el volumen por 8. Esto explica por qué un modelo a escala 1:100 tiene un volumen un millón de veces menor que el original y un área diez mil veces menor. En mapas y planos, la escala lineal se eleva al cuadrado para áreas.

## Cómo comprobar lo aprendido

- Un triángulo tiene catetos de 6 cm y 8 cm. Calcula la hipotenusa y el seno, coseno y tangente del ángulo opuesto al cateto de 6 cm.
- Un árbol proyecta una sombra de 4.5 m cuando una vara de 1.2 m proyecta 0.9 m. ¿Cuánto mide el árbol?
- Una piscina mide 4 m × 3 m × 1.5 m. Calcula su volumen en m³ y en litros (1 m³ = 1,000 L).
- Explica por qué la altura calculada con un ángulo de elevación podría tener error si el terreno no es horizontal.

## Preguntas para seguir explorando

- ¿Cómo se generalizan seno y coseno a ángulos mayores de 90° y a ondas periódicas?
- ¿Qué es la triangulación y cómo la usan la topografía, la astronomía o el GPS?
- ¿Cómo cambian las fórmulas de área y volumen si las figuras son semejantes?

## Lo que esta ficha no resuelve

- No enseña trigonometría esférica, navegación astronómica ni cálculo de errores avanzado.
- No sustituye la medición en campo con instrumentos calibrados; los resultados de papel son estimaciones.
- No cubre demostraciones formales de todos los teoremas ni coordenadas polares o vectores, que se ven en otras fichas y cursos.
