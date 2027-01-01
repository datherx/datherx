---
titulo: "Calor, temperatura y termodinámica: energía en tránsito"
slug: calor-termodinamica-y-energia
tipo: disciplina
disciplina: Física
tema: Temperatura, calor, transferencia térmica, leyes de la termodinámica y entropía
nivel: inicial
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo distinguir temperatura de calor, por qué los materiales cambian de fase y conducen energía a distinto ritmo, qué dicen la primera y la segunda ley de la termodinámica y por qué la entropía da una dirección a los procesos naturales.
prerrequisitos:
  - Reconocer energía cinética y potencial
  - Manejar operaciones con decimales y unidades
fundamentos:
  - La temperatura mide la energía cinética media de las partículas; el calor es energía transferida por diferencia de temperatura
  - El calor específico indica cuánta energía hace falta para cambiar la temperatura de una masa
  - Durante un cambio de fase la temperatura puede permanecer constante mientras se transfiere calor latente
  - La primera ley de la termodinámica expresa la conservación de la energía: ΔU = Q − W
  - La segunda ley introduce la entropía: el calor fluye espontáneamente de caliente a frío y no todos los procesos son reversibles
relaciones:
  - prerrequisito:movimiento-fuerzas-y-energia
  - relacionado_con:electricidad-magnetismo-y-circuitos
  - relacionado_con:atomos-enlaces-y-reacciones
  - relacionado_con:arquitectura-espacio-escala-y-estructura
fuentes:
  - OpenStax — «College Physics 2e» (2022) — «14.1 Heat» — https://openstax.org/books/college-physics-2e/pages/14-1-heat
  - OpenStax — «College Physics 2e» (2022) — «14.2 Temperature Change and Heat Capacity» — https://openstax.org/books/college-physics-2e/pages/14-2-temperature-change-and-heat-capacity
  - OpenStax — «College Physics 2e» (2022) — «14.3 Phase Change and Latent Heat» — https://openstax.org/books/college-physics-2e/pages/14-3-phase-change-and-latent-heat
  - OpenStax — «College Physics 2e» (2022) — «14.4 Heat Transfer Methods» — https://openstax.org/books/college-physics-2e/pages/14-4-heat-transfer-methods
  - OpenStax — «College Physics 2e» (2022) — «15.1 The First Law of Thermodynamics» — https://openstax.org/books/college-physics-2e/pages/15-1-the-first-law-of-thermodynamics
  - OpenStax — «College Physics 2e» (2022) — «15.2 The First Law of Thermodynamics and Some Simple Processes» — https://openstax.org/books/college-physics-2e/pages/15-2-the-first-law-of-thermodynamics-and-some-simple-processes
  - PhET Interactive Simulations — «Energy Forms and Changes» — https://phet.colorado.edu/en/simulations/energy-forms-and-changes
limites:
  - Es una introducción conceptual y algebraica; no sustituye un curso de termodinámica con cálculo ni de fisicoquímica.
  - Los ejemplos numéricos usan calor específico constante y desprecian pérdidas al ambiente; en mediciones reales hay convección, radiación y errores.
  - No se abordan máquinas térmicas reales, ciclos de potencia ni refrigeración avanzada; solo sus principios básicos.
---

## Qué vas a encontrar aquí

En el lenguaje cotidiano se dice «tengo calor» o «hace mucho calor» y se confunde con la temperatura. En física, **temperatura** y **calor** son conceptos distintos: la primera describe el estado térmico de un cuerpo; el segundo es energía que se transfiere entre cuerpos debido a una diferencia de temperatura.

Esta ficha te da el marco para entender por qué el metal se siente más frío que la madera a la misma temperatura, por qué el hielo no se derrite instantáneamente al sacarlo del congelador y por qué un refrigerador no viola la conservación de la energía.

## Temperatura y calor: no son lo mismo

La **temperatura** es una medida macroscópica de la energía cinética promedio de las partículas de un sistema. Se mide en kelvin (K) en el Sistema Internacional, aunque en la vida diaria usamos grados Celsius (°C). La relación es `T(K) = T(°C) + 273.15`. El cero absoluto (0 K) es el límite teórico en que la energía cinética traslacional sería mínima; no se alcanza.

El **calor** (`Q`) es energía en tránsito: fluye espontáneamente de un cuerpo o región a mayor temperatura hacia uno a menor temperatura. Si hay equilibrio térmico, no hay transferencia neta de calor. No se «almacena calor»: los cuerpos tienen energía interna.

Que dos objetos estén a la misma temperatura no significa que se sientan igual. El metal tiene conductividad térmica alta y extrae energía de la piel rápidamente; la madera conduce peor y se siente «templada». La sensación térmica depende de conducción, convección, radiación y humedad, no solo de la temperatura del aire.

## Capacidad calorífica y cambios de temperatura

Para una masa `m` de una sustancia sin cambio de fase, el calor requerido para cambiar su temperatura en `ΔT` es:

`Q = m · c · ΔT`

donde `c` es el **calor específico** (J/(kg·°C) o J/(g·°C)). Algunos valores aproximados:

| Sustancia | Calor específico (J/(g·°C)) |
|---|---:|
| Agua líquida | 4.18 |
| Hielo | ~2.1 |
| Aluminio | ~0.90 |
| Hierro | ~0.45 |
| Plomo | ~0.13 |

El agua necesita mucha energía para calentarse, lo que la convierte en un buen regulador térmico en lagos, océanos y organismos. Una taza con 250 g de agua que se calienta de 20 °C a 80 °C requiere `Q = 250 × 4.18 × 60 = 62,700 J ≈ 62.7 kJ`. En los mismos 250 g de hierro se necesitarían `250 × 0.45 × 60 = 6,750 J`; por eso el hierro alcanza rápido la temperatura de una estufa mientras el agua tarda mucho más.

El **equilibrio térmico** entre dos cuerpos aislados se encuentra igualando el calor cedido por uno con el absorbido por el otro: `Q_cedido = −Q_absorbido` (con signos coherentes). Este es el principio de la calorimetría.

## Cambios de fase y calor latente

Cuando una sustancia cambia de sólido a líquido o de líquido a gas, la temperatura puede permanecer constante mientras se sigue aportando energía. Esa energía rompe o forma enlaces y se llama **calor latente** (`L`): `Q = m · L`.

- **Fusión:** hielo → agua líquida a 0 °C; calor latente de fusión del agua ≈ 334 J/g.
- **Ebullición/vaporización:** agua líquida → vapor a 100 °C (a 1 atm); calor latente de vaporización ≈ 2260 J/g.
- **Sublimación:** sólido → gas directamente (por ejemplo, hielo seco o nieve que se evapora sin derretirse).

El calor latente de vaporización es mucho mayor que el de fusión: cuesta mucha más energía separar por completo las moléculas de líquido que desordenar la red cristalina del hielo. Por eso el vapor de agua transporta mucha energía en la atmósfera y por eso una quemadura con vapor puede ser más grave que con agua caliente.

Al calentar un bloque de hielo desde −10 °C, su temperatura sube hasta 0 °C, luego se mantiene mientras se funde, después sube como agua, se mantiene en la ebullición y finalmente sube como vapor. La gráfica de temperatura contra energía aportada muestra esas mesetas.

## Formas de transferencia de calor

El calor se transfiere por tres mecanismos:

1. **Conducción:** colisiones y vibraciones entre partículas vecinas, sin movimiento macroscópico del material. Predomina en sólidos; los metales conducen mejor por sus electrones libres. La ley de conducción relaciona el flujo con la conductividad, el área, el espesor y la diferencia de temperatura.
2. **Convección:** transporte de energía por movimiento macroscópico de un fluido. El aire caliente asciende porque se expande y se vuelve menos denso; se forman corrientes que llevan calor de un lugar a otro. Es clave en la atmósfera, el océano y la calefacción doméstica.
3. **Radiación:** emisión de energía en ondas electromagnéticas, principalmente infrarrojo a temperaturas ordinarias. No necesita medio material: así llega la energía del Sol a la Tierra. Todo cuerpo con temperatura emite radiación; la potencia emitida crece con la cuarta potencia de la temperatura absoluta (ley de Stefan-Boltzmann).

Aislar una casa significa frenar las tres formas: materiales poco conductores, cavidades o cámaras de aire para limitar convección y superficies reflectantes o pintura clara para reducir radiación. En arquitectura, esto se conecta con el diseño pasivo y el confort térmico.

## Primera ley de la termodinámica

La **primera ley** es la conservación de la energía aplicada a sistemas térmicos. Para un sistema cerrado:

`ΔU = Q − W`

donde `ΔU` es el cambio en energía interna, `Q` el calor neto absorbido por el sistema y `W` el trabajo neto realizado **por** el sistema. Si el sistema recibe calor, `Q > 0`; si hace trabajo sobre el entorno, `W > 0`. Los signos pueden variar entre convenciones, pero la idea es siempre: la energía no se crea ni se destruye, solo se transforma.

Ejemplo: un gas absorbe 500 J de calor y realiza 200 J de trabajo. Su energía interna aumenta en `ΔU = 500 − 200 = 300 J`. Si en cambio se comprime rápidamente (se hace trabajo sobre él) y cede calor, la energía interna puede disminuir. Un proceso **adiabático** no intercambia calor (`Q = 0`), aunque sí puede cambiar su temperatura por trabajo.

En un proceso a presión constante, el trabajo realizado por el gas es `W = P ΔV`. Cuando el gas se expande, empuja el entorno y gasta energía; cuando se comprime, el entorno hace trabajo sobre él.

## Segunda ley y entropía

La primera ley no impide que una taza de café frío se caliente espontáneamente ni que el calor fluya de un objeto frío a uno caliente. La **segunda ley** introduce la dirección de los procesos:

- El calor fluye espontáneamente de mayor a menor temperatura.
- Es imposible construir una máquina que convierta todo el calor absorbido en trabajo útil (enunciado de Kelvin-Planck).
- La **entropía** (`S`), una medida del desorden o del número de microestados compatibles con el estado macroscópico, de un sistema aislado nunca disminuye en un proceso espontáneo.

La entropía no es «desorden» en sentido vago: es una magnitud estadística. Un proceso reversible ideal tendría `ΔS = 0`; los procesos reales irreversibles aumentan la entropía total del sistema más el entorno. Por eso un motor térmico real tiene eficiencia menor que la ideal de Carnot, y por eso un refrigerador necesita trabajo externo para mover calor del interior frío al exterior caliente.

## Aplicaciones cotidianas

- **Conservación de alimentos:** un termo reduce conducción y convección; el vacío entre paredes casi elimina ambas. La evaporación del sudor enfría el cuerpo porque el agua absorbe calor latente al vaporizarse.
- **Climatización:** los aires acondicionados no «producen frío», bombean calor del interior al exterior mediante un ciclo de refrigeración que consume trabajo.
- **Motor de combustión:** convierte parte del calor de la combustión en trabajo; el resto se disipa en el escape y el radiador, como exige la segunda ley.
- **Efecto invernadero:** gases como el vapor de agua y el CO₂ absorben y reemiten radiación infrarroja, lo que mantiene la superficie terrestre más caliente de lo que estaría sin atmósfera.

## Cómo comprobar lo aprendido

- Explica con un ejemplo la diferencia entre temperatura y calor; ¿puede un cuerpo pequeño tener más energía térmica que uno grande a la misma temperatura?
- Calcula cuánto calor se necesita para calentar 2 kg de agua de 15 °C a 95 °C (c = 4.18 J/(g·°C)).
- ¿Por qué el agua de un lago tarda más en calentarse que la arena de la orilla bajo el mismo Sol?
- Un gas absorbe 800 J y realiza 300 J de trabajo. ¿Cuánto cambia su energía interna?
- Da un ejemplo de proceso irreversible y explica por qué no ocurre espontáneamente al revés.

## Preguntas para seguir explorando

- ¿Cómo se relaciona la temperatura con el movimiento de las moléculas en un gas ideal?
- ¿Por qué la eficiencia de una máquina térmica tiene un límite teórico?
- ¿Cómo influye la termodinámica en el diseño de edificios y en el cambio climático?

## Lo que esta ficha no resuelve

- No enseña cálculo de ciclos termodinámicos, integrales de trabajo ni máquinas reales con detalle de ingeniería.
- No es un curso de climatización ni de física atmosférica; menciona aplicaciones solo como puente.
- Los valores de calor específico y latente son aproximados y dependen de la temperatura y la presión; para cálculos precisos hay que consultar tablas.
