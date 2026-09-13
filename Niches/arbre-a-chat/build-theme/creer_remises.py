#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cree ou met a jour les 4 regles de remise automatique, une par famille.

Les regles (nom, handles declencheurs, handles remisables, quantite
remisable) viennent exclusivement de paliers._regles() : la table du brief
de la tache 3 ne fait que documenter la toute premiere version (5 regles,
quantite 1 partout, mais un declencheur partage) de ce que cette fonction
contenait, elle ne se recopie pas ici. C'est la meme source que celle qui
calcule les prix affiches sur les fiches (tache 1/2), pour que le prix
affiche et le prix encaisse ne puissent pas diverger par une deuxieme
recopie de la table.

Ruling du 13/09 (decision finale, apres deux pistes rejetees) : l'epreuve
de panier reel a montre que 5 regles independantes ne suffisent pas quand
deux d'entre elles partagent le meme declencheur en quantite 1
(`le-massif`, partage par `CH-REMISE-ARBRES` et l'ancienne
`CH-REMISE-MASSIF-POTEAU`). Deux corrections ont ete essayees et
rejetees : fusionner les deux regles avec une quantite remisable de 2 sur
`CH-REMISE-ARBRES` (casse le palier Essentiel, aucune remise des qu'un
seul article remisable est present) ; puis une cinquieme regle
`CH-REMISE-POTEAU-AVEC-GRIFFOIR` declenchee par le griffoir plutot que par
le-massif (abandonnee avant meme l'epreuve de panier, par decision de
principe : le Durable n'a pas besoin de deux remises). Decision retenue :
4 regles, toutes en quantite 1, `CH-REMISE-ARBRES` ne remise que le
griffoir. Ce script supprime explicitement toute regle
`CH-REMISE-MASSIF-POTEAU` ou `CH-REMISE-POTEAU-AVEC-GRIFFOIR` qui
resterait active chez Shopify : une regle orpheline qui traine fausserait
tous les calculs de panier bien plus qu'une regle absente.

Rejouable : une regle du meme nom (CH-REMISE-*) deja presente est mise a
jour (discountAutomaticBxgyUpdate), jamais dupliquee. Relancer ce script
deux fois de suite laisse exactement 4 regles en place, et confirme a
chaque fois l'absence des deux orphelines.

Usage : python3 creer_remises.py
"""
import json
import os
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from paliers import _regles, TAUX  # noqa: E402
from verif_paliers import gql  # noqa: E402
from ecrire_paliers import ids  # noqa: E402

DEBUT = "2026-09-13T00:00:00Z"
ORPHELINES = ["CH-REMISE-MASSIF-POTEAU", "CH-REMISE-POTEAU-AVEC-GRIFFOIR"]

CREATE = """mutation($d:DiscountAutomaticBxgyInput!){
  discountAutomaticBxgyCreate(automaticBxgyDiscount:$d){
    automaticDiscountNode{ id }
    userErrors{ field message } } }"""

UPDATE = """mutation($id:ID!,$d:DiscountAutomaticBxgyInput!){
  discountAutomaticBxgyUpdate(id:$id, automaticBxgyDiscount:$d){
    automaticDiscountNode{ id }
    userErrors{ field message } } }"""

DELETE = """mutation($id:ID!){
  discountAutomaticDelete(id:$id){
    deletedAutomaticDiscountId
    userErrors{ field message } } }"""

EXISTANTES = """{ discountNodes(first:50){ nodes{ id discount{
                 ... on DiscountAutomaticBxgy { title
                   customerBuys{ items{ ... on DiscountProducts {
                     products(first:50){ nodes{ handle } } } } }
                   customerGets{ items{ ... on DiscountProducts {
                     products(first:50){ nodes{ handle } } } } }
                 } } } } }"""


def _post(query, variables):
    req = urllib.request.Request(
        f"https://{os.environ['SHOPIFY_SHOP']}/admin/api/2025-07/graphql.json",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"X-Shopify-Access-Token": os.environ["SHOPIFY_ACCESS_TOKEN"],
                 "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req))


def entree(nom, achete, obtient, quantite, gid, existant=None):
    """Construit l'entree Shopify d'une regle.

    Piege decouvert en reel (13/09) : `productsToAdd` est additif, pas un
    remplacement. Une regle deja en place qui perd un handle entre deux
    versions de `_regles()` (ici : les 4 fibres de poteau retirees de
    CH-REMISE-ARBRES) le garde chez Shopify tant qu'il n'est pas explicite-
    ment passe en `productsToRemove`. `existant` (buys/gets tels que lus
    chez Shopify avant l'appel) sert a calculer ce differentiel ; sans lui
    (creation), il n'y a rien a retirer.
    """
    manquants = [h for h in achete + obtient if h not in gid]
    if manquants:
        raise SystemExit(f"ARRET {nom} : handle(s) absent(s) du catalogue : {manquants}")
    buys_items = {"productsToAdd": [gid[h] for h in achete]}
    gets_items = {"productsToAdd": [gid[h] for h in obtient]}
    if existant:
        a_retirer_buys = existant["buys"] - set(achete)
        a_retirer_gets = existant["gets"] - set(obtient)
        if a_retirer_buys:
            buys_items["productsToRemove"] = [gid[h] for h in a_retirer_buys if h in gid]
        if a_retirer_gets:
            gets_items["productsToRemove"] = [gid[h] for h in a_retirer_gets if h in gid]
    return {
        "title": nom,
        "startsAt": DEBUT,
        "combinesWith": {"productDiscounts": True, "orderDiscounts": True,
                         "shippingDiscounts": True},
        "customerBuys": {
            "items": {"products": buys_items},
            "value": {"quantity": "1"}},
        "customerGets": {
            "items": {"products": gets_items},
            "value": {"discountOnQuantity": {
                "quantity": str(quantite),
                "effect": {"percentage": TAUX}}}},
        "usesPerOrderLimit": "1",
    }


def existantes():
    """nom -> {id, buys (handles), gets (handles)} des remises CH-REMISE-*
    deja en place chez Shopify. Le detail buys/gets sert a `entree()` pour
    calculer ce qu'il faut retirer (voir sa docstring)."""
    out = {}
    for n in gql(EXISTANTES)["data"]["discountNodes"]["nodes"]:
        d = n["discount"]
        if d and d.get("title", "").startswith("CH-REMISE-"):
            buys = {p["handle"] for p in d["customerBuys"]["items"]["products"]["nodes"]}
            gets = {p["handle"] for p in d["customerGets"]["items"]["products"]["nodes"]}
            out[d["title"]] = {"id": n["id"], "buys": buys, "gets": gets}
    return out


def supprimer_orphelines(deja):
    """Retire les regles perimees des revues precedentes si elles trainent.

    Une regle absente de paliers._regles() mais toujours ACTIVE chez
    Shopify fausserait la combinaison sur le palier Durable du Massif
    exactement comme avant la decision finale : elle doit disparaitre, pas
    juste etre ignoree.
    """
    ok = True
    for orpheline in ORPHELINES:
        if orpheline not in deja:
            print("ok    ", orpheline, "deja absente")
            continue
        r = _post(DELETE, {"id": deja[orpheline]["id"]})
        payload = r["data"]["discountAutomaticDelete"]
        if payload["userErrors"]:
            print("ERREUR", orpheline, "suppression:", payload["userErrors"])
            ok = False
        else:
            print("ok    ", orpheline, "supprimee (orpheline)")
    return ok


def main():
    gid = ids()
    deja = existantes()
    echecs = 0
    if not supprimer_orphelines(deja):
        echecs += 1
    for nom, achete, obtient, quantite in _regles():
        data = entree(nom, achete, obtient, quantite, gid, deja.get(nom))
        if nom in deja:
            r = _post(UPDATE, {"id": deja[nom]["id"], "d": data})
            cle, verbe = "discountAutomaticBxgyUpdate", "mise a jour"
        else:
            r = _post(CREATE, {"d": data})
            cle, verbe = "discountAutomaticBxgyCreate", "creee"
        payload = r["data"][cle]
        if payload["userErrors"]:
            print("ERREUR", nom, payload["userErrors"])
            echecs += 1
        else:
            print("ok    ", nom, verbe)
    print(f"\n{echecs} erreur(s)")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
