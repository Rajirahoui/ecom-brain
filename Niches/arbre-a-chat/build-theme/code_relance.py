#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le code de relance panier abandonne du mois : 10 %, une fois par client.

Un code commun par mois, avec une vraie date de fin : le 7 du mois suivant a
23 h 59, heure de Paris. La semaine de chevauchement garantit qu'un email parti
le dernier jour du mois ne porte jamais un code deja mort. L'email 2 cite cette
date : elle doit etre exacte au changement d'heure pres.

Non cumulable : avec l'offre du jour (10 EUR des 120 EUR), un panier de 120 EUR
tomberait a x1,86, sous le plancher x2. Les produits que 10 % suffiraient a
faire passer sous x2 sont exclus, ainsi que ceux dont le cout n'est pas releve.

Usage : python3 code_relance.py --mois 2026-10            a blanc
        python3 code_relance.py --mois 2026-10 --ecrire   cree le code
"""
import datetime as dt
import sys
from zoneinfo import ZoneInfo

sys.path.insert(0, ".")

PLANCHER = 2.0
REMISE = 0.10
PARIS = ZoneInfo("Europe/Paris")
MOIS = ["JANVIER", "FEVRIER", "MARS", "AVRIL", "MAI", "JUIN", "JUILLET",
        "AOUT", "SEPTEMBRE", "OCTOBRE", "NOVEMBRE", "DECEMBRE"]


def nom_code(annee, mois):
    return f"{MOIS[mois - 1]}10"


def titre(annee, mois):
    return f"CH-RELANCE-{annee}-{mois:02d}"


def fin_code(annee, mois):
    """Le 7 du mois suivant a 23 h 59, avec le decalage de Paris a cette date."""
    a, m = (annee + 1, 1) if mois == 12 else (annee, mois + 1)
    return dt.datetime(a, m, 7, 23, 59, 0, tzinfo=PARIS).isoformat()


def exclus(cat):
    """Les handles que 10 % ferait passer sous x2, ou sans cout releve."""
    minimum = PLANCHER / (1 - REMISE)
    return sorted(
        h for h, d in cat.items()
        if not d.get("cout") or d["prix"] / d["cout"] < minimum
    )


def payload(annee, mois, debut, eligibles=None):
    items = {"all": True} if eligibles is None else {"products": {"productsToAdd": eligibles}}
    return {
        "title": titre(annee, mois),
        "code": nom_code(annee, mois),
        "startsAt": debut,
        "endsAt": fin_code(annee, mois),
        "context": {"all": "ALL"},
        "customerGets": {"value": {"percentage": REMISE}, "items": items},
        "appliesOncePerCustomer": True,
        "combinesWith": {"orderDiscounts": False, "productDiscounts": False, "shippingDiscounts": True},
    }


def existant(code):
    from shopify import gql

    r = gql("query($c:String!){codeDiscountNodeByCode(code:$c){id codeDiscount{"
            "... on DiscountCodeBasic{title status endsAt}}}}", {"c": code})
    return (r.get("data") or {}).get("codeDiscountNodeByCode")


def ids_actifs():
    from shopify import gql

    r = gql('{products(first:100,query:"status:active"){nodes{id handle}}}')
    return {n["handle"]: n["id"] for n in r["data"]["products"]["nodes"]}


def creer(annee, mois, sec=True):
    from plancher import catalogue
    from shopify import gql

    code = nom_code(annee, mois)
    deja = existant(code)
    if deja:
        print(f"{code} existe deja : {deja['codeDiscount']}")
        return deja
    cat = catalogue()
    hors = exclus(cat)
    eligibles = None
    if hors:
        ids = ids_actifs()
        eligibles = [ids[h] for h in cat if h not in hors and h in ids]
    p = payload(annee, mois, dt.datetime.now(PARIS).isoformat(timespec="seconds"), eligibles)
    print(f"code      : {code}")
    print(f"fin       : {p['endsAt']}")
    print(f"exclus    : {hors or 'aucun'}")
    if sec:
        print("\na blanc. Relancer avec --ecrire pour creer le code.")
        return p
    r = gql(
        "mutation($d:DiscountCodeBasicInput!){discountCodeBasicCreate(basicCodeDiscount:$d)"
        "{codeDiscountNode{id}userErrors{field message}}}",
        {"d": p},
    )
    noeud = (r.get("data") or {}).get("discountCodeBasicCreate") or {}
    if r.get("errors") or noeud.get("userErrors"):
        raise SystemExit(f"creation refusee : {r.get('errors') or noeud.get('userErrors')}")
    print(f"cree {code} : {noeud['codeDiscountNode']['id']}")
    return p


if __name__ == "__main__":
    if "--mois" not in sys.argv:
        raise SystemExit(__doc__)
    a, m = (int(x) for x in sys.argv[sys.argv.index("--mois") + 1].split("-"))
    creer(a, m, sec="--ecrire" not in sys.argv)
