#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Publie les deux ensembles muraux 5 pieces sur le canal Google & YouTube.

Seule ecriture Shopify du plan (spec § 7, prealable 7). Sans --appliquer, le
script dit ce qu'il ferait et n'ecrit rien. Idempotent : une fiche deja
publiee est laissee telle quelle.

Usage :
    python3 publier_canal_google.py              # a blanc
    python3 publier_canal_google.py --appliquer  # ecrit
"""
import sys

from shopify import gql
from verif_flux_google_ads import Q_PUBLICATIONS, publication_google

A_PUBLIER = ("ensemble-mural-chat-5-pieces-noir", "ensemble-mural-chat-5-pieces-bois-clair")

Q = """
query($q: String!, $pub: ID!) { products(first: 5, query: $q) { nodes {
  id handle status publishedOnPublication(publicationId: $pub) } } }"""

M = """
mutation($id: ID!, $pub: ID!) {
  publishablePublish(id: $id, input: [{publicationId: $pub}]) {
    userErrors { field message } } }"""


def main():
    appliquer = "--appliquer" in sys.argv
    pub = publication_google(gql(Q_PUBLICATIONS)["data"]["publications"]["nodes"])
    r = gql(Q, {"q": " OR ".join(f"handle:{h}" for h in A_PUBLIER), "pub": pub})
    noeuds = {n["handle"]: n for n in r["data"]["products"]["nodes"]}
    code = 0
    for h in A_PUBLIER:
        n = noeuds.get(h)
        if n is None or n["status"] != "ACTIVE":
            print(f"REFUS   {h} : introuvable ou pas ACTIVE ({n and n['status']})")
            code = 1
            continue
        if n["publishedOnPublication"]:
            print(f"deja    {h}")
            continue
        if not appliquer:
            print(f"a blanc {h} : serait publiee")
            continue
        rep = gql(M, {"id": n["id"], "pub": pub})
        erreurs = rep.get("errors") or rep["data"]["publishablePublish"]["userErrors"]
        print(f"{'ECHEC  ' if erreurs else 'publiee'} {h} {erreurs or ''}")
        code |= bool(erreurs)
    return code


if __name__ == "__main__":
    sys.exit(main())
