---
titulo: "Práctica — circuito en serie y en paralelo"
slug: practica-circuito-serie-paralelo
tipo: practica
disciplina: Física
tema: Corriente, voltaje, resistencia y potencia en circuitos
nivel: inicial
estado: verificado
fecha_revision: 2026-12-30
resumen: Armar y analizar circuitos en serie y en paralelo con una simulación (y opcionalmente con pilas de 1.5 V), medir o calcular corriente, voltaje y potencia, y explicar por qué las conexiones domésticas usan paralelo.
prerrequisitos:
  - Conocer voltaje, corriente, resistencia y ley de Ohm
  - Manejar operaciones con decimales
fundamentos:
  - En serie la corriente es la misma; en paralelo el voltaje es el mismo
  - La resistencia equivalente depende de la conexión
  - La potencia disipada se calcula con P = V I = I² R
  - Los circuitos reales tienen límites de corriente y calentamiento
relaciones:
  - aplicacion_de:electricidad-magnetismo-y-circuitos
  - relacionado_con:funciones-y-cambio
  - relacionado_con:practica-densidad-con-agua
fuentes:
  - OpenStax — «College Physics 2e» (2022) — «20.1 Current» — https://openstax.org/books/college-physics-2e/pages/20-1-current
  - OpenStax — «College Physics 2e» (2022) — «20.4 Electric Power and Energy» — https://openstax.org/books/college-physics-2e/pages/20-4-electric-power-and-energy
  - OpenStax — «College Physics 2e» (2022) — «21.1 Resistors in Series and Parallel» — https://openstax.org/books/college-physics-2e/pages/21-1-resistors-in-series-and-parallel
  - PhET Interactive Simulations — «Circuit Construction Kit: DC» — https://phet.colorado.edu/en/simulations/circuit-construction-kit-dc
limites:
  - La práctica se hace con una simulación o, como máximo, con pilas de 1.5 V y componentes de bajo voltaje. Nunca uses tomacorrientes, instalaciones de pared ni baterías de alto voltaje.
  - Es un ejercicio introductorio con resistencias ideales; no reemplaza el análisis de circuitos con capacitores, inductores o corriente alterna.
  - Si usas componentes físicos, un cortocircuito puede calentar cables o dañar la pila; verifica conexiones antes de energizar y no dejes el circuito conectado sin supervisión.
---

## Qué vas a hacer

Vas a comparar un circuito en serie con uno en paralelo usando la misma pila y resistencias equivalentes. Primero predecirás qué pasará, luego lo comprobarás en la simulación o con componentes de bajo voltaje y finalmente explicarás la diferencia con cálculos de corriente, voltaje y potencia.

## Materiales y seguridad

**Opción A (recomendada, sin riesgo eléctrico):** una computadora o tableta con la simulación «Circuit Construction Kit: DC» de PhET, ya sea en línea o descargada por tu docente. Cuaderno, calculadora.

**Opción B (con supervisión de un adulto):**

- 2 pilas AA de 1.5 V en portapilas (máximo 3 V en total).
- 2 o 3 bombillas pequeñas con portalámparas para bajo voltaje y cables con pinzas de cocodrilo aisladas.
- Resistores de bajo valor (por ejemplo, 100 Ω) si el docente los proporciona.
- **Nunca** uses la corriente de pared (120/220 V), fuentes de computadora abiertas, baterías de celular o de auto, ni cables pelados sin aislamiento.

**Riesgo bajo.** No cortocircuites las pilas uniendo sus polos con un cable; no dejes el circuito conectado más de lo necesario. Si un cable o componente se calienta, desconecta de inmediato.

## Paso a paso

### 1. Predice antes de armar

Dibuja dos circuitos con una pila de 6 V y dos resistencias, `R₁ = 100 Ω` y `R₂ = 200 Ω`:

- Circuito A: ambas en serie.
- Circuito B: ambas en paralelo.

Sin calcular todavía, escribe tu predicción: ¿en cuál circula más corriente total? ¿en cuál se ve más brillante una bombilla conectada en la rama de 100 Ω? ¿por qué?

### 2. Calcula valores esperados

Completa la tabla usando la ley de Ohm y las fórmulas de resistencia equivalente:

| Magnitud | Circuito A (serie) | Circuito B (paralelo) |
|---|---:|---:|
| Resistencia equivalente (Ω) | | |
| Corriente total con 6 V (A) | | |
| Voltaje en R₁ (V) | | |
| Voltaje en R₂ (V) | | |
| Corriente en R₁ (A) | | |
| Corriente en R₂ (A) | | |
| Potencia total (W) | | |

Comprueba que la potencia total coincide con `V · I_total`.

### 3. Arma y mide

En la simulación (o con componentes):

1. Construye el circuito en serie con una pila de 6 V y las dos resistencias.
2. Conecta el amperímetro en serie para medir la corriente total y el voltímetro en paralelo a través de cada resistencia.
3. Anota los valores medidos.
4. Repite con el circuito en paralelo.
5. Si usas bombillas físicas, observa su brillo y explica a qué se debe la diferencia.

No conectes el amperímetro en paralelo con la pila ni el voltímetro en serie: el primero puede provocar un cortocircuito y el segundo mide mal.

### 4. Compara y explica

Responde:

1. ¿Los valores medidos se parecen a los calculados? Si hay diferencia, ¿a qué puede deberse (tolerancia de resistencias, resistencia interna de la pila, cables)?
2. ¿Por qué en paralelo la resistencia equivalente es menor que la menor de las resistencias?
3. En una casa, ¿por qué los focos están en paralelo y no en serie? ¿Qué pasaría si se fundiera uno en serie?
4. Calcula cuánta energía consume en 2 horas un foco de 60 W conectado a 120 V idealmente (en kWh).
5. Si la pila pudiera entregar como máximo 0.5 A, ¿qué circuito exigiría más corriente y qué riesgo tendría?

## Tabla de registro

| Circuito | R_eq medida/calculada (Ω) | I total (A) | V en R₁ (V) | V en R₂ (V) | P total (W) | Observaciones |
|---|---:|---:|---:|---:|---:|---|
| Serie | | | | | | |
| Paralelo | | | | | | |

## Ejemplo guiado con datos inventados

Para 6 V, `R₁ = 100 Ω`, `R₂ = 200 Ω`:

- Serie: `R_eq = 300 Ω`; `I = 6/300 = 0.02 A`; `V₁ = 0.02×100 = 2 V`; `V₂ = 0.02×200 = 4 V`; `P = 6×0.02 = 0.12 W`.
- Paralelo: `R_eq = (100×200)/(100+200) ≈ 66.7 Ω`; `I_total = 6/66.7 ≈ 0.09 A`; cada rama recibe 6 V: `I₁ = 0.06 A`, `I₂ = 0.03 A`; `P ≈ 0.54 W`.

El paralelo consume más potencia con la misma pila porque ofrece menos resistencia total. En una instalación real eso importa: demasiados aparatos en paralelo pueden exceder la capacidad del circuito y disparar el interruptor.

## Criterios de autoevaluación

| Criterio | Logrado | Por mejorar |
|---|---|---|
| Predije antes de calcular y comparé con el resultado | | |
| Calculé resistencia equivalente y corrientes correctamente | | |
| Usé el amperímetro en serie y el voltímetro en paralelo | | |
| Registré datos y expliqué diferencias entre calculado y medido | | |
| Explico por qué las casas usan conexión en paralelo | | |
| Respeté las reglas de seguridad y no usé corriente de pared | | |

## Límites de esta práctica

- No mide resistencia interna de pilas, temperatura de resistencias ni efectos de corriente alterna.
- Los cálculos suponen resistencias óhmicas constantes y conexiones ideales.
- Si no tienes acceso a la simulación ni a materiales, puedes hacer solo los cálculos y dibujos; la parte experimental es una comprobación adicional, no un requisito para comprender el concepto.
