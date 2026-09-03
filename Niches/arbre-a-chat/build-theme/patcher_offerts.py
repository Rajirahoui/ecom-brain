#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Remplace les pictos generiques du bloc « dans le carton » par de vraies vignettes.

Chaque cle de `fiche.offerts` a son SVG dans un `{% when %}`, present deux fois :
branche desktop et branche mobile. On substitue le SVG par une image carree.
Pose aussi le `{% when 'deux-planches' %}` manquant, ecrit dans le metachamp de
planche-murale-sisal-lot-de-2 mais que le gabarit ne sait pas rendre.

Usage : python3 patcher_offerts.py [--dry-run]
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from images_sections import VIGNETTES  # noqa: E402

RACINE = Path(__file__).parent
URLS = json.loads((RACINE / "images_urls.json").read_text(encoding="utf-8"))
STYLE = ("width: 64px; height: 64px; border-radius: 10px; object-fit: cover; "
         "flex-shrink: 0; background: #FDFBF7;")

# cle du metachamp -> (fichier de section, cle VIGNETTES)
CIBLES = ["guide", "jouet", "visserie", "chevilles", "tenons", "boucle", "sangle",
          "deux-planches"]



def remplacer_svg(bloc, url, alt):
    """Le premier SVG du bloc devient une vignette."""
    return re.sub(r'<svg\b(?:(?!<svg).)*?</svg>',
                  f'<img src="{url}&width=128" alt="{alt}" width="1200" height="1200" '
                  f'loading="lazy" style="{STYLE}">',
                  bloc, count=1, flags=re.S)


def traiter(fichier):
    chemin = RACINE / "sections" / fichier
    s = chemin.read_text(encoding="utf-8")
    faits = []
    for cle in CIBLES:
        fic, _g, alt = VIGNETTES[cle]
        url = URLS[fic]
        # chaque when va jusqu'au when suivant ou la fin du case
        motif = re.compile(r"(\{%-? when '" + cle + r"' -?%\}.*?)(?=\{%-? when |\{%-? else |\{%-? endcase)", re.S)
        n = 0
        def sub(m):
            nonlocal n
            n += 1
            return remplacer_svg(m.group(1), url, alt)
        s = motif.sub(sub, s)
        faits.append((cle, n))

    return s, faits


# Le Massif ecrit son bloc carton en dur, sans `when` : on cible par le libelle
MASSIF_EN_DUR = [
    ("Sangle de fixation murale", "sangle"),
    ("Guide « Les 7 premiers jours »", "guide"),
]


# Ancres fiables dans les deux branches : le guide est enveloppe dans un lien
# vers sa page, la sangle est le picto qui precede immediatement son libelle.
ANCRES = [
    ("guide",  r'(<a href="/pages/guide-7-premiers-jours"[^>]*>\s*<div[^>]*>\s*)<svg\b(?:(?!<svg).)*?</svg>'),
    ("sangle", r'<svg\b(?:(?!<svg).)*?</svg>(?=(?:(?!<svg).){0,900}?Sangle de fixation murale)'),
]


def traiter_massif(s):
    faits = []
    for cle, motif_txt in ANCRES:
        fic, _g, alt = VIGNETTES[cle]
        url = URLS[fic]
        img = (f'<img src="{url}&width=128" alt="{alt}" width="1200" height="1200" '
               f'loading="lazy" style="{STYLE}">')
        motif = re.compile(motif_txt, re.S)
        n = len(motif.findall(s))
        if n != 2:
            raise SystemExit(f"ECHEC : picto de « {cle} » trouve {n} fois, attendu 2")
        s = motif.sub(lambda m: (m.group(1) if m.groups() else "") + img, s)
        faits.append((f"{cle} (en dur)", n))
    return s, faits


def main():
    ecrits = {}
    s, faits = traiter("ch-fiche-produit.liquid")
    ecrits["ch-fiche-produit.liquid"] = s
    print("  ch-fiche-produit.liquid")
    for cle, n in faits:
        print(f"     {n} x  {cle}")

    s2 = (RACINE / "sections" / "ch-fiche.liquid").read_text(encoding="utf-8")
    s2, faits2 = traiter_massif(s2)
    ecrits["ch-fiche.liquid"] = s2
    print("  ch-fiche.liquid")
    for cle, n in faits2:
        print(f"     {n} x  {cle}")

    # garde-fous : aucun SVG ne survit dans les `when` des cles reellement rendues
    p = ecrits["ch-fiche-produit.liquid"]
    for cle in CIBLES:
        for m in re.finditer(r"(\{%-? when '" + cle + r"' -?%\}.*?)(?=\{%-? when |\{%-? else |\{%-? endcase)", p, re.S):
            if "<svg" in m.group(1):
                raise SystemExit(f"ECHEC : un SVG survit dans le when '{cle}'")
    for cle in ("sangle", "guide"):
        fic = VIGNETTES[cle][0]
        if ecrits["ch-fiche.liquid"].count(URLS[fic]) != 2:
            raise SystemExit(f"ECHEC : la vignette {fic} n'est pas posee 2 fois sur le Massif")

    # Un remplacement de picto ne retire jamais de contenu : il en ajoute plutot.
    # Toute perte de volume est le signe d'une expression reguliere qui a grandi.
    for fichier, contenu in ecrits.items():
        avant = (RACINE / "sections" / fichier).read_text(encoding="utf-8")
        delta = len(contenu) - len(avant)
        lignes = contenu.count("\n") - avant.count("\n")
        print(f"  volume {fichier} : {delta:+d} octets, {lignes:+d} lignes")
        if lignes < 0 or delta < -500:
            raise SystemExit(f"ECHEC : {fichier} PERD du contenu, remplacement abandonne")

    if "--dry-run" in sys.argv:
        print("\n(dry-run, rien ecrit)")
        return
    for fichier, s in ecrits.items():
        (RACINE / "sections" / fichier).write_text(s, encoding="utf-8")
    print("\nles deux sections sont ecrites")


if __name__ == "__main__":
    main()
