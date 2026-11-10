#!/usr/bin/env python3
"""Pose les textes du bundle (`custom.offre`) et efface `custom.sans_offre`.

Lit `Niches/luminaires/produits/offres-bundle-2026-10-07.json` :
  - `produits.<handle>.offre` devient le metachamp `custom.offre` (json) du produit ;
  - chaque handle de `sans_offre_efface` perd `custom.sans_offre`, et le bundle y revient.

Usage :
    python3 Niches/luminaires/build-media/poser_offres.py --dry-run
    python3 Niches/luminaires/build-media/poser_offres.py
"""
import argparse
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import gql  # noqa: E402

FICHIER = pathlib.Path(__file__).resolve().parents[1] / "produits/offres-bundle-2026-10-07.json"

Q_PRODUIT = """query($h:String!){ productByHandle(handle:$h){ id title
  o: metafield(namespace:"custom", key:"offre"){ value }
  so: metafield(namespace:"custom", key:"sans_offre"){ value } } }"""

M_SET = """mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
  metafields{ key } userErrors{ field message } } }"""

M_DEL = """mutation($m:[MetafieldIdentifierInput!]!){ metafieldsDelete(metafields:$m){
  deletedMetafields{ key } userErrors{ field message } } }"""


def produit(handle):
    p = gql(Q_PRODUIT, {"h": handle})["productByHandle"]
    if not p:
        sys.exit("Produit introuvable : %s" % handle)
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fichier", default=str(FICHIER))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    d = json.loads(pathlib.Path(args.fichier).read_text())

    for handle, champs in d["produits"].items():
        p = produit(handle)
        offre = champs["offre"]
        noms = [offre[k] for k in ("nom1", "nom2", "nom3") if offre.get(k)]
        print("%s — %s%s" % (p["title"], " / ".join(noms),
                             "  [remplace : %s]" % json.loads(p["o"]["value"]).get("nom1") if p["o"] else ""))
        if args.dry_run:
            continue
        rep = gql(M_SET, {"m": [{"ownerId": p["id"], "namespace": "custom", "key": "offre",
                                 "type": "json", "value": json.dumps(offre, ensure_ascii=False)}]})["metafieldsSet"]
        if rep["userErrors"]:
            sys.exit("metafieldsSet %s : %s" % (handle, rep["userErrors"]))

    for handle in d.get("sans_offre_efface", []):
        p = produit(handle)
        print("%s — sans_offre %s" % (p["title"], "efface" if p["so"] else "deja absent"))
        if args.dry_run or not p["so"]:
            continue
        rep = gql(M_DEL, {"m": [{"ownerId": p["id"], "namespace": "custom", "key": "sans_offre"}]})["metafieldsDelete"]
        if rep["userErrors"]:
            sys.exit("metafieldsDelete %s : %s" % (handle, rep["userErrors"]))


if __name__ == "__main__":
    main()
