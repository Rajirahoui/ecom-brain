#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Premier lot de corrections issues du tri de la sweep, decisions de Raji du 14/09.

B5  Les promotions ont une fin.
    Les quatre remises restent actives et sans date de fin : Raji a demande de ne
    toucher ni aux remises, ni aux prix barres, ni au bloc formules. Le seul levier
    restant est donc la copy. La promesse d'une offre de lancement datee disparait,
    et le refus « une promotion qui ne finit jamais » aussi, puisque les remises du
    store ne finissent pas. A la place, ce qui est vrai et verifie le 14/09 : la
    remise est automatique et le prix paye est celui qui s'affiche.

B6  Le panneau de particules.
    La page Notre histoire refusait « du panneau de particules recouvert de moquette »
    pendant qu'un produit ACTIVE en est fait et le dit sur sa fiche. Le refus devient
    ce qu'il est vraiment : refuser de le CACHER, pas de le vendre. Decision de Raji.
    L'accueil n'est pas touche, Raji a choisi de lui laisser sa promesse.

M4  « Un chiffre que je n'ai pas constate ne s'affiche pas ».
    Faux : toutes les cotes publiees sont annoncees par le fabricant, ce que les
    fiches disent elles-memes. ET CORRECTION DE MON PROPRE CORRECTIF : la passe
    gmc_promesses.py de ce matin a ecrit « les cotes constatees », qui est exactement
    le mot que ce constat invalide. On remplace une promesse fausse par une promesse
    verifiable : la cote est publiee AVEC SA SOURCE.

M8  « Pieces d'usure vendues a l'unite », dans le bandeau de toutes les pages.
    Une seule piece est vendue a l'unite, le poteau sisal, compatible avec un arbre
    sur sept. Le bandeau dit desormais laquelle.

M2  La collection Pieces de rechange annonce que les pieces ne sont pas encore au
    catalogue, et en vend quatre.

B4  Deux articles publies pointent vers des produits qui rendent 404 : le duo canape
    (DRAFT) et l'arbre double niche (passe en DRAFT aujourd'hui).

Usage :
    python3 gmc_sweep_lot1.py            # dry-run
    python3 gmc_sweep_lot1.py --ecrire   # applique
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
THEME = "gid://shopify/OnlineStoreTheme/199887847807"
SAUVEGARDE = Path(__file__).parent / "backup-sweep-lot1-2026-09-14"

THEME_REMPLACEMENTS = [
    # B6 : le refus devient precis
    ("Du panneau de particules recouvert de moquette.",
     "Du panneau de particules vendu sans le dire."),
    # B5 : plus d'offre de lancement datee, plus de refus qu'on ne tient pas
    ("Une promotion qui ne finit jamais.",
     "Un prix barré qui n'a jamais été pratiqué."),
    ("Les promotions ont une fin",
     "Les remises sont automatiques"),
    ("L'offre de lancement porte une date de fin réelle, la même pour tout le monde. "
     "À l'échéance, le prix catalogue revient vraiment.",
     "Aucun code à chercher, aucune condition cachée : la remise s'applique au panier, "
     "la même pour tout le monde, et le prix payé est celui qui s'affiche."),
    # M4 : la cote se publie avec sa source, elle n'est pas « constatee »
    ("Un chiffre que je n'ai pas constaté ne s'affiche pas.",
     "Un chiffre sans source ne s'affiche pas."),
    ("Mesurés avant d'être publiés", "Publiés avec leur source"),
    ("Les cotes constatées, en clair sur chaque fiche.",
     "Les cotes en clair sur chaque fiche, avec leur source."),
    ("Les cotes constatées, en clair", "Les cotes en clair, avec leur source"),
    ("Chaque fiche CHATELIERS publie les cotes constatées, et dit lesquelles manquent.",
     "Chaque fiche CHATELIERS publie ses cotes avec leur source, et dit lesquelles manquent."),
    ("Chaque fiche publie les cotes constatées, et dit lesquelles manquent.",
     "Chaque fiche publie ses cotes avec leur source, et dit lesquelles manquent."),
    ("Les cotes constatées, publiées", "Les cotes publiées avec leur source"),
    # M8 : on nomme la piece reellement vendue a l'unite
    ("Pièces d'usure vendues à l'unité", "Poteau sisal vendu à l'unité"),
]

FICHIERS_THEME = [
    "sections/ch-histoire.liquid",
    "sections/ch-accueil.liquid",
    "sections/ch-collection.liquid",
    "sections/ch-guide.liquid",
    "sections/ch-fiche.liquid",
    "sections/ch-fiche-produit.liquid",
    "sections/ch-header.liquid",
    "snippets/ch-mega-panneau.liquid",
]

# B4 : les deux liens morts
ARTICLES = {
    "chat-griffe-canape": [
        ('il faut les deux : c\'est ce que réunit <a href="/products/duo-canape-griffoir-planches">'
         'le duo canapé</a>, un poteau de 42 cm à base ronde de 30 cm contre l\'accoudoir, et deux '
         'planches de sisal tissé de 60 × 30 cm pour le côté.',
         'il faut les deux : <a href="/products/griffoir-vertical-42-cm-base-stable">un poteau de '
         '42 cm à base ronde</a> contre l\'accoudoir, et <a href="/products/planche-murale-sisal-lot-de-2">'
         'deux planches de sisal tissé</a> pour le côté.'),
    ],
    "nouveau-chat-a-la-maison": [
        ('et plusieurs sont dessinés pour deux occupants',
         'et l\'un d\'eux est dessiné pour deux occupants'),
        ('<p>L\'<a href="/products/arbre-a-chat-multi-niveaux-double-niche">arbre à chat pour deux '
         'chats, à double niche</a> donne à chacun sa cachette fermée et son étage, avec un perchoir '
         'supérieur pour celui qui prend le haut. L\'<a href="/products/'
         'arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac">arbre de 184 cm à deux niches et hamac</a> '
         'ajoute deux perchoirs',
         '<p>L\'<a href="/products/arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac">arbre de 184 cm '
         'à deux niches et hamac</a> porte deux perchoirs'),
    ],
}

# M2 : la collection qui dit ne pas vendre ce qu'elle vend
COLLECTION = ("pieces-de-rechange", [
    ("entrent au catalogue avec la commande test, pas avant",
     "entrent au catalogue une fois la référence commandée et reçue"),
])

LIRE_THEME = """query($id:ID!,$f:[String!]){ theme(id:$id){ files(first:20, filenames:$f){
        nodes{ filename body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
ECRIRE_THEME = """mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){
        themeFilesUpsert(themeId:$id, files:$f){ userErrors{ filename message } } }"""


def appliquer(texte, paires, ou):
    compte = 0
    for vieux, neuf in paires:
        n = texte.count(vieux)
        if not n:
            print(f"  ATTENTION {ou} : introuvable -> {vieux[:70]}")
            continue
        texte = texte.replace(vieux, neuf)
        compte += n
    return texte, compte


def main():
    SAUVEGARDE.mkdir(exist_ok=True)
    total = 0

    a_pousser = []
    noeuds = gql(LIRE_THEME, {"id": THEME, "f": FICHIERS_THEME})["data"]["theme"]["files"]["nodes"]
    assert len(noeuds) == len(FICHIERS_THEME), f"{len(noeuds)} fichiers lus sur {len(FICHIERS_THEME)}"
    for n in sorted(noeuds, key=lambda x: FICHIERS_THEME.index(x["filename"])):
        avant = n["body"]["content"]
        (SAUVEGARDE / n["filename"].replace("/", "__")).write_text(avant, encoding="utf-8")
        apres, compte = avant, 0
        for vieux, neuf in THEME_REMPLACEMENTS:
            c = apres.count(vieux)
            apres = apres.replace(vieux, neuf)
            compte += c
        assert apres.count("\n") == avant.count("\n"), f"{n['filename']} a perdu des lignes"
        if compte:
            print(f"  {compte:>2} dans theme/{n['filename']}")
            total += compte
        if apres != avant:
            a_pousser.append({"filename": n["filename"], "body": {"type": "TEXT", "value": apres}})

    arts = gql("{ articles(first:60){ nodes{ id handle body } } }")["data"]["articles"]["nodes"]
    (SAUVEGARDE / "articles.json").write_text(
        json.dumps(arts, ensure_ascii=False, indent=1), encoding="utf-8")
    maj_arts = []
    for a in arts:
        if a["handle"] not in ARTICLES:
            continue
        corps, compte = appliquer(a["body"], ARTICLES[a["handle"]], f"article/{a['handle']}")
        if compte:
            print(f"  {compte:>2} dans article/{a['handle']}")
            total += compte
            maj_arts.append({"id": a["id"], "body": corps})

    cols = gql("{ collections(first:30){ nodes{ id handle descriptionHtml } } }")["data"]["collections"]["nodes"]
    handle, paires = COLLECTION
    col = [c for c in cols if c["handle"] == handle][0]
    (SAUVEGARDE / "collection.html").write_text(col["descriptionHtml"] or "", encoding="utf-8")
    desc, compte = appliquer(col["descriptionHtml"] or "", paires, f"collection/{handle}")
    if compte:
        print(f"  {compte:>2} dans collection/{handle}")
        total += compte

    print(f"\ntotal : {total} occurrences, {len(a_pousser)} fichier(s) de theme, "
          f"{len(maj_arts)} article(s), {1 if compte else 0} collection")
    if not ECRIRE:
        print("dry-run, rien ecrit. Relancer avec --ecrire.")
        return

    if a_pousser:
        r = gql(ECRIRE_THEME, {"id": THEME, "f": a_pousser})
        print("themeFilesUpsert :", r["data"]["themeFilesUpsert"]["userErrors"] or "OK")
    for a in maj_arts:
        r = gql("""mutation($id:ID!,$a:ArticleUpdateInput!){ articleUpdate(id:$id, article:$a){
                     article{handle} userErrors{field message} } }""",
                {"id": a["id"], "a": {"body": a["body"]}})
        print("articleUpdate :", r["data"]["articleUpdate"]["userErrors"]
              or r["data"]["articleUpdate"]["article"]["handle"])
    if compte:
        r = gql("""mutation($i:CollectionInput!){ collectionUpdate(input:$i){
                     collection{handle} userErrors{field message} } }""",
                {"i": {"id": col["id"], "descriptionHtml": desc}})
        print("collectionUpdate :", r["data"]["collectionUpdate"]["userErrors"]
              or r["data"]["collectionUpdate"]["collection"]["handle"])


main()
