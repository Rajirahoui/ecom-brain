#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aligne les textes legaux entre eux (audit du 2026-09-15, decisions de Raji) :
  - hebergeur Shopify : une seule adresse, 151 O'Connor Street (siege actuel),
    a la place de 150 rue Elgin dans les CGU ;
  - juridiction : droit francais et tribunaux competents dans les conditions de
    droit commun, comme les CGV art. 17, a la place de « tribunaux de Lille »
    (mentions legales + policy legal-notice) et de « lois en vigueur a Paris » (CGU).
Meme mecanique que remplir_entite.py : lecture par l'Admin API, substitution
ciblee, sauvegarde datee, dry-run sans --ecrire.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

BOUTIQUE = "vzfbgt-k0.myshopify.com"
SAUVEGARDE = Path(__file__).parent / "backup-legal-2026-09-15"

HEBERGEUR = "Shopify Inc., 151 O'Connor Street Ground Floor, Ottawa, Ontario, K2P 2L8, Canada"
DROIT_COMMUN = ("Tout litige en relation avec l’utilisation du site chateliers.com est soumis au droit français. "
                "À défaut de résolution amiable, il est porté devant les tribunaux compétents dans les conditions de droit commun.")

FRAGMENTS = [
    # CGU art. 20 : ancien siege de Shopify
    (r"Le site est hébergé par Shopify : 150 rue Elgin Suite 800 Ottawa, Ontario K2P 1L4 Canada\.",
     f"Le site est hébergé par {HEBERGEUR}."),
    # CGU art. 18 : « lois en vigueur a Paris », residu du gabarit Shopify
    (r"seront régis et interprétés en vertu des lois en vigueur à Paris\.",
     "sont régis par le droit français. Tout litige est porté devant les tribunaux compétents dans les conditions de droit commun."),
    # Mentions legales § 10 (page + policy) : attribution exclusive a Lille
    (r"Tout litige en relation avec l’utilisation du site chateliers\.com est soumis au droit Français\. "
     r"En dehors des cas où la loi ne le permet pas, il est fait attribution exclusive de juridiction aux tribunaux compétents de Lille\.",
     DROIT_COMMUN),
]
INTERDITS = ["Elgin", "tribunaux compétents de Lille", "lois en vigueur à Paris"]

Q_PAGES = "{ pages(first:50) { nodes { id handle body } } }"
Q_POLICIES = "{ shop { shopPolicies { id type body } } }"
M_PAGE = """mutation($id: ID!, $page: PageUpdateInput!) {
  pageUpdate(id: $id, page: $page) { page { handle } userErrors { field message } } }"""
M_POLICY = """mutation($p: ShopPolicyInput!) {
  shopPolicyUpdate(shopPolicy: $p) { shopPolicy { type } userErrors { field message } } }"""


def transformer(texte):
    n = 0
    for motif, rempl in FRAGMENTS:
        texte, k = re.subn(motif, rempl, texte)
        n += k
    return texte, n


def main():
    ecrire = "--ecrire" in sys.argv
    shop = gql("{ shop { myshopifyDomain } }")["data"]["shop"]["myshopifyDomain"]
    assert shop == BOUTIQUE, shop
    pages = gql(Q_PAGES)["data"]["pages"]["nodes"]
    policies = gql(Q_POLICIES)["data"]["shop"]["shopPolicies"]
    if ecrire:
        SAUVEGARDE.mkdir(exist_ok=True)
        (SAUVEGARDE / "pages.json").write_text(json.dumps(pages, ensure_ascii=False, indent=1))
        (SAUVEGARDE / "policies.json").write_text(json.dumps(policies, ensure_ascii=False, indent=1))
    total, restes = 0, []
    for kind, items, key in (("page", pages, "handle"), ("policy", policies, "type")):
        for it in items:
            corps = it["body"] or ""
            if "{{" in corps or "{%" in corps:
                # gabarit Liquid de Shopify (privacy policy) : on ne le reecrit jamais
                continue
            corps, n = transformer(corps)
            for m in INTERDITS:
                if m in corps:
                    restes.append((it[key], m))
            if not n:
                continue
            total += n
            print(f"  {kind:6} {it[key]:<24} {n:>2} remplacement(s)")
            if ecrire:
                if kind == "page":
                    r = gql(M_PAGE, {"id": it["id"], "page": {"body": corps}})
                    err = r["data"]["pageUpdate"]["userErrors"]
                else:
                    r = gql(M_POLICY, {"p": {"type": it["type"], "body": corps}})
                    err = r["data"]["shopPolicyUpdate"]["userErrors"]
                assert not err, err
    print(f"{total} remplacements {'ecrits' if ecrire else 'a ecrire (dry-run)'}")
    if restes:
        print("CHAINES INTERDITES RESTANTES :", restes)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
