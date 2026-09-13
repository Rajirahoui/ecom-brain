#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recalcule les paliers depuis le catalogue live et refuse tout ecart.

Usage : python3 verif_paliers.py
Sortie : une ligne par check, code 1 si au moins un echoue.
"""
import json
import os
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from paliers import FICHES, TAUX, PLANCHER, calculer  # noqa: E402

SHOP = os.environ["SHOPIFY_SHOP"]
TOK = os.environ["SHOPIFY_ACCESS_TOKEN"]


def gql(q):
    req = urllib.request.Request(
        f"https://{SHOP}/admin/api/2025-07/graphql.json",
        data=json.dumps({"query": q}).encode(),
        headers={"X-Shopify-Access-Token": TOK, "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req))


def catalogue():
    """handle -> {variante: (prix, cout)}. Le titre de variante fait la cle."""
    q = """{ products(first:60){ nodes{ handle status
             variants(first:5){ nodes{ title price
               inventoryItem{ unitCost{ amount } } } } } } }"""
    out = {}
    for p in gql(q)["data"]["products"]["nodes"]:
        vs = {}
        for v in p["variants"]["nodes"]:
            uc = v["inventoryItem"]["unitCost"]
            vs[v["title"]] = (float(v["price"]), float(uc["amount"]) if uc else None)
        out[p["handle"]] = {"variants": vs, "status": p["status"]}
    return out


ECHECS = []


def exiger(condition, message):
    if condition:
        print("  ok   ", message)
    else:
        print("  ECHEC", message)
        ECHECS.append(message)


def main():
    cat = catalogue()
    # Ruling 1 du scan de pre-vol : on controle les 20 fiches ecrites,
    # pas seulement les 16 qui portent un pack.
    from paliers import EXCLUES, SANS_PACK
    toutes = list(FICHES) + list(EXCLUES) + list(SANS_PACK)
    for handle in toutes:
        print(f"\n{handle}")
        exiger(handle in cat, f"{handle} existe au catalogue")
        if handle not in cat:
            continue
        calcules = calculer(handle, cat)
        if handle in EXCLUES or handle in SANS_PACK:
            exiger(len(calcules) == 1,
                   f"  fiche exclue : un seul palier, {len(calcules)} calcule(s)")
        else:
            exiger(len(calcules) == len(FICHES[handle]),
                   f"{len(FICHES[handle])} paliers attendus, {len(calcules)} calcules")
        for p in calcules:
            for c in p["composants"]:
                exiger(c["handle"] in cat, f"  composant {c['handle']} existe")
            if p["cle"] == "seul":
                exiger(p["barre"] is None, "  le palier seul n'a pas de barre")
                continue
            somme = round(sum(c["prix"] for c in p["composants"]), 2)
            exiger(abs(p["barre"] - somme) < 0.005,
                   f"  barre {p['barre']} = somme reelle {somme}")
            # Moins cher DU PALIER entier, base comprise : cf. la note de
            # module dans paliers.py (cas souris/feuille).
            moins_cher = min(c["prix"] for c in p["composants"])
            attendu = round(moins_cher * TAUX, 2)
            exiger(abs(p["economie"] - attendu) < 0.005,
                   f"  economie {p['economie']} = moitie du moins cher {moins_cher}")
            exiger(p["marge"] >= PLANCHER,
                   f"  marge {p['marge']:.2f} >= plancher {PLANCHER}")
    print(f"\n{len(ECHECS)} echec(s)")
    return 1 if ECHECS else 0


if __name__ == "__main__":
    sys.exit(main())
