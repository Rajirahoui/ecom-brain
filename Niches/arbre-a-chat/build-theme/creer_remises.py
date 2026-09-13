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
griffoir.

Revue du 13/09 (Critique) : la premiere version de ce script supprimait
une liste figee `["CH-REMISE-MASSIF-POTEAU", "CH-REMISE-POTEAU-AVEC-GRIFFOIR"]`,
c'est-a-dire les deux erreurs DEJA rencontrees cette session, pas une
regle generale. Une famille future renommee ou retiree de `_regles()`
aurait laisse sa regle active indefiniment, invisible tant qu'un humain
n'aurait pas pense a l'ajouter a la liste. Corrige : toute regle dont le
titre commence par `CH-REMISE-` et qui n'apparait pas dans `_regles()` est
calculee comme orpheline (difference d'ensembles contre l'etat reellement
lu chez Shopify) et supprimee, sans liste a maintenir a la main.

Rejouable : une regle du meme nom (CH-REMISE-*) deja presente est mise a
jour (discountAutomaticBxgyUpdate), jamais dupliquee. Relancer ce script
deux fois de suite laisse exactement les regles de `_regles()` en place,
et confirme a chaque fois l'absence de toute autre regle `CH-REMISE-*`.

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
        # Retire le 13/09 (revue finale, point 3). Epreuve de panier reel :
        # deux formules de la meme famille achetees ensemble (griffoir +
        # feuille x2 + souris, une ligne par formule) ne remisaient qu'UNE
        # fois avec la limite a 1 -- 17,45 EUR au lieu des 39,90 EUR promis
        # par les deux fiches, 22,45 EUR factures en trop. Sans la limite,
        # la regle s'applique une fois par paire declencheur+remisable
        # reellement presente au panier (borne par la quantite de chaque
        # cote, jamais par un plafond artificiel par commande) : le meme
        # panier encaisse alors exactement les 39,90 EUR promis (143,80 EUR
        # au lieu de 166,25 EUR), preuve par panier reel le 13/09 (voir le
        # rapport de la passe de corrections). Panier d'abus eprouve dans la
        # foulee (1 arbre + 4 griffoirs, CH-REMISE-ARBRES) : 455,50 EUR
        # encaisses, UN SEUL griffoir remise (29,50 EUR) sur les quatre --
        # bornee par l'unique arbre declencheur present, pas par la limite
        # retiree. Retirer usesPerOrderLimit ne cree pas de remise en
        # cascade des lors que le declencheur reste rare.
        # `null` explicite (pas juste omis) : discountAutomaticBxgyUpdate
        # applique un champ absent comme "inchange", pas comme "efface".
        "usesPerOrderLimit": None,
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


def orphelines(deja):
    """Regles CH-REMISE-* presentes chez Shopify mais absentes de
    _regles() : une difference d'ensembles contre l'etat reellement lu,
    pas une liste figee des erreurs deja rencontrees (voir la revue du
    13/09 en tete de fichier). Calculee a chaque appel : une famille
    renommee ou retiree de `_regles()` demain se retrouve ici sans qu'il
    faille toucher ce fichier.
    """
    noms_attendus = {nom for nom, *_ in _regles()}
    return [nom for nom in deja if nom not in noms_attendus]


def supprimer_orphelines(deja):
    """Retire toute regle CH-REMISE-* qui trainerait sans etre dans
    _regles(). Une regle orpheline active fausserait la combinaison des
    remises au panier exactement comme avant la decision finale.
    """
    ok = True
    a_supprimer = orphelines(deja)
    if not a_supprimer:
        print("ok    ", "aucune regle orpheline")
        return True
    for orpheline in a_supprimer:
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
