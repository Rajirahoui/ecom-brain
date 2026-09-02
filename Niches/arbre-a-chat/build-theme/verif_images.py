#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifie le contrat des images de sections, hors carrousel.

Usage : python3 verif_images.py
Sortie : une ligne par check, code 1 si au moins un echoue.
"""
import re
import sys
from pathlib import Path

RACINE = Path(__file__).parent
SOCLE = (RACINE / "sections" / "ch-fiche-socle.liquid").read_text(encoding="utf-8")

CHECKS = []


def check(nom):
    def deco(f):
        CHECKS.append((nom, f))
        return f
    return deco


@check("le socle lit b.src avant l'indice de galerie")
def _lit_src():
    assert "b.src != blank" in SOCLE, "aucune lecture de b.src dans le socle"


@check("le repli sur l'indice de galerie est conserve")
def _repli():
    assert "imgs[b.image]" in SOCLE, "le repli a ete supprime, une fiche non migree perdrait ses images"


@check("les largeurs demandees sont celles des fentes")
def _largeurs():
    w = sorted(set(re.findall(r"image_url: width: (\d+)", SOCLE)))
    assert w == ["1200", "2400"], f"largeurs trouvees : {w}, attendu 1200 et 2400"


@check("width et height poses sur les images dediees")
def _dimensions():
    assert 'width="2400" height="880"' in SOCLE, "bandeau sans width/height"
    assert 'width="1200" height="1200"' in SOCLE, "carre sans width/height"


@check("porter_bandes ecrit src et alt")
def _porte_src():
    src = (RACINE / "porter_bandes.py").read_text(encoding="utf-8")
    assert "images_urls.json" in src, "porter_bandes ne lit pas la table des URL"
    assert '"src"' in src, "porter_bandes n'ecrit pas la cle src"
    assert '"alt"' in src, "porter_bandes n'ecrit pas la cle alt"


def main():
    ko = 0
    for nom, f in CHECKS:
        try:
            f()
            print(f"  ok   {nom}")
        except AssertionError as e:
            ko += 1
            print(f"  ECHEC {nom} : {e}")
    print(f"\n{len(CHECKS) - ko}/{len(CHECKS)}")
    sys.exit(1 if ko else 0)


if __name__ == "__main__":
    main()
