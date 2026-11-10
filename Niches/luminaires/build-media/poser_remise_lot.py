#!/usr/bin/env python3
"""Pose une remise automatique « lot » sur un produit : X % ou X € par pièce dès N exemplaires.

Avec `--montant`, le script écrit aussi la remise par pièce dans le métachamp
`custom.remise_lot` (json, clé `q<N>`, en centimes) : le bloc bundle du thème
y lit le prix des cartes, pour que le prix affiché soit celui payé au panier.
En mode `--montant`, la remise se cumule avec les autres remises produit : sur une
même ligne Shopify garde la meilleure (le palier 3 remplace le palier 2), et deux
produits en lot dans un même panier gardent chacun la sienne. Testé le 2026-10-07.

Remise automatique Shopify (pas de code) : le panier et le checkout l'appliquent
seuls. Elle ne se cumule ni avec BIENVENUE10 ni avec une autre remise produit ;
la livraison reste cumulable. Aucune date de fin : une fausse échéance serait une
fausse urgence (gate HALAL).

Usage :
    python3 Niches/luminaires/build-media/poser_remise_lot.py epingle-55-applique-murale-double-tube-55-cm --dry-run
    python3 Niches/luminaires/build-media/poser_remise_lot.py epingle-55-applique-murale-double-tube-55-cm
    ... --montant 4.80 --min 2    (-4,80 € par pièce dès 2 pièces)
"""
import argparse
import datetime
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import gql  # noqa: E402

Q_PRODUIT = """query($h:String!){ productByHandle(handle:$h){ id title
  rl: metafield(namespace:"custom", key:"remise_lot"){ value } } }"""

M_SET = """mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
  metafields{ key } userErrors{ field message } } }"""

M_CREER = """mutation($d:DiscountAutomaticBasicInput!){ discountAutomaticBasicCreate(automaticBasicDiscount:$d){
  automaticDiscountNode{ id } userErrors{ field message } } }"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("handle")
    ap.add_argument("--pourcent", type=int, default=10)
    ap.add_argument("--montant", type=float, help="euros retirés à chaque pièce (remplace --pourcent)")
    ap.add_argument("--min", type=int, default=2, help="exemplaires du produit pour déclencher la remise")
    ap.add_argument("--titre", default="Offre lot : -{p} % dès {n} pièces")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    p = gql(Q_PRODUIT, {"h": args.handle})["productByHandle"]
    if not p:
        sys.exit("Produit introuvable : %s" % args.handle)
    if args.montant:
        if args.titre == ap.get_default("titre"):
            args.titre = "Offre lot : -{m} € par pièce dès {n} pièces"
        valeur = {"discountAmount": {"amount": "%.2f" % args.montant, "appliesOnEachItem": True}}
    else:
        valeur = {"percentage": args.pourcent / 100}
    titre = args.titre.format(p=args.pourcent, n=args.min, m=("%.2f" % (args.montant or 0)).replace(".", ","))
    remise = {
        "title": titre,
        "startsAt": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "minimumRequirement": {"quantity": {"greaterThanOrEqualToQuantity": str(args.min)}},
        "customerGets": {
            "value": valeur,
            "items": {"products": {"productsToAdd": [p["id"]]}},
        },
        "combinesWith": {"orderDiscounts": False, "productDiscounts": bool(args.montant), "shippingDiscounts": True},
    }
    print("%s — %s" % (p["title"], titre))
    print(json.dumps(remise, ensure_ascii=False, indent=1))
    if args.dry_run:
        return
    rep = gql(M_CREER, {"d": remise})["discountAutomaticBasicCreate"]
    if rep["userErrors"]:
        sys.exit("discountAutomaticBasicCreate : %s" % rep["userErrors"])
    print("Créée : %s" % rep["automaticDiscountNode"]["id"])
    if args.montant:
        rl = json.loads(p["rl"]["value"]) if p["rl"] else {}
        rl["q%d" % args.min] = round(args.montant * 100)
        rep = gql(M_SET, {"m": [{"ownerId": p["id"], "namespace": "custom", "key": "remise_lot",
                                 "type": "json", "value": json.dumps(rl)}]})["metafieldsSet"]
        if rep["userErrors"]:
            sys.exit("metafieldsSet remise_lot : %s" % rep["userErrors"])
        print("custom.remise_lot : %s" % rl)


if __name__ == "__main__":
    main()
