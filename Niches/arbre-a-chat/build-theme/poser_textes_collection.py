#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose les textes de bas de collection dans le metachamp custom.texte_seo (rich text).

Source : `Niches/arbre-a-chat/SEO — textes de collection (2026-10-13).md`, une section
`## <handle>` par collection, le HTML entre `<!-- debut -->` et `<!-- fin -->`.
Le HTML admis : h2, h3, p, ul/li, a href, strong. Toute autre balise fait echouer.

Usage : python3 poser_textes_collection.py            (a blanc : affiche ce qui serait pose)
        python3 poser_textes_collection.py --ecrire   (ecrit, puis relit chaque metachamp)
        python3 poser_textes_collection.py --retour   (supprime custom.texte_seo des collections du fichier)
"""
import json
import os
import re
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

SOURCE = Path(__file__).parent.parent / "SEO — textes de collection (2026-10-13).md"
BOUTIQUE = "vzfbgt-k0.myshopify.com"


def gql(q, v=None):
    r = urllib.request.Request(
        f"https://{os.environ['SHOPIFY_SHOP']}/admin/api/2025-07/graphql.json",
        data=json.dumps({"query": q, "variables": v or {}}).encode(),
        headers={"X-Shopify-Access-Token": os.environ["SHOPIFY_ACCESS_TOKEN"], "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(r))
    if d.get("errors"):
        raise SystemExit(d["errors"])
    return d["data"]


class VersRichText(HTMLParser):
    """HTML simple vers l'arbre rich text de Shopify."""
    BLOCS = {"h2", "h3", "p", "ul", "li"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.racine = {"type": "root", "children": []}
        self.pile = [self.racine]
        self.gras = False

    def handle_starttag(self, tag, attrs):
        if tag in ("h2", "h3"):
            n = {"type": "heading", "level": int(tag[1]), "children": []}
        elif tag == "p":
            n = {"type": "paragraph", "children": []}
        elif tag == "ul":
            n = {"type": "list", "listType": "unordered", "children": []}
        elif tag == "li":
            n = {"type": "list-item", "children": []}
        elif tag == "a":
            n = {"type": "link", "url": dict(attrs)["href"], "children": []}
        elif tag == "strong":
            self.gras = True
            return
        else:
            raise ValueError(f"balise non admise : {tag}")
        self.pile[-1]["children"].append(n)
        self.pile.append(n)

    def handle_endtag(self, tag):
        if tag == "strong":
            self.gras = False
            return
        self.pile.pop()

    def handle_data(self, data):
        if not data.strip() and self.pile[-1]["type"] in ("root", "list"):
            return
        t = {"type": "text", "value": data}
        if self.gras:
            t["bold"] = True
        self.pile[-1]["children"].append(t)


def textes():
    brut = SOURCE.read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r"^## (\S+)\n(.*?)<!-- debut -->\n(.*?)\n<!-- fin -->", brut, re.S | re.M):
        handle, html = m.group(1), m.group(3)
        for interdit in ("—", "–", "*"):
            if interdit in html:
                raise SystemExit(f"{handle} : caractere interdit {interdit!r}")
        p = VersRichText()
        p.feed(html)
        out[handle] = p.racine
    return out


def main(argv):
    assert gql("{ shop { myshopifyDomain } }")["shop"]["myshopifyDomain"] == BOUTIQUE
    lot = textes()
    for handle, arbre in lot.items():
        c = gql('query($h:String!){collectionByHandle(handle:$h){id metafield(namespace:"custom",key:"texte_seo"){id}}}',
                {"h": handle})["collectionByHandle"]
        if c is None:
            raise SystemExit(f"collection absente : {handle}")
        if "--retour" in argv:
            if c["metafield"]:
                r = gql("mutation($m:[MetafieldIdentifierInput!]!){metafieldsDelete(metafields:$m){userErrors{message}}}",
                        {"m": [{"ownerId": c["id"], "namespace": "custom", "key": "texte_seo"}]})
                print(handle, "retire", r["metafieldsDelete"]["userErrors"])
            continue
        valeur = json.dumps(arbre, ensure_ascii=False)
        blocs = [n["type"] + (str(n.get("level", "")) ) for n in arbre["children"]]
        print(f"{handle} : {len(blocs)} blocs, {sum(b == 'heading2' for b in blocs)} H2, {len(valeur)} caracteres")
        if "--ecrire" not in argv:
            continue
        r = gql("mutation($m:[MetafieldsSetInput!]!){metafieldsSet(metafields:$m){userErrors{field message}}}",
                {"m": [{"ownerId": c["id"], "namespace": "custom", "key": "texte_seo", "type": "rich_text_field", "value": valeur}]})
        if r["metafieldsSet"]["userErrors"]:
            raise SystemExit(f"{handle} : {r['metafieldsSet']['userErrors']}")
        relu = gql('query($h:String!){collectionByHandle(handle:$h){metafield(namespace:"custom",key:"texte_seo"){value}}}',
                   {"h": handle})["collectionByHandle"]["metafield"]["value"]
        assert json.loads(relu) == arbre, f"{handle} : relecture differente"
        print("   pose et relu")


if __name__ == "__main__":
    main(sys.argv[1:])
