#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Les deux residus que le harnais a trouves apres la premiere passe de corrections.

RESIDU 1 : la reference fournisseur AMT0279BG est ecrite QUATRE FOIS EN DUR dans
sections/ch-fiche.liquid, sous une formulation differente de celle de la description
(« Donnees : fiche technique fournisseur, ref. AMT0279BG. » contre « Donnee relevee
sur la fiche technique du fournisseur, ref. AMT0279BG. »). Corriger la description
du produit ne changeait donc rien a ce que la page servait. Meme piege que le H1.

RESIDU 2 : le parcours mural 5 elements annonce son origine cinq fois, dans sa
description (2), dans fiche.benefices (1) et dans fiche.bandes (2).
NUANCE IMPORTANTE, a garder au dossier : pour CE produit la mention etait VRAIE et
sourcee. Le tableau de sourcing donne un entrepot France pour la reference
1005012961240617. C'est le seul endroit du store ou l'origine etait honnete.
Elle part quand meme, parce que la decision de Raji du 14/09 dit « remplacer partout »,
et que son motif tient : un store qui dit « prepare a la commande » sur dix-neuf
fiches et « expedie de France » sur la vingtieme attire l'examen plutot qu'il ne
l'evite, et l'entrepot d'une reference AliExpress change sans prevenir.
Pour la restaurer un jour, il suffit de rejouer l'inverse de ce script.

Usage :
    python3 gmc_residus.py            # dry-run
    python3 gmc_residus.py --ecrire   # applique
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
THEME = "gid://shopify/OnlineStoreTheme/199887847807"
SAUVEGARDE = Path(__file__).parent / "backup-residus-2026-09-14"

THEME_REMPLACEMENTS = [
    ("Données : fiche technique fournisseur, réf. AMT0279BG.",
     "Données : fiche technique fournisseur."),
]

PARCOURS = "parcours-mural-5-elements"

PRODUIT_REMPLACEMENTS = [
    ("<h3>Expédié depuis la France, monté par vos soins</h3>",
     "<h3>Préparé à la commande, monté par vos soins</h3>"),
    ("Cet ensemble est expédié depuis la France.",
     "Cet ensemble est préparé à la commande et part en un seul colis."),
]

METACHAMP_REMPLACEMENTS = {
    "fiche.benefices": [
        ("Expédié de France, un seul colis", "Préparé à la commande, un seul colis"),
    ],
    "fiche.bandes": [
        ('["Origine","expédié depuis la France"]',
         '["Expédition","un seul colis, préparé à la commande"]'),
        ('"note":"Cet ensemble est expédié depuis la France."',
         '"note":"Cet ensemble est préparé à la commande et part en un seul colis."'),
    ],
}

LIRE_THEME = """query($id:ID!,$f:[String!]){ theme(id:$id){ files(first:5, filenames:$f){
        nodes{ filename body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }"""

ECRIRE_THEME = """mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){
        themeFilesUpsert(themeId:$id, files:$f){ userErrors{ filename message } } }"""


def appliquer(texte, paires, ou):
    compte = 0
    for ancien, nouveau in paires:
        n = texte.count(ancien)
        if not n:
            print(f"  ATTENTION {ou} : introuvable -> {ancien[:60]}")
            continue
        texte = texte.replace(ancien, nouveau)
        compte += n
        print(f"  {n:>2} dans {ou}")
    return texte, compte


def main():
    SAUVEGARDE.mkdir(exist_ok=True)
    total = 0

    a_pousser = []
    n = gql(LIRE_THEME, {"id": THEME, "f": ["sections/ch-fiche.liquid"]})["data"]["theme"]["files"]["nodes"][0]
    avant = n["body"]["content"]
    (SAUVEGARDE / "sections__ch-fiche.liquid").write_text(avant, encoding="utf-8")
    apres, compte = appliquer(avant, THEME_REMPLACEMENTS, "theme/sections/ch-fiche.liquid")
    assert apres.count("\n") == avant.count("\n"), "ch-fiche.liquid a perdu des lignes"
    total += compte
    if apres != avant:
        a_pousser.append({"filename": n["filename"], "body": {"type": "TEXT", "value": apres}})

    d = gql("""{ products(first:50){ nodes{ id handle descriptionHtml
                 metafields(first:40){ nodes{ namespace key type value } } } } }""")["data"]["products"]["nodes"]
    (SAUVEGARDE / "produits.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    p = [x for x in d if x["handle"] == PARCOURS][0]

    corps, compte = appliquer(p["descriptionHtml"], PRODUIT_REMPLACEMENTS, f"{PARCOURS}/description")
    total += compte

    maj_metachamps = []
    index = {f"{m['namespace']}.{m['key']}": m for m in p["metafields"]["nodes"]}
    for cle, paires in METACHAMP_REMPLACEMENTS.items():
        m = index.get(cle)
        if m is None:
            print(f"  ATTENTION {PARCOURS} : metachamp {cle} absent")
            continue
        valeur, compte = appliquer(m["value"], paires, f"{PARCOURS}/{cle}")
        total += compte
        if m["type"] == "json":
            json.loads(valeur)
        if valeur != m["value"]:
            ns, key = cle.split(".", 1)
            maj_metachamps.append({"ownerId": p["id"], "namespace": ns, "key": key,
                                   "type": m["type"], "value": valeur})

    print(f"\ntotal : {total} occurrences")
    if not ECRIRE:
        print("dry-run, rien ecrit. Relancer avec --ecrire.")
        return

    if a_pousser:
        r = gql(ECRIRE_THEME, {"id": THEME, "f": a_pousser})
        print("themeFilesUpsert :", r["data"]["themeFilesUpsert"]["userErrors"] or "OK")

    r = gql("""mutation($p:ProductUpdateInput!){
                 productUpdate(product:$p){ product{ handle } userErrors{ field message } } }""",
            {"p": {"id": p["id"], "descriptionHtml": corps}})
    print("productUpdate :", r["data"]["productUpdate"]["userErrors"] or PARCOURS)

    if maj_metachamps:
        r = gql("""mutation($m:[MetafieldsSetInput!]!){
                     metafieldsSet(metafields:$m){ metafields{ key } userErrors{ field message } } }""",
                {"m": maj_metachamps})
        print("metafieldsSet :", r["data"]["metafieldsSet"]["userErrors"]
              or [m["key"] for m in r["data"]["metafieldsSet"]["metafields"]])


main()
