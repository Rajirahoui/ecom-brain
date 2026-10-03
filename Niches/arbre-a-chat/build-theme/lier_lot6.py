#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose le lien de desambiguisation des anciens guides vers les guides du lot 6.

Le lot 6 ouvre trois pages voisines de pages deja en ligne (carte SEO § 18.3) :
griffoir-chat-gifi a cote de arbre-a-chat-gifi, griffoir-chat-action a cote de
arbre-a-chat-action, herbe-a-chat-action a cote de herbe-a-chat-a-quoi-ca-sert. Un lien de
l'ancienne vers la nouvelle, ancre exacte, dit a Google laquelle porte quelle requete.

Le lien ne se pose que si la cible repond 200 : un article programme rend 404 jusqu'a sa
bascule, et un lien vers une 404 serait un lien mort servi pendant dix jours.

Le corps est relu EN LIGNE, jamais depuis articles/*.html : les corps publies ont ete
corriges directement sur Shopify (sweeps GMC), le fichier local peut etre en retard.
La date de publication n'est jamais renvoyee : la repasser pourrait deprogrammer l'article.

Usage :
    python3 lier_lot6.py              # montre ce qui partirait
    python3 lier_lot6.py --ecrire     # pose les liens dont la cible est en ligne
"""
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

SITE = "https://chateliers.com"
LIENS = [
    ("arbre-a-chat-gifi", "griffoir-chat-gifi",
     '<p>Pour les griffoirs seuls de la même enseigne, voir notre relevé du '
     '<a href="/blogs/conseils/griffoir-chat-gifi">griffoir chat chez Gifi</a>.</p>'),
    ("arbre-a-chat-action", "griffoir-chat-action",
     '<p>Pour les griffoirs seuls de la même enseigne, voir notre relevé du '
     '<a href="/blogs/conseils/griffoir-chat-action">griffoir chat chez Action</a>.</p>'),
    ("herbe-a-chat-a-quoi-ca-sert", "herbe-a-chat-action",
     '<p>Pour ce qu\'une enseigne de bazar vend sous ce nom, voir notre relevé de '
     'l\'<a href="/blogs/conseils/herbe-a-chat-action">herbe à chat chez Action</a>.</p>'),
]

Q = """query($q: String!) { articles(first: 1, query: $q) {
  nodes { id handle isPublished publishedAt body } } }"""
M = """mutation($id: ID!, $a: ArticleUpdateInput!) {
  articleUpdate(id: $id, article: $a) {
    article { handle isPublished publishedAt }
    userErrors { field message }
  }
}"""


def inserer(corps, cible, phrase):
    """Le corps avec `phrase` posee avant la derniere H2, ou None si le lien y est deja."""
    if f'/blogs/conseils/{cible}"' in corps:
        return None
    i = corps.rfind("<h2")
    if i < 0:
        raise ValueError("corps sans H2 : rien a quoi accrocher le lien")
    return corps[:i] + phrase + "\n\n" + corps[i:]


def en_ligne(handle):
    req = urllib.request.Request(f"{SITE}/blogs/conseils/{handle}", method="HEAD",
                                 headers={"User-Agent": "Mozilla/5.0"})
    try:
        return urllib.request.urlopen(req, timeout=30).status == 200
    except urllib.error.HTTPError:
        return False


def main(argv):
    from shopify import gql  # import tardif : les tests n'ont pas besoin du reseau
    ecrire = "--ecrire" in argv
    code = 0
    for source, cible, phrase in LIENS:
        if not en_ligne(cible):
            print(f"ATTEND  {source} -> {cible} : cible pas encore en ligne")
            continue
        n = gql(Q, {"q": f"handle:{source}"})["data"]["articles"]["nodes"]
        if not n:
            print(f"ERREUR  {source} : introuvable"); code = 1; continue
        x = n[0]
        neuf = inserer(x["body"], cible, phrase)
        if neuf is None:
            print(f"DEJA    {source} -> {cible}")
            continue
        if len(neuf) != len(x["body"]) + len(phrase) + 2:
            print(f"ERREUR  {source} : longueur inattendue, rien ecrit"); code = 1; continue
        if not ecrire:
            print(f"DRY     {source} -> {cible} : +{len(phrase)} c avant la derniere H2")
            continue
        r = gql(M, {"id": x["id"], "a": {"body": neuf}})
        d = r.get("data", {}).get("articleUpdate") if "errors" not in r else None
        if not d or d["userErrors"]:
            print(f"ERREUR  {source} :", r.get("errors") or d["userErrors"]); code = 1; continue
        apres = d["article"]
        bouge = apres["publishedAt"] != x["publishedAt"] or apres["isPublished"] != x["isPublished"]
        print(f"POSE    {source} -> {cible}  isPublished={apres['isPublished']}"
              f"{'  ATTENTION : publication modifiee' if bouge else ''}")
        code = code or int(bouge)
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
