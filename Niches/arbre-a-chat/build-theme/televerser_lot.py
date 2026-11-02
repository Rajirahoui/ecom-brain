#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Televerse un lot d'images de sections et range leurs URL dans images_urls.json.

Usage : python3 televerser_lot.py ch-massif-carton.webp ch-massif-salon.webp ...
Idempotent : un fichier deja dans images_urls.json est saute.
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from images_sections import BANDES, MASSIF, VIGNETTES, fichier_de  # noqa: E402
from televerser_images import televerser  # noqa: E402

RACINE = Path(__file__).parent
URLS = RACINE / "images_urls.json"
SECTIONS = RACINE.parent / "assets" / "sections"
# Les images a la une des lots d'articles ne sont pas des images de sections : leur alt
# vit dans cette carte {fichier: alt} plutot que dans les constantes de images_sections.
UNES = RACINE / "articles" / "unes.json"


def alt_de(nom):
    for f, _, a in list(MASSIF.values()) + list(VIGNETTES.values()):
        if f == nom:
            return a
    for (c, i), (_, _, a) in BANDES.items():
        if fichier_de(c, i) == nom:
            return a
    if UNES.exists():
        alt = json.loads(UNES.read_text(encoding="utf-8")).get(nom)
        if alt:
            return alt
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
        url = None
        for essai in range(1, 5):
            try:
                url, _fid = televerser(chemin, alt_de(nom))
                break
            except Exception as e:  # reseau coupe, 5xx, throttle
                if essai == 4:
                    raise
                attente = 4 * essai
                print(f"  essai {essai} echoue sur {nom} ({type(e).__name__}), "
                      f"nouvelle tentative dans {attente} s")
                time.sleep(attente)
        urls[nom] = url
        URLS.write_text(json.dumps(urls, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"  ok      {nom} -> {url}")
    print(f"{len(urls)} entrees dans images_urls.json")


if __name__ == "__main__":
    main(sys.argv[1:])
