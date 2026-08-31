#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Applique hn_keywords.py aux sections. Remplace du TEXTE, jamais une balise."""
import argparse, sys
from pathlib import Path
from hn_keywords import REECRITURES, MARQUE

SECTIONS = Path(__file__).parent / "sections"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    touches, absents, ambigus, n = {}, [], [], 0

    for fichier, avant, apres, motif in REECRITURES:
        p = SECTIONS / fichier
        s = touches.get(fichier, p.read_text(encoding="utf-8"))
        c = s.count(avant)
        if c == 0:
            absents.append(f"{fichier} : « {avant[:55]} » introuvable"); continue
        touches[fichier] = s.replace(avant, apres)
        n += c
        print(f"  {fichier:28} x{c}  « {avant[:42]} »\n{'':30}-> « {apres[:60]} »   [{motif}]")

    for fichier in list(touches) + [f.name for f in SECTIONS.glob("ch-*.liquid")]:
        p = SECTIONS / fichier
        s = touches.get(fichier, p.read_text(encoding="utf-8"))
        avant_s = s
        for a_, b_ in MARQUE:
            s = s.replace(a_, b_)
        if s != avant_s:
            touches[fichier] = s
            print(f"  {fichier:28} graphie de marque unifiee")

    print(f"\n{n} reecriture(s) de titre sur {len(touches)} fichier(s)")
    for x in absents: print("  ABSENT " + x)
    if a.dry_run:
        print("mode simulation, rien ecrit"); return 1 if absents else 0
    for fichier, contenu in touches.items():
        (SECTIONS / fichier).write_text(contenu, encoding="utf-8")
    print("fichiers ecrits")
    return 1 if absents else 0

if __name__ == "__main__":
    sys.exit(main())
