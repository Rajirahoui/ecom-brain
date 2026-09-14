#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Remet les affirmations retirees le 14/09 pour passer Merchant Center.

Ce script est l'inverse exact de gmc_theme.py, gmc_fiches.py, gmc_bois_massif.py
et gmc_residus.py. Il existe parce que Raji a demande le 14/09 de pouvoir remettre
facilement ce qu'on retire. Le registre lisible est dans
`Niches/arbre-a-chat/Registre des retraits GMC (2026-09-14)`.

CE QU'IL NE FAIT PAS, et qui se refait a la main :
  - recreer le marche Francophone, les zones UE et International, la methode Express
    (suppressions de configuration, voir le registre paragraphe 6) ;
  - remettre le bloc de delai non decompose de la page Livraison (paragraphe 5),
    qui est le motif de blocage numero 1 : on remplace les NOMBRES, pas le bloc ;
  - remettre les references fournisseur PAWZ Road, B0CQXKC4FD, AliExpress et
    AMT0279BG : elles ne se remettent jamais, donc elles ne sont pas ici.

Trois lots, choisis a la ligne de commande :
    --origine   remet « expedie de France » et « expedie depuis la France »
    --matiere   remet « bois massif »  (⚠ voir l'avertissement ci-dessous)
    --retour    remet « Retractation 14 jours » au pied de page

    python3 gmc_restaurer.py --origine            # dry-run
    python3 gmc_restaurer.py --origine --ecrire   # applique

⚠ AVERTISSEMENT sur --matiere : la matiere du Massif n'a jamais ete relevee et le
produit de la meme famille est en panneau de particules. Remettre l'allegation sans
un releve fournisseur, c'est retomber sur le motif Misrepresentation et sur le veto
du gate HALAL. Le script le redit avant d'ecrire.

⚠ AVERTISSEMENT sur --origine : sur dix-neuf produits sur vingt la mention etait
fausse. Le SEUL produit pour lequel elle etait sourcee est `parcours-mural-5-elements`
(entrepot France, reference 1005012961240617). L'option --parcours-seul ne remet que
celui-la, ce qui est la seule restauration defendable en l'etat.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
THEME = "gid://shopify/OnlineStoreTheme/199887847807"
SAUVEGARDE = Path(__file__).parent / "backup-restauration"

# --- lot ORIGINE : le theme ne se restaure PAS par chaines -----------------------
# Quatre remplacements differents ont produit la MEME chaine « Prepare a la commande » :
#   « Expedie de France, a la commande »            -> « Prepare a la commande »
#   « Expedie depuis la France, prepare a la commande » -> « Prepare a la commande »
#   « Expedie de France »                          -> « Prepare a la commande »
#   « Prepare a la commande, puis expedie depuis la France. » -> « Prepare a la commande. »
# L'inverse est donc ambigu : aucune regle de texte ne sait laquelle des quatre
# remettre, et un motif general repasse en plus sur les occurrences legitimes que
# le site portait deja. Une premiere version de ce script rendait 40 remplacements
# pour 33 retraits, donc elle corrompait.
#
# La restauration fidele du theme passe par les SAUVEGARDES, qui sont des copies
# exactes d'avant ecriture :
#   build-theme/backup-theme-2026-09-14/   (les 8 fichiers, avant le retrait de l'origine)
#   build-theme/backup-bois-massif-2026-09-14/
#   build-theme/backup-residus-2026-09-14/
# Attention a l'ordre : ch-fiche.liquid a ete touche par trois passes successives.
# Repousser la sauvegarde la plus ancienne ramene aussi « bois massif » et la
# reference AMT0279BG.

# --- lot ORIGINE : le seul produit ou la mention etait vraie --------------------
PARCOURS = "parcours-mural-5-elements"
PARCOURS_DESCRIPTION = [
    ("<h3>Préparé à la commande, monté par vos soins</h3>",
     "<h3>Expédié depuis la France, monté par vos soins</h3>"),
    ("Cet ensemble est préparé à la commande et part en un seul colis.",
     "Cet ensemble est expédié depuis la France."),
]
PARCOURS_METACHAMPS = {
    "fiche.benefices": [("Préparé à la commande, un seul colis", "Expédié de France, un seul colis")],
    "fiche.bandes": [
        ('["Expédition","un seul colis, préparé à la commande"]', '["Origine","expédié depuis la France"]'),
        ('"note":"Cet ensemble est préparé à la commande et part en un seul colis."',
         '"note":"Cet ensemble est expédié depuis la France."'),
    ],
}
PARCOURS_ARTICLE = [
    ("Un seul colis, préparé à la commande, monté par vos soins.",
     "Un seul colis, expédié depuis la France, monté par vos soins."),
]

# --- lot MATIERE ---------------------------------------------------------------
MATIERE_THEME = [("Le Massif, arbre à chat en bois", "Le Massif, arbre à chat en bois massif")]
MATIERE_ARTICLES = [
    ("Voir nos arbres à chat en bois", "Voir nos arbres à chat en bois massif"),
    ("notre modèle le plus lourd", "notre modèle en <strong>bois massif</strong>"),
    ("arbre à chat en bois, dans un salon", "arbre à chat en bois massif, dans un salon"),
]
MATIERE_TITRE_PRODUIT = ("le-massif", "Le Massif · arbre à chat en bois", "Le Massif · arbre à chat en bois massif")
MATIERE_SEO_COLLECTION = ("arbres-a-chat", "Arbre à chat en bois : la collection",
                          "Arbre à chat en bois massif : la collection")

# --- lot RETOUR ----------------------------------------------------------------
RETOUR_THEME = [("Rétractation 30 jours", "Rétractation 14 jours")]

LIRE_THEME = """query($id:ID!,$f:[String!]){ theme(id:$id){ files(first:20, filenames:$f){
        nodes{ filename body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
ECRIRE_THEME = """mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){
        themeFilesUpsert(themeId:$id, files:$f){ userErrors{ filename message } } }"""


def patch_theme(fichiers, paires, etiquette):
    noeuds = gql(LIRE_THEME, {"id": THEME, "f": fichiers})["data"]["theme"]["files"]["nodes"]
    a_pousser, total = [], 0
    for n in noeuds:
        avant = n["body"]["content"]
        (SAUVEGARDE / n["filename"].replace("/", "__")).write_text(avant, encoding="utf-8")
        apres, compte = avant, 0
        for vieux, neuf in paires:
            compte += apres.count(vieux)
            apres = apres.replace(vieux, neuf)
        assert apres.count("\n") == avant.count("\n"), f"{n['filename']} a perdu des lignes"
        if compte:
            print(f"  {compte:>2} dans theme/{n['filename']}")
            total += compte
        if apres != avant:
            a_pousser.append({"filename": n["filename"], "body": {"type": "TEXT", "value": apres}})
    if ECRIRE and a_pousser:
        r = gql(ECRIRE_THEME, {"id": THEME, "f": a_pousser})
        print(f"  themeFilesUpsert {etiquette} :", r["data"]["themeFilesUpsert"]["userErrors"] or "OK")
    return total


def patch_articles(paires):
    total = 0
    arts = gql("{ articles(first:60){ nodes{ id handle body } } }")["data"]["articles"]["nodes"]
    for a in arts:
        apres, compte = a["body"] or "", 0
        for vieux, neuf in paires:
            compte += apres.count(vieux)
            apres = apres.replace(vieux, neuf)
        if not compte:
            continue
        print(f"  {compte:>2} dans article/{a['handle']}")
        total += compte
        if ECRIRE:
            r = gql("""mutation($id:ID!,$a:ArticleUpdateInput!){
                         articleUpdate(id:$id, article:$a){ article{handle} userErrors{field message} } }""",
                    {"id": a["id"], "a": {"body": apres}})
            erreurs = r["data"]["articleUpdate"]["userErrors"]
            if erreurs:
                print("    ERREUR :", erreurs)
    return total


def patch_produit(handle, paires_desc, paires_meta):
    d = gql("""{ products(first:60){ nodes{ id handle descriptionHtml
                 metafields(first:40){ nodes{ namespace key type value } } } } }""")["data"]["products"]["nodes"]
    p = [x for x in d if x["handle"] == handle][0]
    corps, compte = p["descriptionHtml"], 0
    for vieux, neuf in paires_desc:
        compte += corps.count(vieux)
        corps = corps.replace(vieux, neuf)
    print(f"  {compte:>2} dans {handle}/description")
    maj = []
    index = {f"{m['namespace']}.{m['key']}": m for m in p["metafields"]["nodes"]}
    for cle, paires in (paires_meta or {}).items():
        m = index.get(cle)
        if m is None:
            print(f"  ATTENTION metachamp {cle} absent")
            continue
        valeur, n = m["value"], 0
        for vieux, neuf in paires:
            n += valeur.count(vieux)
            valeur = valeur.replace(vieux, neuf)
        if m["type"] == "json":
            json.loads(valeur)
        print(f"  {n:>2} dans {handle}/{cle}")
        compte += n
        if valeur != m["value"]:
            ns, key = cle.split(".", 1)
            maj.append({"ownerId": p["id"], "namespace": ns, "key": key, "type": m["type"], "value": valeur})
    if ECRIRE:
        gql("""mutation($p:ProductUpdateInput!){ productUpdate(product:$p){
                 product{handle} userErrors{field message} } }""",
            {"p": {"id": p["id"], "descriptionHtml": corps}})
        if maj:
            gql("""mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
                     metafields{key} userErrors{field message} } }""", {"m": maj})
        print(f"  ecrit : {handle}")
    return compte


def main():
    SAUVEGARDE.mkdir(exist_ok=True)
    lots = [a for a in sys.argv[1:] if a.startswith("--") and a != "--ecrire"]
    if not lots:
        print(__doc__)
        return
    total = 0

    if "--parcours-seul" in lots:
        print("LOT : origine, uniquement le parcours mural 5 elements (la seule mention sourcee)")
        total += patch_produit(PARCOURS, PARCOURS_DESCRIPTION, PARCOURS_METACHAMPS)
        total += patch_articles(PARCOURS_ARTICLE)
    elif "--origine" in lots:
        print("REFUS : la restauration de l'origine dans le theme n'est pas automatisable.")
        print("        Quatre retraits differents ont produit la meme chaine « Prepare a la")
        print("        commande » : aucune regle de texte ne sait laquelle remettre, et un")
        print("        motif general abime les occurrences legitimes. Voir l'en-tete du")
        print("        fichier pour les sauvegardes a repousser, et leur ordre.")
        print("\n        --parcours-seul remet le SEUL produit ou la mention etait sourcee.")
        return

    if "--matiere" in lots:
        print("\nATTENTION : la matiere du Massif n'a JAMAIS ete relevee, et le produit de")
        print("            la meme famille est en panneau de particules. Remettre cette")
        print("            allegation sans releve fournisseur = Misrepresentation + veto HALAL.\n")
        total += patch_theme(["sections/ch-fiche.liquid"], MATIERE_THEME, "matiere")
        total += patch_articles(MATIERE_ARTICLES)
        handle, _, neuf = MATIERE_TITRE_PRODUIT
        if ECRIRE:
            d = gql("{ products(first:60){ nodes{ id handle } } }")["data"]["products"]["nodes"]
            pid = [x["id"] for x in d if x["handle"] == handle][0]
            gql("""mutation($p:ProductUpdateInput!){ productUpdate(product:$p){
                     product{title} userErrors{field message} } }""", {"p": {"id": pid, "title": neuf}})
        print(f"   1 titre produit {handle} -> « {neuf} »")
        total += 1
        ch, _, neuf_seo = MATIERE_SEO_COLLECTION
        if ECRIRE:
            cols = gql("{ collections(first:30){ nodes{ id handle } } }")["data"]["collections"]["nodes"]
            cid = [x["id"] for x in cols if x["handle"] == ch][0]
            gql("""mutation($i:CollectionInput!){ collectionUpdate(input:$i){
                     collection{handle} userErrors{field message} } }""",
                {"i": {"id": cid, "seo": {"title": neuf_seo}}})
        print(f"   1 titre SEO collection {ch} -> « {neuf_seo} »")
        total += 1

    if "--retour" in lots:
        print("\nLOT : retractation 14 jours au pied de page")
        print("      (tout le reste du site annonce 30 jours : ca recree la contradiction)")
        total += patch_theme(["sections/ch-footer.liquid"], RETOUR_THEME, "retour")

    print(f"\ntotal : {total} occurrences")
    if not ECRIRE:
        print("dry-run, rien ecrit. Relancer avec --ecrire.")
    else:
        print("Relancer `python3 verif_gmc.py` : il DOIT repasser au rouge, c'est normal.")


main()
