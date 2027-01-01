---
titulo: "Práctica — oferta, demanda y equilibrio con hoja de cálculo"
slug: practica-oferta-demanda-con-hoja-de-calculo
tipo: practica
disciplina: Economía
tema: Curvas de oferta y demanda, tablas, equilibrio, desplazamientos, precio máximo y análisis de sensibilidad
nivel: inicial
estado: verificado
fecha_revision: 2026-12-30
resumen: Construir en una hoja de cálculo una tabla de oferta y demanda, calcular el precio y la cantidad de equilibrio, simular desplazamientos y un precio máximo, y explicar los resultados.
prerrequisitos:
  - Leer coordenadas en un plano cartesiano
  - Resolver una ecuación lineal sencilla
fundamentos:
  - La demanda muestra la cantidad que los compradores desean a cada precio; la oferta, la que los vendedores desean ofrecer
  - El equilibrio ocurre donde la cantidad demandada iguala la cantidad ofrecida
  - Un desplazamiento de la curva (por ingreso, costos, tecnología, expectativas) cambia el equilibrio
  - Un precio máximo por debajo del equilibrio genera escasez; un precio mínimo por encima genera excedente
  - Los modelos son simplificaciones y sus supuestos deben explicitarse
relaciones:
  - aplicacion_de:oferta-demanda-y-mercados
  - relacionado_con:economia-escasez-y-costo-de-oportunidad
  - relacionado_con:funciones-y-cambio
  - relacionado_con:estadistica-descriptiva-e-inferencial
  - relacionado_con:practica-leer-indicadores-economicos
fuentes:
  - OpenStax — «Principles of Economics 3e» (2022) — «3.1 Demand, Supply, and Equilibrium in Markets for Goods and Services» — https://openstax.org/books/principles-economics-3e/pages/3-1-demand-supply-and-equilibrium-in-markets-for-goods-and-services
  - OpenStax — «Principles of Economics 3e» (2022) — «3.2 Shifts in Demand and Supply for Goods and Services» — https://openstax.org/books/principles-economics-3e/pages/3-2-shifts-in-demand-and-supply-for-goods-and-services
  - OpenStax — «Principles of Economics 3e» (2022) — «3.3 Changes in Equilibrium Price and Quantity: The Four-Step Process» — https://openstax.org/books/principles-economics-3e/pages/3-3-changes-in-equilibrium-price-and-quantity-the-four-step-process
  - OpenStax — «Principles of Economics 3e» (2022) — «3.4 Price Ceilings and Price Floors» — https://openstax.org/books/principles-economics-3e/pages/3-4-price-ceilings-and-price-floors
  - OpenStax — «Principles of Economics 3e» (2022) — «5.1 Price Elasticity of Demand and Price Elasticity of Supply» — https://openstax.org/books/principles-economics-3e/pages/5-1-price-elasticity-of-demand-and-price-elasticity-of-supply
limites:
  - Es un ejercicio con datos hipotéticos y funciones lineales; no representa un mercado real ni estima elasticidades empíricas.
  - El modelo de oferta y demanda supone competencia, información y otras condiciones que no siempre se cumplen; no incorpora externalidades, poder de mercado ni dinero en el corto plazo.
  - No sustituye un curso de microeconomía ni análisis de políticas públicas; las conclusiones normativas requieren discutir objetivos y valores.
  - Riesgo bajo: hoja de cálculo y calculadora.
---

## Qué vas a hacer

Modelarás un mercado ficticio de café con una hoja de cálculo. Construirás las tablas de demanda y oferta, encontrarás el equilibrio, graficarás las curvas y simularás tres cambios: un aumento de la demanda, un impuesto o costo mayor y un precio máximo. Al final explicarás qué predice el modelo y qué no.

## Materiales

- Hoja de cálculo (LibreOffice Calc, Google Sheets u otra).
- Papel o documento para anotar conclusiones.
- **Riesgo bajo.**

## Datos iniciales (hipotéticos)

Usa cantidades en miles de kg al mes y precios en pesos por kg:

| Precio | Cantidad demandada | Cantidad ofrecida |
|---|---|---|
| 20 | 100 | 40 |
| 30 | 80 | 55 |
| 40 | 60 | 70 |
| 50 | 40 | 85 |
| 60 | 20 | 100 |

### 1. Encuentra el equilibrio

En la hoja:

1. Copia la tabla.
2. Calcula la diferencia `Demanda − Oferta` en cada fila: en precio 20 es +60; en 30, +25; en 40, −10; en 50, −45; en 60, −80.
3. El cruce está entre 30 y 40. Interpola: `30 + 10 × 25 / (25 + 10) ≈ 37.14`; la cantidad correspondiente es aproximadamente 65.7.
4. Comprueba con las funciones lineales que representan esa tabla: `Qd = 140 − 2P` y `Qs = 10 + 1.5P`. Igualando: `140 − 2P = 10 + 1.5P`, de donde `130 = 3.5P`, `P ≈ 37.14` y `Q ≈ 65.7`.

### 2. Grafica

Inserta un gráfico de dispersión con líneas: precio en el eje vertical y cantidad en el horizontal (o al revés, sé consistente y explica la convención que uses). Rotula los ejes y las curvas.

### 3. Simula cambios

- **Aumento de demanda:** si el ingreso sube, la demanda se desplaza a `Qd = 160 - 2P`. Calcula nuevo equilibrio.
- **Aumento de costos:** la oferta se desplaza a `Qs = -5 + 1.5P`. Calcula nuevo equilibrio.
- **Precio máximo:** fija un precio máximo de $30 con la demanda y oferta iniciales. Calcula cantidad demandada, cantidad ofrecida y escasez (`Qd - Qs`).

### 4. Elasticidad sencilla

Con el arco de precios 30–40 y la demanda inicial `Qd = 140 − 2P`:

- `Q` pasa de 80 a 60; `P` pasa de 30 a 40.
- Elasticidad precio (método del punto medio) = `(ΔQ / Q_medio) / (ΔP / P_medio) = (−20/70) / (10/35) ≈ −1`.

Interpreta: un aumento de 1 % en el precio se asocia con una caída cercana a 1 % en la cantidad demandada en ese tramo.

### 5. Interpreta

Escribe un párrafo con:

- El equilibrio inicial y final.
- Qué dirección tomaron precio y cantidad.
- Quién se beneficia o perjudica con el precio máximo.
- Dos supuestos del modelo que podrían no cumplirse en la vida real.

## Preguntas de análisis

1. ¿Por qué un precio máximo puede empeorar la escasez en lugar de resolverla?
2. ¿Qué diferencia hay entre moverse a lo largo de una curva y desplazar la curva?
3. ¿Qué pasaría si la demanda fuera muy inelástica en el corto plazo?
4. ¿Qué datos reales necesitarías para estimar la demanda de café en tu ciudad?

## Criterios de autoevaluación

| Criterio | Logrado | Por mejorar |
|---|---|---|
| Las fórmulas y el equilibrio están bien calculados | | |
| La gráfica está rotulada y es legible | | |
| Simulé los tres escenarios correctamente | | |
| Interpreté resultados sin exagerar causalidad | | |
| Enuncié supuestos y límites del modelo | | |

## Límites de esta práctica

- Los datos y funciones son ficticios; no sirven para predecir precios reales.
- El modelo lineal es una simplificación para aprender conceptos, no una estimación econométrica.
- No da recomendaciones de política pública ni de negocios.
