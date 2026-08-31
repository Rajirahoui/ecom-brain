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
