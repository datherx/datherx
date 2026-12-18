---
titulo: Práctica aislada: probar una hipótesis sin tocar tu sistema real
slug: laboratorio-aislado-verificacion
tipo: practica
disciplina: Metodología de la investigación
tema: Experimentación segura en entorno aislado
nivel: inicial
estado: verificado
fecha_revision: 2026-12-13
resumen: Ejercicio práctico en una carpeta temporal para comprobar cómo cambia la huella digital de un archivo al modificar un solo carácter, sin arriesgar archivos reales.
prerrequisitos:
  - Tener acceso a una terminal Linux (puede ser la sesión viva desde USB)
fundamentos:
  - Aislamiento del entorno de pruebas antes de experimentar
  - Evidencia reproducible mediante suma SHA-256
  - Limpieza al terminar un experimento
relaciones:
  - aplicacion_de:investigar-y-verificar
  - relacionado_con:recurso-compartido-arranque
fuentes:
  - Especificación fundacional de DatherX Academia (Sección 14: Laboratorios y experimentación) — https://github.com/datherx/datherx
limites:
  - Esta práctica trabaja solo dentro de una carpeta temporal nueva (/tmp/practica-academy). No modifica configuraciones ni paquetes del sistema operativo.
  - No requiere permisos de administrador (sudo).
---

## Regla de todo laboratorio

Antes de experimentar, **separa el lugar de pruebas del lugar donde vives o trabajas**. Cometer errores es útil para aprender solo cuando el error no destruye tu trabajo real.

En esta práctica vas a comprobar una idea fundamental de integridad de datos: *si un archivo cambia aunque sea en una sola letra, su huella SHA-256 cambia por completo*.

## Paso 1: crear el espacio aislado

Crea una carpeta temporal exclusiva para la prueba y entra en ella:

```sh
mkdir -p /tmp/practica-academy
cd /tmp/practica-academy
```

## Paso 2: crear un archivo de prueba y medirlo

Escribe una frase sencilla en un archivo y calcula su suma SHA-256:

```sh
printf 'Hola Academia\n' > prueba.txt
sha256sum prueba.txt
```

Anota los primeros y últimos caracteres de la huella que apareció en pantalla.

## Paso 3: formular una hipótesis y cambiar un carácter

Antes de ejecutar nada, responde mentalmente: *si cambio solo la `A` mayúscula por `a` minúscula, ¿cambiará solo un carácter de la huella o cambiará casi toda?*

Ahora compruébalo:

```sh
printf 'Hola academy\n' > prueba.txt
sha256sum prueba.txt
```

Observa el resultado real y compáralo con tu hipótesis.

## Paso 4: limpiar el laboratorio

Cuando termines, borra únicamente la carpeta temporal que creaste:

```sh
cd ~
rm -rf /tmp/practica-academy
```

## Qué demuestra este experimento

- Que un cambio mínimo en la entrada transforma por completo una suma criptográfica (`efecto avalancha`), razón por la cual sirve para verificar si una descarga de varios gigabytes llegó intacta o se dañó por un solo bit.
- Que puedes diseñar pruebas rápidas, medibles y reversibles antes de tocar un proyecto real.
