#!/usr/bin/env python3
"""Pose les avis d'un produit Estrora et l'etoile qui va avec.

Metachamps ecrits : `custom.avis_liste` (le carrousel d'avis), `custom.avis_source`,
`custom.avis_nombre` et `custom.avis_note`. Les deux derniers alimentent la ligne
d'etoiles au-dessus du titre, dans `sections/estrora-fiche.liquid` : sans les deux,
la ligne ne s'affiche pas du tout.

Les avis sont repris MOT POUR MOT de la fiche fournisseur. Le gate HALAL interdit
d'en inventer un seul, d'en reformuler un, ou d'inventer un nom complet.

Le fichier d'entree est un JSON : [{"texte":..., "pays":..., "date":...}, ...]

Usage :
    python3 Niches/luminaires/build-media/poser_avis.py <handle> <avis.json> \\
        --source "<phrase d'origine>" --nombre <entier> [--dry-run]
"""
import argparse
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import gql  # noqa: E402

Q_PRODUIT = """query($h:String!){ productByHandle(handle:$h){ id title } }"""

M_SET = """
mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
  metafields{ key type } userErrors{ field message } } }
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("handle")
    ap.add_argument("fichier")
    ap.add_argument("--source", required=True, help="d'ou viennent les avis, affichable")
    ap.add_argument("--nombre", type=int, required=True, help="nombre d'avis sur la fiche d'origine")
    ap.add_argument("--note", type=float, required=True, help="note moyenne reelle, sur 5")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    avis = json.loads(pathlib.Path(args.fichier).read_text())
    if not isinstance(avis, list) or not avis:
        sys.exit("Le fichier doit contenir une liste d'avis non vide.")
    for a in avis:
        if not a.get("texte", "").strip():
            sys.exit("Un avis sans texte : %s" % a)

    produit = gql(Q_PRODUIT, {"h": args.handle})["productByHandle"]
    if not produit:
        sys.exit("Produit introuvable : %s" % args.handle)

    print("%s — %d avis" % (produit["title"], len(avis)))
    for a in avis:
        print("  « %s »  (%s, %s)" % (a["texte"], a.get("pays", "?"), a.get("date", "?")))
    print("  source : %s" % args.source)
    print("  nombre : %d" % args.nombre)
    print("  note   : %s / 5" % args.note)
    if args.dry_run:
        return

    champs = [
        {"ownerId": produit["id"], "namespace": "custom", "key": "avis_liste",
         "type": "json", "value": json.dumps(avis, ensure_ascii=False)},
        {"ownerId": produit["id"], "namespace": "custom", "key": "avis_source",
         "type": "single_line_text_field", "value": args.source},
        {"ownerId": produit["id"], "namespace": "custom", "key": "avis_nombre",
         "type": "number_integer", "value": str(args.nombre)},
        {"ownerId": produit["id"], "namespace": "custom", "key": "avis_note",
         "type": "number_decimal", "value": ("%.1f" % args.note)},
    ]
    rep = gql(M_SET, {"m": champs})["metafieldsSet"]
    if rep["userErrors"]:
        sys.exit("metafieldsSet : %s" % rep["userErrors"])
    print("poses : %s" % [m["key"] for m in rep["metafields"]])


if __name__ == "__main__":
    main()
