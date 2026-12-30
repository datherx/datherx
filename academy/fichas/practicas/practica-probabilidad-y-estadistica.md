---
titulo: "Práctica — simular azar y resumir datos con Python"
slug: practica-probabilidad-y-estadistica
tipo: practica
disciplina: Matemáticas
tema: Simulación de dados y monedas, frecuencias, media, dispersión e intervalos de confianza
nivel: inicial
estado: verificado
fecha_revision: 2026-12-29
resumen: Con un script de Python de biblioteca estándar, simular miles de lanzamientos de monedas y dados, comparar frecuencias con la probabilidad teórica, resumir los datos y observar cómo cambia la variabilidad al crecer la muestra.
prerrequisitos:
  - Haber leído Probabilidad y Estadística descriptiva e inferencial
  - Tener Python 3 instalado en una VM o entorno de práctica
fundamentos:
  - La frecuencia observada se acerca a la probabilidad teórica al crecer la muestra
  - La media y la desviación estándar resumen centro y dispersión
  - Las muestras pequeñas varían más que las grandes
  - Un intervalo de confianza por simulación muestra la incertidumbre de una estimación
  - Fijar una semilla permite repetir exactamente el experimento
relaciones:
  - prerrequisito:probabilidad
  - prerrequisito:estadistica-descriptiva-e-inferencial
  - aplicacion_de:probabilidad
  - aplicacion_de:estadistica-descriptiva-e-inferencial
  - relacionado_con:practica-complejidad
  - relacionado_con:investigar-y-verificar
fuentes:
  - Python Software Foundation — «random — Generador de números pseudoaleatorios» — https://docs.python.org/es/3/library/random.html
  - Python Software Foundation — «statistics — Funciones estadísticas» — https://docs.python.org/es/3/library/statistics.html
  - OpenStax — «Introductory Statistics 2e» — https://openstax.org/books/introductory-statistics-2e/pages/1-introduction
  - OpenIntro — «OpenIntro Statistics» — https://www.openintro.org/book/os/
limites:
  - Los números pseudoaleatorios de Python son reproducibles con semilla, pero no sirven para criptografía.
  - Es una práctica educativa de estadística descriptiva y simulación, no un análisis de datos reales ni una validación de un modelo científico.
  - Los resultados exactos varían al cambiar la semilla; las conclusiones son sobre el comportamiento general.
  - Solo usa biblioteca estándar: no requiere instalar NumPy ni pandas.
---

## Qué vas a practicar

Simularás el lanzamiento de una moneda y de un dado, compararás la frecuencia observada con la probabilidad teórica y construirás intervalos de confianza por simulación. Después responderás: ¿cuánto cambia el resultado si la muestra es de 10, 100 o 10 000 lanzamientos?

## Materiales y seguridad

Solo necesitas Python 3 y una terminal. Crea una carpeta temporal `/tmp/practica-estadistica-<tu-id>` y trabaja dentro. No uses datos personales ni instales paquetes. Riesgo: bajo.

```sh
taller="/tmp/practica-estadistica-$(id -u)"
mkdir -p "$taller"
cd "$taller"
python3 --version
```

## Experimento 1: monedas y frecuencia

Guarda este script como `monedas.py` y ejecútalo:

```python
import random
import statistics

random.seed(2026)

for n in (10, 100, 1000, 10_000):
    caras = sum(random.randint(0, 1) for _ in range(n))
    print(f"n={n:>6}: caras={caras:>6}, frecuencia={caras/n:.3f}")
```

Salida esperada aproximada: para n=10 la frecuencia puede ser 0.4 o 0.7; para n=10 000 debe acercarse a 0.5. La probabilidad teórica de cara es 0.5, pero **no** significa que en 10 lanzamientos haya exactamente 5 caras.

## Experimento 2: dado y medidas

Crea `dados.py`:

```python
import random
import statistics

random.seed(2026)
lanzamientos = [random.randint(1, 6) for _ in range(6000)]
conteo = {cara: lanzamientos.count(cara) for cara in range(1, 7)}
print("Conteo por cara:", conteo)
print("Media observada:", statistics.mean(lanzamientos))
print("Desviación estándar:", statistics.stdev(lanzamientos))
print("Mediana:", statistics.median(lanzamientos))
```

El valor esperado de un dado justo es 3.5. Observa que la media experimental se acerca a 3.5 y que la desviación estándar se acerca a aproximadamente 1.71. Anota los valores que obtengas.

## Experimento 3: intervalo de confianza por simulación

Crea `confianza.py`:

```python
import math
import random

random.seed(2026)

def muestra_de_caras(n):
    return sum(random.randint(0, 1) for _ in range(n))

n = 100
proporciones = []
for _ in range(2000):
    p = muestra_de_caras(n) / n
    proporciones.append(p)

p_estimada = sum(proporciones) / len(proporciones)
error_estandar = math.sqrt(0.5 * 0.5 / n)
print(f"Media de las proporciones: {p_estimada:.3f}")
print(f"Error estándar teórico: {error_estandar:.3f}")
print("Intervalo aproximado (media ± 2 error estándar):",
      round(0.5 - 2 * error_estandar, 3), round(0.5 + 2 * error_estandar, 3))
```

La mayoría de las 2000 proporciones simuladas cae dentro de ese intervalo aproximado. Cambia `n` a 10, 100 y 1000 y observa cómo se estrecha: más datos dan estimaciones más precisas, pero no eliminan el sesgo si el generador o el muestreo están mal.

## Cómo registrar la práctica

Crea una tabla con tres columnas: muestra, media, desviación estándar. Anota los resultados para n=10, 100, 1000 y 10 000. Responde:

1. ¿Qué pasó con la frecuencia de caras al aumentar n?
2. ¿Por qué la semilla fija hace que dos ejecuciones den lo mismo?
3. Si un dado diera media 4.2 en 6000 lanzamientos, ¿qué sospecharías?

## Límites y errores comunes

- `statistics.stdev` usa la cuasi-desviación estándar (divide entre n−1); para muestras pequeñas difiere de la desviación poblacional.
- El intervalo de ±2 errores estándar es una aproximación normal; con proporciones cercanas a 0 o 1 y muestras pequeñas no es exacta.
- No confundas la probabilidad teórica con el resultado de una simulación concreta: la simulación aproxima, no demuestra.
- Usa solo biblioteca estándar y datos inventados; no simules datos personales reales.

## Lo que esta práctica no cubre

- No enseña pruebas de hipótesis ni regresión.
- No usa bibliotecas de análisis de datos ni gráficos; el foco es entender los números.
- No valida modelos estadísticos complejos ni reemplaza un curso de inferencia.
- No enseña generación de números aleatorios criptográficamente seguros.

## Preguntas para seguir explorando

- ¿Por qué la desviación estándar de la proporción disminuye al crecer n?
- ¿Cómo cambiaría el experimento si la moneda estuviera cargada con probabilidad 0.7 de cara?
- ¿Para qué sirve simular si ya conoces la probabilidad teórica?
- ¿Qué le pasa a un intervalo de confianza si la muestra se toma solo de tus amistades?
