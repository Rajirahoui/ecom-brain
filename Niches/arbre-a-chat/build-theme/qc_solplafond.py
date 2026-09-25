#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controle mecanique des trois galeries sol-plafond, avant la pose sur Shopify.

  python3 qc_solplafond.py            planches de contact + controles
  python3 qc_solplafond.py --sortie /chemin

Trois controles, tous nes d'un defaut constate :
  - doublon md5 : le telechargement rapporte parfois l'image de la demande d'avant,
    et toute la serie se decale en silence ;
  - cote exact 1254 : un rendu recadre perd le texte grave ;
  - planche de contact : chaque fichier doit montrer ce que son nom annonce,
    ce qui ne se verifie qu'a l'oeil.
"""
import hashlib
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from carrousel_solplafond import COLORIS, NICHE  # noqa: E402

ORDRE = ["01-packshot.png", "02-salon.png", "03-sisal.png", "04-calage.png", "05-hauteur.png",
         "06-niche.png", "07-griffes.png", "08-hamac.png", "09-synthese.png", "10-carton.png"]


def planche(coloris, sortie):
    from PIL import Image, ImageDraw
    dossier = NICHE / "assets" / COLORIS[coloris]["dossier"]
    presents = [dossier / n for n in ORDRE if (dossier / n).exists()]
    if not presents:
        return None
    C, L = 5, 250
    lignes = (len(presents) + C - 1) // C
    pl = Image.new("RGB", (C * L, lignes * (L + 18)), "white")
    d = ImageDraw.Draw(pl)
    for i, p in enumerate(presents):
        im = Image.open(p).convert("RGB")
        im.thumbnail((L, L))
        x, y = (i % C) * L, (i // C) * (L + 18)
        pl.paste(im, (x + (L - im.width) // 2, y + (L - im.height) // 2))
        d.text((x + 4, y + L + 3), p.stem, fill="black")
    out = Path(sortie) / f"planche-{coloris}.png"
    pl.save(out)
    return out, len(presents)


def controles(coloris):
    from PIL import Image
    dossier = NICHE / "assets" / COLORIS[coloris]["dossier"]
    par_md5 = defaultdict(list)
    ecarts = []
    for n in ORDRE:
        p = dossier / n
        if not p.exists():
            ecarts.append(f"absent : {n}")
            continue
        par_md5[hashlib.md5(p.read_bytes()).hexdigest()].append(n)
        w, h = Image.open(p).size
        if (w, h) != (1254, 1254) and n != "10-carton.png":
            ecarts.append(f"{n} : {w}x{h}, attendu 1254x1254")
    for somme, noms in par_md5.items():
        if len(noms) > 1:
            ecarts.append(f"doublon md5 {somme[:8]} : {', '.join(noms)}")
    return ecarts


if __name__ == "__main__":
    sortie = Path(sys.argv[sys.argv.index("--sortie") + 1]) if "--sortie" in sys.argv else Path(".")
    sortie.mkdir(parents=True, exist_ok=True)
    for c in COLORIS:
        r = planche(c, sortie)
        ecarts = controles(c)
        etat = f"{r[1]}/10 slides" if r else "aucune slide"
        print(f"{c:6s} {etat}" + (f"  planche : {r[0]}" if r else ""))
        for e in ecarts:
            print(f"       ! {e}")
