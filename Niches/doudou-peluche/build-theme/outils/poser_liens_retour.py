#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose un lien retour dans des articles Calinuage deja crees, pour fermer le hub et spoke.

Ne touche QUE le corps. `cadeau-naissance-original` est programme au 05/11 et pas encore
paru : passer par `envoyer_articles.py` republierait sa fiche entiere et risquerait de
deplacer sa date. Ici, un articleUpdate sur le seul champ `body`.

Le corps est lu en ligne, comme chez Chateliers, pour ne jamais ecraser le servi par le
local. Les fichiers locaux sont resynchronises ensuite, pour que le gate garde la main.

Un spoke ne peut pointer son hub que si le hub parait AVANT lui. Ici les deux spokes
sont en ligne depuis le 02 et le 05/11 et le hub parait le 13 : le lien retour serait un
404 pour le lecteur, ce que le gate refuse a juste titre. D'ou `--retirer`, a lancer
maintenant, et le passage normal a relancer une fois le hub paru.

Usage : python3 outils/poser_liens_retour.py --test | --blanc | --retirer | (rien)
"""
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI))
from boutique import charger_env, graphql  # noqa: E402

ENV = "~/.shopify-calinuage.env"
BLOG = "conseils"
H2_PAA = "Les questions que Google pose"

LIENS = [
    ("cadeau-naissance-filleule",
     "<p>Pour un panorama complet des familles d'idées, voir "
     '<a href="/blogs/conseils/idee-cadeau-naissance">nos idées de cadeau de naissance</a>.</p>'),
    ("cadeau-naissance-original",
     "<p>Le guide général, avec les familles d'idées et ce qui fait doublon : "
     '<a href="/blogs/conseils/idee-cadeau-naissance">idées de cadeau de naissance</a>.</p>'),
]


def articles_en_ligne():
    env = charger_env(ENV)
    requete = """query($q:String!){ blogs(first:1, query:$q){ nodes{ articles(first:250){
      nodes{ id handle body isPublished } } } } }"""
    noeuds = graphql(env, requete, {"q": f"handle:{BLOG}"})["data"]["blogs"]["nodes"][0]
    return {a["handle"]: a for a in noeuds["articles"]["nodes"]}


def cible_de(phrase):
    m = re.search(r'href="/blogs/conseils/([a-z0-9\-]+)"', phrase)
    return m.group(1) if m else None


def inserer(corps, phrase):
    if phrase in corps:
        return corps
    m = re.search(r"<h2[^>]*>[^<]*%s" % re.escape(H2_PAA), corps)
    if not m:
        return corps + "\n" + phrase
    return corps[:m.start()] + phrase + "\n" + corps[m.start():]


def test():
    rates = []
    en_ligne = articles_en_ligne()
    for handle, phrase in LIENS:
        if handle not in en_ligne:
            rates.append(f"{handle} absent en ligne")
            continue
        c = en_ligne[handle]["body"]
        une = inserer(c, phrase)
        if une.count(phrase) != 1 or inserer(une, phrase) != une:
            rates.append(f"{handle} : inserer n'est pas idempotente")
        if H2_PAA in c and une.index(phrase) > une.index(H2_PAA):
            rates.append(f"{handle} : phrase posee apres la H2 des PAA")
        # Le garde-fou de date : poser vers une cible non publiee sert un 404.
        cible = cible_de(phrase)
        if not cible:
            rates.append(f"{handle} : aucune cible lisible dans la phrase")
        elif (en_ligne.get(cible) or {}).get("isPublished"):
            rates.append(f"{handle} : la cible {cible} est deja en ligne, "
                         f"le cas du garde-fou ne se teste plus")
    for r in rates:
        print("   -", r)
    print("ECHEC des cas" if rates else f"Cas : conformes ({len(LIENS)} liens prevus).")
    return 1 if rates else 0


def main():
    if "--test" in sys.argv:
        return test()
    blanc = "--blanc" in sys.argv
    env = charger_env(ENV)
    en_ligne = articles_en_ligne()
    requete = """mutation($id:ID!, $article:ArticleUpdateInput!){
      articleUpdate(id:$id, article:$article){ article{ handle }
      userErrors{ field message } } }"""
    retirer = "--retirer" in sys.argv
    poses = 0
    for handle, phrase in LIENS:
        a = en_ligne.get(handle)
        if a is None:
            raise SystemExit(f"article introuvable en ligne : {handle}")
        cible = cible_de(phrase)
        if not retirer and not (en_ligne.get(cible) or {}).get("isPublished"):
            print(f"  SAUTE     {handle} : la cible {cible} n'est pas en ligne, "
                  f"le lien serait un 404")
            continue
        neuf = a["body"].replace(phrase + "\n", "").replace(phrase, "") if retirer \
            else inserer(a["body"], phrase)
        if neuf == a["body"]:
            print(f"  deja la  {handle}")
            continue
        if not blanc:
            r = graphql(env, requete, {"id": a["id"], "article": {"body": neuf}})["data"]["articleUpdate"]
            if r["userErrors"]:
                raise SystemExit(f"{handle} : {r['userErrors']}")
            local = ICI / "articles" / f"{handle}.html"
            if local.exists():
                texte_local = local.read_text(encoding="utf-8")
                local.write_text(
                    texte_local.replace(phrase + "\n", "").replace(phrase, "") if retirer
                    else inserer(texte_local, phrase), encoding="utf-8")
        verbe = "retire" if retirer else ("poserait" if blanc else "pose")
        print(f"  {verbe}  {handle}")
        poses += 1
    print(f"{poses} lien(s) {'a poser' if blanc else 'posés'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
