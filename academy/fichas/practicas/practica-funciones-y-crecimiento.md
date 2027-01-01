---
titulo: "Práctica — funciones, crecimiento lineal y exponencial"
slug: practica-funciones-y-crecimiento
tipo: practica
disciplina: Matemáticas
tema: Tablas, tasas de cambio y comparación de modelos lineal y exponencial
nivel: inicial
estado: verificado
fecha_revision: 2026-12-30
resumen: Construir tablas y gráficas para dos situaciones inventadas (un ahorro con depósito fijo y otro con interés porcentual), calcular tasas de cambio y comparar cuándo conviene cada modelo, con una estimación honesta de errores y límites.
prerrequisitos:
  - Manejar razones, porcentajes y operaciones con decimales
  - Leer coordenadas en una gráfica
fundamentos:
  - La tasa de cambio promedio se calcula como cambio en la salida entre cambio en la entrada
  - Un crecimiento lineal suma una cantidad constante; uno exponencial multiplica por un factor constante
  - Las tablas y gráficas permiten comparar modelos y detectar patrones
  - Los modelos tienen dominio y supuestos que deben declararse
relaciones:
  - aplicacion_de:funciones-y-cambio
  - relacionado_con:razones-y-fracciones-equivalentes
  - relacionado_con:probabilidad
  - relacionado_con:economia-escasez-y-costo-de-oportunidad
fuentes:
  - OpenStax — «Prealgebra 2e» (2020) — «5.6 Ratios and Rate» — https://openstax.org/books/prealgebra-2e/pages/5-6-ratios-and-rate
  - OpenStax — «Introductory Statistics 2e» — «1 Introduction» — https://openstax.org/books/introductory-statistics-2e/pages/1-introduction
  - OpenIntro — «OpenIntro Statistics» — https://www.openintro.org/book/os/
  - Python Software Foundation — «statistics — Funciones estadísticas» — https://docs.python.org/es/3/library/statistics.html
limites:
  - Es un ejercicio de modelado con datos inventados; no constituye asesoría financiera ni predicción económica.
  - Los modelos lineal y exponencial son simplificaciones. En situaciones reales hay inflación, impuestos, comisiones, topes y cambios de tasa que no se incluyen.
  - Riesgo bajo: solo requiere papel, calculadora o una hoja de cálculo; no se maneja dinero real.
---

## Qué vas a hacer

Vas a comparar dos formas de crecer: **sumar una cantidad fija** y **multiplicar por un porcentaje**. Para eso construirás dos tablas, las graficarás, calcularás tasas de cambio y responderás una pregunta concreta: ¿en qué momento una opción supera a la otra y qué supuestos hay detrás de esa conclusión?

## Materiales y seguridad

- Papel cuadriculado o cuaderno, lápiz, regla y calculadora (o una hoja de cálculo / Python si prefieres).
- No necesitas dinero real ni cuentas bancarias.
- **Riesgo bajo.** Si usas una hoja de cálculo, verifica que las fórmulas estén copiadas correctamente antes de confiar en los resultados.

## Situación inventada

Dos personas empiezan con $1,000 imaginarios:

- **Ahorro A (lineal):** cada mes agrega $200 exactos y no recibe intereses.
- **Ahorro B (exponencial):** no agrega nada más, pero su saldo crece 10 % cada mes.

En ambos casos, `t` es el tiempo en meses y `S` el saldo en pesos.

## Paso a paso

### 1. Completa las tablas

Calcula el saldo para `t = 0, 1, 2, 3, 6, 12` meses. Para el ahorro B, multiplica por 1.10 cada mes (no sumes 10 % del valor inicial).

| Meses | Ahorro A ($) | Ahorro B ($) |
|---:|---:|---:|
| 0 | 1,000 | 1,000 |
| 1 | | |
| 2 | | |
| 3 | | |
| 6 | | |
| 12 | | |

### 2. Calcula tasas de cambio

Para el ahorro A, calcula la diferencia entre meses consecutivos. Para el ahorro B, calcula el cociente entre meses consecutivos.

| Intervalo | Cambio en A (diferencia) | Cambio en B (cociente) |
|---|---|---|
| 0 → 1 | | |
| 1 → 2 | | |
| 2 → 3 | | |

Responde: ¿qué es constante en cada caso? Escribe las fórmulas `A(t) = ...` y `B(t) = ...`.

### 3. Haz una gráfica con los ejes correctos

Dibuja una gráfica de puntos o líneas con:

- eje horizontal: meses (0 a 12, marca cada unidad o cada dos);
- eje vertical: saldo en pesos (empieza en 0, indica la escala);
- dos series distintas (color o símbolo diferente) y una leyenda;
- título que diga qué se compara.

Si usas una hoja de cálculo, genera una tabla y un gráfico de líneas; revisa que ambas series estén en el mismo eje vertical.

### 4. Responde preguntas con cálculo y oración

1. ¿Cuánto vale cada ahorro a los 12 meses?
2. ¿En qué mes aproximado el ahorro B supera al A? Calcula los valores alrededor de ese mes.
3. ¿Qué pasa a los 24 meses? Extiende la tabla y discute si tiene sentido suponer que la tasa de 10 % sigue igual durante dos años.
4. ¿Qué tasa de cambio promedio tiene el ahorro B entre el mes 0 y el 12? ¿Por qué no es constante?

### 5. Escribe tu conclusión

Redacta un párrafo breve con esta estructura:

> Con una tasa fija de $200 mensuales, el ahorro A crece de forma **...**; con 10 % mensual, el ahorro B crece de forma **...**. A los 12 meses, la diferencia es **...**. El modelo B supera al A alrededor del mes **...**, pero esta conclusión depende de suponer **...**. Si la tasa cambiara a **...**, el resultado sería **...**.

## Ejemplo parcial (resuelto)

| Mes | A | B |
|---:|---:|---:|
| 0 | 1000 | 1000 |
| 1 | 1200 | 1100 |
| 2 | 1400 | 1210 |
| 3 | 1600 | 1331 |

A tiene diferencia constante de 200: `A(t) = 1000 + 200t`. B tiene cociente constante de 1.10: `B(t) = 1000 · (1.10)^t`. Al mes 2, A todavía es mayor (1400 > 1210) y al mes 12 también (3400 > 3138). Si se extiende la tabla, B alcanza a A entre el mes 14 y el 15: al mes 14, B ≈ 3797 y A = 3800; al mes 15, B ≈ 4177 y A = 4000. Calcula tú esos valores y comprueba el cruce con tus propias operaciones.

## Criterios de autoevaluación

| Criterio | Logrado | Por mejorar |
|---|---|---|
| Completé las tablas sin errores de cálculo | | |
| Calculé diferencias y cocientes correctamente | | |
| Mi gráfica tiene ejes, escala, leyenda y título | | |
| Escribí las dos fórmulas con su significado | | |
| Encontré el punto de cruce con cálculos | | |
| Mi conclusión menciona supuestos y límites | | |

## Límites de esta práctica

- No modela inflación, impuestos, comisiones ni riesgo; sirve para entender la diferencia matemática entre sumar y multiplicar.
- En la vida real las tasas no son constantes y los fenómenos tienen límites (una población no crece exponencialmente para siempre).
- Si usas una herramienta de hoja de cálculo, el resultado depende de las fórmulas; revisa los valores de la tabla antes de concluir.
