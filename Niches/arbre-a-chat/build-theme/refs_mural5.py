#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Range les photos fournisseur de l'AMT0379 et les trie par coloris.

  python3 refs_mural5.py --ranger    copie depuis _brut, une fois
  python3 refs_mural5.py             ce qui est range, par coloris

La galerie AliExpress est COMMUNE aux deux coloris : c'est elle le piege. Une
photo du meuble noir servant de verrou produit sur la fiche bois clair ferait
generer un meuble que l'acheteur ne recevra pas.

Le tri vient de l'inspection a l'oeil de la planche contact du 27/09, gardee
dans _brut/_planche-contact.png a cote des photos.
"""
import shutil
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[3]
NICHE = RACINE / "Niches" / "arbre-a-chat"
REFS = NICHE / "refs" / "chat-m4-mural5"
SOURCE = REFS / "_brut"          # les 21 photos telechargees le 27/09, versionnees

# Ecartees par le gate : une femme est assise dans le canape sur ces deux la.
ECARTEES = ["g02.jpg", "d06.jpg"]

# Tri releve a l'oeil sur la planche contact du 27/09, puis corrige : d05 est la
# version NOIRE de l'infographie g03, elle etait rangee en clair. Le tri est
# symetrique, 8 et 8, parce que chaque visuel du fournisseur existe dans les deux
# coloris. C'est le desequilibre 9 contre 7 qui a fait trouver l'erreur.
TRI_CLAIR = ["g01.jpg", "g03.jpg", "g04.jpg", "g08.jpg", "pack-BG.jpg",
             "d02.jpg", "d03.jpg", "d04.jpg"]
TRI_NOIR = ["g05.jpg", "g06.jpg", "g07.jpg", "pack-BK.jpg",
            "d05.jpg", "d07.jpg", "d08.jpg", "d09.jpg"]
AVIS = ["avis1.jpg", "avis2.jpg"]

# Matieres reelles, relevees a la loupe sur d03 (clair) et d08 (noir) le 27/09.
# Elles ne sont PAS les memes d'un coloris a l'autre : le poteau du noir est
# gaine de sisal TEINTE NOIR, pas de sisal naturel. Consommees par la consigne de
# generation (carrousel_mural5) et par la copy (mural5_contenu.json), pour que
# ni un rendu ni une phrase ne decrive une matiere que l'acheteur ne recevra pas.
MATIERES = {
    "clair": {
        "bois": "contreplaque clair",
        "poteau": "sisal naturel ecru",
        "tapis": "sisal naturel ecru, bordure de corde ecrue",
        "marches": "feutre beige",
        "coussins": "peluche ecrue",
    },
    "noir": {
        "bois": "bois brun noyer, chant de contreplaque clair visible",
        "poteau": "sisal teinte noir",
        "tapis": "sisal naturel ecru, bordure noire",
        "marches": "feutre gris fonce",
        "coussins": "peluche noire",
    },
}

CLAIR = [REFS / "produit" / "clair" / n for n in TRI_CLAIR]
NOIR = [REFS / "produit" / "noir" / n for n in TRI_NOIR]
VERROU = {"clair": REFS / "produit" / "clair" / "pack-BG.jpg",
          "noir": REFS / "produit" / "noir" / "pack-BK.jpg"}


def ranger():
    """Copie les photos du coloris, PUIS retire du dossier tout ce qui n'est pas
    dans sa liste.

    Sans ce menage, corriger le tri ne corrige rien : l'incident d05 du 27/09 se
    rejouerait a l'identique, la photo du mauvais coloris survivant a la relance
    pendant que `lire()` annonce un dossier propre, puisqu'il ne rend que les
    fichiers DE la liste.
    """
    for coloris, noms in (("clair", TRI_CLAIR), ("noir", TRI_NOIR)):
        d = REFS / "produit" / coloris
        d.mkdir(parents=True, exist_ok=True)
        for n in noms:
            shutil.copy2(SOURCE / n, d / n)
        intrus = [p for p in d.iterdir()
                  if p.is_file() and not p.name.startswith(".") and p.name not in noms]
        for p in intrus:
            p.unlink()
        print(f"  {coloris} : {len(noms)} photos"
              + (f", {len(intrus)} retiree(s) : {', '.join(p.name for p in intrus)}"
                 if intrus else ""))
    d = REFS / "avis"
    d.mkdir(parents=True, exist_ok=True)
    for n in AVIS:
        shutil.copy2(SOURCE / n, d / n)
    print(f"  avis : {len(AVIS)} photos")
    print(f"  ecartees, jamais copiees : {', '.join(ECARTEES)}")


def lire():
    for coloris, jeu in (("clair", CLAIR), ("noir", NOIR)):
        presents = [p.name for p in jeu if p.exists()]
        print(f"{coloris:6s} {len(presents)}/{len(jeu)} : {', '.join(presents)}")


if __name__ == "__main__":
    if "--ranger" in sys.argv:
        ranger()
    lire()
