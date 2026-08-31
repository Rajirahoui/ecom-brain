#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifie que sections/ch-fiche.liquid porte l'etat cible de la maquette v6.

Usage : python3 verif_fiche.py
Sortie : une ligne par check, code 1 si au moins un echoue.
"""
import re
import sys
from pathlib import Path

SRC = Path(__file__).parent / "sections" / "ch-fiche.liquid"
S = SRC.read_text(encoding="utf-8")
COUPE = S.index('<div class="ch-mob"')
DESK, MOB = S[:COUPE], S[COUPE:]

CHECKS = []


def check(nom):
    def deco(f):
        CHECKS.append((nom, f))
        return f
    return deco


@check("h1 a 27 px")
def _h1():
    t = re.findall(r"<h1 style=\"[^\"]*font-size: ([\d.]+)px", DESK)
    assert t == ["27"], f"tailles h1 trouvees : {t}"


@check("titre mobile a 27 px")
def _h1_mob():
    t = re.findall(r"font-size: ([\d.]+)px[^\"]*\" role=\"heading\" aria-level=\"1\"", MOB)
    assert t == ["27"], f"tailles titre mobile : {t}"


@check("accroche Du bois retiree des deux branches")
def _accroche():
    assert "Du bois, pas du carton" not in S, "l'accroche est encore la"


@check("prix a 24 px desktop et 22 px mobile")
def _prix():
    pat = r"font-size: ([\d.]+)px; color: #2B1F14;\">\{\{ product\.selected"
    d = re.findall(pat, DESK)
    m = re.findall(pat, MOB)
    assert d == ["24"], f"prix desktop : {d}"
    assert m == ["22"], f"prix mobile : {m}"


@check("mention En stock sur la ligne du prix, deux branches")
def _stock():
    assert DESK.count("En stock") == 1, "En stock absent ou double en desktop"
    assert MOB.count("En stock") == 1, "En stock absent ou double en mobile"


TITRES = [
    "à chaque étage son usage",
    "bois, sisal et finitions",
    "Où Chateliers gagne",
    "Questions fréquentes sur cet arbre à chat",
]


@check("longevite et dimensions supprimees des deux branches")
def _supprimees():
    for mort in ("id=\"ch-sisal\"", "id=\"ch-dimension\"", "SOUS LE SISAL",
                 "La longévité", "Les dimensions vraies"):
        assert mort not in S, f"{mort} est encore la"


@check("quatre sections, dans l'ordre, en desktop")
def _ordre_desk():
    pos = [DESK.find(t) for t in TITRES]
    assert all(p > 0 for p in pos), f"titre introuvable : {list(zip(TITRES, pos))}"
    assert pos == sorted(pos), f"ordre desktop casse : {pos}"


@check("quatre sections, dans l'ordre, en mobile")
def _ordre_mob():
    pos = [MOB.find(t) for t in TITRES]
    assert all(p > 0 for p in pos), f"titre introuvable : {list(zip(TITRES, pos))}"
    assert pos == sorted(pos), f"ordre mobile casse : {pos}"


def main():
    rate = 0
    for nom, f in CHECKS:
        try:
            f()
            print(f"  ok    {nom}")
        except AssertionError as e:
            rate += 1
            print(f"  RATE  {nom} : {e}")
    print(f"{len(CHECKS) - rate}/{len(CHECKS)} checks passes")
    return 1 if rate else 0


if __name__ == "__main__":
    sys.exit(main())
