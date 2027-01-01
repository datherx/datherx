---
titulo: "Electricidad, magnetismo y circuitos: cargas, corriente y energía"
slug: electricidad-magnetismo-y-circuitos
tipo: disciplina
disciplina: Física
tema: Carga eléctrica, corriente, voltaje, resistencia, circuitos y magnetismo
nivel: inicial
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo la carga eléctrica produce corriente y campos, qué significan voltaje, resistencia y potencia, cómo se comportan los circuitos en serie y en paralelo, y cómo electricidad y magnetismo se conectan en los imanes y la inducción.
prerrequisitos:
  - Manejar operaciones con decimales y potencias de diez
  - Reconocer las ideas de energía y conservación de la energía
fundamentos:
  - La carga eléctrica se conserva; los electrones libres explican la corriente en metales
  - La corriente es flujo de carga por unidad de tiempo y se mide en amperes
  - El voltaje es energía por unidad de carga; la resistencia opone paso a la corriente
  - La ley de Ohm, V = I R, relaciona voltaje, corriente y resistencia en muchos materiales óhmicos
  - En serie la corriente es la misma y los voltajes se suman; en paralelo el voltaje es el mismo y las corrientes se reparten
  - Cargas en movimiento y campos variables producen fenómenos magnéticos; los imanes y la inducción son manifestaciones de lo mismo
relaciones:
  - prerrequisito:movimiento-fuerzas-y-energia
  - relacionado_con:atomos-enlaces-y-reacciones
  - relacionado_con:calor-termodinamica-y-energia
  - relacionado_con:luz-optica-y-ondas-electromagneticas
  - fundamenta:practica-circuito-serie-paralelo
fuentes:
  - OpenStax — «College Physics 2e» (2022) — «18.1 Static Electricity and Charge: Conservation of Charge» — https://openstax.org/books/college-physics-2e/pages/18-1-static-electricity-and-charge-conservation-of-charge
  - OpenStax — «College Physics 2e» (2022) — «19.1 Electric Potential Energy: Potential Difference» — https://openstax.org/books/college-physics-2e/pages/19-1-electric-potential-energy-potential-difference
  - OpenStax — «College Physics 2e» (2022) — «20.1 Current» — https://openstax.org/books/college-physics-2e/pages/20-1-current
  - OpenStax — «College Physics 2e» (2022) — «20.4 Electric Power and Energy» — https://openstax.org/books/college-physics-2e/pages/20-4-electric-power-and-energy
  - OpenStax — «College Physics 2e» (2022) — «21.1 Resistors in Series and Parallel» — https://openstax.org/books/college-physics-2e/pages/21-1-resistors-in-series-and-parallel
  - OpenStax — «College Physics 2e» (2022) — «22.1 Magnets» — https://openstax.org/books/college-physics-2e/pages/22-1-magnets
  - PhET Interactive Simulations — «Circuit Construction Kit: DC» — https://phet.colorado.edu/en/simulations/circuit-construction-kit-dc
limites:
  - Es una introducción de física general; no sustituye cursos de electromagnetismo con cálculo ni la normativa de instalaciones eléctricas.
  - No se debe experimentar con corriente de pared (120/220 V), aparatos abiertos ni baterías de alta capacidad; todas las actividades propuestas usan simulaciones o pilas de bajo voltaje.
  - Los modelos de circuito idealizados omiten resistencia interna de baterías, calentamiento de cables y efectos de corriente alterna; para instalaciones reales se requiere personal calificado.
---

## Qué vas a encontrar aquí

La electricidad hace funcionar lámparas, teléfonos, motores y computadoras, pero suele explicarse con palabras que parecen magia: voltaje, corriente, resistencia, potencia. Esta ficha las conecta con una imagen física clara: cargas que se mueven, energía que se transfiere y materiales que se oponen en mayor o menor medida a ese movimiento.

También verás por qué electricidad y magnetismo no son dos temas separados: una corriente crea campos magnéticos, un imán en movimiento puede inducir corriente y la luz misma es una onda electromagnética.

## Carga y corriente

La materia contiene partículas con **carga eléctrica**: protones con carga positiva, electrones con carga negativa y neutrones sin carga. En un objeto neutro, las cargas positivas y negativas se compensan. Al frotar ciertos materiales, los electrones pasan de uno a otro y los objetos quedan con carga neta distinta; la carga total se conserva.

En los metales, algunos electrones están poco ligados al átomo y pueden moverse por el material. Esa movilidad explica la **corriente eléctrica**: el flujo ordenado de carga a través de una sección del conductor. Si en un alambre pasan `ΔQ` coulombs en un tiempo `Δt`, la corriente es:

`I = ΔQ / Δt`

La unidad de corriente es el **ampere** (A), que equivale a un coulomb por segundo (1 C/s). La corriente convencional se dibuja del polo positivo al negativo, aunque en los metales los electrones se mueven en sentido contrario; para analizar circuitos, lo importante es ser consistente con la convención.

## Voltaje, energía y resistencia

El **voltaje** o diferencia de potencial (`V`) indica cuánta energía se transfiere por unidad de carga entre dos puntos. Se mide en **volts** (V): un volt es un joule por coulomb (1 J/C). Una pila de 1.5 V entrega 1.5 J de energía a cada coulomb que pasa por el circuito idealizado. El voltaje no es «cantidad de corriente»: es el empuje energético que puede mover la carga.

La **resistencia** (`R`) mide la oposición al paso de la corriente; se mide en **ohms** (Ω). Depende del material, la longitud, el área de la sección y la temperatura: un alambre largo y delgado resiste más que uno corto y grueso del mismo material.

Para muchos materiales a temperatura constante, la **ley de Ohm** relaciona las tres magnitudes:

`V = I · R`

De ahí salen `I = V / R` y `R = V / I`. Si una resistencia de 100 Ω se conecta a una pila de 9 V, circulan `I = 9 / 100 = 0.09 A` (90 mA). Si la resistencia se duplica con el mismo voltaje, la corriente se reduce a la mitad. No todos los dispositivos son óhmicos: un diodo, un filamento incandescente o un gas ionizado no siguen una proporción lineal constante.

La **potencia eléctrica** es la rapidez con que se transfiere energía:

`P = V · I = I² R = V² / R`

Se mide en **watts** (W = J/s). Una lámpara de 60 W conectada a 120 V idealmente consume `I = P/V = 0.5 A` y tiene una resistencia efectiva de `R = V/I = 240 Ω`. La energía consumida se obtiene multiplicando potencia por tiempo; por eso el recibo eléctrico habla de kWh: 1 kW durante 1 hora.

## Circuitos en serie y en paralelo

Un **circuito** es un camino cerrado por el que puede circular corriente. Sus elementos pueden conectarse de dos formas básicas:

| Propiedad | En serie | En paralelo |
|---|---|---|
| Camino de la corriente | Uno solo | Varios caminos que se bifurcan |
| Corriente | La misma en todos los elementos | Se reparte entre ramas |
| Voltaje | Se reparte; la suma es el total | El mismo en cada rama |
| Resistencia equivalente | `R_eq = R₁ + R₂ + ...` | `1/R_eq = 1/R₁ + 1/R₂ + ...` |
| Si falla un elemento | Se interrumpe el circuito | Las demás ramas siguen funcionando |

Ejemplo: dos resistencias de 10 Ω y 20 Ω.

- En serie: `R_eq = 10 + 20 = 30 Ω`. Con 12 V, `I = 12/30 = 0.4 A`; los voltajes son `V₁ = 0.4×10 = 4 V` y `V₂ = 0.4×20 = 8 V`, que suman 12 V.
- En paralelo: `1/R_eq = 1/10 + 1/20 = 0.15`, así que `R_eq = 1/0.15 ≈ 6.67 Ω`. Con 12 V, cada rama tiene 12 V: por la de 10 Ω circulan 1.2 A y por la de 20 Ω, 0.6 A; la corriente total es 1.8 A.

El paralelo tiene resistencia equivalente menor que la rama más pequeña porque ofrece más caminos. Por eso las instalaciones domésticas conectan los tomacorrientes en paralelo: cada aparato recibe el mismo voltaje y puede encenderse o apagarse sin cortar a los demás.

## Magnetismo e inducción

Un imán tiene dos polos, norte y sur, que no se pueden aislar: al partir un imán se obtienen dos imanes con ambos polos. Polos iguales se repelen y polos distintos se atraen. La Tierra se comporta como un gran imán, por eso una brújula se orienta.

La conexión con la electricidad es doble:

- **Corriente → magnetismo:** una corriente eléctrica produce un campo magnético a su alrededor (Oersted lo observó en 1820). Un electroimán es un alambre enrollado en forma de bobina; al pasar corriente, genera un campo magnético que puede atraer objetos de hierro.
- **Magnetismo → electricidad:** un campo magnético variable o el movimiento relativo entre un imán y una bobina induce una corriente (ley de Faraday). Los generadores de las plantas eléctricas convierten energía mecánica en eléctrica por inducción; los transformadores usan inducción con corriente alterna para cambiar el voltaje.

Los motores eléctricos aprovechan la fuerza que un campo magnético ejerce sobre una corriente: la energía eléctrica se convierte en movimiento. Motores, generadores y transformadores son aplicaciones del mismo electromagnetismo.

## Seguridad eléctrica básica

La corriente de pared puede ser mortal: no se experimenta con ella. Reglas mínimas:

- No introduzcas objetos metálicos en enchufes, aparatos enchufados ni fuentes de alimentación.
- No uses aparatos eléctricos con las manos mojadas ni cerca de agua; una descarga puede ser grave.
- Los circuitos domésticos tienen fusibles o interruptores automáticos; si uno se dispara, hay una causa que debe revisar una persona calificada.
- En experimentos escolares, usa solo pilas de 1.5 V o fuentes de bajo voltaje, cables con aislamiento y componentes diseñados para ese voltaje. Nunca conectes una pila directamente con un alambre de polo a polo: puede calentarse y dañarse.
- Si hay olor a quemado, chispas o calentamiento anormal, desconecta desde un lugar seguro y avisa a un adulto o a personal calificado.

La [Práctica — circuito en serie y en paralelo](practica-circuito-serie-paralelo.html) usa una simulación y, opcionalmente, pilas de bajo voltaje para comprobar estas ideas sin riesgo.

## Cómo comprobar lo aprendido

- Explica con tus palabras la diferencia entre voltaje, corriente y resistencia usando la analogía de un circuito hidráulico, y señala los límites de la analogía.
- Una resistencia de 220 Ω se conecta a 5 V. Calcula corriente y potencia.
- Tienes tres resistencias de 100 Ω. Calcula la resistencia equivalente si las conectas todas en serie, todas en paralelo y dos en paralelo con la tercera en serie.
- ¿Por qué las luces de una casa están en paralelo y no en serie?
- Describe una situación cotidiana donde se convierta energía mecánica en eléctrica y otra donde ocurra lo inverso.

## Preguntas para seguir explorando

- ¿Cómo se genera y se transporta la electricidad que llega a tu casa?
- ¿Qué diferencia hay entre corriente directa y corriente alterna?
- ¿Qué son los semiconductores y por qué hicieron posibles los transistores y las computadoras?

## Lo que esta ficha no resuelve

- No enseña cálculo de campos eléctricos y magnéticos con integrales ni ecuaciones de Maxwell completas.
- No sustituye la revisión de un electricista ni el cumplimiento de códigos de instalación; la seguridad domiciliaria requiere personal certificado.
- Los circuitos analizados son idealizados: no incluyen capacitores, inductores, corriente alterna en régimen ni efectos de alta frecuencia.
