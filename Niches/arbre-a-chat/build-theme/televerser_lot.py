#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Televerse un lot d'images de sections et range leurs URL dans images_urls.json.

Usage : python3 televerser_lot.py ch-massif-carton.webp ch-massif-salon.webp ...
Idempotent : un fichier deja dans images_urls.json est saute.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from images_sections import BANDES, MASSIF, VIGNETTES, fichier_de  # noqa: E402
from televerser_images import televerser  # noqa: E402

RACINE = Path(__file__).parent
URLS = RACINE / "images_urls.json"
SECTIONS = RACINE.parent / "assets" / "sections"


def alt_de(nom):
    for f, _, a in list(MASSIF.values()) + list(VIGNETTES.values()):
        if f == nom:
            return a
    for (c, i), (_, _, a) in BANDES.items():
        if fichier_de(c, i) == nom:
            return a
    raise SystemExit(f"alt inconnu pour {nom}")


def main(noms):
    urls = json.loads(URLS.read_text(encoding="utf-8")) if URLS.exists() else {}
    for nom in noms:
        if nom in urls:
            print(f"  saute   {nom} (deja en ligne)")
            continue
        chemin = SECTIONS / nom
        if not chemin.exists():
            raise SystemExit(f"absent : {chemin}")
        url, _fid = televerser(chemin, alt_de(nom))
        urls[nom] = url
        URLS.write_text(json.dumps(urls, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"  ok      {nom} -> {url}")
    print(f"{len(urls)} entrees dans images_urls.json")


if __name__ == "__main__":
    main(sys.argv[1:])
