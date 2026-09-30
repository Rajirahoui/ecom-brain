#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Duplique le theme MAIN et controle que la copie porte les memes fichiers.

themeDuplicate est asynchrone : pousser pendant la copie fait ecraser les
fichiers pousses. On attend que la copie porte tous les fichiers de la source
avant de rendre la main.

Et un theme recopie perd parfois des fichiers ajoutes apres sa creation, en
silence : on compare les deux LISTES, jamais les compteurs.

Usage : python3 dupliquer_theme.py "Offres 2026-09-30"
"""
import sys
import time

sys.path.insert(0, ".")

PAS = 5
ESSAIS = 60


def fichiers(gid):
    """Tous les noms de fichiers d'un theme. theme.files plafonne a 250, on pagine."""
    from shopify import gql

    noms, curseur = set(), None
    while True:
        r = gql(
            "query($id:ID!,$a:String){theme(id:$id){files(first:250,after:$a)"
            "{pageInfo{hasNextPage endCursor}nodes{filename}}}}",
            {"id": gid, "a": curseur},
        )["data"]["theme"]["files"]
        noms |= {n["filename"] for n in r["nodes"]}
        if not r["pageInfo"]["hasNextPage"]:
            return noms
        curseur = r["pageInfo"]["endCursor"]


def dupliquer(nom):
    from shopify import gql

    src = gql("{themes(first:1,roles:[MAIN]){nodes{id name}}}")["data"]["themes"]["nodes"][0]
    print(f"source : {src['name']} ({src['id'].rsplit('/', 1)[-1]})")
    attendus = fichiers(src["id"])
    print(f"  {len(attendus)} fichiers a copier")

    # Le payload rend newTheme, pas theme : introspecte le 2026-09-30 sur
    # l'API 2025-07 apres un echec de validation.
    rep = gql(
        "mutation($id:ID!,$n:String!){themeDuplicate(id:$id,name:$n)"
        "{newTheme{id}userErrors{field message}}}",
        {"id": src["id"], "n": nom},
    )
    if "errors" in rep:
        raise SystemExit(f"duplication refusee : {rep['errors']}")
    r = rep["data"]["themeDuplicate"]
    if r["userErrors"]:
        raise SystemExit(f"duplication refusee : {r['userErrors']}")
    cible = r["newTheme"]["id"]

    manquants = attendus
    for _ in range(ESSAIS):
        time.sleep(PAS)
        manquants = attendus - fichiers(cible)
        if not manquants:
            num = cible.rsplit("/", 1)[-1]
            print(f"copie complete : {num}")
            return num
        print(f"  copie en cours, {len(manquants)} fichiers manquants")
    raise SystemExit(f"copie incomplete apres {ESSAIS * PAS} s : {sorted(manquants)[:10]}")


if __name__ == "__main__":
    print(dupliquer(sys.argv[1] if len(sys.argv) > 1 else "Offres 2026-09-30"))
