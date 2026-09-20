#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controle de la grille Caracteristiques, sur les pages reellement servies.

Sept controles, un par facon de se tromper sans le voir :

  1. les six arbres servent un bloc .ch-specs. Aucun, et le cablage est mort.
  2. chaque valeur du fichier de donnees se retrouve MOT POUR MOT dans la page.
     Une valeur reecrite a la main dans le Liquid, ou amputee par une entite
     HTML, sort ici. C'est le controle qui compte le plus : il relie ce qui est
     servi a ce qui a ete decide, et rien d'autre ne fait ce lien.
  3. le nombre de cartes servies egale le nombre d'axes renseignes. Une carte
     de moins passerait inapercue, la grille etant deja de longueur variable.
  4. aucune page ne sert d'aveu d'ignorance (« non communique », « a venir »).
  5. les treize autres fiches servent TOUJOURS leurs accordeons d'origine et
     AUCUN bloc .ch-specs. C'est le controle du repli, celui qui dit qu'on n'a
     rien casse ailleurs. Sans lui, le harnais serait vert sur du vide.
  6. aucune page ne charge de police ni d'icone externe : ni fonts.googleapis,
     ni tabler-icons, ni jsdelivr. C'est la faute du concurrent, qui colle son
     bloc en HTML dans un champ et reimporte Google Fonts en plein corps.
  7. les deux anciens intitules d'accordeon ont disparu des six arbres, sinon
     la fiche porte deux fois la meme donnee.

Sourcer ~/.shopify-ecombrain.env avant.
Usage : python3 verif_specs.py
        python3 verif_specs.py --theme=200339685759
"""
import http.cookiejar
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from specs_grille import charger  # noqa: E402

BOUTIQUE = "https://chateliers.com"
AUTRES = [
    "griffoir-vertical-42-cm-base-stable", "griffoir-mural-sisal-forme-feuille",
    "griffoir-mural-sisal-forme-souris", "planche-murale-sisal-lot-de-2",
    "parcours-mural-3-elements", "parcours-mural-5-elements", "hamac-mural",
    "herbe-a-chat-sechee", "jouet-a-macher-a-lherbe-a-chat",
    "poteau-sisal-de-rechange", "poteau-sisal-de-rechange-vert",
    "poteau-sisal-de-rechange-brun", "poteau-jute-de-rechange",
]
EXTERNES = ("fonts.googleapis", "tabler-icons", "cdn.jsdelivr.net")
AVEUX = ("non communiqué", "non renseigné", "donnée à venir", "non mesuré")
ANCIENS = ("Dimensions annoncées par le fabricant", "Matières &amp; entretien")
RE_CARTE = re.compile(r'class="ch-spec(?: ch-spec--full)?"')
attendu_theme = None
RE_THEME = re.compile(r'Shopify\.theme\s*=\s*\{[^}]*"id":(\d+)')


# Un apercu de theme ne se demande pas par l'URL seule : Shopify lit
# preview_theme_id une fois, pose un cookie de session, puis sert l'apercu a
# qui le represente. Sans bocal a cookies, ce harnais lirait le theme EN LIGNE
# en croyant lire l'apercu, et serait vert ou rouge sur la mauvaise cible.
BOCAL = http.cookiejar.CookieJar()
NAVIGATEUR = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(BOCAL))
NAVIGATEUR.addheaders = [("User-Agent",
                          "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36")]


def theme_en_ligne():
    r = gql("{ themes(first: 1, roles: [MAIN]) { nodes { id name } } }")
    n = r["data"]["themes"]["nodes"][0]
    return n["id"].split("/")[-1], n["name"]


def page(handle, theme=None):
    url = f"{BOUTIQUE}/products/{handle}"
    if theme:
        url += f"?preview_theme_id={theme}"
    with NAVIGATEUR.open(url, timeout=45) as r:
        h = r.read().decode("utf-8", "replace")
    # Le 429 du storefront se lit comme une page vide : 9 Ko, tous les marqueurs
    # a zero, et aucune erreur. Le detecter ici evite un faux echec de masse.
    if len(h) < 50000 or "Verifying your connection" in h:
        raise SystemExit(f"{handle} : page de {len(h)} octets, storefront en throttle, relancer plus tard")
    # Le theme servi est ecrit dans la page. On le lit a CHAQUE fois plutot que
    # de faire confiance au cookie : un harnais qui lit la mauvaise cible est
    # vert sur du vide, et ne proteste jamais.
    m = RE_THEME.search(h)
    servi = m.group(1) if m else None
    if servi != str(attendu_theme):
        raise SystemExit(f"{handle} : theme servi {servi}, attendu {attendu_theme}")
    return h


def lisible(t):
    """Le HTML servi echappe ce que le fichier de donnees ecrit en clair."""
    for a, b in (("&times;", "×"), ("&amp;", "&"), ("&#39;", "'"),
                 ("&rsquo;", "'"), ("&nbsp;", " "), ("&agrave;", "à"),
                 ("&eacute;", "é"), ("&egrave;", "è")):
        t = t.replace(a, b)
    return t


def main():
    global attendu_theme
    theme = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--theme=")), None)
    if theme:
        attendu_theme = theme
        print(f"cible : apercu {theme}\n")
        # premiere visite : elle ne sert qu'a recevoir le cookie d'apercu
        page("le-massif", theme)
    else:
        attendu_theme, nom = theme_en_ligne()
        print(f"cible : theme en ligne {attendu_theme} ({nom})\n")
    grille = charger()
    echecs = []

    for handle, fiche in grille.items():
        h = lisible(page(handle, theme))
        blocs = h.count('class="ch-specs"')
        cartes = len(RE_CARTE.findall(h))
        if blocs == 0:
            echecs.append(f"{handle} : aucun bloc ch-specs")
            continue
        attendu = len(fiche["axes"]) * blocs
        if cartes != attendu:
            echecs.append(f"{handle} : {cartes} cartes servies, {attendu} attendues")
        for cle, champ in fiche["axes"].items():
            if lisible(champ["valeur"]) not in h:
                echecs.append(f"{handle}.{cle} : valeur absente de la page")
        if lisible(fiche["note"]) not in h:
            echecs.append(f"{handle} : ligne de source absente")
        for mot in AVEUX:
            if mot in h.lower():
                echecs.append(f"{handle} : aveu d'ignorance servi ({mot})")
        for e in EXTERNES:
            if e in h:
                echecs.append(f"{handle} : ressource externe {e}")
        for titre in ANCIENS:
            if lisible(titre) in h:
                echecs.append(f"{handle} : ancien accordeon « {titre} » encore servi")
        print(f"  {handle[:46]:48} {blocs} bloc(s), {cartes} cartes")

    for handle in AUTRES:
        h = page(handle, theme)
        if 'class="ch-specs"' in h:
            echecs.append(f"{handle} : bloc ch-specs servi alors que la fiche n'a pas de donnees")
        if "Caractéristiques" in h:
            echecs.append(f"{handle} : accordeon Caracteristiques servi a tort")
        print(f"  {handle[:46]:48} repli OK")

    if echecs:
        print("\nECHECS :")
        for e in echecs:
            print("  -", e)
        raise SystemExit(1)
    print(f"\n{len(grille) + len(AUTRES)} fiches, tout est conforme.")


if __name__ == "__main__":
    main()
