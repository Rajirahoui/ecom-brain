#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Annule la hausse de reference et tout barre pose avec elle.

Remet chaque variante au prix de retour note dans reference-<date>.json, et
vide tous les compare_at_price du catalogue.

Pourquoi vider les barres aussi : celui des lots de poteaux etait la somme des
prix a l'unite MONTES. Remettre les prix de base sans toucher au barre
laisserait un barre calcule sur des prix qui n'existent plus, c'est-a-dire
exactement le faux barre qu'on refuse de poser.

Le fichier de reference est renomme en .annule a la fin, pour que
hausse_reference.py puisse de nouveau tourner si la decision change.

Usage : python3 annuler_hausse.py            a blanc
        python3 annuler_hausse.py --ecrire
"""
import glob
import json
import os
import sys

sys.path.insert(0, ".")


def fichier_reference():
    f = sorted(glob.glob("reference-*.json"))
    if not f:
        raise SystemExit("ARRET : aucun fichier reference-*.json, rien a annuler.")
    return f[-1]


def etat_actuel():
    from shopify import gql

    q = """{products(first:100){nodes{id handle status
      variants(first:50){nodes{id title price compareAtPrice}}}}}"""
    return gql(q)["data"]["products"]["nodes"]


def plan(ref):
    with open(ref) as f:
        d = json.load(f)
    retour = {l["variante"]: l for l in d["lignes"]}
    prix, barres = [], []
    for p in etat_actuel():
        for v in p["variants"]["nodes"]:
            l = retour.get(v["id"])
            if l and abs(float(v["price"]) - l["prix_retour"]) > 0.001:
                prix.append((p["id"], p["handle"], v["id"], v["title"],
                             float(v["price"]), l["prix_retour"]))
            if v["compareAtPrice"]:
                barres.append((p["id"], p["handle"], v["id"], v["title"],
                               float(v["compareAtPrice"])))
    return d, prix, barres


def ecrire(prix, barres):
    from shopify import gql

    M = """mutation($id:ID!,$v:[ProductVariantsBulkInput!]!){
      productVariantsBulkUpdate(productId:$id, variants:$v){userErrors{field message}}}"""
    lots = {}
    for pid, handle, vid, _, _, retour in prix:
        lots.setdefault((pid, handle), {}).setdefault(vid, {})["price"] = f"{retour:.2f}"
    for pid, handle, vid, _, _ in barres:
        lots.setdefault((pid, handle), {}).setdefault(vid, {})["compareAtPrice"] = None
    for (pid, handle), par_variante in lots.items():
        v = [dict(id=vid, **champs) for vid, champs in par_variante.items()]
        r = gql(M, {"id": pid, "v": v})["data"]["productVariantsBulkUpdate"]
        if r["userErrors"]:
            print(f"  ECHEC {handle} : {r['userErrors']}")
        else:
            print(f"  {handle} : {len(v)} variantes remises")


if __name__ == "__main__":
    ref = fichier_reference()
    d, prix, barres = plan(ref)
    print(f"reference : {ref}, hausse posee le {d['ecrit_le'][:10]}")
    for pid, handle, vid, titre, actuel, retour in sorted(prix, key=lambda x: -x[4])[:12]:
        nom = handle + ("" if titre in ("Default Title", None) else f" / {titre}")
        print(f"  {actuel:>7.2f} -> {retour:>7.2f}   {nom}")
    if len(prix) > 12:
        print(f"  ... et {len(prix) - 12} autres")
    print(f"\n{len(prix)} prix a remettre, {len(barres)} barres a vider")
    if "--ecrire" not in sys.argv:
        print("a blanc. Relancer avec --ecrire.")
        raise SystemExit(0)
    ecrire(prix, barres)
    os.rename(ref, ref + ".annule")
    print(f"{ref} renomme en {ref}.annule, hausse_reference.py peut de nouveau tourner")
