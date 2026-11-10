#!/usr/bin/env python3
"""Estrora ne vend plus que la table basse relevable : retire les luminaires des données de boutique.

Ce qui change, en ligne tout de suite (ce ne sont pas des fichiers de thème) :
  - menus `main-menu` (le panneau du hamburger) et `pied-boutique` : un seul lien, la table ;
  - les 6 collections de luminaires sont dépubliées de la boutique en ligne (pas effacées) ;
  - redirections 301 vers l'accueil pour ces collections et les fiches luminaires en brouillon ;
  - CGV article 2 : la liste des produits vendus ;
  - plan du site : meta description.

Tout est sauvegardé avant écriture dans produits/_sauvegardes/menage-monoproduit-2026-10-22.json.

Usage :
    python3 Niches/luminaires/build-theme/monoproduit_menage.py --dry-run
    python3 Niches/luminaires/build-theme/monoproduit_menage.py
"""
import argparse
import json
import pathlib
import sys

ICI = pathlib.Path(__file__).resolve()
sys.path.insert(0, str(ICI.parents[1] / "build-media"))
from swap_galet_media import gql  # noqa: E402

NICHE = ICI.parents[1]
SAUVEGARDE = NICHE / "produits/_sauvegardes/menage-monoproduit-2026-10-22.json"
STATUTS = NICHE / "produits/_sauvegardes/statuts-avant-monoproduit-2026-10-21.json"

TABLE = "/products/table-basse-relevable-extensible-rangement"
LIEN_TABLE = {"title": "La table basse relevable", "type": "HTTP", "url": TABLE}
MENUS = ["main-menu", "pied-boutique"]
COLLECTIONS = ["applique-murale", "luminaires", "suspension", "plafonnier", "lampadaire", "abat-jour"]
BOUTIQUE_EN_LIGNE = "gid://shopify/Publication/369936302410"

CGV_AVANT = ("<p>Luminaires d'intérieur</p>\n<p>Lampes et suspensions décoratives</p>\n"
             "<p>Éclairage d'appoint et accessoires</p>")
CGV_APRES = "<p>Mobilier de salon : table basse relevable et extensible avec rangement</p>"
PLAN_DESC = ("Toutes les pages de la boutique Estrora : la table basse relevable, "
             "informations et service client.")


def lire_etat():
    d = gql("""{
      menus(first:20){ nodes{ id handle title items{ title type url resourceId } } }
      collections(first:50){ nodes{ id handle title
        resourcePublications(first:10){ nodes{ publication{ id name } } } } }
      cgv: pages(first:1, query:"handle:conditions-generales-de-vente"){ nodes{ id body } }
      plan: pages(first:1, query:"handle:plan-du-site"){ nodes{ id
        metafield(namespace:"global", key:"description_tag"){ value } } }
      urlRedirects(first:250){ nodes{ id path target } }
    }""", {})
    return {
        "menus": [m for m in d["menus"]["nodes"] if m["handle"] in MENUS],
        "collections": [c for c in d["collections"]["nodes"] if c["handle"] in COLLECTIONS],
        "cgv": d["cgv"]["nodes"][0],
        "plan": d["plan"]["nodes"][0],
        "redirections": d["urlRedirects"]["nodes"],
    }


def chemins_a_rediriger():
    lampes = [p["handle"] for p in json.loads(STATUTS.read_text())
              if p["handle"] != "table-basse-relevable-extensible-rangement"]
    return ["/collections/" + h for h in COLLECTIONS] + ["/products/" + h for h in lampes]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    etat = lire_etat()
    if CGV_AVANT not in etat["cgv"]["body"] and CGV_APRES not in etat["cgv"]["body"]:
        sys.exit("CGV : la liste attendue est introuvable, rien n'est écrit.")
    deja = {r["path"] for r in etat["redirections"]}
    a_rediriger = [c for c in chemins_a_rediriger() if c not in deja]

    print("Menus :", ", ".join("%s (%d liens)" % (m["handle"], len(m["items"])) for m in etat["menus"]))
    print("Collections à dépublier :", ", ".join(c["handle"] for c in etat["collections"]))
    print("Redirections à créer : %d" % len(a_rediriger))
    if args.dry_run:
        return

    if not SAUVEGARDE.exists():
        SAUVEGARDE.write_text(json.dumps(etat, ensure_ascii=False, indent=1))
        print("Sauvegarde :", SAUVEGARDE.relative_to(NICHE))

    for m in etat["menus"]:
        r = gql("""mutation($id:ID!,$t:String!,$h:String!,$items:[MenuItemUpdateInput!]!){
          menuUpdate(id:$id, title:$t, handle:$h, items:$items){ menu{ handle } userErrors{ message } } }""",
                {"id": m["id"], "t": m["title"], "h": m["handle"], "items": [LIEN_TABLE]})["menuUpdate"]
        print("menu", m["handle"], r["userErrors"] or "ok")

    for c in etat["collections"]:
        r = gql("""mutation($id:ID!,$p:[PublicationInput!]!){
          publishableUnpublish(id:$id, input:$p){ userErrors{ message } } }""",
                {"id": c["id"], "p": [{"publicationId": BOUTIQUE_EN_LIGNE}]})["publishableUnpublish"]
        print("collection", c["handle"], r["userErrors"] or "dépubliée")

    for chemin in a_rediriger:
        r = gql("""mutation($r:UrlRedirectInput!){ urlRedirectCreate(urlRedirect:$r){
          userErrors{ message } } }""", {"r": {"path": chemin, "target": "/"}})["urlRedirectCreate"]
        print("redirection", chemin, r["userErrors"] or "ok")

    corps = etat["cgv"]["body"].replace(CGV_AVANT, CGV_APRES)
    r = gql("""mutation($id:ID!,$p:PageUpdateInput!){ pageUpdate(id:$id, page:$p){ userErrors{ message } } }""",
            {"id": etat["cgv"]["id"], "p": {"body": corps}})["pageUpdate"]
    print("CGV", r["userErrors"] or "ok")

    r = gql("""mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){ userErrors{ message } } }""",
            {"m": [{"ownerId": etat["plan"]["id"], "namespace": "global", "key": "description_tag",
                    "type": "single_line_text_field", "value": PLAN_DESC}]})["metafieldsSet"]
    print("plan du site", r["userErrors"] or "ok")


if __name__ == "__main__":
    main()
