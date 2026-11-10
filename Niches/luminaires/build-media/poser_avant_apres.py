#!/usr/bin/env python3
"""Pose les deux images du curseur avant / apres d'une fiche Estrora.

Metachamps ecrits (file_reference) : `custom.avant_apres_avant` et
`custom.avant_apres_apres`, lus par `blocks/estrora-avant-apres.liquid`. Le gabarit
produit est commun a toutes les fiches : une fiche sans ces deux metachamps
n'affiche pas la section.

Les deux images doivent avoir le meme cadrage, sinon le curseur fait sauter la piece.
Un PNG est converti en JPEG (qualite 88) avant l'envoi : meme rendu, poids divise.

Usage :
    python3 Niches/luminaires/build-media/poser_avant_apres.py <handle> <avant> <apres> \\
        --alt-avant "..." --alt-apres "..." [--dry-run]
"""
import argparse
import pathlib
import sys
import tempfile

from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from poser_sections import attendre, televerser  # noqa: E402
from swap_galet_media import gql  # noqa: E402

Q_PRODUIT = """query($h:String!){ productByHandle(handle:$h){ id title } }"""

M_SET = """
mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
  metafields{ key } userErrors{ field message } } }
"""


def en_jpeg(chemin, dossier, nom):
    sortie = pathlib.Path(dossier) / (nom + ".jpg")
    Image.open(chemin).convert("RGB").save(sortie, quality=88, optimize=True, progressive=True)
    return sortie


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("handle")
    ap.add_argument("avant")
    ap.add_argument("apres")
    ap.add_argument("--alt-avant", required=True)
    ap.add_argument("--alt-apres", required=True)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    produit = gql(Q_PRODUIT, {"h": args.handle})["productByHandle"]
    if not produit:
        sys.exit("Produit introuvable : %s" % args.handle)
    avant, apres = pathlib.Path(args.avant), pathlib.Path(args.apres)
    for c in (avant, apres):
        if not c.exists():
            sys.exit("Image absente : %s" % c)
    ta, tb = Image.open(avant).size, Image.open(apres).size
    print("%s\n  avant : %s %s\n  apres : %s %s" % (produit["title"], avant.name, ta, apres.name, tb))
    if ta[0] * tb[1] != tb[0] * ta[1]:
        sys.exit("Les deux images n'ont pas le meme format : le curseur les deformerait.")
    if args.dry_run:
        return

    with tempfile.TemporaryDirectory() as tmp:
        base = "%s-avant-apres" % args.handle
        ids = [televerser(en_jpeg(avant, tmp, base + "-1-avant"), args.alt_avant),
               televerser(en_jpeg(apres, tmp, base + "-2-apres"), args.alt_apres)]
    if not attendre(ids):
        sys.exit("Fichiers pas prets apres 90 s : %s" % ids)

    rep = gql(M_SET, {"m": [
        {"ownerId": produit["id"], "namespace": "custom", "key": "avant_apres_avant",
         "type": "file_reference", "value": ids[0]},
        {"ownerId": produit["id"], "namespace": "custom", "key": "avant_apres_apres",
         "type": "file_reference", "value": ids[1]},
    ]})["metafieldsSet"]
    if rep["userErrors"]:
        sys.exit("metafieldsSet : %s" % rep["userErrors"])
    print("poses : %s" % [m["key"] for m in rep["metafields"]])


if __name__ == "__main__":
    main()
