#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pousse sur Shopify le corps et les champs d'articles deja crees, depuis le manifeste.

Complement de creer_articles.py, qui refuse un handle existant. Ici on met a jour :
corps (articles/<handle>.html), resume, tags, image a la une et metachamps
(title_tag, description_tag, faq, collection, produit_encart).

Garde-fou : un article deja PUBLIE n'est pas touche, sauf --force. Corriger avant la
bascule ne coute rien ; corriger apres coute une page deja indexee, et le corps d'un
guide publie ne se reecrit pas sans decision explicite de Raji.

La date de publication n'est jamais envoyee : un articleUpdate qui la repasserait
pourrait deprogrammer l'article. On relit isPublished et publishedAt apres coup pour
prouver qu'elle n'a pas bouge.

Usage :
    python3 mettre_a_jour_articles.py --dry-run
    python3 mettre_a_jour_articles.py --seulement demenager-avec-un-chat
    python3 mettre_a_jour_articles.py                 # tous les articles "enrichi" du manifeste
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
MANIFESTE = RACINE / "articles" / "lot2.json"
IMAGES = json.load(open(RACINE / "images_urls.json"))

LIRE = """query($q: String!) { articles(first: 1, query: $q) {
  nodes { id handle isPublished publishedAt metafields(first: 20) { nodes { namespace key type } } } } }"""

MAJ = """mutation($id: ID!, $a: ArticleUpdateInput!) {
  articleUpdate(id: $id, article: $a) {
    article { handle isPublished publishedAt summary tags image { url } }
    userErrors { field message }
  }
}"""

SET = """mutation($m: [MetafieldsSetInput!]!) {
  metafieldsSet(metafields: $m) { metafields { namespace key } userErrors { field message } }
}"""

# Espaces de noms relus le 2026-09-09 sur un article existant : jamais devines.
ESPACES = {"title_tag": ("global", "single_line_text_field"),
           "description_tag": ("global", "multi_line_text_field"),
           "faq": ("custom", "json"),
           "collection": ("custom", "single_line_text_field"),
           "produit_encart": ("custom", "single_line_text_field")}


def lire(handle):
    n = gql(LIRE, {"q": f"handle:{handle}"})["data"]["articles"]["nodes"]
    return n[0] if n else None


def metachamps(a, owner):
    valeurs = {"title_tag": a["title_tag"], "description_tag": a["description_tag"],
               "faq": json.dumps(a["faq"], ensure_ascii=False), "collection": a["collection"]}
    if a.get("produit_encart"):
        valeurs["produit_encart"] = a["produit_encart"]
    return [{"ownerId": owner, "namespace": ESPACES[k][0], "key": k, "type": ESPACES[k][1], "value": v}
            for k, v in valeurs.items()]


def main():
    dry = "--dry-run" in sys.argv
    force = "--force" in sys.argv
    seul = sys.argv[sys.argv.index("--seulement") + 1] if "--seulement" in sys.argv else None
    lot = json.load(open(MANIFESTE, encoding="utf-8"))
    code = 0
    for a in lot:
        if seul and a["handle"] != seul:
            continue
        if not seul and not a.get("enrichi"):
            continue
        x = lire(a["handle"])
        if not x:
            print(f"ABSENT {a['handle']} : utiliser creer_articles.py")
            code = 1
            continue
        if x["isPublished"] and not force:
            print(f"SKIP  {a['handle']} : deja publie ({x['publishedAt']}), --force pour le toucher")
            continue
        corps = (RACINE / "articles" / f"{a['handle']}.html").read_text(encoding="utf-8")
        entree = {"body": corps, "summary": a["summary"], "tags": a["tags"],
                  "image": {"url": IMAGES[a["image"] + ".webp"], "altText": a["image_alt"]}}
        mf = metachamps(a, x["id"])
        print(f"{'DRY ' if dry else 'MAJ '} {a['handle']:36} {len(corps):6} octets  "
              f"programme {x['publishedAt']}  metachamps {[m['key'] for m in mf]}")
        if dry:
            continue
        r = gql(MAJ, {"id": x["id"], "a": entree})
        d = r.get("data", {}).get("articleUpdate") if "errors" not in r else None
        if not d or d["userErrors"]:
            print("   ERREUR article :", r.get("errors") or d["userErrors"])
            code = 1
            continue
        s = gql(SET, {"m": mf})["data"]["metafieldsSet"]
        if s["userErrors"]:
            print("   ERREUR metachamps :", s["userErrors"])
            code = 1
            continue
        apres = lire(a["handle"])
        bouge = apres["publishedAt"] != x["publishedAt"] or apres["isPublished"] != x["isPublished"]
        print(f"   ok  isPublished={apres['isPublished']}  publishedAt={apres['publishedAt']}"
              f"{'  ATTENTION : LA PROGRAMMATION A BOUGE' if bouge else '  (programmation intacte)'}")
        if bouge:
            code = 1
    return code


if __name__ == "__main__":
    sys.exit(main())
