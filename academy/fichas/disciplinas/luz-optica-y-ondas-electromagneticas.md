---
titulo: "Luz, óptica y ondas electromagnéticas: ver, reflejar y descomponer"
slug: luz-optica-y-ondas-electromagneticas
tipo: disciplina
disciplina: Física
tema: Ondas electromagnéticas, espectro, reflexión, refracción, lentes e interferencia
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-30
resumen: Qué es la luz como onda electromagnética, cómo se ordena el espectro, cómo se comporta al reflejarse, refractarse y atravesar lentes, y cómo la interferencia y la difracción revelan su naturaleza ondulatoria.
prerrequisitos:
  - Reconocer frecuencia, periodo y longitud de onda
  - Manejar proporciones y ángulos básicos
fundamentos:
  - La luz es una onda electromagnética que se propaga incluso en el vacío a unos 300,000 km/s
  - El espectro electromagnético ordena las ondas por frecuencia y longitud de onda; la luz visible es solo una franja
  - En la reflexión el ángulo de incidencia iguala al de reflexión; en la refracción la luz cambia de dirección al cambiar de medio
  - Lentes y espejos forman imágenes reales o virtuales según su geometría y la posición del objeto
  - La interferencia y la difracción demuestran el carácter ondulatorio de la luz
  - El color de los objetos depende de la luz que reciben, de la reflexión selectiva y de la percepción del ojo
relaciones:
  - prerrequisito:movimiento-fuerzas-y-energia
  - relacionado_con:musica-ondas-y-proporciones
  - relacionado_con:electricidad-magnetismo-y-circuitos
  - relacionado_con:astronomia-escala-cielo-y-observacion
  - relacionado_con:luz-espectros-y-mediciones-astronomicas
fuentes:
  - OpenStax — «College Physics 2e» (2022) — «16.10 Superposition and Interference» — https://openstax.org/books/college-physics-2e/pages/16-10-superposition-and-interference
  - OpenStax — «College Physics 2e» (2022) — «17.1 Sound» — https://openstax.org/books/college-physics-2e/pages/17-1-sound
  - OpenStax — «College Physics 2e» (2022) — «25.1 The Ray Aspect of Light» — https://openstax.org/books/college-physics-2e/pages/25-1-the-ray-aspect-of-light
  - OpenStax — «College Physics 2e» (2022) — «25.3 The Law of Refraction» — https://openstax.org/books/college-physics-2e/pages/25-3-the-law-of-refraction
  - OpenStax — «College Physics 2e» (2022) — «26.1 Physics of the Eye» — https://openstax.org/books/college-physics-2e/pages/26-1-physics-of-the-eye
  - OpenStax — «Astronomy 2e» (2022) — «5.1 The Behavior of Light» — https://openstax.org/books/astronomy-2e/pages/5-1-the-behavior-of-light
  - PhET Interactive Simulations — «Wave Interference» — https://phet.colorado.edu/en/simulations/wave-interference
  - PhET Interactive Simulations — «Geometric Optics» — https://phet.colorado.edu/en/simulations/geometric-optics
limites:
  - Es una introducción de óptica geométrica y ondulatoria; no sustituye cursos de óptica con cálculo ni de electromagnetismo avanzado.
  - Los diagramas de rayos simplifican: suponen medios homogéneos e isótropos y lentes delgadas; los sistemas reales tienen aberraciones y dispersión.
  - No trata radiación ionizante, láseres de alta potencia ni seguridad láser; solo ondas electromagnéticas en el rango visible y cercano.
---

## Qué vas a encontrar aquí

La luz parece una obviedad porque vemos con ella, pero responder qué es la luz, por qué un espejo refleja, por qué un lápiz parece quebrarse dentro del agua o por qué se forma un arcoíris requiere combinar dos modelos: la **óptica geométrica** (rayos que viajan en línea recta en un medio uniforme) y la **óptica ondulatoria** (superposición, interferencia y difracción).

Esta ficha presenta la luz como onda electromagnética, repasa el espectro, explica reflexión y refracción, muestra cómo funcionan lentes y espejos y cierra con los fenómenos que solo se entienden con ondas.

## La luz como onda electromagnética

En el siglo XIX, Maxwell demostró que las ecuaciones del electromagnetismo admiten ondas que se propagan en el vacío con velocidad:

`c ≈ 3.00 × 10⁸ m/s` (300,000 km/s)

Una onda electromagnética consiste en campos eléctrico y magnético oscilantes y perpendiculares entre sí y a la dirección de propagación. No necesita medio material: la luz del Sol atraviesa el vacío del espacio y la del Sol tarda unos 8 minutos en llegar a la Tierra (150 millones de km ÷ 300,000 km/s = 500 s).

La relación entre velocidad, frecuencia y longitud de onda es:

`c = f · λ`

donde `f` es la frecuencia en hertz (Hz) y `λ` la longitud de onda en metros. Una luz verde de `λ = 550 nm = 5.50 × 10⁻⁷ m` tiene `f = c/λ ≈ 5.45 × 10¹⁴ Hz`. En un medio material, la velocidad es menor que `c` y se caracteriza por su índice de refracción `n = c/v`; la frecuencia no cambia al entrar en otro medio, pero la longitud de onda sí.

## El espectro electromagnético

El espectro ordena las ondas electromagnéticas por frecuencia o longitud de onda:

| Región | Longitud de onda aproximada | Ejemplos y aplicaciones |
|---|---|---|
| Ondas de radio | mm a km | Radio AM/FM, telefonía, Wi-Fi |
| Microondas | 1 mm a 1 m | Hornos de microondas, radar, satélites |
| Infrarrojo | 700 nm a 1 mm | Calor radiante, controles remotos, visión nocturna |
| Visible | ~380 a 750 nm | Rojo (mayor λ) a violeta (menor λ) |
| Ultravioleta | 10 a 400 nm | Bronceado, lámparas UV, esterilización |
| Rayos X | 0.01 a 10 nm | Radiografías, cristalografía |
| Rayos gamma | menos de 0.01 nm | Radiactividad, medicina nuclear, astrofísica |

El ojo humano solo detecta una franja estrecha del espectro; los instrumentos astronómicos observan en radio, infrarrojo, ultravioleta y rayos X para obtener información que la luz visible no muestra.

## Reflexión y refracción

Cuando la luz incide sobre una superficie, parte se refleja y parte puede transmitirse o absorberse.

- **Reflexión:** el rayo incidente, el reflejado y la normal (perpendicular a la superficie) están en el mismo plano, y el ángulo de incidencia es igual al de reflexión (`θ_i = θ_r`). En un espejo plano la imagen es virtual, del mismo tamaño y a la misma distancia detrás del espejo.
- **Refracción:** al pasar de un medio a otro con distinto índice de refracción, la luz cambia de dirección. La **ley de Snell** dice `n₁ · sen θ₁ = n₂ · sen θ₂`. Si pasa de un medio menos denso ópticamente (aire, n≈1) a uno más denso (agua, n≈1.33; vidrio, n≈1.5), el rayo se acerca a la normal; al salir, se aleja.

La refracción explica por qué un lápiz sumergido en agua parece doblado, por qué las piscinas se ven menos profundas de lo que son y cómo se forman los espejismos. Cuando la luz intenta pasar de un medio más denso a uno menos denso con un ángulo mayor que el **ángulo crítico**, ocurre **reflexión total interna**: no hay rayo refractado. Ese principio guía la luz en fibras ópticas y hace brillar los diamantes.

La dispersión ocurre porque el índice de refracción depende de la longitud de onda: en un prisma o en gotas de lluvia, el violeta se desvía más que el rojo y los colores se separan, formando el arcoíris.

## Lentes y espejos

Una **lente convergente** (biconvexa) hace converger rayos paralelos en un foco; una **divergente** (bicóncava) los separa. Los espejos curvos también concentran o dispersan según su forma.

En la aproximación de lente delgada:

`1/f = 1/d_o + 1/d_i`

donde `f` es la distancia focal, `d_o` la distancia del objeto a la lente y `d_i` la de la imagen. El aumento es `m = −d_i / d_o` (el signo indica imagen invertida). Si `d_i` es negativa, la imagen es virtual (no se puede proyectar en una pantalla).

Ejemplo: un objeto está a 30 cm de una lente convergente de `f = 10 cm`. Entonces `1/d_i = 1/10 − 1/30 = 2/30`, así que `d_i = 15 cm`. El aumento es `m = −15/30 = −0.5`: imagen real, invertida y de la mitad del tamaño.

El ojo funciona con una lente convexa (el cristalino) que forma una imagen sobre la retina. La córnea aporta la mayor parte de la refracción; el cristalino cambia de forma para enfocar a distintas distancias (acomodación). En la miopía la imagen se forma antes de la retina (se corrige con lentes divergentes); en la hipermetropía, después (se corrige con convergentes). Los anteojos, las lupas, los microscopios y los telescopios aplican estas ideas, a veces combinando varias lentes para reducir aberraciones.

## Interferencia, difracción y naturaleza ondulatoria

Si la luz fuera solo un rayo, dos haces que se cruzan no deberían producir patrones de luz y sombra. El experimento de la doble rendija de Young mostró franjas alternas de luz y oscuridad: en unas direcciones las ondas llegan en fase (interferencia constructiva) y en otras en oposición (destructiva). La condición para dos fuentes coherentes es:

`d · sen θ = m · λ` (máximos, con m entero)

La **difracción** es el ensanchamiento de la luz al pasar por una abertura o alrededor de un obstáculo del tamaño de su longitud de onda. Por eso un CD parece un arcoíris: sus surcos actúan como rejilla de difracción. La polarización —la orientación del campo eléctrico— se explica también con el modelo ondulatorio y tiene aplicaciones en filtros, pantallas y análisis de materiales.

La dualidad onda-partícula surge cuando la luz interactúa con la materia en el efecto fotoeléctrico: la energía se intercambia en paquetes llamados fotones, con energía `E = h f`. Los fenómenos de interferencia y el efecto fotoeléctrico no se contradicen: la luz tiene comportamiento ondulatorio y corpuscular según el tipo de medición.

## El color y la percepción

El color de un objeto no está «dentro» del objeto: depende de la luz que lo ilumina y de qué longitudes de onda refleja, transmite o absorbe. Una manzana roja refleja sobre todo rojo y absorbe casi todo lo demás; bajo luz verde se ve oscura. La luz blanca es la suma de longitudes de onda visibles; un prisma o una gota de agua las separan.

El ojo tiene receptores (conos) sensibles a distintas franjas del visible; el cerebro construye la experiencia del color comparando sus respuestas. Por eso el color percibido puede variar con el entorno y con la iluminación, y por eso las pantallas combinan solo rojo, verde y azul para reproducir una amplia gama de colores.

## Cómo comprobar lo aprendido

- Calcula la frecuencia de una luz roja de 650 nm y compárala con la de una luz violeta de 400 nm. ¿Cuál tiene mayor energía por fotón?
- Un rayo de luz pasa del aire al agua con un ángulo de incidencia de 40°. Si `n_agua = 1.33`, calcula aproximadamente el ángulo de refracción usando la ley de Snell.
- Un objeto está a 40 cm de una lente convergente con f = 20 cm. Calcula la distancia y el aumento de la imagen.
- Explica por qué un espejo plano forma una imagen virtual y por qué una lupa puede verse a simple vista.
- Describe un ejemplo de interferencia o difracción distinto de los mencionados.

## Preguntas para seguir explorando

- ¿Cómo usan los astrónomos el espectro de la luz para saber de qué están hechas las estrellas?
- ¿Por qué el cielo diurno es azul y el atardecer rojo?
- ¿Qué es la polarización y cómo se usa en gafas de sol o en pantallas?

## Lo que esta ficha no resuelve

- No enseña óptica matricial, aberraciones ni diseño de sistemas de lentes.
- No cubre efectos relativistas ni la dualidad onda-partícula con detalle matemático.
- Las actividades sugeridas no usan láseres; si se manejan láseres en clase, deben cumplirse las normas de seguridad correspondientes.
