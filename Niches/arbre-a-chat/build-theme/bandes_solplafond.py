#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Derive et televerse les images de bande des trois fiches sol-plafond.

  python3 bandes_solplafond.py --deriver      les neuf webp, en local
  python3 bandes_solplafond.py --televerser   les neuf dans Files, ecrit urls_solplafond.json

Trois bandes a image par fiche : « Où le poser » (le salon, version nue),
« Les cotes » (le packshot, qui ne porte aucun texte) et « Les matières » (la
macro, version nue). Les versions nues sont produites par
`carrousel_solplafond.py --retouches`, qui repart de la slide validee et n'en
retire que la phrase.

L'alt de chaque image est celui de sa bande dans `solplafond_contenu.json` :
une seule source, la copy.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

RACINE = Path(__file__).parent
ASSETS = RACINE.parent / "assets"
SORTIE = ASSETS / "sections"
URLS = RACINE / "urls_solplafond.json"
CONTENU = json.loads((RACINE / "solplafond_contenu.json").read_text(encoding="utf-8"))

A_DERIVER = [
    ("chat-a8-beige256/02-salon-nu.png", "ch-a8-beige-ou-le-poser"),
    ("chat-a8-beige256/01-packshot.png", "ch-a8-beige-cotes"),
    ("chat-a8-beige256/03-sisal-nu.png", "ch-a8-beige-matieres"),
    ("chat-a7-palmier/02-salon-nu.png", "ch-a7-vert-ou-le-poser"),
    ("chat-a7-palmier/01-packshot.png", "ch-a7-vert-cotes"),
    ("chat-a7-palmier/03-sisal-nu.png", "ch-a7-vert-matieres"),
    ("chat-a9-champignon/02-salon-nu.png", "ch-a9-brun-ou-le-poser"),
    ("chat-a9-champignon/01-packshot.png", "ch-a9-brun-cotes"),
    ("chat-a9-champignon/03-sisal-nu.png", "ch-a9-brun-matieres"),
]


def alt(nom):
    for cle in CONTENU:
        for b in CONTENU[cle]["bandes"]:
            if b.get("src") == nom:
                return b["alt"]
    raise KeyError(nom)


def deriver(src, dst):
    """Carre 1200, WebP, qualite degressive jusqu'a passer sous 250 Ko."""
    from PIL import Image
    im = Image.open(ASSETS / src).convert("RGB").resize((1200, 1200), Image.LANCZOS)
    dst = Path(dst)
    dst.parent.mkdir(parents=True, exist_ok=True)
    for q in (82, 78, 72, 66, 60):
        im.save(dst, "WEBP", quality=q, method=6)
        if dst.stat().st_size <= 250 * 1024:
            break
    return dst


def televerser_tout():
    from televerser_images import televerser
    table = json.loads(URLS.read_text(encoding="utf-8")) if URLS.exists() else {}
    for src, nom in A_DERIVER:
        if nom in table:
            print(f"  {nom} deja en ligne")
            continue
        f = deriver(src, SORTIE / f"{nom}.webp")
        url, _fid = televerser(f, alt(nom))
        table[nom] = url
        URLS.write_text(json.dumps(table, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"  {nom}  {f.stat().st_size // 1024} Ko  {url}")
    print(f"  {len(table)} URL dans {URLS.name}")


if __name__ == "__main__":
    if "--televerser" in sys.argv:
        televerser_tout()
    elif "--deriver" in sys.argv:
        for src, nom in A_DERIVER:
            f = deriver(src, SORTIE / f"{nom}.webp")
            print(f"  {nom}  {f.stat().st_size // 1024} Ko")
    else:
        print(__doc__)
