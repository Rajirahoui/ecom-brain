#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Retour arriere de la passe titles du 2026-10-13 : remet chaque seo.title du snapshot.

Le snapshot `snapshot-seo-titles-2026-10-13.json` porte, pour les 27 fiches ACTIVE,
le seo.title et la seo.description d'avant la passe.

Deux cas :
  - title present au snapshot : productUpdate avec seo{title, description}. La
    description est TOUJOURS renvoyee avec le title : un update avec le title seul
    remet la description a null (constate sur les collections le 13/10).
  - title null au snapshot (8 fiches, Shopify rendait alors le titre produit) :
    metafieldsDelete sur global.title_tag. Une chaine vide serait refusee.

Usage :
    python3 restaurer_seo_titles.py            # essai a blanc
    python3 restaurer_seo_titles.py --ecrire   # applique
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

SNAP = Path(__file__).parent / "snapshot-seo-titles-2026-10-13.json"
BOUTIQUE = "vzfbgt-k0.myshopify.com"
LIRE = "query($id:ID!){product(id:$id){handle seo{title description}}}"
M_SEO = """mutation($p:ProductUpdateInput!){productUpdate(product:$p){
  product{handle} userErrors{field message}}}"""
M_SUPPR = """mutation($m:[MetafieldIdentifierInput!]!){metafieldsDelete(metafields:$m){
  deletedMetafields{key} userErrors{field message}}}"""


def main():
    ecrire = "--ecrire" in sys.argv
    assert gql("{ shop { myshopifyDomain } }")["data"]["shop"]["myshopifyDomain"] == BOUTIQUE
    for x in json.loads(SNAP.read_text(encoding="utf-8"))["produits"]:
        cur = gql(LIRE, {"id": x["id"]})["data"]["product"]["seo"]
        cible = x["seo"]["title"]
        if cur["title"] == cible:
            continue
        print(f"{x['handle']:55} {cur['title']!r} -> {cible!r}")
        if not ecrire:
            continue
        if cible is None:
            r = gql(M_SUPPR, {"m": [{"ownerId": x["id"], "namespace": "global", "key": "title_tag"}]})
            err = r.get("errors") or r["data"]["metafieldsDelete"]["userErrors"]
        else:
            seo = {"title": cible, "description": x["seo"]["description"]}
            r = gql(M_SEO, {"p": {"id": x["id"], "seo": seo}})
            err = r.get("errors") or r["data"]["productUpdate"]["userErrors"]
        if err:
            sys.exit(f"ERREUR {x['handle']} : {err}")
        rel = gql(LIRE, {"id": x["id"]})["data"]["product"]["seo"]
        if rel["title"] != cible or rel["description"] != x["seo"]["description"]:
            sys.exit(f"ECART a la relecture {x['handle']} : {rel}")
    print("ecrit et relu" if ecrire else "essai a blanc, rien ecrit")


if __name__ == "__main__":
    main()
