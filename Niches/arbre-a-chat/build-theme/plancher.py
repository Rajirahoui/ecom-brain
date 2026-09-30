#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le plafond de remise d'un produit, borne par le plancher de marge.

Un cout non releve n'est pas un cout de zero. Sans cout, le produit sort du
perimetre : c'est la seule reponse qui ne fait pas vendre a perte par defaut.

Usage : python3 plancher.py
"""
import sys

sys.path.insert(0, ".")

PLANCHER = 2.0
REMISE_MAX = 20


def plafond(prix, cout, plancher=PLANCHER):
    """Le pourcentage de remise maximum qui garde le produit au-dessus du plancher.

    Rend None quand aucune remise n'est possible : cout absent, cout nul, ou
    produit deja au plancher ou dessous.
    """
    if not cout or float(cout) <= 0:
        return None
    x = float(prix) / float(cout)
    if x <= plancher:
        return None
    pct = int((1 - plancher / x) * 100)
    return min(pct, REMISE_MAX) if pct >= 1 else None


def pire_variante(variantes):
    """Le couple (prix, cout) de la variante la moins bien margee.

    Une remise produit s'applique a TOUTES les variantes : c'est la moins bien
    margee qui commande le plafond. Lire la premiere laisserait passer une
    remise qui casse le plancher sur le lot de 4.

    Une variante sans cout releve est ignoree plutot que comptee a zero, ce qui
    la ferait passer pour infiniment rentable. Si aucune n'a de cout, on rend le
    prix de la premiere et None : le produit sort du perimetre.
    """
    avec_cout = []
    for v in variantes:
        cout = (v.get("inventoryItem") or {}).get("unitCost")
        cout = (cout or {}).get("amount")
        if cout and float(cout) > 0:
            avec_cout.append((float(v["price"]), float(cout)))
    if not avec_cout:
        return (float(variantes[0]["price"]), None) if variantes else (None, None)
    return min(avec_cout, key=lambda pc: pc[0] / pc[1])


def catalogue():
    """Le catalogue ACTIVE avec son cout et son plafond, lu chez Shopify."""
    from shopify import gql

    q = """{products(first:100){nodes{handle status
      variants(first:50){nodes{price inventoryItem{unitCost{amount}}}}}}}"""
    out = {}
    for p in gql(q)["data"]["products"]["nodes"]:
        if p["status"] != "ACTIVE":
            continue
        prix, cout = pire_variante(p["variants"]["nodes"])
        out[p["handle"]] = {
            "prix": prix,
            "cout": cout,
            "plafond": plafond(prix, cout),
        }
    return out


if __name__ == "__main__":
    cat = catalogue()
    sans_cout = [h for h, d in cat.items() if d["cout"] in (None, 0)]
    for h, d in sorted(cat.items(), key=lambda kv: -(kv[1]["plafond"] or 0)):
        pla = f"{d['plafond']} %" if d["plafond"] else "AUCUNE"
        cout = f"{d['cout']:.2f}" if d["cout"] else "?"
        x = f"x{d['prix'] / d['cout']:.2f}" if d["cout"] else "x?"
        print(f"{pla:>7}  prix {d['prix']:>7.2f}  cout {cout:>7}  {x:>6}  {h}")
    if sans_cout:
        print(f"\n{len(sans_cout)} produits sans unitCost, hors de tout perimetre d'offre :")
        for h in sans_cout:
            print(f"  {h}")
