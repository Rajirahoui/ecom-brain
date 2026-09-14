#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Coupe ou remet les quatre remises automatiques CH-REMISE-* (une par famille).
Pendant la revue Merchant Center, le theme GMC minimal n'annonce plus aucune
formule : la remise tomberait au panier sans avoir ete annoncee, et la page
Notre histoire promet des promotions avec une fin. On les desactive A LA
BASCULE du theme, pas avant (avant, le theme en ligne afficherait des
economies qui ne tombent plus). Reversible : --reactiver.
Usage :
    python3 remises_gmc.py --etat
    python3 remises_gmc.py --desactiver
    python3 remises_gmc.py --reactiver
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

TITRES = ["CH-REMISE-ARBRES", "CH-REMISE-GRIFFOIRS", "CH-REMISE-MURAUX", "CH-REMISE-PIECES"]
# discountAutomaticDeactivate rend EXPIRED (enum DiscountStatus : ACTIVE, EXPIRED, SCHEDULED),
# il n'existe pas de INACTIVE : constate a la bascule du 14/09 a 23 h 24.
STATUTS = {"desactiver": "EXPIRED", "reactiver": "ACTIVE"}
MUTATIONS = {"desactiver": "discountAutomaticDeactivate", "reactiver": "discountAutomaticActivate"}

LIRE = """{ automaticDiscountNodes(first: 50) { nodes { id automaticDiscount {
  ... on DiscountAutomaticBxgy { title status }
  ... on DiscountAutomaticBasic { title status }
  ... on DiscountAutomaticFreeShipping { title status } } } } }"""


def statut_attendu(action):
    return STATUTS[action]


def verifier_titres(vus):
    """Les CH-REMISE-* vues doivent etre exactement les quatre : un titre en trop
    est une regle inconnue qu'on ne touche pas sans la comprendre, un titre
    manquant est une regle supprimee ou renommee."""
    vus = {t for t in vus if t.startswith("CH-REMISE-")}
    ecart = vus ^ set(TITRES)
    if ecart:
        raise ValueError(f"titres CH-REMISE-* inattendus ou manquants : {sorted(ecart)}")


def etat():
    r = gql(LIRE)
    out = {}
    for n in r["data"]["automaticDiscountNodes"]["nodes"]:
        d = n["automaticDiscount"] or {}
        if d.get("title", "").startswith("CH-REMISE-"):
            out[d["title"]] = (n["id"], d["status"])
    verifier_titres(out)
    return out


def basculer(action):
    mutation = MUTATIONS[action]
    q = ("mutation($id: ID!) { %s(id: $id) { automaticDiscountNode { id } "
         "userErrors { field message } } }" % mutation)
    avant = etat()
    print("avant :", {t: s for t, (_, s) in sorted(avant.items())})
    for titre in TITRES:
        gid_, _ = avant[titre]
        r = gql(q, {"id": gid_})
        d = (r.get("data") or {}).get(mutation) or {}
        if r.get("errors") or d.get("userErrors"):
            print(f"ERREUR sur {titre} :", r.get("errors") or d["userErrors"])
            return 1
    apres = etat()
    print("apres :", {t: s for t, (_, s) in sorted(apres.items())})
    mauvais = [t for t, (_, s) in apres.items() if s != statut_attendu(action)]
    if mauvais:
        print(f"ARRET : statut different de {statut_attendu(action)} pour {mauvais}")
        return 1
    print(f"4/4 remises en {statut_attendu(action)}")
    return 0


def main(argv):
    if "--etat" in argv:
        for t, (g, s) in sorted(etat().items()):
            print(f"  {t:22} {s:9} {g}")
        return 0
    for action in STATUTS:
        if f"--{action}" in argv:
            return basculer(action)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
