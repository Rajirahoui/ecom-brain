#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verificateur des fiches produit CHATELIERS.

  python3 check_fiches.py --lint    controle statique de sections/ch-fiche-produit.liquid
  python3 check_fiches.py --live    controle du rendu des pages produit ACTIVE
  python3 check_fiches.py           les deux

Sortie 0 si tout passe, 1 au premier echec.
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
SECTION = RACINE / "sections" / "ch-fiche-produit.liquid"
SHOP = "https://vzfbgt-k0.myshopify.com"

# Ordre contractuel des blocs de buybox. Obligatoires en majuscules dans ORDRE,
# optionnels dans PLACE avec leur voisin de gauche et de droite.
#
# Fusion du 2026-09-13 : le bloc « carton » (data-ch-bloc="carton") a disparu
# de sections/ch-fiche-produit.liquid, fusionne dans l'accordeon des paliers
# (data-ch-bloc="formules" le porte desormais, via ch_p.offerts). Retire de
# PLACE en meme temps que sa derniere trace dans la source : le laisser ici
# aurait fait echouer ce lint sur un bloc qui ne peut plus jamais exister.
ORDRE = ["titre", "prix", "benefices", "garantie", "achat", "livraison",
         "rassurances", "accordeons"]
PLACE = {"couleurs": ("garantie", "formules"),
         "formules": ("garantie", "bump"), "bump": ("garantie", "achat")}

GARANTIES = {
    "arbre": "Trente jours pour qu'il choisisse l'arbre",
    "mural": "Trente jours pour qu'il monte au mur",
    "griffoir": "Trente jours pour qu'il l'adopte",
    "piece": "Trente jours pour changer d'avis",
    "accessoire": "Trente jours pour changer d'avis",
}
FAMILLE_PAR_COLLECTION = {
    "arbres-a-chat": "arbre",
    "arbres-muraux": "mural",
    "griffoirs": "griffoir",
    "pieces-de-rechange": "piece",
    "accessoires": "accessoire",
}

echecs = []


def rate(produit, message):
    echecs.append(f"{produit} : {message}")
    print(f"  ECHEC  {produit} : {message}")


def zones(html):
    """Decoupe la page en zone desktop et zone mobile de la fiche."""
    d = html.find('data-ch-fiche="desk"')
    m = html.find('data-ch-fiche="mob"')
    f = html.find('data-ch-fin="fiche"')
    if d < 0 or m < 0 or f < 0:
        return None, None
    return html[d:m], html[m:f]


def blocs(zone):
    return re.findall(r'data-ch-bloc="([a-z-]+)"', zone)


def controle_ordre(produit, etiquette, suite):
    obligatoires = [b for b in suite if b in ORDRE]
    attendu = [b for b in ORDRE if b in obligatoires]
    if obligatoires != attendu:
        rate(produit, f"{etiquette} : ordre {obligatoires} au lieu de {attendu}")
        return
    manquants = [b for b in ORDRE if b not in obligatoires]
    if manquants:
        rate(produit, f"{etiquette} : blocs obligatoires absents {manquants}")
    for opt, (avant, apres) in PLACE.items():
        if opt not in suite:
            continue
        i = suite.index(opt)
        if avant in suite and suite.index(avant) > i:
            rate(produit, f"{etiquette} : {opt} avant {avant}")
        if apres in suite and suite.index(apres) < i:
            rate(produit, f"{etiquette} : {opt} apres {apres}")


def lint():
    print("LINT", SECTION.name)
    if not SECTION.exists():
        rate(SECTION.name, "section absente")
        return
    src = SECTION.read_text(encoding="utf-8")
    ouvrants = len(re.findall(r"<div\b", src))
    fermants = len(re.findall(r"</div>", src))
    if ouvrants != fermants:
        rate(SECTION.name, f"divs desequilibres : {ouvrants} ouvrants, {fermants} fermants")
    for ancre in ('data-ch-fiche="desk"', 'data-ch-fiche="mob"', 'data-ch-fin="fiche"'):
        if ancre not in src:
            rate(SECTION.name, f"ancre absente : {ancre}")
    for bloc in ORDRE + list(PLACE):
        if f'data-ch-bloc="{bloc}"' not in src:
            rate(SECTION.name, f"bloc absent de la source : {bloc}")
    m = re.search(r"\{% schema %\}(.*?)\{% endschema %\}", src, re.S)
    if not m:
        rate(SECTION.name, "schema absent")
    else:
        try:
            json.loads(m.group(1))
        except json.JSONDecodeError as e:
            rate(SECTION.name, f"schema illisible : {e}")
    if "ch-fiche.liquid" != SECTION.name and "58302018" in src:
        rate(SECTION.name, "identifiant de variante en dur, la section doit etre product-driven")
    print(f"  {ouvrants} divs ouvrants, {fermants} fermants")


def produits():
    q = """{ products(first: 50) {
      nodes { handle status
        collections(first: 8) { nodes { handle } }
        variants(first: 30) { nodes { id } }
        benefices: metafield(namespace: "fiche", key: "benefices") { value }
      } } }"""
    return gql(q)["data"]["products"]["nodes"]


def live():
    print("LIVE")
    for p in produits():
        if p["status"] != "ACTIVE":
            continue
        h = p["handle"]
        cols = [c["handle"] for c in p["collections"]["nodes"]]
        famille = next((FAMILLE_PAR_COLLECTION[c] for c in cols if c in FAMILLE_PAR_COLLECTION), "arbre")
        if h == "le-massif":
            continue  # garde sa propre section, hors contrat
        html = urllib.request.urlopen(f"{SHOP}/products/{h}").read().decode("utf-8", "replace")
        zd, zm = zones(html)
        if zd is None:
            rate(h, "ancres de fiche absentes de la page rendue")
            continue
        controle_ordre(h, "desktop", blocs(zd))
        controle_ordre(h, "mobile", blocs(zm))

        attendue = GARANTIES[famille]
        if attendue not in zd:
            rate(h, f"garantie de la famille {famille} absente")
        for f2, phrase in GARANTIES.items():
            if f2 != famille and phrase != attendue and phrase in zd:
                rate(h, f"copy de la famille {f2} presente alors que famille = {famille}")

        variantes = {v["id"].rsplit("/", 1)[-1] for v in p["variants"]["nodes"]}
        for bump in re.findall(r'class="ch-bump"[^>]*data-variant="(\d+)"', zd):
            if bump in variantes:
                rate(h, "le bump propose la variante du produit lui-meme")

        nb = zd.count('data-ch-benef')
        if not 3 <= nb <= 5:
            rate(h, f"{nb} benefices rendus, il en faut 3 a 5")
        print(f"  vu  {h:50} famille={famille} benefices={nb}")


def main():
    args = sys.argv[1:]
    if not args or "--lint" in args:
        lint()
    if not args or "--live" in args:
        live()
    if echecs:
        print(f"\n{len(echecs)} echec(s)")
        return 1
    print("\ntout passe")
    return 0


if __name__ == "__main__":
    sys.exit(main())
