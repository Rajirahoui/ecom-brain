#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Les cinq longueurs du poteau de rechange, sur les quatre fibres.

  python3 longueurs_poteau.py --grille           imprime la grille, n'ecrit rien
  python3 longueurs_poteau.py --ecrire ecru      pose les 15 variantes d'une fibre
  python3 longueurs_poteau.py --ecrire toutes    les quatre fibres, dans l'ordre
  python3 longueurs_poteau.py --lire             relit les quatre fiches

Le fournisseur vend la meme piece en 10, 20, 30, 40 et 50 cm, toutes en diametre
6,5. Jusqu'au 27/09 la boutique n'en vendait qu'une, sans jamais dire laquelle :
le trou est releve depuis le 2026-09-12 dans le tableau de sourcing.

Deux options par fiche, dans cet ordre : `Formule` en premier, `Longueur` en
second. L'ordre n'est pas cosmetique : le bloc formules et le palier durable du
Massif apparient la variante sur `option1`, qui doit rester le lot.

Couts d'achat donnes par Raji le 27/09 : 6, 8, 9, 10 et 20 EUR l'unite. Les prix
gardent les ratios de la grille d'avant, lot de 2 a x1,65 de l'unite et lot de 4
a x2,76, et tiennent tous au moins le double du cout.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

FIBRES = ["ecru", "vert", "brun", "jute"]
HANDLES = {
    "ecru": "poteau-sisal-de-rechange",
    "vert": "poteau-sisal-de-rechange-vert",
    "brun": "poteau-sisal-de-rechange-brun",
    "jute": "poteau-jute-de-rechange",
}
SKU_BASE = {
    "ecru": "CHAT-P1-POTEAU",
    "vert": "CHAT-P1-POTEAU-VERT",
    "brun": "CHAT-P1-POTEAU-BRUN",
    "jute": "CHAT-P1-POTEAU-JUTE",
}

LONGUEURS = ["10 cm", "20 cm", "30 cm", "40 cm", "50 cm"]
LOTS = ["À l'unité", "Lot de 2", "Lot de 4"]
QUANTITE = {"À l'unité": 1, "Lot de 2": 2, "Lot de 4": 4}
SUFFIXE_LOT = {"À l'unité": "", "Lot de 2": "-X2", "Lot de 4": "-X4"}

COUT_UNITE = {"10 cm": 6.0, "20 cm": 8.0, "30 cm": 9.0, "40 cm": 10.0, "50 cm": 20.0}
PRIX = {
    "10 cm": {"À l'unité": 19.90, "Lot de 2": 32.90, "Lot de 4": 54.90},
    "20 cm": {"À l'unité": 26.90, "Lot de 2": 44.90, "Lot de 4": 74.90},
    "30 cm": {"À l'unité": 29.90, "Lot de 2": 49.90, "Lot de 4": 82.90},
    "40 cm": {"À l'unité": 32.90, "Lot de 2": 54.90, "Lot de 4": 89.90},
    "50 cm": {"À l'unité": 64.90, "Lot de 2": 106.90, "Lot de 4": 179.90},
}


def grille(fibre):
    """Les quinze lignes d'une fibre, lot par lot puis longueur par longueur."""
    lignes = []
    for lot in LOTS:
        for longueur in LONGUEURS:
            lignes.append({
                "fibre": fibre,
                "lot": lot,
                "longueur": longueur,
                "prix": PRIX[longueur][lot],
                "cout": round(COUT_UNITE[longueur] * QUANTITE[lot], 2),
                "sku": f"{SKU_BASE[fibre]}-{longueur.split()[0]}{SUFFIXE_LOT[lot]}",
            })
    return lignes


Q_LIRE = """query($h: String!){ productByIdentifier(identifier:{handle:$h}){ id handle status
  options{ name values }
  variants(first:30){ nodes{ id title sku price inventoryItem{ id unitCost{ amount } } } } } }"""

M_SET = """mutation($input: ProductSetInput!){
  productSet(synchronous: true, input: $input){
    product{ id handle
      variants(first:30){ nodes{ id title sku price inventoryItem{ id } } } }
    userErrors{ field message } } }"""

M_COUT = """mutation($id: ID!, $input: InventoryItemInput!){
  inventoryItemUpdate(id:$id, input:$input){ userErrors{ field message } } }"""


def ecrire(fibre):
    lignes = grille(fibre)
    p = gql(Q_LIRE, {"h": HANDLES[fibre]})["data"]["productByIdentifier"]
    if not p:
        sys.exit(f"fiche introuvable : {HANDLES[fibre]}")
    entree = {
        "id": p["id"],
        "productOptions": [
            {"name": "Formule", "values": [{"name": v} for v in LOTS]},
            {"name": "Longueur", "values": [{"name": v} for v in LONGUEURS]},
        ],
        "variants": [{
            "optionValues": [{"optionName": "Formule", "name": l["lot"]},
                             {"optionName": "Longueur", "name": l["longueur"]}],
            "price": f"{l['prix']:.2f}",
            "sku": l["sku"],
            "inventoryPolicy": "CONTINUE",
        } for l in lignes],
    }
    d = gql(M_SET, {"input": entree})["data"]["productSet"]
    if d["userErrors"]:
        sys.exit(f"[{fibre}] productSet : {d['userErrors']}")
    noeuds = d["product"]["variants"]["nodes"]
    print(f"  {fibre} : {len(noeuds)} variantes")

    par_sku = {n["sku"]: n for n in noeuds}
    for l in lignes:
        n = par_sku.get(l["sku"])
        if not n:
            sys.exit(f"[{fibre}] variante absente apres ecriture : {l['sku']}")
        r = gql(M_COUT, {"id": n["inventoryItem"]["id"],
                         "input": {"cost": f"{l['cout']:.2f}"}})["data"]["inventoryItemUpdate"]
        if r["userErrors"]:
            sys.exit(f"[{fibre}] cout {l['sku']} : {r['userErrors']}")
    print(f"  {fibre} : {len(lignes)} couts poses")


def lire():
    for fibre in FIBRES:
        p = gql(Q_LIRE, {"h": HANDLES[fibre]})["data"]["productByIdentifier"]
        opts = [(o["name"], len(o["values"])) for o in p["options"]]
        vs = p["variants"]["nodes"]
        sans_cout = [v["sku"] for v in vs if not (v["inventoryItem"]["unitCost"] or {}).get("amount")]
        prix = sorted({v["price"] for v in vs})
        print(f"{fibre:5s} {p['handle']}  {p['status']}  options {opts}  {len(vs)} variantes")
        print(f"      prix : {', '.join(prix)}")
        print(f"      sans cout : {sans_cout or 'aucune'}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--grille" in a:
        for fibre in FIBRES:
            for l in grille(fibre):
                print(f"  {l['sku']:28s} {l['lot']:10s} {l['longueur']:6s} "
                      f"{l['prix']:7.2f} EUR  cout {l['cout']:6.2f}  x{l['prix']/l['cout']:.2f}")
            break
    elif "--ecrire" in a:
        cibles = FIBRES if "toutes" in a else [x for x in a if x in FIBRES]
        if not cibles:
            sys.exit("preciser une fibre (ecru, vert, brun, jute) ou 'toutes'")
        for fibre in cibles:
            ecrire(fibre)
    else:
        lire()
