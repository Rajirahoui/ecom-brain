#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Publie un theme de la boutique, ou revient en arriere.

La bascule est reversible : publier l'ancien theme suffit a tout annuler,
les fichiers ne sont pas touches.

Usage :
    python3 publier_theme.py --liste
    python3 publier_theme.py --publier <id numerique>
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

GID = "gid://shopify/OnlineStoreTheme/{}"


def liste():
    r = gql("{ themes(first:20){ nodes{ id name role } } }")
    for n in r["data"]["themes"]["nodes"]:
        print(f'  {n["role"]:12} {n["id"].split("/")[-1]:14} {n["name"]}')


def publier(num):
    m = """mutation($id: ID!) {
      themePublish(id: $id) {
        theme { id name role }
        userErrors { field message }
      }
    }"""
    r = gql(m, {"id": GID.format(num)})
    d = r["data"]["themePublish"]
    if d["userErrors"]:
        print("ERREURS :", d["userErrors"])
        return 1
    print("publie :", d["theme"])
    return 0


if __name__ == "__main__":
    if "--liste" in sys.argv:
        liste()
    elif "--publier" in sys.argv:
        num = sys.argv[sys.argv.index("--publier") + 1]
        code = publier(num)
        print("\netat apres bascule :")
        liste()
        sys.exit(code)
    else:
        print(__doc__)
