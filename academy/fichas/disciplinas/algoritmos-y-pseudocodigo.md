---
titulo: "Algoritmos y pseudocódigo: resolver el problema antes de programar"
slug: algoritmos-y-pseudocodigo
tipo: disciplina
disciplina: Informática
tema: Secuencia, decisión, iteración y costo
nivel: inicial
estado: verificado
fecha_revision: 2026-12-28
resumen: Qué es un algoritmo, cómo describirlo con pseudocódigo y cómo comprobarlo con ejemplos y casos límite antes de escribir código.
prerrequisitos:
  - Operaciones aritméticas básicas con números enteros y decimales
  - No hace falta saber programar
fundamentos:
  - Un algoritmo es una secuencia finita y ordenada de pasos que resuelve una clase de problemas
  - Secuencia, decisión e iteración son las tres estructuras básicas para describir pasos
  - El pseudocódigo prioriza la lógica sobre la sintaxis de un lenguaje
  - Probar con ejemplos, trazar a mano y buscar casos límite atrapa errores antes de programar
  - Contar operaciones permite comparar soluciones sin todavía usar notación formal
relaciones:
  - prerrequisito:investigar-y-verificar
  - parte_de:informatica-mapa
  - relacionado_con:representacion-de-datos
  - fundamenta:primer-programa-python
fuentes:
  - ACM, IEEE-CS y AAAI (2024) — CS2023: Algorithmic Foundations — https://csed.acm.org/algorithms-and-complexity/
  - Miller y Ranum — Problem Solving with Algorithms and Data Structures using Python (Runestone Academy) — https://runestone.academy/ns/books/published/pythonds/index.html
  - MDN Web Docs — «Algorithm» (Glosario) — https://developer.mozilla.org/es/docs/Glossary/Algorithm
limites:
  - El pseudocódigo no tiene una sintaxis única; aquí se usa una convención legible con palabras en español.
  - El costo se presenta de forma intuitiva contando operaciones. La notación Big-O y su análisis formal llegan en el Nivel 2.
  - Un algoritmo correcto para un ejemplo no es automáticamente correcto para todos los casos; esta ficha enseña a buscar contraejemplos, no a demostrar teoremas.
  - Los problemas de esta ficha son pequeños; no es un curso de diseño de algoritmos avanzados.
---

## Objetivo de aprendizaje

Al terminar podrás escribir el pseudocódigo de un algoritmo sencillo, justificar por qué resuelve el problema, trazar su ejecución con datos concretos y detectar casos límite antes de pasar a Python.

## Qué es un algoritmo

Un **algoritmo** es una secuencia finita de pasos ordenados que, dada una entrada válida, produce una salida correcta en tiempo finito. Esa definición trae cuatro exigencias:

1. **Finitud:** tarde o temprano termina.
2. **Precisión:** cada paso es inequívoco.
3. **Entrada y salida:** se sabe qué recibe y qué debe devolver.
4. **Generalidad:** resuelve una clase de problemas, no solo un caso particular.

Una receta de cocina se parece a un algoritmo, pero no siempre cumple las cuatro. «Sazona hasta que sepa bien» no es inequívoco. «Busca el nombre en una lista» sí se puede precisar paso a paso.

## Pseudocódigo

El **pseudocódigo** es una forma de escribir un algoritmo con la lógica clara y sin preocuparse por puntos y comas ni por el nombre exacto de las funciones de un lenguaje. No hay un estándar obligatorio; en esta ficha usamos una convención:

```
ALGORITMO nombre(entradas)
  instrucción
  SI condición ENTONCES
    instrucción
  FIN SI
  MIENTRAS condición HACER
    instrucción
  FIN MIENTRAS
  DEVOLVER valor
FIN ALGORITMO
```

La flecha `←` significa «guarda este valor en la variable». `←` no es código Python; es solo notación para razonar.

## Las tres estructuras básicas

Cualquier algoritmo se puede construir combinando tres formas de control:

- **Secuencia:** hacer una cosa y luego la siguiente.
- **Decisión:** si se cumple una condición, hacer una cosa; si no, hacer otra.
- **Iteración:** repetir un bloque mientras se cumpla una condición, o para cada elemento de una colección.

Ejemplo de secuencia:

```
grados_c ← leer("Temperatura en Celsius")
grados_f ← grados_c * 9 / 5 + 32
escribir("Resultado:", grados_f)
```

Ejemplo de decisión:

```
SI edad >= 18 ENTONCES
  escribir("Mayor de edad")
SINO
  escribir("Menor de edad")
FIN SI
```

Ejemplo de iteración:

```
total ← 0
PARA cada número en [1, 2, 3, 4] HACER
  total ← total + número
FIN PARA
escribir(total)   // 10
```

## Un algoritmo completo: el máximo de una lista

Problema: dada una lista no vacía de números, devolver el mayor. Antes de escribir pasos, define el contrato: recibe una lista de números, devuelve un número que pertenece a la lista y es mayor o igual que todos los demás.

```
ALGORITMO maximo(lista)
  SI lista está vacía ENTONCES
    error "La lista no puede estar vacía"
  FIN SI

  mayor ← lista[0]
  PARA cada x en el resto de la lista HACER
    SI x > mayor ENTONCES
      mayor ← x
    FIN SI
  FIN PARA

  DEVOLVER mayor
FIN ALGORITMO
```

¿Por qué inicializar `mayor` con el primer elemento y no con 0? Porque si todos los números fueran negativos, 0 nunca sería reemplazado y el resultado sería incorrecto. Ese es un caso límite que se descubre pensando antes de programar.

## Trazar a mano

Trazar es seguir el algoritmo con datos concretos y anotar cómo cambian las variables. Con la lista `[4, 9, 2]`:

| Paso | x | mayor antes | ¿x > mayor? | mayor después |
|---|---|---|---|---|
| Inicio | — | — | — | 4 |
| 1 | 9 | 4 | sí | 9 |
| 2 | 2 | 9 | no | 9 |

Resultado: 9. Prueba también con `[7]`, `[-5, -2, -9]` y `[3, 3, 3]`. Si el algoritmo falla en alguno, el error está en el diseño, no en la computadora.

## Costo: contar operaciones sin fórmulas todavía

Si la lista tiene `n` elementos, el algoritmo anterior hace aproximadamente `n - 1` comparaciones. El trabajo crece de forma **lineal** con el tamaño de la entrada: si duplicas la lista, haces el doble de comparaciones.

Ahora mira este algoritmo para saber si hay duplicados:

```
ALGORITMO hay_duplicados(lista)
  PARA i desde 0 hasta longitud(lista) - 1 HACER
    PARA j desde i + 1 hasta longitud(lista) - 1 HACER
      SI lista[i] == lista[j] ENTONCES
        DEVOLVER verdadero
      FIN SI
    FIN PARA
  FIN PARA
  DEVOLVER falso
FIN ALGORITMO
```

Compara cada par de elementos. Con `n` elementos, el número de comparaciones en el peor caso es proporcional a `n²`: si `n = 10` son unas 45; si `n = 1000` son unas 499 500. Eso es crecimiento **cuadrático**. Se puede resolver mejor, pero eso requiere estructuras que verás en el Nivel 2; por ahora basta con notar que dos algoritmos correctos pueden costar muy distinto.

## Errores frecuentes

- **Inicializar con un valor arbitrario.** Si buscas el máximo de números que pueden ser negativos, empezar en 0 es un error.
- **Olvidar casos límite:** lista vacía, un solo elemento, elementos repetidos, todos negativos, cero.
- **Confundir `>` con `>=`.** A veces da igual y a veces no; pregúntate si quieres conservar la primera o la última aparición.
- **Ciclos que no terminan.** Si dentro de un `MIENTRAS` no cambia nada que afecte la condición, el ciclo puede ser infinito.
- **Pasos ambiguos.** «Ordena la lista» sin decir cómo no sirve si el objetivo es entender el algoritmo; usa una operación ya definida o escribe los pasos.

## Cómo comprobar lo aprendido

1. Escribe el pseudocódigo de un algoritmo que reciba una lista de números y devuelva su promedio, con un error explícito si la lista está vacía. Pista: primero suma y cuenta.
2. Traza a mano `maximo([-3, -7, -1])`. ¿Qué valor toma `mayor` en cada paso? Resultado final esperado: `-1`.
3. Escribe un algoritmo que cuente cuántos números pares hay en una lista. Cuenta sus operaciones para una lista de 10 elementos. Solución esperada: recorre la lista una vez y hace una comprobación por elemento.
4. Encuentra un caso con el que falle este algoritmo para calcular el promedio: `promedio ← suma / cantidad`, donde `cantidad` empieza en 0 y se cuenta después de dividir. Explica el error.

## Preguntas para seguir explorando

- ¿Por qué un algoritmo puede ser correcto y aun así ser demasiado lento para usarse?
- ¿Qué diferencia hay entre un algoritmo y un programa?
- ¿Cómo comprobarías que un algoritmo funciona para *todos* los casos y no solo para los que probaste?

Continúa con [Tu primer programa en Python](primer-programa-python.html) para convertir estas ideas en código ejecutable.

¿Quieres practicar este tema? En [DatherX Códice](https://datherx.github.io/codice/) puedes resolver los ejercicios 3 y 4 de Algoritmos y pseudocódigo (Informática, Nivel 1).
