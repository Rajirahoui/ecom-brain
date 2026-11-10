#!/usr/bin/env python3
"""Associe a chaque variante l'image du carrousel qui la montre.

Sans cette association, `variant.featured_media` est vide : le selecteur de la fiche
retombe alors sur le nom ecrit, et le panier n'affiche pas la bonne vignette.

Le rapprochement se fait par slug : le titre de la variante est normalise
(« Moutarde et rose » -> `moutarde-et-rose`) et cherche dans le nom de fichier.

Usage :
    python3 Niches/luminaires/build-media/lier_variantes_images.py <handle> [--dry-run]
"""
import argparse
import pathlib
import re
import sys
import unicodedata

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import gql  # noqa: E402

Q = """
query($h:String!){ productByHandle(handle:$h){ id
  media(first:50){ nodes{ id ... on MediaImage { image { url } } } }
  variants(first:50){ nodes{ id title } } } }
"""

M = """
mutation($id:ID!,$v:[ProductVariantsBulkInput!]!){
  productVariantsBulkUpdate(productId:$id, variants:$v){
    productVariants{ title media(first:1){ nodes{ id } } } userErrors{ field message } } }
"""


def slug(texte):
    base = unicodedata.normalize("NFKD", texte).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", base).strip("-")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("handle")
    ap.add_argument("--prefixe", default="packshot",
                    help="ne considerer que les fichiers dont le nom commence ainsi ; "
                         "une scene lifestyle cite souvent deux coloris et ferait un faux rapprochement")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    d = gql(Q, {"h": args.handle})["productByHandle"]
    if not d:
        sys.exit("Produit introuvable : %s" % args.handle)

    fichiers = []
    for m in d["media"]["nodes"]:
        url = (m.get("image") or {}).get("url") or ""
        nom = url.split("/")[-1].split("?")[0]
        if args.prefixe and not nom.lower().startswith(args.prefixe):
            continue
        fichiers.append((slug(nom), m["id"]))

    lignes, sans = [], []
    for v in d["variants"]["nodes"]:
        s = slug(v["title"])
        trouve = next((mid for nom, mid in fichiers if s and s in nom), None)
        if trouve:
            lignes.append({"id": v["id"], "mediaId": trouve, "titre": v["title"]})
        else:
            sans.append(v["title"])

    for l in lignes:
        print("  %-26s -> %s" % (l["titre"], l["mediaId"].rsplit("/", 1)[-1]))
    if sans:
        print("  sans image : %s" % sans)
    if args.dry_run or not lignes:
        return

    rep = gql(M, {"id": d["id"], "v": [{"id": l["id"], "mediaId": l["mediaId"]} for l in lignes]})
    rep = rep["productVariantsBulkUpdate"]
    if rep["userErrors"]:
        sys.exit("productVariantsBulkUpdate : %s" % rep["userErrors"])
    print("%d variantes liees" % len(rep["productVariants"]))


if __name__ == "__main__":
    main()
