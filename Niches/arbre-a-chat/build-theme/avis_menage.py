#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Supprime les photos d'avis qui ne sont plus referencees.

Le 18/09, les 95 photos d'avis ont ete reprises en qualite superieure : les
originaux du CDN fournisseur (1500 x 2000) au lieu de son plus petit format
(360 x 480) qu'une premiere version AGRANDISSAIT a 520, ce qui n'ajoutait aucun
detail et ne faisait que rendre flou. Les noms de fichier ont change en meme
temps, passant d'un numero d'ordre a une empreinte de l'URL, stable d'un releve
a l'autre.

Les anciens fichiers restent donc dans les fichiers Shopify sans que rien n'y
renvoie. Ce script supprime ceux-la, et EUX SEULS : tout fichier `ch-avis-`
present dans `avis/photos/urls.json` est conserve.

Usage : python3 avis_menage.py            essai a blanc
        python3 avis_menage.py --ecrire   supprime
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

URLS = Path(__file__).parent / "avis" / "photos" / "urls.json"

LISTER = """query($after:String){ files(first:250, after:$after, query:"filename:ch-avis-*"){
  pageInfo{ hasNextPage endCursor }
  nodes{ id fileStatus ... on MediaImage { image { url } } } } }"""
SUPPRIMER = """mutation($ids:[ID!]!){ fileDelete(fileIds:$ids){
  deletedFileIds userErrors{ message } } }"""


def main():
    ecrire = "--ecrire" in sys.argv
    urls = json.loads(URLS.read_text())
    gardees = {u.split("?")[0] for p in urls.values() for u in p.values()}
    print(f"{len(gardees)} photo(s) referencee(s) dans urls.json")

    tous, after = [], None
    while True:
        r = gql(LISTER, {"after": after})
        f = r["data"]["files"]
        for n in f["nodes"]:
            u = ((n.get("image") or {}).get("url") or "").split("?")[0]
            if u:
                tous.append((n["id"], u))
        if not f["pageInfo"]["hasNextPage"]:
            break
        after = f["pageInfo"]["endCursor"]

    orphelins = [(i, u) for i, u in tous if u not in gardees]
    print(f"{len(tous)} fichier(s) ch-avis- chez Shopify, {len(orphelins)} orphelin(s)")
    for _, u in orphelins[:6]:
        print(f"  {u.rsplit('/', 1)[-1]}")
    if len(orphelins) > 6:
        print(f"  ... et {len(orphelins) - 6} autres")
    if not ecrire or not orphelins:
        if not ecrire:
            print("Essai a blanc. Relancer avec --ecrire.")
        return 0

    ids = [i for i, _ in orphelins]
    for i in range(0, len(ids), 50):
        r = gql(SUPPRIMER, {"ids": ids[i:i + 50]})
        err = r["data"]["fileDelete"]["userErrors"]
        if err:
            raise SystemExit(f"ARRET : {err}")
    print(f"{len(ids)} fichier(s) supprime(s)")
    return 0


sys.exit(main())
