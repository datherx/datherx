---
titulo: "Fundamentos de inteligencia artificial: datos, modelos, evaluación y límites"
slug: inteligencia-artificial-fundamentos
tipo: disciplina
disciplina: Informática
tema: Datos, aprendizaje supervisado, evaluación, sesgos, límites y IA generativa
nivel: profundo
estado: verificado
fecha_revision: 2026-12-22
resumen: Qué es y qué no es la inteligencia artificial, cómo se entrena y evalúa un modelo sencillo de clasificación con datos inventados, por qué la exactitud puede engañar, cómo medir sesgos y límites y qué cuidados exige la IA generativa.
prerrequisitos:
  - Haber leído Representación de datos, Colecciones básicas y Funciones y modularidad
  - Saber escribir funciones y ciclos en Python
  - Manejar la terminal y una carpeta temporal
fundamentos:
  - La inteligencia artificial abarca programas que realizan tareas asociadas a la inteligencia humana; no todos aprenden de datos
  - El aprendizaje supervisado aprende de ejemplos con etiquetas y debe evaluarse con datos no vistos
  - La exactitud sola engaña con clases desbalanceadas; precisión, recall, F1 y la matriz de confusión muestran más
  - El sobreajuste ocurre cuando el modelo memoriza los datos de entrenamiento y falla en datos nuevos
  - Los datos pueden contener sesgos históricos y los modelos pueden amplificarlos
  - La IA generativa predice secuencias probables; puede inventar y no verificarse a sí misma
relaciones:
  - parte_de:informatica-mapa
  - prerrequisito:representacion-de-datos
  - prerrequisito:colecciones-basicas
  - prerrequisito:funciones-y-modularidad
  - relacionado_con:etica-licencias-y-profesion
  - relacionado_con:seguridad-en-sistemas
  - relacionado_con:bases-de-datos-relacionales
  - relacionado_con:proyecto-integrador-informatica
fuentes:
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Artificial Intelligence — https://csed.acm.org/artificial-intelligence/
  - scikit-learn — «User Guide» — https://scikit-learn.org/stable/user_guide.html
  - scikit-learn — «Nearest Neighbors» — https://scikit-learn.org/stable/modules/neighbors.html
  - scikit-learn — «Metrics and scoring: quantified performance» — https://scikit-learn.org/stable/modules/model_evaluation.html
  - scikit-learn — «Cross-validation: evaluating estimator performance» — https://scikit-learn.org/stable/modules/cross_validation.html
  - scikit-learn — «Confusion matrix» — https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html
  - Google Developers — «Machine Learning Crash Course» — https://developers.google.com/machine-learning/crash-course
  - NIST — «AI Risk Management Framework» — https://www.nist.gov/itl/ai-risk-management-framework
  - Mitchell et al. (2019) — «Model Cards for Model Reporting» — https://arxiv.org/abs/1810.03993
  - Gebru et al. (2021) — «Datasheets for Datasets» — https://arxiv.org/abs/1803.09010
  - Python Software Foundation — «statistics — Mathematical statistics functions» — https://docs.python.org/es/3/library/statistics.html
limites:
  - La ficha es una introducción conceptual y práctica; no cubre redes profundas, procesamiento de lenguaje natural avanzado, visión por computadora ni matemáticas de optimización.
  - Los ejemplos usan datos inventados de sensores y se ejecutan con Python estándar; no se entrenan modelos con datos personales ni se usan servicios externos de IA.
  - La evaluación de riesgos de IA depende del contexto de uso y de marcos regulatorios aplicables; esta ficha no sustituye asesoría legal ni auditoría algorítmica.
  - La IA en DatherX Academia es opcional y nunca verifica afirmaciones; la responsabilidad de comprobar fuentes y decisiones sigue siendo humana.
---

## Objetivo de aprendizaje

Al terminar podrás distinguir sistemas basados en reglas de sistemas que aprenden de datos, entrenar y evaluar un clasificador sencillo con Python estándar, interpretar exactitud, precisión, recall y matriz de confusión, explicar qué es el sobreajuste y por qué la exactitud puede engañar en clases desbalanceadas, y reconocer sesgos, límites y riesgos de la IA generativa.

## Qué es y qué no es la inteligencia artificial

La **inteligencia artificial** (IA) es el campo de la Informática que estudia programas capaces de realizar tareas asociadas con la inteligencia humana: reconocer patrones, clasificar, planear, entender lenguaje o recomendar. No toda IA «aprende» de datos:

- Un **sistema basado en reglas** sigue condiciones escritas por personas: «si la humedad es menor a 30 % y la luz es mayor a 60 %, recomendar regar». Es predecible y explicable, pero cuesta mantenerlo cuando las situaciones se vuelven complejas.
- El **aprendizaje automático** (*machine learning*) construye un modelo a partir de ejemplos. En lugar de escribir todas las reglas, se le muestran datos históricos con su resultado y el modelo ajusta sus parámetros para predecir casos nuevos.

Tipos principales de aprendizaje automático:

| Tipo | Qué tiene | Ejemplo sencillo |
|---|---|---|
| Supervisado | Ejemplos con etiqueta conocida | Clasificar si un correo es spam o no; predecir el precio de una casa |
| No supervisado | Datos sin etiqueta | Agrupar clientes por comportamiento similar; encontrar temas en textos |
| Por refuerzo | Un agente actúa y recibe recompensas o castigos | Un programa que aprende a jugar un juego |

En esta ficha trabajamos **aprendizaje supervisado** con un clasificador k-NN (k vecinos más cercanos), porque no requiere bibliotecas externas y deja ver el proceso completo: datos, entrenamiento, predicción, evaluación y errores. La idea de k-NN es intuitiva: para predecir un caso nuevo, busca los `k` ejemplos de entrenamiento más cercanos (según una medida de distancia) y vota con la etiqueta mayoritaria.

## Datos, características y etiquetas

Un conjunto de datos supervisado se organiza en ejemplos (filas) y **características** o variables (columnas), más la **etiqueta** que queremos predecir. Para un sistema inventado de riego:

- Características: `humedad` (0-100) y `luz` (0-100).
- Etiqueta: `regar` (1 = conviene regar, 0 = esperar).

La calidad de los datos importa más que la sofisticación del modelo:

- **Representatividad:** ¿los ejemplos se parecen a los casos donde se usará el modelo? Un modelo entrenado con un solo tipo de planta no sirve para todas.
- **Etiquetas correctas:** si quien etiquetó se equivocó o tenía criterios inconsistentes, el modelo aprenderá esos errores.
- **Valores faltantes o atípicos:** un sensor descompuesto que marca 999 puede distorsionar todo.
- **Fuga de información:** incluir una característica que en realidad depende del resultado (por ejemplo, «el jardinero ya regó» para predecir si hay que regar) da métricas altísimas que no se sostienen en la práctica.
- **Escalas:** si una característica va de 0 a 1 000 000 y otra de 0 a 1, la distancia se decide por la primera; normaliza o estandariza cuando uses métodos basados en distancia (el ejemplo usa dos escalas parecidas de 0 a 100 para evitar ese efecto).

### Dividir antes de evaluar

Nunca se evalúa un modelo con los mismos ejemplos con los que se entrenó: un modelo puede memorizar y parecer perfecto. Se separan los datos en:

- **Entrenamiento:** se usa para ajustar el modelo (al k-NN le «entrena» guardar los ejemplos).
- **Prueba:** se reserva desde el inicio y solo se usa para medir el desempeño final en casos no vistos.
- **Validación:** (cuando hay que elegir hiperparámetros, como `k`) una tercera partición o validación cruzada sobre el entrenamiento.

Si ajustas `k` mirando repetidamente la partición de prueba, terminas sobreajustando también la prueba. La evaluación final debe ser sobre datos que no participaron en ninguna decisión.

## Ejemplo trabajado: k-NN con datos inventados

Crea una carpeta temporal y guarda `riego.py`:

```python
"""k-NN simple con dos características y datos inventados de sensores."""
from math import dist

ENTRENAMIENTO = [
    ((20, 80), 1),
    ((25, 75), 1),
    ((30, 70), 1),
    ((35, 65), 1),
    ((70, 80), 0),
    ((75, 60), 0),
    ((80, 70), 0),
    ((60, 20), 0),
    ((65, 15), 0),
]

PRUEBA = [
    ((28, 72), 1),
    ((33, 68), 1),
    ((72, 55), 0),
    ((62, 18), 0),
    ((55, 30), 0),
    ((78, 40), 0),
]


def predecir(entrenamiento, x, k=3):
    vecinos = sorted(entrenamiento, key=lambda par: dist(x, par[0]))[:k]
    votos = sum(etiqueta for _, etiqueta in vecinos)
    return 1 if votos * 2 > k else 0


def evaluar(entrenamiento, prueba, k=3):
    aciertos = 0
    tp = fp = fn = tn = 0
    for x, real in prueba:
        pred = predecir(entrenamiento, x, k)
        aciertos += int(pred == real)
        if pred == 1 and real == 1:
            tp += 1
        elif pred == 1 and real == 0:
            fp += 1
        elif pred == 0 and real == 1:
            fn += 1
        else:
            tn += 1
    return {
        "exactitud": aciertos / len(prueba),
        "tp": tp, "fp": fp, "fn": fn, "tn": tn,
    }


if __name__ == "__main__":
    for k in (1, 3, 5):
        r = evaluar(ENTRENAMIENTO, PRUEBA, k)
        print(f"k={k}: exactitud={r['exactitud']:.2f} tp={r['tp']} fp={r['fp']} fn={r['fn']} tn={r['tn']}")
    print("Predicción de (22, 78):", predecir(ENTRENAMIENTO, (22, 78), 3))
```

Ejecuta:

```sh
python3 riego.py
```

La salida es:

```text
k=1: exactitud=1.00 tp=2 fp=0 fn=0 tn=4
k=3: exactitud=1.00 tp=2 fp=0 fn=0 tn=4
k=5: exactitud=1.00 tp=2 fp=0 fn=0 tn=4
Predicción de (22, 78): 1
```

Con estos datos tan limpios y separados, todos los valores de `k` aciertan. En un problema real las clases suelen solaparse y `k` cambia el resultado: un `k` muy pequeño es sensible al ruido; uno muy grande suaviza demasiado y puede sesgarse hacia la clase mayoritaria. Elegir `k` con datos de validación y no con la prueba es parte del oficio.

### Exactitud, precisión, recall y F1

Con la matriz de confusión se calculan métricas más informativas:

- **Exactitud:** `(tp + tn) / total`. Proporción de aciertos; puede engañar si las clases están desbalanceadas.
- **Precisión:** `tp / (tp + fp)`. De lo que el modelo dijo que era positivo, ¿cuánto lo era?
- **Recall (sensibilidad):** `tp / (tp + fn)`. De los positivos reales, ¿cuántos detectó?
- **F1:** media armónica de precisión y recall: `2 * (precisión * recall) / (precisión + recall)`. Útil cuando ambas importan y las clases están desbalanceadas.

Ejemplo de por qué la exactitud engaña: si en 100 casos solo 10 requieren riego, un modelo que **siempre** responde «esperar» acierta 90 de 100 (exactitud 90 %), pero su recall para «regar» es 0: no detecta ningún caso que importaba. Para un sistema real hay que decidir qué error es más costoso: un falso negativo (no regar cuando hacía falta) o un falso positivo (regar de más). Esa decisión es del dominio y de las personas, no de la métrica.

La **validación cruzada** (por ejemplo, dividir los datos en 5 pliegues, entrenar con 4 y evaluar con el restante, rotando) da una estimación más estable cuando hay pocos datos. `scikit-learn` ofrece `train_test_split`, `cross_val_score`, `confusion_matrix` y `classification_report`; cuando el proyecto crece, conviene usar estas herramientas y no reimplementar todo.

### Sobreajuste y sesgo

- **Sobreajuste:** el modelo va muy bien en entrenamiento y mal en datos nuevos; en k-NN ocurre con `k=1` y datos ruidosos, porque memoriza excepciones.
- **Subajuste:** el modelo es demasiado simple para capturar el patrón; falla tanto en entrenamiento como en prueba.
- **Sesgo inductivo:** todo modelo hace suposiciones (k-NN supone que casos parecidos tienen etiquetas parecidas y que la distancia elegida es significativa).
- **Datos sesgados:** si el conjunto histórico excluyó a cierto grupo o tiene etiquetas injustas, el modelo aprende y puede amplificar ese sesgo. Un modelo «objetivo» entrenado con datos sesgados no es neutral. Revisa la representación de los grupos, las etiquetas, las métricas por subgrupo y el contexto de uso.

## Sesgos, privacidad y responsabilidad

La IA no es solo un problema de algoritmos. Antes de entrenar o desplegar un modelo, pregunta:

1. **¿Para qué y para quién?** ¿Qué decisión apoya? ¿Podría alguien salir perjudicado?
2. **¿Qué datos se usan?** ¿Tenían consentimiento? ¿Son necesarios todos? ¿Se pueden minimizar o anonimizar? La anonimización no es infalible: cruzando datos se puede reidentificar a personas.
3. **¿Qué errores son aceptables?** Un falso positivo y un falso negativo no cuestan lo mismo en salud, crédito, educación o seguridad.
4. **¿Cómo se explica y revisa?** ¿Puede una persona afectada impugnar una decisión? ¿Hay auditoría de los datos y del modelo?
5. **¿Qué pasa al cambiar el contexto?** Un modelo entrenado en una población o época puede degradarse en otra; hace falta monitoreo y actualización responsable.

Documentar el modelo ayuda: una **model card** resume uso previsto, datos de entrenamiento, métricas por grupo, límites y consideraciones éticas; una **datasheet** describe el conjunto de datos: origen, composición, recolección, consentimiento, sesgos conocidos y usos recomendados. El **AI Risk Management Framework** del NIST organiza el riesgo en funciones como gobernar, mapear, medir y gestionar. Para un proyecto pequeño, basta empezar por escribir el propósito, los datos, las métricas, los errores conocidos y lo que el sistema **no** debe hacer.

### IA generativa y modelos de lenguaje

Los modelos de lenguaje grandes generan texto prediciendo la siguiente pieza (token) más probable a partir de patrones aprendidos de enormes corpus. Eso los hace útiles para redactar, resumir o programar, pero también explica sus límites:

- **Pueden inventar** datos, citas o código que parece plausible pero es falso (alucinaciones). Un texto fluido no es una fuente verificable.
- **No verifican por sí mismos:** que el modelo diga que algo es cierto no es evidencia; hay que comprobar con fuentes o ejecutando código.
- **Reproducen sesgos** presentes en los datos de entrenamiento y pueden reforzar estereotipos.
- **Privacidad:** no introduzcas datos personales, secretos ni material confidencial en servicios externos sin autorización y sin conocer cómo se usan y retienen las conversaciones.
- **Autoría y responsabilidad:** si usas IA para escribir código o un texto, decláralo y asegúrate de poder explicar y sostener lo entregado.

En esta misma Academia, la IA es **opcional**: un proveedor externo solo puede proponer un borrador en estado `propuesta` tras el consentimiento y nunca valida afirmaciones. El flujo está documentado en [Arquitectura](arquitectura.html). Es un ejemplo del principio: la IA puede ayudar a redactar o generar ideas, pero la verificación, la decisión y la responsabilidad son humanas.

## Errores frecuentes

- **Evaluar con los datos de entrenamiento.** Da métricas optimistas; separa siempre prueba y entrenamiento, y no ajustes con la prueba.
- **Mirar solo la exactitud.** Con clases desbalanceadas, un modelo inútil puede parecer bueno; usa matriz de confusión, precisión, recall y F1, y métricas por grupo.
- **Confundir correlación con causalidad.** Un modelo que predice bien no demuestra que una variable cause el resultado ni que intervenir en ella lo cambie.
- **Ignorar la calidad y el sesgo de los datos.** Un algoritmo limpio sobre datos sesgados produce decisiones sesgadas; revisa origen, etiquetas y grupos afectados.
- **Elegir el modelo por moda.** Para un problema pequeño y explicable, reglas o un método simple pueden ser mejores que una red profunda; empieza simple.
- **No documentar límites.** Quien usa el sistema debe saber para qué no sirve y con qué datos puede fallar.
- **Tratar la salida de un LLM como verdad.** Puede inventar; verifica con fuentes, ejecuta el código y contrasta.
- **Exponer datos personales o secretos en servicios de IA.** Aplica minimización, permisos y consentimiento; si no es necesario, no lo envíes.
- **Creer que la anonimización es irreversible.** Combinar datos puede reidentificar a personas; reduce y protege la información sensible.

## Cómo comprobar lo aprendido

1. Ejecuta `riego.py` y cambia `k=1` por `k=9` (usa todos los vecinos). ¿Qué predice para `(22, 78)` y por qué? Respuesta esperada: con 9 vecinos hay 4 positivos y 5 negativos; la votación da 0 porque la mayoría de entrenamiento es negativa; el ejemplo muestra que un `k` grande suaviza y puede sesgarse a la clase mayoritaria.
2. Con un conjunto de 100 casos donde 5 son positivos, un modelo que siempre predice negativo tiene exactitud 95 %. Calcula su recall y explica el problema. Respuesta esperada: recall = 0 / 5 = 0; la exactitud no refleja que no detecta ningún positivo.
3. Escribe la matriz de confusión para 10 casos: 3 positivos detectados, 1 falso positivo, 2 falsos negativos y 4 negativos correctos. Calcula precisión y recall. Respuesta esperada: precisión = 3/(3+1) = 0.75; recall = 3/(3+2) = 0.60; exactitud = 7/10 = 0.70.
4. ¿Qué es el sobreajuste y cómo lo detectarías en k-NN? Respuesta esperada: buen desempeño en entrenamiento y peor en prueba; con `k` muy pequeño y ruido, el modelo memoriza excepciones y falla en casos nuevos.
5. Enumera tres riesgos de usar un chatbot para estudiar o programar y una medida para cada uno. Respuesta esperada: inventar datos (verificar con fuentes), sesgo (contrastar y revisar grupos), privacidad (no enviar datos personales); también código inseguro (revisar y probar).
6. ¿Por qué un modelo entrenado con datos históricos puede ser injusto aunque el algoritmo no use el grupo de personas de forma explícita? Respuesta esperada: porque puede usar variables correlacionadas con el grupo y reproducir sesgos históricos de etiquetas o de recolección.

Aplica estas ideas en el [Proyecto integrador de Informática](proyecto-integrador-informatica.html) si decides incluir una función de recomendación o clasificación: documenta datos, métricas, límites y riesgos. Revisa también [Ética, licencias y profesión](etica-licencias-y-profesion.html).

## Preguntas para seguir explorando

- ¿Qué diferencia hay entre un sistema basado en reglas y uno que aprende de datos, y cuándo preferirías el primero?
- ¿Cómo elegirías el umbral de una decisión cuando un falso negativo es mucho más costoso que un falso positivo?
- ¿Qué preguntas harías antes de aceptar un modelo entrenado por otra persona?
- ¿Cómo se puede auditar un modelo para detectar sesgos por grupo sin acceder a datos personales?
- ¿Qué responsabilidades tienes si publicas una herramienta que usa IA para recomendar algo?
