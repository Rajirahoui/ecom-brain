#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Remplit les variables de gabarit dont la valeur est connue, et seulement elles.

Les pages legales ont ete creees avec des variables `{...}` (voir
`Build : reste manuel` § Variables a remplir). Trois d'entre elles ont une
valeur etablie : l'e-mail de contact, le nom du site, son domaine. Les autres
(entite juridique, delais constates) restent en place tant que la source
reelle manque : un champ invente contamine les mentions legales et les CGV.

Usage :
    python3 remplir_variables.py            # dry-run : compte les remplacements
    python3 remplir_variables.py --ecrire   # ecrit dans Shopify, sauvegarde avant
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

VALEURS = {
    "{EMAIL_CONTACT}": "contact@chateliers.com",
    "{NOM_SITE}": "Chateliers",
    "{URL_SITE}": "chateliers.com",
}
BOUTIQUE = "vzfbgt-k0.myshopify.com"
SAUVEGARDE = Path(__file__).parent / "backup-pages-2026-09-09"

Q_PAGES = "{ pages(first:50) { nodes { id handle body } } }"
Q_POLICIES = "{ shop { shopPolicies { id type body } } }"
M_PAGE = """mutation($id: ID!, $page: PageUpdateInput!) {
  pageUpdate(id: $id, page: $page) { page { handle } userErrors { field message } } }"""
M_POLICY = """mutation($p: ShopPolicyInput!) {
  shopPolicyUpdate(shopPolicy: $p) { shopPolicy { type } userErrors { field message } } }"""


def remplacer(texte):
    n = 0
    for jeton, valeur in VALEURS.items():
        n += texte.count(jeton)
        texte = texte.replace(jeton, valeur)
    return texte, n


def main():
    ecrire = "--ecrire" in sys.argv
    shop = gql("{ shop { myshopifyDomain } }")["data"]["shop"]["myshopifyDomain"]
    assert shop == BOUTIQUE, f"mauvaise boutique : {shop}"
    pages = gql(Q_PAGES)["data"]["pages"]["nodes"]
    policies = gql(Q_POLICIES)["data"]["shop"]["shopPolicies"]
    if ecrire:
        SAUVEGARDE.mkdir(exist_ok=True)
        (SAUVEGARDE / "pages.json").write_text(json.dumps(pages, ensure_ascii=False, indent=1), encoding="utf-8")
        (SAUVEGARDE / "policies.json").write_text(json.dumps(policies, ensure_ascii=False, indent=1), encoding="utf-8")
    total = 0
    for p in pages:
        corps, n = remplacer(p["body"] or "")
        if not n:
            continue
        total += n
        print(f"  page   {p['handle']:<24} {n} remplacement(s)")
        if ecrire:
            r = gql(M_PAGE, {"id": p["id"], "page": {"body": corps}})
            err = r["data"]["pageUpdate"]["userErrors"]
            assert not err, err
    for pol in policies:
        corps, n = remplacer(pol["body"] or "")
        if not n:
            continue
        total += n
        print(f"  policy {pol['type']:<24} {n} remplacement(s)")
        if ecrire:
            r = gql(M_POLICY, {"p": {"type": pol["type"], "body": corps}})
            err = r["data"]["shopPolicyUpdate"]["userErrors"]
            assert not err, err
    print(f"{total} remplacements {'ecrits' if ecrire else 'a ecrire (dry-run)'}")


if __name__ == "__main__":
    main()
