#!/usr/bin/env python3
"""Remet les avis Estrora depuis une sauvegarde : note, nombre, source et liste.

Pose les memes metachamps que `poser_avis.py` (`custom.avis_note`, `avis_nombre`,
`avis_source`, `avis_liste`), mais pour plusieurs produits a la fois et a l'identique
de la sauvegarde. Un champ absent de la sauvegarde n'est pas ecrit.

Usage :
    python3 Niches/luminaires/build-media/remettre_avis.py --dry-run
    python3 Niches/luminaires/build-media/remettre_avis.py
    python3 Niches/luminaires/build-media/remettre_avis.py --seulement colonne-183-lampadaire-led-variation
"""
import argparse
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import gql  # noqa: E402

SAUVEGARDE = pathlib.Path(__file__).resolve().parents[1] / "avis/_sauvegarde-avis-2026-09-16.json"

TYPES = {
    "avis_note": "number_decimal",
    "avis_nombre": "number_integer",
    "avis_source": "single_line_text_field",
    "avis_liste": "json",
}

Q_PRODUIT = """query($h:String!){ productByHandle(handle:$h){ id title } }"""

M_SET = """
mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
  metafields{ key } userErrors{ field message } } }
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fichier", default=str(SAUVEGARDE))
    ap.add_argument("--seulement", nargs="*", help="handles a traiter, tous sinon")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    produits = json.loads(pathlib.Path(args.fichier).read_text())["produits"]
    if args.seulement:
        inconnus = set(args.seulement) - set(produits)
        if inconnus:
            sys.exit("Absents de la sauvegarde : %s" % ", ".join(sorted(inconnus)))
        produits = {h: produits[h] for h in args.seulement}

    for handle, champs in produits.items():
        produit = gql(Q_PRODUIT, {"h": handle})["productByHandle"]
        if not produit:
            sys.exit("Produit introuvable : %s" % handle)
        liste = champs["avis_liste"]
        if not liste or any(not a.get("texte", "").strip() for a in liste):
            sys.exit("Liste d'avis vide ou avis sans texte : %s" % handle)

        print("%s — %s / 5, %s avis, %d dans le carrousel"
              % (produit["title"], champs["avis_note"], champs["avis_nombre"], len(liste)))
        for a in liste:
            print("    « %s »" % a["texte"])

        metachamps = []
        for cle, type_ in TYPES.items():
            if cle not in champs:
                continue
            valeur = champs[cle]
            if cle == "avis_liste":
                valeur = json.dumps(valeur, ensure_ascii=False)
            metachamps.append({"ownerId": produit["id"], "namespace": "custom",
                               "key": cle, "type": type_, "value": str(valeur)})
        if args.dry_run:
            continue
        rep = gql(M_SET, {"m": metachamps})["metafieldsSet"]
        if rep["userErrors"]:
            sys.exit("metafieldsSet %s : %s" % (handle, rep["userErrors"]))
        print("    poses : %s" % [m["key"] for m in rep["metafields"]])


if __name__ == "__main__":
    main()
