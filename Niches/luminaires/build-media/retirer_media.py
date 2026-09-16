#!/usr/bin/env python3
"""Retire des visuels d'une fiche produit Estrora, par fragment de nom de fichier.

Usage :
    python3 Niches/luminaires/build-media/retirer_media.py <handle> <fragment> [...] [--dry-run]

Exemple :
    python3 Niches/luminaires/build-media/retirer_media.py atelier-27-abat-jour-metal \\
        cabane-atlantique galerie-milanaise --dry-run
"""
import argparse
import json
import pathlib
import sys
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import M_DELETE, gql, nom  # noqa: E402

Q_PRODUIT = """
query($handle:String!){ productByHandle(handle:$handle){ id title media(first:50){ nodes{
  id ... on MediaImage { image { url } } } } } }
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("handle")
    ap.add_argument("fragments", nargs="+")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    produit = gql(Q_PRODUIT, {"handle": args.handle})["productByHandle"]
    if not produit:
        sys.exit("Produit introuvable : %s" % args.handle)
    media = produit["media"]["nodes"]

    vises = [m for m in media if any(f in nom(m) for f in args.fragments)]
    if not vises:
        sys.exit("Aucun visuel ne correspond a %s" % args.fragments)

    print("%s — %d visuels, %d retires" % (produit["title"], len(media), len(vises)))
    for m in vises:
        print("  retire %s" % nom(m))
    if args.dry_run:
        return

    rep = gql(M_DELETE, {"id": produit["id"], "ids": [m["id"] for m in vises]})["productDeleteMedia"]
    if rep["mediaUserErrors"]:
        sys.exit("productDeleteMedia : %s" % rep["mediaUserErrors"])
    print("%d visuel(s) supprime(s)" % len(rep["deletedMediaIds"]))


if __name__ == "__main__":
    main()
