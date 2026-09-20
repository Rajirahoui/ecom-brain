#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controle le bloc avis sur les pages reellement servies.

Un marqueur present ne prouve rien : le 15/09, deux harnais verts regardaient
du vide, l'un sur un motif d'absence jamais declenche, l'autre sur un nom de
theme. Celui-ci compte les cartes et relit CHAQUE texte affiche contre le
releve, puisque c'est precisement ce qui ne doit pas deriver.

Il lit aussi le code HTTP et la taille de la page avant de conclure : un 429 de
Shopify se lit sinon comme une page vide, tous marqueurs a zero.

Usage : python3 verif_avis.py            les 13 fiches
        python3 verif_avis.py <handle>   une seule
"""
import html
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

RACINE = Path(__file__).parent
AVIS = RACINE / "avis"
BASE = "https://chateliers.com/products/"
UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
      "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")
PLANCHER = 40000   # en dessous, la page servie n'est pas la vraie


def selection_et_releve():
    fichiers = sorted(AVIS.glob("selection-*.json"))
    if not fichiers:
        raise SystemExit("ARRET : aucune selection dans avis/.")
    date = fichiers[-1].stem.split("selection-")[1]
    return (json.loads(fichiers[-1].read_text()),
            json.loads((AVIS / f"releve-{date}.json").read_text()))


def page(handle):
    req = urllib.request.Request(BASE + handle, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""


def controler(handle, cartes, pool, corps):
    """Rend la liste des echecs de cette fiche. Vide si tout tient."""
    echecs = []
    rails = corps.count('class="ch-avis-rail"')
    if rails == 0:
        return [f"{handle} : aucun rail d'avis sur la page"]
    # La fiche du Massif duplique sa page en une branche desktop et une branche
    # mobile, masquees l'une ou l'autre en CSS : les deux rails coexistent.
    vues = corps.count('class="ch-avis-carte"')
    attendu = len(cartes) * rails
    if vues != attendu:
        echecs.append(f"{handle} : {vues} carte(s) pour {attendu} attendue(s) "
                      f"({len(cartes)} avis x {rails} rail(s))")
    avec_photo = sum(1 for c in cartes if c.get("photo_attendue"))
    cadres = corps.count("aspect-ratio: 3 / 4")
    if cadres != avec_photo * rails:
        echecs.append(f"{handle} : {cadres} cadre(s) 3/4 pour "
                      f"{avec_photo * rails} photo(s) attendue(s)")
    for c in cartes:
        texte = pool[c["index"]]["texte"]
        if texte not in corps and html.escape(texte, quote=False) not in corps:
            echecs.append(f"{handle} : texte absent de la page, index {c['index']} "
                          f"({texte[:50]}...)")
    return echecs


def main():
    selection, releve = selection_et_releve()
    demandes = [a for a in sys.argv[1:] if not a.startswith("-")]
    handles = demandes or list(selection)
    echecs, vues = [], 0
    for handle in handles:
        time.sleep(1.5)        # une seule navigation par page : Shopify bride
        code, corps = page(handle)
        if code != 200:
            echecs.append(f"{handle} : HTTP {code}")
            continue
        if len(corps) < PLANCHER:
            echecs.append(f"{handle} : page de {len(corps)} octets, bridee ou vide")
            continue
        pool = releve["produits"][handle]["avis"]
        cartes = selection[handle]
        # quelles cartes doivent porter une photo, d'apres le metachamp pose
        for c in cartes:
            c["photo_attendue"] = True
        if handle == "herbe-a-chat-sechee":
            for c in cartes:
                c["photo_attendue"] = False
        lot = controler(handle, cartes, pool, corps)
        echecs += lot
        vues += 1
        print(f"  {handle[:46]:46} {'OK' if not lot else 'ECHEC'}")
    print()
    if echecs:
        print("\n".join(echecs))
        return 1
    print(f"{vues} fiche(s) conformes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
