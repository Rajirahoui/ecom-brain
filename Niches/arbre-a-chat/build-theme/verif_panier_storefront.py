#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chaque palier pack est-il facture au prix annonce ? (voie API Storefront, 2026-09-25)

Meme question que `verif_panier_formules.py`, autre point d'entree. Celui-la
monte ses paniers par `/cart/add.js`, l'endpoint AJAX du storefront, et c'est
justement celui que Shopify bride : le 2026-09-25 il a rendu 429 sur quatre
tentatives espacees, avec un repli exponentiel jusqu'a 180 s, sans jamais
passer. Un controle qu'on ne peut pas lancer ne protege rien.

L'API Storefront (`/api/<version>/graphql.json`) applique les MEMES remises
automatiques que le panier du site, parce que c'est le meme moteur de prix :
`cartCreate` rend un panier ou chaque ligne porte ses `discountAllocations`.
Verifie a la main le 2026-09-25 sur le palier Essentiel du poteau : total
24,85 EUR, herbe a chat remisee de 4,95 par CH-REMISE-PIECES, soit le prix
affiche au centime.

Ce qu'il prouve, et que `verif_prix_formules.py` ne prouve pas : que Shopify
se comporte comme sa declaration. Le controle statique rejoue les regles
telles qu'elles sont ECRITES ; ici c'est Shopify qui calcule.

Ce qu'il ne prouve pas : le passage en caisse. Aucun moyen de paiement n'est
configure sur la boutique, le montant encaisse reste non mesure.

Le jeton est un jeton Storefront public (`SHOPIFY_STOREFRONT_TOKEN` dans
~/.shopify-ecombrain.env, jamais dans le vault). S'il manque, le script le dit
et sort en 2 plutot que de rendre vert sur rien.

Usage : python3 verif_panier_storefront.py
Sortie : une ligne par palier pack, code 1 si au moins un ecart.
"""
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402  Admin API, pour lire paliers et variantes

VERSION = "2025-07"
CENT = 0.005  # tolerance : un centime d'arrondi, pas davantage


def storefront(query, variables=None):
    """Une requete a l'API Storefront. Rend le JSON, leve sur erreur HTTP."""
    jeton = os.environ.get("SHOPIFY_STOREFRONT_TOKEN")
    if not jeton:
        sys.exit("ARRET : SHOPIFY_STOREFRONT_TOKEN absent de l'environnement. "
                 "Le creer par storefrontAccessTokenCreate, le poser dans "
                 "~/.shopify-ecombrain.env, jamais dans le vault.")
    req = urllib.request.Request(
        f"https://{os.environ['SHOPIFY_SHOP']}/api/{VERSION}/graphql.json",
        data=json.dumps({"query": query, "variables": variables or {}}).encode(),
        headers={"X-Shopify-Storefront-Access-Token": jeton,
                 "Content-Type": "application/json"})
    try:
        r = json.load(urllib.request.urlopen(req))
    except urllib.error.HTTPError as e:
        sys.exit(f"ARRET : API Storefront rend HTTP {e.code}")
    if "errors" in r:
        sys.exit(f"ARRET : {r['errors']}")
    return r


CART = """mutation($lines:[CartLineInput!]!){
  cartCreate(input:{lines:$lines}){
    cart { cost { totalAmount { amount } }
           lines(first:20){ nodes {
             cost { totalAmount { amount } }
             discountAllocations { discountedAmount { amount } }
             merchandise { ... on ProductVariant { title product { handle } } } } } }
    userErrors { field message } } }"""

CATALOGUE = """{ products(first:250){ nodes {
  handle status
  metafield(namespace:"fiche", key:"paliers"){ value }
  variants(first:20){ nodes { id title availableForSale } } } } }"""


def lire():
    """Rend (paliers_par_handle, produits_par_handle)."""
    paliers, produits = {}, {}
    for n in gql(CATALOGUE)["data"]["products"]["nodes"]:
        produits[n["handle"]] = {"status": n["status"], "variants": n["variants"]["nodes"]}
        if n.get("metafield"):
            paliers[n["handle"]] = json.loads(n["metafield"]["value"])
    return paliers, produits


def gid(produits, handle, variante):
    """Le gid de la variante demandee.

    `variante` a None ne veut pas dire « la seule » : sur les quatre fiches
    poteau, le composant principal est ecrit sans variante alors que le produit
    en porte trois. Le bloc formules resout ce cas par
    `product.selected_or_first_available_variant`, donc la PREMIERE DISPONIBLE.
    On rejoue exactement cette regle, sinon le controle facture autre chose que
    ce que la page affiche a l'atterrissage."""
    p = produits.get(handle)
    if not p:
        raise KeyError(f"{handle} absent du catalogue")
    vs = p["variants"]
    if variante is None:
        dispo = next((v for v in vs if v["availableForSale"]), None)
        return (dispo or vs[0])["id"]
    trouve = next((v for v in vs if v["title"] == variante), None)
    if not trouve:
        raise KeyError(f"{handle} n'a pas la variante {variante!r}")
    return trouve["id"]


def main():
    paliers, produits = lire()
    ecarts = 0
    controles = 0
    ignores = 0
    for handle in sorted(paliers):
        for pal in paliers[handle]:
            if not pal.get("barre"):
                continue  # palier seul : aucune remise a verifier
            # Un produit DRAFT n'est pas achetable par l'API Storefront : sa
            # ligne est refusee en silence et le panier ressort au prix des
            # autres. Constate le 2026-09-25 sur la double niche, panier a
            # 59,00 EUR (le griffoir seul) contre 168,50 annonces. On l'ecarte
            # en le NOMMANT, plutot que de laisser un faux ecart dans la liste.
            brouillons = [c["handle"] for c in pal["composants"]
                          if produits.get(c["handle"], {}).get("status") != "ACTIVE"]
            if brouillons:
                ignores += 1
                print(f"  ignore {handle}/{pal['cle']} : composant DRAFT "
                      f"({', '.join(brouillons)}), non achetable")
                continue
            try:
                lignes = [{"merchandiseId": gid(produits, c["handle"], c.get("variante")),
                           "quantity": 1} for c in pal["composants"]]
            except KeyError as e:
                print(f"  ECHEC {handle}/{pal['cle']} : {e}")
                ecarts += 1
                continue
            r = storefront(CART, {"lines": lignes})["data"]["cartCreate"]
            if r["userErrors"]:
                print(f"  ECHEC {handle}/{pal['cle']} : {r['userErrors']}")
                ecarts += 1
                continue
            # Le panier peut REFUSER une ligne sans le moindre userErrors : le
            # total ressort alors juste, mais sur moins d'articles qu'on n'en
            # demandait. Sans ce compte, une ligne perdue se lit comme un prix.
            rendues = len(r["cart"]["lines"]["nodes"])
            if rendues != len(lignes):
                ecarts += 1
                print(f"  ECHEC {handle}/{pal['cle']} : {rendues} ligne(s) au panier "
                      f"sur {len(lignes)} demandee(s), le panier en a refuse une en silence")
                continue
            facture = float(r["cart"]["cost"]["totalAmount"]["amount"])
            annonce = float(pal["prix"])
            remises = [(n["merchandise"]["product"]["handle"],
                        sum(float(d["discountedAmount"]["amount"]) for d in n["discountAllocations"]))
                       for n in r["cart"]["lines"]["nodes"]]
            remises = [f"{h} -{m:.2f}" for h, m in remises if m > 0]
            controles += 1
            if abs(facture - annonce) > CENT:
                ecarts += 1
                print(f"  ECART {handle}/{pal['cle']} : panier {facture:.2f} "
                      f"!= annonce {annonce:.2f}  [{', '.join(remises) or 'aucune remise'}]")
            else:
                print(f"  ok    {handle}/{pal['cle']} : panier {facture:.2f} "
                      f"= annonce {annonce:.2f}  [{', '.join(remises) or 'aucune remise'}]")
    print(f"\n{controles} palier(s) pack controle(s), {ignores} ignore(s), {ecarts} ecart(s)")
    return 1 if ecarts else 0


if __name__ == "__main__":
    sys.exit(main())
