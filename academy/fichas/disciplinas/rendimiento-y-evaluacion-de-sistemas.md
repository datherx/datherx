---
titulo: "Rendimiento y evaluación de sistemas: CPI, caché, benchmarks y metodología"
slug: rendimiento-y-evaluacion-de-sistemas
tipo: disciplina
disciplina: Informática
tema: CPI, efectos de caché, coherencia, benchmarks, figuras de mérito y metodología de medición
nivel: profundo
estado: verificado
fecha_revision: 2026-12-30
resumen: Cómo se mide y se explica el rendimiento de un sistema, qué significa CPI y cómo se relaciona con frecuencia y tiempo, cómo afectan la caché y la coherencia de memoria, cómo se diseñan y leen benchmarks y por qué medir sin metodología lleva a conclusiones falsas.
prerrequisitos:
  - Haber leído Arquitectura de computadoras y Complejidad algorítmica
  - Conocer la jerarquía de memoria y la idea de hilos y procesos
fundamentos:
  - El tiempo de ejecución depende de instrucciones, ciclos por instrucción y duración del ciclo
  - La caché reduce la latencia media usando localidad temporal y espacial, pero introduce fallos y coherencia
  - Los benchmarks estandarizados permiten comparar sistemas si se controla el entorno
  - Latencia y rendimiento (throughput) son métricas distintas y a veces opuestas
  - Medir rendimiento exige hipótesis, instrumentación, repetición y escepticismo
relaciones:
  - prerrequisito:arquitectura-de-computadoras
  - prerrequisito:complejidad-algoritmica
  - relacionado_con:circuitos-secuenciales-y-diseno-digital
  - relacionado_con:programacion-paralela
  - relacionado_con:practica-paralelismo-con-hilos
  - relacionado_con:sistemas-operativos-procesos
  - relacionado_con:computacion-sostenible
  - parte_de:informatica-mapa
fuentes:
  - MIT OpenCourseWare — «6.172 Performance Engineering of Software Systems» — https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/
  - SPEC — «Standard Performance Evaluation Corporation: Benchmarks» — https://www.spec.org/benchmarks.html
  - Colin Scott — «Latency Numbers Every Programmer Should Know» — https://colin-scott.github.io/personal_website/research/interactive_latency.html
  - Brendan Gregg, «Systems Performance: Enterprise and the Cloud» (referencia bibliográfica, sin enlace)
  - Hennessy y Patterson, «Computer Architecture: A Quantitative Approach» (referencia bibliográfica, sin enlace)
  - Linux perf wiki — «Perf Wiki» — https://perfwiki.github.io/main/
limites:
  - Es una introducción metodológica; no enseña microarquitectura avanzada, predicción de ramas ni diseño de procesadores.
  - No cubre protocolos de coherencia concretos (MESI/AMBA) con detalle formal ni modelos de consistencia de memoria.
  - Los benchmarks se explican conceptualmente; no se ejecuta una suite SPEC ni se certifican resultados.
  - No sustituye medir el sistema real con cargas representativas y análisis estadístico riguroso.
---

## Qué significa rendir

El **rendimiento** de un sistema se puede mirar desde varios ángulos:

- **Latencia (tiempo de respuesta):** cuánto tarda una operación individual, por ejemplo una consulta o un clic.
- **Rendimiento o caudal (*throughput*):** cuántas operaciones se completan por unidad de tiempo.
- **Tiempo de ejecución:** cuánto tarda un programa completo en terminar.
- **Utilización:** qué fracción de un recurso (CPU, disco, red, memoria) está ocupada.
- **Eficiencia energética:** operaciones por joule o energía por operación.

No son intercambiables. Un servidor con mucha concurrencia puede tener buen caudal y mala latencia para cada usuario. Un algoritmo con menor tiempo de CPU puede hacer más lecturas de disco y tardar más en pared. Por eso, antes de medir hay que decidir **qué métrica importa** para el objetivo: ¿que la página cargue rápido para una persona? ¿Que el lote termine antes de medianoche? ¿Que el teléfono gaste menos batería?

## El modelo básico: instrucciones, CPI y reloj

Para un programa en un procesador, el tiempo de CPU se descompone así:

```text
Tiempo_CPU = Número_de_instrucciones × CPI × Duración_del_ciclo
Duración_del_ciclo = 1 / Frecuencia
```

- **Número de instrucciones:** depende del algoritmo, del compilador y del conjunto de instrucciones (ISA).
- **CPI (ciclos por instrucción):** promedio de ciclos que tarda cada instrucción; depende de la microarquitectura, la caché, las dependencias y los saltos.
- **Frecuencia:** ciclos por segundo; subirla reduce la duración del ciclo, pero aumenta consumo y calor y puede obligar a más ciclos de espera por memoria.

Ejemplo: si un programa ejecuta 2 × 10⁹ instrucciones con CPI promedio 1.5 en un procesador de 3 GHz:

```text
Tiempo = 2e9 × 1.5 / 3e9 = 1.0 segundo
```

Esta fórmula es una herramienta de razonamiento, no una promesa. Optimizar el número de instrucciones puede aumentar el CPI (por ejemplo, usar instrucciones complejas o provocar más fallos de caché); subir la frecuencia puede aumentar la latencia de memoria en ciclos. Las decisiones de diseño se evalúan con el producto completo.

### Leyes de escala

- **Ley de Amdahl:** si una fracción `p` del trabajo se puede paralelizar y el resto `1-p` es secuencial, el speedup máximo con infinitos procesadores es `1 / (1 - p)`. Si solo el 10 % es paralelo, el máximo es 10× aunque tengas mil núcleos.
- **Ley de Gustafson:** si el problema crece con los recursos, el speedup escalable puede ser mayor que el que sugiere Amdahl para un problema fijo.
- **Escalado de frecuencia y voltaje:** el consumo dinámico crece aproximadamente con `C·V²·f`; subir frecuencia suele exigir subir voltaje, con un costo energético no lineal. Por eso el escalamiento moderno es más por núcleos y especialización que por frecuencia bruta.

Estas leyes conectan el rendimiento con [Programación paralela](programacion-paralela.html) y [Computación sostenible](computacion-sostenible.html).

## Jerarquía de memoria y efectos de caché

La memoria es una jerarquía: registros (≈1 ciclo), caché L1 (≈4 ciclos), L2 (≈12-20), L3 (≈30-70), RAM (≈100-300 ciclos) y disco/SSD (miles o millones). Las cifras cambian generación a generación, pero el orden de magnitud es estable; consulta [Latency Numbers Every Programmer Should Know](https://colin-scott.github.io/personal_website/research/interactive_latency.html) para una referencia interactiva.

La **caché** guarda bloques de memoria cercanos a la CPU porque los programas tienen:

- **Localidad temporal:** volver a usar pronto el mismo dato.
- **Localidad espacial:** usar pronto direcciones cercanas (arreglos, instrucciones consecutivas).

Un acceso a caché puede ser **acierto** o **fallo**. La **tasa de aciertos** y la **latencia media** dependen del tamaño, la asociatividad, la política de reemplazo y, sobre todo, del patrón de acceso del programa. Un arreglo recorrido por filas en C es amigable; recorrer una matriz por columnas puede provocar un fallo de caché por acceso.

La caché también introduce problemas de **coherencia**: si varios núcleos tienen copias del mismo dato, ¿qué pasa cuando uno escribe? Los protocolos de coherencia (basados en invalidación o actualización, como las ideas de MESI) mantienen una noción de qué copia es válida. En programas paralelos, el **falso compartido** ocurre cuando dos hilos escriben variables distintas que caen en la misma línea de caché: la línea rebota entre núcleos y el rendimiento se derrumba aunque no haya una condición de carrera lógica.

Además de la caché de datos, el **prefetch** intenta traer bloques antes de que se usen, y la **memoria persistente** (NVDIMM, almacenamiento con persistencia) y la **compresión de memoria** buscan mejorar capacidad y latencia con otros compromisos. Un análisis de rendimiento serio pregunta siempre: ¿el cuello de botella es de CPU, de memoria, de caché, de disco o de red?

## Evaluación de rendimiento y benchmarks

Para comparar dos sistemas o dos versiones de un programa, se usan **figuras de mérito** como:

- **Speedup:** `T_antes / T_después`.
- **Eficiencia:** speedup dividido entre el número de recursos; 100 % si escala linealmente.
- **Tiempo de respuesta percentil 95/99:** más informativo que el promedio para sistemas con colas y picos.
- **Operaciones por segundo, transacciones por minuto, peticiones por segundo.**
- **IPC (instrucciones por ciclo):** recíproco del CPI; útil para entender si un cambio mejora o empeora la ejecución.

Los **benchmarks** son cargas de prueba estandarizadas. Los hay de aplicación (compilar un proyecto grande, renderizar una escena, servir una base de datos) y de microbenchmark (medir una operación aislada). SPEC publica suites como SPEC CPU, SPECpower y SPECvirt para evaluar CPU, consumo y virtualización. Un benchmark es útil si:

1. **Representa la carga real** que te importa; si tu programa hace consultas pequeñas a una base de datos, ganar en renderizado 3D no dice mucho.
2. **Es reproducible:** misma versión, mismo hardware, mismas condiciones de sistema, mismo compilador.
3. **Reporta lo que promete:** si anuncia rendimiento, debe publicar métricas de rendimiento y condiciones.
4. **No se optimiza para el benchmark:** si el programa detecta la prueba y hace trampa, el resultado pierde valor. Los benchmarks conducen a optimizaciones reales y a veces a comportamientos artificiales.

Un **microbenchmark** es fácil de hacer mal: el calentamiento de caché, el compilador que elimina código muerto, la resolución del reloj, el ruido del sistema operativo o el gobernador de frecuencia distorsionan los resultados. Por eso se repite muchas veces, se reportan mediana y dispersión, y se usa `perf` u otras herramientas para ver qué hace realmente la CPU.

## Metodología de análisis de rendimiento

Un método práctico, inspirado en la ingeniería de sistemas:

1. **Define el objetivo y la métrica.** ¿Reducir latencia p95 de una API? ¿Lograr que un lote termine en 2 horas? ¿Bajar el consumo?
2. **Establece una línea base reproducible.** Versión, configuración, datos, hardware, comando exacto y variabilidad.
3. **Mide antes de optimizar.** Perfila con `perf`, `strace`, contadores del sistema o herramientas del lenguaje para ubicar el **cuello de botella**. No optimices lo que no has medido: la intuición se equivoca con frecuencia.
4. **Forma una hipótesis.** «El 70 % del tiempo se va en consultas N+1 a la base de datos» o «los fallos de caché L3 dominan por recorrer la matriz por columnas».
5. **Haz un cambio pequeño y vuelve a medir.** Si no mejora, revierte. Un cambio por vez facilita atribuir el efecto.
6. **Comprueba regresiones y casos límite.** Que un benchmark mejore no significa que todos los casos mejoren; mide cargas representativas y verifica correctitud.
7. **Documenta el resultado y las condiciones.** Sin condiciones, un número no es comparable.

Errores de método frecuentes:

- **Medir una vez y declarar victoria.** El ruido del sistema puede ser mayor que la mejora.
- **Optimizar el promedio e ignorar los picos.** Un sistema puede tener buen promedio y sufrir pausas de segundos por recolección de basura o compactación.
- **Ignorar el efecto de la caché y del compilador.** Un bucle «vacío» puede desaparecer si el compilador ve que su resultado no se usa.
- **Comparar manzanas con naranjas.** Diferente hardware, carga, versión de biblioteca o tamaño de datos invalida la comparación.
- **Confundir correlación con causa.** «Subí la memoria y mejoró» puede deberse a que también cambió el índice.
- **No considerar la energía y el costo.** A veces un sistema más lento en tiempo de pared consume más energía total por hacer más trabajo; en otros casos lo contrario.

### Observabilidad y herramientas

En Linux, `perf stat` y `perf record` leen contadores de hardware (ciclos, instrucciones, fallos de caché, ramas mal predichas) y generan perfiles de dónde se va el tiempo. `time` mide tiempo real, de usuario y de sistema. `strace` muestra llamadas al sistema. En Python, `cProfile` y `timeit` dan una primera orientación. En aplicaciones web, las métricas de servidor (latencia, errores, saturación) y las trazas distribuidas ayudan a ubicar el componente lento. La clave es medir el sistema completo, no solo la función que sospechas.

## Cómo comprobar lo aprendido

1. Si un programa ejecuta 5 × 10⁸ instrucciones con CPI 2 en un CPU de 2.5 GHz, ¿cuánto tarda? Respuesta esperada: `5e8 × 2 / 2.5e9 = 0.4 s`.
2. Subes la frecuencia un 20 % pero los fallos de caché hacen que el CPI suba de 1.5 a 1.9. ¿Mejora el tiempo? Respuesta esperada: el factor de frecuencia 1.2 se pierde frente al CPI 1.9/1.5 ≈ 1.27; el tiempo empeora ligeramente (`1.27/1.2 ≈ 1.06`).
3. ¿Por qué recorrer una matriz por filas suele ser más rápido que por columnas en C? Respuesta esperada: los elementos de una fila están contiguos en memoria, hay localidad espacial y menos fallos de caché; por columnas se salta de línea.
4. Explica la diferencia entre latencia y caudal con un ejemplo de una cafetería. Respuesta esperada: latencia es lo que tarda tu café desde que lo pides; caudal es cuántos cafés sirve la barra por hora. Muchas tazas en paralelo pueden mejorar el caudal sin mejorar el tiempo de una taza.
5. Si el 80 % de un programa se puede paralelizar, ¿cuál es el speedup máximo según Amdahl? Respuesta esperada: `1 / (1 - 0.8) = 5×`.
6. Diseña un experimento para comparar dos versiones de una función de ordenamiento en Python. ¿Qué medirías, cómo evitarías el ruido y qué reportarías? Respuesta esperada: medir tiempos de varias ejecuciones con datos de distintos tamaños, usar `timeit` o `perf`, fijar versión y hardware, reportar mediana, dispersión y complejidad observada, no solo un número.

## Lo que esta ficha no resuelve

- No enseña microarquitectura avanzada, predicción de ramas ni diseño de cachés concretas.
- No cubre protocolos de coherencia ni modelos de consistencia formal; solo la intuición de por qué importan.
- No ejecuta ni certifica benchmarks SPEC; explica cómo leerlos y qué cuidar.
- No reemplaza el análisis estadístico riguroso ni el perfilado de un sistema real.

## Preguntas para seguir explorando

- ¿Por qué un programa con menos instrucciones puede ser más lento que uno con más instrucciones?
- ¿Cuándo el falso compartido arruina el rendimiento y cómo se evita en la práctica?
- ¿Qué métrica usarías para evaluar una API y cuál para un sistema de procesamiento por lotes?
- ¿Cómo saber si una mejora del 5 % es real y no ruido?
- ¿Qué tradeoffs entre rendimiento, energía y costo ves en tu propio equipo?
