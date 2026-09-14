#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controles du theme GMC minimal (spec 2026-09-14 § 6), sur les fiches publiques
puis sur la racine, le panier et la page du guide.
Aperçu : le porte-cookies pose le cookie sur la racine avec ?preview_theme_id=,
puis chaque page est lue avec le meme porte-cookies et doit declarer cet id dans
Shopify.theme (sinon on lit le theme en ligne sans le savoir).
Live : aucun cookie, l'id attendu est celui du theme MAIN lu par l'Admin API.
Sourcer ~/.shopify-ecombrain.env avant (verif_paliers, importe en chaine, lit
SHOPIFY_SHOP dans l'environnement).
Usage :
    python3 verif_gmc_theme.py --theme <id>
    python3 verif_gmc_theme.py --live
"""
import re
import sys
import time
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from verif_gmc_prix import (HANDLES, BASE, ouvreur, charger, theme_rendu,  # noqa: E402
                            prix_catalogue, prix_jsonld, prix_cta, barres_non_cachees)

# Un marqueur est une regex : le header sert un selecteur JS qui contient la
# chaine name="ch-formule" sans rendre aucun champ, on exige donc la balise.
MARQUEURS_FICHE = [
    ("champ ch-formule rendu", re.compile(r'<input[^>]*name="ch-formule"')),
    ('data-ch-bloc="formules"', re.compile(r'data-ch-bloc="formules"')),
    ('data-ch-bloc="bump"', re.compile(r'data-ch-bloc="bump"')),
    ('class="ch-bump"', re.compile(r'class="ch-bump"')),
    ("économi", re.compile("économi")),
]
REQUIS_FICHE = ['class="ch-add-form"', 'name="id"']
PAGES = [("/", "racine (tiroir panier servi dans le header)"),
         ("/cart", "page panier"),
         ("/pages/guide-7-premiers-jours", "page du guide"),
         ("/pages/notre-histoire", "page Notre histoire"),
         ("/pages/livraison", "page Livraison"),
         ("/pages/questions-frequentes", "page FAQ"),
         ("/pages/cgu", "page Conditions de service"),
         ("/pages/cgv", "page CGV"),
         ("/pages/contact", "page Contact"),
         ("/pages/confidentialite", "page Confidentialité"),
         ("/collections/arbres-a-chat", "collection Arbres à chat")]
# Chaines qui ont ete fausses ou contradictoires un jour sur ce site (audits des 14/09) :
# aucune ne doit revenir, sur aucune page servie. Le rapport GMC transmis par Raji
# le 14/09 au soir a montre que le harnais ne les cherchait pas : trou de couverture.
INTERDITS_SITE = [
    "constaté sur une commande réelle", "part dans le carton", "pas dans l'aggloméré",
    "délai réel est écrit", "refusons d'annoncer", "entre à l'atelier",
    "existe en pack", "existent sur la boutique", "composition sur la boutique", "lot des deux",
    "En stock, livraison", "Expédition depuis la France", "Expédié de France", "bois véritable",
    "Les remises sont automatiques", "sur la fiche de chaque produit", "indiqué sur la fiche Produit",
    "72 heures", "GUIDE OFFERT", "7 premiers jours offert", "Où Chateliers gagne",
    ">Submit<", "{{ phone }}", "{{ email }}", "{% if", "adressecontact",
    "INCLUS AVEC CHAQUE ARBRE", "ch-off-guide", "massif-12-carton", "fiche à venir", "en sourcing",
]


def interdits_presents(html):
    """Les chaines interdites presentes dans le texte servi (balises retirees pour le texte,
    HTML brut pour les marqueurs de balise et de Liquid)."""
    texte = re.sub(r"<[^>]+>", " ", html)
    out = []
    for m in INTERDITS_SITE:
        cible = html if m.startswith((">", "{")) else texte
        if m in cible:
            out.append(m)
    return out
# « offert », « offerts », « OFFERT » sont des promesses ; « offerte » est la
# livraison, vraie ; un nom de fichier (04-offert.png, /offert/) n'en est pas une.
OFFERT = re.compile(r"(?i)(?<![-/])offert(?!e)")
ECHECS = []


def offerts_hors_livraison(html):
    """Sauf « outils (facultatifs) offerts » des Conditions de service, ou « offert »
    veut dire « fourni » et ne promet rien au client."""
    out = []
    for m in OFFERT.finditer(html):
        if "outils" in html[max(0, m.start() - 40):m.start()].lower():
            continue
        out.append(html[max(0, m.start() - 20):m.end() + 20].replace("\n", " "))
    return out


def offert_majuscule(html):
    """OFFERT en majuscules, hors OFFERTE (« LIVRAISON OFFERTE » du bandeau)."""
    return re.search(r"OFFERT(?!E)", html) is not None


def defauts_fiche(html):
    d = [f"marqueur present : {nom}" for nom, motif in MARQUEURS_FICHE if motif.search(html)]
    d += [f"requis absent : {m}" for m in REQUIS_FICHE if m not in html]
    d += [f"barre non cache : {t}" for t in barres_non_cachees(html)]
    d += [f"offert : {c}" for c in offerts_hors_livraison(html)]
    d += [f"chaine interdite : {m}" for m in interdits_presents(html)]
    return d


def defauts_page(html):
    return ([f"offert : {c}" for c in offerts_hors_livraison(html)]
            + [f"chaine interdite : {m}" for m in interdits_presents(html)])


def handles_a_controler(connus, flux):
    """(a controler, connus absents du flux donc DRAFT, dans le flux mais inconnus).
    Un handle connu absent du flux est un produit passe en DRAFT : pas une
    fiche publique, rien a controler. Un handle du flux inconnu de paliers.py
    est une fiche publique que personne n'a relue : un echec."""
    connus, flux = set(connus), set(flux)
    return sorted(connus & flux), sorted(connus - flux), sorted(flux - connus)


def exiger(cond, msg):
    print(("  ok    " if cond else "  ECHEC ") + msg)
    if not cond:
        ECHECS.append(msg)
    return cond


def theme_main():
    r = gql("{ themes(first:1, roles:[MAIN]) { nodes { id name } } }")
    n = r["data"]["themes"]["nodes"][0]
    return n["id"].rsplit("/", 1)[-1], n["name"]


def main(argv):
    if "--theme" in argv:
        theme_id, mode = argv[argv.index("--theme") + 1], "apercu"
    elif "--live" in argv:
        theme_id, nom = theme_main()
        mode = "live"
        print(f"theme EN LIGNE : {nom} ({theme_id})")
    else:
        print(__doc__)
        return 2

    ouvre = ouvreur()
    racine_url = f"{BASE}/?preview_theme_id={theme_id}" if mode == "apercu" else f"{BASE}/"
    racine = charger(ouvre, racine_url)
    print(f"controle 8, racine : theme rendu {theme_rendu(racine)}")
    if not exiger(theme_rendu(racine) == theme_id, f"la racine rend le theme {theme_id}"):
        print("ARRET : sans le bon theme, aucun autre controle n'a de sens")
        return 1

    flux = prix_catalogue()
    a_controler, en_draft, inconnus = handles_a_controler(HANDLES, flux)
    print(f"{len(a_controler)} fiches publiques a controler, {len(en_draft)} connues en DRAFT : {en_draft}")
    exiger(not inconnus, f"aucune fiche publique inconnue de paliers.py (inconnues : {inconnus})")

    for handle in a_controler:
        time.sleep(1.2)
        print(f"\n{handle}")
        try:
            html = charger(ouvre, f"{BASE}/products/{handle}")
        except urllib.error.HTTPError as e:
            exiger(False, f"page injoignable : HTTP {e.code}")
            continue
        exiger(theme_rendu(html) == theme_id, "theme rendu conforme")
        defauts = defauts_fiche(html)
        for d in defauts:
            exiger(False, d)
        if not defauts:
            exiger(True, "controles 1 a 4 et 7 : aucun marqueur, requis presents")
        try:
            jl, ctas = prix_jsonld(html), prix_cta(html)
        except AssertionError as e:
            exiger(False, f"lecture des prix : {e}")
            continue
        exiger(jl == flux[handle], f"controle 5, JSON-LD {jl} = flux {flux[handle]}")
        exiger(all(c == flux[handle] for c in ctas), f"controle 6, bouton {ctas} = flux {flux[handle]}")

    for chemin, libelle in PAGES:
        time.sleep(1.2)
        print(f"\n{libelle}")
        try:
            html = charger(ouvre, f"{BASE}{chemin}")
        except urllib.error.HTTPError as e:
            exiger(False, f"page injoignable : HTTP {e.code}")
            continue
        exiger(theme_rendu(html) == theme_id, "theme rendu conforme")
        defauts = defauts_page(html)
        if chemin == "/cart":
            defauts += ["guide dans le panier"] if "guide des 7 premiers jours" in html.lower() else []
        if chemin == "/":
            defauts += ["bandeau du tiroir"] if "7 premiers jours offert" in html else []
        if chemin.endswith("guide-7-premiers-jours"):
            defauts += ["OFFERT en majuscules"] if offert_majuscule(html) else []
        for d in defauts:
            exiger(False, d)
        if not defauts:
            exiger(True, "aucune promesse d'offert")

    print(f"\n{len(ECHECS)} echec(s)")
    for e in ECHECS:
        print("  -", e)
    return 1 if ECHECS else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
