#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Corrige les 16 contradictions de l'audit du 2026-09-15 (Niches/arbre-a-chat/
Audit coherence site (2026-09-15)), decisions de Raji du 15/09 :
  A  les fiches cessent de promettre l'essai par le chat (le legal garde « etat neuf ») ;
  C  « arbres a chat en bois » ne designe plus la gamme entiere (la 184 est en panneau) ;
  B, G, H, 8 a 16 : promesses globales ramenees a ce que chaque fiche tient.
Trois cibles, lues a l'instant et patchees par substitution stricte (nombre
d'occurrences attendu, sinon ARRET) :
  1. le theme EN LIGNE (200017871231, « GMC minimal ») : 7 fichiers ;
  2. les memes sections/snippets locaux de build-theme/ (lenient : ils portent
     encore formules et bump, on aligne juste les phrases) ;
  3. l'Admin : metachamps SEO de 3 pages, corps CGV/CGU/Retours + policies
     jumelles, 2 collections, articles de blog, metachamp fiche.bandes de 11 produits.
Usage : python3 coherence_site.py            (dry-run)
        python3 coherence_site.py --ecrire
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

BOUTIQUE = "vzfbgt-k0.myshopify.com"
THEME_LIVE = "gid://shopify/OnlineStoreTheme/200017871231"
ICI = Path(__file__).parent
SAUVEGARDE = ICI / "backup-coherence-2026-09-15"

REPRISE = ("Trente jours à compter de la réception pour nous le renvoyer, complet et non utilisé. "
           "On organise le retour et on rembourse, le transport est pour nous.")
ADOPTE = ("Neuf fois sur dix, c'est l'emplacement : le guide « Les 7 premiers jours », à lire en ligne, "
          "est là justement pour ça. Si vous changez d'avis avant de le monter, trente jours pour nous le renvoyer, port compris.")
PERCER_AVANT = ", et le guide explique comment repérer avant de percer."
PERCER_APRES = " ; vérifiez la nature de votre mur avant de percer et adaptez les chevilles si votre support l'exige."

# ------------------------------------------------------------------ theme : (avant, apres, occurrences attendues)
THEME = {
    "sections/ch-fiche-produit.liquid": [
        ("Il ne l'adopte pas ? On le reprend, port compris.", "Vous changez d'avis ? On le reprend, port compris.", 2),
        ("Trente jours pour qu'il choisisse l'arbre. S'il préfère le canapé, on organise le retour et on rembourse. Le transport est pour nous.", REPRISE, 1),
        ("Trente jours pour qu'il monte au mur. Sinon on organise le retour et on rembourse. Le transport est pour nous.", REPRISE, 1),
    ],
    "sections/ch-fiche.liquid": [
        ("Il ne l'adopte pas ? On le reprend, port compris.", "Vous changez d'avis ? On le reprend, port compris.", 1),
        ("Trente jours pour qu'il choisisse l'arbre. S'il préfère le canapé, on organise le retour et on rembourse. Le transport est pour nous.", REPRISE, 2),
        ("<strong>Il ne l'adopte pas ?</strong> On organise le retour et on rembourse, le transport est pour nous.",
         "<strong>Vous changez d'avis ?</strong> Trente jours pour nous le renvoyer, complet et non utilisé, le transport est pour nous.", 1),
        ("le poteau vissé dans l'aggloméré prend du jeu", "un poteau qui prend du jeu", 2),
        ("page Livraison</a> et sur cette fiche.", "page Livraison</a>.", 2),
    ],
    "sections/ch-aide.liquid": [
        ("Et s'il ne l'adopte pas ?", "Et si je change d'avis ?", 2),
        ("Vous avez trente jours à compter de la réception pour nous le renvoyer, satisfait ou remboursé, et le retour est pris en charge par Chateliers.",
         "Trente jours à compter de la réception pour nous le renvoyer, complet et non utilisé, et le retour est pris en charge par Chateliers.", 2),
        ("La tenue vient de la base et du poids de l'arbre : les deux sont écrits sur chaque fiche, avec la source de la cote.",
         "La tenue vient de la base et du poids de l'arbre. Quand le fabricant les publie, ils sont sur la fiche avec leur source, sinon la fiche le dit.", 2),
        ("Chaque fiche donne la hauteur et l'empreinte au sol du modèle.",
         "Chaque fiche donne les cotes que le fabricant publie, hauteur et empreinte au sol en tête, et nomme celles qui manquent.", 2),
        ("C'est prévu : le sisal est là pour être griffé. Des poteaux de rechange sont vendus dans la collection",
         "C'est prévu : le sisal est là pour être griffé. Sur Le Massif, le poteau se remplace à l'unité : les pièces sont dans la collection", 2),
        ("Les griffoirs et parcours muraux se fixent au mur avec des chevilles adaptées à votre support ;",
         "Les griffoirs et parcours muraux se vissent au mur avec des chevilles adaptées à votre support, sauf le griffoir souris qui se pend à un crochet ;", 2),
    ],
    "sections/ch-accueil.liquid": [
        ("Nos arbres à chat en bois, et ce qui va avec", "Nos arbres à chat, et ce qui va avec", 2),
        ("la matière et la fixation sont dites en clair sur chaque fiche, les pièces d'usure se remplacent, et chaque dimension est publiée au centimètre.",
         "la matière et la fixation sont dites telles que le fabricant les publie, le sisal du Massif se remplace à l'unité, et chaque cote affichée porte sa source.", 2),
        ("Dimensions vraies, au centimètre", "Cotes publiées avec leur source", 2),
        ("Pièces d'usure remplaçables", "Poteau du Massif remplaçable", 2),
        ("<span>Le sisal se remplace, l'arbre reste</span>", "<span>Sur Le Massif, le sisal se remplace, l'arbre reste</span>", 2),
        ("des vis qui tiennent, des pièces d'usure remplaçables.", "des vis qui tiennent, le sisal du Massif remplaçable.", 2),
    ],
    "sections/ch-histoire.liquid": [
        ("Les cotes en clair sur chaque fiche, avec leur source. Un chiffre sans source ne s'affiche pas.",
         "Chaque cote affichée porte sa source. Un chiffre sans source ne s'affiche pas.", 2),
        ("Le sisal s'use, c'est normal. Le poteau se commande à l'unité,", "Le sisal s'use, c'est normal. Sur Le Massif, le poteau se commande à l'unité,", 2),
    ],
    "sections/ch-guide7.liquid": [
        ("Ces sept jours sont la méthode qu'on envoie avec chaque commande, et elle marche aussi",
         "Ces sept jours sont la méthode que nous conseillons à chaque commande, à lire ici, et elle marche aussi", 2),
    ],
    "snippets/ch-gamme.liquid": [
        ("assign ancre = 'arbres à chat en bois'", "assign ancre = 'arbres à chat'", 1),
    ],
}

# ------------------------------------------------------------------ admin : pages (metachamps SEO)
PAGES_SEO = {
    "notre-histoire": {"title_tag": "Chateliers : deux chats et un canapé en moins, l'histoire",
                       "description_tag": "Pourquoi cette boutique existe : deux chats, des arbres achetés qui ont mal vieilli, et deux choses qui m'ont agacé assez pour ouvrir un site de vente."},
    "retours": {"title_tag": "Retours et rétractation : 30 jours satisfait ou remboursé",
                "description_tag": "Quatorze jours de rétractation légale, étendus à trente jours satisfait ou remboursé : procédure, frais pris en charge par Chateliers, délai de remboursement."},
    "questions-frequentes": {"description_tag": "Livraison, montage, fixation au mur, entretien du sisal et retours sous trente jours : les réponses aux questions qu'on nous pose avant de commander."},
}

# corps de pages et policies jumelles : (regex, remplacement, occurrences attendues)
REMBOURSEMENT_CGV = ("Le remboursement sera effectué dans un délai de quatorze jours (au plus 14 jours) à compter de la notification au Vendeur de la décision de rétractation.",
                     "Le remboursement sera effectué dans les quatorze jours suivant la réception par le Vendeur de l'article retourné, ou de la preuve de son expédition si elle est antérieure.")
REMBOURSEMENT_RETOURS = ("Une fois l'article reçu et inspecté, le remboursement est effectué sur votre moyen de paiement d'origine, dans un délai de quatorze jours au plus.",
                         "Le remboursement est effectué sur votre moyen de paiement d'origine dans les quatorze jours suivant la réception de l'article retourné, ou la preuve de son expédition si elle est antérieure.")
ACCESSOIRES = (re.compile(r"<p>Arbres muraux</p>(?!\s*<p>Accessoires)"), "<p>Arbres muraux</p>\n<p>Accessoires (herbe à chat, jouet)</p>")
SUIVI_CGU = ("au plus tard 3 jours ouvrés après votre commande, le temps de préparation publié sur la page Livraison.",
             "au plus tard 3 jours ouvrés après le début de la préparation (commande passée avant 12 h un jour ouvré, sinon le jour ouvré suivant), le temps de préparation publié sur la page Livraison.")
PAGES_CORPS = {"cgv": [REMBOURSEMENT_CGV, ACCESSOIRES], "retours": [REMBOURSEMENT_RETOURS], "cgu": [SUIVI_CGU]}
POLICIES_CORPS = {"TERMS_OF_SERVICE": [REMBOURSEMENT_CGV, ACCESSOIRES], "REFUND_POLICY": [REMBOURSEMENT_RETOURS]}

# collections
COLLECTIONS = {
    "arbres-a-chat": {"seo": {"title": "Arbre à chat : la collection Chateliers"},
                      "descriptionHtml": [("Chaque fiche publie la hauteur et les cotes relevées sur la fiche technique du fournisseur. Le sisal se remplace à l'unité, l'arbre reste.",
                                           "Chaque fiche publie les cotes que le fournisseur donne, et nomme celles qui manquent. Sur Le Massif, le sisal se remplace à l'unité, l'arbre reste.")]},
    "griffoirs": {"seo": {"description": "Des griffoirs en sisal à poser ou à fixer au mur, là où votre chat griffe déjà. Le sisal prend les griffes, le canapé souffle. Fixation et matière dites sur chaque fiche."}},
}

COLLECTIONS_H1 = {"arbres-a-chat": "Nos arbres à chat, construits comme des meubles"}

# articles : substitutions specifiques puis generique ; appliquees a TOUS les articles (publies ou programmes)
ARTICLES = [
    ("<h2>Nos arbres à chat en bois, quand le premier modèle ne suffit plus</h2>", "<h2>Nos arbres à chat, quand le premier modèle ne suffit plus</h2>"),
    ("Voir nos arbres à chat en bois</a>, de 99 à 249 euros, avec les cotes, le poids et la matière publiés sur chaque fiche. Aucune de nos pages ne cache le poids du produit, parce que c'est la donnée qui décide.",
     "Voir nos arbres à chat</a>, de 99 à 249 euros, avec les cotes que le fabricant publie et leur source sur chaque fiche. Quand le poids manque, la fiche le dit, parce que c'est la donnée qui décide."),
    ("Nos arbres à chat en bois</a> publient leurs cotes, leur poids de colis et leur mode de fixation, ce qui permet exactement la comparaison de cet article. La pièce d'usure, le sisal, se remplace à l'unité.",
     "Nos arbres à chat</a> publient leurs cotes, leur mode de fixation et, quand il est connu, le poids du colis, ce qui permet la comparaison de cet article. Sur Le Massif, la pièce d'usure, le sisal, se remplace à l'unité."),
    ("Voir nos arbres à chat en bois</a>, de 99 à 249 euros, avec structure bois visible et poteaux gainés de sisal naturel.",
     "Voir nos arbres à chat</a>, de 99 à 249 euros, avec la matière écrite sur chaque fiche et des poteaux gainés de sisal naturel."),
    ("hauteur, emprise au sol et poids figurent sur les fiches, et nous écrivons quand une donnée n'a pas encore été constatée sur un exemplaire.",
     "hauteur, emprise au sol et poids figurent sur les fiches quand le fabricant les publie, et nous écrivons quand une donnée manque ou n'a pas encore été constatée sur un exemplaire."),
    ("Voir nos arbres à chat en bois</a>", "Voir nos arbres à chat</a>"),
]

# produits : substitutions dans les chaines du JSON fiche.bandes (tous les produits qui les portent)
BANDES = [
    (re.compile(r"Vous nous écrivez, on organise le retour et on rembourse, port compris, pendant trente jours\. Le guide « Les 7 premiers jours »[^\"]*?pour que ça n'arrive pas\."), ADOPTE),
    ("Sinon la reprise à trente jours s'applique, port compris.", "Sinon, changez-le de place avant de conclure : neuf fois sur dix, c'est l'emplacement."),
    ("Posez-le sur sa zone, et la reprise à trente jours couvre le cas où il n'en veut pas.", "Posez-le sur sa zone, c'est ce qui décide."),
    ("Si après plusieurs essais il n'en veut pas, la reprise à trente jours s'applique, port compris.",
     "Si après plusieurs essais il n'en veut pas, changez de mur avant de conclure : c'est presque toujours l'emplacement."),
    (", et la reprise à trente jours couvre le cas où il refuse.", "."),
    ("est prévu pour les arbres, pas pour ce griffoir.", "est prévu pour Le Massif, pas pour ce griffoir."),
    (PERCER_AVANT, PERCER_APRES),
]

INTERDITS = ["qu'il choisisse l'arbre", "qu'il monte au mur", "Il ne l'adopte pas", "reprise à trente jours", "pendant trente jours",
             "écrits sur chaque fiche", "Chaque fiche donne la hauteur", "chaque dimension est publiée", "dites en clair sur chaque fiche",
             "vissé dans l'aggloméré", "et sur cette fiche", "envoie avec chaque commande", "prévu pour les arbres",
             "trois chats et un canapé", "repérer avant de percer", "ne cache le poids", "poids de colis", "arbres à chat en bois",
             "Dimensions vraies", "Pièces d'usure remplaçables", "sous quatorze jours", "part dans le carton"]

# ------------------------------------------------------------------ mecanique
LIRE_THEME = """query($id: ID!, $f: [String!]) { theme(id: $id) { name role files(filenames: $f, first: 20) {
  nodes { filename body { ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
POUSSER_THEME = """mutation($id: ID!, $files: [OnlineStoreThemeFilesUpsertFileInput!]!) {
  themeFilesUpsert(themeId: $id, files: $files) { upsertedThemeFiles { filename } userErrors { filename code message } } }"""
Q_PAGES = "{ pages(first:50) { nodes { id handle body metafields(first:10) { nodes { namespace key type value } } } } }"
Q_POLICIES = "{ shop { shopPolicies { type body } } }"
Q_COLLECTIONS = "{ collections(first:20) { nodes { id handle descriptionHtml seo { title description } } } }"
Q_ARTICLES = "{ articles(first:50) { nodes { id handle body } } }"
Q_PRODUITS = "{ products(first:60) { nodes { id handle metafields(first:40) { nodes { namespace key type value } } } } }"
M_PAGE = "mutation($id: ID!, $page: PageUpdateInput!) { pageUpdate(id: $id, page: $page) { page { id } userErrors { field message } } }"
M_POLICY = "mutation($p: ShopPolicyInput!) { shopPolicyUpdate(shopPolicy: $p) { shopPolicy { type } userErrors { field message } } }"
M_META = "mutation($m: [MetafieldsSetInput!]!) { metafieldsSet(metafields: $m) { metafields { key } userErrors { field message } } }"
M_COLL = "mutation($input: CollectionInput!) { collectionUpdate(input: $input) { collection { id } userErrors { field message } } }"
M_ART = "mutation($id: ID!, $a: ArticleUpdateInput!) { articleUpdate(id: $id, article: $a) { article { id } userErrors { field message } } }"

ARRETS = []


def remplacer(texte, avant, apres, attendu, ou):
    if isinstance(avant, re.Pattern):
        texte, n = avant.subn(apres, texte)
    else:
        n = texte.count(avant)
        texte = texte.replace(avant, apres)
    deja = n == 0 and apres in texte
    if attendu is not None and n != attendu and not deja:
        ARRETS.append(f"{ou} : {str(avant)[:70]!r} {n} occurrence(s), {attendu} attendue(s)")
    return texte, n


def erreurs(r, cle):
    d = (r.get("data") or {}).get(cle) or {}
    return r.get("errors") or d.get("userErrors")


def interdits(texte):
    return [m for m in INTERDITS if m in texte]


def main():
    ecrire = "--ecrire" in sys.argv
    shop = gql("{ shop { myshopifyDomain } }")["data"]["shop"]["myshopifyDomain"]
    assert shop == BOUTIQUE, shop
    ecritures = []   # (label, callable)

    # 1. theme en ligne
    r = gql(LIRE_THEME, {"id": THEME_LIVE, "f": list(THEME)})["data"]["theme"]
    assert r["role"] == "MAIN" and r["name"].startswith("GMC minimal"), (r["name"], r["role"])
    print(f"theme en ligne : {r['name']}")
    originaux = {n["filename"]: n["body"]["content"] for n in r["files"]["nodes"]}
    nouveaux = {}
    for f, paires in THEME.items():
        t = originaux[f]
        for avant, apres, att in paires:
            t, _ = remplacer(t, avant, apres, att, f"theme {f}")
        nouveaux[f] = t
        print(f"  theme  {f:36} {len(originaux[f]):>6} -> {len(t):>6}   restent : {interdits(t)}")
    files = [{"filename": f, "body": {"type": "TEXT", "value": nouveaux[f]}} for f in THEME if nouveaux[f] != originaux[f]]
    if files:
        ecritures.append(("theme", lambda: gql(POUSSER_THEME, {"id": THEME_LIVE, "files": files}), "themeFilesUpsert"))

    # 2. sections locales (lenient)
    for f, paires in THEME.items():
        p = ICI / f
        if not p.exists():
            continue
        t = p.read_text(encoding="utf-8")
        n_tot = 0
        for avant, apres, _ in paires:
            t, n = remplacer(t, avant, apres, None, f"local {f}")
            n_tot += n
        print(f"  local  {f:36} {n_tot} remplacement(s)")
        if n_tot:
            ecritures.append((f"local {f}", (lambda p=p, t=t: p.write_text(t, encoding="utf-8") or {"data": {}}), None))

    # 3. pages : SEO + corps
    pages = {p["handle"]: p for p in gql(Q_PAGES)["data"]["pages"]["nodes"]}
    for handle, seo in PAGES_SEO.items():
        p = pages[handle]
        metas = {m["key"]: m for m in p["metafields"]["nodes"] if m["namespace"] == "global"}
        entrees = [{"ownerId": p["id"], "namespace": "global", "key": k, "type": metas[k]["type"], "value": v}
                   for k, v in seo.items() if metas[k]["value"] != v]
        print(f"  page   {handle:24} SEO : {[e['key'] for e in entrees]}")
        if entrees:
            ecritures.append((f"seo {handle}", lambda e=entrees: gql(M_META, {"m": e}), "metafieldsSet"))
    for handle, paires in PAGES_CORPS.items():
        t = pages[handle]["body"]
        for avant, apres in paires:
            t, _ = remplacer(t, avant, apres, 1, f"page {handle}")
        print(f"  page   {handle:24} corps : {len(pages[handle]['body'])} -> {len(t)}   restent : {interdits(t)}")
        if t != pages[handle]["body"]:
            ecritures.append((f"page {handle}", lambda h=handle, t=t: gql(M_PAGE, {"id": pages[h]["id"], "page": {"body": t}}), "pageUpdate"))
    policies = {p["type"]: p["body"] for p in gql(Q_POLICIES)["data"]["shop"]["shopPolicies"]}
    for typ, paires in POLICIES_CORPS.items():
        t = policies[typ]
        assert "{{" not in t and "{%" not in t, typ
        for avant, apres in paires:
            t, _ = remplacer(t, avant, apres, 1, f"policy {typ}")
        print(f"  policy {typ:24} corps : {len(policies[typ])} -> {len(t)}")
        if t != policies[typ]:
            ecritures.append((f"policy {typ}", lambda ty=typ, t=t: gql(M_POLICY, {"p": {"type": ty, "body": t}}), "shopPolicyUpdate"))

    # 4. collections
    colls = {c["handle"]: c for c in gql(Q_COLLECTIONS)["data"]["collections"]["nodes"]}
    for handle, champs in COLLECTIONS.items():
        c = colls[handle]
        inp = {"id": c["id"]}
        if "seo" in champs:
            inp["seo"] = champs["seo"]
        if "descriptionHtml" in champs:
            t = c["descriptionHtml"]
            for avant, apres in champs["descriptionHtml"]:
                t, _ = remplacer(t, avant, apres, 1, f"collection {handle}")
            inp["descriptionHtml"] = t
        deja = all((k == "id") or (k == "seo" and all(c["seo"].get(kk) == vv for kk, vv in v.items()))
                   or (k == "descriptionHtml" and v == c["descriptionHtml"]) for k, v in inp.items())
        print(f"  coll   {handle:24} {sorted(k for k in inp if k != 'id')}{'  (déjà fait)' if deja else ''}")
        if not deja:
            ecritures.append((f"collection {handle}", lambda i=inp: gql(M_COLL, {"input": i}), "collectionUpdate"))
    # 4 bis. H1 de collection (metachamp custom.h1, rendu en <h1> par le theme)
    q = gql('{ collections(first:20) { nodes { id handle metafields(first:20) { nodes { namespace key type value } } } } }')
    for cc in q["data"]["collections"]["nodes"]:
        if cc["handle"] not in COLLECTIONS_H1:
            continue
        voulu = COLLECTIONS_H1[cc["handle"]]
        m = next((m for m in cc["metafields"]["nodes"] if m["namespace"] == "custom" and m["key"] == "h1"), None)
        actuel = m["value"] if m else None
        print(f"  coll   {cc['handle']:24} h1 : {actuel!r} -> {voulu!r}{'  (déjà fait)' if actuel == voulu else ''}")
        if actuel != voulu:
            ecritures.append((f"h1 {cc['handle']}", lambda i=cc["id"], v=voulu: gql(M_META, {"m": [
                {"ownerId": i, "namespace": "custom", "key": "h1", "type": "single_line_text_field", "value": v}]}), "metafieldsSet"))

    # 5. articles
    art_orig, bandes_orig = {}, {}
    for a in gql(Q_ARTICLES)["data"]["articles"]["nodes"]:
        t, n_tot = a["body"], 0
        for avant, apres in ARTICLES:
            t, n = remplacer(t, avant, apres, None, f"article {a['handle']}")
            n_tot += n
        if n_tot:
            art_orig[a['handle']] = a['body']
            print(f"  art    {a['handle']:40} {n_tot} remplacement(s)   restent : {interdits(t)}")
            ecritures.append((f"article {a['handle']}", lambda i=a["id"], t=t: gql(M_ART, {"id": i, "a": {"body": t}}), "articleUpdate"))

    # 6. produits : fiche.bandes
    for p in gql(Q_PRODUITS)["data"]["products"]["nodes"]:
        m = next((m for m in p["metafields"]["nodes"] if m["namespace"] == "fiche" and m["key"] == "bandes"), None)
        if not m:
            continue
        t, n_tot = m["value"], 0
        for avant, apres in BANDES:
            # les chaines vivent dans du JSON : on travaille sur la forme encodee des valeurs
            av = avant if isinstance(avant, re.Pattern) else json.dumps(avant, ensure_ascii=False)[1:-1]
            ap = json.dumps(apres, ensure_ascii=False)[1:-1]
            t, n = remplacer(t, av, ap, None, f"produit {p['handle']}")
            n_tot += n
        if n_tot:
            bandes_orig[p['handle']] = m['value']
            json.loads(t)  # doit rester du JSON valide
            print(f"  prod   {p['handle']:44} {n_tot} remplacement(s)   restent : {interdits(t)}")
            ecritures.append((f"produit {p['handle']}", lambda pid=p["id"], ty=m["type"], t=t: gql(
                M_META, {"m": [{"ownerId": pid, "namespace": "fiche", "key": "bandes", "type": ty, "value": t}]}), "metafieldsSet"))

    if ARRETS:
        print("\nARRET, occurrences inattendues :")
        for a in ARRETS:
            print("  ", a)
        return 1
    if not ecrire:
        print(f"\ndry-run : {len(ecritures)} écriture(s) prêtes. Relancer avec --ecrire.")
        return 0

    SAUVEGARDE.mkdir(exist_ok=True)
    for f, t in originaux.items():
        (SAUVEGARDE / f.replace("/", "__")).write_text(t, encoding="utf-8")
    (SAUVEGARDE / "pages.json").write_text(json.dumps(list(pages.values()), ensure_ascii=False, indent=1))
    (SAUVEGARDE / "policies.json").write_text(json.dumps(policies, ensure_ascii=False, indent=1))
    (SAUVEGARDE / "collections.json").write_text(json.dumps(list(colls.values()), ensure_ascii=False, indent=1))
    (SAUVEGARDE / "articles.json").write_text(json.dumps(art_orig, ensure_ascii=False, indent=1))
    (SAUVEGARDE / "bandes.json").write_text(json.dumps(bandes_orig, ensure_ascii=False, indent=1))
    for label, fn, cle in ecritures:
        r = fn()
        err = erreurs(r, cle) if cle else None
        if err:
            print(f"ERREUR {label} : {err}")
            return 1
        print(f"  écrit  {label}")
    print(f"\n{len(ecritures)} écriture(s) faites, originaux dans {SAUVEGARDE.name}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
