#!/usr/bin/env python3
"""DatherX OS — copia DatherX Academia al árbol de la ISO (uso sin conexión).

Uso:
    tools/sincroniza-academy-iso.py          copia web/ al staging de la ISO
    tools/sincroniza-academy-iso.py --check  comprueba que el staging esté al día

Copia web/academia, web/assets, web/index.html y las sumas SHA-256 a
distro/config/includes.chroot/usr/share/datherx/web/ para que el lanzador
del menú abra la biblioteca completa sin internet, conservando las rutas
relativas (../assets, ../index.html) que usa el sitio. En el árbol de la ISO
la carpeta se llama academy/ para conservar el lanzador Aprende ya publicado;
se añade un alias academia -> academy para que los enlaces del index raíz
también funcionen sin conexión.
"""
from __future__ import annotations

import argparse
import filecmp
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / "web"
DESTINO = RAIZ / "distro" / "config" / "includes.chroot" / "usr" / "share" / "datherx" / "web"
ELEMENTOS = ("academia", "assets", "index.html")
ALIAS = "academia"
ALIAS_DESTINO = "academy"


def nombre_destino(origen: Path) -> str:
    """En la ISO la carpeta de Academia conserva el nombre histórico academy."""
    return "academy" if origen == ORIGEN / "academia" else origen.name


PATRONES = ("SHA256SUMS-*.txt",)


def elementos() -> list[Path]:
    """Lista los archivos y directorios de web/ que viajan en la ISO."""
    lista = [ORIGEN / nombre for nombre in ELEMENTOS]
    for patron in PATRONES:
        lista.extend(sorted(ORIGEN.glob(patron)))
    return lista


def comparar(a: Path, b: Path) -> list[str]:
    """Devuelve diferencias entre dos archivos o árboles de directorios."""
    problemas: list[str] = []
    if not b.exists():
        return [f"falta {b}"]
    if a.is_dir() != b.is_dir():
        return [f"tipo distinto: {a} vs {b}"]
    if a.is_dir():
        nombres_a = sorted(p.name for p in a.iterdir())
        nombres_b = sorted(p.name for p in b.iterdir())
        if nombres_a != nombres_b:
            problemas.append(f"contenido distinto en {b}")
        for nombre in nombres_a:
            if nombre in nombres_b:
                problemas.extend(comparar(a / nombre, b / nombre))
        return problemas
    if not filecmp.cmp(a, b, shallow=False):
        problemas.append(f"archivo distinto: {b}")
    return problemas


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="solo compara, sin escribir")
    args = ap.parse_args()

    copias = elementos()
    for origen in copias:
        if not origen.exists():
            print(f"ERROR: falta {origen.relative_to(RAIZ)} (¿faltó generar Academia?)", file=sys.stderr)
            return 1

    indice = ORIGEN / "academia" / "index.html"
    if "DatherX Academia" not in indice.read_text(encoding="utf-8"):
        print("ERROR: web/academia/index.html no parece la portada de Academia", file=sys.stderr)
        return 1

    if args.check:
        problemas: list[str] = []
        for origen in copias:
            problemas.extend(comparar(origen, DESTINO / nombre_destino(origen)))
        alias = DESTINO / ALIAS
        if not alias.is_symlink() or alias.readlink() != Path(ALIAS_DESTINO):
            problemas.append(f"falta alias {alias} -> {ALIAS_DESTINO}")
        if problemas:
            for p in problemas[:20]:
                print(f"DESACTUALIZADO: {p}", file=sys.stderr)
            print("Ejecuta tools/sincroniza-academy-iso.py para actualizar el staging.", file=sys.stderr)
            return 1
        print("OK: Academia de la ISO sincronizada con web/")
        return 0

    # Solo se reemplaza el árbol de staging exacto dentro del repo, nunca un
    # enlace simbólico ni una ruta que resuelva fuera de RAIZ.
    esperado = RAIZ / "distro" / "config" / "includes.chroot" / "usr" / "share" / "datherx" / "web"
    if DESTINO != esperado:
        print(f"ERROR: destino inesperado {DESTINO}", file=sys.stderr)
        return 1
    if DESTINO.is_symlink() or (DESTINO.exists() and not DESTINO.is_dir()):
        print(f"ERROR: {DESTINO.relative_to(RAIZ)} no es un directorio normal", file=sys.stderr)
        return 1
    try:
        DESTINO.resolve().relative_to(RAIZ.resolve())
    except ValueError:
        print(f"ERROR: {DESTINO.relative_to(RAIZ)} resuelve fuera del repositorio", file=sys.stderr)
        return 1
    if DESTINO.exists():
        shutil.rmtree(DESTINO)
    DESTINO.mkdir(parents=True)
    for origen in copias:
        destino = DESTINO / nombre_destino(origen)
        if origen.is_dir():
            shutil.copytree(origen, destino)
        else:
            shutil.copy2(origen, destino)
    (DESTINO / ALIAS).symlink_to(ALIAS_DESTINO)

    archivos = [p for p in DESTINO.rglob("*") if p.is_file() and not p.is_symlink()]
    bytes_totales = sum(p.stat().st_size for p in archivos)
    print(
        f"Academia para la ISO: {len(archivos)} archivos, "
        f"{bytes_totales / 1024:.0f} KB en {DESTINO.relative_to(RAIZ)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
