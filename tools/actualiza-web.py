#!/usr/bin/env python3
"""DatherX OS — deja la web a tono con una ISO concreta.

Uso:
    tools/actualiza-web.py ~/Descargas/ISO/datherx-os-0.4.0-obsidiana-amd64.hybrid.iso

Lee el SHA-256, el tamaño y la fecha del archivo y los escribe en
web/index.html (ficha de versión, suma visible, datos estructurados y
preguntas frecuentes), en web/SHA256SUMS-<versión>.txt y en la fecha del
sitemap. Se puede correr las veces que haga falta: la segunda vez sustituye
los valores que ya estaban puestos.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
from datetime import date
from pathlib import Path

WEB = Path(__file__).resolve().parent.parent / "web"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for bloque in iter(lambda: f.read(1024 * 1024), b""):
            h.update(bloque)
    return h.hexdigest()


def miles_es(n: int) -> str:
    """2 494 922 752: grupos de tres con espacio, como en la web."""
    return f"{n:,}".replace(",", " ")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("iso", type=Path)
    ap.add_argument("--fecha", help="AAAA-MM-DD (por omisión, hoy: el día en que se publica)")
    ap.add_argument("--run", help="ID del run de GitHub Actions que construyó la ISO (opcional)")
    args = ap.parse_args()

    iso: Path = args.iso.expanduser()
    if not iso.is_file():
        print(f"no existe: {iso}", file=sys.stderr)
        return 1

    m = re.match(r"datherx-os-(\d+\.\d+\.\d+)-", iso.name)
    if not m:
        print("el nombre no parece una ISO de DatherX", file=sys.stderr)
        return 1
    version = m.group(1)

    # La fecha que ve el público es la de publicación, no la de compilación
    # (la ISO puede haberse construido de madrugada).
    dia = date.fromisoformat(args.fecha) if args.fecha else date.today()
    suma = sha256(iso)
    tam = iso.stat().st_size

    index = WEB / "index.html"
    t = index.read_text(encoding="utf-8")

    # 1) Suma visible en la sección de descarga.
    t, n = re.subn(r'(?<=<p class="hash">)[0-9a-f]{64}(?=</p>)', suma, t)
    if n != 1:
        print(f"aviso: no encontré la suma visible ({n} coincidencias)", file=sys.stderr)

    # 2) Ficha de versión: tamaño y fecha legibles.
    ficha = f'Estable · x86_64 · {miles_es(tam)} bytes · {dia:%d-%m-%Y}'
    t, n = re.subn(r'Estable · x86_64 · [^<]*', ficha, t)
    if n != 1:
        print(f"aviso: no encontré la ficha de versión ({n})", file=sys.stderr)

    # 2b) Fecha corta del pie y enlace al run de compilación.
    meses = ("ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic")
    fecha_corta = f"{dia.day} {meses[dia.month - 1]} {dia.year}"
    t, n = re.subn(
        r'(Última compilación de la ISO: correcta · )[^·]+( ·)',
        rf"\g<1>{fecha_corta}\g<2>",
        t,
    )
    if n != 1:
        print(f"aviso: no encontré la fecha de la última compilación ({n})", file=sys.stderr)
    if args.run:
        t, n = re.subn(r'(github\.com/datherx/datherx/actions/runs/)\d+', rf"\g<1>{args.run}", t)
        if n != 1:
            print(f"aviso: no encontré el enlace al run ({n})", file=sys.stderr)

    # 3) Marcadores de la primera vez.
    aprox = f"{tam / 1e9:.1f}".replace(".", ",") + " GB"
    t = (t.replace("__TAMANO_APROX__", aprox)
          .replace("__TAMANO__", f"{miles_es(tam)} bytes")
          .replace("__FECHA__", f"{dia:%d-%m-%Y}")
          .replace("__BYTES__", str(tam))
          .replace("__FECHA_ISO__", dia.isoformat()))

    # 4) Datos estructurados y pregunta frecuente, ya con valores puestos.
    t = re.sub(r'("fileSize": ")[0-9]+(")', rf"\g<1>{tam}\g<2>", t)
    t = re.sub(r'("datePublished": ")[0-9-]+(")', rf"\g<1>{dia.isoformat()}\g<2>", t)
    t = re.sub(r"(«Obsidiana» \(unos )[^)]*(\))", rf"\g<1>{aprox}\g<2>", t)

    index.write_text(t, encoding="utf-8")

    # 5) Archivo de sumas de esta versión.
    sumas = WEB / f"SHA256SUMS-{version}.txt"
    sumas.write_text(f"{suma}  {iso.name}\n", encoding="utf-8")

    # 6) Fecha de la portada en el sitemap (sin tocar las URLs de Academy).
    sitemap = WEB / "sitemap.xml"
    s = sitemap.read_text(encoding="utf-8")
    pat = re.compile(
        r'(<loc>https://datherx\.github\.io/datherx/</loc>\s*<lastmod>)[^<]*(</lastmod>)'
    )
    s, n = pat.subn(rf"\g<1>{dia.isoformat()}\g<2>", s, count=1)
    if n != 1:
        print("aviso: no encontré la portada en el sitemap", file=sys.stderr)
    sitemap.write_text(s, encoding="utf-8")

    print(f"versión  : {version}")
    print(f"archivo  : {iso.name}")
    print(f"tamaño   : {miles_es(tam)} bytes")
    print(f"fecha    : {dia.isoformat()}")
    print(f"sha256   : {suma}")
    print(f"escrito  : {index.relative_to(WEB.parent)}, {sumas.name}, sitemap.xml")
    return 0


if __name__ == "__main__":
    sys.exit(main())
