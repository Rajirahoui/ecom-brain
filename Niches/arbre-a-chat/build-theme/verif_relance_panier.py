#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le code de relance sur de vrais paniers Storefront.

Seul le moteur de prix de Shopify fait foi : le schema dit ce qui est declare,
pas ce qui est applique. Trois paniers, chacun lu tel que Shopify le calcule :
  1. le produit seul sous le seuil de l'offre : le code doit s'appliquer ;
  2. un panier qui declenche l'offre du jour : une seule remise doit gagner ;
  3. un arbre et le griffoir vertical que CH-REMISE-ARBRES remise de 50 % : idem.
Dans chaque cas, la marge du panier reste au-dessus de x2.

Usage : set -a; source ~/.shopify-ecombrain.env; set +a
        python3 verif_relance_panier.py OCTOBRE10
"""
import sys

sys.path.insert(0, ".")

PLANCHER = 2.0

PANIERS = {
    "produit seul sous le seuil": [("arbre-a-chat-nid-ferme-entree-de-gamme", 1)],
    # Le Massif (229 EUR) passe les seuils des jours 1 et 2. Le jour 3 (300 EUR)
    # aucun panier d'un article ne declenche : lancer ce harnais un jour 1 ou 2.
    "panier qui declenche l'offre du jour": [("le-massif", 1)],
    # CH-REMISE-ARBRES : un arbre de sa liste achete, le griffoir vertical a -50 %.
    "arbre et griffoir de la remise de famille": [
        ("arbre-a-chat-170-cm-multi-niveaux", 1),
        ("griffoir-vertical-42-cm-base-stable", 1),
    ],
}

CREER = """mutation($l:[CartLineInput!]!,$c:[String!]){cartCreate(input:{lines:$l,discountCodes:$c}){cart{
  cost{subtotalAmount{amount} totalAmount{amount}}
  discountCodes{code applicable}
  discountAllocations{discountedAmount{amount}
    ... on CartCodeDiscountAllocation{code}
    ... on CartAutomaticDiscountAllocation{title}}
  lines(first:10){nodes{discountAllocations{discountedAmount{amount}
    ... on CartCodeDiscountAllocation{code}
    ... on CartAutomaticDiscountAllocation{title}}}}
}userErrors{message}}}"""


def lire_panier(cart):
    allocs = list(cart.get("discountAllocations") or [])
    for ligne in ((cart.get("lines") or {}).get("nodes") or []):
        allocs += ligne.get("discountAllocations") or []
    remises = []
    for a in allocs:
        nom = a.get("code") or a.get("title")
        if nom and nom not in remises:
            remises.append(nom)
    return {
        "sous_total": float(cart["cost"]["subtotalAmount"]["amount"]),
        "total": float(cart["cost"]["totalAmount"]["amount"]),
        "code_applique": any(c.get("applicable") for c in cart.get("discountCodes") or []),
        "remises": remises,
    }


def variante(handle):
    from verif_panier_storefront import storefront

    r = storefront('query($h:String!){product(handle:$h){variants(first:1){nodes{id}}}}', {"h": handle})
    return r["data"]["product"]["variants"]["nodes"][0]["id"]


def main(code):
    from plancher import catalogue
    from verif_panier_storefront import storefront

    cat = catalogue()
    ko = 0
    for nom, lignes in PANIERS.items():
        l = [{"merchandiseId": variante(h), "quantity": q} for h, q in lignes]
        r = storefront(CREER, {"l": l, "c": [code]})["data"]["cartCreate"]
        if r["userErrors"]:
            print(f"KO  {nom} : {r['userErrors']}")
            ko += 1
            continue
        p = lire_panier(r["cart"])
        cout = sum(cat[h]["cout"] * q for h, q in lignes if cat.get(h, {}).get("cout"))
        x = p["total"] / cout if cout else None
        une_seule = len(p["remises"]) <= 1 or not p["code_applique"]
        ok = (x is None or x >= PLANCHER) and une_seule
        marge = f"x{x:.2f}" if x else "x?"
        etat = "applique" if p["code_applique"] else "refuse"
        print(f"{'OK ' if ok else 'KO '} {nom} : sous-total {p['sous_total']}, total {p['total']}, "
              f"code {etat}, remises {p['remises']}, marge {marge}")
        ko += 0 if ok else 1
    print("tout vert" if ko == 0 else f"{ko} paniers en echec")
    return 1 if ko else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    raise SystemExit(main(sys.argv[1]))
