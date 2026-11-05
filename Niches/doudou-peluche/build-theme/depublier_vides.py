#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sort les collections publiees et vides du canal Boutique en ligne, donc du sitemap.

Constat du 2026-11-05 : 19 des 53 collections de Calinuage sont publiees avec zero
produit, et les 53 figurent au sitemap. Ce sont des collections automatiques dont la
regle ne matche rien :

  - 12 `doudou-<animal>` demandent un tag `animal:<x>` que le catalogue ne porte pas.
    Les 27 doudous reels sont tous lapin ou oie ; les 12 autres animaux n'existent
    qu'en peluche, et une page titree « Doudou dinosaure » remplie de peluches serait
    une promesse fausse ;
  - 5 `peluche-<animal>` (cheval, hippopotame, koala, licorne, poule) n'ont aucun
    produit, meme en peluche ;
  - `cadeau-naissance-garcon` demande un tag `cadeau-garcon` que rien ne porte, quand
    34 produits portent `cadeau`.

Le menu servi (`menu-v2`, lu dans `sections/header-group.json`) ne les cite pas : elles
sont orphelines sur le site live. Les sortir du canal ne casse donc aucun lien et rend
un 404 franc au lieu d'une page vide indexable. Une collection revient d'un `--retour`
des que le produit arrive.

`frontpage` est exclue : c'est la collection par defaut de Shopify et un theme peut la
lire par `collections.frontpage`, pas par son URL.

Usage : python3 depublier_vides.py            (a blanc)
        python3 depublier_vides.py --ecrire
        python3 depublier_vides.py --retour    (republie)
"""
import json
import os
import sys
import urllib.request

API = "2025-07"
EXCLUES = {"frontpage"}          # collection par defaut, lue par le theme sans URL


def gql(q, v=None):
    r = urllib.request.Request(
        f"https://{os.environ['SHOPIFY_SHOP']}/admin/api/{API}/graphql.json",
        data=json.dumps({"query": q, "variables": v or {}}).encode(),
        headers={"X-Shopify-Access-Token": os.environ["SHOPIFY_ACCESS_TOKEN"],
                 "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(r, timeout=60))
    if d.get("errors"):
        raise SystemExit(d["errors"])
    return d["data"]


def menu_live():
    """Les handles de collection cites par le menu que le theme sert."""
    th = gql("{themes(first:5,roles:[MAIN]){nodes{id}}}")["themes"]["nodes"][0]
    f = gql("""query($id:ID!){theme(id:$id){files(first:3,filenames:["sections/header-group.json"]){
             nodes{body{... on OnlineStoreThemeFileBodyText{content}}}}}}""", {"id": th["id"]})
    contenu = f["theme"]["files"]["nodes"][0]["body"]["content"]
    handle = None
    for mot in contenu.replace('"', " ").replace(":", " ").split():
        if "menu" in mot and mot not in ("menu", "menus"):
            handle = mot
    if not handle:
        raise SystemExit("menu du theme introuvable dans header-group.json")
    menus = gql("""{menus(first:20){nodes{handle items{title url items{title url
                 items{title url}}}}}}""")["menus"]["nodes"]
    vise = [m for m in menus if m["handle"] == handle]
    if not vise:
        raise SystemExit(f"le theme sert le menu {handle}, absent de l'admin")
    cites = set()

    def marche(items):
        for it in items:
            u = it.get("url") or ""
            if "/collections/" in u:
                cites.add(u.split("/collections/")[1].split("?")[0].strip("/"))
            marche(it.get("items") or [])

    marche(vise[0]["items"])
    return handle, cites


def publication_boutique():
    for p in gql("{publications(first:20){nodes{id name}}}")["publications"]["nodes"]:
        if p["name"] in ("Online Store", "Boutique en ligne"):
            return p["id"]
    raise SystemExit("publication Boutique en ligne introuvable")


Q_COL = """query($a:String){collections(first:250,after:$a){nodes{
  id handle title productsCount{count}
  publications:resourcePublicationsV2(first:5){nodes{isPublished publication{name}}}
  } pageInfo{hasNextPage endCursor}}}"""


def main():
    ecrire = "--ecrire" in sys.argv
    retour = "--retour" in sys.argv
    handle_menu, cites = menu_live()
    print(f"menu servi : {handle_menu}, {len(cites)} collections citees")
    cols, cur = [], None
    while True:
        d = gql(Q_COL, {"a": cur})["collections"]
        cols += d["nodes"]
        if not d["pageInfo"]["hasNextPage"]:
            break
        cur = d["pageInfo"]["endCursor"]

    pub = publication_boutique()
    agir = []
    for c in cols:
        if c["handle"] in EXCLUES:
            continue
        etats = {n["publication"]["name"]: n["isPublished"] for n in c["publications"]["nodes"]}
        en_ligne = etats.get("Online Store", etats.get("Boutique en ligne", False))
        vide = c["productsCount"]["count"] == 0
        if retour:
            if vide and not en_ligne:
                agir.append(c)
            continue
        if not vide or not en_ligne:
            continue
        if c["handle"] in cites:
            print(f"  GARDEE {c['handle']}: vide mais citee par le menu servi, "
                  "c'est le menu ou le catalogue qu'il faut corriger")
            continue
        agir.append(c)

    verbe = "republier" if retour else "sortir du canal"
    print(f"{len(agir)} collection(s) a {verbe}")
    for c in agir:
        print(f"  {c['handle']:28} {c['productsCount']['count']} produit(s)  {c['title'][:40]}")
    if not (ecrire or retour) or not agir:
        if not agir:
            print("rien a faire")
        else:
            print("a blanc : relancer avec --ecrire")
        return 0
    if retour and "--ecrire" not in sys.argv:
        print("a blanc : relancer avec --retour --ecrire")
        return 0

    mutation = ("mutation($id:ID!,$p:[PublicationInput!]!){publishablePublish(id:$id,input:$p)"
                "{userErrors{field message}}}") if retour else (
                "mutation($id:ID!,$p:[PublicationInput!]!){publishableUnpublish(id:$id,input:$p)"
                "{userErrors{field message}}}")
    cle = "publishablePublish" if retour else "publishableUnpublish"
    for c in agir:
        d = gql(mutation, {"id": c["id"], "p": [{"publicationId": pub}]})
        err = d[cle]["userErrors"]
        if err:
            raise SystemExit(f"{c['handle']} : {err}")
        relu = gql("""query($id:ID!){collection(id:$id){
                   publications:resourcePublicationsV2(first:5){nodes{isPublished publication{name}}}}}""",
                   {"id": c["id"]})
        etats = {n["publication"]["name"]: n["isPublished"]
                 for n in relu["collection"]["publications"]["nodes"]}
        etat = etats.get("Online Store", etats.get("Boutique en ligne", False))
        attendu = retour
        assert etat is attendu, f"{c['handle']} : etat relu {etat}, attendu {attendu}"
        print(f"  {c['handle']:28} -> {'publiee' if etat else 'hors canal'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
