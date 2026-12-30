---
titulo: "Movimiento, fuerzas y energía: describir y explicar por qué se mueven las cosas"
slug: movimiento-fuerzas-y-energia
tipo: disciplina
disciplina: Física
tema: Cinemática, leyes de Newton, trabajo, energía y conservación
nivel: inicial
estado: verificado
fecha_revision: 2026-12-29
resumen: Cómo se describe el movimiento con posición, velocidad y aceleración, cómo las fuerzas explican los cambios de movimiento según las leyes de Newton, y cómo el trabajo y la energía permiten analizar problemas sin seguir cada instante.
prerrequisitos:
  - Manejar operaciones aritméticas, porcentajes y despeje sencillo de ecuaciones
  - Interpretar gráficas de posición y tiempo
fundamentos:
  - El movimiento se describe con posición, velocidad y aceleración respecto a un sistema de referencia
  - Las fuerzas no son la causa del movimiento, sino de los cambios de movimiento
  - Las tres leyes de Newton relacionan fuerzas, masa y aceleración
  - El trabajo transfiere energía; la energía mecánica se conserva si solo actúan fuerzas conservativas
  - El momentum lineal se conserva en sistemas sin fuerza externa neta
relaciones:
  - relacionado_con:razones-y-fracciones-equivalentes
  - relacionado_con:algebra-lineal-para-computacion
  - relacionado_con:arquitectura-espacio-escala-y-estructura
  - relacionado_con:materiales-estructuras-y-sostenibilidad
  - relacionado_con:practica-densidad-con-agua
  - relacionado_con:practica-octava-con-regla
  - relacionado_con:practica-medir-altura-con-sombra
  - relacionado_con:sistema-solar-y-ciclo-de-vida-estelar
fuentes:
  - OpenStax — «College Physics 2e» (2022) — «2.1 Displacement» — https://openstax.org/books/college-physics-2e/pages/2-1-displacement
  - OpenStax — «College Physics 2e» (2022) — «2.4 Acceleration» — https://openstax.org/books/college-physics-2e/pages/2-4-acceleration
  - OpenStax — «College Physics 2e» (2022) — «4.3 Newton's Second Law of Motion: Concept of a System» — https://openstax.org/books/college-physics-2e/pages/4-3-newtons-second-law-of-motion-concept-of-a-system
  - OpenStax — «College Physics 2e» (2022) — «4.4 Newton's Third Law of Motion: Symmetry in Forces» — https://openstax.org/books/college-physics-2e/pages/4-4-newtons-third-law-of-motion-symmetry-in-forces
  - OpenStax — «College Physics 2e» (2022) — «7.1 Work: The Scientific Definition» — https://openstax.org/books/college-physics-2e/pages/7-1-work-the-scientific-definition
  - OpenStax — «College Physics 2e» (2022) — «7.2 Kinetic Energy and the Work-Energy Theorem» — https://openstax.org/books/college-physics-2e/pages/7-2-kinetic-energy-and-the-work-energy-theorem
  - OpenStax — «College Physics 2e» (2022) — «7.3 Gravitational Potential Energy» — https://openstax.org/books/college-physics-2e/pages/7-3-gravitational-potential-energy
  - OpenStax — «College Physics 2e» (2022) — «7.6 Conservation of Energy» — https://openstax.org/books/college-physics-2e/pages/7-6-conservation-of-energy
  - NASA Glenn Research Center — «Newton's Laws of Motion» (consultado 29-12-2026) — https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/newtons-laws-of-motion/
  - PhET Interactive Simulations — «Forces and Motion: Basics» — https://phet.colorado.edu/en/simulations/forces-and-motion-basics
limites:
  - Es una introducción de nivel inicial; no reemplaza un curso universitario de mecánica clásica con cálculo diferencial.
  - Los ejemplos tratan cuerpos puntuales o movimientos sencillos en una y dos dimensiones; no cubre dinámica de cuerpos rígidos, rotación avanzada, fluidos ni relatividad.
  - Las leyes de Newton son una aproximación excelente a velocidades muy inferiores a la de la luz y a escalas no atómicas; sus límites se estudian en física moderna.
  - Las simulaciones y los cálculos didácticos no sustituyen mediciones reales ni instrucciones de seguridad de un laboratorio.
---

## Describir el movimiento antes de explicarlo

Un objeto en movimiento se describe con tres ideas: **posición**, **velocidad** y **aceleración**. La posición es dónde está respecto a un origen; la velocidad es qué tan rápido cambia la posición en el tiempo, e incluye dirección; la aceleración es qué tan rápido cambia la velocidad. Si un auto avanza a 60 km/h en línea recta con velocidad constante, su aceleración es cero; si frena, su aceleración apunta en sentido contrario al movimiento.

Estas magnitudes se miden siempre respecto a un **sistema de referencia**. Decir que un pasajero «está en reposo» tiene sentido dentro del autobús, pero respecto a la carretera se mueve a la misma velocidad que el vehículo. Elegir bien el sistema de referencia simplifica los problemas.

Para aceleración constante, las ecuaciones de cinemática relacionan posición, velocidad, aceleración y tiempo. Por ejemplo, la velocidad cambia según `v = v₀ + a·t`, y la distancia recorrida según `x = x₀ + v₀·t + ½·a·t²`. No son fórmulas para memorizar sin contexto: salen de definir aceleración y velocidad, y solo aplican cuando la aceleración es constante (como cerca de la superficie terrestre en caída libre ideal, donde `a ≈ 9.8 m/s²` hacia abajo si se desprecia el aire).

Las **gráficas** ayudan a ver lo que las palabras ocultan. En una gráfica posición-tiempo, la pendiente indica la velocidad; en una velocidad-tiempo, la pendiente indica la aceleración y el área bajo la curva indica el desplazamiento. La [Práctica — medir altura con sombra](practica-medir-altura-con-sombra.html) usa proporciones para medir sin subir; esta ficha aporta el lenguaje para describir el movimiento.

## Fuerzas: causas de los cambios

Aristóteles asociaba el movimiento con una fuerza constante; la física moderna corrigió esa intuición. Según la **primera ley de Newton**, un cuerpo mantiene su estado de reposo o de movimiento rectilíneo uniforme si la fuerza neta sobre él es cero. En la vida diaria «parece» que hace falta empujar todo el tiempo porque el rozamiento y la resistencia del aire son fuerzas que se oponen al movimiento.

La **segunda ley** cuantifica la relación: la fuerza neta es igual a la masa por la aceleración (`F = m·a`, en unidades coherentes, newtons = kg·m/s²). Una misma fuerza produce más aceleración en una masa pequeña que en una grande. La **tercera ley** afirma que si un cuerpo A ejerce una fuerza sobre B, B ejerce sobre A una fuerza de igual magnitud y sentido opuesto. Esa pareja de fuerzas actúa sobre cuerpos distintos y por eso no se cancela.

Las fuerzas tienen varios orígenes: peso (atracción gravitatoria), normal (contacto entre superficies), tensión (cuerdas y cables), fricción (oposición al deslizamiento), resortes, empujes y fuerzas eléctricas o magnéticas. Un **diagrama de cuerpo libre** representa el objeto como un punto y dibuja todas las fuerzas externas que actúan sobre él; es la herramienta más útil para no inventar ni olvidar fuerzas.

| Concepto | Qué responde | Unidad habitual |
|---|---|---|
| Posición | ¿Dónde está? | metro (m) |
| Velocidad | ¿Cómo cambia la posición? | m/s |
| Aceleración | ¿Cómo cambia la velocidad? | m/s² |
| Fuerza | ¿Qué causa el cambio de movimiento? | newton (N) |
| Masa | ¿Cuánta resistencia al cambio tiene el cuerpo? | kilogramo (kg) |

Masa y peso no son lo mismo. La masa es una propiedad del cuerpo; el peso es la fuerza gravitatoria sobre él (`P = m·g`). En la Luna tu masa sería la misma, pero tu peso sería mucho menor. Puedes explorar estas relaciones con la simulación [Forces and Motion: Basics](https://phet.colorado.edu/en/simulations/forces-and-motion-basics) de PhET.

## Trabajo, energía y conservación

Otra forma de analizar el movimiento es contar **energía**. El **trabajo** mecánico de una fuerza constante es `W = F·d·cos θ`, donde θ es el ángulo entre la fuerza y el desplazamiento. Solo la componente de la fuerza en la dirección del movimiento transfiere energía. La **energía cinética** (`½·m·v²`) es la energía asociada al movimiento; el **teorema trabajo-energía** dice que el trabajo neto cambia la energía cinética.

La **energía potencial gravitatoria** cerca de la superficie es `U = m·g·h`; depende de la altura elegida respecto a un nivel de referencia. Un resorte almacena energía potencial elástica. La energía también aparece como energía térmica, química, eléctrica y radiante; la **ley de conservación de la energía** establece que la energía total de un sistema aislado no se crea ni se destruye, solo se transforma.

Cuando solo actúan fuerzas conservativas (como la gravedad ideal o un resorte ideal), la **energía mecánica** `E = K + U` se conserva. Un péndulo ideal convierte energía potencial en cinética y viceversa; en la práctica, la fricción y el aire disipan parte en energía térmica y el movimiento se amortigua. La **potencia** es la rapidez con que se transfiere o transforma energía (`P = W / t`), medida en vatios (1 W = 1 J/s).

El **momentum lineal** (`p = m·v`) se conserva en un sistema si la fuerza externa neta es cero. En choques y explosiones, el momentum total antes y después es el mismo; la energía cinética puede conservarse (choque elástico ideal) o perderse parcialmente en deformación y calor (inelástico). Los choques de autos y el retroceso de un arma son ejemplos donde el momentum explica lo que la sola intuición de fuerzas no alcanza a ver.

## Unir cinemática, fuerzas y energía

Los tres enfoques sirven para el mismo problema. Para saber cuánto tarda en caer un objeto, la cinemática es directa; para saber por qué se detiene un bloque, las fuerzas y el rozamiento son naturales; para calcular la altura que alcanza un carrito en una rampa, la conservación de la energía suele ser más sencilla.

Un ejemplo: un carrito de 2 kg parte del reposo desde 5 m de altura en una rampa ideal sin fricción. Su energía potencial inicial es `m·g·h ≈ 2·9.8·5 = 98 J`. Si no hay pérdidas, abajo toda se vuelve cinética: `½·m·v² = 98 J` implica `v ≈ 9.9 m/s`. Con fricción, parte de esa energía se transforma en calor y la velocidad real es menor. El resultado no depende de la forma de la rampa en el caso ideal, solo de la diferencia de altura.

Estas ideas conectan con [Arquitectura: espacio, escala y estructura](arquitectura-espacio-escala-y-estructura.html), donde se usan fuerzas y torques para el equilibrio de edificios; con [Materiales, estructuras y sostenibilidad](materiales-estructuras-y-sostenibilidad.html), que añade resistencia de materiales; y con [Sistema solar y ciclo de vida estelar](sistema-solar-y-ciclo-de-vida-estelar.html), donde la gravedad gobierna órbitas y la energía sostiene a las estrellas.

## Lo que esta ficha no resuelve

- No desarrolla cálculo diferencial ni integral; las ecuaciones se usan en casos sencillos de aceleración constante.
- No cubre rotación de cuerpos rígidos, momento angular, estática avanzada, fluidos, termodinámica ni relatividad.
- No enseña a resolver problemas de laboratorio con instrumentos reales ni a estimar incertidumbres experimentales.
- Las simulaciones ayudan a explorar, pero no sustituyen practicar problemas y comprobar predicciones con mediciones.

## Preguntas para seguir explorando

- Si empujas una caja con velocidad constante sobre una mesa, ¿la fuerza neta es cero o no? Explica.
- ¿Por qué una persona en un autobús que frena siente que se va hacia adelante?
- ¿En qué se parecen y en qué se diferencian masa y peso?
- ¿Cómo cambia la velocidad de un carrito en una rampa si se duplica la altura? ¿Y si se duplica la masa?
- ¿Por qué la energía mecánica no se conserva en una rampa con fricción, y a dónde va?
