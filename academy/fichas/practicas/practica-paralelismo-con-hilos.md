---
titulo: "Práctica — condiciones de carrera, candados e hilos en Python"
slug: practica-paralelismo-con-hilos
tipo: practica
disciplina: Informática
tema: Condiciones de carrera, candados, productor-consumidor, ThreadPoolExecutor, ProcessPoolExecutor y GIL
nivel: intermedio
estado: verificado
fecha_revision: 2026-12-29
resumen: Reproducir una pérdida de actualización entre dos hilos, corregirla con un candado, coordinar un productor y un consumidor con una cola, comparar tareas de espera y tareas de CPU con hilos y procesos, y entender qué papel juega el GIL.
prerrequisitos:
  - Haber leído Concurrencia y paralelismo
  - Saber escribir funciones, listas y bucles en Python
fundamentos:
  - Una condición de carrera aparece cuando dos hilos acceden a datos compartidos sin sincronización
  - Un candado serializa secciones críticas, pero debe usarse con cuidado para no bloquearse
  - Una cola sincronizada permite comunicar hilos productores y consumidores sin condiciones de carrera
  - Los hilos convienen para esperas de E/S; los procesos permiten usar varios núcleos en cómputo intensivo
  - El GIL de CPython limita la ejecución simultánea de bytecode Python en muchos hilos
relaciones:
  - prerrequisito:concurrencia-y-paralelismo
  - aplicacion_de:concurrencia-y-paralelismo
  - relacionado_con:programacion-paralela
  - relacionado_con:sistemas-operativos-procesos
  - relacionado_con:practica-complejidad
  - parte_de:informatica-mapa
fuentes:
  - Python Software Foundation — «threading — Creación de hilos y primitivas de sincronización» — https://docs.python.org/es/3/library/threading.html
  - Python Software Foundation — «queue — Cola de sincronización entre hilos» — https://docs.python.org/es/3/library/queue.html
  - Python Software Foundation — «concurrent.futures — Ejecución asíncrona de tareas» — https://docs.python.org/es/3/library/concurrent.futures.html
  - Python Software Foundation — «multiprocessing — Paralelismo basado en procesos» — https://docs.python.org/es/3/library/multiprocessing.html
  - Python Wiki — «Global Interpreter Lock» (consultado 29-12-2026) — https://wiki.python.org/moin/GlobalInterpreterLock
limites:
  - Es una práctica introductoria con tiempos y comportamientos que dependen de tu máquina, del sistema operativo y de la versión de Python.
  - No enseña programación asíncrona con asyncio, actores, memoria compartida avanzada, candados distribuidos ni depuración de interbloqueos en sistemas grandes.
  - No cubre todos los detalles del GIL ni de las versiones de Python con modo «free-threaded»; aquí se usa CPython estándar con GIL.
  - Los ejemplos usan solo biblioteca estándar y datos inventados; no miden rendimiento de aplicaciones reales ni garantizan mejoras de velocidad.
---

## Qué vas a practicar

Vas a construir un script de Python que muestra cuatro cosas:

1. Una **condición de carrera** reproducible: dos hilos leen el mismo contador, esperan y escriben, y una actualización se pierde.
2. La misma operación protegida con un **candado**, que recupera el resultado correcto.
3. Un **productor y un consumidor** que se comunican mediante una cola acotada.
4. Una comparación entre ejecución secuencial, con hilos y con procesos para tareas de espera (E/S simulada) y de CPU.

## Materiales y seguridad

Solo necesitas Python 3 y una terminal. Crea una carpeta temporal y trabaja ahí:

```sh
taller="/tmp/practica-hilos-$(id -u)"
mkdir -p "$taller"
cd "$taller"
python3 --version
```

Riesgo: bajo. Los scripts consumen CPU durante pocos segundos y no tocan archivos personales. No ejecutes bucles infinitos ni lances cientos de hilos; si algo se queda colgado, interrumpe con `Ctrl+C`.

## Experimento 1: carrera y candado

Guarda el archivo `hilos.py`:

```python
import queue
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor


def carrera_sin_candado():
    contador = 0
    barrera = threading.Barrier(2)

    def incrementar():
        nonlocal contador
        barrera.wait()
        valor = contador
        time.sleep(0.01)
        contador = valor + 1

    hilos = [threading.Thread(target=incrementar) for _ in range(2)]
    for h in hilos:
        h.start()
    for h in hilos:
        h.join()
    return contador


def carrera_con_candado():
    contador = 0
    barrera = threading.Barrier(2)
    candado = threading.Lock()

    def incrementar():
        nonlocal contador
        barrera.wait()
        with candado:
            valor = contador
            time.sleep(0.01)
            contador = valor + 1

    hilos = [threading.Thread(target=incrementar) for _ in range(2)]
    for h in hilos:
        h.start()
    for h in hilos:
        h.join()
    return contador


def productor_consumidor():
    cola = queue.Queue(maxsize=3)

    def productor():
        for i in range(5):
            cola.put(i)
            print("produjo", i)
        cola.put(None)

    def consumidor():
        while True:
            item = cola.get()
            if item is None:
                break
            print("consumió", item)

    tp = threading.Thread(target=productor)
    tc = threading.Thread(target=consumidor)
    tp.start()
    tc.start()
    tp.join()
    tc.join()


def tarea_io(n):
    time.sleep(0.1)
    return n * n


def tarea_cpu(n):
    return sum(i * i for i in range(n))


def main():
    print("Sin candado:", carrera_sin_candado(), "(esperado 2)")
    print("Con candado:", carrera_con_candado(), "(esperado 2)")
    productor_consumidor()

    inicio = time.perf_counter()
    r1 = [tarea_io(i) for i in range(8)]
    t_seq = time.perf_counter() - inicio

    inicio = time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as ex:
        r2 = list(ex.map(tarea_io, range(8)))
    t_hilos = time.perf_counter() - inicio
    print(f"I/O secuencial={t_seq:.2f}s hilos={t_hilos:.2f}s iguales={r1 == r2}")

    N = 2_000_000
    inicio = time.perf_counter()
    r = [tarea_cpu(N) for _ in range(4)]
    t_seq = time.perf_counter() - inicio

    inicio = time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as ex:
        r = list(ex.map(tarea_cpu, [N] * 4))
    t_h = time.perf_counter() - inicio

    inicio = time.perf_counter()
    with ProcessPoolExecutor(max_workers=4) as ex:
        r = list(ex.map(tarea_cpu, [N] * 4))
    t_p = time.perf_counter() - inicio
    print(f"CPU: secuencial={t_seq:.3f}s hilos={t_h:.3f}s procesos={t_p:.3f}s")


if __name__ == "__main__":
    main()
```

Ejecútalo con `python3 hilos.py`. La salida varía según la máquina, pero debe mostrar ideas claras:

```text
Sin candado: 1 (esperado 2)
Con candado: 2 (esperado 2)
...
I/O secuencial=0.80s hilos=0.20s iguales=True
CPU: secuencial=0.405s hilos=0.515s procesos=0.225s
```

En el primer experimento, ambos hilos leen `0` antes de que el otro escriba y ambos escriben `1`: se perdió una actualización. La barrera sincroniza el inicio para que el fallo sea reproducible; sin ella, la carrera podría aparecer solo a veces. Con el candado, el primer hilo completa lectura, espera y escritura antes de que el segundo entre; el resultado es `2`. Fíjate en que la barrera está **fuera** del candado: si estuviera dentro, el primer hilo esperaría al segundo mientras retiene el candado y se produciría un interbloqueo.

## Experimento 2: productor-consumidor

`queue.Queue(maxsize=3)` es una cola segura para hilos. El productor pone números y al final un centinela `None`; el consumidor extrae hasta recibir `None`. Si la cola está llena, el productor se bloquea hasta que haya espacio; si está vacía, el consumidor espera. Esa coordinación evita acceder a una lista compartida «a mano» y es la base de muchos sistemas de tareas.

Prueba a cambiar `maxsize=3` por `maxsize=1` y observa el orden de los mensajes: el productor se frena más. Si olvidas enviar el centinela, el consumidor queda esperando para siempre. Si usas un bucle `while True` sin condición de salida, también. Los programas concurrentes deben tener una forma clara de terminar.

## Experimento 3: hilos, procesos y el GIL

La parte de E/S simula ocho tareas que esperan `0.1` segundos. En secuencia tardan unos `0.8` s; con cuatro hilos, las esperas se solapan y baja a unos `0.2` s. Los resultados son los mismos. Esto refleja situaciones reales como descargar archivos, consultar una base de datos o esperar respuesta de una red: el hilo libera el GIL mientras espera.

La parte de CPU calcula sumas de cuadrados en Python puro. En CPython estándar, el **GIL** (Global Interpreter Lock) permite que solo un hilo ejecute bytecode Python a la vez, así que los hilos no aceleran el cálculo y pueden incluso añadir sobrecoste. Los procesos tienen memoria separada y pueden ejecutarse en varios núcleos, pero crear procesos y comunicar resultados cuesta tiempo. En la práctica, con `N = 2_000_000`, los procesos suelen ganar en cómputo puro y los hilos en esperas. Los números concretos dependen de cuántos núcleos tengas, de la carga de la máquina y de la versión de Python.

## Cómo registrar la práctica

Anota en una tabla:

| Prueba | Secuencial | Hilos | Procesos | ¿Qué explica la diferencia? |
|---|---|---|---|---|
| 8 tareas con espera de 0.1 s | | | | |
| 4 sumas de cuadrados | | | | |

Responde:

1. ¿Por qué sin candado el resultado fue 1 y no 2?
2. ¿Qué pasaría si la barrera se moviera dentro del candado?
3. ¿Por qué el consumidor necesita el centinela `None`?
4. ¿Por qué los hilos ayudan en E/S pero no en CPU puro bajo el GIL?
5. ¿Cuándo usarías `ProcessPoolExecutor` y cuándo `ThreadPoolExecutor`?

## Errores comunes

- Poner `barrera.wait()` o cualquier espera larga dentro de un candado que otro hilo necesita: interbloqueo.
- Proteger con candado solo una parte de la operación: dos hilos pueden intercalar las partes desprotegidas.
- Usar `time.sleep` para «arreglar» carreras: cambia el momento, no garantiza exclusión.
- Olvidar `join()` o el centinela: el programa termina antes de tiempo o se queda esperando.
- Ejecutar `ProcessPoolExecutor` sin `if __name__ == "__main__":`: en plataformas que usan `spawn` o `forkserver`, los procesos hijos vuelven a importar el módulo y fallan o se multiplican.
- Crear demasiados hilos o procesos para tareas pequeñas: el costo de coordinación supera el beneficio.
- Compartir listas, diccionarios o archivos entre hilos sin sincronización y suponer que «casi siempre funciona».

## Lo que esta práctica no cubre

- No enseña `asyncio`, programación reactiva, actores ni sistemas distribuidos.
- No cubre interbloqueos complejos, prioridades, condiciones de variable, semáforos ni monitores en profundidad.
- No mide rendimiento de aplicaciones reales ni enseña a perfilar con herramientas avanzadas.
- No enseña a usar el modo free-threaded de Python ni a modificar el GIL.

## Preguntas para seguir explorando

- ¿Qué pasa con el resultado si cambias `time.sleep(0.01)` por `0` y ejecutas el script muchas veces?
- ¿Cómo afectaría tener 2 núcleos en lugar de 8 a la comparación de procesos?
- ¿Por qué dos hilos que solo leen datos compartidos no necesitan candado?
- ¿Qué otras estructuras de la biblioteca estándar son seguras para hilos y cuáles no?
- ¿Cómo harías para que un servidor atienda muchas conexiones sin crear un hilo por conexión?
