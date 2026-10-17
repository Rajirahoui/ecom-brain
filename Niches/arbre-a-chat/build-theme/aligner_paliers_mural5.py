#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ramene le palier « seul » des deux ensembles muraux au prix reel de la variante.

Constat du 04/10/2026 : `fiche.paliers`, ecrit le 27/09 par fiches_mural5.py
(PRIX = 149.00), n'a pas suivi la hausse du 01/10 a 153,00 EUR. Le bloc
« Votre formule » affichait 149,00 EUR pour une fiche encaissee 153,00 EUR.
ecrire_paliers.py ne couvre pas ces deux fiches (absentes de paliers.py).

Le prix se lit sur la variante, il ne se recopie pas ici : le script reste
juste apres une nouvelle passe de prix. Idempotent. Refuse toute structure
autre qu'un palier « seul » a un composant sans barre : on ne devine pas.

Usage :
    python3 aligner_paliers_mural5.py              # a blanc
    python3 aligner_paliers_mural5.py --appliquer  # ecrit
"""
import argparse
import copy
import json
import sys

# Les deux cactus (fiches_cactus.py) ont le meme palier seul hors de paliers.py :
# ajoutes le 09/10 apres la baisse, ils affichaient 89,90 EUR pour 69,90 encaisses.
HANDLES = ("ensemble-mural-chat-5-pieces-noir", "ensemble-mural-chat-5-pieces-bois-clair",
           "griffoir-cactus-chat-83-cm-base-verte", "griffoir-cactus-chat-83-cm-base-jute",
           # Les cinq fiches du 13/10 (fiches_nouveaux.py), meme palier seul hors de paliers.py.
           "hamac-radiateur-chat-beige", "hamac-fenetre-chat-ventouses", "cabane-chat-bois-toit-sisal",
           "perchoir-mural-chat-incurve", "arbre-a-chat-cactus-143-cm",
           # Les six coloris A1 184 cm (fiches_a1_coloris.py), passes de 199 a 159 EUR le 14/10.
           "arbre-a-chat-184-cm-gris-clair", "arbre-a-chat-184-cm-gris-anthracite",
           "arbre-a-chat-184-cm-vert", "arbre-a-chat-184-cm-rose-et-vert",
           "arbre-a-chat-184-cm-rose-et-bleu", "arbre-a-chat-184-cm-noir-et-rouge")

Q = """
query($q: String!) { products(first: 20, query: $q) { nodes {
  id handle variants(first: 2) { nodes { price } }
  paliers: metafield(namespace: "fiche", key: "paliers") { value } } } }"""

M = """
mutation($m: [MetafieldsSetInput!]!) {
  metafieldsSet(metafields: $m) { userErrors { field message } } }"""


def aligner(paliers, handle, prix):
    """Rend (paliers alignes, change ?). Ne modifie pas l'entree."""
    if len(paliers) != 1:
        raise ValueError(f"{len(paliers)} paliers au lieu de 1")
    p = paliers[0]
    comp = p.get("composants") or []
    if p.get("cle") != "seul" or p.get("barre") is not None or len(comp) != 1 or comp[0].get("handle") != handle:
        raise ValueError("structure inattendue : palier seul, un composant, sans barre attendus")
    if p["prix"] == prix and comp[0]["prix"] == prix:
        return paliers, False
    neuf = copy.deepcopy(paliers)
    neuf[0]["prix"] = prix
    neuf[0]["composants"][0]["prix"] = prix
    return neuf, True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--appliquer", action="store_true", help="ecrit ; sans ce drapeau, rien n'est ecrit")
    appliquer = ap.parse_args().appliquer
    from shopify import gql
    r = gql(Q, {"q": " OR ".join(f"handle:{h}" for h in HANDLES)})
    if r.get("errors"):
        raise SystemExit(f"API : {r['errors']}")
    noeuds = {n["handle"]: n for n in r["data"]["products"]["nodes"]}
    code = 0
    for h in HANDLES:
        n = noeuds.get(h)
        if n is None or len(n["variants"]["nodes"]) != 1 or not n["paliers"]:
            print(f"REFUS   {h} : fiche, variante unique ou metachamp introuvable")
            code = 1
            continue
        prix = float(n["variants"]["nodes"][0]["price"])
        avant = json.loads(n["paliers"]["value"])
        try:
            neuf, change = aligner(avant, h, prix)
        except ValueError as e:
            print(f"REFUS   {h} : {e}")
            code = 1
            continue
        if not change:
            print(f"deja    {h} : palier seul a {prix:.2f}")
            continue
        if not appliquer:
            print(f"a blanc {h} : {avant[0]['prix']:.2f} -> {prix:.2f}")
            continue
        rep = gql(M, {"m": [{"ownerId": n["id"], "namespace": "fiche", "key": "paliers", "type": "json",
                              "value": json.dumps(neuf, ensure_ascii=False)}]})
        erreurs = rep.get("errors") or rep["data"]["metafieldsSet"]["userErrors"]
        print(f"{'ECHEC  ' if erreurs else 'ecrit  '} {h} : {avant[0]['prix']:.2f} -> {prix:.2f} {erreurs or ''}")
        code |= bool(erreurs)
    return code


if __name__ == "__main__":
    sys.exit(main())
