#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le prix annonce par chaque palier pack est-il celui que les regles produisent ?

Controle STATIQUE, par l'Admin API seule : il lit les quatre regles CH-REMISE-*
telles que Shopify les declare, rejoue leur effet sur les composants de chaque
palier, et compare au prix ecrit dans `fiche.paliers`. Aucune requete au
storefront, donc aucun risque de 429 -- c'est le controle qu'on peut lancer a
tout moment, la ou `verif_panier_formules.py` (vrais paniers) demande que le
storefront ne soit pas en train de limiter l'adresse.

Ce qu'il ne prouve pas : que Shopify se comporte comme sa declaration. Seul un
vrai panier le dit. Les deux sont complementaires.

Il ne prouve pas non plus que `fiche.paliers` dise le prix du CATALOGUE : les
prix des composants sont lus dans le metachamp lui-meme (`pal["composants"]`),
donc une hausse de tarif non repercutee laisse ce controle vert sur des montants
faux. Constate le 2026-09-25, hausse de 5,00 EUR sur les poteaux. C'est
`verif_paliers.py` qui couvre ce cas : il compare le metachamp a `calculer()`,
nourri du catalogue vivant. Les deux se lancent ensemble apres tout changement
de prix.

La regle d'allocation, etablie sur paniers reels (voir la memoire
`shopify-remises-auto-trois-pieges`) : Shopify remise le **moins cher** des
articles eligibles presents, en prenant une AUTRE ligne comme declencheur. Une
premiere version de ce controle figeait le declencheur sur la premiere ligne et
signalait un faux ecart de 5 EUR sur le panier feuille + souris, seul panier du
catalogue ou DEUX articles sont remisables a la fois.

Usage : python3 verif_prix_formules.py
Sortie : une ligne par palier pack, code 1 si au moins un ecart.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

REGLES = """{ discountNodes(first:20){nodes{ discount{ ... on DiscountAutomaticBxgy {
  title status
  customerBuys{ items{ ... on DiscountProducts { products(first:50){nodes{handle}} } } }
  customerGets{ value{ ... on DiscountOnQuantity { effect{ ... on DiscountPercentage { percentage } } } }
    items{ ... on DiscountProducts { products(first:50){nodes{handle}} } } } }}}} }"""
PALIERS = '{ products(first:250){nodes{ handle status metafield(namespace:"fiche",key:"paliers"){value} }}}'


def regles_actives():
    d = gql(REGLES)
    out = []
    for n in d["data"]["discountNodes"]["nodes"]:
        x = n["discount"]
        if not x or x.get("status") != "ACTIVE":
            continue
        out.append({"titre": x["title"],
                    "buys": {p["handle"] for p in x["customerBuys"]["items"]["products"]["nodes"]},
                    "gets": {p["handle"] for p in x["customerGets"]["items"]["products"]["nodes"]},
                    "pct": x["customerGets"]["value"]["effect"]["percentage"]})
    return out


def economie(lignes, r):
    """(economie, libelle) de la regle r sur ces lignes, ou (0, None)."""
    cibles = sorted([(j, h, pr) for j, (h, pr) in enumerate(lignes) if h in r["gets"]],
                    key=lambda x: x[2])
    for j, h, pr in cibles:
        # une AUTRE ligne doit pouvoir servir de declencheur
        if any(k != j and hh in r["buys"] for k, (hh, _) in enumerate(lignes)):
            return round(pr * r["pct"], 2), f"{r['titre']} sur {h}"
    return 0.0, None


def main():
    regles = regles_actives()
    print(f"{len(regles)} regle(s) ACTIVE : {[r['titre'] for r in regles]}\n")
    if not regles:
        print("ECHEC : aucune remise active, tous les paliers pack annoncent une economie qui ne tombe pas")
        return 1
    ecarts = []
    for n in gql(PALIERS)["data"]["products"]["nodes"]:
        if n["status"] != "ACTIVE" or not n["metafield"]:
            continue
        for pal in json.loads(n["metafield"]["value"]):
            if pal.get("cle") == "seul":
                continue
            lignes = [(c["handle"], float(c["prix"])) for c in pal["composants"]]
            somme = round(sum(pr for _, pr in lignes), 2)
            best = (0.0, None)
            for r in regles:
                e = economie(lignes, r)
                if e[0] > best[0]:
                    best = e
            calcule = round(somme - best[0], 2)
            annonce = round(somme - float(pal["economie"]), 2)
            ok = abs(calcule - annonce) < 0.01
            print(f"  {'ok   ' if ok else 'ECART'} {n['handle']}/{pal['cle']} : "
                  f"regles {calcule:.2f} = annonce {annonce:.2f}  [{best[1]}]")
            if not ok:
                ecarts.append(f"{n['handle']}/{pal['cle']} : {calcule:.2f} contre {annonce:.2f}")
    print(f"\n{len(ecarts)} ecart(s)")
    for e in ecarts:
        print("  " + e)
    return 1 if ecarts else 0


sys.exit(main())
