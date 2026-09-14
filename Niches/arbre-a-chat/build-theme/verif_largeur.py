#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifie la largeur des conteneurs du theme.

Decision de Raji du 2026-09-14, apres un essai a 1680 px sur tout le site :
le site revient a 1280 px PARTOUT, sauf deux conteneurs par gabarit de fiche
produit, qui restent a 1680 :

  - le fil d'Ariane, pour qu'il commence a la verticale du bord de la photo,
  - le bloc image et texte du haut, partage 57/43 entre galerie et achat.

Consequence assumee par Raji : l'en-tete revient a 1280 et sera donc plus
etroit que le bloc produit, d'environ 200 px de chaque cote sur un ecran de
1920. C'est un choix, pas un oubli.

Deux pieges que ce fichier garde :
  - la grille des vignettes, sous la grande image, porte la meme declaration
    `repeat(2, minmax(0, 1fr))` que la grille du haut de fiche. On les
    distingue par le plafond de largeur, que seule celle du haut porte.
  - le bloc Conseils tient son plafond dans assets/chatelier.css, pas dans une
    section : une premiere passe qui ne scannait que les sections l'a laisse
    seul a 1280 au milieu d'un site passe a 1680. Les feuilles de style sont
    donc dans le perimetre.

Usage : python3 verif_largeur.py
Sortie : une ligne par check, code 1 si au moins un echoue.
"""
import re
import sys
from pathlib import Path

RACINE = Path(__file__).parent

# Par defaut ce harnais lit le THEME EN LIGNE, pas le disque.
#
# Pourquoi : le 14/09, le revert a 1280 a ete applique en local, commite, et
# valide ici meme avec « 0 echec ». Le theme en ligne, lui, est reste a 1680 px
# pendant toute la journee, et c'est Raji qui l'a vu, pas le harnais. Un controle
# qui lit le disque ne prouve rien sur ce que le client recoit.
#
# `--local` garde l'ancien comportement, utile avant un push.
LOCAL = "--local" in sys.argv
THEME = "gid://shopify/OnlineStoreTheme/199887847807"


def _charger():
    if LOCAL:
        chemins = (sorted(RACINE.glob("sections/*.liquid"))
                   + sorted(RACINE.glob("snippets/*.liquid"))
                   + sorted(RACINE.glob("assets/*.css")))
        return {p.name: p.read_text(encoding="utf-8") for p in chemins}, "disque"

    sys.path.insert(0, str(RACINE))
    from shopify import gql  # noqa: E402

    q = """query($id:ID!,$c:String){ theme(id:$id){ files(first:250, after:$c){
             pageInfo{hasNextPage endCursor}
             nodes{ filename body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
    out, curseur = {}, None
    while True:  # theme.files plafonne a 250, le theme en compte plus de 500
        d = gql(q, {"id": THEME, "c": curseur})["data"]["theme"]["files"]
        for n in d["nodes"]:
            f = n["filename"]
            if f.startswith(("sections/", "snippets/")) and f.endswith(".liquid") \
               or f.startswith("assets/") and f.endswith(".css"):
                out[f.split("/")[-1]] = (n["body"] or {}).get("content", "") or ""
        if not d["pageInfo"]["hasNextPage"]:
            break
        curseur = d["pageInfo"]["endCursor"]
    return out, "theme en ligne"


CONTENUS, SOURCE = _charger()
FICHIERS = sorted(CONTENUS)

SITE = "1280px"
FICHE = "1680px"
PARTAGE = "minmax(0, 57fr) minmax(0, 43fr)"

# Les seuls fichiers autorises a porter le plafond large, et combien de fois.
LARGES = {"ch-fiche-produit.liquid": 2, "ch-fiche.liquid": 2}

ECHECS = []


def exiger(condition, message):
    if condition:
        print("  ok   ", message)
    else:
        print("  ECHEC", message)
        ECHECS.append(message)


def main():
    print(f"source lue : {SOURCE} ({len(FICHIERS)} fichiers)")
    print("le plafond large ne vit que sur les fiches produit")
    trouves = {}
    for f in FICHIERS:
        n = CONTENUS[f].count(f"max-width: {FICHE}")
        if n:
            trouves[f] = n
    exiger(trouves == LARGES,
           f"conteneurs a {FICHE} : {trouves}, attendu {LARGES}")

    print(f"\nle reste du site est revenu a {SITE}")
    for f in FICHIERS:
        t = CONTENUS[f]
        if f in LARGES:
            continue
        # tout fichier qui portait un plafond doit en porter un a la largeur du site
        if "max-width: " in t and re.search(r"max-width: 1\d{3}px", t):
            exiger(f"max-width: {FICHE}" not in t,
                   f"{f} ne porte plus le plafond large")

    print("\nle haut de fiche, ses deux conteneurs larges")
    for nom in LARGES:
        t = CONTENUS[nom]
        fil = re.findall(
            r"max-width: %s; margin: 0 auto; padding: 22px 32px 0 32px" % re.escape(FICHE), t)
        exiger(len(fil) == 1, f"{nom} : le fil d'Ariane est large ({len(fil)})")
        grille = re.findall(
            r"max-width: %s;[^\"]*?grid-template-columns: ([^;]+);" % re.escape(FICHE), t)
        exiger(len(grille) == 1,
               f"{nom} : une seule grille de premier niveau ({len(grille)})")
        if grille:
            exiger(grille[0].strip() == PARTAGE,
                   f"{nom} : partage {grille[0].strip()!r}, attendu {PARTAGE!r}")
        exiger(t.count("grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px") == 1,
               f"{nom} : la grille des vignettes reste en deux colonnes egales")

    print(f"\n{len(ECHECS)} echec(s)")
    return 1 if ECHECS else 0


if __name__ == "__main__":
    sys.exit(main())
