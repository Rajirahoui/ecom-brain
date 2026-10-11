#!/usr/bin/env python3
"""Lit les produits actifs d'Estrora (Admin API, lecture seule) pour nourrir la base de Luckas.

Usage :
    bash _Scripts/shopify_token.sh
    python3 Niches/luminaires/luckas/extraire_produits.py
Écrit Niches/luminaires/luckas/produits-live.json.
"""
import json
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "build-media"))
from swap_galet_media import gql  # noqa: E402

Q = """
query($apres:String){ products(first:50, after:$apres, query:"status:active"){
  pageInfo{ hasNextPage endCursor }
  nodes{ handle title productType descriptionHtml onlineStoreUrl
    options{ name values }
    metafields(first:50, namespace:"custom"){ nodes{ key type value } } } } }
"""

produits, apres = [], None
while True:
    d = gql(Q, {"apres": apres})["products"]
    for n in d["nodes"]:
        n["metafields"] = {m["key"]: m["value"] for m in n["metafields"]["nodes"]}
        produits.append(n)
    if not d["pageInfo"]["hasNextPage"]:
        break
    apres = d["pageInfo"]["endCursor"]

(ICI / "produits-live.json").write_text(json.dumps(produits, ensure_ascii=False, indent=2))
print("%d produits actifs écrits dans produits-live.json" % len(produits))
