#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Monte les prix pour constituer un prix de reference reellement pratique.

Un barre ne vaut que s'il se refere au prix le plus bas PRATIQUE les 30 jours
precedents. On ne peut donc pas inventer un prix barre : on monte les prix
aujourd'hui, ils vivent un mois, et le 2 novembre on redescend aux prix actuels
en posant le prix haut en compare_at_price. Le barre est alors vrai.

Tranches decidees par Raji le 2026-10-01 :
  au-dessus de 150 €  +30
  de 80 a 150 €       +20
  en dessous de 80 €  +10
plafonnees a +40 % du prix, sinon l'herbe a chat a 9,90 € passerait a 19,90 €,
soit +101 %, que personne ne croirait.

Le fichier de retour est ecrit AVANT la hausse : sans lui, le 2 novembre on ne
saurait plus a quel prix redescendre.

Usage : python3 hausse_reference.py            a blanc
        python3 hausse_reference.py --ecrire
"""
import datetime as dt
import json
import os
import sys

sys.path.insert(0, ".")

from prix_marge import arrondi_commercial  # noqa: E402

PLAFOND_PCT = 0.40
DATE_RETOUR = "2026-11-02"
FICHIER_RETOUR = f"reference-{DATE_RETOUR}.json"


def hausse(prix):
    """Le montant ajoute, par tranche de prix."""
    p = float(prix)
    if p >= 150:
        return 30
    if p >= 80:
        return 20
    return 10


def prix_haut(prix):
    """Le prix a pratiquer pendant 30 jours, plafonne en pourcentage."""
    p = float(prix)
    vise = min(p + hausse(p), p * (1 + PLAFOND_PCT))
    return arrondi_commercial(vise)


def plan():
    """Pour chaque variante ACTIVE : son prix d'aujourd'hui et son prix haut."""
    from shopify import gql

    q = """{products(first:100){nodes{id handle status
      variants(first:50){nodes{id title price}}}}}"""
    lignes = []
    for p in gql(q)["data"]["products"]["nodes"]:
        if p["status"] != "ACTIVE":
            continue
        for v in p["variants"]["nodes"]:
            bas = float(v["price"])
            haut = prix_haut(bas)
            if haut <= bas:
                continue
            lignes.append(
                {
                    "produit": p["id"],
                    "handle": p["handle"],
                    "variante": v["id"],
                    "titre": v["title"],
                    "prix_retour": bas,
                    "prix_reference": haut,
                }
            )
    return lignes


def ecrire(lignes):
    from shopify import gql

    M = """mutation($id:ID!,$v:[ProductVariantsBulkInput!]!){
      productVariantsBulkUpdate(productId:$id, variants:$v){userErrors{field message}}}"""
    par_produit = {}
    for l in lignes:
        par_produit.setdefault(l["produit"], []).append(l)
    for pid, lot in par_produit.items():
        r = gql(
            M,
            {"id": pid, "v": [{"id": l["variante"], "price": f"{l['prix_reference']:.2f}"} for l in lot]},
        )["data"]["productVariantsBulkUpdate"]
        if r["userErrors"]:
            print(f"  ECHEC {lot[0]['handle']} : {r['userErrors']}")
        else:
            print(f"  {lot[0]['handle']} : {len(lot)} variantes montees")


def deja_fait():
    """Le fichier de retour existe : la hausse a deja ete posee.

    Sans cette garde, un second lancement remonterait des prix deja montes :
    119 devient 139, puis 169. Le fichier de retour est la preuve que la hausse
    a eu lieu, et c'est lui qui dit a quel prix redescendre.
    """
    return os.path.exists(FICHIER_RETOUR)


if __name__ == "__main__":
    if deja_fait():
        with open(FICHIER_RETOUR) as f:
            d = json.load(f)
        print(f"ARRET : hausse deja posee le {d['ecrit_le'][:10]}, "
              f"{len(d['lignes'])} variantes, retour prevu le {d['redescendre_le']}.")
        print(f"Relancer remonterait des prix deja montes. Supprimer {FICHIER_RETOUR} "
              "seulement si la hausse a ete annulee a la main.")
        raise SystemExit(0)
    lignes = plan()
    if not lignes:
        print("aucune variante a monter")
        raise SystemExit(0)
    total_bas = sum(l["prix_retour"] for l in lignes)
    total_haut = sum(l["prix_reference"] for l in lignes)
    for l in sorted(lignes, key=lambda x: -x["prix_reference"]):
        ecart = l["prix_reference"] - l["prix_retour"]
        pct = ecart / l["prix_retour"] * 100
        nom = l["handle"] + ("" if l["titre"] in ("Default Title", None) else f" / {l['titre']}")
        print(f"  {l['prix_retour']:>7.2f} -> {l['prix_reference']:>7.2f}  "
              f"ecart {ecart:>6.2f}  {pct:>5.1f} %  {nom}")
    print(f"\n{len(lignes)} variantes, ecart moyen "
          f"{(total_haut - total_bas) / len(lignes):.2f} €")
    if "--ecrire" not in sys.argv:
        print(f"\na blanc. Avec --ecrire : les prix montent et {FICHIER_RETOUR} est ecrit.")
        raise SystemExit(0)
    with open(FICHIER_RETOUR, "w") as f:
        json.dump(
            {"ecrit_le": dt.datetime.now().astimezone().isoformat(),
             "redescendre_le": DATE_RETOUR, "lignes": lignes},
            f, ensure_ascii=False, indent=1,
        )
    print(f"{FICHIER_RETOUR} ecrit AVANT la hausse")
    ecrire(lignes)
