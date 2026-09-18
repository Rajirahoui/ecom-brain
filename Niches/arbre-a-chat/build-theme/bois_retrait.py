#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Retire le positionnement « bois contre carton » du site (2026-09-17).

POURQUOI. Le site opposait le bois au carton comme argument de vente, alors
que son catalogue n'est pas tout en bois : l'arbre 184 est en panneau de
particules, et sa propre fiche le dit. L'audit de coherence du 15/09 avait
releve la contradiction (§ C) sans la trancher. Decision de Raji le 17/09 :
on retire la revendication.

Un avis fournisseur du Massif, ecarte du rendu le meme jour, ajoute une raison
plus lourde : « les poteaux sont des cubes de carton recouverts de tissu ou de
corde ». Si c'est exact, le kicker denoncait ce que le produit vedette est.
A verifier aupres du fournisseur ou a la commande test.

CE QUI N'EST PAS TOUCHE, et c'est deliberе : les mentions de matiere qui sont
des FAITS et non un positionnement. « Panneau de particules, pas en bois
massif » sur le 184, « bois clair » des parcours muraux, « pin massif annonce
par le fabricant ». Retirer un fait vrai serait l'erreur symetrique.

LE KICKER. « DU BOIS, PAS DU CARTON » devient « SON POSTE POUR REGARDER
DEHORS », choisi par Raji parmi cinq propositions, tire de la journee type du
persona : le chat seul la journee, qui cherche un poste en hauteur pour
scruter dehors par la fenetre. Il ne promet rien a prouver.

Usage : python3 bois_retrait.py --theme <id>            essai a blanc
        python3 bois_retrait.py --theme <id> --ecrire   applique
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

LIVE_INTERDIT = "200172011903"  # le theme en ligne ne se patche pas a l'aveugle

LIRE = """query($id:ID!,$n:[String!]){ theme(id:$id){ name
  files(first:20, filenames:$n){ nodes{ filename
    body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
UPSERT = """mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){
  themeFilesUpsert(themeId:$id, files:$f){ upsertedThemeFiles{ filename }
    userErrors{ filename message } } }"""

# fichier -> [(avant, apres, occurrences attendues)]
THEME = {
    "sections/ch-accueil.liquid": [
        (">DU BOIS, PAS DU CARTON</div>", ">SON POSTE POUR REGARDER DEHORS</div>", 2),
        ("Des arbres à chat en bois, assez beaux", "Des arbres à chat assez beaux", 2),
    ],
    "sections/ch-fiche.liquid": [
        ("Le Massif, arbre à chat en bois", "Le Massif, arbre à chat", 2),
        ("Ici la vis tient dans le bois, la base est large et posée à plat.",
         "Ici la base est large et posée à plat.", 2),
    ],
    "sections/ch-guide.liquid": [
        ("Du bois, pas du carton. Et des chiffres, pas des adjectifs.",
         "Des chiffres, pas des adjectifs.", 2),
    ],
    "sections/ch-guide7.liquid": [
        ("Le Massif, arbre à chat en bois et sisal", "Le Massif, arbre à chat", 2),
    ],
    "sections/ch-header.liquid": [
        ("Le Massif, arbre à chat en bois et sisal", "Le Massif, arbre à chat", 1),
    ],
}

# Le Massif, dans le catalogue.
TITRE = ("Le Massif · arbre à chat en bois", "Le Massif · arbre à chat")
SEO_T = ("Le Massif : arbre à chat en bois, 144 à 180 cm",
         "Le Massif : arbre à chat, 144 à 180 cm")
SEO_D = ("Un arbre à chat construit comme un meuble : structure bois, poteaux gainés de sisal naturel",
         "Un arbre à chat construit comme un meuble : poteaux gainés de sisal naturel")
DESC = [
    ("<strong>structure bois</strong>, poteaux gainés de <strong>sisal naturel</strong>",
     "poteaux gainés de <strong>sisal naturel</strong>", 1),
    ("<h2>L'arbre à chat en bois qui se règle à votre pièce</h2>",
     "<h2>L'arbre à chat qui se règle à votre pièce</h2>", 1),
    ("Un <strong>arbre à chat en bois</strong> dessiné pour rester au milieu du salon",
     "Un <strong>arbre à chat</strong> dessiné pour rester au milieu du salon", 1),
]

ECHECS = []


def substituer(txt, regles, ou):
    for avant, apres, attendu in regles:
        n = txt.count(avant)
        if n == 0 and apres in txt:
            print(f"    deja fait : {avant[:46]}")
            continue
        if n != attendu:
            ECHECS.append(f"{ou} : « {avant[:46]} » trouve {n} fois, {attendu} attendu")
            continue
        txt = txt.replace(avant, apres)
        print(f"    {n}x  {avant[:52]}")
    return txt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--theme", required=True)
    ap.add_argument("--ecrire", action="store_true")
    a = ap.parse_args()
    if a.theme == LIVE_INTERDIT and a.ecrire:
        raise SystemExit("ARRET : ce script n'ecrit pas sur le theme en ligne.")

    gid = f"gid://shopify/OnlineStoreTheme/{a.theme}"
    t = gql(LIRE, {"id": gid, "n": list(THEME)})["data"]["theme"]
    fichiers = {n["filename"]: n["body"]["content"] for n in t["files"]["nodes"]}
    print(f"Theme {a.theme} « {t['name'] }»\n")
    neuf = {}
    for nom, regles in THEME.items():
        print(f"  {nom}")
        src = fichiers[nom]
        out = substituer(src, regles, nom)
        if out != src:
            neuf[nom] = out

    print("\n  catalogue, le-massif")
    p = gql("""{ productByHandle(handle:"le-massif"){ id descriptionHtml seo{ title description }
        metafields(first:30){nodes{ id namespace key type value }} } }""")["data"]["productByHandle"]
    metas = {f"{m['namespace']}.{m['key']}": m for m in p["metafields"]["nodes"]}
    prod = {}
    if p["descriptionHtml"].count(TITRE[0]) or True:
        d = substituer(p["descriptionHtml"], DESC, "descriptionHtml")
        if d != p["descriptionHtml"]:
            prod["descriptionHtml"] = d
    seo = {}
    if TITRE[0] in (p["seo"]["title"] or "") or SEO_T[0] == p["seo"]["title"]:
        seo["title"] = SEO_T[1]
        print(f"    seo.title -> {SEO_T[1]}")
    if p["seo"]["description"] and SEO_D[0] in p["seo"]["description"]:
        seo["description"] = p["seo"]["description"].replace(*SEO_D)
        print("    seo.description : structure bois retiree")
    if seo:
        prod["seo"] = seo

    if ECHECS:
        print("\nECHECS :")
        for e in ECHECS:
            print("  " + e)
        return 1
    print(f"\n{len(neuf)} fichier(s) de theme, {1 if prod else 0} produit a ecrire")
    if not a.ecrire:
        print("Essai a blanc. Relancer avec --ecrire.")
        return 0

    if neuf:
        r = gql(UPSERT, {"id": gid, "f": [{"filename": k, "body": {"type": "TEXT", "value": v}}
                                          for k, v in neuf.items()]})
        err = r["data"]["themeFilesUpsert"]["userErrors"]
        if err:
            raise SystemExit(f"ARRET : {err}")
        print("Theme pousse :", [x["filename"] for x in r["data"]["themeFilesUpsert"]["upsertedThemeFiles"]])

    entree = {"id": p["id"], "title": TITRE[1], **prod}
    r = gql("""mutation($input:ProductInput!){ productUpdate(input:$input){
      product{ title } userErrors{ field message } } }""", {"input": entree})
    err = r["data"]["productUpdate"]["userErrors"]
    if err:
        raise SystemExit(f"ARRET produit : {err}")
    print("Produit :", r["data"]["productUpdate"]["product"]["title"])

    m = metas.get("global.title_tag")
    if m and m["value"] == SEO_T[0]:
        gql("""mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
          metafields{ key } userErrors{ message } } }""",
            {"m": [{"ownerId": p["id"], "namespace": "global", "key": "title_tag",
                    "type": m["type"], "value": SEO_T[1]}]})
        print("Metachamp global.title_tag aligne")
    return 0


sys.exit(main())
