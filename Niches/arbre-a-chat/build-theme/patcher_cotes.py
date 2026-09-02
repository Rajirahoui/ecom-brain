#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Nettoie le schema cote de l'onglet Infos du Massif.

Ne garde que la hauteur, seule cote sourcee sur la reference AMT0279BG.
Retire les trois « a constater » du desktop, les deux chiffres non sources
du mobile (60 cm de large, 45 cm de profondeur) et la legende d'aveu.

Usage : python3 patcher_cotes.py [--dry-run]
"""
import re
import sys
from pathlib import Path

FICHE = Path(__file__).parent / "sections" / "ch-fiche.liquid"

# Chaque entree : une expression qui doit matcher exactement N fois, et sa remplacante.
RETRAITS = [
    # desktop : trait de base, ses deux points, l'etiquette base, l'etiquette profondeur
    (r'\s*<div style="position: absolute; left: 24%; right: 22%; bottom: 56px; height: 1\.5px; background: #B4532A;"></div>', 1),
    (r'\s*<div style="position: absolute; left: calc\(24% - 3px\); bottom: 53px; width: 7px; height: 7px; border-radius: 50%; background: #B4532A;"></div>', 1),
    (r'\s*<div style="position: absolute; right: calc\(22% - 3px\); bottom: 53px; width: 7px; height: 7px; border-radius: 50%; background: #B4532A;"></div>', 1),
    (r'\s*<div style="position: absolute; left: 44%; bottom: 30px;[^>]*>base à constater</div>', 1),
    (r'\s*<div style="position: absolute; right: 26px; bottom: 78px;[^>]*>profondeur à constater</div>', 1),
    # desktop : le pointeur vers la niche et son etiquette « O a constater »
    (r'\s*<div style="position: absolute; left: 46%; top: 52%; width: 62px; height: 1\.5px; background: #B4532A;"></div>', 1),
    (r'\s*<div style="position: absolute; left: calc\(46% - 3px\); top: calc\(52% - 3px\); width: 7px; height: 7px; border-radius: 50%; background: #B4532A;"></div>', 1),
    (r'\s*<div style="position: absolute; left: calc\(46% \+ 56px\); top: calc\(52% - 11px\);[^>]*>Ø à constater</div>', 1),
    # mobile : trait de base, ses deux points, et le bloc des deux chiffres non sources
    (r'\s*<div style="position: absolute; left: 26%; right: 26%; bottom: 44px; height: 1\.5px; background: #B4532A;"></div>', 1),
    (r'\s*<div style="position: absolute; left: calc\(26% - 3px\); bottom: 41px; width: 7px; height: 7px; border-radius: 50%; background: #B4532A;"></div>', 1),
    (r'\s*<div style="position: absolute; right: calc\(26% - 3px\); bottom: 41px; width: 7px; height: 7px; border-radius: 50%; background: #B4532A;"></div>', 1),
    (r'\s*<div style="position: absolute; left: 0; right: 0; bottom: 20px; display: flex; justify-content: center; gap: 8px;">\s*<span[^>]*>60 CM de large</span>\s*<span[^>]*>45 CM de profondeur</span>\s*</div>', 1),
    # mobile : le pointeur vers la niche et son etiquette
    (r'\s*<div style="position: absolute; left: 50%; top: 50%; right: 44px; height: 1\.5px; background: #B4532A;"></div>', 1),
    (r'\s*<div style="position: absolute; left: calc\(50% - 3px\); top: calc\(50% - 3px\); width: 7px; height: 7px; border-radius: 50%; background: #B4532A;"></div>', 1),
    (r'\s*<div style="position: absolute; right: 6px; top: calc\(50% - 11px\);[^>]*>Ø à constater</div>', 1),
]

# la legende existe en deux mises en forme, desktop et mobile : on ne remplace
# que son texte, sans toucher au style de chacune
LEGENDE = r'Cotes en cours de constat, fiche fournisseur réf\. AMT0279BG'
LEGENDE_NEUVE = 'Hauteur de la fiche fournisseur, réf. AMT0279BG'


def main():
    s = FICHE.read_text(encoding="utf-8")
    for motif, attendu in RETRAITS:
        n = len(re.findall(motif, s))
        if n != attendu:
            raise SystemExit(f"ECHEC : {n} match au lieu de {attendu} pour {motif[:70]}")
        s = re.sub(motif, "", s)
    n = len(re.findall(LEGENDE, s))
    if n != 2:
        raise SystemExit(f"ECHEC : legende trouvee {n} fois, attendu 2 (desktop et mobile)")
    s = re.sub(LEGENDE, LEGENDE_NEUVE, s)

    for interdit in ("à constater", "60 CM de large", "45 CM de profondeur", "Cotes en cours de constat"):
        if interdit in s:
            raise SystemExit(f"ECHEC : « {interdit} » survit dans la section")
    if s.count("144 à 180 CM") != 2:
        raise SystemExit(f"ECHEC : la hauteur apparait {s.count('144 à 180 CM')} fois, attendu 2")

    print("  retire : 3 etiquettes « a constater » (desktop)")
    print("  retire : 60 CM de large et 45 CM de profondeur (mobile, chiffres non sources)")
    print("  retire : les traits et points de base et de niche, desktop et mobile")
    print("  garde  : 144 a 180 CM, desktop et mobile")
    print("  legende : « Hauteur de la fiche fournisseur, ref. AMT0279BG »")
    if "--dry-run" in sys.argv:
        print("\n(dry-run, rien ecrit)")
        return
    FICHE.write_text(s, encoding="utf-8")
    print("\nsections/ch-fiche.liquid ecrit")


if __name__ == "__main__":
    main()
