#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ecrit le metachamp fiche.paliers sur les 20 fiches.

Usage : python3 ecrire_paliers.py [--dry-run]

Correction du 13/09 (revue finale) : `"--dry-run" not in sys.argv` detectait
le flag par egalite stricte contre chaque argument. Une faute de frappe
(--dry-ruun, --dryrun...) n'egalait jamais "--dry-run" : le script se
retrouvait alors SANS le flag reconnu, et par defaut ecrivait quand meme
les vingt metachamps en production, sans le moindre avertissement -- l'echec
silencieux le plus couteux qui soit sur un script d'ecriture. argparse
refuse maintenant tout argument qu'il ne reconnait pas (erreur explicite,
code de sortie 2, rien n'est ecrit) plutot que de laisser une faute de
frappe retomber sur le comportement par defaut.
"""
import argparse
import json
import os
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from paliers import FICHES, EXCLUES, SANS_PACK, calculer  # noqa: E402
from verif_paliers import catalogue, gql  # noqa: E402


def _args():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true",
                     help="n'ecrit rien, affiche seulement ce qui serait ecrit")
    return ap.parse_args()


SEC = not _args().dry_run


def ids():
    q = '{ products(first:60){ nodes{ id handle } } }'
    return {p["handle"]: p["id"] for p in gql(q)["data"]["products"]["nodes"]}


def main():
    cat = catalogue()
    gid = ids()
    cibles = list(FICHES) + list(EXCLUES) + list(SANS_PACK)
    ecrits = 0
    for handle in cibles:
        if handle not in gid:
            print("ABSENT", handle)
            continue
        valeur = [{k: v for k, v in p.items() if k != "marge"}
                  for p in calculer(handle, cat)]
        print(f"{handle:46} {len(valeur)} palier(s)")
        if not SEC:
            continue
        m = """mutation($mf:[MetafieldsSetInput!]!){
                 metafieldsSet(metafields:$mf){
                   userErrors{ field message } } }"""
        req = urllib.request.Request(
            f"https://{os.environ['SHOPIFY_SHOP']}/admin/api/2025-07/graphql.json",
            data=json.dumps({"query": m, "variables": {"mf": [{
                "ownerId": gid[handle], "namespace": "fiche", "key": "paliers",
                "type": "json", "value": json.dumps(valeur, ensure_ascii=False)}]}}).encode(),
            headers={"X-Shopify-Access-Token": os.environ["SHOPIFY_ACCESS_TOKEN"],
                     "Content-Type": "application/json"})
        r = json.load(urllib.request.urlopen(req))
        err = r["data"]["metafieldsSet"]["userErrors"]
        if err:
            print("  ERREUR", err)
        else:
            ecrits += 1
    print(f"\n{ecrits} metachamps ecrits")


if __name__ == "__main__":
    main()
