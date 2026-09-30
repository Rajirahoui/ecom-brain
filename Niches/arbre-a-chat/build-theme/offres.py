#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le moteur d'offres. Ce qui tourne ne touche jamais au prix d'un produit.

Une baisse de prix se refere au prix le plus bas des 30 jours precedents : en la
repetant chaque jour, il ne resterait plus rien a barrer au bout de trois jours,
et le barre deviendrait faux. Un cadeau, une remise panier et une remise sur un
second article n'annoncent aucune baisse sur le produit principal, donc ils
peuvent revenir tous les trois jours sans rien abimer.

Usage : python3 offres.py            affiche l'offre du jour
        python3 offres.py snapshot   ecrit l'etat d'avant, filet de retour arriere
"""
import datetime as dt
import json
import sys

sys.path.insert(0, ".")

ROTATION = [
    {
        "cle": "herbe-offerte",
        "type": "cadeau",
        "titre": "L'herbe à chat offerte avec tout arbre",
        "badge": "14,90 € OFFERTS",
        "bandeau": "L'HERBE À CHAT OFFERTE AVEC TOUT ARBRE",
        "cible": "arbres-a-chat",
    },
    {
        "cle": "vingt-des-deux-cents",
        "type": "panier",
        "titre": "20 € de remise dès 200 € d'achat",
        "badge": "20 € DE REMISE",
        "bandeau": "20 € DE REMISE DÈS 200 € D'ACHAT",
        "cible": "tout",
    },
    {
        "cle": "griffoir-moitie-prix",
        "type": "second_article",
        "titre": "Le griffoir vertical à -50 % avec tout arbre",
        "badge": "ÉCONOMISEZ 32 €",
        "bandeau": "LE GRIFFOIR VERTICAL À -50 % AVEC TOUT ARBRE",
        "cible": "arbres-a-chat",
    },
]


def offre_du_jour(jour=None):
    """Le creneau du jour. Deterministe : deux appels le meme jour rendent le meme."""
    jour = jour or dt.date.today()
    return ROTATION[jour.toordinal() % len(ROTATION)]


def fin_de_journee(maintenant=None):
    """Minuit du jour en cours, la date que le minuteur decompte."""
    maintenant = maintenant or dt.datetime.now()
    return maintenant.replace(hour=23, minute=59, second=0, microsecond=0)


def snapshot(chemin=None):
    """L'etat d'avant, pour que retour_offres.py puisse tout remettre."""
    from shopify import gql

    chemin = chemin or f"snapshot-offres-{dt.date.today()}.json"
    etat = {
        "remises": gql(
            "{discountNodes(first:50){nodes{id discount{"
            "... on DiscountAutomaticBxgy{title status startsAt endsAt}"
            "... on DiscountAutomaticBasic{title status startsAt endsAt}}}}}"
        )["data"]["discountNodes"]["nodes"],
        "produits": gql(
            "{products(first:100){nodes{handle variants(first:3)"
            "{nodes{id price compareAtPrice}}}}}"
        )["data"]["products"]["nodes"],
        "pris_le": dt.datetime.now().isoformat(),
    }
    with open(chemin, "w") as f:
        json.dump(etat, f, ensure_ascii=False, indent=1)
    print(f"snapshot ecrit : {chemin}")
    return chemin


if __name__ == "__main__":
    if sys.argv[1:2] == ["snapshot"]:
        snapshot()
    else:
        o = offre_du_jour()
        print(json.dumps({**o, "fin": fin_de_journee().isoformat()}, ensure_ascii=False, indent=1))
