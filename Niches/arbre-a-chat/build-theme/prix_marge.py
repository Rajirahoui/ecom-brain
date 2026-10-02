#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ramene chaque produit ACTIVE au multiplicateur cible, en remontant son prix.

Pourquoi. Une remise fixe D sur un panier V ne garde le plancher de x2 que si
D/V <= 1 - 2/x, ou x est le multiplicateur du produit le plus mince. Avec le
catalogue du 30/09, le plus mince est a x2,04 : une remise de 10 € sur 120 €
fait tomber le panier a x1,92. A x2,25 partout, une remise de 10 % du panier
passe, donc « 20 € des 200 € » tient.

Ce script ne baisse JAMAIS un prix et ne touche pas un produit deja au-dessus
de la cible. Il refuse d'ecrire sans snapshot : le lot B est commun a tous les
themes, republier l'ancien theme ne rend pas leurs prix aux produits.

Usage : python3 prix_marge.py --dry-run
        python3 prix_marge.py --ecrire
"""
import glob
import math
import sys

sys.path.insert(0, ".")

CIBLE = 2.25

# Prix decides explicitement par Raji, au-dessus de ce que la cible exige. Le
# calcul ne les fait pas baisser : on garde toujours le plus haut des deux.
PRIX_DECIDES = {
    "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac": 199.00,
}


def arrondi_commercial(valeur):
    """Le prix commercial immediatement au-dessus.

    Sous cent euros on finit en x,90, au-dessus on prend l'euro entier. Jamais
    en dessous de la valeur demandee : arrondir vers le bas repasserait sous la
    cible, ce que toute la passe cherche a eviter.
    """
    if valeur >= 100:
        return float(math.ceil(valeur))
    entier = math.floor(valeur)
    candidat = entier + 0.90
    if candidat < valeur:
        candidat = entier + 1.90
    return round(candidat, 2)


def nouveau_prix(prix, cout, cible=CIBLE):
    """Le prix a poser, ou None si le produit n'a pas besoin de bouger."""
    if not cout or float(cout) <= 0:
        return None
    if float(prix) / float(cout) >= cible:
        return None
    return arrondi_commercial(float(cout) * cible)


def a_faire(cible=CIBLE):
    from plancher import catalogue

    lignes = []
    for handle, d in sorted(catalogue().items()):
        p = nouveau_prix(d["prix"], d["cout"], cible)
        decide = PRIX_DECIDES.get(handle)
        if decide and decide > d["prix"]:
            p = max(p or 0, decide)
        if p is not None:
            lignes.append((handle, d["prix"], p, d["cout"], p / d["cout"]))
    return lignes


def ecrire(lignes):
    from shopify import gql

    q = """{products(first:100){nodes{id handle variants(first:50)
      {nodes{id price inventoryItem{unitCost{amount}}}}}}}"""
    par_handle = {p["handle"]: p for p in gql(q)["data"]["products"]["nodes"]}
    M = """mutation($id:ID!,$v:[ProductVariantsBulkInput!]!){
      productVariantsBulkUpdate(productId:$id, variants:$v){userErrors{field message}}}"""
    for handle, avant, apres, _, _ in lignes:
        p = par_handle.get(handle)
        if not p:
            print(f"  ABSENT du catalogue : {handle}")
            continue
        # Chaque variante se juge sur SON propre cout. Appliquer un facteur
        # commun gonflerait les variantes deja saines : le lot de 4 des poteaux
        # est mince, l'unite ne l'est pas.
        lot = []
        for v in p["variants"]["nodes"]:
            c = (v["inventoryItem"] or {}).get("unitCost") or {}
            c = c.get("amount")
            cible_v = nouveau_prix(float(v["price"]), c)
            # Le prix decide prime, et il ne s'applique qu'au produit a une
            # seule variante : sur un produit a plusieurs variantes il n'y a
            # pas de « le » prix a forcer.
            decide = PRIX_DECIDES.get(handle)
            if decide and len(p["variants"]["nodes"]) == 1 and decide > float(v["price"]):
                cible_v = decide
            if cible_v is not None:
                lot.append({"id": v["id"], "price": f"{cible_v:.2f}"})
        if not lot:
            print(f"  {handle} : aucune variante sous la cible, rien a faire")
            continue
        r = gql(M, {"id": p["id"], "v": lot})["data"]["productVariantsBulkUpdate"]
        if r["userErrors"]:
            print(f"  ECHEC {handle} : {r['userErrors']}")
        else:
            print(f"  {handle} : {avant:.2f} -> {apres:.2f} ({len(lot)} variantes)")
            from barre import libre_apres_hausse
            import datetime as dt

            gql("mutation($m:[MetafieldsSetInput!]!){metafieldsSet(metafields:$m){userErrors{message}}}",
                {"m": [{"ownerId": p["id"], "namespace": "offre", "key": "libre_des",
                        "type": "single_line_text_field",
                        "value": libre_apres_hausse(dt.date.today())}]})


if __name__ == "__main__":
    lignes = a_faire()
    if not lignes:
        print(f"aucun produit sous x{CIBLE}, rien a faire")
        raise SystemExit(0)
    print(f"{len(lignes)} produits sous x{CIBLE} :")
    for handle, avant, apres, cout, x in lignes:
        print(f"  {avant:>7.2f} -> {apres:>7.2f}   cout {cout:>6.2f}   x{x:.2f}   {handle}")
    if "--ecrire" not in sys.argv:
        print("\na blanc. Relancer avec --ecrire pour poser les prix.")
        raise SystemExit(0)
    if not glob.glob("snapshot-offres-*.json"):
        raise SystemExit(
            "ARRET : aucun snapshot. Lancer d'abord python3 offres.py snapshot, "
            "sinon le retour arriere est impossible."
        )
    ecrire(lignes)
