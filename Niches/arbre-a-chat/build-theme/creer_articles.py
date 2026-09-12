#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cree et programme les articles d'un manifeste sur le blog conseils.

Chaque entree du manifeste (articles/lot2.json) porte : handle, title, tags, summary,
author, image (cle de images_urls.json sans .webp), image_alt, collection, title_tag,
description_tag, faq (liste {q, a}), publish (UTC, ex. 2026-09-10T08:37:00Z).
Le corps est lu dans articles/<handle>.html.

Programmation native Shopify : isPublished false AVEC publishDate futur (l'inverse est
refuse par l'API). Les espaces de noms des metachamps sont lus sur un article existant,
jamais devines.

Usage :
    python3 creer_articles.py --dry-run          # montre ce qui partirait
    python3 creer_articles.py                    # cree
    python3 creer_articles.py --seulement <handle>
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
MANIFESTE = RACINE / "articles" / "lot2.json"   # surchargeable par --manifeste
IMAGES = json.load(open(RACINE / "images_urls.json"))
BLOG_CONSEILS = "gid://shopify/Blog/127694537087"

CREATE = """mutation($article: ArticleCreateInput!) {
  articleCreate(article: $article) {
    article { id handle title isPublished publishedAt tags author { name } image { url altText }
              metafields(first: 10) { nodes { namespace key } } }
    userErrors { field message }
  }
}"""


def espaces_de_noms():
    q = ('{ articles(first: 1, query: "handle:arbre-a-chat-maine-coon") '
         '{ nodes { metafields(first: 10) { nodes { namespace key type } } } } }')
    r = gql(q)["data"]["articles"]["nodes"][0]["metafields"]["nodes"]
    ns = {m["key"]: (m["namespace"], m["type"]) for m in r}
    for k in ("title_tag", "description_tag", "faq", "collection"):
        assert k in ns, f"metachamp {k} absent du modele"
    return ns


def existe(handle):
    r = gql('query($q: String!) { articles(first: 1, query: $q) { nodes { id handle } } }',
            {"q": f"handle:{handle}"})
    return bool(r["data"]["articles"]["nodes"])


def entree(a, ns):
    corps = (RACINE / "articles" / f"{a['handle']}.html").read_text(encoding="utf-8")
    return {
        "blogId": BLOG_CONSEILS,
        "handle": a["handle"],
        "title": a["title"],
        "body": corps,
        "summary": a["summary"],
        "author": {"name": a["author"]},
        "tags": a["tags"],
        "image": {"url": IMAGES[a["image"] + ".webp"], "altText": a["image_alt"]},
        "isPublished": False,
        "publishDate": a["publish"],
        "metafields": [
            {"namespace": ns["title_tag"][0], "key": "title_tag", "type": ns["title_tag"][1], "value": a["title_tag"]},
            {"namespace": ns["description_tag"][0], "key": "description_tag", "type": ns["description_tag"][1], "value": a["description_tag"]},
            {"namespace": ns["faq"][0], "key": "faq", "type": ns["faq"][1], "value": json.dumps(a["faq"], ensure_ascii=False)},
            {"namespace": ns["collection"][0], "key": "collection", "type": ns["collection"][1], "value": a["collection"]},
        ] + ([{"namespace": "custom", "key": "produit_encart",
               "type": "single_line_text_field", "value": a["produit_encart"]}]
             if a.get("produit_encart") else []),
    }


def main():
    dry = "--dry-run" in sys.argv
    seul = sys.argv[sys.argv.index("--seulement") + 1] if "--seulement" in sys.argv else None
    manif = Path(sys.argv[sys.argv.index("--manifeste") + 1]) if "--manifeste" in sys.argv else MANIFESTE
    lot = json.load(open(manif, encoding="utf-8"))
    print("manifeste :", manif)
    ns = espaces_de_noms()
    print("espaces de noms :", {k: v[0] for k, v in ns.items()})
    code = 0
    for a in lot:
        if seul and a["handle"] != seul:
            continue
        if existe(a["handle"]):
            print(f"SKIP  {a['handle']} : existe deja")
            continue
        art = entree(a, ns)
        print(f"{'DRY ' if dry else 'CREE'}  {a['handle']:38} {len(art['body']):6} octets  publie {a['publish']}  image {a['image']}")
        if dry:
            continue
        r = gql(CREATE, {"article": art})
        if "errors" in r:
            print("   ERREUR GraphQL :", r["errors"]); code = 1; continue
        d = r["data"]["articleCreate"]
        if d["userErrors"]:
            print("   ERREURS :", d["userErrors"]); code = 1; continue
        x = d["article"]
        print(f"   ok  {x['id'].split('/')[-1]}  isPublished={x['isPublished']}  publishedAt={x['publishedAt']}  "
              f"tags={x['tags']}  auteur={x['author']['name']}  image={'oui' if x['image'] else 'NON'}  "
              f"metachamps={[m['key'] for m in x['metafields']['nodes']]}")
    return code


if __name__ == "__main__":
    sys.exit(main())
