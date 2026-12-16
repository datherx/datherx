#!/usr/bin/env python3
"""Valida el sitio estático de DatherX sin modificar archivos (solo librería estándar).

Comprueba:
- enlaces internos y anclas rotas;
- IDs duplicados y un solo <h1> por página;
- imágenes con atributo alt y meta description;
- canonical correcto y paridad con web/sitemap.xml;
- JSON-LD válido y respuestas FAQ contenidas en el texto visible.

Uso:
    python3 tools/valida-web.py
"""
from __future__ import annotations

import html as html_mod
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

RAIZ = Path(__file__).resolve().parent.parent
WEB = RAIZ / "web"
BASE = "https://datherx.github.io/datherx"


def url_esperada(pagina: Path) -> str:
    rel = pagina.relative_to(WEB).as_posix()
    if rel == "index.html":
        return f"{BASE}/"
    if rel == "academy/index.html":
        return f"{BASE}/academy/"
    return f"{BASE}/{rel}"


def texto_visible(html: str) -> str:
    sin = re.sub(r"<(script|style)\b.*?</\1>", " ", html, flags=re.S | re.I)
    sin = re.sub(r"<[^>]+>", " ", sin)
    sin = " ".join(html_mod.unescape(sin).split())
    return re.sub(r"\s+([.,;:!?])", r"\1", sin)


def main() -> int:
    paginas = sorted(WEB.rglob("*.html"))
    if not paginas:
        print("ERROR: no hay páginas HTML en web/", file=sys.stderr)
        return 1

    errores: list[str] = []
    ids: dict[Path, set[str]] = {}
    contenidos: dict[Path, str] = {}
    enlaces_internos = 0

    for p in paginas:
        s = p.read_text(encoding="utf-8")
        contenidos[p] = s
        rel = p.relative_to(RAIZ).as_posix()
        encontrados = re.findall(r'\bid="([^"]+)"', s)
        duplicados = sorted({i for i in encontrados if encontrados.count(i) > 1})
        if duplicados:
            errores.append(f"{rel}: IDs duplicados: {', '.join(duplicados)}")
        ids[p] = set(encontrados)

        if len(re.findall(r"<h1\b", s, re.I)) != 1:
            errores.append(f"{rel}: debe tener exactamente un <h1>")

        for img in re.findall(r"<img\b[^>]*>", s, re.I):
            if not re.search(r"\balt=", img):
                errores.append(f"{rel}: imagen sin alt: {img[:80]}")

        desc = re.search(r'<meta\b[^>]*name="description"[^>]*content="([^"]*)"', s, re.I)
        if not desc or not desc.group(1).strip():
            errores.append(f"{rel}: falta meta description")

        if p.name != "404.html":
            canon = re.search(r'<link\b[^>]*rel="canonical"[^>]*href="([^"]+)"', s, re.I)
            esperado = url_esperada(p)
            if not canon:
                errores.append(f"{rel}: falta canonical (esperado {esperado})")
            elif html_mod.unescape(canon.group(1)) != esperado:
                errores.append(f"{rel}: canonical {canon.group(1)} != {esperado}")

        # Enlaces y recursos locales en a, link, img, script, source, iframe.
        for m in re.finditer(
            r"<(a|link|img|script|source|iframe)\b[^>]*?\b(?:href|src)=\"([^\"]*)\"",
            s,
            re.I,
        ):
            etiqueta = m.group(1).lower()
            destino_crudo = html_mod.unescape(m.group(2))
            if not destino_crudo or destino_crudo.startswith(
                ("http://", "https://", "mailto:", "javascript:", "data:")
            ):
                continue
            partes = urlsplit(destino_crudo)
            fragmento = partes.fragment
            ruta = partes.path
            if not ruta and fragmento:
                if fragmento not in ids[p]:
                    errores.append(f"{rel}: ancla local inexistente #{fragmento}")
                continue
            if ruta.startswith("/datherx/"):
                # 404.html se sirve desde rutas arbitrarias; sus enlaces usan la base del sitio.
                resto = ruta[len("/datherx/"):]
                objetivo = (WEB / resto).resolve()
            elif ruta.startswith("/"):
                errores.append(f"{rel}: ruta absoluta local no portable: {destino_crudo}")
                continue
            else:
                objetivo = (p.parent / ruta).resolve()
            try:
                objetivo.relative_to(WEB.resolve())
            except ValueError:
                errores.append(f"{rel}: enlace sale de web/: {destino_crudo}")
                continue
            if objetivo.is_dir() or ruta.endswith("/"):
                objetivo = objetivo / "index.html"
            if not objetivo.is_file():
                errores.append(f"{rel}: enlace roto {destino_crudo} (no existe {objetivo.relative_to(RAIZ)})")
                continue
            if fragmento and objetivo.suffix == ".html":
                if objetivo not in ids:
                    ids[objetivo] = set(re.findall(r'\bid="([^"]+)"', objetivo.read_text(encoding="utf-8")))
                if fragmento not in ids[objetivo]:
                    errores.append(f"{rel}: ancla inexistente #{fragmento} en {destino_crudo}")
                    continue
            enlaces_internos += 1

        # JSON-LD válido y paridad de FAQ con el texto visible.
        visible = texto_visible(s)
        for bloque in re.findall(
            r'<script\b[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', s, re.S | re.I
        ):
            try:
                datos = json.loads(bloque)
            except json.JSONDecodeError as e:
                errores.append(f"{rel}: JSON-LD inválido: {e}")
                continue
            if datos.get("@type") == "FAQPage":
                for pregunta in datos.get("mainEntity", []):
                    respuesta = (
                        pregunta.get("acceptedAnswer", {}).get("text", "")
                        if isinstance(pregunta, dict)
                        else ""
                    )
                    normal = " ".join(html_mod.unescape(respuesta).split())
                    if normal and normal not in visible:
                        errores.append(
                            f"{rel}: respuesta FAQ del JSON-LD no aparece en el texto visible: "
                            f"{pregunta.get('name', '?')}"
                        )

    # Sitemap: mismas URLs que las páginas indexables (todo menos 404.html).
    sitemap_path = WEB / "sitemap.xml"
    if not sitemap_path.exists():
        errores.append("web/sitemap.xml: no existe")
    else:
        sitemap = sitemap_path.read_text(encoding="utf-8")
        locs = {html_mod.unescape(u.strip()) for u in re.findall(r"<loc>(.*?)</loc>", sitemap, re.S)}
        esperadas = {url_esperada(p) for p in paginas if p.name != "404.html"}
        faltan = sorted(esperadas - locs)
        sobran = sorted(locs - esperadas)
        if faltan:
            errores.append(f"web/sitemap.xml: faltan URLs: {', '.join(faltan)}")
        if sobran:
            errores.append(f"web/sitemap.xml: sobran URLs: {', '.join(sobran)}")

    if errores:
        for e in errores:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    print(
        f"OK: {len(paginas)} páginas, {enlaces_internos} enlaces internos, "
        "sitemap/canonical/JSON-LD correctos."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
