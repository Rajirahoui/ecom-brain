#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reporte sur les six brouillons A1 184 cm le releve de livraison du 2026-10-13.

Source : `Sourcing — tableau produits.md`, section « Coloris A1 184 cm : releve de
livraison du 2026-10-13 ». Les six coloris sont livrables en France, par trois
annonces ; le prix s'aligne sur le beige en ligne (159 €), meme objet.

  python3 a1_coloris_sourcing_1013.py            a blanc
  python3 a1_coloris_sourcing_1013.py --ecrire   ecrit prix, cout, ref AliExpress, tags

N'active rien : les fiches restent en DRAFT.
"""
import json
import os
import sys
import urllib.request

PRIX = "159.00"
RELEVE = {  # handle : (annonce, cout port compris, tag entrepot)
    "arbre-a-chat-184-cm-gris-clair": ("1005009302510727", "83.99", "entrepot-france"),
    "arbre-a-chat-184-cm-gris-anthracite": ("1005012423037712", "98.99", "entrepot-allemagne"),
    "arbre-a-chat-184-cm-vert": ("1005007494317024", "90.99", "entrepot-france"),
    "arbre-a-chat-184-cm-rose-et-vert": ("1005012423037712", "98.99", "entrepot-allemagne"),
    "arbre-a-chat-184-cm-rose-et-bleu": ("1005007493946960", "86.99", "entrepot-france"),
    "arbre-a-chat-184-cm-noir-et-rouge": ("1005012423037712", "98.99", "entrepot-allemagne"),
}


def gql(q, v=None):
    r = urllib.request.Request(
        f"https://{os.environ['SHOPIFY_SHOP']}/admin/api/2025-07/graphql.json",
        data=json.dumps({"query": q, "variables": v or {}}).encode(),
        headers={"X-Shopify-Access-Token": os.environ["SHOPIFY_ACCESS_TOKEN"], "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(r))
    if d.get("errors"):
        raise SystemExit(d["errors"])
    return d["data"]


def main(argv):
    ecrire = "--ecrire" in argv
    assert gql("{ shop { myshopifyDomain } }")["shop"]["myshopifyDomain"] == "vzfbgt-k0.myshopify.com"
    for handle, (annonce, cout, entrepot) in RELEVE.items():
        p = gql("""query($h:String!){ productByHandle(handle:$h){ id status tags
            variants(first:2){ nodes{ id price inventoryItem{ id unitCost{ amount } } } } } }""",
                {"h": handle})["productByHandle"]
        assert p["status"] == "DRAFT", f"{handle} n'est plus en DRAFT, on n'y touche pas"
        v = p["variants"]["nodes"][0]
        tags = [t for t in p["tags"] if t not in ("non-livrable-fr", "entrepot-france", "entrepot-allemagne")]
        tags += [entrepot, "sourcing-2026-10-13"]
        print(f"{handle} : prix {v['price']} -> {PRIX}, cout {(v['inventoryItem']['unitCost'] or {}).get('amount')}"
              f" -> {cout}, annonce {annonce}, {entrepot}")
        if not ecrire:
            continue
        r = gql("""mutation($p:ID!,$v:[ProductVariantsBulkInput!]!){ productVariantsBulkUpdate(productId:$p, variants:$v){
            userErrors{ field message } } }""", {"p": p["id"], "v": [{"id": v["id"], "price": PRIX}]})
        assert not r["productVariantsBulkUpdate"]["userErrors"], r
        r = gql("""mutation($id:ID!,$i:InventoryItemInput!){ inventoryItemUpdate(id:$id, input:$i){ userErrors{ message } } }""",
                {"id": v["inventoryItem"]["id"], "i": {"cost": cout}})
        assert not r["inventoryItemUpdate"]["userErrors"], r
        r = gql("""mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){ userErrors{ message } } }""",
                {"m": [{"ownerId": p["id"], "namespace": "sourcing", "key": "aliexpress_ref",
                        "type": "single_line_text_field", "value": annonce}]})
        assert not r["metafieldsSet"]["userErrors"], r
        r = gql("""mutation($i:ProductInput!){ productUpdate(input:$i){ userErrors{ message } } }""",
                {"i": {"id": p["id"], "tags": tags}})
        assert not r["productUpdate"]["userErrors"], r


if __name__ == "__main__":
    main(sys.argv[1:])
