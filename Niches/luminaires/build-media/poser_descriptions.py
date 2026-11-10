#!/usr/bin/env python3
"""Pose la description HTML des produits Estrora depuis un fichier JSON.

Le fichier associe un handle a son HTML : {"handle": "<p>…</p>", …}.
Sans --dry-run, chaque produit est reecrit puis relu pour verifier.
Retour arriere : relancer avec la sauvegarde de produits/_sauvegardes/
(meme format : une liste d'objets {handle, descriptionHtml} est acceptee).

Usage :
    python3 Niches/luminaires/build-media/poser_descriptions.py Niches/luminaires/produits/descriptions-2026-10-04.json [--dry-run]
"""
import argparse
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import gql  # noqa: E402

Q_PRODUIT = """
query($h:String!){ productByHandle(handle:$h){ id title descriptionHtml } }
"""

M_DESCRIPTION = """
mutation($p:ProductUpdateInput!){ productUpdate(product:$p){
  product{ handle descriptionHtml } userErrors{ field message } } }
"""


def charger(chemin):
    data = json.loads(pathlib.Path(chemin).read_text())
    if isinstance(data, list):
        return {p["handle"]: p["descriptionHtml"] for p in data}
    return data


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("fichier")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    erreurs = 0
    for handle, html in charger(args.fichier).items():
        produit = gql(Q_PRODUIT, {"h": handle})["productByHandle"]
        if not produit:
            print("INTROUVABLE  %s" % handle)
            erreurs += 1
            continue
        if produit["descriptionHtml"] == html:
            print("inchange     %s" % handle)
            continue
        if args.dry_run:
            print("a ecrire     %s  (%d -> %d car.)" % (handle, len(produit["descriptionHtml"]), len(html)))
            continue
        rep = gql(M_DESCRIPTION, {"p": {"id": produit["id"], "descriptionHtml": html}})["productUpdate"]
        if rep["userErrors"]:
            print("ERREUR       %s  %s" % (handle, rep["userErrors"]))
            erreurs += 1
            continue
        relu = gql(Q_PRODUIT, {"h": handle})["productByHandle"]["descriptionHtml"]
        print("%s %s" % ("ecrit       " if relu == html else "ECART RELU  ", handle))
        erreurs += relu != html

    sys.exit(1 if erreurs else 0)


if __name__ == "__main__":
    main()
