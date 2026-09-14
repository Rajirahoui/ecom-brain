#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose la categorie de taxonomie Shopify sur les produits qui n'en ont pas.

Les 19 produits ACTIVE etaient tous en `None` ou en `Uncategorized`. C'est le seul
champ que lirait l'application de flux native pour deduire `google_product_category`,
et une mauvaise categorie envoie l'annonce sur des requetes hors sujet.
Le metachamp `mm-google-shopping.google_product_category` reste en place : il sert
aux applications tierces, la taxonomie sert au canal natif.

Usage :
    python3 gmc_taxonomie.py            # dry-run
    python3 gmc_taxonomie.py --ecrire   # applique
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv

# productType Shopify -> identifiant de taxonomie Shopify
PAR_TYPE = {
    "Arbre à chat": ("gid://shopify/TaxonomyCategory/ap-2-2-2-5", "Cat Trees & Towers"),
    "Griffoir": ("gid://shopify/TaxonomyCategory/ap-2-2-2-3", "Cat Scratchers & Scratching Posts"),
    "Arbre à chat mural": ("gid://shopify/TaxonomyCategory/ap-2-2-2-2", "Cat Perches & Shelves"),
    "Pièce de rechange": ("gid://shopify/TaxonomyCategory/ap-2-2-3", "Cat Furniture Accessories"),
}
# deux accessoires que le type ne suffit pas a trancher
PAR_HANDLE = {
    "jouet-a-macher-a-lherbe-a-chat": ("gid://shopify/TaxonomyCategory/ap-2-2-5-2", "Catnip Toys"),
    "herbe-a-chat-sechee": ("gid://shopify/TaxonomyCategory/ap-2-2-5-2", "Catnip Toys"),
}


def main():
    d = gql("{ products(first:60){ nodes{ id handle status productType category{ fullName } } } }")["data"]["products"]["nodes"]
    maj = []
    for p in d:
        actuelle = (p.get("category") or {}).get("fullName")
        if actuelle and actuelle != "Uncategorized":
            continue
        choix = PAR_HANDLE.get(p["handle"]) or PAR_TYPE.get(p["productType"])
        if not choix:
            print(f"  ATTENTION {p['handle'][:40]} : type « {p['productType']} » non mappe")
            continue
        gid, nom = choix
        print(f"  {p['status'][:6]:6} {p['handle'][:40]:40} -> {nom}")
        maj.append((p["id"], gid, p["handle"]))

    print(f"\n{len(maj)} produits a categoriser")
    if not ECRIRE:
        print("dry-run, rien ecrit. Relancer avec --ecrire.")
        return
    for pid, gid, handle in maj:
        r = gql("""mutation($p:ProductUpdateInput!){ productUpdate(product:$p){
                     product{ handle category{ fullName } } userErrors{ field message } } }""",
                {"p": {"id": pid, "category": gid}})
        e = r["data"]["productUpdate"]["userErrors"]
        print(("ERREUR " + handle + " : " + str(e)) if e else
              f"OK {handle} -> {r['data']['productUpdate']['product']['category']['fullName']}")


main()
