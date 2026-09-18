#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le bump du Massif porte enfin `data-ch-bloc="bump"` (2026-09-17).

La fiche generique (`ch-fiche-produit.liquid`) etiquette son bump avec
`data-ch-bloc="bump"` ; la fiche du Massif, ecrite en dur dans
`ch-fiche.liquid`, ne l'a jamais porte. Le harnais exigeait donc un attribut
absent par construction sur la seule fiche ecrite a la main. On aligne la
fiche sur la convention plutot que d'affaiblir le controle.

Usage :
    python3 massif_bump_attr.py --theme <id>            essai a blanc
    python3 massif_bump_attr.py --theme <id> --ecrire   applique
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

FICHIER = "sections/ch-fiche.liquid"
LIVE = "200017871231"
AVANT = '<label style="border: 1px dashed #C9B99F;'
APRES = '<label data-ch-bloc="bump" style="border: 1px dashed #C9B99F;'

LIRE = """query($id:ID!,$n:[String!]){ theme(id:$id){ name
  files(first:5, filenames:$n){ nodes{ filename
    body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
UPSERT = """mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){
  themeFilesUpsert(themeId:$id, files:$f){ upsertedThemeFiles{ filename }
    userErrors{ filename message } } }"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--theme", required=True)
    ap.add_argument("--ecrire", action="store_true")
    a = ap.parse_args()
    if a.theme == LIVE and a.ecrire:
        raise SystemExit("ARRET : passer par une copie, pas par le theme en ligne.")

    gid = f"gid://shopify/OnlineStoreTheme/{a.theme}"
    r = gql(LIRE, {"id": gid, "n": [FICHIER]})
    t = r["data"]["theme"]
    txt = t["files"]["nodes"][0]["body"]["content"]
    deja = txt.count(APRES)
    n = txt.count(AVANT)
    print(f"Theme {a.theme} « {t['name']} » : {n} label(s) a etiqueter, {deja} deja fait(s)")
    if n == 0:
        return
    if n != 2:
        raise SystemExit(f"ARRET : {n} occurrence(s), 2 attendues (desktop et mobile)")
    if not a.ecrire:
        print("Essai a blanc. Relancer avec --ecrire.")
        return
    neuf = txt.replace(AVANT, APRES)
    r = gql(UPSERT, {"id": gid, "f": [{"filename": FICHIER, "body": {"type": "TEXT", "value": neuf}}]})
    err = r["data"]["themeFilesUpsert"]["userErrors"]
    if err:
        raise SystemExit(f"ARRET : {err}")
    r2 = gql(LIRE, {"id": gid, "n": [FICHIER]})
    apres = r2["data"]["theme"]["files"]["nodes"][0]["body"]["content"].count(APRES)
    print(f"Ecrit. Relecture : {apres} label(s) etiquete(s)")
    if apres != 2:
        raise SystemExit(1)


main()
