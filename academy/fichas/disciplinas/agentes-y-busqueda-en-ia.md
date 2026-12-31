---
titulo: "Agentes y búsqueda en inteligencia artificial: entornos, espacio de estados y A*"
slug: agentes-y-busqueda-en-ia
tipo: disciplina
disciplina: Informática
tema: Agentes racionales, tipos de agentes, prueba de Turing, espacio de estados, heurísticas y A*
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-30
resumen: Qué es un agente racional, cómo se caracterizan los problemas y entornos, qué tipos de agentes existen, y cómo se formula una búsqueda sobre un espacio de estados con BFS, costo uniforme, heurísticas y A* para encontrar soluciones y entender su costo.
prerrequisitos:
  - Haber leído Fundamentos de inteligencia artificial
  - Conocer árboles, grafos, BFS y DFS
fundamentos:
  - Un agente percibe su entorno y actúa mediante actuadores para cumplir un objetivo
  - Los entornos se describen por si son observables, deterministas, episódicos, estáticos y discretos
  - Los agentes pueden ser reactivos, basados en modelo, orientados a metas, a utilidad o capaces de aprender
  - Un problema de búsqueda se define por estados, acciones, transiciones, costo y prueba de objetivo
  - A* es óptimo con heurísticas admisibles y suele explorar menos que BFS o costo uniforme
relaciones:
  - prerrequisito:inteligencia-artificial-fundamentos
  - prerrequisito:arboles-y-grafos
  - prerrequisito:paradigmas-algoritmicos
  - relacionado_con:representacion-del-conocimiento-y-razonamiento
  - relacionado_con:complejidad-computacional-p-np
  - relacionado_con:estructuras-de-datos-avanzadas
  - parte_de:informatica-mapa
fuentes:
  - Russell y Norvig — «Artificial Intelligence: A Modern Approach» — https://aima.cs.berkeley.edu/
  - MIT OpenCourseWare — «6.034 Artificial Intelligence» — https://ocw.mit.edu/courses/6-034-artificial-intelligence-fall-2010/
  - Red Blob Games — «Introduction to the A* Algorithm» — https://www.redblobgames.com/pathfinding/a-star/introduction.html
  - Stanford Encyclopedia of Philosophy — «The Turing Test» — https://plato.stanford.edu/entries/turing-test/
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Artificial Intelligence — https://csed.acm.org/artificial-intelligence/
limites:
  - Es una introducción conceptual con ejemplos pequeños; no cubre búsqueda competitiva, juegos con poda alfa-beta, satisfacción de restricciones ni planificación clásica.
  - No se implementa un agente completo que interactúe con sensores reales; los ejemplos son simulaciones en memoria.
  - La discusión de la prueba de Turing es filosófica y no demuestra que una máquina piense ni que no pueda hacerlo.
  - A* se presenta con una heurística concreta; el diseño de heurísticas fuertes para problemas reales es un tema de investigación e ingeniería.
---

## Qué es un agente

En inteligencia artificial, un **agente** es todo lo que percibe su entorno mediante sensores y actúa sobre él mediante actuadores. Un agente **racional** elige la acción que maximiza el rendimiento esperado, de acuerdo con la información de la que dispone y con sus conocimientos. La racionalidad no significa omnisciencia: un agente puede equivocarse si su información es incompleta; significa que hace lo mejor que puede con lo que sabe.

El diseño de un agente se organiza en torno a una **arquitectura** (sensores, actuadores, memoria y programa) y a un **programa** que decide acciones. Un termostato, un programa que juega ajedrez, un robot que aspira y un asistente de voz son agentes con distintos sensores, objetivos y grados de complejidad.

### La prueba de Turing y sus críticas

Alan Turing propuso en 1950 una prueba operativa: una persona conversa por texto con otra persona y con una máquina; si no puede distinguir con fiabilidad cuál es cuál, la máquina exhibe comportamiento inteligente. La prueba evita definir «pensamiento» y se centra en la conducta observable.

Objeciones clásicas:

- **La habitación china:** seguir reglas sintácticas para responder en chino no demuestra comprender chino.
- **El problema de la conciencia:** la conducta externa no prueba experiencia subjetiva.
- **La prueba es conductista:** un sistema diseñado para imitar respuestas puede aprobarla sin resolver problemas generales.

En la práctica, los sistemas modernos de IA se evalúan por tareas concretas (traducción, clasificación, planificación, juegos) y no por una prueba de Turing única. La IA generativa puede conversar de forma convincente sin saber hechos ni ser consciente; recordar eso evita confundir fluidez con comprensión o verdad.

### Características del entorno

El entorno determina qué tipo de agente tiene sentido y qué algoritmos sirven:

| Propiedad | Opciones | Por qué importa |
|---|---|---|
| Observabilidad | Total o parcial | Si parcial, el agente necesita memoria de creencias |
| Determinismo | Determinista o estocástico | Afecta la planificación y la probabilidad |
| Episodicidad | Episódico o secuencial | En secuencial, las decisiones de hoy cambian el futuro |
| Estaticidad | Estático o dinámico | Si el entorno cambia mientras decide, debe replanificar |
| Discreción | Discreto o continuo | Los métodos de búsqueda suelen asumir estados discretos |
| Agentes | Único o multiagente | Hay que considerar incentivos y adversarios |
| Conocimiento | Conocimiento del modelo o desconocido | Si no se conoce el modelo, aprende de la experiencia |

Un ajedrez es discreto, determinista, observable, secuencial y competitivo. Un robot que conduce en tráfico real es continuo, estocástico, parcialmente observable, dinámico y multiagente. Esa diferencia explica por qué el ajedrez se resolvió con búsqueda y el coche autónomo necesita percepciones probabilísticas y datos de sensores.

### Tipos de agentes

1. **Agente reactivo simple:** responde directamente a la percepción con reglas «si percepción, entonces acción». Funciona en entornos totalmente observables y con poco estado; un termostato o un botón de luz.
2. **Agente reactivo basado en modelo:** mantiene un estado interno que estima el mundo a partir de la historia de percepciones. El aspiradora que recuerda qué cuartos ya limpió.
3. **Agente basado en metas:** además del modelo, tiene un objetivo explícito y planifica acciones que lo acerquen. El GPS que busca una ruta al destino.
4. **Agente basado en utilidad:** cuando hay varias metas o incertidumbre, usa una función de utilidad que puntúa luz, tiempo, costo o riesgo, y elige la acción que maximiza la utilidad esperada.
5. **Agente que aprende:** mejora su programa con la experiencia. Tiene un componente de desempeño, uno de aprendizaje, uno crítico que evalúa qué tan bien va y un generador de problemas para experimentar. El aprendizaje puede modificar los otros componentes.

Los agentes de búsqueda de esta ficha son un caso del tipo 3: modelan el mundo como un espacio de estados y buscan una secuencia de acciones que alcance un objetivo.

## Formular un problema de búsqueda

Un **problema de búsqueda** se define por:

1. **Estado inicial:** configuración de partida (por ejemplo, la posición de un agente en una cuadrícula).
2. **Acciones:** lo que el agente puede hacer en cada estado.
3. **Modelo de transición:** resultado de aplicar una acción a un estado.
4. **Prueba de objetivo:** cómo saber si un estado es solución.
5. **Costo del camino:** cuánto cuesta cada transición; la solución puede ser cualquier camino al objetivo o el de menor costo.

La **solución** es una secuencia de acciones que lleva del estado inicial a un estado objetivo. El **espacio de estados** es el conjunto de todos los estados alcanzables; el **árbol de búsqueda** se construye al expandir estados y aplicarles acciones. Un mismo estado puede aparecer varias veces (incluso en un ciclo), por lo que hay que llevar registro de los visitados.

Ejemplo: un agente en una cuadrícula de 5×5 debe ir de `(0,0)` a `(4,4)` moviéndose arriba, abajo, izquierda y derecha, con algunos obstáculos. Cada celda es un estado; las acciones son los cuatro movimientos; el costo de cada movimiento es 1; el objetivo es la celda `(4,4)`.

## Búsqueda no informada

La búsqueda **no informada** no tiene ninguna pista además de la definición del problema.

- **Anchura primero (BFS):** expande primero los estados más cercanos al inicio por número de pasos. Es óptima cuando todas las acciones cuestan lo mismo y completa si el factor de ramificación es finito. Usa una cola FIFO; su complejidad es O(b^d) en tiempo y memoria, donde `b` es el factor de ramificación y `d` la profundidad de la solución. La memoria puede ser un problema: BFS guarda toda la frontera.
- **Profundidad primero (DFS):** expande lo más profundo que puede. Usa O(b·m) de memoria (m = profundidad máxima), pero no es óptima ni completa en espacios infinitos o con ciclos; puede perderse en una rama.
- **Profundidad iterativa:** repite DFS con límite creciente de profundidad. Combina la poca memoria de DFS con la optimalidad y completitud de BFS, con un pequeño costo adicional de repetición.
- **Costo uniforme (Dijkstra sobre búsqueda):** expande el estado con menor costo acumulado `g(n)`. Es óptima cuando los costos son positivos, aunque puede ser cara en tiempo y memoria. Es el mismo algoritmo de [Estructuras de datos avanzadas](estructuras-de-datos-avanzadas.html) aplicado al árbol de búsqueda.

La complejidad de la búsqueda consume tiempo y memoria; para problemas reales, elegir la representación de estados y evitar expandir estados repetidos importa tanto como el algoritmo. Una tabla hash de visitados convierte una búsqueda exposicional en una mucho más rápida.

## Búsqueda informada: heurísticas y A*

Una **heurística** `h(n)` es una estimación del costo que falta desde el estado `n` hasta el objetivo. En la cuadrícula, la distancia de Manhattan `|x - gx| + |y - gy|` es una heurística natural si solo se permite moverse en cuatro direcciones.

Una heurística es **admisible** si nunca sobreestima el costo real para alcanzar el objetivo. Con movimientos en línea recta, la distancia de Manhattan es admisible; la distancia euclidiana también, pero puede subestimar más. Una heurística es **consistente** si para toda arista `n → n'` se cumple `h(n) ≤ c(n, n') + h(n')`; la consistencia implica admisibilidad y evita reexpansiones en A*.

- **Búsqueda voraz (greedy best-first):** prioriza el estado con menor `h(n)`. Es rápida, pero puede tomar rutas largas porque ignora el costo ya gastado.
- **A*:** prioriza `f(n) = g(n) + h(n)`, la suma del costo recorrido y la estimación restante. Con `h` admisible, A* es óptima y completa en grafos con soluciones de costo finito. Si `h(n) = 0` para todo n, A* degenera en costo uniforme; si `h(n) = 0` y los pasos cuestan 1, en BFS.

### A* paso a paso

Con `h(n)` igual a la distancia Manhattan al objetivo:

| Paso | Estado expandido | g | h | f |
|---|---|---:|---:|---:|
| 1 | (0,0) | 0 | 8 | 8 |
| 2 | (1,0) | 1 | 7 | 8 |
| 3 | (1,1) | 2 | 6 | 8 |
| 4 | (2,1) | 3 | 5 | 8 |
| 5 | (2,2) | 4 | 4 | 8 |
| ... | ... | ... | ... | ... |
| final | (4,4) | 8 | 0 | 8 |

Si hay obstáculos, A* desvía el camino y expande algunos estados con `f` mayor antes de llegar; la optimalidad se mantiene mientras `h` no sobreestime. En una cuadrícula grande, una buena heurística reduce enormemente los estados explorados frente a BFS.

### Ejemplo mínimo en Python

```python
import heapq

MAPA = [
    ".....",
    "..##.",
    ".....",
    ".##..",
    ".....",
]
INICIO, META = (0, 0), (4, 4)

def vecinos(r, c):
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(MAPA) and 0 <= nc < len(MAPA[0]) and MAPA[nr][nc] == ".":
            yield nr, nc

def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def a_estrella(inicio, meta):
    abiertos = [(manhattan(inicio, meta), 0, inicio)]
    costo = {inicio: 0}
    previo = {}
    while abiertos:
        _, g, actual = heapq.heappop(abiertos)
        if actual == meta:
            camino = [actual]
            while actual in previo:
                actual = previo[actual]
                camino.append(actual)
            return list(reversed(camino)), g
        if g > costo.get(actual, float("inf")):
            continue
        for vecino in vecinos(*actual):
            nuevo = g + 1
            if nuevo < costo.get(vecino, float("inf")):
                costo[vecino] = nuevo
                previo[vecino] = actual
                heapq.heappush(abiertos, (nuevo + manhattan(vecino, meta), nuevo, vecino))
    return None, None

print(a_estrella(INICIO, META))
```

La salida es un camino de 8 pasos desde `(0,0)` hasta `(4,4)` bordeando los obstáculos, con costo 8. Cambia `mapa` para rodear la meta y observa cuántos estados se expanden; comparar con BFS ayuda a ver el efecto de la heurística.

## Por qué importa la formulación

La misma situación se puede modelar de muchas maneras. Un rompecabezas de 15 piezas tiene 16! estados; representar un estado como una tupla de números permite comparar y guardar en un conjunto. Si en lugar de eso guardas una cadena de movimientos, el espacio explota y las comparaciones son más lentas. En planificación, un estado puede ser un conjunto de proposiciones verdaderas; en robótica, una pose continua.

Además, la búsqueda ciega no escala a problemas grandes. Por eso la IA moderna combina:

- **Búsqueda** para problemas discretos y bien definidos;
- **Aprendizaje** para estimar heurísticas o políticas a partir de datos;
- **Representación del conocimiento** para razonar con reglas;
- **Modelos probabilísticos** para entornos inciertos.

A* sigue siendo muy usado en videojuegos y navegación porque es simple, óptimo con buena heurística y fácil de implementar con una cola de prioridad.

## Errores frecuentes

- **Usar una heurística que sobreestima.** A* deja de garantizar optimalidad y puede devolver una ruta peor.
- **Olvidar registrar estados visitados.** En grafos con ciclos, la búsqueda puede repetir el mismo estado y no terminar.
- **Confundir el costo del camino con el número de pasos.** Si las acciones tienen costos distintos, BFS no es óptimo; usa costo uniforme o A*.
- **Creer que un agente racional siempre acierta.** La racionalidad depende de la información y del modelo; con percepciones parciales puede equivocarse.
- **Modelar un entorno continuo como si fuera discreto sin justificar la discretización.** Se pierden grados de libertad y precisión.
- **Optimizar la búsqueda sin medir.** Una heurística más compleja puede calcularse más lento de lo que ahorra en expansiones.

## Cómo comprobar lo aprendido

1. Clasifica el entorno de un chatbot que responde preguntas de un examen escrito en línea: ¿observable, determinista, episódico, estático, discreto? Justifica cada propiedad. Respuesta esperada: parcialmente observable (solo ve el texto), estocástico si hay estudiantes que escriben cosas impredecibles, secuencial según el diálogo, estático si el examen no cambia, discreto por tokens.
2. ¿Qué tipo de agente es un semáforo con sensores de autos y reglas fijas? ¿Y uno que aprende los horarios de mayor tráfico y ajusta los tiempos? Respuesta esperada: reactivo simple o basado en modelo el primero; agente que aprende (y basado en utilidad si optimiza espera) el segundo.
3. Ejecuta el ejemplo de A* y cambia `MAPA` para que la ruta directa esté bloqueada. ¿Cambia el costo? ¿Cuántos estados se expanden? Respuesta esperada: sí, la ruta rodea el obstáculo y el costo aumenta; se expanden más estados.
4. Compara BFS y A* en el mismo mapa. ¿Cuál encuentra primero una ruta en pasos? ¿Cuál garantiza el menor costo si los pasos cuestan 1? Respuesta esperada: ambos pueden dar la misma ruta si el costo es uniforme, pero A* suele expandir menos con una heurística informada; BFS es óptima en pasos cuando todas las acciones cuestan 1.
5. ¿Por qué la distancia euclidiana es admisible en una cuadrícula con movimientos en cuatro direcciones? Respuesta esperada: porque la distancia en línea recta nunca es mayor que la distancia real recorriendo las calles, así que no sobreestima.
6. Explica por qué la prueba de Turing no demuestra que una máquina sea consciente. Respuesta esperada: evalúa conducta observable, no experiencia subjetiva; un sistema puede imitar respuestas sin comprender.

## Lo que esta ficha no resuelve

- No cubre juegos adversariales, minimax, poda alfa-beta, satisfacción de restricciones ni planificación con acciones complejas.
- No implementa aprendizaje por refuerzo ni redes neuronales que aprendan heurísticas.
- No trata robots reales, percepción con sensores ruidosos ni control continuo.
- No profundiza en filosofía de la mente ni en ética de la IA; eso se trabaja en otras fichas.

## Preguntas para seguir explorando

- ¿Qué heurística usarías para un mapa con calles de sentido único y por qué seguiría siendo admisible?
- ¿Por qué A* puede tener problemas de memoria en mapas enormes y cómo lo mitigarías?
- ¿En qué se parecen un agente basado en utilidad y una función de pérdida de un modelo de aprendizaje?
- ¿Qué información del entorno debería recordar un agente parcialmente observable para no repetir errores?
- ¿Qué crítica de la prueba de Turing te parece más fuerte y cómo diseñarías una evaluación alternativa?
