#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cree un theme d'apercu par copie du theme en ligne et attend la fin de la copie.

themeDuplicate est asynchrone : pousser des fichiers pendant la copie les fait
ecraser en silence par la copie qui se termine. On attend donc `processing: false`.

Usage :
    python3 apercu_theme.py "Apercu conseils 2026-09-09"   -> id numerique en derniere ligne
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

DUP = """mutation($id: ID!, $name: String) {
  themeDuplicate(id: $id, name: $name) {
    newTheme { id name role processing }
    userErrors { field message }
  }
}"""
ETAT = "query($id: ID!) { theme(id: $id) { id processing } }"


def main(nom):
    main_id = gql("{ themes(first:1, roles:[MAIN]) { nodes { id name } } }")["data"]["themes"]["nodes"][0]
    print("source :", main_id["name"], main_id["id"])
    r = gql(DUP, {"id": main_id["id"], "name": nom})
    if "errors" in r:
        print("ERREUR GraphQL :", r["errors"])
        print("repli : reutiliser un theme UNPUBLISHED existant (publier_theme.py --liste) "
              "et y pousser TOUS les fichiers du lot plus assets/chatelier.css")
        return 2
    d = r["data"]["themeDuplicate"]
    if d["userErrors"]:
        print("ERREURS :", d["userErrors"])
        return 1
    tid = d["newTheme"]["id"]
    for _ in range(60):
        if not gql(ETAT, {"id": tid})["data"]["theme"]["processing"]:
            break
        time.sleep(3)
    else:
        print("copie toujours en cours apres 180 s, on ne pousse rien dessus")
        return 1
    print("apercu pret :", d["newTheme"]["name"])
    print(tid.split("/")[-1])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "Apercu conseils"))
