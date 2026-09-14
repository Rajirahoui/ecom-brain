#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Retire l'allegation « bois massif » partout ou elle decrit un produit vendu.

Trouve a l'execution du plan, et absent de l'audit du 14/09 : retirer « bois massif »
du titre produit ne suffit pas, parce que la formule vit a trois autres endroits.

  1. Le H1 du Massif est ECRIT EN DUR dans sections/ch-fiche.liquid, en version
     bureau et en version mobile. Le titre admin peut donc etre corrige sans que
     le client voie le moindre changement.
  2. Sept articles de blog poussent « Voir nos arbres a chat en bois massif », qui
     etend l'allegation a TOUTE la gamme, alors que l'arbre 184 est en panneau de
     particules et que la matiere du Massif n'a jamais ete relevee.
  3. Un article decrit « notre modele en bois massif », et un alt d'image porte la
     meme formule.

DEUX OCCURRENCES SONT LEGITIMES ET NE SONT PAS TOUCHEES :
  - le metachamp fiche.bandes de l'arbre 184 dit « pas en bois massif » : c'est un
    dementi honnete, exactement ce que le gate demande ;
  - l'article fabriquer-un-arbre-a-chat conseille « du bois massif ou du contreplaque »
    a qui construit le sien : c'est un conseil, pas une description de produit vendu.

C'est pourquoi le harnais ne cherche pas la chaine « bois massif » toute nue mais
les deux formules qui affirment : « a chat en bois massif » et « modele en bois massif ».

Usage :
    python3 gmc_bois_massif.py            # dry-run
    python3 gmc_bois_massif.py --ecrire   # applique
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
THEME = "gid://shopify/OnlineStoreTheme/199887847807"
SAUVEGARDE = Path(__file__).parent / "backup-bois-massif-2026-09-14"

REMPLACEMENTS = [
    ("Le Massif, arbre à chat en bois massif", "Le Massif, arbre à chat en bois"),
    ("Voir nos arbres à chat en bois massif", "Voir nos arbres à chat en bois"),
    # Le balisage coupe la phrase dans fabriquer-un-arbre-a-chat : sans cette
    # variante, l'occurrence passe au travers en rendant un compte de zero.
    ("notre modèle en <strong>bois massif</strong>", "notre modèle le plus lourd"),
    ("notre modèle en bois massif", "notre modèle le plus lourd"),
    ("arbre à chat en bois massif, dans un salon", "arbre à chat en bois, dans un salon"),
]

FICHIERS_THEME = ["sections/ch-fiche.liquid"]

LIRE_THEME = """query($id:ID!,$f:[String!]){ theme(id:$id){ files(first:5, filenames:$f){
        nodes{ filename body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }"""

ECRIRE_THEME = """mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){
        themeFilesUpsert(themeId:$id, files:$f){ userErrors{ filename message } } }"""


def appliquer(texte):
    compte = 0
    for ancien, nouveau in REMPLACEMENTS:
        compte += texte.count(ancien)
        texte = texte.replace(ancien, nouveau)
    return texte, compte


def main():
    SAUVEGARDE.mkdir(exist_ok=True)
    total = 0

    a_pousser = []
    for n in gql(LIRE_THEME, {"id": THEME, "f": FICHIERS_THEME})["data"]["theme"]["files"]["nodes"]:
        avant = n["body"]["content"]
        (SAUVEGARDE / n["filename"].replace("/", "__")).write_text(avant, encoding="utf-8")
        apres, compte = appliquer(avant)
        assert apres.count("\n") == avant.count("\n"), f"{n['filename']} a perdu des lignes"
        print(f"  {compte:>2} dans theme/{n['filename']}")
        total += compte
        if apres != avant:
            a_pousser.append({"filename": n["filename"], "body": {"type": "TEXT", "value": apres}})

    articles = gql("{ articles(first:50){ nodes{ id handle title body } } }")["data"]["articles"]["nodes"]
    (SAUVEGARDE / "articles.json").write_text(
        json.dumps(articles, ensure_ascii=False, indent=1), encoding="utf-8")
    maj_articles = []
    for a in articles:
        apres, compte = appliquer(a["body"] or "")
        if compte:
            print(f"  {compte:>2} dans article/{a['handle']}")
            total += compte
            maj_articles.append({"id": a["id"], "body": apres})

    print(f"\ntotal : {total} occurrences, {len(a_pousser)} fichier(s) de theme, "
          f"{len(maj_articles)} article(s)")
    if not ECRIRE:
        print("dry-run, rien ecrit. Relancer avec --ecrire.")
        return

    if a_pousser:
        r = gql(ECRIRE_THEME, {"id": THEME, "f": a_pousser})
        print("themeFilesUpsert :", r["data"]["themeFilesUpsert"]["userErrors"] or "OK")

    for a in maj_articles:
        r = gql("""mutation($a:ArticleUpdateInput!, $id:ID!){
                     articleUpdate(id:$id, article:$a){ article{ handle } userErrors{ field message } } }""",
                {"id": a["id"], "a": {"body": a["body"]}})
        erreurs = r["data"]["articleUpdate"]["userErrors"]
        print("articleUpdate :", erreurs or r["data"]["articleUpdate"]["article"]["handle"])


main()
