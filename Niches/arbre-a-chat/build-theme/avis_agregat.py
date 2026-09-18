#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose la note agregee du catalogue en metachamp de BOUTIQUE.

Le heros de l'accueil ne parle d'aucun produit : sa note est celle de la
boutique entiere. Elle ne peut donc pas venir d'un metachamp produit, et elle
n'est pas non plus a ecrire en dur dans le theme, ou elle deviendrait fausse au
premier relevé suivant.

Le chiffre est une moyenne PONDEREE par le nombre de notes, calculee par
`avis_collecte.py` sur les seuls produits en vente qui ont des notes. Au
2026-09-17 : 4,9 sur 6 554 notes, neuf produits. Le jouet a macher en apporte
3 766 a lui seul, soit 57 % : c'est ecrit ici pour que personne ne le
redecouvre plus tard en croyant a une erreur.

Usage : python3 avis_agregat.py            essai a blanc
        python3 avis_agregat.py --ecrire   ecrit
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

AVIS = Path(__file__).parent / "avis"

M_SET = """mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
  metafields{ key namespace } userErrors{ field message } } }"""
LIRE_SHOP = "{ shop { id } }"
RELU = """{ shop { metafield(namespace:"fiche", key:"avis_agregat"){ value } } }"""


def main():
    ecrire = "--ecrire" in sys.argv
    fichiers = sorted(AVIS.glob("releve-*.json"))
    if not fichiers:
        raise SystemExit("ARRET : aucun releve. Lancer avis_collecte.py.")
    releve = json.loads(fichiers[-1].read_text())
    ag = releve["agregat"]
    charge = {"note": ag["note"], "n": ag["notes"],
              "produits": ag["produits_notes"], "releve_le": releve["releve_le"]}
    print(f"releve : {fichiers[-1].name}")
    print(f"  {charge['note']}/5 sur {charge['n']} notes, "
          f"{charge['produits']} produits en vente notes")
    if not ecrire:
        print("Essai a blanc. Relancer avec --ecrire.")
        return 0

    shop = gql(LIRE_SHOP)["data"]["shop"]["id"]
    r = gql(M_SET, {"m": [{"ownerId": shop, "namespace": "fiche",
                           "key": "avis_agregat", "type": "json",
                           "value": json.dumps(charge, ensure_ascii=False)}]})
    err = r["data"]["metafieldsSet"]["userErrors"]
    if err:
        raise SystemExit(f"ARRET : {err}")
    relu = gql(RELU)["data"]["shop"]["metafield"]
    print("Ecrit. Relecture :", relu["value"] if relu else "ECHEC, metachamp absent")
    return 0 if relu else 1


sys.exit(main())
