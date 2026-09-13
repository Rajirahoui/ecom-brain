#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifie la largeur des conteneurs du theme.

Decision de Raji du 2026-09-14 : le plafond passe de 1280 a 1680 px sur TOUT le
site, et le haut des fiches produit partage sa largeur 57/43 entre la galerie et
la colonne d'achat.

Le piege de cette passe : la grille des vignettes, juste sous la grande image,
porte exactement la meme declaration `repeat(2, minmax(0, 1fr))` que la grille
du haut de fiche. La transformer en 57/43 desequilibrerait les miniatures. Les
controles ci-dessous distinguent les deux par le plafond de largeur, que seule
la grille de premier niveau porte.

Usage : python3 verif_largeur.py
Sortie : une ligne par check, code 1 si au moins un echoue.
"""
import re
import sys
from pathlib import Path

RACINE = Path(__file__).parent
# Les feuilles de style comptent : le bloc Conseils de l'accueil portait son plafond
# dans assets/chatelier.css, et une premiere passe qui ne scannait que les sections
# l'a laisse seul a 1280 px au milieu d'un site passe a 1680.
FICHIERS = (sorted(RACINE.glob("sections/*.liquid"))
            + sorted(RACINE.glob("snippets/*.liquid"))
            + sorted(RACINE.glob("assets/*.css")))

PLAFOND = "1680px"
ANCIEN = "1280px"

# Les deux grilles de premier niveau du haut de fiche, une par gabarit.
GRILLES_FICHE = ["sections/ch-fiche-produit.liquid", "sections/ch-fiche.liquid"]
PARTAGE = "minmax(0, 57fr) minmax(0, 43fr)"

ECHECS = []


def exiger(condition, message):
    if condition:
        print("  ok   ", message)
    else:
        print("  ECHEC", message)
        ECHECS.append(message)


def main():
    print("plafond de largeur")
    restants = []
    poses = 0
    for f in FICHIERS:
        t = f.read_text(encoding="utf-8")
        n_anc = t.count(f"max-width: {ANCIEN}")
        n_new = t.count(f"max-width: {PLAFOND}")
        poses += n_new
        if n_anc:
            restants.append(f"{f.name} x{n_anc}")
    exiger(not restants, f"aucun conteneur ne reste a {ANCIEN} : {restants or 'aucun'}")
    exiger(poses >= 27, f"{poses} conteneurs a {PLAFOND}, au moins 27 attendus")

    print("\npartage 57/43 du haut de fiche")
    for rel in GRILLES_FICHE:
        t = (RACINE / rel).read_text(encoding="utf-8")
        # la grille de premier niveau se reconnait a son plafond de largeur
        premier = re.findall(
            r"max-width: %s;[^\"]*?grid-template-columns: ([^;]+);" % re.escape(PLAFOND), t)
        exiger(len(premier) == 1,
               f"{rel} : une seule grille de premier niveau, {len(premier)} trouvee(s)")
        if premier:
            exiger(premier[0].strip() == PARTAGE,
                   f"{rel} : partage {premier[0].strip()!r}, attendu {PARTAGE!r}")
        # la grille des vignettes reste a deux colonnes egales
        vignettes = t.count("grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px")
        exiger(vignettes == 1,
               f"{rel} : la grille des vignettes reste en deux colonnes egales ({vignettes})")

    print(f"\n{len(ECHECS)} echec(s)")
    return 1 if ECHECS else 0


if __name__ == "__main__":
    sys.exit(main())
