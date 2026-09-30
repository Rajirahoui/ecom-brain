#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Retour arriere du lot B : remet remises et prix dans l'etat du snapshot.

Le lot B touche prix, remises et metachamps, communs a TOUS les themes. Un
theme duplique n'isole rien de ca : republier l'ancien theme ne rend pas leurs
prix aux produits. Ce script est le seul filet.

Il ne cree ni ne supprime rien : il restaure les valeurs relevees. Une remise
apparue apres le snapshot n'est pas touchee, elle est signalee.

Usage : python3 retour_offres.py snapshot-offres-2026-09-30.json [--dry-run]
"""
import json
import sys

sys.path.insert(0, ".")


def charger(chemin):
    etat = json.load(open(chemin))
    for cle in ("remises", "produits", "pris_le"):
        if cle not in etat:
            raise SystemExit(f"snapshot incomplet, cle absente : {cle}")
    return etat


def prix_a_remettre(etat):
    """Les variantes dont le prix ou le barre differe du snapshot."""
    from shopify import gql

    actuel = {}
    q = """{products(first:100){nodes{handle variants(first:50){nodes{id price compareAtPrice}}}}}"""
    for p in gql(q)["data"]["products"]["nodes"]:
        for v in p["variants"]["nodes"]:
            actuel[v["id"]] = (v["price"], v["compareAtPrice"])
    a_faire = []
    for p in etat["produits"]:
        for v in p["variants"]["nodes"]:
            avant = (v["price"], v["compareAtPrice"])
            if v["id"] in actuel and actuel[v["id"]] != avant:
                a_faire.append((p["handle"], v["id"], actuel[v["id"]], avant))
    return a_faire


def remises_apparues(etat):
    """Les remises presentes aujourd'hui et absentes du snapshot."""
    from shopify import gql

    avant = {n["id"] for n in etat["remises"]}
    r = gql("{discountNodes(first:50){nodes{id discount{"
            "... on DiscountAutomaticBxgy{title}"
            "... on DiscountAutomaticBasic{title}}}}}")["data"]["discountNodes"]["nodes"]
    return [(n["id"], (n["discount"] or {}).get("title")) for n in r if n["id"] not in avant]


def restaurer(chemin, sec=False):
    from shopify import gql

    etat = charger(chemin)
    print(f"snapshot du {etat['pris_le'][:19]}")

    nouvelles = remises_apparues(etat)
    if nouvelles:
        print(f"{len(nouvelles)} remises apparues depuis le snapshot, a retirer a la main :")
        for gid, titre in nouvelles:
            print(f"   {titre}  {gid}")

    a_faire = prix_a_remettre(etat)
    if not a_faire:
        print("aucun prix a remettre, le catalogue est deja dans l'etat du snapshot")
        return []
    for handle, vid, maintenant, avant in a_faire:
        print(f"  {handle} : {maintenant} -> {avant}")
    if sec:
        print(f"a blanc : {len(a_faire)} variantes seraient remises")
        return a_faire

    M = """mutation($id:ID!,$v:[ProductVariantsBulkInput!]!){
      productVariantsBulkUpdate(productId:$id, variants:$v){userErrors{field message}}}"""
    a_remettre = {vid: avant for _, vid, _, avant in a_faire}
    for p in etat["produits"]:
        lot = [
            {
                "id": v["id"],
                "price": a_remettre[v["id"]][0],
                "compareAtPrice": a_remettre[v["id"]][1],
            }
            for v in p["variants"]["nodes"]
            if v["id"] in a_remettre
        ]
        if not lot:
            continue
        r = gql(M, {"id": p["id"], "v": lot})["data"]["productVariantsBulkUpdate"]
        if r["userErrors"]:
            print(f"  ECHEC sur {p['handle']} : {r['userErrors']}")
        else:
            print(f"  remis {p['handle']} : {len(lot)} variantes")
    return a_faire


if __name__ == "__main__":
    restaurer(sys.argv[1], sec="--dry-run" in sys.argv)
