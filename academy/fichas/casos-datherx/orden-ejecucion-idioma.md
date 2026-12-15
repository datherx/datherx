---
titulo: Orden de ejecución: por qué el idioma volvía a inglés
slug: orden-ejecucion-idioma
tipo: caso
disciplina: Sistemas operativos
tema: Procesos en cadena y estado compartido
nivel: inicial
estado: experiencia
fecha_revision: 2026-12-13
proyecto: DatherX OS
version: 0.4.0 «Obsidiana»
commit: 498fb26
resumen: Un script propio configuraba español de México, pero otro proceso corría después y lo borraba. Qué pasó y qué enseña para cualquier sistema con pasos en orden.
prerrequisitos:
  - Saber leer instrucciones paso a paso (no requiere programar)
fundamentos:
  - El orden en que ocurren los pasos cambia el resultado final
  - Estado compartido y sobrescritura silenciosa
  - Depurar mirando qué se ejecutó al final, no solo lo que tú escribiste
relaciones:
  - evidencia_de:investigar-y-verificar
  - relacionado_con:recurso-compartido-arranque
fuentes:
  - DatherX (2026-12-12) — Commit 498fb26 — https://github.com/datherx/datherx/commit/498fb26
  - Archivo en el repositorio — distro/config/hooks/normal/9100-locale.hook.chroot
limites:
  - La numeración de hooks (1000–9020 vs 9100) es específica de live-build en Debian; otros constructores de sistemas usan mecanismos distintos.
  - En la fecha de este registro (2026-12-13), el cambio quedó en el repositorio y la ISO terminó de compilarse, pero la imagen nueva todavía estaba pendiente de prueba de arranque tras este ajuste.
---

## Qué pertenece a DatherX y qué puedes llevarte a otro campo

- **Contexto original (DatherX OS):** cómo ordena `live-build` los scripts que construyen la imagen del sistema operativo en Debian 13.
- **Idea transferible (cualquier disciplina):** cuando varios pasos modifican el **mismo recurso o archivo**, gana el último que escribe, no el que tenía la mejor intención.

## El problema observado

Al construir la imagen ISO de DatherX OS, un script propio configuraba el idioma en español de México (`LANG=es_MX.UTF-8`). Aun así, al arrancar la imagen, el instalador seguía saliendo en inglés.

La primera suposición fácil habría sido culpar al programa instalador. En lugar de adivinar, se inspeccionó el archivo final dentro de la imagen generada y los scripts propios de la herramienta constructora (`live-build`).

## Qué estaba pasando en realidad

En `live-build`, los scripts de ajuste (llamados *hooks*) se ejecutan en orden alfabético según el número al inicio de su nombre:

1. Primero corría el script propio de DatherX (numerado `0300`), escribiendo `es_MX.UTF-8` en `/etc/locale.conf` (al que apunta `/etc/default/locale`).
2. Después, entre los números `1000` y `9020`, corrían los scripts internos de `live-build`. Uno llamado `1020-create-locales-files` ejecutaba `LANG=C.UTF-8 > /etc/default/locale`, borrando el idioma anterior sin dar ningún mensaje de error.

No había ningún fallo en el instalador: el problema era el **orden de ejecución sobre un recurso compartido**.

## La decisión y la verificación

En vez de pelear con el programa instalador o parchear síntomas, el script propio se renumeró a `9100-locale.hook.chroot` (después de `9020`), acompañado de una verificación automática (`9999-verifica.hook.chroot`) que comprueba el contenido real al final del armado.

## Por qué esto importa fuera de Linux

El mismo patrón aparece en lugares que no tienen nada que ver con sistemas operativos:

- **En una cocina o taller:** si alguien limpia y ordena una mesa antes de que otra persona corte madera encima, el orden final deja aserrín aunque el primero haya limpiado perfecto.
- **En organización de documentos:** si dos personas editan la misma hoja de cálculo sin orden o control de versiones, la última copia guardada pisa los cambios de la primera.
- **En biología o medicina (analogía limitada):** el momento en que ocurre una señal importa tanto como la señal misma; una sustancia liberada antes o después cambia el efecto.

## Cómo comprobar lo aprendido

1. Piensa en una tarea cotidiana donde dos pasos toquen lo mismo (por ejemplo, ordenar un cuarto, editar un trabajo en equipo o preparar una mezcla).
2. Explica qué pasaría si inviertes el orden de los dos pasos.
3. Propón una comprobación final sencilla que avise si el paso anterior fue sobrescrito.

## Preguntas para seguir explorando

- ¿Por qué un error que **no muestra mensaje de fallo** suele ser más difícil de encontrar que un programa que se cierra?
- ¿En qué situaciones conviene impedir que el segundo paso toque el archivo, en lugar de solo mover el primer paso al final?
