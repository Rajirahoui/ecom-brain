#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controle les zones chaudes des textes de collection, lus en ligne.

Trois regles, sur l'arbre rich text relu par l'API et non sur le HTML source :
  - 4 a 6 runs en gras par texte (plafond du vault : 2 a 6, plancher de cette passe : 4) ;
  - aucun gras dans un Hn (double signal) ni a l'interieur d'un lien ;
  - au moins un lien vers une autre collection (la chaine des soeurs).

Usage : python3 verif_gras_collection.py          (controle, sortie non nulle si echec)
        python3 verif_gras_collection.py --mots    (compte de mots par collection, garde-fou d'ecrasement)
        python3 verif_gras_collection.py --test     (auto-controle sur arbres fabriques, sans reseau)
"""
import json
import os
import sys
import urllib.request

HANDLES = ["arbres-a-chat", "griffoirs", "arbres-muraux", "pieces-de-rechange",
           "arbre-a-chat-sol-plafond", "hamac-chat", "niche-pour-chat", "accessoires"]
MINI, MAXI = 4, 6


def gql(q, v=None):
    r = urllib.request.Request(
        f"https://{os.environ['SHOPIFY_SHOP']}/admin/api/2025-07/graphql.json",
        data=json.dumps({"query": q, "variables": v or {}}).encode(),
        headers={"X-Shopify-Access-Token": os.environ["SHOPIFY_ACCESS_TOKEN"],
                 "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(r))
    if d.get("errors"):
        raise SystemExit(d["errors"])
    return d["data"]


def textes_en_ligne(handles=None):
    """{handle: arbre rich text} pour les collections qui portent custom.texte_seo."""
    out = {}
    for h in handles or HANDLES:
        c = gql('query($h:String!){collectionByHandle(handle:$h){'
                'metafield(namespace:"custom",key:"texte_seo"){value}}}', {"h": h})
        col = c["collectionByHandle"]
        mf = col and col.get("metafield")
        out[h] = json.loads(mf["value"]) if mf else None
    return out


def runs_gras(arbre):
    """[(texte, dans_heading, dans_lien)] pour chaque run en gras de l'arbre."""
    trouves = []

    def marche(n, dans_h=False, dans_a=False):
        t = n.get("type")
        dans_h = dans_h or t == "heading"
        dans_a = dans_a or t == "link"
        if t == "text" and n.get("bold"):
            trouves.append((n.get("value", ""), dans_h, dans_a))
        for k in n.get("children") or []:
            marche(k, dans_h, dans_a)

    marche(arbre)
    return trouves


def liens_collections(arbre):
    """Les URL de collection citees par le texte."""
    urls = []

    def marche(n):
        if n.get("type") == "link" and "/collections/" in (n.get("url") or ""):
            urls.append(n["url"])
        for k in n.get("children") or []:
            marche(k)

    marche(arbre)
    return urls


def mots(arbre):
    bouts = []

    def marche(n):
        if n.get("type") == "text":
            bouts.append(n.get("value", ""))
        for k in n.get("children") or []:
            marche(k)

    marche(arbre)
    return len(" ".join(bouts).split())


def controle(textes):
    """[(handle, probleme)] : vide si tout passe."""
    fails = []
    for h, arbre in textes.items():
        if arbre is None:
            fails.append((h, "aucun texte_seo"))
            continue
        gras = runs_gras(arbre)
        if not MINI <= len(gras) <= MAXI:
            fails.append((h, f"{len(gras)} gras, attendu {MINI} a {MAXI}"))
        dans_h = [t for t, d, _ in gras if d]
        if dans_h:
            fails.append((h, f"gras dans un Hn : {dans_h}"))
        dans_a = [t for t, _, l in gras if l]
        if dans_a:
            fails.append((h, f"gras dans un lien : {dans_a}"))
        if not liens_collections(arbre):
            fails.append((h, "aucun lien vers une collection soeur"))
    return fails


def auto_controle():
    txt = lambda v, **k: dict(type="text", value=v, **k)
    bon = {"type": "root", "children": [
        {"type": "paragraph", "children": [txt("un "), txt("arbre a chat", bold=True), txt(" se juge"),
                                           {"type": "link", "url": "/collections/griffoirs",
                                            "children": [txt("griffoirs pour chat")]}]},
        {"type": "paragraph", "children": [txt("a", bold=True), txt("b", bold=True),
                                           txt("c", bold=True)]},
    ]}
    assert controle({"x": bon}) == [], controle({"x": bon})
    sans_lien = json.loads(json.dumps(bon))
    sans_lien["children"][0]["children"].pop()
    assert any("soeur" in p for _, p in controle({"x": sans_lien}))
    trop_peu = {"type": "root", "children": [
        {"type": "paragraph", "children": [txt("un "), txt("arbre a chat", bold=True)]},
        {"type": "paragraph", "children": [{"type": "link", "url": "/collections/griffoirs",
                                            "children": [txt("griffoirs")]}]}]}
    assert any("1 gras" in p for _, p in controle({"x": trop_peu}))
    dans_titre = json.loads(json.dumps(bon))
    dans_titre["children"].append({"type": "heading", "level": 2,
                                   "children": [txt("titre", bold=True)]})
    assert any("dans un Hn" in p for _, p in controle({"x": dans_titre}))
    dans_lien = json.loads(json.dumps(bon))
    dans_lien["children"][0]["children"][3]["children"] = [txt("ancre", bold=True)]
    assert any("dans un lien" in p for _, p in controle({"x": dans_lien}))
    assert mots(trop_peu) == 5, mots(trop_peu)
    print("auto-controle : 6/6")


def main():
    if "--test" in sys.argv:
        auto_controle()
        return 0
    textes = textes_en_ligne()
    if "--mots" in sys.argv:
        for h, a in textes.items():
            print(f"{h:28} {mots(a) if a else 0:5d} mots")
        return 0
    fails = controle(textes)
    for h, p in fails:
        print(f"ECHEC {h} : {p}")
    for h, a in textes.items():
        if a:
            print(f"  {h:28} gras={len(runs_gras(a))} soeurs={liens_collections(a)}")
    print("PASS" if not fails else f"{len(fails)} echecs")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
