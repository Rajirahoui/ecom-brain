#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Remplace dans le theme live les chaines que GMC lit comme des promesses fausses.

Trois familles :
  1. l'origine, sous DEUX formulations qu'il faut traiter ensemble :
     « Expedie de France » (11 fois, 5 fichiers) et « expedie depuis la France »
     (11 fois, 3 fichiers dont la fiche generique ch-fiche-produit). Un seul produit
     sur vingt porte le tag entrepot-france, et l'arbitrage du 30/08 accepte la Chine
     a 25 j pour le reste : la mention est fausse sur 19 fiches. Remplacee par
     « Prepare a la commande », qui est vrai partout et deja le mot de la page Livraison.
  2. « livre en 2 a 9 jours* » dans le panier : la fenetre d'UN produit servie a tous.
  3. « Retractation 14 jours » du pied de page : tout le reste du site dit 30 jours.

On lit le fichier depuis le theme live, jamais depuis la copie locale : depuis le 11/09
les generateurs effacent les patchs directs.

Usage :
    python3 gmc_theme.py            # dry-run
    python3 gmc_theme.py --ecrire   # applique
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
THEME = "gid://shopify/OnlineStoreTheme/199887847807"
SAUVEGARDE = Path(__file__).parent / "backup-theme-2026-09-14"

# Ordre significatif : les chaines longues d'abord, sinon la courte les mange.
REMPLACEMENTS = [
    ("Expédié de France, livré en 2 à 9 jours*", "Préparé à la commande, livré en 4 à 20 jours ouvrés"),
    ("Expédié de France, satisfait ou remboursé 30 jours", "Préparé à la commande, satisfait ou remboursé 30 jours"),
    ("Préparé à la commande, puis expédié depuis la France.", "Préparé à la commande."),
    ("Expédié depuis la France, préparé à la commande", "Préparé à la commande"),
    ("Livraison offerte, expédié de France", "Livraison offerte, préparé à la commande"),
    ("Expédié de France, à la commande", "Préparé à la commande"),
    ("Expédié de France", "Préparé à la commande"),
    ("Rétractation 14 jours", "Rétractation 30 jours"),
]

FICHIERS = [
    "sections/ch-accueil.liquid",
    "sections/ch-header.liquid",
    "sections/ch-fiche.liquid",
    "sections/ch-fiche-produit.liquid",
    "sections/ch-aide.liquid",
    "sections/ch-panier.liquid",
    "sections/ch-footer.liquid",
    "snippets/ch-mega-panneau.liquid",
]

LIRE = """query($id:ID!,$f:[String!]){ theme(id:$id){ files(first:20, filenames:$f){
            nodes{ filename body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }"""

ECRIRE_Q = """mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){
                themeFilesUpsert(themeId:$id, files:$f){ userErrors{ filename message } } }"""


def main():
    SAUVEGARDE.mkdir(exist_ok=True)
    noeuds = gql(LIRE, {"id": THEME, "f": FICHIERS})["data"]["theme"]["files"]["nodes"]
    assert len(noeuds) == len(FICHIERS), f"{len(noeuds)} fichiers lus sur {len(FICHIERS)}"

    a_pousser = []
    total = 0
    for n in sorted(noeuds, key=lambda x: FICHIERS.index(x["filename"])):
        avant = n["body"]["content"]
        (SAUVEGARDE / n["filename"].replace("/", "__")).write_text(avant, encoding="utf-8")
        apres = avant
        compte = 0
        for ancien, nouveau in REMPLACEMENTS:
            compte += apres.count(ancien)
            apres = apres.replace(ancien, nouveau)
        # Un garde-fou de volume : un remplacement ne doit jamais perdre de lignes.
        assert apres.count("\n") == avant.count("\n"), f"{n['filename']} a perdu des lignes"
        print(f"  {compte:>2} remplacement(s) dans {n['filename']}")
        total += compte
        if apres != avant:
            a_pousser.append({"filename": n["filename"], "body": {"type": "TEXT", "value": apres}})

    print(f"total : {total} chaines, {len(a_pousser)} fichiers a pousser")
    if not ECRIRE:
        print("\ndry-run, rien ecrit. Relancer avec --ecrire.")
        return

    r = gql(ECRIRE_Q, {"id": THEME, "f": a_pousser})
    print("themeFilesUpsert :", r["data"]["themeFilesUpsert"]["userErrors"] or "OK")


main()
