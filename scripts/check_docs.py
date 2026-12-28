#!/usr/bin/env python3
"""Comprueba que los enlaces relativos y las imágenes de los .md existan."""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
SKIP = {".git", "observaciones"}


def broken(root=ROOT):
    errores = []
    for md in root.rglob("*.md"):
        if SKIP & set(md.relative_to(root).parts):
            continue
        texto = md.read_text(encoding="utf-8")
        texto = re.sub(r"```.*?```", "", texto, flags=re.S)
        for destino in LINK.findall(texto):
            if re.match(r"(https?:|mailto:|#)", destino):
                continue
            ruta = destino.split("#")[0].split("?")[0]
            if ruta and not (md.parent / ruta).exists():
                errores.append(f"{md.relative_to(root)}: {destino}")
    return errores


if __name__ == "__main__":
    errores = broken()
    for e in errores:
        print("Enlace roto:", e)
    if errores:
        sys.exit(1)
    print("Documentación correcta: enlaces relativos comprobados.")
