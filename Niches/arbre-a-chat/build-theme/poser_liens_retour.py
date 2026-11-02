#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose un lien retour dans des articles DEJA EN LIGNE, pour fermer le hub et spoke.

Le corps est lu EN LIGNE, jamais sur le disque : Chateliers a 44 articles publies pour
39 corps dans articles/, et `herbe-a-chat-a-quoi-ca-sert`, l'une des cibles, fait partie
des cinq qui manquent. Lire le fichier local l'ecraserait avec du vide, ou mourrait sur
FileNotFoundError.

La phrase est inseree juste avant la H2 des PAA, et la fonction est idempotente : une
phrase deja presente n'est pas reposee.

ATTENTION a la date : un lien ne se pose que si sa CIBLE est deja en ligne. Les trois
cibles ci-dessous paraissent entre le 09 et le 20/11, alors que les trois sources sont
publiees depuis longtemps. Poser avant la parution de la cible, c'est servir un 404 au
lecteur. Le script refuse donc de poser un lien dont la cible n'est pas publiee.

Usage : python3 poser_liens_retour.py --test   # les cas, sans rien ecrire
        python3 poser_liens_retour.py --blanc  # montre ce qui serait pose
        python3 poser_liens_retour.py          # pose les liens dont la cible est en ligne
        python3 poser_liens_retour.py --retirer
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
BLOG = "conseils"
H2_PAA = "Les questions que Google pose"

# (handle de l'article a modifier, phrase a inserer)
LIENS = [
    ("pourquoi-mon-chat-me-suit-partout",
     '<p>Le cas des toilettes mérite son propre guide : voir '
     '<a href="/blogs/conseils/pourquoi-mon-chat-me-suit-aux-toilettes">pourquoi votre chat '
     'vous suit aux toilettes</a>.</p>'),
    ("chat-qui-miaule-la-nuit",
     '<p>Si les miaulements ne se limitent pas à la nuit, voir '
     '<a href="/blogs/conseils/chat-qui-miaule-tout-le-temps">un chat qui miaule tout le '
     'temps</a>.</p>'),
    ("herbe-a-chat-a-quoi-ca-sert",
     "<p>L'herbe du jardin, elle, répond à un autre besoin : voir "
     '<a href="/blogs/conseils/pourquoi-mon-chat-mange-de-l-herbe">pourquoi un chat mange '
     "de l'herbe</a>.</p>"),
]


def etat_en_ligne():
    """{handle: isPublished} pour tout le blog."""
    requete = """query($q:String!){ blogs(first:1, query:$q){ nodes{ articles(first:250){
      nodes{ handle isPublished } } } } }"""
    noeuds = gql(requete, {"q": f"handle:{BLOG}"})["data"]["blogs"]["nodes"][0]
    return {a["handle"]: a["isPublished"] for a in noeuds["articles"]["nodes"]}


def cible_de(phrase):
    m = re.search(r'href="/blogs/conseils/([a-z0-9\-]+)"', phrase)
    return m.group(1) if m else None


def corps_en_ligne(handle):
    """Le corps HTML servi par Shopify, pas celui du disque."""
    requete = """query($q:String!){ blogs(first:1, query:$q){ nodes{ articles(first:250){
      nodes{ handle body } } } } }"""
    noeuds = gql(requete, {"q": f"handle:{BLOG}"})["data"]["blogs"]["nodes"][0]
    for a in noeuds["articles"]["nodes"]:
        if a["handle"] == handle:
            return a["body"]
    raise SystemExit(f"article introuvable en ligne : {handle}")


def inserer(corps, phrase):
    """La phrase va juste avant la H2 des PAA, ou en fin de corps si elle manque."""
    if phrase in corps:
        return corps
    m = re.search(r"<h2[^>]*>[^<]*%s" % re.escape(H2_PAA), corps)
    if not m:
        return corps + "\n" + phrase
    return corps[:m.start()] + phrase + "\n" + corps[m.start():]


def _ecrire(handle, corps):
    ident = gql("""query($q:String!){ blogs(first:1, query:$q){ nodes{
                 articles(first:250){ nodes{ id handle } } } } }""",
                {"q": f"handle:{BLOG}"})["data"]["blogs"]["nodes"][0]
    gid = next(a["id"] for a in ident["articles"]["nodes"] if a["handle"] == handle)
    r = gql("""mutation($id:ID!, $article:ArticleUpdateInput!){
             articleUpdate(id:$id, article:$article){ article{ handle }
             userErrors{ field message } } }""",
            {"id": gid, "article": {"body": corps}})["data"]["articleUpdate"]
    if r["userErrors"]:
        raise SystemExit(f"{handle} : {r['userErrors']}")


def poser_lien(handle, phrase, ecrire=True):
    """Idempotente : rend (modifie, corps) et n'ecrit que s'il y a un changement."""
    corps = corps_en_ligne(handle)
    neuf = inserer(corps, phrase)
    if neuf == corps:
        return False, corps
    if ecrire:
        requete = """mutation($id:ID!, $article:ArticleUpdateInput!){
          articleUpdate(id:$id, article:$article){ article{ id handle }
          userErrors{ field message } } }"""
        ident = gql("""query($q:String!){ blogs(first:1, query:$q){ nodes{
                     articles(first:250){ nodes{ id handle } } } } }""",
                    {"q": f"handle:{BLOG}"})["data"]["blogs"]["nodes"][0]
        gid = next(a["id"] for a in ident["articles"]["nodes"] if a["handle"] == handle)
        r = gql(requete, {"id": gid, "article": {"body": neuf}})["data"]["articleUpdate"]
        if r["userErrors"]:
            raise SystemExit(f"{handle} : {r['userErrors']}")
    return True, neuf


def test():
    rates = []
    # Review Focus 5 : la cible sans fichier local se lit quand meme, en ligne.
    orphelin = "herbe-a-chat-a-quoi-ca-sert"
    if (RACINE / "articles" / f"{orphelin}.html").exists():
        rates.append(f"{orphelin} a un fichier local : le cas teste n'existe plus")
    corps = corps_en_ligne(orphelin)
    if len(corps) < 5000 or "<h2" not in corps:
        rates.append(f"{orphelin} : corps en ligne trop court ou sans H2 ({len(corps)})")

    # Idempotence, sans rien ecrire.
    handle, phrase = LIENS[0]
    c = corps_en_ligne(handle)
    une = inserer(c, phrase)
    deux = inserer(une, phrase)
    if une.count(phrase) != 1 or deux != une:
        rates.append("inserer n'est pas idempotente")
    if une == c and phrase not in c:
        rates.append("inserer n'a rien insere")

    # La phrase se place avant la H2 des PAA quand elle existe.
    if H2_PAA in c and une.index(phrase) > une.index(H2_PAA):
        rates.append("la phrase est posee apres la H2 des PAA")

    for r in rates:
        print("   -", r)
    print("ECHEC des cas" if rates else f"Cas : conformes ({len(LIENS)} liens prevus).")
    return 1 if rates else 0


def main():
    if "--test" in sys.argv:
        return test()
    blanc = "--blanc" in sys.argv
    retirer = "--retirer" in sys.argv
    etat = etat_en_ligne()
    poses = 0
    for handle, phrase in LIENS:
        cible = cible_de(phrase)
        if not retirer and not etat.get(cible):
            print(f"  SAUTE     {handle} : la cible {cible} n'est pas en ligne, "
                  f"le lien serait un 404")
            continue
        if retirer:
            corps = corps_en_ligne(handle)
            neuf = corps.replace(phrase + "\n", "").replace(phrase, "")
            if neuf == corps:
                print(f"  rien     {handle}")
                continue
            if not blanc:
                _ecrire(handle, neuf)
                local = RACINE / "articles" / f"{handle}.html"
                if local.exists():
                    tl = local.read_text(encoding="utf-8")
                    local.write_text(tl.replace(phrase + "\n", "").replace(phrase, ""),
                                     encoding="utf-8")
            print(f"  retire   {handle}")
            poses += 1
            continue
        change, neuf = poser_lien(handle, phrase, ecrire=not blanc)
        if change and not blanc:
            local = RACINE / "articles" / f"{handle}.html"
            if local.exists():
                local.write_text(inserer(local.read_text(encoding="utf-8"), phrase),
                                 encoding="utf-8")
        print(f"  {'poserait' if blanc else ('pose' if change else 'deja la')}  {handle}")
        poses += change
    print(f"{poses} lien(s) traités")
    return 0


if __name__ == "__main__":
    sys.exit(main())
