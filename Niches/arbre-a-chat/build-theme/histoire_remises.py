#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Notre histoire redit que les remises existent (2026-09-17).

Le 14/09, les quatre remises CH-REMISE-* ont ete coupees pour la revue Merchant
Center, et la page Notre histoire a suivi : « Aucun code, aucune remise cachee ».
Les remises sont rallumees depuis le 17/09 et le bloc formules affiche de nouveau
une economie. La page nierait donc ce que les fiches montrent. On remet le texte
d'avant, mot pour mot (`backup-gmc-2026-09-14/coherence__sections__ch-histoire.
liquid`), qui redevient exact : la remise tombe au panier, sans code, pour tout
le monde.

Usage :
    python3 histoire_remises.py --theme <id>            essai a blanc
    python3 histoire_remises.py --theme <id> --ecrire   applique
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

FICHIER = "sections/ch-histoire.liquid"
LIVE = "200017871231"
REMPL = [
    (">Aucun code, aucune remise cachée</div>",
     ">Les remises sont automatiques</div>", 2),
    (">Le prix affiché est le prix payé, le même pour tout le monde. Aucun code à chercher, aucune condition.</div>",
     ">Aucun code à chercher, aucune condition cachée : la remise s'applique au panier, "
     "la même pour tout le monde, et le prix payé est celui qui s'affiche.</div>", 2),
]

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
    t = gql(LIRE, {"id": gid, "n": [FICHIER]})["data"]["theme"]
    txt = t["files"]["nodes"][0]["body"]["content"]
    print(f"Theme {a.theme} « {t['name']} »")
    neuf, total = txt, 0
    for avant, apres, attendu in REMPL:
        n = neuf.count(avant)
        if n == 0 and neuf.count(apres) >= attendu:
            print(f"  deja pose : {apres[1:50]}...")
            continue
        if n != attendu:
            raise SystemExit(f"ARRET : {n} occurrence(s) de « {avant[1:50]}... », {attendu} attendue(s)")
        neuf = neuf.replace(avant, apres)
        total += n
        print(f"  {n}x  {avant[1:46]}...  ->  {apres[1:46]}...")
    if total == 0:
        print("Rien a ecrire.")
        return
    if not a.ecrire:
        print("Essai a blanc. Relancer avec --ecrire.")
        return
    r = gql(UPSERT, {"id": gid, "f": [{"filename": FICHIER, "body": {"type": "TEXT", "value": neuf}}]})
    err = r["data"]["themeFilesUpsert"]["userErrors"]
    if err:
        raise SystemExit(f"ARRET : {err}")
    relu = gql(LIRE, {"id": gid, "n": [FICHIER]})["data"]["theme"]["files"]["nodes"][0]["body"]["content"]
    ok = all(relu.count(apres) == attendu and relu.count(avant) == 0 for avant, apres, attendu in REMPL)
    print(f"Ecrit. Relecture : {'conforme' if ok else 'ECHEC'}")
    if not ok:
        raise SystemExit(1)


main()
