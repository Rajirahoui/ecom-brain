#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recadre au gabarit, convertit en WebP, verifie le poids.

Usage : python3 traiter_images.py <dossier_brut> <fichier.webp> [<fichier.webp> ...]
Le brut porte le meme nom avec l'extension .png.
"""
import json
import sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
from images_sections import BANDES, MASSIF, VIGNETTES, GABARITS, fichier_de  # noqa: E402

PLAFOND = 250 * 1024
# Meme fichier que televerser_lot.alt_de : une image listee la est une image a la une
# d'article, donc paysage 1600 x 900. Un seul endroit dit « cette image est une une ».
UNES = Path(__file__).parent / "articles" / "unes.json"

def gabarit_de(nom):
    for f, g, _ in list(MASSIF.values()) + list(VIGNETTES.values()):
        if f == nom:
            return g
    for (c, i), (_, g, _) in BANDES.items():
        if fichier_de(c, i) == nom:
            return g
    if UNES.exists() and nom in json.loads(UNES.read_text(encoding="utf-8")):
        return "une"
    raise SystemExit(f"gabarit inconnu pour {nom}")

def traiter(brut_dir, nom):
    w, h = GABARITS[gabarit_de(nom)]
    src = Path(brut_dir) / nom.replace(".webp", ".png")
    if not src.exists():
        raise SystemExit(f"brut absent : {src}")
    out = Path(__file__).parent.parent / "assets" / "sections" / nom
    im = Image.open(src).convert("RGB")
    r = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    im = im.crop((x, y, x + w, y + h))
    for q in (82, 78, 72, 66):
        im.save(out, "WEBP", quality=q, method=6)
        if out.stat().st_size <= PLAFOND:
            break
    ko = out.stat().st_size // 1024
    etat = "ok" if out.stat().st_size <= PLAFOND else "TROP LOURD"
    print(f"  {etat:10} {nom:28} {w}x{h}  q{q}  {ko} Ko")
    return out.stat().st_size <= PLAFOND

if __name__ == "__main__":
    ok = all([traiter(sys.argv[1], n) for n in sys.argv[2:]])
    sys.exit(0 if ok else 1)
