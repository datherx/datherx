#!/usr/bin/env python3
"""Valida el sitio estático de DatherX sin modificar archivos (solo librería estándar).

Comprueba (sin red):
- enlaces internos y anclas rotas;
- esquemas de URL permitidos (http(s), mailto, data solo en imágenes);
- IDs duplicados y un solo <h1> por página;
- imágenes con atributo alt y meta description;
- canonical correcto y paridad con web/sitemap.xml;
- JSON-LD válido y respuestas FAQ contenidas en el texto visible.

Con --externos comprueba además, de forma opcional y controlada, los enlaces
http(s) absolutos encontrados en HTML y CSS: deduplica, usa como máximo 8
conexiones simultáneas, 15 s por petición, 180 s en total y lee como máximo
2 KiB por respuesta. Las respuestas 403/429 se informan como «bloqueado»
(posible protección anti-bot o límite de peticiones) y no como enlaces sanos.

Uso:
    python3 tools/valida-web.py
    python3 tools/valida-web.py --externos --json informe.json
    python3 tools/valida-web.py --externos --permitir-bloqueados
"""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import html as html_mod
import json
import re
import socket
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

RAIZ = Path(__file__).resolve().parent.parent
WEB = RAIZ / "web"
BASE = "https://datherx.github.io/datherx"

MAX_TRABAJADORES_EXTERNOS = 8
TIMEOUT_EXTERNO = 15.0
LIMITE_TOTAL_EXTERNO = 180.0
MAX_BYTES_EXTERNO = 2048
UA_EXTERNO = (
    "Mozilla/5.0 (X11; Linux x86_64; rv:162.0) Gecko/20100101 "
    "Firefox/162.0 DatherxLinkAudit/1.0"
)


def url_esperada(pagina: Path) -> str:
    rel = pagina.relative_to(WEB).as_posix()
    if rel == "index.html":
        return f"{BASE}/"
    if rel == "academia/index.html":
        return f"{BASE}/academia/"
    return f"{BASE}/{rel}"


def texto_visible(html: str) -> str:
    sin = re.sub(r"<(script|style)\b.*?</\1>", " ", html, flags=re.S | re.I)
    sin = re.sub(r"<[^>]+>", " ", sin)
    sin = " ".join(html_mod.unescape(sin).split())
    return re.sub(r"\s+([.,;:!?])", r"\1", sin)


def recolectar_externos_css(web: Path) -> dict[str, set[str]]:
    """Extrae URLs http(s) de url(...) en hojas de estilo locales."""
    externos: dict[str, set[str]] = {}
    for hoja in sorted(web.rglob("*.css")):
        texto = hoja.read_text(encoding="utf-8")
        for m in re.finditer(r"url\(\s*['\"]?(https?://[^'\")\s]+)['\"]?\s*\)", texto, re.I):
            externos.setdefault(html_mod.unescape(m.group(1)), set()).add(
                hoja.relative_to(RAIZ).as_posix()
            )
    return externos


def _ordenar_ipv4_primero() -> None:
    """Prefiere IPv4 al resolver, conservando IPv6 como alternativa.

    Algunas redes tienen IPv6 sin salida y cada intento IPv4 queda precedido
    por un tiempo de espera largo; ordenar las direcciones evita ese bloqueo.
    """
    original = socket.getaddrinfo

    def getaddrinfo(host, port, family=0, type=0, proto=0, flags=0):
        resultados = original(host, port, family, type, proto, flags)
        return sorted(resultados, key=lambda r: 0 if r[0] == socket.AF_INET else 1)

    socket.getaddrinfo = getaddrinfo


def comprobar_url_externa(url: str, limite: float) -> dict[str, object]:
    """Hace una petición GET acotada y devuelve un resultado clasificado."""
    if time.monotonic() > limite:
        return {"url": url, "estado": "omitido", "detalle": "límite de tiempo total agotado"}
    peticion = urllib.request.Request(
        url,
        method="GET",
        headers={
            "User-Agent": UA_EXTERNO,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "es-MX,es;q=0.9,en;q=0.6",
            "Range": f"bytes=0-{MAX_BYTES_EXTERNO - 1}",
        },
    )
    inicio = time.monotonic()
    try:
        with urllib.request.urlopen(peticion, timeout=TIMEOUT_EXTERNO) as resp:
            resp.read(MAX_BYTES_EXTERNO)
            codigo = int(resp.status)
            final = resp.geturl()
            resultado = {
                "url": url,
                "estado": "ok",
                "codigo": codigo,
                "final": final,
                "redirigido": final != url,
                "segundos": round(time.monotonic() - inicio, 2),
            }
            return resultado
    except urllib.error.HTTPError as e:
        codigo = int(e.code)
        if codigo in (403, 429):
            estado = "bloqueado"
        elif 400 <= codigo < 500:
            estado = "error_http"
        else:
            estado = "error_http"
        return {
            "url": url,
            "estado": estado,
            "codigo": codigo,
            "final": e.geturl() or url,
            "detalle": f"HTTP {codigo} {e.reason}",
            "segundos": round(time.monotonic() - inicio, 2),
        }
    except Exception as e:  # timeout, DNS, TLS, conexión rechazada, etc.
        motivo = type(e).__name__
        if isinstance(e, urllib.error.URLError):
            motivo += f": {e.reason}"
        return {
            "url": url,
            "estado": "error_red",
            "detalle": str(motivo)[:200],
            "segundos": round(time.monotonic() - inicio, 2),
        }


def comprobar_externos(
    externos: dict[str, set[str]], permitir_bloqueados: bool, json_path: str | None = None
) -> int:
    """Revisa enlaces externos con límites y devuelve código de salida."""
    total = len(externos)
    if not total:
        print("Externos: no hay enlaces http(s) absolutos que comprobar.")
        return 0
    inicio = time.monotonic()
    limite = inicio + LIMITE_TOTAL_EXTERNO
    resultados: list[dict[str, object]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_TRABAJADORES_EXTERNOS) as ex:
        futuros = {ex.submit(comprobar_url_externa, url, limite): url for url in sorted(externos)}
        pendientes = concurrent.futures.wait(
            futuros, timeout=LIMITE_TOTAL_EXTERNO + TIMEOUT_EXTERNO + 5
        ).not_done
        for futuro, url in futuros.items():
            if futuro in pendientes:
                resultados.append({"url": url, "estado": "omitido", "detalle": "plazo total agotado"})
                continue
            try:
                resultados.append(futuro.result())
            except Exception as e:  # no debería ocurrir; se informa sin ocultar
                resultados.append(
                    {"url": url, "estado": "error_red", "detalle": f"fallo interno: {type(e).__name__}"}
                )
    resultados.sort(key=lambda r: str(r["url"]))
    conteo: dict[str, int] = {}
    for r in resultados:
        conteo[str(r["estado"])] = conteo.get(str(r["estado"]), 0) + 1
    for r in resultados:
        estado = r["estado"]
        if estado == "ok":
            continue
        paginas = ", ".join(sorted(externos[str(r["url"])])[:4])
        extra = f" -> {r.get('final')}" if r.get("final") and r.get("final") != r["url"] else ""
        if estado == "bloqueado":
            print(
                f"EXTERNO BLOQUEADO: HTTP {r.get('codigo')} {r['url']}{extra} "
                f"({r.get('detalle')}; en {paginas})"
            )
        else:
            print(
                f"ERROR EXTERNO: {estado} {r['url']}{extra} "
                f"({r.get('detalle')}; en {paginas})",
                file=sys.stderr,
            )
    redirecciones = sum(1 for r in resultados if r.get("redirigido"))
    resumen = (
        f"Externos: {total} URLs únicas en {round(time.monotonic() - inicio, 1)} s; "
        f"{conteo.get('ok', 0)} OK ({redirecciones} con redirección), "
        f"{conteo.get('bloqueado', 0)} bloqueadas (403/429), "
        f"{conteo.get('error_http', 0)} error HTTP, "
        f"{conteo.get('error_red', 0)} error de red, "
        f"{conteo.get('omitido', 0)} omitidas por plazo."
    )
    print(resumen)
    if json_path:
        try:
            destino = Path(json_path).expanduser()
            informe = {
                "fecha": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
                "limites": {
                    "trabajadores": MAX_TRABAJADORES_EXTERNOS,
                    "timeout_s": TIMEOUT_EXTERNO,
                    "total_s": LIMITE_TOTAL_EXTERNO,
                    "max_bytes": MAX_BYTES_EXTERNO,
                },
                "resumen": {"total": total, **conteo, "redirecciones": redirecciones},
                "paginas": {k: sorted(v) for k, v in sorted(externos.items())},
                "resultados": resultados,
            }
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(json.dumps(informe, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"Informe externo escrito en {destino}")
        except Exception as e:
            print(f"ERROR: no se pudo escribir el informe externo: {e}", file=sys.stderr)
            return 1
    fallos = conteo.get("error_http", 0) + conteo.get("error_red", 0) + conteo.get("omitido", 0)
    if fallos:
        return 1
    if conteo.get("bloqueado", 0) and not permitir_bloqueados:
        print(
            "ERROR: hay enlaces bloqueados sin verificar; usa --permitir-bloqueados "
            "solo tras revisarlos manualmente.",
            file=sys.stderr,
        )
        return 1
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Valida el sitio estático de DatherX.")
    parser.add_argument(
        "--externos",
        action="store_true",
        help="comprueba enlaces http(s) externos (requiere red; opt-in)",
    )
    parser.add_argument(
        "--permitir-bloqueados",
        action="store_true",
        help="no fallar solo por respuestas 403/429 (se siguen reportando)",
    )
    parser.add_argument("--json", metavar="ARCHIVO", help="guarda el informe de --externos")
    args = parser.parse_args(argv)
    paginas = sorted(WEB.rglob("*.html"))
    if not paginas:
        print("ERROR: no hay páginas HTML en web/", file=sys.stderr)
        return 1

    errores: list[str] = []
    for prohibida in (
        WEB / "academia" / "arquitectura.html",
        WEB / "academy" / "arquitectura.html",
        WEB / "academy" / "404.html",
    ):
        if prohibida.exists():
            errores.append(f"{prohibida.relative_to(RAIZ)}: no debe publicarse")
    ids: dict[Path, set[str]] = {}
    contenidos: dict[Path, str] = {}
    enlaces_internos = 0
    externos: dict[str, set[str]] = {}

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

        robots_meta = re.search(r'<meta\b[^>]*name="robots"[^>]*content="([^"]*)"', s, re.I)
        es_noindex = bool(robots_meta and "noindex" in robots_meta.group(1).lower())
        if p.name == "404.html":
            if not es_noindex:
                errores.append(f"{rel}: la página 404 debe llevar noindex")
            if re.search(r'<link\b[^>]*rel="canonical"', s, re.I):
                errores.append(f"{rel}: una página 404 no debe llevar canonical")
        else:
            canon = re.search(r'<link\b[^>]*rel="canonical"[^>]*href="([^"]+)"', s, re.I)
            esperado = url_esperada(p)
            if not canon:
                errores.append(f"{rel}: falta canonical (esperado {esperado})")
            elif es_noindex:
                destino = html_mod.unescape(canon.group(1))
                if not destino.startswith("https://datherx.github.io/datherx/academia/"):
                    errores.append(f"{rel}: canonical de stub noindex fuera de Academia: {destino}")
            elif html_mod.unescape(canon.group(1)) != esperado:
                errores.append(f"{rel}: canonical {canon.group(1)} != {esperado}")

        refresh = re.search(
            r'<meta\b[^>]*http-equiv="refresh"[^>]*content="([^"]+)"', s, re.I
        )
        es_redireccion = bool(refresh)
        if es_redireccion:
            if not es_noindex:
                errores.append(f"{rel}: página de redirección sin noindex")
            m_url = re.search(r"url=([^;\s\"']+)", refresh.group(1), re.I)
            if not m_url:
                errores.append(f"{rel}: meta refresh sin destino")
            else:
                destino_crudo = html_mod.unescape(m_url.group(1).strip())
                if destino_crudo.startswith(("http://", "https://", "//", "/")):
                    errores.append(f"{rel}: redirección con destino no relativo: {destino_crudo}")
                else:
                    objetivo = (p.parent / urlsplit(destino_crudo).path).resolve()
                    try:
                        objetivo.relative_to(WEB.resolve())
                    except ValueError:
                        errores.append(f"{rel}: redirección sale de web/: {destino_crudo}")
                    else:
                        if objetivo.is_dir() or destino_crudo.endswith("/"):
                            objetivo = objetivo / "index.html"
                        if not objetivo.is_file():
                            errores.append(f"{rel}: redirección a destino inexistente: {destino_crudo}")
                        else:
                            canon = re.search(r'<link\b[^>]*rel="canonical"[^>]*href="([^"]+)"', s, re.I)
                            if canon and html_mod.unescape(canon.group(1)) != url_esperada(objetivo):
                                errores.append(
                                    f"{rel}: canonical de redirección {canon.group(1)} != {url_esperada(objetivo)}"
                                )

        # Enlaces y recursos locales en a, link, img, script, source, iframe.
        for m in re.finditer(
            r"<(a|link|img|script|source|iframe)\b[^>]*?\b(?:href|src)=\"([^\"]*)\"",
            s,
            re.I,
        ):
            etiqueta = m.group(1).lower()
            destino_crudo = html_mod.unescape(m.group(2))
            if not destino_crudo:
                continue
            if any(ord(c) < 0x20 or ord(c) == 0x7F for c in destino_crudo):
                errores.append(f"{rel}: URL con caracteres de control en <{etiqueta}>")
                continue
            if destino_crudo.startswith("//"):
                errores.append(f"{rel}: URL relativa al protocolo no permitida: {destino_crudo[:80]}")
                continue
            partes = urlsplit(destino_crudo)
            esquema = partes.scheme.lower()
            if esquema:
                if esquema in ("http", "https"):
                    externos.setdefault(destino_crudo, set()).add(rel)
                    continue
                if esquema == "mailto" and etiqueta == "a":
                    continue
                if esquema == "data" and etiqueta in ("img", "source"):
                    continue
                errores.append(
                    f"{rel}: esquema de URL no permitido en <{etiqueta}>: "
                    f"{destino_crudo.split(':', 1)[0]}:"
                )
                continue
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
            if isinstance(datos, dict) and datos.get("@type") == "FAQPage":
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

    noindex = {
        p for p in paginas
        if re.search(r'<meta\b[^>]*name="robots"[^>]*content="[^"]*noindex', contenidos[p], re.I)
    }
    # Sitemap: mismas URLs que las páginas indexables (todo menos 404.html y stubs noindex).
    sitemap_path = WEB / "sitemap.xml"
    if not sitemap_path.exists():
        errores.append("web/sitemap.xml: no existe")
    else:
        sitemap = sitemap_path.read_text(encoding="utf-8")
        locs = {html_mod.unescape(u.strip()) for u in re.findall(r"<loc>(.*?)</loc>", sitemap, re.S)}
        esperadas = {url_esperada(p) for p in paginas if p.name != "404.html" and p not in noindex}
        faltan = sorted(esperadas - locs)
        sobran = sorted(locs - esperadas)
        if faltan:
            errores.append(f"web/sitemap.xml: faltan URLs: {', '.join(faltan)}")
        if sobran:
            errores.append(f"web/sitemap.xml: sobran URLs: {', '.join(sobran)}")

    errores = list(dict.fromkeys(errores))
    if errores:
        for e in errores:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    redirecciones = sum(
        1 for p in paginas if re.search(r'<meta\b[^>]*http-equiv="refresh"', contenidos[p], re.I)
    )
    print(
        f"OK: {len(paginas)} páginas ({redirecciones} redirecciones), {enlaces_internos} enlaces internos, "
        "sitemap/canonical/JSON-LD correctos."
    )
    if args.externos:
        for url, paginas_origen in recolectar_externos_css(WEB).items():
            externos.setdefault(url, set()).update(paginas_origen)
        _ordenar_ipv4_primero()
        return comprobar_externos(externos, args.permitir_bloqueados, args.json)
    if args.json:
        print("ERROR: --json solo tiene sentido junto con --externos", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
