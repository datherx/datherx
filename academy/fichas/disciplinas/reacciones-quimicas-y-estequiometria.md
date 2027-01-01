---
titulo: "Reacciones químicas y estequiometría: balancear, predecir y calcular"
slug: reacciones-quimicas-y-estequiometria
tipo: disciplina
disciplina: Química
tema: Ecuaciones químicas, tipos de reacción, mol, reactivo limitante y rendimiento
nivel: inicial
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo escribir y balancear ecuaciones químicas, reconocer los tipos principales de reacción y usar relaciones molares para calcular cantidades, identificar el reactivo limitante y estimar rendimientos.
prerrequisitos:
  - Conocer átomos, enlaces y la conservación de la masa
  - Manejar cálculos con proporciones y factores de conversión
fundamentos:
  - Una ecuación química balanceada representa la conservación de átomos y masa
  - Los coeficientes indican proporciones molares entre reactivos y productos
  - Las reacciones se clasifican en síntesis, descomposición, desplazamiento, doble desplazamiento, combustión y redox
  - El reactivo limitante determina la cantidad máxima de producto
  - El rendimiento porcentual compara lo obtenido con lo predicho teóricamente
relaciones:
  - prerrequisito:atomos-enlaces-y-reacciones
  - relacionado_con:practica-conservacion-de-masa
  - relacionado_con:disoluciones-acidos-y-bases
  - relacionado_con:calor-termodinamica-y-energia
  - relacionado_con:reacciones-quimicas-y-estequiometria
fuentes:
  - OpenStax — «Chemistry 2e» (2019) — «4 Stoichiometry of Chemical Reactions» — https://openstax.org/books/chemistry-2e/pages/4-introduction
  - OpenStax — «Chemistry 2e» (2019) — «4.1 Writing and Balancing Chemical Equations» — https://openstax.org/books/chemistry-2e/pages/4-1-writing-and-balancing-chemical-equations
  - OpenStax — «Chemistry 2e» (2019) — «4.2 Classifying Chemical Reactions» — https://openstax.org/books/chemistry-2e/pages/4-2-classifying-chemical-reactions
  - OpenStax — «Chemistry 2e» (2019) — «4.3 Reaction Stoichiometry» — https://openstax.org/books/chemistry-2e/pages/4-3-reaction-stoichiometry
  - OpenStax — «Chemistry 2e» (2019) — «4.4 Reaction Yields» — https://openstax.org/books/chemistry-2e/pages/4-4-reaction-yields
  - PhET Interactive Simulations — «Balancing Chemical Equations» — https://phet.colorado.edu/en/simulations/balancing-chemical-equations
limites:
  - Es una introducción de química general; no sustituye cursos de cinética, equilibrio o química analítica cuantitativa.
  - Los cálculos de esta ficha suponen reacciones completas y sustancias puras; en el laboratorio real influyen impurezas, reacciones secundarias, pérdidas y errores de medición.
  - No da procedimientos para manipular reactivos peligrosos ni para síntesis químicas; las prácticas asociadas usan materiales de cocina y bajo riesgo.
---

## Qué vas a encontrar aquí

Una reacción química no es magia: los átomos que había al inicio siguen ahí al final, solo reorganizados en sustancias distintas. La **estequiometría** es la parte de la química que cuenta esos átomos y calcula cuánto reactivo se necesita y cuánto producto se espera obtener.

Esta ficha continúa lo visto en [Átomos, enlaces y reacciones](atomos-enlaces-y-reacciones.html): aquí el foco está en escribir ecuaciones balanceadas, reconocer patrones de reacción y resolver problemas de cantidades con el mol como puente.

## De la ecuación balanceada al mol

Una ecuación química usa fórmulas y coeficientes para mostrar qué reacciona y qué se produce. En:

`N₂(g) + 3 H₂(g) → 2 NH₃(g)`

los coeficientes 1, 3 y 2 indican proporciones de moléculas y también de moles: 1 mol de nitrógeno reacciona con 3 mol de hidrógeno para formar 2 mol de amoníaco. Los coeficientes no son masas ni volúmenes; son razones molares.

Para balancear por inspección:

1. Escribe las fórmulas correctas de reactivos y productos.
2. Cuenta cada tipo de átomo en ambos lados.
3. Ajusta coeficientes (nunca subíndices) empezando por elementos que aparecen en una sola sustancia de cada lado.
4. Revisa todos los elementos y simplifica si es posible.

La masa se conserva porque los átomos no se crean ni se destruyen. La [Práctica — conservación de la masa](practica-conservacion-de-masa.html) lo comprueba con una reacción gaseosa en un recipiente cerrado.

## Tipos principales de reacción

| Tipo | Patrón general | Ejemplo | Pista para reconocerlo |
|---|---|---|---|
| Síntesis o combinación | A + B → AB | 2 H₂ + O₂ → 2 H₂O | Dos o más reactivos forman un producto |
| Descomposición | AB → A + B | 2 H₂O → 2 H₂ + O₂ | Un reactivo se separa en varios productos |
| Desplazamiento simple | A + BC → AC + B | Zn + 2 HCl → ZnCl₂ + H₂ | Un elemento desplaza a otro |
| Doble desplazamiento | AB + CD → AD + CB | AgNO₃ + NaCl → AgCl + NaNO₃ | Intercambio de partes entre compuestos |
| Combustión | combustible + O₂ → CO₂ + H₂O | CH₄ + 2 O₂ → CO₂ + 2 H₂O | Reacciona con oxígeno y libera energía |
| Neutralización | ácido + base → sal + agua | HCl + NaOH → NaCl + H₂O | Es un caso de doble desplazamiento |

Estas categorías se solapan: toda combustión implica redox (cambios de número de oxidación), y algunas reacciones de precipitación forman un sólido que se separa de una disolución. Reconocer el patrón ayuda a predecir productos, pero no sustituye el balanceo ni la comprobación experimental.

## Cálculos estequiométricos

El **mol** es la cantidad de sustancia que contiene `6.022 × 10²³` entidades (átomos, moléculas o iones). La masa molar de un compuesto suma las masas atómicas de sus elementos; por ejemplo, el agua (H₂O) tiene una masa molar aproximada de 18.02 g/mol.

La ruta típica es: masa de reactivo → moles de reactivo → moles de producto (con la razón de coeficientes) → masa de producto. Ejemplo: ¿qué masa de NH₃ se obtiene con 28.0 g de N₂ y exceso de H₂?

1. Moles de N₂: `28.0 g ÷ 28.02 g/mol ≈ 1.00 mol`.
2. Razón: 1 mol N₂ produce 2 mol NH₃ → `2.00 mol NH₃`.
3. Masa: `2.00 mol × 17.03 g/mol ≈ 34.1 g NH₃`.

En disoluciones se usa la molaridad (`M = mol/L`) para obtener moles a partir de volumen. En gases ideales, el volumen molar a condiciones estándar es aproximadamente 22.4 L/mol, aunque las condiciones reales pueden variar.

## Reactivo limitante y rendimiento

Cuando los reactivos no están en proporción estequiométrica, el que se agota primero es el **reactivo limitante**; el otro queda en exceso. Para identificarlo:

- Calcula los moles de producto que podría formar cada reactivo.
- El menor valor es el máximo teórico, y ese reactivo es el limitante.

Ejemplo: con 1 mol de N₂ y 2 mol de H₂ (en vez de 3 mol necesarios para el N₂), el H₂ es limitante: 2 mol H₂ forman `2 × 2/3 ≈ 1.33 mol NH₃`, y sobra nitrógeno.

El **rendimiento teórico** es la cantidad calculada; el **rendimiento real** es lo que se obtiene en el laboratorio. El rendimiento porcentual es:

`rendimiento (%) = (rendimiento real / rendimiento teórico) × 100`

Si se esperaban 34.1 g de NH₃ y solo se obtienen 25.0 g, el rendimiento es `(25.0 / 34.1) × 100 ≈ 73.3 %`. Un rendimiento mayor a 100 % suele indicar producto impuro o error de medición, no una violación de la conservación de la masa.

## Estequiometría redox y límites del modelo

En reacciones redox hay transferencia de electrones y los números de oxidación cambian. El método de semirreacciones se estudia con más detalle en cursos posteriores; por ahora basta reconocer que la masa y la carga se conservan y que el balanceo debe cumplir ambas.

Los cálculos anteriores son ideales. En un proceso real hay que considerar pureza de reactivos, reacciones paralelas, velocidad de reacción, equilibrio químico (no toda reacción llega al 100 %), pérdidas al manejar líquidos y gases, y temperatura. Cuando estos factores importan, se diseña un experimento con controles y se reporta el rendimiento y las condiciones.

## Cómo comprobar lo aprendido

- Balancea: `Fe + O₂ → Fe₂O₃` y clasifica la reacción.
- Con `2 H₂ + O₂ → 2 H₂O`, calcula la masa de agua que se forma con 4.0 g de H₂ y oxígeno en exceso.
- Si reaccionan 2 mol de H₂ con 1 mol de O₂, ¿cuál es el limitante? ¿Sobra algo?
- Un experimento predice 10.0 g de producto y se obtienen 8.2 g. Calcula el rendimiento porcentual y propone dos causas posibles de la diferencia.
- Explica por qué no se pueden cambiar los subíndices de `H₂O` a `H₂O₂` para balancear una ecuación.

## Preguntas para seguir explorando

- ¿Cómo se balancean reacciones redox con el método de semirreacciones?
- ¿Por qué una reacción puede ser termodinámicamente favorable pero muy lenta?
- ¿Cómo se relaciona la estequiometría con la contaminación atmosférica o con la producción industrial de fertilizantes?

## Lo que esta ficha no resuelve

- No enseña equilibrio químico, cinética detallada, electroquímica ni química analítica.
- No cubre reacciones orgánicas específicas ni mecanismos; eso se introduce en [Química orgánica y polímeros](organica-y-polimeros.html).
- No autoriza a manipular reactivos de laboratorio sin supervisión; la estequiometría es una herramienta de cálculo, no un protocolo de seguridad.
