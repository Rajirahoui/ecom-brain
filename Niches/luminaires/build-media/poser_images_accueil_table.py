#!/usr/bin/env python3
"""Téléverse dans Fichiers les images de l'accueil table basse (2026-10-22).

Les recadrages sont faits depuis les images de la fiche en ligne, dans
`assets/sections/accueil-table-basse-v1/`. Le gabarit d'accueil les appelle par leur nom
(`shopify://shop_images/<nom>`) : on vérifie donc que Shopify a gardé le nom exact.

Usage : python3 Niches/luminaires/build-media/poser_images_accueil_table.py
"""
import pathlib
import sys

from poser_sections import attendre, televerser
from swap_galet_media import gql

DOSSIER = pathlib.Path(__file__).resolve().parents[1] / "assets/sections/accueil-table-basse-v1"

ALTS = {
    "estrora-accueil-hero-pc.jpg": "Table basse relevable Estrora fermée dans un salon clair, devant un canapé crème",
    "estrora-accueil-hero-mobile.jpg": "Table basse relevable Estrora fermée dans un salon clair, devant un canapé crème",
    "estrora-accueil-canape.jpg": "Vue depuis le canapé sur la table basse relevable Estrora, plateau levé face à la télé",
    "estrora-accueil-recevoir.jpg": "Table basse Estrora dépliée en table à manger et dressée pour quatre dans le salon",
    "estrora-accueil-rangement.jpg": "Coffre ouvert de la table basse relevable Estrora, avec un plaid, des télécommandes et des jeux rangés",
    "estrora-accueil-gros-plan-bois.jpg": "Gros plan sur le décor bois brun et une charnière de la table basse Estrora",
    "estrora-accueil-gros-plan-bras.jpg": "Gros plan sur les bras de levage en métal noir de la table basse relevable Estrora",
    "estrora-accueil-gros-plan-tiroir.jpg": "Tiroir en tissu noir ouvert sur l'étagère basse de la table basse Estrora",
    "estrora-histoire-trois-positions.jpg": "Table basse relevable Estrora, ses deux plateaux levés, dans un salon clair",
}

Q_NOMS = """
query($q:String!){ files(first:50, query:$q){ nodes{ ... on MediaImage{ id image{ url } } } } }
"""


def main():
    ids = []
    for nom, alt in ALTS.items():
        ids.append(televerser(DOSSIER / nom, alt))
        print("envoyé", nom)
    if not attendre(ids, patience=180):
        sys.exit("Fichiers pas prêts après 3 min")
    urls = [n["image"]["url"] for n in gql("query($ids:[ID!]!){ nodes(ids:$ids){ ... on MediaImage{ image{ url } } } }",
                                             {"ids": ids})["nodes"]]
    for nom, url in zip(ALTS, urls):
        garde = url.split("?")[0].rsplit("/", 1)[1] == nom
        print("%s %s" % ("ok " if garde else "RENOMMÉ", url))


if __name__ == "__main__":
    main()
