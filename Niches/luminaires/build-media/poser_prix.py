#!/usr/bin/env python3
"""Pose le prix des variantes d'un produit Estrora.

Un prix pour toutes les variantes, ou un prix par variante avec --par-variante
« titre=prix ». Les titres sont ceux de l'option, tels qu'ils s'affichent.

Usage :
    python3 Niches/luminaires/build-media/poser_prix.py <handle> 74.99 [--dry-run]
    python3 Niches/luminaires/build-media/poser_prix.py <handle> --par-variante "18 × 24 cm=119.00" …
    python3 Niches/luminaires/build-media/poser_prix.py <handle> 255.54 --barre 319.43 [--dry-run]
"""
import argparse
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import gql  # noqa: E402

Q_PRODUIT = """
query($h:String!){ productByHandle(handle:$h){ id title status
  variants(first:50){ nodes{ id title price compareAtPrice } } } }
"""

M_PRIX = """
mutation($id:ID!,$v:[ProductVariantsBulkInput!]!){
  productVariantsBulkUpdate(productId:$id, variants:$v){
    productVariants{ title price compareAtPrice } userErrors{ field message } } }
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("handle")
    ap.add_argument("prix", nargs="?", help="prix applique a toutes les variantes, ex. 74.99")
    ap.add_argument("--par-variante", nargs="+", default=[], metavar="TITRE=PRIX")
    ap.add_argument("--barre", help="prix barre (compareAtPrice) applique aux memes variantes")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if not args.prix and not args.par_variante:
        sys.exit("Donner un prix global, ou --par-variante.")

    produit = gql(Q_PRODUIT, {"h": args.handle})["productByHandle"]
    if not produit:
        sys.exit("Produit introuvable : %s" % args.handle)

    sur_mesure = {}
    for e in args.par_variante:
        if "=" not in e:
            sys.exit("Format attendu TITRE=PRIX, recu : %s" % e)
        titre, valeur = e.rsplit("=", 1)
        sur_mesure[titre.strip()] = valeur.strip()

    lignes, inconnus = [], list(sur_mesure)
    for v in produit["variants"]["nodes"]:
        neuf = sur_mesure.get(v["title"], args.prix)
        if neuf is None:
            continue
        if v["title"] in inconnus:
            inconnus.remove(v["title"])
        lignes.append({"id": v["id"], "price": neuf, "titre": v["title"], "avant": v["price"],
                       "barre_avant": v["compareAtPrice"]})

    if inconnus:
        sys.exit("Variantes introuvables : %s" % inconnus)

    print("%s (%s)" % (produit["title"], produit["status"]))
    for l in lignes:
        print("  %-28s %8s €  ->  %8s €" % (l["titre"], l["avant"], l["price"]))
        if args.barre:
            print("  %-28s %8s €  ->  %8s €  (barre)" % ("", l["barre_avant"], args.barre))
    if args.dry_run:
        return

    rep = gql(M_PRIX, {"id": produit["id"],
                       "v": [dict({"id": l["id"], "price": l["price"]},
                                  **({"compareAtPrice": args.barre} if args.barre else {}))
                             for l in lignes]})["productVariantsBulkUpdate"]
    if rep["userErrors"]:
        sys.exit("productVariantsBulkUpdate : %s" % rep["userErrors"])
    print("%d variantes mises a jour" % len(rep["productVariants"]))


if __name__ == "__main__":
    main()
