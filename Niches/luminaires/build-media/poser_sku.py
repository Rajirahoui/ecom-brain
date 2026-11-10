#!/usr/bin/env python3
"""Pose un SKU sur chaque variante des produits Estrora.

Pourquoi : sans GTIN, Google Merchant Center attend la paire marque + MPN pour
identifier un article. Shopify envoie le SKU comme MPN. Sans SKU, le flux ne
porte que la marque et les articles partent en « identifiant manquant ».

Forme du SKU : `EST-<TRIGRAMME>-<NN>`, par exemple `EST-GAL-01`. Stable, lisible,
et sans signification inventee — ce n'est pas un code fabricant, c'est notre
reference interne, ce que le MPN autorise.

Usage :
    python3 Niches/luminaires/build-media/poser_sku.py [--dry-run]
"""
import argparse
import pathlib
import re
import sys
import unicodedata

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import gql  # noqa: E402

Q = """
{ products(first:50){ nodes{ id handle title
  variants(first:50){ nodes{ id title sku } } } } }
"""

M = """
mutation($id:ID!,$v:[ProductVariantsBulkInput!]!){
  productVariantsBulkUpdate(productId:$id, variants:$v){
    productVariants{ sku } userErrors{ field message } } }
"""


def trigramme(handle):
    """Trois lettres tirees du handle, sans accent ni chiffre."""
    base = unicodedata.normalize("NFKD", handle).encode("ascii", "ignore").decode()
    lettres = re.sub(r"[^a-z]", "", base.lower())
    return (lettres[:3] or "est").upper()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    produits = gql(Q)["products"]["nodes"]
    total, poses = 0, 0
    for p in produits:
        tri = trigramme(p["handle"])
        lignes = []
        for n, v in enumerate(p["variants"]["nodes"], 1):
            total += 1
            if v["sku"]:
                continue
            lignes.append({"id": v["id"], "inventoryItem": {"sku": "EST-%s-%02d" % (tri, n)},
                           "titre": v["title"]})
        if not lignes:
            continue
        print("%-46s %d variante(s) : %s" % (p["handle"], len(lignes),
              ", ".join("EST-%s-%02d" % (tri, i + 1) for i in range(len(lignes)))))
        poses += len(lignes)
        if args.dry_run:
            continue
        rep = gql(M, {"id": p["id"], "v": [{"id": l["id"], "inventoryItem": l["inventoryItem"]}
                                           for l in lignes]})["productVariantsBulkUpdate"]
        if rep["userErrors"]:
            sys.exit("%s : %s" % (p["handle"], rep["userErrors"]))

    print("%d variantes au total, %d SKU %s" % (total, poses, "a poser" if args.dry_run else "poses"))


if __name__ == "__main__":
    main()
