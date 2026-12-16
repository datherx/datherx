# Esquema de fichas de DatherX Academy

El documento fundacional vive en `academy/vision.md` y el generador lo publica
como `web/academy/vision.html`. No edites el HTML generado a mano: cambia el
Markdown y ejecuta `tools/genera-academy.py`.

Cada ficha es un archivo Markdown (`.md`) dentro de `academy/fichas/`.
Empieza con un bloque de metadatos entre líneas `---` (formato clave-valor sencillo; listas con `- `).

## Campos obligatorios (todas las fichas)

- `id` (opcional, recomendado): Identificador estable del artículo. Si falta, se usa `slug`.
- `titulo`: Título claro de la ficha.
- `slug`: Nombre de archivo HTML sin extensión (solo minúsculas, números y guiones, ej. `investigar-sin-asumir`).
- `tipo`: Uno de:
  - `fundamento` (método para aprender, investigar o pensar)
  - `caso` (experiencia real trazable del desarrollo de DatherX)
  - `disciplina` (contenido de cualquier área del conocimiento, técnica o no)
  - `conexion` (relación explícita entre dos disciplinas)
  - `practica` (ejercicio o laboratorio aislado, fuera de producción)
- `disciplina`: Disciplina principal (ej. `Método y evidencia`, `Sistemas y kernel`, `Cuerpo y salud`, `Software y web`).
- `tema`: Tema concreto dentro de esa disciplina.
- `nivel`: `inicial` | `intermedio` | `profundo`.
- `estado`: `verificado` | `experiencia` | `simulacion` | `propuesta`.
  - No se presenta una propuesta como implementada ni una simulación como evidencia real.
- `fecha_revision`: `YYYY-MM-DD`.
- `resumen`: Una o dos oraciones describiendo qué aprenderá o explorará la persona.
- `fundamentos`: Lista de ideas base que toca la ficha.
- `prerrequisitos`: Lista de conocimientos previos necesarios (o `Ninguno` si parte de cero).
- `fuentes`: Lista de referencias reales con autor/institución, fecha y URL o ruta del repo.
- `limites`: Lista de advertencias, alcance real y dónde deja de aplicar lo explicado.
- `conexiones` (legado, opcional): Lista de slugs relacionados. El generador los interpreta como relación `relacionado_con`.
- `relaciones` (recomendado, opcional): Lista tipada para el grafo. Formato por ítem: `tipo:destino` (ej. `prerrequisito:investigar-y-verificar`). Tipos válidos: `prerrequisito`, `parte_de`, `deriva_de`, `fundamenta`, `evidencia_de`, `aplicacion_de`, `analogia_con`, `contradice`, `relacionado_con`, `amplia`, `sustituye`, `revisa`. El destino debe ser un slug existente.

## Campos extra según el tipo

### Si `tipo: caso` (obligatorios)
- `proyecto`: Ej. `DatherX OS`.
- `version`: Ej. `0.4.0 «Obsidiana»`.
- `commit`: Hash corto o completo existente en el historial de Git (ej. `498fb26`).
- En el cuerpo debe distinguirse explícitamente qué pertenece al contexto original y qué puede transferirse a otras disciplinas.

### Si `tipo: conexion` (obligatorios)
- `origen`: Disciplina o concepto de entrada.
- `destino`: Disciplina o concepto conectado.
- En el cuerpo debe explicarse: qué ilumina la analogía, sus diferencias reales y dónde deja de ser válida.

### Si `tipo: disciplina` de alto riesgo (ej. medicina/salud/seguridad física)
- Debe incluir en `limites` la distinción explícita entre educación general y evaluación, diagnóstico o intervención profesional.

## Reglas de seguridad antes de publicar

- Nunca incluir rutas personales locales, contraseñas, tokens, claves privadas ni datos personales.
- El script `tools/genera-academy.py --check` falla si detecta metadatos faltantes, enlaces rotos o patrones sensibles.
