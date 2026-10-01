#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose un barre de COMPOSITION sur les lots de poteaux.

Le gate autorise deux barres. Celui-ci est le second : la somme de composants
reellement vendus separement. Le lot de 4 en 30 cm se compare a quatre fois le
poteau de 30 cm a l'unite, vendu sur la meme fiche, au prix affiche. Personne
n'invente rien et il n'y a aucun delai de 30 jours a respecter, parce qu'on
n'annonce pas une baisse de prix : on compare a un panier equivalent.

Ce qui n'y a PAS droit, et qu'on ne tentera pas : le parcours mural et les
ensembles muraux. Ils contiennent un pont suspendu, une maison de cachette, un
lit mural, une plateforme de 84 cm, que la boutique ne vend pas a l'unite. Il
n'existe donc aucune somme vraie a barrer.

Le script ne pose un barre que s'il DEPASSE le prix du lot. Un lot plus cher
que la somme de ses unites n'est pas une affaire, et le signaler est plus utile
que de le masquer.

Usage : python3 composition_poteaux.py            a blanc
        python3 composition_poteaux.py --ecrire
"""
import re
import sys

sys.path.insert(0, ".")

HANDLES = (
    "poteau-sisal-de-rechange",
    "poteau-sisal-de-rechange-vert",
    "poteau-sisal-de-rechange-brun",
    "poteau-jute-de-rechange",
)


def quantite(titre):
    """Le nombre d'unites que contient la variante, lu sur son titre."""
    if titre.startswith("À l'unité"):
        return 1
    m = re.match(r"Lot de (\d+)", titre)
    return int(m.group(1)) if m else None


def longueur(titre):
    """La longueur, qui identifie l'unite comparable."""
    m = re.search(r"(\d+)\s*cm", titre)
    return m.group(1) if m else None


def plan():
    from shopify import gql

    q = """{products(first:60){nodes{id handle status
      variants(first:50){nodes{id title price compareAtPrice}}}}}"""
    lignes = []
    for p in gql(q)["data"]["products"]["nodes"]:
        if p["handle"] not in HANDLES or p["status"] != "ACTIVE":
            continue
        unites = {}
        for v in p["variants"]["nodes"]:
            if quantite(v["title"]) == 1:
                unites[longueur(v["title"])] = float(v["price"])
        for v in p["variants"]["nodes"]:
            q_ = quantite(v["title"])
            lg = longueur(v["title"])
            if not q_ or q_ < 2 or lg not in unites:
                continue
            somme = round(unites[lg] * q_, 2)
            prix = float(v["price"])
            if somme <= prix:
                print(f"  IGNORE {p['handle']} {v['title']} : somme {somme:.2f} <= prix {prix:.2f}")
                continue
            lignes.append(
                {
                    "produit": p["id"], "handle": p["handle"], "variante": v["id"],
                    "titre": v["title"], "prix": prix, "barre": somme,
                    "unite": unites[lg], "q": q_,
                }
            )
    return lignes


def ecrire(lignes):
    from shopify import gql

    M = """mutation($id:ID!,$v:[ProductVariantsBulkInput!]!){
      productVariantsBulkUpdate(productId:$id, variants:$v){userErrors{field message}}}"""
    par_produit = {}
    for l in lignes:
        par_produit.setdefault(l["produit"], []).append(l)
    for pid, lot in par_produit.items():
        r = gql(M, {"id": pid, "v": [
            {"id": l["variante"], "compareAtPrice": f"{l['barre']:.2f}"} for l in lot
        ]})["data"]["productVariantsBulkUpdate"]
        if r["userErrors"]:
            print(f"  ECHEC {lot[0]['handle']} : {r['userErrors']}")
        else:
            print(f"  {lot[0]['handle']} : {len(lot)} variantes barrees")


if __name__ == "__main__":
    lignes = plan()
    if not lignes:
        print("aucun lot a barrer")
        raise SystemExit(0)
    for l in sorted(lignes, key=lambda x: -(x["barre"] - x["prix"])):
        eco = l["barre"] - l["prix"]
        print(f"  {l['prix']:>7.2f} barre {l['barre']:>7.2f}  economie {eco:>6.2f}  "
              f"({l['q']} x {l['unite']:.2f})  {l['handle']} / {l['titre']}")
    print(f"\n{len(lignes)} variantes")
    if "--ecrire" not in sys.argv:
        print("a blanc. Relancer avec --ecrire.")
        raise SystemExit(0)
    ecrire(lignes)
