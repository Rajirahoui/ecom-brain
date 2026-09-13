#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pousse des sections vers le theme live, en refusant d'ecraser une modification tierce.

Usage : python3 pousser_sections.py sections/ch-header.liquid [autres...]
"""
import json
import os
import sys
import urllib.request
from pathlib import Path

THEME = "gid://shopify/OnlineStoreTheme/199887847807"
RACINE = Path(__file__).parent
LIMITE_FICHIERS = 20  # plafond de la requete LIRE (parametre first)


def gql(q, v=None):
    req = urllib.request.Request(
        f"https://{os.environ['SHOPIFY_SHOP']}/admin/api/2025-07/graphql.json",
        data=json.dumps({"query": q, "variables": v or {}}).encode(),
        headers={"X-Shopify-Access-Token": os.environ["SHOPIFY_ACCESS_TOKEN"],
                 "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req))


LIRE = '''query($id:ID!,$f:[String!]){ theme(id:$id){ files(filenames:$f,first:20){
  nodes{ filename body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }'''
POUSSER = '''mutation($id:ID!,$files:[OnlineStoreThemeFilesUpsertFileInput!]!){
  themeFilesUpsert(themeId:$id, files:$files){
    upsertedThemeFiles{ filename } userErrors{ filename code message } } }'''


def main(chemins):
    if not chemins:
        print("Usage : python3 pousser_sections.py <chemin> [<chemin>...]")
        return 1
    if len(chemins) > LIMITE_FICHIERS:
        print(f"ARRET : {len(chemins)} fichiers demandes, la requete de lecture "
              f"est plafonnee a {LIMITE_FICHIERS}. Scinder l'appel.")
        return 1

    reponse = gql(LIRE, {"id": THEME, "f": chemins})
    live = {x["filename"]: x["body"]["content"]
            for x in reponse["data"]["theme"]["files"]["nodes"]}

    absents = [ch for ch in chemins if ch not in live]
    if absents:
        print("ARRET : fichier absent du theme live, rien n'est cree ni pousse :", absents)
        return 1

    instantane = RACINE / ".live"
    instantane.mkdir(exist_ok=True)
    bloque = []
    for ch in chemins:
        garde = instantane / ch.replace("/", "__")
        if garde.exists() and garde.read_text(encoding="utf-8") != live[ch]:
            bloque.append(ch)
    if bloque:
        print("ARRET : le live a change depuis la derniere lecture :", bloque)
        print("Relire le live, refaire le patch dessus, puis repousser.")
        return 1

    files = [{"filename": ch, "body": {"type": "TEXT",
              "value": (RACINE / ch).read_text(encoding="utf-8")}} for ch in chemins]
    r = gql(POUSSER, {"id": THEME, "files": files})["data"]["themeFilesUpsert"]
    if r["userErrors"]:
        print("ERREURS :", r["userErrors"])
        return 1
    confirmes = {x["filename"] for x in r["upsertedThemeFiles"]}
    for ch in chemins:
        if ch in confirmes:                 # l'instantane ne suit QUE ce qui est confirme pousse
            (instantane / ch.replace("/", "__")).write_text(
                (RACINE / ch).read_text(encoding="utf-8"), encoding="utf-8")
    non_confirmes = [ch for ch in chemins if ch not in confirmes]
    if non_confirmes:
        print("ATTENTION : accepte sans erreur mais non confirme, instantane inchange pour :", non_confirmes)
        return 1
    print("pousses :", [ch for ch in chemins if ch in confirmes])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
