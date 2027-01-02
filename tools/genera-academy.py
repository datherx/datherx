#!/usr/bin/env python3
"""DatherX Academia — generador y validador estático (solo librería estándar).

Uso:
    tools/genera-academy.py          Genera web/academia/*.html, JSON, web/academy/ de redirección y sitemap.xml
    tools/genera-academy.py --check  Valida fichas, seguridad, commits y enlaces sin escribir

Lee archivos Markdown de academy/fichas/**/*.md y genera páginas HTML estáticas
listas para GitHub Pages y para funcionar sin JavaScript, sin backend y sin IA obligatoria.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import subprocess
import sys
import unicodedata
from datetime import date
from pathlib import Path
from typing import Any

RAIZ = Path(__file__).resolve().parent.parent
FICHAS_DIR = RAIZ / "academy" / "fichas"
VISION_PATH = RAIZ / "academy" / "vision.md"
SALIDA_DIR = RAIZ / "web" / "academia"
REDIRECCION_DIR = RAIZ / "web" / "academy"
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
    "Metodología de la investigación": {
        "orden": 1,
        "descripcion": "Investigar, comprobar y aprender: cómo usar Academia, verificar fuentes, distinguir evidencia de suposición, diseñar métodos cuantitativos y cualitativos y cuidar la ética de los datos.",
        "icono": _svg(
            '<circle cx="11" cy="11" r="6"/><path d="m20 20-4.2-4.2"/>'
            '<path d="m8.5 11 2 2 3.5-4"/>'
        ),
    },
    "Matemáticas": {
        "orden": 2,
        "descripcion": "Razones, proporciones, funciones, geometría, probabilidad, estadística, álgebra lineal y matemática discreta para comparar, modelar y demostrar con datos.",
        "icono": _svg('<path d="M3 20h18L3 4v16Z"/><path d="M7 16h3v3"/>'),
    },
    "Física": {
        "orden": 3,
        "descripcion": "Ondas, sonido, movimiento, fuerzas, energía, electricidad, calor, luz y circuitos explicados con medidas y experimentos.",
        "icono": _svg(
            '<path d="M4 10v4M8 7v10M12 4v16M16 8v8M20 10v4"/>'
        ),
    },
    "Química": {
        "orden": 4,
        "descripcion": "Átomos, enlaces, reacciones, estequiometría, disoluciones, ácidos, bases, orgánica y polímeros que se pueden observar y medir.",
        "icono": _svg(
            '<path d="M9 3h6"/><path d="M10 3v6l-5 8a2 2 0 0 0 1.7 3h10.6a2 2 0 0 0 1.7-3l-5-8V3"/>'
            '<path d="M7.5 15h9"/>'
        ),
    },
    "Biología": {
        "orden": 5,
        "descripcion": "Célula, herencia, evolución, ecología y diversidad: fenómenos de la vida que se pueden comprobar y explicar.",
        "icono": _svg(
            '<path d="M12 21v-8"/><path d="M12 13c0-3.3-2.7-6-6-6 0 3.3 2.7 6 6 6Z"/>'
            '<path d="M12 11c0-2.8 2.2-5 5-5 0 2.8-2.2 5-5 5Z"/>'
        ),
    },
    "Ciencias de la Salud": {
        "orden": 6,
        "descripcion": "Circulación, nutrición, inmunidad, salud pública, prevención y hábitos; no sustituye la atención profesional.",
        "icono": _svg(
            '<path d="M20.8 5.6a5 5 0 0 0-7.1 0L12 7.3l-1.7-1.7a5 5 0 1 0-7.1 7.1L12 21l8.8-8.3a5 5 0 0 0 0-7.1Z"/>'
        ),
    },
    "Música": {
        "orden": 7,
        "descripcion": "Pulso, compás, escalas, intervalos, acordes, armonía, formas y texturas con prácticas de escucha y composición.",
        "icono": _svg(
            '<path d="M9 18V5l10-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="16" cy="16" r="3"/>'
        ),
    },
    "Informática": {
        "orden": 8,
        "descripcion": "Programación, algoritmos, sistemas, redes, datos, seguridad, ingeniería de software, IA, interacción, ética e historia: piloto alineado con CS2023 y aún en construcción.",
        "icono": _svg(
            '<rect x="7" y="7" width="10" height="10" rx="2"/>'
            '<path d="M10 3v2M14 3v2M10 19v2M14 19v2M3 10h2M3 14h2M19 10h2M19 14h2"/>'
            '<rect x="10" y="10" width="4" height="4" rx="1"/>'
        ),
    },
    "Historia": {
        "orden": 9,
        "descripcion": "Fuentes primarias y método histórico; América prehispánica, historia mundial moderna y contemporánea, y México en los siglos XIX y XX.",
        "icono": _svg(
            '<path d="M12 6c-2-1.5-4.5-2-7-1v13c2.5-1 5-.5 7 1 2-1.5 4.5-2 7-1V5c-2.5-1-5-.5-7 1Z"/>'
            '<path d="M12 6v13"/>'
        ),
    },
    "Filosofía": {
        "orden": 10,
        "descripcion": "Argumentos, lógica formal, epistemología, ética, filosofía política y teorías de la justicia para evaluar razones y justificar decisiones.",
        "icono": _svg(
            '<path d="M12 3v18"/><path d="M6 21h12"/><path d="M4 7h16"/>'
            '<path d="M4 7l-2.5 5a2.5 2.5 0 0 0 5 0L4 7Z"/>'
            '<path d="M20 7l-2.5 5a2.5 2.5 0 0 0 5 0L20 7Z"/>'
        ),
    },
    "Arquitectura": {
        "orden": 11,
        "descripcion": "Espacio, escala, estructura y sostenibilidad; historia, patrimonio, urbanismo y representación del entorno construido, del objeto a la ciudad.",
        "icono": _svg(
            '<path d="M3 21h18"/><path d="M5 21V9l7-5 7 5v12"/>'
            '<path d="M9 21v-6a3 3 0 0 1 6 0v6"/>'
        ),
    },
    "Economía": {
        "orden": 12,
        "descripcion": "Escasez, costo de oportunidad, oferta, demanda, dinero, inflación, crecimiento, comercio internacional e indicadores económicos.",
        "icono": _svg(
            '<path d="M4 4v16h16"/>'
            '<path d="m7 15 4-4 3 3 5-7"/>'
            '<path d="M15 7h4v4"/>'
        ),
    },
    "Astronomía": {
        "orden": 13,
        "descripcion": "Escala del universo, cielo observable, sistema solar, estrellas, galaxias, luz, gravedad y exoplanetas con modelos y mediciones.",
        "icono": _svg(
            '<circle cx="12" cy="12" r="2"/>'
            '<ellipse cx="12" cy="12" rx="9" ry="3.5"/>'
            '<path d="M12 2v3M12 19v3"/>'
        ),
    },
    "Psicología": {
        "orden": 14,
        "descripcion": "Conducta, pensamiento, memoria, aprendizaje, emoción, desarrollo, personalidad y psicología social con evidencia, sin diagnósticos ni terapia.",
        "icono": _svg(
            '<path d="M9 4a4 4 0 0 0-4 4c0 1.2.5 2.2 1.3 3A4 4 0 0 0 9 18a4 4 0 0 0 3 1.3V3.8A4 4 0 0 0 9 4Z"/>'
            '<path d="M15 4a4 4 0 0 1 4 4c0 1.2-.5 2.2-1.3 3A4 4 0 0 1 15 18a4 4 0 0 1-3 1.3V3.8A4 4 0 0 1 15 4Z"/>'
        ),
    },
    "Lengua y Literatura": {
        "orden": 15,
        "descripcion": "Lenguaje, gramática, escritura argumentativa, géneros literarios y literatura mexicana y latinoamericana: del sistema de la lengua a la interpretación.",
        "icono": _svg(
            '<path d="M12 6c-2-1.5-4.5-2-7-1v13c2.5-1 5-.5 7 1 2-1.5 4.5-2 7-1V5c-2.5-1-5-.5-7 1Z"/>'
            '<path d="M12 6v13"/>'
            '<path d="M8 9h2M14 9h2M8 12h2M14 12h2"/>'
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


def pagina_disciplina(nombre: str) -> str:
    return f"{slug_disciplina(nombre)}.html"


def tarjeta_disciplina(nombre: str, total: int) -> str:
    info = DISCIPLINAS_INFO.get(nombre, {})
    descripcion = str(info.get("descripcion", ""))
    icono = str(info.get("icono", ICONO_DISCIPLINA_DEFECTO))
    desc_html = f'\n  <p class="disc-desc">{html.escape(descripcion)}</p>' if descripcion else ""
    cuenta = f"{total} {'ficha' if total == 1 else 'fichas'}"
    pagina = pagina_disciplina(nombre)
    return (
        f'<article class="disc-card" id="{slug_disciplina(nombre)}">\n'
        f'  <div class="disc-cabeza">\n'
        f'    <span class="disc-icono" aria-hidden="true">{icono}</span>\n'
        f'    <span class="disc-cuenta">{cuenta}</span>\n'
        f'  </div>\n'
        f'  <h3>{html.escape(nombre)}</h3>{desc_html}\n'
        f'  <a class="disc-enlace" href="{html.escape(pagina, quote=True)}" '
        f'aria-label="Ver la disciplina {html.escape(nombre, quote=True)}">Ver disciplina '
        f'<span aria-hidden="true">→</span></a>\n'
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
    (re.compile(r"(?<![\w.-])/home/[A-Za-z0-9._-]+\b"), "ruta personal local"),
    (re.compile(r"(?<![\w.-])/run/media/[A-Za-z0-9._-]+\b"), "ruta de montaje local"),
    (re.compile(r"\b(?:gho|ghp|ghs|ghu|ghr|github_pat)_[A-Za-z0-9_]{10,}"), "token de GitHub"),
    (re.compile(r"\bobsidiana\s*20\d{2}\b", re.IGNORECASE), "posible credencial con nombre de edición"),
    (re.compile(r"\b(?:contrase(?:ña|na)|password|passwd|clave|pin|token|secret)\s*[:=]\s*[\"']?[A-Za-z0-9][^\s\"'`*]{3,}", re.IGNORECASE), "posible credencial"),
]

ESQUEMAS_URL_PERMITIDOS = {"http", "https"}


def url_permitida(url: str) -> bool:
    """Allowlist de protocolos: http(s), rutas relativas y anclas."""
    u = str(url or "").strip()
    if not u or any(ord(c) < 0x20 or ord(c) == 0x7F for c in u):
        return False
    if u.startswith("//") or u.startswith("\\"):
        return False
    m = re.match(r"^([A-Za-z][A-Za-z0-9+.-]*):", u)
    if m:
        return m.group(1).lower() in ESQUEMAS_URL_PERMITIDOS
    return True


def contiene_url_peligrosa(texto: str) -> bool:
    """Detecta esquemas prohibidos en destinos de enlaces Markdown o HTML."""
    destinos = re.findall(r"\]\(([^)]+)\)", texto)
    destinos += re.findall(r"""(?:href|src)\s*=\s*["']([^"']+)["']""", texto, re.IGNORECASE)
    return any(not url_permitida(url) for url in destinos)

# Páginas generadas que no dependen de una ficha concreta. Se usan para
# validar enlaces internos escritos en el Markdown y para el sitemap.
PAGINAS_FIJAS = {
    "index.html",
    "aprender.html",
    "investigar.html",
    "practicas.html",
    "laboratorios.html",
    "mi-aprendizaje.html",
    "cambios.html",
    # URLs retiradas: se conservan como stubs noindex fuera del sitemap.
    "explorar.html",
    "wiki.html",
    "genealogia.html",
    "conexiones.html",
    "linea-temporal.html",
}

NAV_PRINCIPAL = [
    ("index.html", "Inicio", "academy"),
    ("aprender.html", "Aprender", "aprender"),
    ("investigar.html", "Investigar", "investigar"),
    ("practicas.html", "Prácticas", "practicas"),
    ("laboratorios.html", "Laboratorios", "laboratorios"),
    ("mi-aprendizaje.html", "Mi aprendizaje", "mi-aprendizaje"),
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
    if fecha:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fecha):
            errores.append(f"{archivo}: fecha_revision debe tener formato YYYY-MM-DD")
        else:
            try:
                fecha_dt = date.fromisoformat(fecha)
            except ValueError:
                errores.append(f"{archivo}: fecha_revision no es una fecha real ({fecha})")
            else:
                if fecha_dt > date.today():
                    errores.append(f"{archivo}: fecha_revision está en el futuro ({fecha})")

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

    fuentes = meta.get("fuentes") or []
    if isinstance(fuentes, list):
        vistas_fuentes: set[str] = set()
        for fuente in fuentes:
            if not isinstance(fuente, str):
                errores.append(f"{archivo}: cada fuente debe ser texto")
                continue
            limpia = " ".join(fuente.split())
            if len(limpia) < 12:
                errores.append(f"{archivo}: fuente demasiado corta ({limpia!r})")
            clave = limpia.casefold()
            if clave in vistas_fuentes:
                errores.append(f"{archivo}: fuente duplicada ({limpia[:60]!r})")
            vistas_fuentes.add(clave)
            if contiene_url_peligrosa(fuente):
                errores.append(f"{archivo}: fuente con URL de protocolo no permitido")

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

    if contiene_url_peligrosa(cuerpo):
        errores.append(f"{archivo}: enlace con protocolo no permitido; solo se aceptan http(s), rutas relativas y anclas")

    if len(cuerpo.strip()) < 80:
        errores.append(f"{archivo}: el contenido de la ficha está casi vacío")

    return errores


def calcular_requiere(mapa_meta: dict[str, dict[str, Any]]) -> dict[str, set[str]]:
    """Devuelve slug -> slugs que deben leerse antes (relaciones prerrequisito).

    Una ficha que declara `prerrequisito:destino` necesita el destino antes que
    ella. Así se orienta la guía algorítmica sin inventar dependencias.
    """
    requiere: dict[str, set[str]] = {}
    for slug, meta in mapa_meta.items():
        deps: set[str] = set()
        for rel in normalizar_relaciones(meta):
            if rel["tipo"] == "prerrequisito" and rel["destino"] in mapa_meta:
                deps.add(rel["destino"])
        requiere[slug] = deps
    return requiere


def detectar_ciclos(requiere: dict[str, set[str]]) -> list[list[str]]:
    """Busca ciclos en los prerrequisitos para impedir rutas imposibles."""
    ciclos: list[list[str]] = []
    estado: dict[str, int] = {}
    pila: list[str] = []

    def visitar(nodo: str) -> None:
        estado[nodo] = 1
        pila.append(nodo)
        for dep in sorted(requiere.get(nodo, set())):
            if estado.get(dep) == 1:
                inicio = pila.index(dep)
                ciclos.append(pila[inicio:] + [dep])
            elif estado.get(dep) is None:
                visitar(dep)
        pila.pop()
        estado[nodo] = 2

    for nodo in sorted(requiere):
        if estado.get(nodo) is None:
            visitar(nodo)
    return ciclos


def ruta_hasta(
    objetivo: str,
    mapa_meta: dict[str, dict[str, Any]],
    requiere: dict[str, set[str]] | None = None,
) -> list[str]:
    """Orden topológico de prerrequisitos declarados hasta `objetivo`.

    Devuelve los slugs en orden de lectura. No infiere conocimientos previos ni
    usa IA: solo recorre relaciones `prerrequisito` explícitas.
    """
    if objetivo not in mapa_meta:
        return []
    if requiere is None:
        requiere = calcular_requiere(mapa_meta)
    orden: list[str] = []
    vistos: set[str] = set()
    visitando: set[str] = set()

    def visitar(nodo: str) -> None:
        if nodo in vistos or nodo in visitando:
            return
        visitando.add(nodo)
        for dep in sorted(requiere.get(nodo, set())):
            if dep in mapa_meta:
                visitar(dep)
        visitando.discard(nodo)
        if nodo not in vistos:
            vistos.add(nodo)
            orden.append(nodo)

    visitar(objetivo)
    return orden


def construir_rutas(fichas: list[dict[str, Any]]) -> dict[str, Any]:
    """Construye el índice de rutas algorítmicas y lo devuelve como datos."""
    mapa_meta = {str(f["meta"]["slug"]): f["meta"] for f in fichas}
    requiere = calcular_requiere(mapa_meta)
    nivel_orden = {"inicial": 0, "intermedio": 1, "profundo": 2}

    def info_paso(slug: str) -> dict[str, str]:
        m = mapa_meta[slug]
        return {
            "slug": slug,
            "titulo": str(m["titulo"]),
            "disciplina": str(m["disciplina"]),
            "nivel": str(m["nivel"]),
            "estado": str(m["estado"]),
        }

    objetivos: list[dict[str, Any]] = []
    for slug in sorted(mapa_meta, key=lambda s: (orden_disciplina(str(mapa_meta[s]["disciplina"])), str(mapa_meta[s]["titulo"]))):
        m = mapa_meta[slug]
        pasos = ruta_hasta(slug, mapa_meta, requiere)
        objetivos.append({
            "slug": slug,
            "titulo": str(m["titulo"]),
            "disciplina": str(m["disciplina"]),
            "nivel": str(m["nivel"]),
            "prerrequisitos_directos": sorted(requiere.get(slug, set())),
            "pasos": [info_paso(s) for s in pasos],
            "directo": len(pasos) <= 1,
        })

    disciplinas = sorted({str(m["disciplina"]) for m in mapa_meta.values()}, key=orden_disciplina)
    por_disciplina: list[dict[str, Any]] = []
    for disc in disciplinas:
        slugs = [s for s, m in mapa_meta.items() if str(m["disciplina"]) == disc]
        slugs.sort(key=lambda s: (nivel_orden.get(str(mapa_meta[s]["nivel"]), 9), str(mapa_meta[s]["titulo"])))
        ruta: list[str] = []
        for slug in slugs:
            for paso in ruta_hasta(slug, mapa_meta, requiere):
                if paso not in ruta:
                    ruta.append(paso)
        por_disciplina.append({
            "disciplina": disc,
            "articulos": slugs,
            "ruta_sugerida": [info_paso(s) for s in ruta],
        })

    return {
        "version": 1,
        "generado_desde": "relaciones prerrequisito de academy/fichas/**/*.md",
        "nota": "Rutas deterministas calculadas con relaciones declaradas. No miden conocimientos previos ni sustituyen una evaluación.",
        "objetivos": objetivos,
        "por_disciplina": por_disciplina,
    }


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
        if not url_permitida(url):
            return etiqueta
        attrs = ' class="enlace"'
        if url.lower().startswith(("http://", "https://")):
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
    activo: str = "",
    robots: str = "index, follow",
    canonical_override: str | None = None,
) -> str:
    canonical = canonical_override or (
        f"{BASE_PUBLICA}/{canonical_rel}".rstrip("/") + ("/" if canonical_rel.endswith("/") else "")
    )
    if canonical_override is None and canonical_rel == "academia/index.html":
        canonical = f"{BASE_PUBLICA}/academia/"
    titulo_attr = html.escape(titulo, quote=True)
    descripcion_attr = html.escape(descripcion, quote=True)
    canonical_attr = html.escape(canonical, quote=True)
    imagen_og = html.escape(f"{BASE_PUBLICA}/assets/og.png", quote=True)
    nav_partes: list[str] = []
    for href, etiqueta, clave in NAV_PRINCIPAL:
        attrs = ' class="activo" aria-current="page"' if activo == clave else ""
        nav_partes.append(f'<a href="{href}"{attrs}>{etiqueta}</a>')
    nav_html = "\n      ".join(nav_partes)
    return f"""<!DOCTYPE html>
<html lang="es-MX">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<title>{html.escape(titulo)}</title>
<meta name="description" content="{descripcion_attr}">
<meta name="theme-color" content="#0B0B0C">
<link rel="canonical" href="{canonical_attr}">
<meta name="robots" content="{html.escape(robots, quote=True)}">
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
<link rel="preload" href="../assets/fuentes/SpaceGrotesk-Medium.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../assets/fuentes/Inter-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="academy.css">
<noscript><style>
@media (max-width: 1179px) {{
  .menu-btn {{ display: none !important; }}
  header.barra .env {{ height: auto; flex-wrap: wrap; gap: 4px 14px; padding-top: 10px; padding-bottom: 10px; }}
  .barra nav {{ display: flex !important; position: static; width: 100%; flex-direction: row; flex-wrap: wrap; gap: 4px 16px; padding: 6px 0 0; background: none; border: 0; box-shadow: none; }}
  .barra nav a {{ padding: 4px 0; width: auto; font-size: 13.5px; border-bottom: 0; }}
}}
</style></noscript>
</head>
<body>
<a class="salto" href="#contenido">Ir al contenido</a>

<header class="barra">
  <div class="env">
    <a class="marca" href="../index.html"><img src="../assets/isotipo.svg" alt=""><span>Dather<b>X</b></span><span class="sub">Academia</span></a>
    <button class="menu-btn" type="button" aria-label="Abrir menú" aria-expanded="false" aria-controls="menu-principal">
      <span></span><span></span><span></span>
    </button>
    <nav id="menu-principal" aria-label="Principal">
      {nav_html}
      <a class="etiqueta" href="../index.html">DatherX OS</a>
    </nav>
  </div>
</header>

<main id="contenido">
{cuerpo_html}
</main>

<footer>
  <div class="env">
    <div>
      <div class="firma"><img src="../assets/isotipo.svg" alt=""><span>Dather<b>X</b></span><span class="firma-sub">Academia</span></div>
      <p style="margin:12px 0 0;color:var(--gris);font-size:13px">Aprender → Comprender → Construir → Descubrir → Aprender.</p>
    </div>
    <div>
      <h2 class="pie-titulo">Conocimiento</h2>
      <ul>
        <li><a href="index.html">Inicio</a></li>
        <li><a href="index.html#buscador">Buscar fichas</a></li>
        <li><a href="index.html#disciplinas">Por disciplina</a></li>
        <li><a href="cambios.html">Cambios curados</a></li>
      </ul>
    </div>
    <div>
      <h2 class="pie-titulo">Aprender e investigar</h2>
      <ul>
        <li><a href="aprender.html">Aprender</a></li>
        <li><a href="investigar.html">Investigar</a></li>
        <li><a href="practicas.html">Prácticas</a></li>
        <li><a href="laboratorios.html">Laboratorios</a></li>
        <li><a href="mi-aprendizaje.html">Mi aprendizaje</a></li>
        <li><a href="como-usar-academy.html">Cómo usar Academia</a></li>
        <li><a href="ruta-de-entrada.html">Ruta sugerida (opcional)</a></li>
      </ul>
    </div>
    <div>
      <h2 class="pie-titulo">Academia y DatherX</h2>
      <ul>
        <li><a href="https://datherx.github.io/codice/">DatherX Códice</a></li>
        <li><a href="../index.html">DatherX OS</a></li>
        <li><a href="https://datherx.github.io/">Portal DatherX</a></li>
        <li><a href="https://datherx.github.io/monarca/">MONARCA</a></li>
        <li><a href="https://github.com/datherx/datherx" rel="noopener noreferrer">GitHub</a></li>
        <li><a href="https://github.com/datherx/datherx/issues" rel="noopener noreferrer">Issues / Reportes</a></li>
        <li><a href="https://github.com/datherx/datherx/blob/main/LICENSE" rel="noopener noreferrer">Licencia GPL-3.0+</a></li>
      </ul>
    </div>
    <div class="legal">
      <p>DatherX Academia funciona sin cookies, sin analítica, sin cuentas y sin IA obligatoria.</p>
      <p>Tipografías locales Space Grotesk e Inter bajo <a class="enlace" href="../assets/fuentes/OFL-SpaceGrotesk.txt">SIL OFL 1.1</a> (<a class="enlace" href="../assets/fuentes/OFL-SpaceGrotesk.txt">Space Grotesk</a> · <a class="enlace" href="../assets/fuentes/OFL-Inter.txt">Inter</a>). Sin recursos externos en tiempo de ejecución.</p>
      <p class="pie-acciones"><button class="boton secundario chico oculto" type="button" data-imprimir>Imprimir o guardar PDF</button></p>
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



def _badges_meta(meta: dict[str, Any]) -> str:
    tipo = str(meta.get("tipo", ""))
    nivel = str(meta.get("nivel", ""))
    estado = str(meta.get("estado", ""))
    disc = str(meta.get("disciplina", ""))
    return (
        f'<span class="badge oro">{html.escape(TIPOS_VALIDOS.get(tipo, tipo))}</span>'
        f'<span class="badge">{html.escape(disc)}</span>'
        f'<span class="badge">{html.escape(NIVELES_VALIDOS.get(nivel, nivel))}</span>'
        f'<span class="badge estado-{html.escape(estado, quote=True)}">{html.escape(ESTADOS_VALIDOS.get(estado, estado))}</span>'
    )


ORDEN_TIPO_DISCIPLINA = ["disciplina", "practica", "fundamento", "caso", "conexion"]


def render_disciplina(nombre: str, fichas: list[dict[str, Any]]) -> str:
    info = DISCIPLINAS_INFO.get(nombre, {})
    descripcion = str(info.get("descripcion", ""))
    icono = str(info.get("icono", ICONO_DISCIPLINA_DEFECTO))
    de_esa = sorted(
        (f for f in fichas if str(f["meta"].get("disciplina", "")) == nombre),
        key=lambda x: (
            ORDEN_TIPO_DISCIPLINA.index(str(x["meta"].get("tipo", "")))
            if str(x["meta"].get("tipo", "")) in ORDEN_TIPO_DISCIPLINA
            else 99,
            str(x["meta"].get("titulo", "")),
        ),
    )
    por_tipo: dict[str, list[dict[str, Any]]] = {}
    for f in de_esa:
        por_tipo.setdefault(str(f["meta"].get("tipo", "")), []).append(f)

    bloques: list[str] = []
    for tipo in ORDEN_TIPO_DISCIPLINA + [t for t in por_tipo if t not in ORDEN_TIPO_DISCIPLINA]:
        fs = por_tipo.get(tipo, [])
        if not fs:
            continue
        tarjetas: list[str] = []
        for f in fs:
            m = f["meta"]
            slug = str(m["slug"])
            tarjetas.append(
                f'<article class="tarjeta articulo-card" data-slug="{html.escape(slug, quote=True)}">'
                f'<div class="rotulo">{html.escape(TIPOS_VALIDOS.get(str(m["tipo"]), str(m["tipo"])))}</div>'
                f'<h3><a href="{html.escape(slug, quote=True)}.html">{html.escape(str(m["titulo"]))}</a></h3>'
                f'<p>{html.escape(str(m["resumen"]))}</p>'
                f'<div class="insignias">{_badges_meta(m)}</div>'
                f'<span class="marca-local" data-slug="{html.escape(slug, quote=True)}"></span>'
                f'<div class="pie-tarjeta"><span>{html.escape(str(m["tema"]))}</span>'
                f'<a class="enlace" href="{html.escape(slug, quote=True)}.html">Leer →</a></div>'
                f'</article>'
            )
        etiqueta = TIPOS_VALIDOS.get(tipo, tipo)
        plural = "ficha" if len(fs) == 1 else "fichas"
        bloques.append(
            f'<section class="grupo-disciplina" id="tipo-{html.escape(tipo, quote=True)}">\n'
            f'  <div class="grupo-disciplina-cabeza"><h2>{html.escape(etiqueta)}</h2>'
            f'<span class="badge">{len(fs)} {plural}</span></div>\n'
            f'  <div class="rejilla">{chr(10).join(tarjetas)}</div>\n'
            f'</section>'
        )

    cuerpo = f"""
<section class="cabecera-seccion">
  <div class="env">
    <p class="migas"><a href="index.html">Inicio</a> / <a href="index.html#disciplinas">Disciplinas</a> / {html.escape(nombre)}</p>
    <div class="disc-cabeza">
      <span class="disc-icono" aria-hidden="true">{icono}</span>
      <span class="rotulo">Disciplina</span>
    </div>
    <h1>{html.escape(nombre)}</h1>
    <p>{html.escape(descripcion)}</p>
    <div class="insignias" style="margin-top:16px">
      <span class="badge oro">{len(de_esa)} {'ficha' if len(de_esa) == 1 else 'fichas'}</span>
      <span class="badge">Fuentes y límites declarados en cada ficha</span>
    </div>
    <nav class="subnav" aria-label="Más formas de aprender">
      <a href="index.html#buscador">Buscar fichas</a>
      <a href="aprender.html">Aprender</a>
      <a href="practicas.html">Prácticas</a>
    </nav>
  </div>
</section>

<section id="fichas-disciplina">
  <div class="env">
    {chr(10).join(bloques)}
  </div>
</section>
"""
    return envolver_pagina(
        titulo=f"{nombre} — DatherX Academia",
        descripcion=f"{nombre}: {descripcion} {len(de_esa)} fichas con fuentes y límites.",
        canonical_rel=f"academia/{pagina_disciplina(nombre)}",
        cuerpo_html=cuerpo,
    )


def _texto_busqueda(meta: dict[str, Any]) -> str:
    partes = [
        str(meta.get("titulo", "")),
        str(meta.get("resumen", "")),
        str(meta.get("tema", "")),
        str(meta.get("disciplina", "")),
    ]
    partes.extend(str(x) for x in (meta.get("fundamentos") or []))
    return " ".join(partes)



def construir_indice_portada(fichas: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Subconjunto del índice para el buscador de portada (archivo aparte, carga diferida)."""
    return [
        {
            "slug": str(f["meta"]["slug"]),
            "titulo": str(f["meta"]["titulo"]),
            "disciplina": str(f["meta"]["disciplina"]),
            "tema": str(f["meta"].get("tema", "")),
            "tipo": TIPOS_VALIDOS.get(str(f["meta"]["tipo"]), str(f["meta"]["tipo"])),
            "nivel": NIVELES_VALIDOS.get(str(f["meta"]["nivel"]), str(f["meta"]["nivel"])),
            "estado": ESTADOS_VALIDOS.get(str(f["meta"]["estado"]), str(f["meta"]["estado"])),
            "estado_clave": str(f["meta"]["estado"]),
            "resumen": str(f["meta"]["resumen"]),
            "busqueda": " ".join([
                _texto_busqueda(f["meta"]),
                TIPOS_VALIDOS.get(str(f["meta"]["tipo"]), str(f["meta"]["tipo"])),
                NIVELES_VALIDOS.get(str(f["meta"]["nivel"]), str(f["meta"]["nivel"])),
                str(f["meta"]["slug"]),
            ]),
            "url": f"{f['meta']['slug']}.html",
        }
        for f in sorted(
            fichas,
            key=lambda x: (orden_disciplina(str(x["meta"]["disciplina"])), str(x["meta"]["titulo"])),
        )
    ]


def construir_indice_wiki(indice: dict[str, Any]) -> dict[str, Any]:
    """Índice reducido para la búsqueda de temas en Investigar."""
    claves = ("id", "slug", "titulo", "tipo", "disciplina", "tema", "nivel", "estado", "resumen", "busqueda", "url")
    return {
        "version": indice.get("version", 1),
        "generado_desde": indice.get("generado_desde", "academy/fichas/**/*.md"),
        "nota": indice.get("nota", ""),
        "articulos": [{k: a.get(k, "") for k in claves} for a in indice.get("articulos", [])],
    }


def _json_compacto(datos: Any) -> str:
    return json.dumps(datos, ensure_ascii=False, separators=(",", ":")) + "\n"


def _json_para_script(datos: Any) -> str:
    return json.dumps(datos, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def _opciones_disciplinas(disciplinas: list[str], con_todas: bool = True) -> str:
    partes: list[str] = []
    if con_todas:
        partes.append('<option value="">Todas las disciplinas</option>')
    for d in disciplinas:
        partes.append(f'<option value="{html.escape(d, quote=True)}">{html.escape(d)}</option>')
    return "".join(partes)


def construir_indice(fichas: list[dict[str, Any]]) -> dict[str, Any]:
    """Índice local generado en compilación para búsqueda y sugerencias sin servidor."""
    articulos: list[dict[str, Any]] = []
    for f in sorted(fichas, key=lambda x: str(x["meta"]["slug"])):
        m = f["meta"]
        ruta_rel = f["archivo"].relative_to(RAIZ).as_posix()
        busqueda = " ".join([
            _texto_busqueda(m),
            TIPOS_VALIDOS.get(str(m["tipo"]), str(m["tipo"])),
            NIVELES_VALIDOS.get(str(m["nivel"]), str(m["nivel"])),
            ESTADOS_VALIDOS.get(str(m["estado"]), str(m["estado"])),
            " ".join(str(x) for x in (m.get("fuentes") or [])),
            " ".join(str(x) for x in (m.get("limites") or [])),
            str(m["slug"]),
        ])
        articulos.append({
            "id": m.get("id", m["slug"]),
            "slug": m["slug"],
            "titulo": m["titulo"],
            "tipo": m["tipo"],
            "disciplina": m["disciplina"],
            "tema": m["tema"],
            "nivel": m["nivel"],
            "estado": m["estado"],
            "fecha_revision": m["fecha_revision"],
            "resumen": m["resumen"],
            "conceptos": m.get("fundamentos", []),
            "fuentes": m.get("fuentes", []),
            "limites": m.get("limites", []),
            "relaciones": normalizar_relaciones(m),
            "busqueda": busqueda,
            "url": f"{m['slug']}.html",
            "fuente": f"https://github.com/datherx/datherx/blob/main/{ruta_rel}",
        })
    return {
        "version": 1,
        "generado_desde": "academy/fichas/**/*.md",
        "nota": "Índice local de solo lectura generado en compilación para búsqueda y filtros; no sustituye a los artículos ni a sus fuentes.",
        "articulos": articulos,
    }


def render_aprender(fichas: list[dict[str, Any]], rutas: dict[str, Any]) -> str:
    disciplinas = sorted({str(o["disciplina"]) for o in rutas["objetivos"]}, key=orden_disciplina)
    opciones: list[str] = []
    for disc in disciplinas:
        objetivos = [o for o in rutas["objetivos"] if o["disciplina"] == disc]
        opciones.append(
            f'<optgroup label="{html.escape(disc, quote=True)}">'
            + "".join(
                f'<option value="{html.escape(str(o["slug"]), quote=True)}">{html.escape(str(o["titulo"]))}</option>'
                for o in objetivos
            )
            + "</optgroup>"
        )

    rutas_disc: list[str] = []
    for d in rutas["por_disciplina"]:
        pasos = d["ruta_sugerida"]
        lis = "".join(
            f'<li><a class="enlace" href="{html.escape(str(p["slug"]), quote=True)}.html">{html.escape(str(p["titulo"]))}</a> '
            f'<span class="muted">{html.escape(NIVELES_VALIDOS.get(str(p["nivel"]), str(p["nivel"])))} · {html.escape(ESTADOS_VALIDOS.get(str(p["estado"]), str(p["estado"])))}</span></li>'
            for p in pasos
        )
        rutas_disc.append(
            f'<details class="ruta-disciplina">'
            f'<summary>{html.escape(str(d["disciplina"]))} <span class="badge">{len(pasos)} pasos</span></summary>'
            f'<ol class="ruta-lista">{lis}</ol></details>'
        )

    raices = [o for o in rutas["objetivos"] if not o["prerrequisitos_directos"]]
    raices_html = "".join(
        f'<li><a class="enlace" href="{html.escape(str(o["slug"]), quote=True)}.html">{html.escape(str(o["titulo"]))}</a>'
        f' <span class="muted">{html.escape(str(o["disciplina"]))}</span></li>'
        for o in raices
    )

    cuerpo = f"""
<section class="cabecera-seccion">
  <div class="env">
    <div class="rotulo">Aprender</div>
    <h1>Una ruta calculada con lo que ya está declarado</h1>
    <p>Elige un artículo que quieras comprender y Academia ordena sus prerrequisitos declarados. No adivina lo que sabes ni usa IA: solo recorre relaciones explícitas. La ruta es una guía, no una obligación ni una evaluación.</p>
    <nav class="subnav" aria-label="Secciones de aprender">
      <a href="#constructor">Ruta por objetivo</a>
      <a href="#rutas-disciplina">Rutas por disciplina</a>
      <a href="#desde-cero">Empezar desde cero</a>
      <a href="#limites">Límites</a>
    </nav>
  </div>
</section>

<section id="constructor">
  <div class="env">
    <p class="titulo">Ruta por objetivo</p>
    <h2>¿Qué quieres comprender?</h2>
    <p class="parrafo">Elige un objetivo y la ruta se calcula al instante con sus prerrequisitos declarados. Verás el orden de lectura sugerido, con enlaces y una casilla para marcar lo que ya conoces. La elección y las marcas se guardan solo en este navegador.</p>

    <div class="panel-ruta">
      <div class="campo">
        <label for="objetivo-ruta">Objetivo de aprendizaje</label>
        <select id="objetivo-ruta" aria-describedby="ayuda-objetivo-ruta">
          <option value="">Elige un artículo…</option>
          {''.join(opciones)}
        </select>
        <p id="ayuda-objetivo-ruta" class="muted" style="margin:0;font-size:12px;line-height:1.5">La ruta aparece en cuanto eliges un artículo; no hace falta pulsar nada más. Para quitarla, elige «Elige un artículo…».</p>
      </div>
      <div class="acciones">
        <label class="ruta-check oculto" id="wrap-ocultar-conocidos">
          <input type="checkbox" id="ocultar-conocidos"> Ocultar lo que ya marqué como conocido
        </label>
      </div>
      <p id="estado-ruta" class="estado-guardado" aria-live="polite"></p>
      <div id="resultado-ruta" class="resultado-ruta oculto"></div>
    </div>

    <noscript>
      <div class="nota" style="margin-top:18px">El selector interactivo necesita JavaScript. Abajo tienes las rutas por disciplina ya calculadas y visibles sin JavaScript.</div>
    </noscript>
  </div>
</section>

<section id="rutas-disciplina">
  <div class="env">
    <p class="titulo">Rutas por disciplina</p>
    <h2>Un orden posible para cada área</h2>
    <p class="parrafo">Cada ruta reúne los artículos de una disciplina y sus prerrequisitos, en orden topológico. Si un artículo aparece en varias rutas, es porque fundamenta más de un tema.</p>
    <div class="rutas-disciplinas">
      {''.join(rutas_disc)}
    </div>
  </div>
</section>

<section id="desde-cero">
  <div class="env">
    <p class="titulo">Empezar desde cero</p>
    <h2>Artículos sin prerrequisitos declarados</h2>
    <p class="parrafo">Puedes entrar por cualquiera de estos. No necesitas conocer DatherX ni programar. Si tu objetivo no está aquí, elige un artículo arriba para ver qué conviene leer antes.</p>
    <div class="tarjeta" style="padding:20px">
      <ul class="lista-relaciones">{raices_html}</ul>
    </div>
  </div>
</section>

<section id="limites">
  <div class="env">
    <p class="titulo">Límites de esta guía</p>
    <h2>Ordenar no es evaluar</h2>
    <div class="nota">
      La ruta usa solo los prerrequisitos declarados en las fichas: no mide comprensión, no emite certificados ni infiere lo que ya sabes. Para una pregunta abierta, ve a <a class="enlace" href="investigar.html">Investigar</a>; para probar algo, a <a class="enlace" href="practicas.html">Prácticas</a>.
    </div>
  </div>
</section>

<script type="application/json" id="datos-rutas" data-src="rutas.json"></script>
"""
    return envolver_pagina(
        titulo="Aprender — DatherX Academia",
        descripcion="Guía de aprendizaje algorítmica de DatherX Academia: rutas calculadas con prerrequisitos declarados, sin IA y sin evaluación automática.",
        canonical_rel="academia/aprender.html",
        cuerpo_html=cuerpo,
        activo="aprender",
    )


def render_investigar(fichas: list[dict[str, Any]]) -> str:
    disciplinas = sorted({str(f["meta"]["disciplina"]) for f in fichas}, key=orden_disciplina)
    pasos = [
        ("1", "Comprender la pregunta", "Reformúlala en una oración. ¿Qué quieres saber exactamente y para qué?"),
        ("2", "Identificar el campo", "¿A qué disciplina o disciplinas pertenece? ¿Hay varias perspectivas?"),
        ("3", "Determinar fundamentos", "¿Qué conceptos necesitas antes de entender una respuesta?"),
        ("4", "Localizar fuentes", "Busca fuentes primarias, instituciones, documentación oficial o literatura revisada."),
        ("5", "Evaluar autoridad y fecha", "¿Quién lo dice? ¿Cuándo? ¿Tiene método, revisión o evidencia reproducible?"),
        ("6", "Contrastar explicaciones", "Compara al menos dos fuentes que no dependan de la misma."),
        ("7", "Identificar acuerdos y contradicciones", "Anota qué se repite, qué choca y qué queda sin resolver."),
        ("8", "Construir una explicación", "Escribe lo que sostienen las fuentes, separado de tu interpretación."),
        ("9", "Registrar procedencia", "Guarda autor, título, fecha, URL y fecha de consulta."),
        ("10", "Proponer o descartar", "Si hay evidencia suficiente, propón una ficha; si no, registra la laguna."),
    ]
    pasos_html = "".join(
        f'<li><strong>{n}. {html.escape(t)}</strong><span>{html.escape(d)}</span></li>'
        for n, t, d in pasos
    )
    opciones_tipo = "".join(
        f'<option value="{html.escape(t, quote=True)}">{html.escape(TIPOS_VALIDOS[t])}</option>'
        for t in TIPOS_VALIDOS
    )
    opciones_nivel = "".join(
        f'<option value="{html.escape(n, quote=True)}">{html.escape(NIVELES_VALIDOS[n])}</option>'
        for n in NIVELES_VALIDOS
    )
    opciones_estado_borrador = "".join(
        f'<option value="{html.escape(e, quote=True)}">{html.escape(ESTADOS_VALIDOS[e])}</option>'
        for e in ESTADOS_VALIDOS
    )
    datalist_disciplinas = "".join(
        f'<option value="{html.escape(d, quote=True)}"></option>' for d in disciplinas
    )

    cuerpo = f"""
<section class="cabecera-seccion">
  <div class="env">
    <div class="rotulo">Investigar</div>
    <h1>De una pregunta a una explicación con fuentes</h1>
    <p>Academia no finge que investigó ni inventa referencias. Aquí puedes ordenar una investigación real, guardar tus fuentes y distinguir lo que descubriste de lo que verificaste. La búsqueda y la verificación son pasos distintos.</p>
    <nav class="subnav" aria-label="Secciones de investigar">
      <a href="#proceso">Proceso</a>
      <a href="#mesa-investigacion">Mesa de investigación</a>
      <a href="#investigaciones-guardadas">Investigaciones guardadas</a>
      <a href="#plantilla">Plantilla</a>
      <a href="investigar-y-verificar.html">Método</a>
    </nav>
  </div>
</section>

<section id="proceso">
  <div class="env">
    <p class="titulo">Proceso</p>
    <h2>Diez pasos que no se saltan solos</h2>
    <p class="parrafo">Una búsqueda no equivale a una verificación. Una hipótesis no equivale a un hecho. Una simulación no equivale a una experiencia real. Cuando no haya fuentes suficientes, el resultado correcto es «no lo sé todavía».</p>
    <ol class="lista-pasos">{pasos_html}</ol>
  </div>
</section>

<section id="mesa-investigacion">
  <div class="env">
    <p class="titulo">Mesa de investigación</p>
    <h2>Investiga, guarda fuentes y prepara un borrador</h2>
    <p class="parrafo">Empieza por un tema que no esté documentado o por una pregunta propia; ordénalo con fuentes y límites, y conviértelo en un borrador con la estructura de <code>academy/plantilla.md</code>. Lo que no está en el catálogo se registra como <strong>investigación local</strong> (descubierto, investigado, contrastado o verificado) y solo se convierte en borrador con estado <code>propuesta</code>. Todo se guarda en tu navegador y nada se publica automáticamente; solo se envía a un proveedor de IA si lo registras, marcas el consentimiento y pulsas el botón.</p>

    <div class="pasos-wiki">
      <div class="paso-wiki">
        <span class="num">01 · Tema o nota</span>
        <h3>Investiga sin formularios</h3>
        <p>Busca un tema en el índice local. Si no está documentado, crea una investigación; si solo quieres pensar, escribe una nota libre.</p>
      </div>
      <div class="paso-wiki">
        <span class="num">02 · Contrasta</span>
        <h3>Separa fuentes, límites y dudas</h3>
        <p>Distingue lo que ya sabes de lo que supones. Una búsqueda no equivale a una verificación; sin fuentes suficientes el estado no sube.</p>
      </div>
      <div class="paso-wiki">
        <span class="num">03 · Borrador</span>
        <h3>Arma la ficha Markdown</h3>
        <p>El editor completa metadatos, relaciones y cuerpo con la plantilla de artículo y muestra la vista previa. Solo se propone en estado <code>propuesta</code>.</p>
      </div>
      <div class="paso-wiki">
        <span class="num">04 · Revisión</span>
        <h3>Valida y propón el cambio</h3>
        <p>Copia o descarga el <code>.md</code>, colócalo en <code>academy/fichas/</code> y ejecuta <code>python3 tools/genera-academy.py --check</code> antes de proponerlo en Git.</p>
      </div>
    </div>

    <div class="nota" style="margin-bottom:22px">
      <strong>Sin JavaScript.</strong> El proceso, la plantilla y el método se leen completos. La mesa necesita JavaScript porque guarda investigaciones, notas y borradores en <code>localStorage</code>; no hay cuentas ni servidor.
    </div>

    <div id="mesa-wiki" class="oculto">
      <div class="panel-mesa panel-tema" id="panel-tema-wiki">
        <h3>Investigar un tema</h3>
        <p class="ayuda-mesa">Primero se busca en el <a class="enlace" href="indice.json">índice local</a> generado en compilación. Si el tema no está documentado, se inicia una investigación local con los pasos de arriba; al final puedes convertirla en un borrador con estado <code>propuesta</code>. No busca en internet ni inventa fuentes: las fuentes las aportas y contrastas tú.</p>
        <form id="form-tema-wiki" class="formulario formulario-compacto" autocomplete="off">
          <div class="form-fila">
            <div class="campo">
              <label for="tema-pregunta">Tema o pregunta *</label>
              <input id="tema-pregunta" type="text" required placeholder="Ej. Cómo jugar ajedrez">
            </div>
            <div class="campo">
              <label for="tema-campo">Campo o disciplina</label>
              <input id="tema-campo" type="text" list="lista-disciplinas-wiki" placeholder="Ej. Música, Física, Juego y estrategia">
            </div>
          </div>
          <div class="acciones">
            <button id="btn-buscar-tema" class="boton chico" type="submit">Buscar en el catálogo</button>
            <button id="btn-crear-investigacion-tema" class="boton secundario chico" type="button" disabled>Crear investigación local</button>
          </div>
          <p id="estado-tema-wiki" class="estado-guardado" aria-live="polite"></p>
        </form>
        <div id="resultado-tema-wiki" class="resultado-tema" aria-live="polite"></div>

        <div id="editor-investigacion-wiki" class="editor-investigacion oculto">
          <h4 class="subtitulo-mesa">Investigación local</h4>
          <p id="meta-investigacion-wiki" class="item-meta"></p>
          <form id="form-investigacion-wiki" class="formulario formulario-compacto" autocomplete="off">
            <div class="form-fila">
              <div class="campo">
                <label for="inv-wiki-pregunta">1 · Pregunta de investigación *</label>
                <input id="inv-wiki-pregunta" type="text" required>
              </div>
              <div class="campo">
                <label for="inv-wiki-campo">2 · Campo o disciplina</label>
                <input id="inv-wiki-campo" type="text" list="lista-disciplinas-wiki" placeholder="Ej. Juego y estrategia">
              </div>
            </div>
            <div class="form-fila">
              <div class="campo">
                <label for="inv-wiki-estado">Estado de la investigación</label>
                <select id="inv-wiki-estado">
                  <option value="descubierto">Descubierto: encontré una pista</option>
                  <option value="investigado">Investigado: reuní fuentes</option>
                  <option value="contrastado">Contrastado: comparé al menos dos fuentes</option>
                  <option value="verificado">Verificado: comprobé con evidencia</option>
                </select>
              </div>
              <div class="campo">
                <label for="inv-wiki-motivo">Para qué quiero entenderlo</label>
                <input id="inv-wiki-motivo" type="text" placeholder="Opcional: tu objetivo o contexto">
              </div>
            </div>
            <div class="acciones-fuentes">
              <button id="btn-pegar-notas-wiki" class="boton secundario chico" type="button">Pegar notas del portapapeles</button>
              <button id="btn-pegar-fuente-wiki" class="boton secundario chico" type="button">Pegar cita o URL como fuente</button>
              <span class="muted">Copia el texto primero; se añade al campo correspondiente. Nada sale del navegador.</span>
            </div>
            <div class="form-fila">
              <div class="campo">
                <label for="inv-wiki-conocimientos">Lo que ya sé o creo saber</label>
                <textarea id="inv-wiki-conocimientos" rows="2" placeholder="Separa lo que sabes de lo que supones."></textarea>
              </div>
              <div class="campo">
                <label for="inv-wiki-hipotesis">Hipótesis o idea inicial</label>
                <textarea id="inv-wiki-hipotesis" rows="2" placeholder="¿Qué esperas encontrar?"></textarea>
              </div>
            </div>
            <div class="campo">
              <label for="inv-wiki-fundamentos">3 · Fundamentos necesarios (uno por línea)</label>
              <textarea id="inv-wiki-fundamentos" rows="2" placeholder="Conceptos que hacen falta antes de responder"></textarea>
            </div>
            <div class="campo">
              <label for="inv-wiki-fuentes">4–5 · Fuentes consultadas (una por línea; autor, título, fecha, URL y fecha de consulta)</label>
              <textarea id="inv-wiki-fuentes" rows="3" placeholder="Institución o autor (Año) — Título — https://... — consultada AAAA-MM-DD"></textarea>
            </div>
            <div class="form-fila">
              <div class="campo">
                <label for="inv-wiki-acuerdos">6–7 · Acuerdos entre fuentes</label>
                <textarea id="inv-wiki-acuerdos" rows="2" placeholder="Qué se repite o coincide"></textarea>
              </div>
              <div class="campo">
                <label for="inv-wiki-contradicciones">Contradicciones o lagunas</label>
                <textarea id="inv-wiki-contradicciones" rows="2" placeholder="Qué choca, qué falta o queda sin resolver"></textarea>
              </div>
            </div>
            <div class="form-fila">
              <div class="campo">
                <label for="inv-wiki-explicacion">8 · Explicación fundamentada</label>
                <textarea id="inv-wiki-explicacion" rows="3" placeholder="Lo que sostienen las fuentes, separado de tu interpretación"></textarea>
              </div>
              <div class="campo">
                <label for="inv-wiki-conclusiones">Conclusiones provisionales</label>
                <textarea id="inv-wiki-conclusiones" rows="3" placeholder="Tu síntesis y lo que aún no puedes afirmar"></textarea>
              </div>
            </div>
            <div class="campo">
              <label for="inv-wiki-pendientes">Preguntas abiertas</label>
              <textarea id="inv-wiki-pendientes" rows="2" placeholder="Lo que todavía no puedes responder con evidencia"></textarea>
            </div>
            <div class="acciones">
              <button id="btn-guardar-inv-wiki" class="boton chico" type="submit">Guardar investigación</button>
              <button id="btn-borrador-inv-wiki" class="boton secundario chico" type="button">Convertir a borrador propuesto</button>
              <button id="btn-cerrar-inv-wiki" class="boton secundario chico" type="button">Cerrar</button>
            </div>
            <p id="estado-inv-wiki" class="estado-guardado" aria-live="polite"></p>
          </form>

          <div id="busquedas-fuentes-wiki" class="busquedas-fuentes">
            <h4>Buscar fuentes externas (se abren en otra pestaña)</h4>
            <p class="ayuda-mesa">Academia no busca ni verifica por ti. Estos enlaces solo abren búsquedas con tu pregunta; revisa autoridad, fecha y procedencia de lo que encuentres antes de anotarlo como fuente. Una búsqueda no equivale a una verificación.</p>
            <div id="enlaces-fuentes-wiki" class="acciones"></div>
          </div>

          <div id="bloque-ia-wiki" class="bloque-ia">
            <h4>Apoyo opcional de IA</h4>
            <p id="estado-ia-wiki" class="ayuda-mesa">Sin proveedor de IA registrado. La mesa funciona completa sin IA; si se registra un proveedor intercambiable, solo podrá proponer un borrador en estado «propuesta» para revisión.</p>
            <button id="btn-propuesta-ia" class="boton secundario chico oculto" type="button">Proponer borrador con IA (opcional)</button>
            <label id="etiqueta-consentimiento-ia" class="oculto" style="display:block;margin-top:8px;font-size:12.5px;color:var(--texto)">
              <input id="consentimiento-ia-wiki" type="checkbox">
              Doy mi consentimiento para enviar al proveedor registrado solo la pregunta, el campo, los fundamentos, las fuentes, las conclusiones y las preguntas abiertas de esta investigación. Los datos sensibles se filtran antes de enviar.
            </label>
            <p id="aviso-propuesta-ia" class="estado-guardado" aria-live="polite"></p>
          </div>
        </div>
      </div>

      <div class="mesa-wiki">
        <div class="mesa-columna">
          <div class="panel-mesa">
            <h3>Notas libres de investigación</h3>
            <p class="ayuda-mesa">Un espacio sin estructura para pensar. Luego puedes llevar una nota al borrador de artículo.</p>
            <form id="form-nota-wiki" class="formulario formulario-compacto" autocomplete="off">
              <div class="campo">
                <label for="nota-titulo">Título de la nota *</label>
                <input id="nota-titulo" type="text" required placeholder="Ej. Dudas sobre densidad y flotación">
              </div>
              <div class="campo">
                <label for="nota-texto">Notas, preguntas, enlaces o ideas</label>
                <textarea id="nota-texto" rows="5" placeholder="Escribe libremente lo que quieres entender, lo que observaste y lo que falta por comprobar."></textarea>
              </div>
              <div class="acciones">
                <button class="boton chico" type="submit">Guardar nota</button>
                <button id="btn-cancelar-nota" class="boton secundario chico oculto" type="button">Cancelar edición</button>
              </div>
              <p id="estado-nota-wiki" class="estado-guardado" aria-live="polite"></p>
            </form>
            <h4 class="subtitulo-mesa">Notas guardadas</h4>
            <p id="sin-notas-wiki" class="estado-vacio">Todavía no hay notas libres en este navegador.</p>
            <div id="lista-notas-wiki" class="lista-investigaciones"></div>
          </div>

          <div class="panel-mesa">
            <h3>Partir de una investigación</h3>
            <p class="ayuda-mesa">Si registraste una investigación en la mesa, puedes cargarla como borrador con su pregunta, fuentes y conclusiones.</p>
            <div class="campo">
              <label for="importar-investigacion">Investigación guardada</label>
              <select id="importar-investigacion">
                <option value="">No hay investigaciones guardadas</option>
              </select>
            </div>
            <div class="acciones">
              <button id="btn-importar-investigacion" class="boton secundario chico" type="button" disabled>Cargar en el borrador</button>
              <a class="boton secundario chico" href="#investigaciones-guardadas">Ver investigaciones guardadas</a>
            </div>
            <p id="estado-importar-wiki" class="estado-guardado" aria-live="polite"></p>
          </div>
        </div>

        <div class="mesa-columna" id="borradores">
          <div class="panel-mesa">
            <h3>Borrador de artículo</h3>
            <p class="ayuda-mesa">Completa los metadatos de un artículo y escribe el contenido. La vista previa arma la ficha Markdown lista para copiar o descargar.</p>
            <form id="form-borrador-wiki" class="formulario formulario-compacto" autocomplete="off">
              <div class="form-fila">
                <div class="campo">
                  <label for="bor-titulo">Título del artículo *</label>
                  <input id="bor-titulo" type="text" required placeholder="Ej. Densidad y flotación">
                </div>
                <div class="campo">
                  <label for="bor-slug">Slug (minúsculas y guiones)</label>
                  <input id="bor-slug" type="text" pattern="[a-z0-9]+(?:-[a-z0-9]+)*" placeholder="densidad-y-flotacion">
                </div>
              </div>
              <div class="form-fila">
                <div class="campo">
                  <label for="bor-disciplina">Disciplina</label>
                  <input id="bor-disciplina" type="text" list="lista-disciplinas-wiki" placeholder="Física">
                  <datalist id="lista-disciplinas-wiki">{datalist_disciplinas}</datalist>
                </div>
                <div class="campo">
                  <label for="bor-tema">Tema</label>
                  <input id="bor-tema" type="text" placeholder="Densidad">
                </div>
              </div>
              <div class="form-fila form-fila-3">
                <div class="campo">
                  <label for="bor-tipo">Tipo</label>
                  <select id="bor-tipo">{opciones_tipo}</select>
                </div>
                <div class="campo">
                  <label for="bor-nivel">Nivel</label>
                  <select id="bor-nivel">{opciones_nivel}</select>
                </div>
                <div class="campo">
                  <label for="bor-estado">Estado</label>
                  <select id="bor-estado">{opciones_estado_borrador}</select>
                </div>
              </div>
              <div id="bor-campos-caso" class="form-fila form-fila-3 oculto">
                <div class="campo">
                  <label for="bor-proyecto">Proyecto *</label>
                  <input id="bor-proyecto" type="text" placeholder="DatherX OS">
                </div>
                <div class="campo">
                  <label for="bor-version">Versión *</label>
                  <input id="bor-version" type="text" placeholder="0.4.0 «Obsidiana»">
                </div>
                <div class="campo">
                  <label for="bor-commit">Commit verificado *</label>
                  <input id="bor-commit" type="text" pattern="[0-9a-fA-F]{{7,40}}" placeholder="Hash de Git existente">
                </div>
              </div>
              <div id="bor-campos-conexion" class="form-fila oculto">
                <div class="campo">
                  <label for="bor-origen">Origen *</label>
                  <input id="bor-origen" type="text" placeholder="Disciplina o concepto de entrada">
                </div>
                <div class="campo">
                  <label for="bor-destino">Destino *</label>
                  <input id="bor-destino" type="text" placeholder="Disciplina o concepto conectado">
                </div>
              </div>
              <div class="campo">
                <label for="bor-resumen">Resumen (una o dos oraciones)</label>
                <textarea id="bor-resumen" rows="2" placeholder="Qué permite comprender o explorar este artículo."></textarea>
              </div>
              <div class="form-fila">
                <div class="campo">
                  <label for="bor-fundamentos">Fundamentos (uno por línea)</label>
                  <textarea id="bor-fundamentos" rows="3" placeholder="Idea base 1&#10;Idea base 2"></textarea>
                </div>
                <div class="campo">
                  <label for="bor-prerrequisitos">Prerrequisitos (uno por línea)</label>
                  <textarea id="bor-prerrequisitos" rows="3" placeholder="Ninguno (parte desde cero)"></textarea>
                </div>
              </div>
              <div class="form-fila">
                <div class="campo">
                  <label for="bor-fuentes">Fuentes (una por línea)</label>
                  <textarea id="bor-fuentes" rows="3" placeholder="Autor o institución (Año) — Título — https://..."></textarea>
                </div>
                <div class="campo">
                  <label for="bor-limites">Límites (uno por línea)</label>
                  <textarea id="bor-limites" rows="3" placeholder="Qué no cubre o dónde deja de aplicar."></textarea>
                </div>
              </div>
              <div class="campo">
                <label for="bor-relaciones">Relaciones tipadas (una por línea, formato <code>tipo:slug</code>)</label>
                <textarea id="bor-relaciones" rows="2" placeholder="relacionado_con:densidad-con-agua"></textarea>
              </div>
              <div class="campo">
                <label for="bor-notas">Notas de investigación</label>
                <textarea id="bor-notas" rows="4" placeholder="Pregunta, observaciones, hipótesis, fuentes por contrastar..."></textarea>
              </div>
              <div class="campo">
                <label for="bor-contenido">Cuerpo Markdown (opcional; si lo dejas vacío se arma con la plantilla)</label>
                <textarea id="bor-contenido" rows="5" placeholder="## Qué vas a encontrar aquí&#10;..."></textarea>
              </div>
              <div class="acciones">
                <button class="boton chico" type="submit">Guardar borrador</button>
                <button id="btn-vaciar-borrador" class="boton secundario chico" type="button">Vaciar formulario</button>
              </div>
              <p id="estado-borrador-wiki" class="estado-guardado" aria-live="polite"></p>
            </form>
          </div>

          <div class="panel-mesa">
            <h3>Vista previa y salida</h3>
            <p class="ayuda-mesa">Así se vería el archivo <code>.md</code> para la wiki de artículos. Revísalo antes de proponerlo en el repositorio.</p>
            <label class="etiqueta-campo" for="preview-borrador">Markdown generado</label>
            <textarea id="preview-borrador" class="preview-markdown" rows="15" readonly aria-live="polite"></textarea>
            <p id="avisos-borrador" class="estado-guardado" role="status" aria-live="polite"></p>
            <div class="acciones">
              <button id="btn-copiar-borrador" class="boton secundario chico" type="button">Copiar Markdown</button>
              <button id="btn-descargar-borrador" class="boton secundario chico" type="button">Descargar .md</button>
            </div>
            <p class="estado-guardado">Para publicar: copia el archivo en <code>academy/fichas/&lt;carpeta&gt;/</code>, ejecuta <code>python3 tools/genera-academy.py --check</code> y propón el cambio por Git. Nada de esto se envía ni se publica desde esta página.</p>
          </div>

          <div class="panel-mesa">
            <h3>Borradores guardados</h3>
            <p id="sin-borradores-wiki" class="estado-vacio">Todavía no hay borradores guardados en este navegador.</p>
            <div id="lista-borradores-wiki" class="lista-investigaciones"></div>
          </div>
        </div>
      </div>
      <script type="application/json" id="indice-wiki" data-src="indice-wiki.json"></script>
    </div>
  </div>
</section>

<section id="investigaciones-guardadas">
  <div class="env">
    <p class="titulo">Registro local</p>
    <h2>Investigaciones guardadas</h2>
    <p class="parrafo">Aquí aparecen las investigaciones que guardaste en esta mesa, con su estado y sus fuentes. Viven solo en este navegador; para conservarlas o moverlas, usa el respaldo general en <a class="enlace" href="mi-aprendizaje.html#respaldo">Mi aprendizaje</a>.</p>
    <p id="sin-investigaciones" class="estado-vacio">Todavía no hay investigaciones guardadas en este navegador.</p>
    <div id="lista-investigaciones" class="lista-investigaciones"></div>
  </div>
</section>

<section id="plantilla">
  <div class="env">
    <p class="titulo">Plantilla</p>
    <h2>Qué debe tener una investigación presentable</h2>
    <div class="dos">
      <div class="bloque">
        <h3>Contenido mínimo</h3>
        <ul>
          <li>Pregunta delimitada y motivo.</li>
          <li>Campo y fundamentos necesarios.</li>
          <li>Al menos dos fuentes independientes.</li>
          <li>Autor, fecha, URL y fecha de consulta.</li>
          <li>Acuerdos, contradicciones y lagunas.</li>
          <li>Conclusión provisional y límites.</li>
          <li>Estado: descubierto, investigado, contrastado o verificado.</li>
        </ul>
      </div>
      <div class="bloque oro">
        <h3>Señales de alarma</h3>
        <ul>
          <li>Una sola fuente que lo dice todo.</li>
          <li>Referencias que no puedes abrir o que no existen.</li>
          <li>Fechas que no coinciden con lo que se afirma.</li>
          <li>Una simulación presentada como experimento real.</li>
          <li>Una conclusión que va más allá de la evidencia.</li>
          <li>Datos personales o secretos en el texto.</li>
        </ul>
      </div>
    </div>
  </div>
</section>
"""
    return envolver_pagina(
        titulo="Investigar — DatherX Academia",
        descripcion="Mesa de investigación de DatherX Academia: proceso de diez pasos, editor local de investigaciones con fuentes y estados, notas libres, borradores de artículo y apoyo opcional de IA.",
        canonical_rel="academia/investigar.html",
        cuerpo_html=cuerpo,
        activo="investigar",
    )


def render_practicas(fichas: list[dict[str, Any]]) -> str:
    practicas = sorted(
        (f for f in fichas if str(f["meta"]["tipo"]) == "practica"),
        key=lambda x: (orden_disciplina(str(x["meta"]["disciplina"])), str(x["meta"]["titulo"])),
    )
    tarjetas = "".join(
        f'<article class="tarjeta">'
        f'<div class="rotulo">{html.escape(str(f["meta"]["disciplina"]))}</div>'
        f'<h3><a href="{html.escape(str(f["meta"]["slug"]), quote=True)}.html">{html.escape(str(f["meta"]["titulo"]))}</a></h3>'
        f'<p>{html.escape(str(f["meta"]["resumen"]))}</p>'
        f'<div class="insignias">{_badges_meta(f["meta"])}</div>'
        f'<div class="pie-tarjeta"><span>{html.escape(str(f["meta"]["tema"]))}</span>'
        f'<a class="enlace" href="{html.escape(str(f["meta"]["slug"]), quote=True)}.html">Abrir práctica →</a></div>'
        f'</article>'
        for f in practicas
    )

    cuerpo = f"""
<section class="cabecera-seccion">
  <div class="env">
    <div class="rotulo">Prácticas</div>
    <h1>Experimentar sin tocar lo que no debes</h1>
    <p>Una práctica es un espacio acotado para probar una idea, medir, equivocarse y registrar qué pasó. Aquí no se ejecuta código arbitrario ni se modifican sistemas reales: las prácticas son de bajo riesgo y las que implican equipo se hacen en un entorno aislado.</p>
    <nav class="subnav" aria-label="Secciones de prácticas">
      <a href="#practicas">Prácticas disponibles</a>
      <a href="#cuaderno-practicas">Cuaderno de prácticas</a>
      <a href="#seguridad">Seguridad</a>
      <a href="laboratorio-aislado-verificacion.html">Práctica de aislamiento</a>
    </nav>
  </div>
</section>

<section id="practicas">
  <div class="env">
    <p class="titulo">Prácticas disponibles</p>
    <h2>Prácticas de bajo riesgo</h2>
    <p class="parrafo">{len(practicas)} prácticas con materiales cotidianos o con un entorno aislado. Cada una declara sus límites y su estado. No sustituyen un laboratorio profesional ni una práctica supervisada. Los ejercicios interactivos de <a class="enlace" href="https://datherx.github.io/codice/">DatherX Códice</a> ya están publicados: 16 retos de Informática Nivel 1 que se ejecutan en el navegador. Puedes ver <a class="enlace" href="laboratorios.html">cómo funciona Códice</a>.</p>
    <div class="rejilla">
      {tarjetas}
    </div>
  </div>
</section>

<section id="cuaderno-practicas">
  <div class="env">
    <p class="titulo">Cuaderno local</p>
    <h2>Registra lo que hiciste y lo que observaste</h2>
    <p class="parrafo">Se guarda solo en este navegador. Una práctica sin registro se pierde; un registro sin fecha y condiciones no se puede comparar. Incluye lo que salió mal. El respaldo general (exportar, importar o borrar) está en <a class="enlace" href="mi-aprendizaje.html#respaldo">Mi aprendizaje</a>.</p>

    <div class="nota" style="margin-bottom:22px">
      <strong>Sin JavaScript.</strong> El catálogo de prácticas y las reglas de seguridad se leen completos. El cuaderno necesita JavaScript porque guarda registros en <code>localStorage</code>; no hay cuentas ni servidor.
    </div>

    <form id="form-laboratorio" class="formulario" autocomplete="off">
      <div class="campo">
        <label for="lab-titulo">Título de la práctica *</label>
        <input id="lab-titulo" type="text" required placeholder="Ej. Germinación de frijol con y sin luz">
      </div>
      <div class="form-fila">
        <div class="campo">
          <label for="lab-fecha">Fecha</label>
          <input id="lab-fecha" type="date">
        </div>
        <div class="campo">
          <label for="lab-disciplina">Disciplina</label>
          <select id="lab-disciplina">
            <option value="">Elige una disciplina…</option>
            {''.join(f'<option value="{html.escape(d, quote=True)}">{html.escape(d)}</option>' for d in sorted({str(f["meta"]["disciplina"]) for f in fichas}, key=orden_disciplina))}
          </select>
        </div>
      </div>
      <div class="campo">
        <label for="lab-hipotesis">Hipótesis</label>
        <textarea id="lab-hipotesis" rows="2" placeholder="Qué esperas que pase y por qué."></textarea>
      </div>
      <div class="campo">
        <label for="lab-materiales">Materiales</label>
        <textarea id="lab-materiales" rows="2" placeholder="Qué usaste, con cantidades cuando importe."></textarea>
      </div>
      <div class="campo">
        <label for="lab-procedimiento">Procedimiento</label>
        <textarea id="lab-procedimiento" rows="3" placeholder="Pasos que seguiste, en orden."></textarea>
      </div>
      <div class="campo">
        <label for="lab-observaciones">Observaciones y mediciones</label>
        <textarea id="lab-observaciones" rows="3" placeholder="Qué pasó realmente, incluidos errores y condiciones."></textarea>
      </div>
      <div class="campo">
        <label for="lab-conclusion">Conclusión provisional</label>
        <textarea id="lab-conclusion" rows="2" placeholder="Qué puedes sostener y qué no."></textarea>
      </div>
      <div class="acciones">
        <button id="btn-guardar-laboratorio" class="boton" type="submit">Guardar registro</button>
        <button id="btn-cancelar-laboratorio" class="boton secundario oculto" type="button">Cancelar edición</button>
      </div>
      <p id="estado-laboratorio" class="estado-guardado" aria-live="polite"></p>
    </form>

    <h3 style="margin-top:30px">Registros de práctica guardados</h3>
    <p id="sin-laboratorios" class="estado-vacio">Todavía no hay registros de práctica en este navegador.</p>
    <div id="lista-laboratorios" class="lista-investigaciones"></div>
  </div>
</section>

<section id="seguridad">
  <div class="env">
    <p class="titulo">Seguridad</p>
    <h2>Reglas que no se negocian</h2>
    <div class="dos">
      <div class="bloque oro">
        <h3>Antes de empezar</h3>
        <ul>
          <li>Lee los límites y las fuentes de la práctica.</li>
          <li>No uses equipo de producción ni datos reales.</li>
          <li>Para código, usa una máquina virtual o un contenedor aislado.</li>
          <li>No mezcles sustancias ni uses calor sin supervisión adecuada.</li>
          <li>Si implica salud, seguridad o electricidad, busca supervisión profesional.</li>
        </ul>
      </div>
      <div class="bloque">
        <h3>Durante y después</h3>
        <ul>
          <li>Registra fecha, condiciones y errores.</li>
          <li>No ajustes los datos para que coincidan con la hipótesis.</li>
          <li>Si algo no se puede repetir, dilo.</li>
          <li>Limpia y guarda el material como corresponde.</li>
          <li>Documenta lo que aprendiste, incluso si la hipótesis falló.</li>
        </ul>
        <p style="margin:14px 0 0"><a class="enlace" href="laboratorio-aislado-verificacion.html">Ver la práctica de aislamiento →</a></p>
      </div>
    </div>
  </div>
</section>
"""
    return envolver_pagina(
        titulo="Prácticas — DatherX Academia",
        descripcion="Prácticas guiadas de bajo riesgo de DatherX Academia, con cuaderno local, reglas de seguridad y aislamiento.",
        canonical_rel="academia/practicas.html",
        cuerpo_html=cuerpo,
        activo="practicas",
    )


def render_laboratorios(fichas: list[dict[str, Any]]) -> str:
    total_practicas = sum(1 for f in fichas if str(f["meta"]["tipo"]) == "practica")
    cuerpo = f"""
<section class="cabecera-seccion">
  <div class="env">
    <div class="rotulo">Laboratorios</div>
    <h1>DatherX Códice: práctica interactiva en tu navegador</h1>
    <p><strong>DatherX Códice ya está publicado.</strong> Es el laboratorio de práctica de DatherX Academia: ejercicios por disciplina que se ejecutan en tu navegador, con el avance guardado solo en este dispositivo. El primer módulo es <strong>Códice · Informática · Nivel 1</strong>, con 16 ejercicios conectados a las fichas de nivel inicial. La web publicada necesita internet para abrirse; durante el uso no hace peticiones de red.</p>
    <div class="acciones">
      <a class="boton" href="https://datherx.github.io/codice/">Abrir DatherX Códice →</a>
      <a class="boton secundario" href="#como-funciona">Cómo funciona</a>
      <a class="boton secundario" href="practicas.html">Prácticas guiadas</a>
    </div>
    <nav class="subnav" aria-label="Secciones de laboratorios">
      <a href="#que-incluye">Qué incluye</a>
      <a href="#como-funciona">Cómo funciona</a>
      <a href="#progreso">Tu avance</a>
      <a href="#alcance">Estado y alcance</a>
    </nav>
  </div>
</section>

<section id="que-incluye">
  <div class="env">
    <p class="titulo">Qué incluye</p>
    <h2>16 ejercicios de Informática Nivel 1</h2>
    <div class="dos">
      <div class="bloque">
        <h3>Seis fichas, 16 ejercicios</h3>
        <ul>
          <li><strong>4 ejercicios de concepto y lectura de código:</strong> representación de datos, algoritmos y pseudocódigo.</li>
          <li><strong>12 ejercicios de código Python:</strong> primer programa, control de flujo, funciones y colecciones básicas.</li>
          <li>Pistas de una en una, comprobación automática y editor con números de línea y <code>Ctrl+Enter</code>.</li>
          <li>Enlaces a las fichas de Academia de las que sale cada ejercicio.</li>
        </ul>
      </div>
      <div class="bloque oro">
        <h3>Qué no es</h3>
        <ul>
          <li>No es un examen ni una certificación: las pruebas son de autoestudio.</li>
          <li>No cubre todavía los niveles 2 a 4 ni otras disciplinas de Academia.</li>
          <li>No sustituye las prácticas guiadas ni la revisión de una persona competente.</li>
          <li>No pide cuentas, correo ni datos personales.</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section id="como-funciona">
  <div class="env">
    <p class="titulo">Cómo funciona</p>
    <h2>Todo corre en tu navegador</h2>
    <p class="parrafo">Códice es una aplicación estática: no tiene backend, cuentas ni anuncios, y no carga recursos de red en tiempo de ejecución. El código que escribes se ejecuta con Brython 3.15.1 dentro de un <code>iframe</code> aislado (<code>sandbox="allow-scripts"</code>) y un Web Worker, con una política CSP que bloquea conexiones y un límite de 5 segundos por intento. Sin acceso al DOM de la página, al almacenamiento ni a internet.</p>
    <div class="dos">
      <div class="bloque">
        <h3>Ejecución aislada</h3>
        <ul>
          <li>Brython 3.15.1 vendorizado con su licencia BSD-3-Clause.</li>
          <li>El sandbox solo permite scripts; el iframe no comparte origen con la app.</li>
          <li>Si un ejercicio entra en un bucle infinito, se corta a los 5 segundos.</li>
          <li>La web publicada se sirve por HTTPS desde GitHub Pages y necesita internet para abrirse; abrirla con <code>file://</code> no basta para el sandbox.</li>
          <li>Para usarlo sin conexión, descarga el repositorio y ejecuta <code>./serve.sh</code> (HTTP local con Python 3); no requiere internet durante el uso.</li>
        </ul>
      </div>
      <div class="bloque oro">
        <h3>Mismo ecosistema, sin rastreo</h3>
        <ul>
          <li>Paleta ónix, oro y hueso con Space Grotesk e Inter locales (SIL OFL 1.1).</li>
          <li>Teclado, contraste AA medido, foco visible y diseño adaptable a 320 px.</li>
          <li>Sin cookies, sin analítica y sin peticiones externas en ejecución.</li>
          <li>Software libre con licencia GPL-3.0-or-later; repositorio público en GitHub.</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section id="progreso">
  <div class="env">
    <p class="titulo">Tu avance</p>
    <h2>Guardado solo en este navegador</h2>
    <p class="parrafo">Códice guarda tu progreso en la clave local <code>datherx_codice_v1</code>, separada del cuaderno de Academia. Dentro de la propia app puedes exportar e importar un JSON validado (hasta 100 KB). No hay sincronización entre dispositivos ni servidores.</p>
    <div class="nota">
      <strong>Respaldos.</strong> El respaldo general de Academia en <a class="enlace" href="mi-aprendizaje.html#respaldo">Mi aprendizaje</a> incluye, si existe, una copia del avance de Códice (<code>datherx_codice_v1</code>) y lo restaura al importarlo. «Borrar todo» en Mi aprendizaje también elimina ese avance local.
    </div>
    <div class="acciones">
      <a class="boton" href="https://datherx.github.io/codice/">Practicar ahora en Códice →</a>
      <a class="boton secundario" href="mi-aprendizaje.html#respaldo">Abrir el respaldo de Academia</a>
    </div>
  </div>
</section>

<section id="alcance">
  <div class="env">
    <p class="titulo">Estado y alcance</p>
    <h2>Publicado el 27 de diciembre de 2026</h2>
    <div class="dos">
      <div class="bloque">
        <h3>Estado F2</h3>
        <ul>
          <li>Publicado en <a class="enlace" href="https://datherx.github.io/codice/">datherx.github.io/codice/</a> con repositorio público <a class="enlace" href="https://github.com/datherx/codice" rel="noopener noreferrer">datherx/codice</a>.</li>
          <li>CI en GitHub Actions: 31 pruebas estáticas en Node, 16 pruebas en Firefox real y contraste WCAG AA.</li>
          <li>16 ejercicios, exportar/importar y guardado local probados en navegador.</li>
          <li>La disciplina Informática de Academia sigue declarada en construcción en su <a class="enlace" href="informatica-mapa.html">mapa</a>.</li>
        </ul>
      </div>
      <div class="bloque oro">
        <h3>Siguientes pasos y límites</h3>
        <ul>
          <li>Los niveles 2 a 4 y otras disciplinas necesitan sus propios ejercicios y revisión.</li>
          <li>Las pruebas automáticas de Códice son de autoestudio, no antifraude.</li>
          <li>Hay {total_practicas} prácticas guiadas de bajo riesgo en <a class="enlace" href="practicas.html">Prácticas</a>; Códice no las reemplaza.</li>
          <li>El historial público de cambios está en <a class="enlace" href="cambios.html">Cambios curados</a>.</li>
        </ul>
      </div>
    </div>
  </div>
</section>
"""
    return envolver_pagina(
        titulo="Laboratorios — DatherX Códice — DatherX Academia",
        descripcion="DatherX Códice ya está publicado: 16 ejercicios interactivos de Informática Nivel 1 que se ejecutan en el navegador, con avance local y exportación JSON. La web publicada necesita internet para abrirse; para uso sin conexión se sirve una copia local con ./serve.sh.",
        canonical_rel="academia/laboratorios.html",
        cuerpo_html=cuerpo,
        activo="laboratorios",
    )


def render_cambios(fichas: list[dict[str, Any]]) -> str:
    hitos = [
        (
            "2027-01-01",
            "Aclaración honesta del uso sin conexión",
            "Se corrigieron los textos que presentaban la web publicada como «sin conexión»: Academia, Códice y MONARCA necesitan internet para abrirse y no hacen peticiones de red propias durante el uso. La copia de Academia en la ISO de DatherX OS se lee sin conexión; Códice se sirve localmente con ./serve.sh y MONARCA se abre desde una copia local. Sin cambios de funcionamiento ni de contenido de las fichas.",
        ),
        (
            "2027-01-01",
            "Nueva dirección /datherx/academia/ y nivelación de las 15 materias",
            "DatherX Academia se muda de /datherx/academy/ a /datherx/academia/; las direcciones antiguas redirigen a la nueva ruta conservando la ruta, la consulta y el ancla. Se añaden 65 fichas verificadas (40 de disciplina y 25 prácticas) para llevar a 8 fichas todas las materias no informáticas, con Matemáticas en 11. El sitio queda con 193 fichas en 15 materias (Informática 78; 61 prácticas). La documentación de mantenimiento deja de publicarse como página y permanece en el repositorio.",
        ),
        (
            "2026-12-30",
            "Tercera pasada de contenido: 128 fichas y auditoría CS2023 al 85/85",
            "Se añaden 13 fichas verificadas (12 de Informática y 1 de Matemáticas para matemática discreta) y se amplían 26 fichas de Informática. El sitio llega a 128 fichas en 15 materias (Informática 78; 36 prácticas). La auditoría CS2023 de escritorio pasa a 85 KUs cubiertos, 0 parciales y 0 ausentes; Informática sigue en construcción y pendiente de revisión competente y prueba con estudiantes.",
        ),
        (
            "2026-12-29",
            "Segunda pasada de contenido: 115 fichas en 15 materias",
            "Se añaden 30 fichas verificadas (9 de Informática, 3 de Matemáticas, 12 de disciplina y 6 prácticas) y el sitio llega a 115 fichas y 36 prácticas. La auditoría CS2023 de escritorio pasa a 17 KUs cubiertos, 68 parciales y 0 ausentes; Informática sigue en construcción y pendiente de revisión competente y prueba con estudiantes.",
        ),
        (
            "2026-12-27",
            "Laboratorios = DatherX Códice publicado",
            "DatherX Códice se publica en https://datherx.github.io/codice/ con 16 ejercicios interactivos de Informática Nivel 1. Laboratorios entra al menú como sexta entrada, la portada deja de decir «en construcción», las prácticas relacionadas enlazan a Códice y el respaldo general incluye, si existe, el avance de Códice (clave datherx_codice_v1). Informática sigue declarada en construcción en su mapa.",
        ),
        (
            "2026-12-26",
            "Reorganización D-013 y buscador en portada",
            "El menú principal queda en Inicio, Aprender, Investigar, Prácticas y Mi aprendizaje. Explorar, Wiki, Genealogía, Conexiones y Línea temporal se retiran del sitio y sus direcciones quedan como avisos con enlace. La mesa de investigación se unifica en Investigar, Laboratorios se reserva para DatherX Códice y el respaldo general pasa a versión 2 en Mi aprendizaje, aceptando también respaldos v1.",
        ),
        (
            "2026-12-25",
            "Tres materias nuevas: Astronomía, Psicología y Lengua y Literatura",
            "Academia llega a 85 fichas en 15 materias. Cada materia nueva suma una ficha de disciplina y una práctica guiada con fuentes declaradas.",
        ),
        (
            "2026-12-23",
            "Cuatro materias nuevas y piloto de Informática publicado",
            "Se añaden Historia, Filosofía, Arquitectura y Economía (79 fichas en 12 materias). Se publican los bloques A–D del piloto de Informática (53 fichas), la auditoría de escritorio CS2023 y la portada por disciplinas. La página Visión se retira del sitio y queda como documento interno.",
        ),
        (
            "2026-12-20",
            "Identidad ónix y oro, y enlaces al ecosistema",
            "Academia adopta la paleta ónix y oro, fuentes locales Space Grotesk e Inter y enlaces al Portal DatherX, DatherX OS y MONARCA. El sitio se mantiene estático y sin dependencias externas en tiempo de ejecución.",
        ),
        (
            "2026-12-17",
            "Materias escolares reales y mesa de trabajo local",
            "Las disciplinas pasan a ocho materias escolares reales (Metodología, Matemáticas, Física, Química, Biología, Ciencias de la Salud, Música e Informática). Se publica el flujo guiado de tema a investigación y borrador propuesto.",
        ),
        (
            "2026-12-16",
            "Academy sin conexión en la ISO de DatherX OS 0.4.0",
            "La ISO «Obsidiana» incluye Academy para leer sin red. Se añaden las fichas de escalas mayores y menores y la práctica de velocidad de disolución.",
        ),
        (
            "2026-12-15",
            "Validación de enlaces, metadatos y lectura",
            "Se suman metadatos sociales, validación de enlaces internos, estilo de impresión/PDF, índice en cada ficha y búsqueda dentro de las disciplinas.",
        ),
        (
            "2026-12-14",
            "Modelo de grafo y prácticas cotidianas",
            "Las fichas estrenan identificadores estables y relaciones tipadas; se añaden prácticas guiadas de matemáticas, física, biología y salud.",
        ),
        (
            "2026-12-13",
            "Primera especificación de Academia",
            "Se define la visión de conocimiento abierto y verificable, las fichas con fuentes y límites, el generador estático y la ausencia de backend, cuentas y rastreo.",
        ),
    ]
    items_html = "".join(
        f'<li class="lt-item">'
        f'<div class="lt-fecha">{html.escape(fecha)}</div>'
        f'<div class="lt-cuerpo"><h2>{html.escape(titulo)}</h2><p>{html.escape(texto)}</p></div>'
        f'</li>'
        for fecha, titulo, texto in hitos
    )
    cuerpo = f"""
<section class="cabecera-seccion">
  <div class="env">
    <div class="rotulo">Cambios curados</div>
    <h1>Hitos del sitio, no de cada artículo</h1>
    <p>Esta página reúne los cambios importantes de DatherX Academia con su fecha. La fecha de revisión de cada ficha sigue en sus metadatos y el detalle de cada cambio vive en el historial de Git.</p>
    <nav class="subnav" aria-label="Secciones de cambios">
      <a href="#hitos">Hitos</a>
      <a href="#como-leer">Cómo leer esta lista</a>
    </nav>
  </div>
</section>

<section id="hitos">
  <div class="env">
    <p class="titulo">Hitos</p>
    <h2>Lo que cambió en el sitio</h2>
    <p class="parrafo">Solo se listan hitos verificables del repositorio. No es un diario de cada edición ni una certificación de calidad.</p>
    <ol class="linea-tiempo">
      {items_html}
    </ol>
    <p class="muted" style="margin-top:20px">Historial completo: <a class="enlace" href="https://github.com/datherx/datherx/commits/main" rel="noopener noreferrer">commits de datherx/datherx</a>.</p>
  </div>
</section>

<section id="como-leer">
  <div class="env">
    <p class="titulo">Cómo leer esta lista</p>
    <h2>Hitos curados, no fechas automáticas</h2>
    <div class="dos">
      <div class="bloque">
        <h3>Qué incluye</h3>
        <ul>
          <li>Materias, fichas o secciones nuevas relevantes.</li>
          <li>Cambios de navegación, privacidad o formato.</li>
          <li>Hitos de publicación del ecosistema que afectan a Academia.</li>
        </ul>
      </div>
      <div class="bloque oro">
        <h3>Qué no incluye</h3>
        <ul>
          <li>Cada corrección menor de texto.</li>
          <li>El detalle por artículo: está en cada ficha y en Git.</li>
          <li>Una garantía de que el contenido esté actualizado hoy.</li>
        </ul>
        <p style="margin:14px 0 0"><a class="enlace" href="investigar-y-verificar.html">Cómo investigar y verificar →</a></p>
      </div>
    </div>
  </div>
</section>
"""
    return envolver_pagina(
        titulo="Cambios curados — DatherX Academia",
        descripcion="Hitos curados de DatherX Academia: materias, reorganización del sitio, publicación y decisiones con fecha verificable.",
        canonical_rel="academia/cambios.html",
        cuerpo_html=cuerpo,
    )


def render_mi_aprendizaje(fichas: list[dict[str, Any]]) -> str:
    catalogo_min = [
        {
            "slug": str(f["meta"]["slug"]),
            "titulo": str(f["meta"]["titulo"]),
            "disciplina": str(f["meta"]["disciplina"]),
            "tipo": str(f["meta"]["tipo"]),
            "nivel": str(f["meta"]["nivel"]),
        }
        for f in fichas
    ]

    cuerpo = f"""
<section class="cabecera-seccion">
  <div class="env">
    <div class="rotulo">Mi aprendizaje</div>
    <h1>Tu recorrido, guardado solo en tu navegador</h1>
    <p>Aquí se reúnen las marcas de progreso, las investigaciones, los registros de práctica, las rutas, las notas y los borradores guardados en este dispositivo. No hay cuentas, no hay servidores y no se sincroniza entre dispositivos. Si quieres conservarlo, exporta el respaldo.</p>
    <nav class="subnav" aria-label="Secciones de mi aprendizaje">
      <a href="#resumen">Resumen</a>
      <a href="#progreso">Progreso por disciplina</a>
      <a href="#investigaciones">Investigaciones</a>
      <a href="#practicas">Prácticas</a>
      <a href="#investigar-local">Investigación local</a>
      <a href="#respaldo">Respaldo</a>
    </nav>
  </div>
</section>

<section id="resumen">
  <div class="env">
    <p class="titulo">Resumen</p>
    <h2>Qué tienes guardado</h2>
    <div id="resumen-personal" class="cuadricula">
      <div class="tarjeta"><div class="rotulo">Artículos con progreso</div><p class="stat-num" id="stat-articulos">0</p></div>
      <div class="tarjeta"><div class="rotulo">Investigaciones</div><p class="stat-num" id="stat-investigaciones">0</p></div>
      <div class="tarjeta"><div class="rotulo">Prácticas</div><p class="stat-num" id="stat-laboratorios">0</p></div>
      <div class="tarjeta"><div class="rotulo">Rutas guardadas</div><p class="stat-num" id="stat-rutas">0</p></div>
      <div class="tarjeta"><div class="rotulo">Notas y borradores</div><p class="stat-num" id="stat-wiki">0</p></div>
    </div>
    <p id="resumen-vacio" class="estado-vacio" style="margin-top:20px">Todavía no hay datos guardados en este navegador. Abre un artículo y usa «Mi cuaderno local», registra una investigación o una práctica, o trabaja en la <a class="enlace" href="investigar.html#mesa-investigacion">mesa de investigación</a>.</p>
    <div class="nota" style="margin-top:20px">
      <strong>Sin JavaScript no hay panel.</strong> El contenido de Academia se lee igual, pero este resumen y los cuadernos necesitan JavaScript porque viven en <code>localStorage</code>. No se envía nada a internet.
    </div>
  </div>
</section>

<section id="progreso">
  <div class="env">
    <p class="titulo">Progreso por disciplina</p>
    <h2>Tu árbol personal</h2>
    <p class="parrafo">Se construye con las marcas que guardaste en cada artículo. No es una evaluación ni una puntuación de comprensión: es un registro de lo que tú declaraste.</p>
    <div id="progreso-disciplinas" class="progreso-disciplinas"></div>
    <div id="lista-progreso" class="lista-investigaciones"></div>
  </div>
</section>

<section id="investigaciones">
  <div class="env">
    <p class="titulo">Investigaciones</p>
    <h2>Preguntas que estás trabajando</h2>
    <div id="lista-investigaciones-personal" class="lista-investigaciones"></div>
  </div>
</section>

<section id="practicas">
  <div class="env">
    <p class="titulo">Prácticas</p>
    <h2>Prácticas que registraste</h2>
    <div id="lista-laboratorios-personal" class="lista-investigaciones"></div>
    <p style="margin-top:18px"><a class="boton secundario chico" href="practicas.html#cuaderno-practicas">Abrir cuaderno de prácticas</a></p>
  </div>
</section>

<section id="investigar-local">
  <div class="env">
    <p class="titulo">Investigación local</p>
    <h2>Notas y borradores de artículo</h2>
    <p class="parrafo">Lo que guardaste en la mesa de investigación. Son notas y borradores locales: no se publican ni se envían a ningún servidor.</p>
    <div id="lista-wiki-personal" class="lista-investigaciones"></div>
    <p style="margin-top:18px"><a class="boton secundario chico" href="investigar.html#mesa-investigacion">Abrir mesa de investigación</a></p>
  </div>
</section>

<section id="respaldo">
  <div class="env">
    <p class="titulo">Respaldo</p>
    <h2>Exportar, importar o borrar</h2>
    <p class="parrafo">El respaldo es un JSON legible <strong>versión 2</strong> que incluye cuaderno de artículos, investigaciones, registros de práctica, rutas, notas libres, borradores de artículo y, si existe, el avance de DatherX Códice (<code>datherx_codice_v1</code>). También acepta respaldos versión 1. Guárdalo en un lugar seguro: contiene tus notas, no tus contraseñas. Es el único punto de respaldo general de Academia.</p>
    <div class="acciones">
      <button id="btn-exportar-todo" class="boton" type="button">Exportar todo (JSON)</button>
      <button id="btn-importar-todo" class="boton secundario" type="button">Importar respaldo</button>
      <input id="input-importar-todo" type="file" accept="application/json,.json" class="oculto">
      <button id="btn-borrar-todo" class="boton secundario" type="button">Borrar todo</button>
    </div>
    <p id="estado-respaldo" class="estado-guardado" aria-live="polite"></p>
    <div class="nota" style="margin-top:18px">
      <strong>Qué se guarda y dónde.</strong> Claves de <code>localStorage</code>: <code>datherx_academy_cuaderno_v1</code>, <code>datherx_academy_investigaciones_v1</code>, <code>datherx_academy_laboratorios_v1</code>, <code>datherx_academy_rutas_v1</code>, <code>datherx_academia_wiki_notas_v1</code> y <code>datherx_academia_wiki_borradores_v1</code>. El avance de <a class="enlace" href="https://datherx.github.io/codice/">DatherX Códice</a> vive aparte, en <code>datherx_codice_v1</code>: el respaldo lo incluye y lo restaura, y «Borrar todo» también lo elimina. Códice conserva además su propia exportación e importación JSON dentro de la app. Si borras los datos del sitio, todo se pierde: exporta antes de limpiar el navegador.
    </div>
  </div>
</section>

<script type="application/json" id="datos-catalogo">{_json_para_script(catalogo_min)}</script>
"""
    return envolver_pagina(
        titulo="Mi aprendizaje — DatherX Academia",
        descripcion="Panel local de DatherX Academia: progreso, investigaciones, prácticas, notas y borradores, con respaldo único en JSON, sin cuentas ni sincronización.",
        canonical_rel="academia/mi-aprendizaje.html",
        cuerpo_html=cuerpo,
        activo="mi-aprendizaje",
    )


def construir_experiencias(fichas: list[dict[str, Any]]) -> dict[str, Any]:
    experiencias: list[dict[str, Any]] = []
    practicas: list[dict[str, Any]] = []
    for f in fichas:
        m = f["meta"]
        tipo = str(m.get("tipo", ""))
        ruta_rel = f["archivo"].relative_to(RAIZ).as_posix()
        base = {
            "id": m.get("id", m["slug"]),
            "slug": m["slug"],
            "titulo": m["titulo"],
            "disciplina": m["disciplina"],
            "tema": m["tema"],
            "nivel": m["nivel"],
            "estado": m["estado"],
            "resumen": m["resumen"],
            "fundamentos": m.get("fundamentos", []),
            "relaciones": normalizar_relaciones(m),
            "fuente": f"https://github.com/datherx/datherx/blob/main/{ruta_rel}",
            "ruta": f"academia/{m['slug']}.html",
        }
        if tipo == "caso":
            commit = str(m.get("commit", ""))
            item = dict(base)
            item.update({
                "proyecto": m.get("proyecto", ""),
                "version": m.get("version", ""),
                "commit": commit,
                "commit_url": f"https://github.com/datherx/datherx/commit/{commit}" if commit else "",
            })
            experiencias.append(item)
        elif tipo == "practica":
            practicas.append(base)

    return {
        "version": 1,
        "generado_desde": "academy/fichas/**/*.md",
        "nota": "Solo incluye experiencias y prácticas declaradas en las fichas. No inventa decisiones, resultados ni relaciones.",
        "experiencias": experiencias,
        "practicas": practicas,
    }


def render_ficha(ficha: dict[str, Any], mapa_slugs: dict[str, dict[str, Any]]) -> str:
    meta = ficha["meta"]
    slug = meta["slug"]
    tipo = meta["tipo"]
    estado = meta["estado"]
    nivel = meta["nivel"]

    ruta_rel = ficha["archivo"].relative_to(RAIZ).as_posix()
    url_fuente = f"https://github.com/datherx/datherx/blob/main/{ruta_rel}"
    url_historial = f"https://github.com/datherx/datherx/commits/main/{ruta_rel}"
    mapa_meta = {str(s): f["meta"] for s, f in mapa_slugs.items()}
    requiere = calcular_requiere(mapa_meta)
    ruta = ruta_hasta(str(slug), mapa_meta, requiere)
    pasos_ruta_html: list[str] = []
    for paso_slug in ruta:
        paso_meta = mapa_meta.get(paso_slug, {})
        paso_titulo = html.escape(str(paso_meta.get("titulo", paso_slug)))
        if paso_slug == slug:
            pasos_ruta_html.append(
                f'<li aria-current="step"><strong>{paso_titulo}</strong> <span class="muted">(este artículo)</span></li>'
            )
        else:
            pasos_ruta_html.append(
                f'<li><a class="enlace" href="{html.escape(paso_slug, quote=True)}.html">{paso_titulo}</a></li>'
            )
    if len(ruta) > 1:
        ruta_html = (
            '<div class="caja-lateral"><h3>Ruta sugerida</h3>'
            '<p style="margin:0 0 10px;color:var(--gris);font-size:13px">Orden calculado con los prerrequisitos declarados. Es una guía, no un bloqueo.</p>'
            f'<ol class="ruta-pasos">{"".join(pasos_ruta_html)}</ol>'
            '<p class="caja-pie"><a class="enlace" href="aprender.html">Abrir guía de aprendizaje →</a></p></div>'
        )
    else:
        ruta_html = (
            '<div class="caja-lateral"><h3>Ruta sugerida</h3>'
            '<p style="margin:0 0 10px;color:var(--gris);font-size:13px">Sin prerrequisitos declarados: puedes entrar directo. Si quieres una ruta con fundamentos, usa la guía.</p>'
            '<p class="caja-pie"><a class="enlace" href="aprender.html">Abrir guía de aprendizaje →</a></p></div>'
        )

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
    extras_meta.append(
        f'<div class="meta-item"><span>Procedencia</span><strong><a class="enlace" href="{url_fuente}" rel="noopener noreferrer">{html.escape(ruta_rel)}</a></strong></div>'
    )
    extras_meta.append(
        f'<div class="meta-item"><span>Historial</span><strong><a class="enlace" href="{url_historial}" rel="noopener noreferrer">Cambios en Git</a></strong></div>'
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
                partes_c.append('<p class="caja-sub">Este artículo enlaza a</p>')
            partes_c.append(f'<ul class="lista-relaciones">{"".join(items_c)}</ul>')
        if entrantes:
            items_e = [
                f'<li><span class="rel-tipo">{html.escape(et)}</span> '
                f'<a class="enlace" href="{html.escape(otro_slug, quote=True)}.html">{html.escape(titulo)}</a></li>'
                for otro_slug, titulo, et in entrantes
            ]
            if rels:
                partes_c.append('<p class="caja-sub">Enlazan a este artículo</p>')
            partes_c.append(f'<ul class="lista-relaciones">{"".join(items_e)}</ul>')
        conexiones_html = (
            '<div class="caja-lateral"><h3>Relaciones del artículo</h3>'
            + "".join(partes_c)
            + "</div>"
        )

    secciones_ficha = encabezados_h2(ficha["cuerpo"])
    indice_ficha = ""
    if len(secciones_ficha) >= 2:
        items_indice = "".join(
            f'<li><a href="#{html.escape(ancla, quote=True)}">{html.escape(titulo_sec)}</a></li>'
            for ancla, titulo_sec in secciones_ficha
        )
        indice_ficha = (
            '<nav class="indice-ficha" aria-label="Contenido del artículo">'
            '<h2>En este artículo</h2>'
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
        + f'          <a href="index.html#{disc_anchor}">Más artículos de {disciplina_esc}</a>\n'
        + '          <a href="aprender.html">Guía de aprendizaje</a>\n'
        + '          <a href="practicas.html">Prácticas</a>\n'
        + '          <a href="como-usar-academy.html">Cómo usar Academia</a>\n'
        + '          <button class="boton secundario chico oculto" type="button" data-imprimir>Imprimir o guardar PDF</button>\n'
        + '        </div>\n'
        + '      </nav>'
    )

    cuerpo_render = md_a_html(ficha["cuerpo"])
    cuerpo = f"""
<div class="cabecera-ficha">
  <div class="env">
    <div class="migas"><a href="index.html">Academia</a> / <a href="index.html#{disc_anchor}">{disciplina_esc}</a> / {html.escape(str(meta['tema']))}</div>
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

      {ruta_html}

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
        titulo=f"{meta['titulo']} — DatherX Academia",
        descripcion=str(meta["resumen"]),
        canonical_rel=f"academia/{slug}.html",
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


def encabezados_por_nivel(md: str, niveles: tuple[int, ...] = (2, 3)) -> list[tuple[int, str, str]]:
    usados: dict[str, int] = {}
    salida: list[tuple[int, str, str]] = []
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
        nivel = len(m.group(1))
        texto = m.group(2).strip()
        ancla = id_encabezado(texto, usados)
        if nivel in niveles:
            salida.append((nivel, ancla, texto))
    return salida


def _documento_intro_y_toc(
    md_cuerpo: str,
) -> tuple[str, list[tuple[int, str, str]]]:
    secciones = encabezados_por_nivel(md_cuerpo, (2, 3))
    items: list[str] = []
    for nivel, ancla, titulo_sec in secciones:
        texto = html.escape(titulo_sec)
        items.append(
            f'<li class="nivel-{nivel}"><a href="#{html.escape(ancla, quote=True)}">{texto}</a></li>'
        )
    return "".join(items), secciones


def _con_punto(texto: str) -> str:
    t = texto.strip()
    if not t:
        return t
    return t if t.endswith((".", "!", "?", ":")) else t + "."


def render_portada(fichas: list[dict[str, Any]]) -> str:
    disciplinas = sorted({str(f["meta"]["disciplina"]) for f in fichas}, key=orden_disciplina)
    guia = next((f["meta"]["slug"] for f in fichas if f["meta"]["slug"] == "como-usar-academy"), None)
    ruta = next((f["meta"]["slug"] for f in fichas if f["meta"]["slug"] == "ruta-de-entrada"), None)
    enlaces_inicio: list[str] = []
    if ruta:
        enlaces_inicio.append(
            f'<a class="enlace" href="{html.escape(ruta, quote=True)}.html">Ruta sugerida (opcional) →</a>'
        )
    if guia:
        enlaces_inicio.append(
            f'<a class="enlace" href="{html.escape(guia, quote=True)}.html">Cómo usar Academia sin perderte →</a>'
        )
    enlace_guia = (
        f'    <p style="margin:18px 0 0;color:var(--gris);font-size:14.5px">\n'
        f'      ¿Primera vez aquí? {" · ".join(enlaces_inicio)}\n'
        f"    </p>\n"
        if enlaces_inicio
        else ""
    )
    # conteos de transparencia
    por_estado: dict[str, int] = {}
    por_tipo: dict[str, int] = {}
    for f in fichas:
        e = str(f["meta"]["estado"])
        t = str(f["meta"]["tipo"])
        por_estado[e] = por_estado.get(e, 0) + 1
        por_tipo[t] = por_tipo.get(t, 0) + 1
    chips_estado = " ".join(
        f'<span class="badge estado-{html.escape(k)}">{html.escape(ESTADOS_VALIDOS[k])}: {v}</span>'
        for k, v in sorted(por_estado.items())
    )

    # rutas sugeridas (opcionales) desde prerequisitos
    mapa = {str(f["meta"]["slug"]): f for f in fichas}
    prereqs: list[tuple[str, str]] = []
    for f in fichas:
        for rel in normalizar_relaciones(f["meta"]):
            if rel["tipo"] == "prerrequisito":
                o = str(f["meta"]["slug"])
                d = rel["destino"]
                prereqs.append((d, o))  # destino antes de origen
    destinos = {d for d, _ in prereqs}
    origenes = {o for _, o in prereqs}
    inicios = sorted(d for d in destinos if d not in origenes)
    rutas_html = []
    vistos: set[tuple[str, ...]] = set()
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
            for slug in cadena:
                titulo = html.escape(str(mapa.get(slug, {}).get("meta", {}).get("titulo", slug)))
                eslabones.append(f'<a class="enlace" href="{html.escape(slug, quote=True)}.html">{titulo}</a>')
            rutas_html.append("<li>" + ' <span class="rel-flecha" aria-hidden="true">&rarr;</span> '.join(eslabones) + "</li>")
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
        <p class="muted" style="margin:0">en el <a class="enlace" href="grafo.json">grafo público</a></p>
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

    bloques_disc = [
        tarjeta_disciplina(d, sum(1 for f in fichas if f["meta"]["disciplina"] == d))
        for d in disciplinas
    ]

    indice_portada = construir_indice_portada(fichas)
    opciones_buscador = '<option value="">Todas las disciplinas</option>' + "".join(
        f'<option value="{html.escape(d, quote=True)}">{html.escape(d)}</option>' for d in disciplinas
    )

    cuerpo = f"""
<div class="hero">
  <div class="env">
    <div class="kicker">DatherX Academia · conocimiento abierto y verificable</div>
    <h1>Aprender para comprender. Construir para descubrir. <em>Descubrir para volver a aprender.</em></h1>
    <p class="ciclo-lema">Aprender <span>→</span> Comprender <span>→</span> Construir <span>→</span> Descubrir <span>→</span> <em>Aprender</em></p>
    <p class="entrada">
      Fichas verificables, casos reales de DatherX y conexiones entre disciplinas.
      <strong>No es un curso</strong> y no hay ruta obligatoria: entra por cualquier ficha, mira sus fuentes y sus límites.
      Sin cuentas, sin rastreo y sin depender de inteligencia artificial.
    </p>
    <div class="acciones">
      <a class="boton" href="#buscador">Buscar una ficha</a>
      <a class="boton secundario" href="#disciplinas">Explorar por disciplina</a>
    </div>
{enlace_guia}
    <div class="insignias" style="margin-top:18px">
      <span class="badge oro">{len(fichas)} fichas</span>
      {chips_estado}
      <span class="badge">Sin backend · sin cuentas · HTML estático</span>
    </div>
  </div>
</div>

<section id="buscador">
  <div class="env">
    <p class="titulo">Buscar</p>
    <h2>Encuentra una ficha por tema o disciplina.</h2>
    <p class="parrafo">Un solo buscador sobre las {len(fichas)} fichas. Filtra por texto y disciplina; los resultados se calculan en tu navegador y no salen de esta página. Sin JavaScript, entra por las <a class="enlace" href="#disciplinas">disciplinas</a>.</p>
    <div id="buscador-controles" class="controles oculto">
      <label class="controles-busqueda">Buscar por título, tema, resumen o fundamento
        <input id="buscador-fichas" type="search" autocomplete="off" placeholder="Ej. corazón, densidad, kernel, evidencia...">
      </label>
      <label>Disciplina
        <select id="buscador-disciplina">{opciones_buscador}</select>
      </label>
      <div id="buscador-contador" class="contador" aria-live="polite">{len(fichas)} fichas</div>
      <button id="btn-limpiar-buscador" class="boton secundario chico" type="button">Limpiar</button>
      <span class="controles-ayuda">Atajo: pulsa <kbd>/</kbd> para buscar; <kbd>Esc</kbd> limpia el texto.</span>
    </div>
    <p id="buscador-vacio" class="estado-vacio oculto" role="status">No hay fichas que coincidan con esa búsqueda. Prueba con otra palabra o cambia de disciplina.</p>
    <div id="buscador-resultados" class="rejilla" aria-live="polite"></div>
    <p id="buscador-ayuda" class="muted">Escribe una palabra o elige una disciplina para ver resultados.</p>
    <noscript><p class="nota">El buscador necesita JavaScript. Las disciplinas de abajo listan todas las fichas y cada una se lee completa sin JavaScript.</p></noscript>
    <script type="application/json" id="indice-busqueda" data-src="indice-busqueda.json"></script>
  </div>
</section>

<section id="disciplinas">
  <div class="env">
    <p class="titulo">Disciplinas</p>
    <h2>Elige por dónde entrar.</h2>
    <p class="parrafo">{len(fichas)} fichas en {len(disciplinas)} disciplinas. Cada tarjeta presenta un área y su definición; al abrirla verás todas sus fichas con su tipo, nivel, estado, fuentes y límites. No necesitas saber programación ni conocer DatherX para empezar por cualquiera.</p>

    <div class="rejilla-disciplinas">
{chr(10).join(bloques_disc)}
    </div>
    {stats_html}
    {bloque_rutas}

    <div class="nota" style="margin-top:22px">
      <strong>Laboratorios · DatherX Códice ya está publicado.</strong> 16 ejercicios interactivos de Informática Nivel 1 para practicar en el navegador, sin cuentas ni backend. La web publicada necesita internet para abrirse; para uso sin conexión, descarga el repositorio y ejecuta <code>./serve.sh</code>. <a class="enlace" href="https://datherx.github.io/codice/">Abrir Códice →</a> · <a class="enlace" href="laboratorios.html">Qué incluye</a> · <a class="enlace" href="practicas.html">Prácticas guiadas</a>
    </div>

    <div id="cuaderno-resumen" class="nota oculto" style="margin-top:22px">
      <div class="rotulo">Tu cuaderno local</div>
      <p id="cuaderno-conteo" style="margin:0 0 8px"></p>
      <a class="enlace" href="mi-aprendizaje.html">Abrir Mi aprendizaje y el respaldo →</a>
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
        <h3>No hay un único camino.</h3>
        <ul>
          <li>Puedes empezar por cualquier disciplina o ficha y cambiar de rumbo cuando quieras.</li>
          <li>Las relaciones muestran semejanzas y también <strong>dónde dejan de aplicar</strong>.</li>
          <li>Cada ficha declara su estado real: <em>Verificado</em>, <em>Experiencia</em>, <em>Simulación</em> o <em>Propuesta</em>.</li>
        </ul>
      </div>
      <div class="bloque">
        <div class="rotulo">Transparencia</div>
        <h3>Útil sin IA, sin cuentas y sin rastreo.</h3>
        <ul>
          <li>Todo el contenido se lee en HTML estático, sin JavaScript obligatorio.</li>
          <li>La privacidad y la ausencia de backend se mantienen en todo el sitio: sin cuentas ni rastreo.</li>
          <li>Los datos del conocimiento son públicos: <a class="enlace" href="grafo.json">grafo.json</a> · <a class="enlace" href="catalogo.json">catalogo.json</a> · <a class="enlace" href="indice.json">indice.json</a>.</li>
        </ul>
      </div>
    </div>
  </div>
</section>
"""
    return envolver_pagina(
        titulo="DatherX Academia — Aprender, comprender y construir",
        descripcion="Entorno abierto de aprendizaje, casos de estudio verificables de DatherX y conexiones interdisciplinarias con límites explícitos.",
        canonical_rel="academia/index.html",
        cuerpo_html=cuerpo,
        activo="academy",
    )


STUBS_RETIRADOS = {
    "explorar.html": {
        "destino": "index.html",
        "titulo": "Explorar se retiró",
        "texto": "El catálogo completo ahora vive en Inicio, con un buscador único por texto y disciplina y el listado por disciplinas.",
        "enlace": "index.html",
        "enlace_texto": "Ir a Inicio",
        "extra": ("index.html#buscador", "Buscar fichas"),
        "canonical": None,
    },
    "wiki.html": {
        "destino": "index.html",
        "titulo": "Wiki se retiró",
        "texto": "La mesa de trabajo de la Wiki ahora forma parte de Investigar: ahí están el editor de investigaciones, las notas libres, los borradores de artículo y la descarga en Markdown.",
        "enlace": "investigar.html#mesa-investigacion",
        "enlace_texto": "Ir a la mesa de investigación",
        "extra": ("index.html", "Ir a Inicio"),
        "canonical": None,
    },
    "genealogia.html": {
        "destino": "aprender.html",
        "titulo": "Genealogía se retiró",
        "texto": "Las relaciones entre fichas siguen declaradas en el grafo público y las rutas sugeridas se calculan en Aprender. Esta vista ya no forma parte del sitio.",
        "enlace": "aprender.html",
        "enlace_texto": "Ir a Aprender",
        "extra": ("index.html#buscador", "Buscar fichas"),
        "canonical": None,
    },
    "conexiones.html": {
        "destino": "index.html",
        "titulo": "Conexiones se retiró",
        "texto": "Las relaciones entre fichas siguen visibles en cada artículo y en el grafo público; el catálogo se consulta desde el buscador de Inicio.",
        "enlace": "index.html",
        "enlace_texto": "Ir a Inicio",
        "extra": ("grafo.json", "Ver grafo.json"),
        "canonical": None,
    },
    "linea-temporal.html": {
        "destino": "cambios.html",
        "titulo": "Línea temporal se retiró",
        "texto": "Los hitos del sitio ahora se cuentan a mano en Cambios curados, sin fechas automáticas ni listado por artículo.",
        "enlace": "cambios.html",
        "enlace_texto": "Ir a Cambios curados",
        "extra": ("index.html", "Ir a Inicio"),
        "canonical": None,
    },
}


def render_redireccion(destino: str) -> str:
    """Página de redirección desde /datherx/academy/ a /datherx/academia/."""
    canonical = f"{BASE_PUBLICA}/academia/" + ("" if destino == "index.html" else destino)
    rel = "../academia/" + ("" if destino == "index.html" else destino)
    canonical_attr = html.escape(canonical, quote=True)
    rel_attr = html.escape(rel, quote=True)
    return f"""<!DOCTYPE html>
<html lang="es-MX">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DatherX Academia se mudó</title>
<meta name="description" content="Redirección a la nueva dirección de DatherX Academia en /datherx/academia/.">
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{canonical_attr}">
<meta http-equiv="refresh" content="0; url={rel_attr}">
<script>location.replace("{rel_attr}" + location.search + location.hash);</script>
</head>
<body>
<h1>DatherX Academia se mudó</h1>
<p>La nueva dirección es <a href="{rel_attr}">{canonical_attr}</a>.</p>
</body>
</html>
"""


def render_estub(nombre: str, datos: dict[str, Any]) -> str:
    destino = str(datos["destino"])
    canonical = f"{BASE_PUBLICA}/academia/" + ("" if destino == "index.html" else destino)
    extra_html = ""
    if datos.get("extra"):
        href_extra, texto_extra = datos["extra"]
        extra_html = f' <a class="enlace" href="{html.escape(href_extra, quote=True)}">{html.escape(texto_extra)}</a>'
    titulo_esc = html.escape(str(datos["titulo"]))
    cuerpo = f"""
<section class="cabecera-seccion">
  <div class="env">
    <div class="rotulo">Dirección retirada</div>
    <h1>{titulo_esc}</h1>
    <p>{html.escape(str(datos["texto"]))}</p>
    <div class="acciones">
      <a class="boton" href="{html.escape(str(datos["enlace"]), quote=True)}">{html.escape(str(datos["enlace_texto"]))}</a>
      {extra_html}
    </div>
    <p class="muted" style="margin-top:18px">Esta dirección ya no forma parte del menú de DatherX Academia. Se conserva solo para avisar a quien llegue desde un enlace antiguo.</p>
  </div>
</section>
"""
    pagina = envolver_pagina(
        titulo=f"{datos['titulo']} — DatherX Academia",
        descripcion=f"Aviso de dirección retirada: {datos['texto']}",
        canonical_rel=f"academia/{nombre}",
        cuerpo_html=cuerpo,
        activo="",
        robots="noindex, follow",
        canonical_override=canonical,
    )
    if nombre == "wiki.html":
        # Anclas antiguas de la Wiki: si el navegador trae hash, llevar a la mesa unificada.
        pagina = pagina.replace(
            "</body>",
            "<script>if(location.hash)location.replace('investigar.html#mesa-investigacion');</script>\n</body>",
            1,
        )
    return pagina


def render_404() -> str:
    """Página 404 propia de Academia.

    GitHub Pages la sirve en cualquier ruta inexistente bajo /datherx/ mediante
    web/404.html, que delega aquí para las rutas de Academia. Usa rutas
    absolutas para funcionar en rutas anidadas y tras reemplazar el documento.
    Sin canonical, sin scripts y con noindex; se enlaza con academy.css.
    """
    return """<!DOCTYPE html>
<html lang="es-MX">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<title>Página no encontrada — DatherX Academia</title>
<meta name="description" content="La página que buscas no existe en DatherX Academia. Vuelve al inicio para explorar las fichas, prácticas y laboratorios.">
<meta name="theme-color" content="#0B0B0C">
<meta name="robots" content="noindex">
<link rel="icon" href="/datherx/assets/isotipo.svg" type="image/svg+xml">
<link rel="icon" href="/datherx/assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="preload" href="/datherx/assets/fuentes/SpaceGrotesk-Medium.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/datherx/assets/fuentes/Inter-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/datherx/academia/academy.css">
</head>
<body class="pagina-404">
<main id="contenido" class="error-404" aria-labelledby="error-titulo">
  <div class="error-404-caja">
    <a class="error-404-marca" href="/datherx/academia/" aria-label="DatherX Academia, volver al inicio">
      <img src="/datherx/assets/isotipo.svg" alt="" width="40" height="40">
      <span class="error-404-marca-texto">
        <span class="error-404-nombre">Dather<b>X</b></span>
        <span class="error-404-sub">Academia</span>
      </span>
    </a>
    <p class="error-404-rotulo">Error 404 · ficha extraviada</p>
    <p class="error-404-codigo" aria-hidden="true">404</p>
    <h1 id="error-titulo">Esta ficha <em>todavía no existe.</em></h1>
    <p class="error-404-texto">Puede que haya cambiado de dirección o que nunca llegara al catálogo. Vuelve al inicio para seguir explorando o entra a Prácticas y Laboratorios para aprender haciendo.</p>
    <div class="error-404-acciones">
      <a class="boton" href="/datherx/academia/">Volver a Academia</a>
      <a class="boton secundario" href="/datherx/academia/practicas.html">Explorar prácticas</a>
    </div>
    <nav class="error-404-enlaces" aria-label="Secciones de Academia">
      <a href="/datherx/academia/aprender.html">Aprender</a>
      <a href="/datherx/academia/investigar.html">Investigar</a>
      <a href="/datherx/academia/practicas.html">Prácticas</a>
      <a href="/datherx/academia/laboratorios.html">Laboratorios</a>
      <a href="/datherx/academia/cambios.html">Cambios curados</a>
    </nav>
    <nav class="error-404-ecosistema" aria-label="Ecosistema DatherX">
      <a href="/datherx/">DatherX OS</a>
      <span aria-hidden="true">·</span>
      <a href="https://datherx.github.io/">Portal DatherX</a>
      <span aria-hidden="true">·</span>
      <a href="https://datherx.github.io/monarca/">MONARCA</a>
      <span aria-hidden="true">·</span>
      <a href="https://datherx.github.io/codice/">DatherX Códice</a>
    </nav>
    <p class="error-404-pie">DatherX Academia · Sin cookies, sin cuentas, sin rastreo</p>
  </div>
</main>
</body>
</html>
"""


def actualizar_sitemap(slugs: list[str], fecha_def: str, disciplinas: list[str] | None = None) -> str:
    urls_existentes: list[tuple[str, str, str, str]] = []
    if SITEMAP_PATH.exists():
        raw = SITEMAP_PATH.read_text(encoding="utf-8")
        for m in re.finditer(
            r"<url>\s*<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>\s*<changefreq>([^<]+)</changefreq>\s*<priority>([^<]+)</priority>\s*</url>",
            raw,
            re.DOTALL,
        ):
            loc, lastmod, freq, prio = (g.strip() for g in m.groups())
            if "/academy/" not in loc and "/academia/" not in loc:
                urls_existentes.append((loc, lastmod, freq, prio))

    if not urls_existentes:
        urls_existentes.append((f"{BASE_PUBLICA}/", fecha_def, "weekly", "1.0"))

    urls_existentes.append((f"{BASE_PUBLICA}/academia/", fecha_def, "weekly", "0.9"))
    fijas = [
        ("aprender.html", "monthly", "0.8"),
        ("investigar.html", "monthly", "0.7"),
        ("practicas.html", "monthly", "0.8"),
        ("cambios.html", "monthly", "0.6"),
        ("laboratorios.html", "monthly", "0.5"),
        ("mi-aprendizaje.html", "monthly", "0.6"),
    ]
    for ruta, freq, prio in fijas:
        urls_existentes.append((f"{BASE_PUBLICA}/academia/{ruta}", fecha_def, freq, prio))
    for disc in sorted(disciplinas or [], key=orden_disciplina):
        urls_existentes.append((f"{BASE_PUBLICA}/academia/{pagina_disciplina(disc)}", fecha_def, "monthly", "0.8"))
    for slug, fecha in slugs:
        urls_existentes.append((f"{BASE_PUBLICA}/academia/{slug}.html", fecha, "monthly", "0.7"))

    vistos_url: set[str] = set()
    unicas: list[tuple[str, str, str, str]] = []
    for item in urls_existentes:
        if item[0] in vistos_url:
            continue
        vistos_url.add(item[0])
        unicas.append(item)
    urls_existentes = unicas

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
    ids_vistos: dict[str, Path] = {}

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
            id_art = str(meta.get("id", slug))
            if id_art:
                if id_art in ids_vistos:
                    errores.append(f"{archivo}: id duplicado '{id_art}' (ya usado en {ids_vistos[id_art]})")
                ids_vistos[id_art] = archivo

        fichas.append({"meta": meta, "cuerpo": cuerpo, "archivo": archivo})

    orden_tipo = {"fundamento": 0, "caso": 1, "disciplina": 2, "conexion": 3, "practica": 4}
    fichas.sort(key=lambda f: (orden_tipo.get(str(f["meta"].get("tipo")), 99), str(f["meta"].get("slug"))))

    mapa = {str(f["meta"].get("slug")): f for f in fichas if f["meta"].get("slug")}

    # Validar enlaces internos entre fichas (relaciones/conexiones y links .html en markdown).
    paginas_disc = {pagina_disciplina(str(f["meta"].get("disciplina", ""))) for f in fichas}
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
            if base in PAGINAS_FIJAS or base in paginas_disc:
                continue
            if base.replace(".html", "") not in mapa:
                errores.append(f"{f['archivo']}: enlace interno roto a '{enlace}'")

    mapa_meta = {str(f["meta"].get("slug")): f["meta"] for f in fichas if f["meta"].get("slug")}
    requiere = calcular_requiere(mapa_meta)
    for ciclo in detectar_ciclos(requiere):
        errores.append("Ciclo de prerrequisitos: " + " → ".join(ciclo))

    return fichas, errores


def main() -> int:
    ap = argparse.ArgumentParser(description="Genera y valida DatherX Academia.")
    ap.add_argument("--check", action="store_true", help="Solo valida sin escribir archivos")
    args = ap.parse_args()

    fichas, errores = cargar_fichas()
    mapa = {str(f["meta"].get("slug")): f for f in fichas if f["meta"].get("slug")}

    for doc_path, nombre in (
        (VISION_PATH, "documento fundacional"),
    ):
        if not doc_path.exists():
            errores.append(f"No existe el {nombre} {doc_path}")
        else:
            raw = doc_path.read_text(encoding="utf-8")
            for patron, desc in PATRONES_SENSIBLES:
                if patron.search(raw):
                    errores.append(f"{doc_path}: contiene información sensible o local ({desc})")
            if len(raw.strip()) < 500:
                errores.append(f"{doc_path}: el {nombre} está casi vacío")

    if errores:
        for e in errores:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    mapa_slugs = {f["meta"]["slug"]: f for f in fichas}
    rutas = construir_rutas(fichas)
    experiencias = construir_experiencias(fichas)
    esperados: dict[Path, str] = {}
    disciplinas = sorted({str(f["meta"]["disciplina"]) for f in fichas}, key=orden_disciplina)
    esperados[SALIDA_DIR / "index.html"] = render_portada(fichas)
    for disc in disciplinas:
        esperados[SALIDA_DIR / pagina_disciplina(disc)] = render_disciplina(disc, fichas)
    # URLs retiradas: stubs noindex con enlace visible (fuera del sitemap).
    for nombre, datos in STUBS_RETIRADOS.items():
        esperados[SALIDA_DIR / nombre] = render_estub(nombre, datos)
    esperados[SALIDA_DIR / "aprender.html"] = render_aprender(fichas, rutas)
    esperados[SALIDA_DIR / "investigar.html"] = render_investigar(fichas)
    esperados[SALIDA_DIR / "practicas.html"] = render_practicas(fichas)
    esperados[SALIDA_DIR / "laboratorios.html"] = render_laboratorios(fichas)
    esperados[SALIDA_DIR / "cambios.html"] = render_cambios(fichas)
    esperados[SALIDA_DIR / "mi-aprendizaje.html"] = render_mi_aprendizaje(fichas)
    for f in fichas:
        slug = f["meta"]["slug"]
        esperados[SALIDA_DIR / f"{slug}.html"] = render_ficha(f, mapa_slugs)
    # 404 propia: web/404.html (OS) delega aquí las rutas inexistentes de Academia.
    esperados[SALIDA_DIR / "404.html"] = render_404()

    # Redirecciones desde la ruta antigua /datherx/academy/ a /datherx/academia/.
    # La 404 no se redirige desde la ruta antigua: /datherx/academy/404.html no existe.
    for ruta in [p for p in esperados if p.parent == SALIDA_DIR and p.suffix == ".html" and p.name != "404.html"]:
        esperados[REDIRECCION_DIR / ruta.name] = render_redireccion(ruta.name)

    catalogo = []
    for f in fichas:
        m = f["meta"]
        ruta_rel = f["archivo"].relative_to(RAIZ).as_posix()
        item: dict[str, Any] = {
            "id": m.get("id", m["slug"]),
            "slug": m["slug"],
            "titulo": m["titulo"],
            "tipo": m["tipo"],
            "disciplina": m["disciplina"],
            "tema": m["tema"],
            "nivel": m["nivel"],
            "estado": m["estado"],
            "fecha_revision": m["fecha_revision"],
            "resumen": m["resumen"],
            "ruta": f"academia/{m['slug']}.html",
            "fuente": f"https://github.com/datherx/datherx/blob/main/{ruta_rel}",
            "relaciones": normalizar_relaciones(m),
            "prerrequisitos": m.get("prerrequisitos", []),
            "fundamentos": m.get("fundamentos", []),
            "fuentes": m.get("fuentes", []),
            "limites": m.get("limites", []),
        }
        if m["tipo"] == "caso":
            item.update({
                "proyecto": m.get("proyecto", ""),
                "version": m.get("version", ""),
                "commit": m.get("commit", ""),
            })
        elif m["tipo"] == "conexion":
            item.update({"origen": m.get("origen", ""), "destino": m.get("destino", "")})
        catalogo.append(item)
    esperados[SALIDA_DIR / "catalogo.json"] = _json_compacto(catalogo)
    esperados[SALIDA_DIR / "indice-busqueda.json"] = _json_compacto(construir_indice_portada(fichas))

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
            "resumen": m["resumen"],
            "conceptos": m.get("fundamentos", []),
            "ruta": f"academia/{m['slug']}.html",
        })
        origen = m.get("id", m["slug"])
        for rel in normalizar_relaciones(m):
            destino_slug = rel["destino"]
            destino_meta = mapa.get(destino_slug, {}).get("meta", {})
            arista: dict[str, Any] = {
                "origen": origen,
                "destino": destino_meta.get("id", destino_slug),
                "tipo": rel["tipo"],
                "origen_slug": m["slug"],
                "destino_slug": destino_slug,
            }
            if rel.get("nota"):
                arista["nota"] = rel["nota"]
            aristas.append(arista)
    grafo = {
        "version": 1,
        "generado_desde": "academy/fichas/**/*.md",
        "tipos_relacion": TIPOS_RELACION,
        "nodos": nodos,
        "aristas": aristas,
    }
    esperados[SALIDA_DIR / "grafo.json"] = _json_compacto(grafo)
    esperados[SALIDA_DIR / "rutas.json"] = _json_compacto(rutas)
    esperados[SALIDA_DIR / "experiencias.json"] = _json_compacto(experiencias)
    indice_completo = construir_indice(fichas)
    esperados[SALIDA_DIR / "indice.json"] = _json_compacto(indice_completo)
    esperados[SALIDA_DIR / "indice-wiki.json"] = _json_compacto(construir_indice_wiki(indice_completo))
    fechas = sorted(str(f["meta"]["fecha_revision"]) for f in fichas)
    fecha_max = fechas[-1] if fechas else "2026-12-13"
    slugs_sitemap = [(f["meta"]["slug"], str(f["meta"]["fecha_revision"])) for f in fichas]
    esperados[SITEMAP_PATH] = actualizar_sitemap(slugs_sitemap, fecha_max, disciplinas)

    if args.check:
        desactualizados: list[Path] = []
        for ruta, contenido in esperados.items():
            if not ruta.exists() or ruta.read_text(encoding="utf-8") != contenido:
                desactualizados.append(ruta)
        # Verificar que no haya archivos HTML huérfanos en web/academia/
        if SALIDA_DIR.exists():
            for existente in SALIDA_DIR.glob("*.html"):
                if existente not in esperados:
                    desactualizados.append(existente)
        if REDIRECCION_DIR.exists():
            for existente in REDIRECCION_DIR.rglob("*"):
                if existente.is_file() and existente not in esperados:
                    desactualizados.append(existente)
        if desactualizados:
            for d in desactualizados:
                print(f"DESACTUALIZADO: {d.relative_to(RAIZ)}", file=sys.stderr)
            print("Ejecuta tools/genera-academy.py para regenerar.", file=sys.stderr)
            return 1
        print(f"OK: {len(fichas)} fichas validadas y sincronizadas.")
        return 0

    SALIDA_DIR.mkdir(parents=True, exist_ok=True)
    REDIRECCION_DIR.mkdir(parents=True, exist_ok=True)
    # Limpiar HTML huérfanos si se renombró alguna ficha
    for existente in SALIDA_DIR.glob("*.html"):
        if existente not in esperados:
            existente.unlink()
    for existente in list(REDIRECCION_DIR.rglob("*")):
        if existente.is_file() and existente not in esperados:
            existente.unlink()

    for ruta, contenido in esperados.items():
        ruta.write_text(contenido, encoding="utf-8")

    print(f"Generado: {len(fichas)} fichas y {len(esperados) - len(fichas)} páginas/datos en {SALIDA_DIR.relative_to(RAIZ)}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
