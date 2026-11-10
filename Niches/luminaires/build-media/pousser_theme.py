#!/usr/bin/env python3
"""Envoie des fichiers de theme du repo vers la boutique.

Le repo est la source : `Niches/luminaires/theme/` tient les sections, blocs et
gabarits ecrits ici. Ce script les televerse tels quels. Sans lui, chaque
modification passait par un copier-coller dans l'editeur, et le repo divergeait
en silence de ce qui tournait vraiment.

Le chemin donne est la cle du fichier sur le theme (`sections/x.liquid`). Le
gabarit `templates/product.json` vit a la racine du dossier theme du repo, sous
`product.json`.

Usage :
    python3 Niches/luminaires/build-media/pousser_theme.py sections/estrora-fiche.liquid ...
    python3 Niches/luminaires/build-media/pousser_theme.py --lister
"""
import argparse
import json
import pathlib
import sys
import urllib.error
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import API, SHOP, TOK  # noqa: E402

THEME_REPO = pathlib.Path(__file__).resolve().parents[1] / "theme"
# `templates/product.json` est range a plat dans le repo : un seul gabarit, pas
# besoin d'un dossier pour lui tout seul.
ALIAS = {"templates/product.json": "product.json"}


def rest(chemin, methode="GET", corps=None):
    req = urllib.request.Request(
        "https://%s/admin/api/%s/%s" % (SHOP, API, chemin),
        data=json.dumps(corps).encode() if corps else None,
        method=methode,
        headers={"X-Shopify-Access-Token": TOK, "Content-Type": "application/json"},
    )
    try:
        return json.load(urllib.request.urlopen(req))
    except urllib.error.HTTPError as e:
        sys.exit("%s %s : %s" % (methode, chemin, e.read().decode()[:600]))


def theme_actif():
    for t in rest("themes.json")["themes"]:
        if t["role"] == "main":
            return t
    sys.exit("Aucun theme principal")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cles", nargs="*", help="cles de fichier, ex. sections/estrora-fiche.liquid")
    ap.add_argument("--lister", action="store_true", help="lister les fichiers du theme")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    t = theme_actif()
    print("Theme %s — %s" % (t["id"], t["name"]))
    if args.lister:
        for a in rest("themes/%s/assets.json" % t["id"])["assets"]:
            print("  %s" % a["key"])
        return
    if not args.cles:
        ap.error("donner au moins une cle de fichier, ou --lister")

    for cle in args.cles:
        source = THEME_REPO / ALIAS.get(cle, cle)
        if not source.exists():
            sys.exit("Absent du repo : %s" % source)
        if args.dry_run:
            print("  %s <- %s (%d octets)" % (cle, source, source.stat().st_size))
            continue
        rep = rest("themes/%s/assets.json" % t["id"], "PUT",
                   {"asset": {"key": cle, "value": source.read_text()}})
        print("  %s pousse a %s" % (cle, rep["asset"]["updated_at"]))


if __name__ == "__main__":
    main()
