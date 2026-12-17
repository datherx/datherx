#!/usr/bin/env python3
"""DatherX Academy — generador y validador estático (solo librería estándar).

Uso:
    tools/genera-academy.py          Genera web/academy/*.html, catalogo.json y sitemap.xml
    tools/genera-academy.py --check  Valida fichas, seguridad, commits y enlaces sin escribir

Lee archivos Markdown de academy/fichas/**/*.md y genera páginas HTML estáticas
listas para GitHub Pages y para funcionar sin JavaScript, sin backend y sin IA.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path
from typing import Any

RAIZ = Path(__file__).resolve().parent.parent
FICHAS_DIR = RAIZ / "academy" / "fichas"
VISION_PATH = RAIZ / "academy" / "vision.md"
SALIDA_DIR = RAIZ / "web" / "academy"
SITEMAP_PATH = RAIZ / "web" / "sitemap.xml"
BASE_PUBLICA = "https://datherx.github.io/datherx"

TIPOS_VALIDOS = {
    "fundamento": "Fundamento",
    "caso": "Caso de estudio",
    "disciplina": "Disciplina",
    "conexion": "Conexión interdisciplinaria",
    "practica": "Práctica aislada",
}

NIVELES_VALIDOS = {
    "inicial": "Inicial",
    "intermedio": "Intermedio",
    "profundo": "Profundo",
}

ESTADOS_VALIDOS = {
    "verificado": "Verificado",
    "experiencia": "Experiencia registrada",
    "simulacion": "Simulación",
    "propuesta": "Propuesta",
}


def _svg(contenido: str) -> str:
    return (
        '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" '
        'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        f"{contenido}</svg>"
    )


ICONO_DISCIPLINA_DEFECTO = _svg('<circle cx="12" cy="12" r="7"/>')

# Orden, descripción e icono de cada disciplina. Las fichas siguen declarando
# su disciplina en el frontmatter; aquí solo se decide cómo se presenta.
DISCIPLINAS_INFO: dict[str, dict[str, str | int]] = {
    "Método y evidencia": {
        "orden": 1,
        "descripcion": "Investigar, comprobar y aprender sin perderte.",
        "icono": _svg(
            '<circle cx="11" cy="11" r="6"/><path d="m20 20-4.2-4.2"/>'
            '<path d="m8.5 11 2 2 3.5-4"/>'
        ),
    },
    "Matemáticas": {
        "orden": 2,
        "descripcion": "Razones, sombras y precios para comparar.",
        "icono": _svg('<path d="M3 20h18L3 4v16Z"/><path d="M7 16h3v3"/>'),
    },
    "Física": {
        "orden": 3,
        "descripcion": "Ondas, sonido y densidad con medidas caseras.",
        "icono": _svg(
            '<path d="M4 10v4M8 7v10M12 4v16M16 8v8M20 10v4"/>'
        ),
    },
    "Química": {
        "orden": 4,
        "descripcion": "Acidez, disolución y mezclas que cambian de color.",
        "icono": _svg(
            '<path d="M9 3h6"/><path d="M10 3v6l-5 8a2 2 0 0 0 1.7 3h10.6a2 2 0 0 0 1.7-3l-5-8V3"/>'
            '<path d="M7.5 15h9"/>'
        ),
    },
    "Biología": {
        "orden": 5,
        "descripcion": "Semillas, pulso y lo que puedes comprobar en casa.",
        "icono": _svg(
            '<path d="M12 21v-8"/><path d="M12 13c0-3.3-2.7-6-6-6 0 3.3 2.7 6 6 6Z"/>'
            '<path d="M12 11c0-2.8 2.2-5 5-5 0 2.8-2.2 5-5 5Z"/>'
        ),
    },
    "Cuerpo y salud": {
        "orden": 6,
        "descripcion": "Circulación y cómo leer lo que consumimos.",
        "icono": _svg(
            '<path d="M20.8 5.6a5 5 0 0 0-7.1 0L12 7.3l-1.7-1.7a5 5 0 1 0-7.1 7.1L12 21l8.8-8.3a5 5 0 0 0 0-7.1Z"/>'
        ),
    },
    "Música": {
        "orden": 7,
        "descripcion": "Pulso, escalas y por qué una octava es el doble.",
        "icono": _svg(
            '<path d="M9 18V5l10-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="16" cy="16" r="3"/>'
        ),
    },
    "Sistemas y kernel": {
        "orden": 8,
        "descripcion": "Orden, arranque y recursos compartidos.",
        "icono": _svg(
            '<rect x="7" y="7" width="10" height="10" rx="2"/>'
            '<path d="M10 3v2M14 3v2M10 19v2M14 19v2M3 10h2M3 14h2M19 10h2M19 14h2"/>'
            '<rect x="10" y="10" width="4" height="4" rx="1"/>'
        ),
    },
    "Software y web": {
        "orden": 9,
        "descripcion": "Versiones, archivos y sitios sin backend.",
        "icono": _svg(
            '<path d="m8 8-4 4 4 4"/><path d="m16 8 4 4-4 4"/><path d="m13 6-2 12"/>'
        ),
    },
}


def orden_disciplina(nombre: str) -> tuple[int, str]:
    info = DISCIPLINAS_INFO.get(nombre)
    return (int(info["orden"]) if info else 99, nombre)


def slug_disciplina(nombre: str) -> str:
    base = unicodedata.normalize("NFD", nombre)
    base = "".join(c for c in base if unicodedata.category(c) != "Mn")
    base = re.sub(r"[^a-zA-Z0-9]+", "-", base).strip("-").lower()
    return f"disc-{base or 'disciplina'}"


DISC_VISTA_PREVIA = 3


def tarjeta_disciplina(nombre: str, total: int, items: list[str]) -> str:
    info = DISCIPLINAS_INFO.get(nombre, {})
    descripcion = str(info.get("descripcion", ""))
    icono = str(info.get("icono", ICONO_DISCIPLINA_DEFECTO))
    desc_html = f'\n  <p class="disc-desc">{html.escape(descripcion)}</p>' if descripcion else ""
    cuenta = f"{total} {'ficha' if total == 1 else 'fichas'}"
    vista = items[:DISC_VISTA_PREVIA]
    resto = items[DISC_VISTA_PREVIA:]
    listas = f'  <ul class="disc-lista disc-vista">{"".join(vista)}</ul>'
    if resto:
        listas += (
            f'\n  <details class="disc-detalles">'
            f'<summary>Ver las {total} fichas</summary>'
            f'<ul class="disc-lista disc-resto">{"".join(resto)}</ul>'
            f'</details>'
        )
    return (
        f'<article class="disc-card" id="{slug_disciplina(nombre)}">\n'
        f'  <div class="disc-cabeza">\n'
        f'    <span class="disc-icono" aria-hidden="true">{icono}</span>\n'
        f'    <span class="disc-cuenta">{cuenta}</span>\n'
        f'  </div>\n'
        f'  <h3>{html.escape(nombre)}</h3>{desc_html}\n'
        f'{listas}\n'
        f'</article>'
    )

# Tipos de relación del grafo (spec: grafo de conocimiento). Se guardan en
# snake_case; "relacionado_con" es el valor por defecto para `conexiones`.
TIPOS_RELACION = {
    "prerrequisito": "Prerrequisito",
    "parte_de": "Parte de",
    "deriva_de": "Derivado de",
    "fundamenta": "Fundamenta",
    "evidencia_de": "Evidencia de",
    "aplicacion_de": "Aplicación de",
    "analogia_con": "Analogía con",
    "contradice": "Contradice",
    "relacionado_con": "Relacionado con",
    "amplia": "Amplía",
    "sustituye": "Sustituye",
    "revisa": "Revisa",
}

CAMPOS_OBLIGATORIOS = [
    "titulo",
    "slug",
    "tipo",
    "disciplina",
    "tema",
    "nivel",
    "estado",
    "fecha_revision",
    "resumen",
    "prerrequisitos",
    "fundamentos",
    "fuentes",
    "limites",
]

PATRONES_SENSIBLES = [
    (re.compile(r"/home/shadow\b"), "ruta personal local (/home/shadow)"),
    (re.compile(r"/run/media/shadow\b"), "ruta de montaje local"),
    (re.compile(r"\b(gho|ghp|github_pat)_[A-Za-z0-9_]{10,}"), "token de GitHub"),
    (re.compile(r"obsidiana2026"), "contraseña de prueba de VM"),
    (re.compile(r"\b85954\b"), "contraseña local"),
]


def parse_frontmatter(texto: str, archivo: Path) -> tuple[dict[str, Any], str]:
    lineas = texto.splitlines()
    if not lineas or lineas[0].strip() != "---":
        raise ValueError(f"{archivo}: falta el bloque inicial '---'")
    fin = None
    for i in range(1, len(lineas)):
        if lineas[i].strip() == "---":
            fin = i
            break
    if fin is None:
        raise ValueError(f"{archivo}: falta el cierre '---' del bloque de metadatos")

    meta: dict[str, Any] = {}
    clave_actual: str | None = None
    for idx, raw in enumerate(lineas[1:fin], start=2):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if re.match(r"^\s*-\s+", raw):
            if clave_actual is None:
                raise ValueError(f"{archivo}:{idx}: elemento de lista sin clave previa")
            valor = re.sub(r"^\s*-\s+", "", raw).strip()
            if not isinstance(meta[clave_actual], list):
                meta[clave_actual] = []
            meta[clave_actual].append(valor)
            continue
        if ":" not in raw:
            raise ValueError(f"{archivo}:{idx}: línea de metadatos inválida: {raw!r}")
        clave, resto = raw.split(":", 1)
        clave = clave.strip()
        valor = resto.strip()
        clave_actual = clave
        if valor == "":
            meta[clave] = []
        else:
            if (valor.startswith('"') and valor.endswith('"')) or (
                valor.startswith("'") and valor.endswith("'")
            ):
                valor = valor[1:-1]
            meta[clave] = valor

    cuerpo = "\n".join(lineas[fin + 1 :]).strip() + "\n"
    return meta, cuerpo


def verificar_commit_git(commit: str) -> bool:
    try:
        res = subprocess.run(
            ["git", "cat-file", "-t", f"{commit}^{{commit}}"],
            cwd=RAIZ,
            capture_output=True,
            text=True,
            timeout=5,
        )
        return res.returncode == 0 and res.stdout.strip() == "commit"
    except Exception:
        return False


def normalizar_relaciones(meta: dict[str, Any]) -> list[dict[str, str]]:
    """Convierte `relaciones` y `conexiones` (legado) a una lista uniforme.

    Formatos aceptados en `relaciones` (lista):
    - "tipo:destino"              (string, compatible con el parser actual)
    - "tipo:destino:nota"         (nota opcional)
    - {tipo, destino, nota}       (dict, por compatibilidad futura)
    `conexiones` (legado): lista de slugs => tipo relacionado_con.
    """
    rels: list[dict[str, str]] = []
    vistas: set[tuple[str, str]] = set()

    def agregar(tipo: str, destino: str, nota: str = "") -> None:
        tipo = str(tipo).strip()
        destino = str(destino).strip()
        nota = str(nota).strip()
        if not tipo or not destino:
            return
        clave = (tipo, destino)
        if clave in vistas:
            return
        vistas.add(clave)
        item: dict[str, str] = {"tipo": tipo, "destino": destino}
        if nota:
            item["nota"] = nota
        rels.append(item)

    for item in meta.get("relaciones") or []:
        if isinstance(item, dict):
            agregar(item.get("tipo", ""), item.get("destino", ""), item.get("nota", ""))
        elif isinstance(item, str):
            bruto = item.strip()
            if not bruto:
                continue
            # "tipo:destino" o "tipo:destino:nota" (destino es slug sin ':')
            partes = bruto.split(":", 2)
            if len(partes) >= 2:
                agregar(partes[0], partes[1], partes[2] if len(partes) == 3 else "")
            else:
                # destino solo => relacionado_con
                agregar("relacionado_con", bruto)
        # otras formas se validan en validar_ficha.

    # Compatibilidad: `conexiones` (lista de slugs) => relacionado_con.
    for slug in meta.get("conexiones") or []:
        if isinstance(slug, str):
            agregar("relacionado_con", slug)

    return rels


def validar_ficha(meta: dict[str, Any], cuerpo: str, archivo: Path) -> list[str]:
    errores: list[str] = []

    for campo in CAMPOS_OBLIGATORIOS:
        val = meta.get(campo)
        if not val:
            errores.append(f"{archivo}: falta el campo obligatorio '{campo}'")

    slug = str(meta.get("slug", ""))
    if slug and not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        errores.append(f"{archivo}: slug inválido ({slug!r}); usa minúsculas, números y guiones")

    id_art = str(meta.get("id", slug))
    if id_art and not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", id_art):
        errores.append(f"{archivo}: id inválido ({id_art!r}); usa minúsculas, números y guiones")

    tipo = meta.get("tipo")
    if tipo and tipo not in TIPOS_VALIDOS:
        errores.append(f"{archivo}: tipo inválido ({tipo!r}); usa {sorted(TIPOS_VALIDOS)}")

    nivel = meta.get("nivel")
    if nivel and nivel not in NIVELES_VALIDOS:
        errores.append(f"{archivo}: nivel inválido ({nivel!r})")

    estado = meta.get("estado")
    if estado and estado not in ESTADOS_VALIDOS:
        errores.append(f"{archivo}: estado inválido ({estado!r})")

    fecha = str(meta.get("fecha_revision", ""))
    if fecha and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fecha):
        errores.append(f"{archivo}: fecha_revision debe tener formato YYYY-MM-DD")

    if tipo == "caso":
        for c in ("proyecto", "version", "commit"):
            if not meta.get(c):
                errores.append(f"{archivo}: ficha tipo 'caso' requiere '{c}'")
        commit = str(meta.get("commit", ""))
        if commit and not verificar_commit_git(commit):
            errores.append(f"{archivo}: el commit {commit!r} no existe en este repositorio")

    if tipo == "conexion":
        for c in ("origen", "destino"):
            if not meta.get(c):
                errores.append(f"{archivo}: ficha tipo 'conexion' requiere '{c}'")

    for campo_lista in ("prerrequisitos", "fundamentos", "fuentes", "limites", "conexiones"):
        val = meta.get(campo_lista)
        if val is not None and not isinstance(val, list):
            errores.append(f"{archivo}: '{campo_lista}' debe ser una lista ('- ...')")

    # Conexiones legado: lista de slugs.
    for c in meta.get("conexiones") or []:
        if not isinstance(c, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", c):
            errores.append(f"{archivo}: conexión inválida ({c!r}); debe ser un slug")

    # Relaciones tipadas (modelo de grafo).
    rels = meta.get("relaciones")
    if rels is not None:
        if not isinstance(rels, list):
            errores.append(f"{archivo}: 'relaciones' debe ser una lista")
        else:
            for item in rels:
                if isinstance(item, dict):
                    rtipo = str(item.get("tipo", "")).strip()
                    destino = str(item.get("destino", "")).strip()
                elif isinstance(item, str):
                    partes = item.strip().split(":", 2)
                    if len(partes) >= 2:
                        rtipo, destino = partes[0].strip(), partes[1].strip()
                    else:
                        rtipo, destino = "relacionado_con", item.strip()
                else:
                    errores.append(f"{archivo}: relación inválida ({item!r}); usa 'tipo:destino'")
                    continue
                if not rtipo or not destino:
                    errores.append(f"{archivo}: relación incompleta ({item!r}); requiere 'tipo' y 'destino'")
                    continue
                if rtipo not in TIPOS_RELACION:
                    errores.append(f"{archivo}: tipo de relación inválido ({rtipo!r}); usa {sorted(TIPOS_RELACION)}")
                if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", destino):
                    errores.append(f"{archivo}: destino de relación inválido ({destino!r}); debe ser un slug")

    todo = f"{json.dumps(meta, ensure_ascii=False)}\n{cuerpo}"
    for patron, desc in PATRONES_SENSIBLES:
        if patron.search(todo):
            errores.append(f"{archivo}: contiene información sensible o local ({desc})")

    if "/datherx/" in cuerpo:
        errores.append(
            f"{archivo}: evita rutas absolutas '/datherx/' en enlaces internos; usa rutas relativas"
        )

    if len(cuerpo.strip()) < 80:
        errores.append(f"{archivo}: el contenido de la ficha está casi vacío")

    return errores


def formatear_inline(texto: str) -> str:
    tokens: list[str] = []

    def guardar(html_str: str) -> str:
        idx = len(tokens)
        tokens.append(html_str)
        return f"\x00TOK{idx}\x00"

    def repl_code(m: re.Match[str]) -> str:
        return guardar(f"<code>{html.escape(m.group(1))}</code>")

    texto = re.sub(r"`([^`]+)`", repl_code, texto)

    def repl_link(m: re.Match[str]) -> str:
        etiqueta = html.escape(m.group(1))
        url = m.group(2).strip()
        if url.lower().startswith("javascript:"):
            return etiqueta
        attrs = ' class="enlace"'
        if url.startswith("http://") or url.startswith("https://"):
            attrs += ' rel="noopener noreferrer"'
        return guardar(f'<a href="{html.escape(url, quote=True)}"{attrs}>{etiqueta}</a>')

    texto = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, texto)
    texto = html.escape(texto)
    texto = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", texto)
    texto = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", texto)

    for idx, tok in enumerate(tokens):
        texto = texto.replace(f"\x00TOK{idx}\x00", tok)
    return texto


def id_encabezado(texto: str, usados: dict[str, int]) -> str:
    base = unicodedata.normalize("NFD", texto)
    base = "".join(c for c in base if unicodedata.category(c) != "Mn")
    base = re.sub(r"[^a-zA-Z0-9]+", "-", base).strip("-").lower()
    if not base:
        base = "seccion"
    n = usados.get(base, 0)
    usados[base] = n + 1
    return base if n == 0 else f"{base}-{n + 1}"


def md_a_html(md: str) -> str:
    lineas = md.splitlines()
    out: list[str] = []
    ids_usados: dict[str, int] = {}
    i = 0
    n = len(lineas)

    while i < n:
        linea = lineas[i]
        stripped = linea.strip()

        if not stripped:
            i += 1
            continue

        # Bloque de código ```
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            i += 1
            codigo: list[str] = []
            while i < n and not lineas[i].strip().startswith("```"):
                codigo.append(lineas[i])
                i += 1
            i += 1
            cls = f' class="language-{html.escape(lang, quote=True)}"' if lang else ""
            cuerpo = html.escape("\n".join(codigo))
            out.append(f"<pre><code{cls}>{cuerpo}</code></pre>")
            continue

        # Separador ---
        if re.fullmatch(r"-{3,}", stripped):
            out.append("<hr>")
            i += 1
            continue

        # Encabezados ## / ### / ####
        m_h = re.match(r"^(#{2,4})\s+(.+)$", stripped)
        if m_h:
            nivel = len(m_h.group(1))
            texto_enc = m_h.group(2).strip()
            contenido = formatear_inline(texto_enc)
            ancla = id_encabezado(texto_enc, ids_usados)
            out.append(f'<h{nivel} id="{ancla}">{contenido}</h{nivel}>')
            i += 1
            continue

        # Cita >
        if stripped.startswith(">"):
            cita: list[str] = []
            while i < n and lineas[i].strip().startswith(">"):
                cita.append(re.sub(r"^>\s?", "", lineas[i].strip()))
                i += 1
            out.append(f"<blockquote><p>{formatear_inline(' '.join(cita))}</p></blockquote>")
            continue

        # Tabla Markdown
        if "|" in stripped and i + 1 < n and re.match(r"^\s*\|?[\s:|-]+\|[\s:|-]*$", lineas[i + 1]):
            def celdas(row: str) -> list[str]:
                r = row.strip()
                if r.startswith("|"):
                    r = r[1:]
                if r.endswith("|"):
                    r = r[:-1]
                return [c.strip() for c in r.split("|")]

            cab = celdas(lineas[i])
            i += 2
            filas: list[list[str]] = []
            while i < n and "|" in lineas[i] and lineas[i].strip():
                filas.append(celdas(lineas[i]))
                i += 1
            ths = "".join(f"<th>{formatear_inline(c)}</th>" for c in cab)
            trs = "".join(
                "<tr>" + "".join(f"<td>{formatear_inline(c)}</td>" for c in f) + "</tr>"
                for f in filas
            )
            out.append(f'<div class="tabla-env"><table><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table></div>')
            continue

        # Lista desordenada - / *
        if re.match(r"^[-*]\s+", stripped):
            items: list[str] = []
            while i < n and re.match(r"^\s*[-*]\s+", lineas[i]):
                item = re.sub(r"^\s*[-*]\s+", "", lineas[i]).strip()
                items.append(f"<li>{formatear_inline(item)}</li>")
                i += 1
            out.append("<ul>\n" + "\n".join(items) + "\n</ul>")
            continue

        # Lista ordenada 1.
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and re.match(r"^\s*\d+\.\s+", lineas[i]):
                item = re.sub(r"^\s*\d+\.\s+", "", lineas[i]).strip()
                items.append(f"<li>{formatear_inline(item)}</li>")
                i += 1
            out.append("<ol>\n" + "\n".join(items) + "\n</ol>")
            continue

        # Párrafo normal
        par: list[str] = []
        while i < n:
            s = lineas[i].strip()
            if (
                not s
                or s.startswith("```")
                or s.startswith("#")
                or s.startswith(">")
                or re.fullmatch(r"-{3,}", s)
                or re.match(r"^[-*]\s+", s)
                or re.match(r"^\d+\.\s+", s)
            ):
                break
            par.append(s)
            i += 1
        out.append(f"<p>{formatear_inline(' '.join(par))}</p>")

    return "\n".join(out)


def envolver_pagina(
    *,
    titulo: str,
    descripcion: str,
    canonical_rel: str,
    cuerpo_html: str,
    activo: str = "academy",
) -> str:
    canonical = f"{BASE_PUBLICA}/{canonical_rel}".rstrip("/") + ("/" if canonical_rel.endswith("/") else "")
    if canonical_rel == "academy/index.html":
        canonical = f"{BASE_PUBLICA}/academy/"
    titulo_attr = html.escape(titulo, quote=True)
    descripcion_attr = html.escape(descripcion, quote=True)
    canonical_attr = html.escape(canonical, quote=True)
    imagen_og = html.escape(f"{BASE_PUBLICA}/assets/og.png", quote=True)
    return f"""<!DOCTYPE html>
<html lang="es-MX">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titulo)}</title>
<meta name="description" content="{descripcion_attr}">
<meta name="theme-color" content="#0B0B0C">
<link rel="canonical" href="{canonical_attr}">
<meta name="robots" content="index, follow">
<meta property="og:type" content="website">
<meta property="og:site_name" content="DatherX">
<meta property="og:locale" content="es_MX">
<meta property="og:url" content="{canonical_attr}">
<meta property="og:title" content="{titulo_attr}">
<meta property="og:description" content="{descripcion_attr}">
<meta property="og:image" content="{imagen_og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{titulo_attr}">
<meta name="twitter:description" content="{descripcion_attr}">
<meta name="twitter:image" content="{imagen_og}">
<link rel="icon" href="../assets/isotipo.svg" type="image/svg+xml">
<link rel="icon" href="../assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="stylesheet" href="academy.css">
<noscript><style>
@media (max-width: 860px) {{
  .menu-btn {{ display: none !important; }}
  header.barra .env {{ height: auto; flex-wrap: wrap; padding-top: 10px; padding-bottom: 10px; }}
  .barra nav {{ display: flex !important; position: static; width: 100%; flex-direction: row; flex-wrap: wrap; gap: 6px 16px; padding: 6px 0 0; background: none; border: 0; }}
  .barra nav a {{ padding: 4px 0; width: auto; font-size: 14px; }}
}}
</style></noscript>
</head>
<body>
<a class="salto" href="#contenido">Ir al contenido</a>

<header class="barra">
  <div class="env">
    <a class="marca" href="../index.html"><img src="../assets/isotipo.svg" alt="DatherX">Dather<b>X</b> <span class="sub">Academy</span></a>
    <button class="menu-btn" type="button" aria-label="Abrir menú" aria-expanded="false" aria-controls="menu-principal">
      <span></span><span></span><span></span>
    </button>
    <nav id="menu-principal" aria-label="Principal">
      <a href="index.html"{' class="activo" aria-current="page"' if activo == 'academy' else ''}>Academy</a>
      <a href="index.html#disciplinas">Disciplinas</a>
      <a href="conexiones.html"{' class="activo" aria-current="page"' if activo == 'conexiones' else ''}>Conexiones</a>
      <a href="vision.html"{' class="activo" aria-current="page"' if activo == 'vision' else ''}>Visión (27)</a>
      <a href="../index.html#descarga">DatherX OS</a>
      <a class="etiqueta" href="../index.html">Sitio principal</a>
    </nav>
  </div>
</header>

<main id="contenido">
{cuerpo_html}
</main>

<footer>
  <div class="env">
    <div>
      <div class="firma"><img src="../assets/isotipo.svg" alt="">Dather<b>X</b> · Academy</div>
      <p style="margin:10px 0 0;color:var(--gris)">Aprender → Comprender → Construir → Descubrir → Aprender.</p>
    </div>
    <div>
      <h3>Explorar</h3>
      <ul>
        <li><a href="index.html">Portada de Academy</a></li>
        <li><a href="index.html#disciplinas">Fichas por disciplina</a></li>
        <li><a href="conexiones.html">Mapa de conexiones</a></li>
        <li><a href="vision.html">Documento fundacional</a></li>
        <li><a href="como-usar-academy.html">Cómo usar Academy</a></li>
        <li><a href="ruta-de-entrada.html">Ruta sugerida (opcional)</a></li>
        <li><a href="../index.html">DatherX OS</a></li>
      </ul>
    </div>
    <div>
      <h3>Código y dudas</h3>
      <ul>
        <li><a href="https://github.com/datherx/datherx" rel="noopener noreferrer">GitHub</a></li>
        <li><a href="https://github.com/datherx/datherx/issues" rel="noopener noreferrer">Issues / Reportes</a></li>
        <li><a href="https://github.com/datherx/datherx/blob/main/LICENSE" rel="noopener noreferrer">Licencia GPL-3.0+</a></li>
      </ul>
    </div>
    <div class="legal">
      <p>DatherX Academy funciona sin cookies, sin analítica, sin cuentas obligatorias y sin depender de inteligencia artificial. Tu futuro y tu recorrido pertenecen solo a ti.</p>
    </div>
  </div>
</footer>

<script src="academy.js" defer></script>
</body>
</html>
"""


def formatear_fuente(texto: str) -> str:
    # Convierte URLs sueltas al final en enlace legible.
    m = re.search(r"(https?://\S+)$", texto)
    if not m:
        return html.escape(texto)
    url = m.group(1)
    pref = html.escape(texto[: m.start()].rstrip(" —-"))
    return f'{pref} — <a class="enlace" href="{html.escape(url, quote=True)}" rel="noopener noreferrer">{html.escape(url)}</a>'



def render_conexiones(fichas: list[dict[str, Any]]) -> str:
    mapa = {str(f["meta"].get("slug")): f for f in fichas}
    # agrupar aristas por tipo
    por_tipo: dict[str, list[dict[str, str]]] = {}
    for f in fichas:
        m = f["meta"]
        origen_slug = str(m["slug"])
        for rel in normalizar_relaciones(m):
            tipo = rel["tipo"]
            destino = rel["destino"]
            por_tipo.setdefault(tipo, []).append({
                "origen": origen_slug,
                "destino": destino,
                "origen_titulo": str(m["titulo"]),
                "destino_titulo": str(mapa.get(destino, {}).get("meta", {}).get("titulo", destino)),
            })
    for tipo in por_tipo:
        por_tipo[tipo].sort(key=lambda a: (a["origen_titulo"], a["destino_titulo"]))

    # resumen
    total_aristas = sum(len(v) for v in por_tipo.values())
    total_nodos = len(fichas)
    fecha_max_con = max((str(f["meta"].get("fecha_revision", "")) for f in fichas), default="")
    tipos_orden = [t for t in TIPOS_RELACION.keys() if t in por_tipo]

    tarjetas_tipo = []
    toc_tipo = []
    for tipo in tipos_orden:
        items = por_tipo[tipo]
        lis = []
        for a in items:
            lis.append(
                f'<li><a class="enlace" href="{html.escape(a["origen"], quote=True)}.html">{html.escape(a["origen_titulo"])}</a>'
                f' <span class="rel-flecha" aria-hidden="true">&rarr;</span> '
                f'<a class="enlace" href="{html.escape(a["destino"], quote=True)}.html">{html.escape(a["destino_titulo"])}</a></li>'
            )
        ancla = f"tipo-{html.escape(tipo, quote=True)}"
        nombre_tipo = html.escape(TIPOS_RELACION.get(tipo, tipo))
        toc_tipo.append(f'<a class="badge" href="#{ancla}">{nombre_tipo} ({len(items)})</a>')
        tarjetas_tipo.append(
            f'<article class="tarjeta" id="{ancla}" data-tipo-rel="{html.escape(tipo, quote=True)}" style="padding:20px">'
            f'<div class="tarjeta-top"><span class="badge oro">{nombre_tipo}</span>'
            f'<span class="badge">{len(items)}</span></div>'
            f'<ul class="lista-relaciones" style="margin-top:12px">{"".join(lis)}</ul>'
            f'</article>'
        )

    # por disciplina
    por_disc: dict[str, list[dict[str, Any]]] = {}
    for f in fichas:
        d = str(f["meta"].get("disciplina", ""))
        por_disc.setdefault(d, []).append(f)
    bloques_disc = []
    for disc in sorted(por_disc.keys(), key=orden_disciplina):
        fs = sorted(por_disc[disc], key=lambda x: str(x["meta"]["titulo"]))
        lis = []
        for f in fs:
            m = f["meta"]
            rels = normalizar_relaciones(m)
            salientes = len(rels)
            entrantes = sum(1 for x in fichas for r in normalizar_relaciones(x["meta"]) if r["destino"] == m["slug"])
            lis.append(
                f'<li><a class="enlace" href="{html.escape(m["slug"], quote=True)}.html">{html.escape(str(m["titulo"]))}</a>'
                f'<span class="disc-sub">{salientes} sale · {entrantes} entra</span></li>'
            )
        bloques_disc.append(tarjeta_disciplina(disc, len(fs), lis))

    # cadenas de prerrequisitos (declaradas)
    prereqs = [(a["origen"], a["destino"], a["origen_titulo"], a["destino_titulo"]) for a in por_tipo.get("prerrequisito", [])]
    prereq_items = []
    for o, d, ot, dt in prereqs:
        prereq_items.append(
            f'<li><a class="enlace" href="{html.escape(d, quote=True)}.html">{html.escape(dt)}</a>'
            f' <span class="rel-flecha" aria-hidden="true">&rarr;</span> '
            f'<span class="muted">antes de</span> '
            f'<a class="enlace" href="{html.escape(o, quote=True)}.html">{html.escape(ot)}</a></li>'
        )
    prereq_bloque = ""
    if prereq_items:
        prereq_bloque = (
            '<h2 id="cadenas" style="margin:28px 0 12px">Cadenas de prerrequisitos (declaradas)</h2>'
            '<div class="tarjeta" style="padding:20px; margin-bottom:28px">'
            '<p class="muted" style="margin-top:0">Calculado a partir de relaciones de tipo <code>prerrequisito</code>. '
            'Significa: conviene leer la primera antes de la segunda. Es una guía, no un bloqueo.</p>'
            '<ul class="lista-relaciones">' + "".join(prereq_items) + '</ul></div>'
        )

    # línea temporal por fecha de revisión
    por_fecha = sorted(fichas, key=lambda f: (str(f["meta"].get("fecha_revision", "")), str(f["meta"].get("titulo", ""))), reverse=True)
    items_fecha = []
    for f in por_fecha:
        m = f["meta"]
        items_fecha.append(
            f'<li><span class="muted">{html.escape(str(m.get("fecha_revision", "")))}</span> - '
            f'<a class="enlace" href="{html.escape(str(m["slug"]), quote=True)}.html">{html.escape(str(m["titulo"]))}</a>'
            f' <span class="muted">({html.escape(str(m.get("estado", "")))}, {html.escape(str(m.get("disciplina", "")))})</span></li>'
        )
    temporal_bloque = (
        '<h2 id="linea-temporal" style="margin:28px 0 12px">Línea temporal (por fecha de revisión)</h2>'
        '<div class="tarjeta" style="padding:20px; margin-bottom:28px">'
        '<p class="muted" style="margin-top:0">Orden por <code>fecha_revision</code> declarada en cada ficha. '
        'No es un historial completo de cambios (eso vive en git); es una vista rápida de qué se revisó más recientemente.</p>'
        '<ul class="lista-relaciones">' + "".join(items_fecha) + '</ul></div>'
    )

    cuerpo = f"""
<section class="cabecera-seccion">
  <div class="env">
    <div class="rotulo">Grafo de conocimiento</div>
    <h1>Conexiones entre fichas</h1>
    <p>Vista generada a partir de las relaciones declaradas en cada ficha (<code>grafo.json</code> / <code>catalogo.json</code>).
    No es un ranking ni una ruta obligatoria: muestra qué fichas se enlazan y con qué tipo de relación.
    Funciona sin JavaScript.</p>
    <nav class="subnav" aria-label="Secciones de conexiones">
      <a href="#por-tipo">Por tipo de relación</a>
      <a href="#por-disciplina">Por disciplina</a>
      {'<a href="#cadenas">Prerrequisitos</a>' if prereq_items else ''}
      <a href="#linea-temporal">Línea temporal</a>
    </nav>
  </div>
</section>

<section>
  <div class="env">
    <div class="cuadricula" style="margin-bottom:22px">
      <div class="tarjeta">
        <div class="rotulo">Nodos (fichas)</div>
        <p class="stat-num">{total_nodos}</p>
      </div>
      <div class="tarjeta">
        <div class="rotulo">Relaciones</div>
        <p class="stat-num">{total_aristas}</p>
      </div>
      <div class="tarjeta">
        <div class="rotulo">Tipos usados</div>
        <p class="stat-num">{len(tipos_orden)}</p>
      </div>
      <div class="tarjeta">
        <div class="rotulo">Última revisión</div>
        <p class="stat-num fecha">{html.escape(fecha_max_con)}</p>
      </div>
    </div>

    <div class="nota" style="margin-bottom:22px">
      <strong>Cómo leerlo.</strong> Cada relación tiene tipo (prerrequisito, fundamenta, analogía, evidencia, etc.).
      Una flecha <span class="rel-flecha" aria-hidden="true">&rarr;</span> significa "la ficha de origen declara esta relación hacia la ficha destino".
      Los tipos se validan con <code>python3 tools/genera-academy.py --check</code>.
    </div>

    {prereq_bloque}

    <h2 id="por-tipo" style="margin:0 0 12px">Por tipo de relación</h2>
    <div id="filtro-tipo-rel-wrap" class="controles controles-filtro oculto">
      <label for="filtro-tipo-rel">Filtrar por tipo
        <select id="filtro-tipo-rel">
          <option value="">Todos los tipos</option>
          {''.join(f'<option value="{html.escape(t, quote=True)}">{html.escape(TIPOS_RELACION.get(t,t))}</option>' for t in tipos_orden)}
        </select>
      </label>
      <label for="filtro-texto-rel" class="controles-busqueda">Buscar en las relaciones
        <input id="filtro-texto-rel" type="search" autocomplete="off" placeholder="Ej. pulso, evidencia, kernel...">
      </label>
      <span id="conteo-tipo-rel" class="contador" aria-live="polite"></span>
    </div>
    <div class="filtros" style="margin-bottom:16px">{''.join(toc_tipo)}</div>
    <div id="lista-tipos-rel" class="cuadricula-2" style="margin-bottom:28px">
      {''.join(tarjetas_tipo)}
    </div>
    <p id="sin-resultados-rel" class="estado-vacio oculto" role="status">No hay relaciones que coincidan con ese filtro.</p>

    <h2 id="por-disciplina" style="margin:28px 0 12px">Por disciplina</h2>
    <div class="rejilla-disciplinas">
      {''.join(bloques_disc)}
    </div>

    {temporal_bloque}

    <p class="muted" style="margin-top:20px">Datos fuente: <a class="enlace" href="grafo.json">grafo.json</a> &middot; <a class="enlace" href="catalogo.json">catalogo.json</a>. Se regeneran con el generador; no se editan a mano.</p>
  </div>
</section>
"""
    return envolver_pagina(
        titulo="Conexiones — DatherX Academy",
        descripcion="Mapa de relaciones entre fichas de DatherX Academy, generado desde el grafo de conocimiento.",
        canonical_rel="academy/conexiones.html",
        cuerpo_html=cuerpo,
        activo="conexiones",
    )

def render_ficha(ficha: dict[str, Any], mapa_slugs: dict[str, dict[str, Any]]) -> str:
    meta = ficha["meta"]
    slug = meta["slug"]
    tipo = meta["tipo"]
    estado = meta["estado"]
    nivel = meta["nivel"]

    extras_meta: list[str] = []
    if tipo == "caso":
        commit = html.escape(str(meta["commit"]))
        url_commit = f"https://github.com/datherx/datherx/commit/{commit}"
        extras_meta.append(
            f'<div class="meta-item"><span>Origen verificable</span><strong>{html.escape(str(meta["proyecto"]))} · {html.escape(str(meta["version"]))} (<a class="enlace" href="{url_commit}" rel="noopener noreferrer">{commit}</a>)</strong></div>'
        )
    if tipo == "conexion":
        extras_meta.append(
            f'<div class="meta-item"><span>Relación</span><strong>{html.escape(str(meta["origen"]))} ↔ {html.escape(str(meta["destino"]))}</strong></div>'
        )

    prereqs = "".join(f"<li>{html.escape(str(x))}</li>" for x in meta.get("prerrequisitos", []))
    fundamentos = "".join(f"<li>{html.escape(str(x))}</li>" for x in meta.get("fundamentos", []))
    fuentes = "".join(f"<li>{formatear_fuente(str(x))}</li>" for x in meta.get("fuentes", []))
    limites = "".join(f"<li>{html.escape(str(x))}</li>" for x in meta.get("limites", []))

    # Relaciones salientes (declaradas) y entrantes (otras fichas que enlazan aquí).
    rels = normalizar_relaciones(meta)
    entrantes: list[tuple[str, str, str]] = []
    for otro_slug, otra in mapa_slugs.items():
        if otro_slug == slug:
            continue
        for rel in normalizar_relaciones(otra["meta"]):
            if rel["destino"] == slug:
                etiqueta_ent = TIPOS_RELACION.get(rel["tipo"], rel["tipo"])
                entrantes.append((otro_slug, str(otra["meta"]["titulo"]), etiqueta_ent))
    entrantes.sort(key=lambda x: (x[1], x[2]))

    conexiones_html = ""
    if rels or entrantes:
        partes_c: list[str] = []
        if rels:
            items_c: list[str] = []
            for r in rels:
                destino = r["destino"]
                rtipo = r["tipo"]
                etiqueta = TIPOS_RELACION.get(rtipo, rtipo)
                pref = f'<span class="rel-tipo">{html.escape(etiqueta)}</span> '
                if destino in mapa_slugs:
                    t_dest = html.escape(str(mapa_slugs[destino]["meta"]["titulo"]))
                    items_c.append(f'<li>{pref}<a class="enlace" href="{html.escape(destino, quote=True)}.html">{t_dest}</a></li>')
                else:
                    items_c.append(f"<li>{pref}<code>{html.escape(destino)}</code></li>")
            if entrantes:
                partes_c.append('<p class="caja-sub">Esta ficha enlaza a</p>')
            partes_c.append(f'<ul class="lista-relaciones">{"".join(items_c)}</ul>')
        if entrantes:
            items_e = [
                f'<li><span class="rel-tipo">{html.escape(et)}</span> '
                f'<a class="enlace" href="{html.escape(otro_slug, quote=True)}.html">{html.escape(titulo)}</a></li>'
                for otro_slug, titulo, et in entrantes
            ]
            if rels:
                partes_c.append('<p class="caja-sub">Enlazan a esta ficha</p>')
            partes_c.append(f'<ul class="lista-relaciones">{"".join(items_e)}</ul>')
        conexiones_html = (
            '<div class="caja-lateral"><h3>Conexiones</h3>'
            + "".join(partes_c)
            + '<p class="caja-pie"><a class="enlace" href="conexiones.html">Ver el mapa de conexiones →</a></p></div>'
        )

    secciones_ficha = encabezados_h2(ficha["cuerpo"])
    indice_ficha = ""
    if len(secciones_ficha) >= 2:
        items_indice = "".join(
            f'<li><a href="#{html.escape(ancla, quote=True)}">{html.escape(titulo_sec)}</a></li>'
            for ancla, titulo_sec in secciones_ficha
        )
        indice_ficha = (
            '<nav class="indice-ficha" aria-label="Contenido de la ficha">'
            '<h2>En esta ficha</h2>'
            f'<ol>{items_indice}</ol>'
            '</nav>\n      '
        )

    palabras = len(re.findall(r"\w+", ficha["cuerpo"]))
    minutos = max(1, round(palabras / 200))
    disciplina_txt = str(meta["disciplina"])
    disciplina_esc = html.escape(disciplina_txt)
    disc_anchor = html.escape(slug_disciplina(disciplina_txt), quote=True)

    siguientes_items: list[str] = []
    for r in rels:
        destino = r["destino"]
        if destino in mapa_slugs:
            etiqueta = TIPOS_RELACION.get(r["tipo"], r["tipo"])
            titulo_d = html.escape(str(mapa_slugs[destino]["meta"]["titulo"]))
            siguientes_items.append(
                f'<li><span class="rel-tipo">{html.escape(etiqueta)}</span> '
                f'<a href="{html.escape(destino, quote=True)}.html">{titulo_d}</a></li>'
            )
    siguientes_html = (
        '<nav class="ficha-siguientes" aria-label="Seguir explorando">\n'
        '        <h2>Seguir explorando</h2>\n'
        + (f'        <ul>{"".join(siguientes_items)}</ul>\n' if siguientes_items else "")
        + '        <div class="subnav">\n'
        + f'          <a href="index.html#{disc_anchor}">Más fichas de {disciplina_esc}</a>\n'
        + '          <a href="conexiones.html">Mapa de conexiones</a>\n'
        + '          <a href="como-usar-academy.html">Cómo usar Academy</a>\n'
        + '          <button class="boton secundario chico oculto" type="button" data-imprimir>Imprimir o guardar PDF</button>\n'
        + '        </div>\n'
        + '      </nav>'
    )

    cuerpo_render = md_a_html(ficha["cuerpo"])
    cuerpo = f"""
<div class="cabecera-ficha">
  <div class="env">
    <div class="migas"><a href="index.html">Academy</a> / <a href="index.html#{disc_anchor}">{disciplina_esc}</a> / {html.escape(str(meta['tema']))}</div>
    <div class="insignias" style="margin-bottom:14px">
      <span class="badge oro">{html.escape(TIPOS_VALIDOS[tipo])}</span>
      <a class="badge" href="index.html#{disc_anchor}">{disciplina_esc}</a>
      <span class="badge">{html.escape(NIVELES_VALIDOS[nivel])}</span>
      <span class="badge estado-{html.escape(estado)}">{html.escape(ESTADOS_VALIDOS[estado])}</span>
    </div>
    <h1>{html.escape(str(meta['titulo']))}</h1>
    <p class="entrada">{html.escape(str(meta['resumen']))}</p>
    <div class="meta-grid">
      <div class="meta-item"><span>Tema</span><strong>{html.escape(str(meta['tema']))}</strong></div>
      <div class="meta-item"><span>Última revisión</span><strong>{html.escape(str(meta['fecha_revision']))}</strong></div>
      <div class="meta-item"><span>Estado del contenido</span><strong>{html.escape(ESTADOS_VALIDOS[estado])}</strong></div>
      <div class="meta-item"><span>Tiempo de lectura</span><strong>≈ {minutos} min</strong></div>
      {"".join(extras_meta)}
    </div>
  </div>
</div>

<div class="env">
  <div class="cuerpo-ficha">
    <article class="contenido">
      {indice_ficha}{cuerpo_render}
      {siguientes_html}
    </article>

    <aside class="lateral">
      <div class="caja-lateral alerta">
        <h3>Límites y alcance</h3>
        <ul>{limites}</ul>
      </div>

      <div class="caja-lateral">
        <h3>Prerrequisitos</h3>
        <ul>{prereqs}</ul>
      </div>

      <div class="caja-lateral">
        <h3>Fundamentos</h3>
        <ul>{fundamentos}</ul>
      </div>

      <div class="caja-lateral">
        <h3>Fuentes y evidencia</h3>
        <ul>{fuentes}</ul>
      </div>

      {conexiones_html}

      <div id="cuaderno-ficha" class="caja-lateral cuaderno-caja oculto" data-slug="{html.escape(slug, quote=True)}">
        <h3>Mi cuaderno local</h3>
        <p style="margin:0 0 8px;color:var(--gris);font-size:13px">Opcional. Se guarda únicamente en este navegador, sin cuentas ni servidores.</p>
        <label for="cuaderno-progreso" style="font-size:12.5px;color:var(--texto)">Mi estado de aprendizaje</label>
        <select id="cuaderno-progreso">
          <option value="">Sin marcar</option>
          <option value="consultado">1 · Información consultada</option>
          <option value="explicado">2 · Concepto comprendido</option>
          <option value="ejercitado">3 · Ejercicio realizado</option>
          <option value="verificado">4 · Resultado verificado</option>
        </select>
        <label for="cuaderno-nota" style="display:block;margin-top:10px;font-size:12.5px;color:var(--texto)">Mis preguntas o notas</label>
        <textarea id="cuaderno-nota" placeholder="¿Qué comprobaste, qué duda surgió o con qué lo relacionaste?"></textarea>
        <div id="cuaderno-estado" class="estado-guardado"></div>
      </div>
    </aside>
  </div>
</div>
"""
    return envolver_pagina(
        titulo=f"{meta['titulo']} — DatherX Academy",
        descripcion=str(meta["resumen"]),
        canonical_rel=f"academy/{slug}.html",
        cuerpo_html=cuerpo,
    )


def encabezados_h2(md: str) -> list[tuple[str, str]]:
    usados: dict[str, int] = {}
    salida: list[tuple[str, str]] = []
    en_codigo = False
    for linea in md.splitlines():
        s = linea.strip()
        if s.startswith("```"):
            en_codigo = not en_codigo
            continue
        if en_codigo:
            continue
        m = re.match(r"^(#{2,4})\s+(.+)$", s)
        if not m:
            continue
        texto = m.group(2).strip()
        ancla = id_encabezado(texto, usados)
        if len(m.group(1)) == 2:
            salida.append((ancla, texto))
    return salida


def render_vision() -> str:
    texto = VISION_PATH.read_text(encoding="utf-8")
    lineas = texto.splitlines()
    titulo = "DatherX Academy"
    if lineas and lineas[0].startswith("# "):
        titulo = lineas[0][2:].strip()
        resto = lineas[1:]
    else:
        resto = lineas

    inicio = next((i for i, l in enumerate(resto) if l.strip().startswith("## ")), len(resto))
    intro = [
        l.strip()
        for l in resto[:inicio]
        if l.strip() and not re.fullmatch(r"-{3,}", l.strip())
    ]
    subtitulo = intro[0] if intro else "Visión, filosofía, propósito y especificación fundacional"
    lema = intro[1] if len(intro) > 1 else ""

    md_cuerpo = "\n".join(resto[inicio:]).strip() + "\n"
    secciones = encabezados_h2(md_cuerpo)
    indice = "".join(
        f'<li><a href="#{html.escape(ancla, quote=True)}">{html.escape(re.sub(r"^\d+\.\s*", "", titulo_sec))}</a></li>'
        for ancla, titulo_sec in secciones
    )
    cuerpo_render = md_a_html(md_cuerpo)

    lema_html = (
        f'<p style="margin:0;color:var(--oro-claro);font-size:clamp(16px,2vw,19px)">{html.escape(lema)}</p>'
        if lema
        else ""
    )

    cuerpo = f"""
<div class="cabecera-ficha">
  <div class="env">
    <div class="migas"><a href="index.html">Academy</a> / Documento fundacional</div>
    <div class="kicker" style="font-size:11.5px;letter-spacing:.18em;text-transform:uppercase;color:var(--oro);margin-bottom:12px">Visión abierta · 27 secciones</div>
    <h1>{html.escape(titulo)}</h1>
    <p class="entrada">{html.escape(subtitulo)}.</p>
    {lema_html}
  </div>
</div>

<div class="env">
  <div class="cuerpo-ficha">
    <article class="contenido">
      <nav class="indice-vision" aria-label="Contenido del documento">
        <h2>En esta página</h2>
        <ol>{indice}</ol>
      </nav>
      {cuerpo_render}
      <p class="subnav" style="margin-top:36px"><a href="#contenido">Volver arriba</a></p>
    </article>

    <aside class="lateral">
      <div class="caja-lateral alerta">
        <h3>Estado del documento</h3>
        <ul>
          <li>Es una especificación fundacional: define propósito, límites y criterios.</li>
          <li>No es una promesa de funciones ya implementadas.</li>
          <li>Las capacidades se incorporan por fases, con evidencia y aprobación.</li>
        </ul>
        <p class="caja-pie"><button class="boton secundario chico oculto" type="button" data-imprimir>Imprimir o guardar PDF</button></p>
      </div>

      <div class="caja-lateral">
        <h3>Cómo leerlo</h3>
        <ul>
          <li>Propósito y filosofía: secciones 1 y 2.</li>
          <li>Rigor, límites y evidencia: secciones 13 a 18.</li>
          <li>Arquitectura y construcción: secciones 19 a 24.</li>
          <li>Criterio de éxito: sección 25.</li>
        </ul>
      </div>

      <div class="caja-lateral">
        <h3>Volver a la práctica</h3>
        <ul>
          <li><a class="enlace" href="index.html#disciplinas">Explorar fichas por disciplina</a></li>
          <li><a class="enlace" href="index.html#ciclo">Ver el ciclo Academy ↔ DatherX</a></li>
          <li><a class="enlace" href="como-usar-academy.html">Cómo usar Academy sin perderte</a></li>
          <li><a class="enlace" href="../index.html">Sitio principal de DatherX</a></li>
        </ul>
      </div>
    </aside>
  </div>
</div>
"""
    return envolver_pagina(
        titulo=f"{titulo} — Visión y especificación fundacional",
        descripcion="Visión, filosofía, propósito y especificación fundacional de DatherX Academy: autonomía, evidencia, límites y construcción progresiva.",
        canonical_rel="academy/vision.html",
        cuerpo_html=cuerpo,
        activo="vision",
    )


def render_portada(fichas: list[dict[str, Any]]) -> str:
    disciplinas = sorted({str(f["meta"]["disciplina"]) for f in fichas}, key=orden_disciplina)
    guia = next((f["meta"]["slug"] for f in fichas if f["meta"]["slug"] == "como-usar-academy"), None)
    ruta = next((f["meta"]["slug"] for f in fichas if f["meta"]["slug"] == "ruta-de-entrada"), None)
    enlaces_inicio: list[str] = []
    if ruta:
        enlaces_inicio.append(
            f'<a class="enlace" href="{html.escape(ruta, quote=True)}.html">Ruta sugerida (opcional, 6 fichas) →</a>'
        )
    if guia:
        enlaces_inicio.append(
            f'<a class="enlace" href="{html.escape(guia, quote=True)}.html">Cómo usar Academy sin perderte →</a>'
        )
    enlace_guia = (
        f'    <p style="margin:18px 0 0;color:var(--gris);font-size:14.5px">\n'
        f'      ¿Primera vez aquí? {" · ".join(enlaces_inicio)}\n'
        f"    </p>\n"
        if enlaces_inicio
        else ""
    )
    # conteos de transparencia
    por_estado = {}
    por_tipo = {}
    for f in fichas:
        e = str(f["meta"]["estado"])
        t = str(f["meta"]["tipo"])
        por_estado[e] = por_estado.get(e, 0) + 1
        por_tipo[t] = por_tipo.get(t, 0) + 1
    chips_estado = " ".join(
        f'<span class="badge estado-{html.escape(k)}">{html.escape(ESTADOS_VALIDOS[k])}: {v}</span>'
        for k, v in sorted(por_estado.items())
    )
    chips_tipo = " ".join(
        f'<span class="badge">{html.escape(TIPOS_VALIDOS[k])}: {v}</span>'
        for k, v in sorted(por_tipo.items())
    )

    # rutas sugeridas (opcionales) desde prerequisitos
    mapa = {str(f["meta"]["slug"]): f for f in fichas}
    prereqs = []
    for f in fichas:
        for rel in normalizar_relaciones(f["meta"]):
            if rel["tipo"] == "prerrequisito":
                o = str(f["meta"]["slug"]); d = rel["destino"]
                prereqs.append((d, o))  # destino antes de origen
    # construir cadenas simples desde nodos que son destino pero no origen como prereq
    destinos = {d for d, _ in prereqs}
    origenes = {o for _, o in prereqs}
    inicios = sorted(d for d in destinos if d not in origenes)
    rutas_html = []
    vistos = set()
    for ini in inicios:
        cadena = [ini]
        actual = ini
        guard = 0
        while guard < 10:
            sig = [o for d, o in prereqs if d == actual and o not in cadena]
            if not sig:
                break
            actual = sorted(sig)[0]
            cadena.append(actual)
            guard += 1
        if len(cadena) >= 2:
            key = tuple(cadena)
            if key in vistos:
                continue
            vistos.add(key)
            eslabones = []
            for i, slug in enumerate(cadena):
                titulo = html.escape(str(mapa.get(slug, {}).get("meta", {}).get("titulo", slug)))
                eslabones.append(f'<a class="enlace" href="{html.escape(slug, quote=True)}.html">{titulo}</a>')
            rutas_html.append("<li>" + ' <span class=\"rel-flecha\" aria-hidden=\"true\">&rarr;</span> '.join(eslabones) + "</li>")
    bloque_rutas = ""
    if rutas_html:
        bloque_rutas = f"""
    <div class="nota" style="margin-top:18px">
      <strong>Rutas sugeridas (opcionales).</strong> Calculadas desde relaciones <code>prerrequisito</code> del grafo.
      No son obligatorias: puedes entrar por cualquier ficha.
      <ul class="lista-relaciones" style="margin-top:10px">{''.join(rutas_html)}</ul>
    </div>"""

    total_relaciones = sum(len(normalizar_relaciones(f["meta"])) for f in fichas)
    total_fuentes = sum(len(f["meta"].get("fuentes", [])) for f in fichas)
    fecha_max = max((str(f["meta"].get("fecha_revision", "")) for f in fichas), default="")
    stats_html = f"""
    <div class="cuadricula" style="margin-top:26px">
      <div class="tarjeta">
        <div class="rotulo">Fichas</div>
        <p class="stat-num">{len(fichas)}</p>
        <p class="muted" style="margin:0">en {len(disciplinas)} disciplinas</p>
      </div>
      <div class="tarjeta">
        <div class="rotulo">Relaciones declaradas</div>
        <p class="stat-num">{total_relaciones}</p>
        <p class="muted" style="margin:0"><a class="enlace" href="conexiones.html">Ver mapa de conexiones</a></p>
      </div>
      <div class="tarjeta">
        <div class="rotulo">Fuentes y evidencia</div>
        <p class="stat-num">{total_fuentes}</p>
        <p class="muted" style="margin:0">listadas en las fichas</p>
      </div>
      <div class="tarjeta">
        <div class="rotulo">Última revisión</div>
        <p class="stat-num fecha">{html.escape(fecha_max)}</p>
        <p class="muted" style="margin:0">declarada por cada ficha</p>
      </div>
    </div>"""

    bloques_disc: list[str] = []
    for d in disciplinas:
        de_esa = sorted(
            (f for f in fichas if f["meta"]["disciplina"] == d),
            key=lambda x: str(x["meta"]["titulo"]),
        )
        enlaces = [
            (
                f'<li data-slug="{html.escape(f["meta"]["slug"], quote=True)}">'
                f'<a href="{html.escape(f["meta"]["slug"], quote=True)}.html">{html.escape(str(f["meta"]["titulo"]))}</a>'
                f'<span class="disc-sub">{html.escape(TIPOS_VALIDOS[f["meta"]["tipo"]])}</span>'
                f'<span class="marca-local"></span></li>'
            )
            for f in de_esa
        ]
        bloques_disc.append(tarjeta_disciplina(d, len(de_esa), enlaces))

    cuerpo = f"""
<div class="hero">
  <div class="env">
    <div class="kicker">DatherX Academy · conocimiento abierto y verificable</div>
    <h1>Aprender para comprender. Construir para descubrir. <em>Descubrir para volver a aprender.</em></h1>
    <p class="ciclo-lema">Aprender <span>→</span> Comprender <span>→</span> Construir <span>→</span> Descubrir <span>→</span> <em>Aprender</em></p>
    <p class="entrada">
      Fichas verificables, casos reales de DatherX y conexiones entre disciplinas.
      <strong>No es un curso</strong> y no hay ruta obligatoria: entra por cualquier ficha, mira sus fuentes y sus límites.
      Sin cuentas, sin rastreo y sin depender de inteligencia artificial.
    </p>
    <div class="acciones">
      <a class="boton" href="#disciplinas">Explorar por disciplina</a>
      <a class="boton secundario" href="conexiones.html">Ver mapa de conexiones</a>
      <a class="boton secundario" href="vision.html">Leer la visión (27 secciones)</a>
    </div>
{enlace_guia}
    <div class="insignias" style="margin-top:18px">
      <span class="badge oro">{len(fichas)} fichas</span>
      {chips_estado}
      <span class="badge">Sin backend · sin cuentas · HTML estático</span>
    </div>
  </div>
</div>

<section id="disciplinas">
  <div class="env">
    <p class="titulo">Disciplinas</p>
    <h2>Elige por dónde entrar.</h2>
    <p class="parrafo">{len(fichas)} fichas en {len(disciplinas)} disciplinas. Cada tarjeta reúne las fichas de un área; no necesitas saber programación ni conocer DatherX para empezar por cualquiera. Todas declaran su tipo, fuentes y límites.</p>

    <div id="controles-disciplinas" class="controles oculto">
      <label class="controles-busqueda">
        Buscar ficha, tema o disciplina
        <input id="filtro-disciplinas" type="search" autocomplete="off" placeholder="Ej. pulso, idioma, densidad, evidencia...">
      </label>
      <div id="contador-fichas" class="contador" aria-live="polite">{len(fichas)} fichas en {len(disciplinas)} disciplinas</div>
      <span class="controles-ayuda">Atajo: pulsa <kbd>/</kbd> para enfocar la búsqueda.</span>
    </div>

    <p id="sin-resultados" class="estado-vacio oculto" role="status">No hay fichas que coincidan con tu búsqueda. Prueba con otra palabra o borra el filtro.</p>

    <div class="rejilla-disciplinas">
{chr(10).join(bloques_disc)}
    </div>
    {stats_html}
    {bloque_rutas}

    <div id="cuaderno-resumen" class="bloque oculto" style="margin-top:26px">
      <div class="rotulo">Tu cuaderno local</div>
      <p id="cuaderno-conteo" style="margin:0 0 14px"></p>
      <div class="acciones">
        <button id="btn-exportar" class="boton secundario chico" type="button">Exportar progreso (JSON)</button>
        <button id="btn-importar" class="boton secundario chico" type="button">Importar respaldo</button>
        <input id="input-importar" type="file" accept="application/json,.json" class="oculto">
      </div>
    </div>
  </div>
</section>

<section id="ciclo">
  <div class="env">
    <p class="titulo">El ciclo</p>
    <h2>El ciclo no termina en descubrir: vuelve a aprender.</h2>
    <p class="parrafo">
      Cada vuelta deja algo que la siguiente puede usar: una pregunta mejor,
      un error documentado, una medición que no alcanzó. Lo que se aprende se
      comprende, se construye y se descubre; lo descubierto se convierte en el
      punto de partida de otra vuelta.
    </p>
    <div class="ciclo">
      <div class="paso-ciclo">
        <span class="num">01 · Aprender</span>
        <h3>Entrar por una pregunta</h3>
        <p>Un interés, una duda o un problema real. Sin orden obligatorio.</p>
      </div>
      <div class="paso-ciclo">
        <span class="num">02 · Comprender</span>
        <h3>Entender con límites</h3>
        <p>Por qué funciona, con qué fuentes y dónde deja de aplicar.</p>
      </div>
      <div class="paso-ciclo">
        <span class="num">03 · Construir</span>
        <h3>Aplicarlo en algo real</h3>
        <p>Un proyecto, una práctica, una decisión con evidencia.</p>
      </div>
      <div class="paso-ciclo">
        <span class="num">04 · Descubrir</span>
        <h3>Encontrar lo imprevisto</h3>
        <p>Errores, límites y preguntas que no estaban en el plan.</p>
      </div>
      <div class="paso-ciclo">
        <span class="num">05 · Aprender</span>
        <h3>Volver con más</h3>
        <p>Lo descubierto regresa como material para la siguiente vuelta.</p>
      </div>
    </div>
  </div>
</section>

<section id="principios">
  <div class="env">
    <p class="titulo">Principios</p>
    <h2>Tu futuro y tu recorrido son tuyos.</h2>
    <div class="dos">
      <div class="bloque oro">
        <div class="rotulo">Autonomía</div>
        <h3>No tienes que construir DatherX ni seguir un único camino.</h3>
        <ul>
          <li>Puedes empezar por biología, física, música, metodología o sistemas.</li>
          <li>Las conexiones entre disciplinas muestran tanto semejanzas como <strong>dónde dejan de aplicar</strong>.</li>
          <li>Cada ficha indica su estado real: <em>Verificado</em>, <em>Experiencia</em>, <em>Simulación</em> o <em>Propuesta</em>.</li>
        </ul>
        <p style="margin:14px 0 0"><a class="enlace" href="vision.html">Leer la visión completa →</a></p>
      </div>
      <div class="bloque">
        <div class="rotulo">Independencia y transparencia</div>
        <h3>Útil sin IA, sin cuentas y sin rastreo.</h3>
        <ul>
          <li>Todo el contenido se lee directo en HTML estático, sin JavaScript obligatorio.</li>
          <li>Las prácticas están aisladas de los sistemas reales de producción.</li>
          <li>Tu cuaderno personal (si activas JS) se guarda solo en tu dispositivo y puedes exportarlo en JSON.</li>
          <li>El mapa del conocimiento es público: <a class="enlace" href="conexiones.html">conexiones</a> · <a class="enlace" href="grafo.json">grafo.json</a> · <a class="enlace" href="catalogo.json">catalogo.json</a>.</li>
        </ul>
      </div>
    </div>
  </div>
</section>
"""
    return envolver_pagina(
        titulo="DatherX Academy — Aprender, comprender y construir",
        descripcion="Entorno abierto de aprendizaje, casos de estudio verificables de DatherX y conexiones interdisciplinarias con límites explícitos.",
        canonical_rel="academy/index.html",
        cuerpo_html=cuerpo,
    )


def actualizar_sitemap(slugs: list[str], fecha_def: str) -> str:
    urls_existentes: list[tuple[str, str, str, str]] = []
    if SITEMAP_PATH.exists():
        raw = SITEMAP_PATH.read_text(encoding="utf-8")
        for m in re.finditer(
            r"<url>\s*<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>\s*<changefreq>([^<]+)</changefreq>\s*<priority>([^<]+)</priority>\s*</url>",
            raw,
            re.DOTALL,
        ):
            loc, lastmod, freq, prio = (g.strip() for g in m.groups())
            if "/academy/" not in loc:
                urls_existentes.append((loc, lastmod, freq, prio))

    if not urls_existentes:
        urls_existentes.append((f"{BASE_PUBLICA}/", fecha_def, "weekly", "1.0"))

    urls_existentes.append((f"{BASE_PUBLICA}/academy/", fecha_def, "weekly", "0.9"))
    urls_existentes.append((f"{BASE_PUBLICA}/academy/vision.html", fecha_def, "monthly", "0.8"))
    urls_existentes.append((f"{BASE_PUBLICA}/academy/conexiones.html", fecha_def, "weekly", "0.7"))
    for slug, fecha in slugs:
        urls_existentes.append((f"{BASE_PUBLICA}/academy/{slug}.html", fecha, "monthly", "0.7"))

    bloques = [
        f"""  <url>
    <loc>{html.escape(loc)}</loc>
    <lastmod>{html.escape(lastmod)}</lastmod>
    <changefreq>{html.escape(freq)}</changefreq>
    <priority>{html.escape(prio)}</priority>
  </url>"""
        for loc, lastmod, freq, prio in urls_existentes
    ]
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(bloques) + "\n</urlset>\n"


def cargar_fichas() -> tuple[list[dict[str, Any]], list[str]]:
    if not FICHAS_DIR.exists():
        return [], [f"No existe la carpeta {FICHAS_DIR}"]

    archivos = sorted(FICHAS_DIR.rglob("*.md"))
    if not archivos:
        return [], [f"No hay archivos .md en {FICHAS_DIR}"]

    fichas: list[dict[str, Any]] = []
    errores: list[str] = []
    slugs_vistos: dict[str, Path] = {}

    for archivo in archivos:
        try:
            meta, cuerpo = parse_frontmatter(archivo.read_text(encoding="utf-8"), archivo)
        except ValueError as e:
            errores.append(str(e))
            continue

        errs = validar_ficha(meta, cuerpo, archivo)
        errores.extend(errs)

        slug = str(meta.get("slug", ""))
        if slug:
            if slug in slugs_vistos:
                errores.append(f"{archivo}: slug duplicado '{slug}' (ya usado en {slugs_vistos[slug]})")
            slugs_vistos[slug] = archivo

        fichas.append({"meta": meta, "cuerpo": cuerpo, "archivo": archivo})

    orden_tipo = {"fundamento": 0, "caso": 1, "disciplina": 2, "conexion": 3, "practica": 4}
    fichas.sort(key=lambda f: (orden_tipo.get(str(f["meta"].get("tipo")), 99), str(f["meta"].get("slug"))))

    mapa = {str(f["meta"].get("slug")): f for f in fichas if f["meta"].get("slug")}

    # Validar enlaces internos entre fichas (relaciones/conexiones y links .html en markdown).
    for f in fichas:
        m = f["meta"]
        for rel in normalizar_relaciones(m):
            destino = rel["destino"]
            if destino not in mapa:
                errores.append(f"{f['archivo']}: la relación '{rel['tipo']}' apunta a '{destino}', que no existe")
        for enlace in re.findall(r"\]\(([^)]+\.html)\)", f["cuerpo"]):
            enlace = enlace.split("#")[0]
            if enlace.startswith("http://") or enlace.startswith("https://"):
                continue
            if "/" in enlace:
                base = Path(enlace).name
            else:
                base = enlace
            if base in {"index.html", "vision.html", "conexiones.html"}:
                continue
            if base.replace(".html", "") not in mapa:
                errores.append(f"{f['archivo']}: enlace interno roto a '{enlace}'")
    return fichas, errores


def main() -> int:
    ap = argparse.ArgumentParser(description="Genera y valida DatherX Academy.")
    ap.add_argument("--check", action="store_true", help="Solo valida sin escribir archivos")
    args = ap.parse_args()

    fichas, errores = cargar_fichas()
    mapa = {str(f["meta"].get("slug")): f for f in fichas if f["meta"].get("slug")}

    if not VISION_PATH.exists():
        errores.append(f"No existe el documento fundacional {VISION_PATH}")
    else:
        vision_raw = VISION_PATH.read_text(encoding="utf-8")
        for patron, desc in PATRONES_SENSIBLES:
            if patron.search(vision_raw):
                errores.append(f"{VISION_PATH}: contiene información sensible o local ({desc})")
        if len(vision_raw.strip()) < 500:
            errores.append(f"{VISION_PATH}: el documento fundacional está casi vacío")

    if errores:
        for e in errores:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    mapa_slugs = {f["meta"]["slug"]: f for f in fichas}
    esperados: dict[Path, str] = {}
    esperados[SALIDA_DIR / "index.html"] = render_portada(fichas)
    esperados[SALIDA_DIR / "vision.html"] = render_vision()
    esperados[SALIDA_DIR / "conexiones.html"] = render_conexiones(fichas)
    for f in fichas:
        slug = f["meta"]["slug"]
        esperados[SALIDA_DIR / f"{slug}.html"] = render_ficha(f, mapa_slugs)

    catalogo = [
        {
            "id": f["meta"].get("id", f["meta"]["slug"]),
            "slug": f["meta"]["slug"],
            "titulo": f["meta"]["titulo"],
            "tipo": f["meta"]["tipo"],
            "disciplina": f["meta"]["disciplina"],
            "tema": f["meta"]["tema"],
            "nivel": f["meta"]["nivel"],
            "estado": f["meta"]["estado"],
            "fecha_revision": f["meta"]["fecha_revision"],
            "resumen": f["meta"]["resumen"],
            "ruta": f"academy/{f['meta']['slug']}.html",
            "relaciones": normalizar_relaciones(f["meta"]),
        }
        for f in fichas
    ]
    esperados[SALIDA_DIR / "catalogo.json"] = json.dumps(catalogo, ensure_ascii=False, indent=2) + "\n"

    # Grafo de conocimiento (mismo modelo, derivado de las fichas).
    nodos = []
    aristas = []
    for f in fichas:
        m = f["meta"]
        nodos.append({
            "id": m.get("id", m["slug"]),
            "slug": m["slug"],
            "titulo": m["titulo"],
            "tipo": m["tipo"],
            "disciplina": m["disciplina"],
            "tema": m["tema"],
            "nivel": m["nivel"],
            "estado": m["estado"],
            "fecha_revision": m["fecha_revision"],
            "ruta": f"academy/{m['slug']}.html",
        })
        origen = m.get("id", m["slug"])
        for rel in normalizar_relaciones(m):
            destino_slug = rel["destino"]
            destino_meta = mapa.get(destino_slug, {}).get("meta", {})
            aristas.append({
                "origen": origen,
                "destino": destino_meta.get("id", destino_slug),
                "tipo": rel["tipo"],
                "origen_slug": m["slug"],
                "destino_slug": destino_slug,
            })
    grafo = {
        "version": 1,
        "generado_desde": "academy/fichas/**/*.md",
        "tipos_relacion": TIPOS_RELACION,
        "nodos": nodos,
        "aristas": aristas,
    }
    esperados[SALIDA_DIR / "grafo.json"] = json.dumps(grafo, ensure_ascii=False, indent=2) + "\n"
    fechas = sorted(str(f["meta"]["fecha_revision"]) for f in fichas)
    fecha_max = fechas[-1] if fechas else "2026-12-13"
    slugs_sitemap = [(f["meta"]["slug"], str(f["meta"]["fecha_revision"])) for f in fichas]
    esperados[SITEMAP_PATH] = actualizar_sitemap(slugs_sitemap, fecha_max)

    if args.check:
        desactualizados: list[Path] = []
        for ruta, contenido in esperados.items():
            if not ruta.exists() or ruta.read_text(encoding="utf-8") != contenido:
                desactualizados.append(ruta)
        # Verificar que no haya archivos HTML huérfanos en web/academy/
        if SALIDA_DIR.exists():
            for existente in SALIDA_DIR.glob("*.html"):
                if existente not in esperados:
                    desactualizados.append(existente)
        if desactualizados:
            for d in desactualizados:
                print(f"DESACTUALIZADO: {d.relative_to(RAIZ)}", file=sys.stderr)
            print("Ejecuta tools/genera-academy.py para regenerar.", file=sys.stderr)
            return 1
        print(f"OK: {len(fichas)} fichas validadas y sincronizadas.")
        return 0

    SALIDA_DIR.mkdir(parents=True, exist_ok=True)
    # Limpiar HTML huérfanos si se renombró alguna ficha
    for existente in SALIDA_DIR.glob("*.html"):
        if existente not in esperados:
            existente.unlink()

    for ruta, contenido in esperados.items():
        ruta.write_text(contenido, encoding="utf-8")

    print(f"Generado: {len(fichas)} fichas en {SALIDA_DIR.relative_to(RAIZ)}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
