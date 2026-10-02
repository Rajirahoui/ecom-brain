#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le registre du prix barre, produit par produit.

Le prix barre doit etre le plus bas prix pratique pendant les 30 jours
precedents (code de la consommation, art. L112-1-1). Deux facons de le violer,
et ce registre ferme les deux :
  1. barrer un produit dont le prix a monte depuis moins de 30 jours ;
  2. barrer un produit deja barre il y a moins de 30 jours : le prix remise du
     premier passage est devenu sa reference.

Metachamps produit (texte, egalite exacte cote Liquid) :
  offre.libre_des   AAAA-MM-JJ, le barre ne peut pas commencer avant
  offre.barre_fin   la fin de l'offre pendant laquelle le produit est barre
Metachamp boutique :
  offre.barre_actif booleen, l'interrupteur. Coupe : aucun barre, aucun marquage.

Usage : python3 barre.py etat
        python3 barre.py initialiser [--ecrire]   produits montes depuis le 30/09
        python3 barre.py marquer [--ecrire]       marque pour l'offre en cours
        python3 barre.py --allumer | --couper
"""
import datetime as dt
import json
import sys

sys.path.insert(0, ".")

DELAI = 30
RELEVE = "snapshot-offres-2026-09-30.json"
LIBRE_INITIAL = "2026-10-31"  # 30 jours apres la hausse du 01/10


def libre(libre_des, aujourd_hui):
    if not libre_des:
        return True
    return dt.date.fromisoformat(libre_des) <= aujourd_hui


def libre_apres_hausse(jour):
    return (jour + dt.timedelta(days=DELAI)).isoformat()


def a_marquer(produits, seuil, fin, aujourd_hui, fin_remplacee=None):
    nouveau = (dt.datetime.fromisoformat(fin).date() + dt.timedelta(days=DELAI)).isoformat()
    out = []
    for p in produits:
        if p["prix_max"] < seuil:
            continue
        reporte = fin_remplacee is not None and p.get("barre_fin") == fin_remplacee
        if reporte or libre(p.get("libre_des"), aujourd_hui):
            out.append((p["id"], fin, nouveau))
    return out


def montes(avant, apres):
    return sorted(
        h for h, variantes in apres.items()
        if h in avant and any(prix > avant[h].get(vid, prix) for vid, prix in variantes.items())
    )


# ---- lecture et ecriture chez Shopify ----

def produits_actifs():
    from shopify import gql

    r = gql('{products(first:100,query:"status:active"){nodes{id handle '
            'priceRangeV2{maxVariantPrice{amount}} '
            'libre:metafield(namespace:"offre",key:"libre_des"){value} '
            'fin:metafield(namespace:"offre",key:"barre_fin"){value} '
            'variants(first:50){nodes{id price}}}}}')
    out = []
    for n in r["data"]["products"]["nodes"]:
        out.append({
            "id": n["id"], "handle": n["handle"],
            "prix_max": float(n["priceRangeV2"]["maxVariantPrice"]["amount"]),
            "libre_des": (n["libre"] or {}).get("value"),
            "barre_fin": (n["fin"] or {}).get("value"),
            "variantes": {v["id"]: float(v["price"]) for v in n["variants"]["nodes"]},
        })
    return out


def ecrire(champs):
    """champs : liste de (owner_id, cle, type, valeur). Par lots de 25 (limite Shopify)."""
    from shopify import gql

    for i in range(0, len(champs), 25):
        lot = [{"ownerId": o, "namespace": "offre", "key": k, "type": t, "value": v}
               for o, k, t, v in champs[i:i + 25]]
        r = gql("mutation($m:[MetafieldsSetInput!]!){metafieldsSet(metafields:$m)"
                "{userErrors{field message}}}", {"m": lot})["data"]["metafieldsSet"]
        if r["userErrors"]:
            raise SystemExit(f"metachamps refuses : {r['userErrors']}")


def interrupteur():
    from shopify import gql

    m = gql('{shop{metafield(namespace:"offre",key:"barre_actif"){value}}}')["data"]["shop"]["metafield"]
    return bool(m) and m["value"] == "true"


def basculer(etat):
    from shopify import gql

    boutique = gql("{shop{id}}")["data"]["shop"]["id"]
    ecrire([(boutique, "barre_actif", "boolean", "true" if etat else "false")])
    print(f"interrupteur du barre : {'ALLUME' if etat else 'COUPE'}")


def marquer(offre, fin, fin_remplacee=None, sec=False):
    """Marque les produits eligibles pour l'offre posee. Rien si l'interrupteur est coupe :
    un barre qui ne s'affiche pas ne doit pas consommer la fenetre de 30 jours."""
    if not interrupteur():
        print("  interrupteur coupe : aucun produit marque")
        return []
    produits = produits_actifs()
    marques = a_marquer(produits, offre["seuil"], fin, dt.date.today(), fin_remplacee)
    noms = {p["id"]: p["handle"] for p in produits}
    for pid, _, libre_des in marques:
        print(f"  barre : {noms[pid]} (libre de nouveau le {libre_des})")
    if not marques:
        print("  aucun produit eligible au barre pour cette offre")
    if sec or not marques:
        return marques
    champs = []
    for pid, barre_fin, libre_des in marques:
        champs += [(pid, "barre_fin", "single_line_text_field", barre_fin),
                   (pid, "libre_des", "single_line_text_field", libre_des)]
    ecrire(champs)
    return marques


def initialiser(sec=True):
    avant = {}
    for p in json.load(open(RELEVE))["produits"]:
        avant[p["handle"]] = {v["id"]: float(v["price"]) for v in p["variants"]["nodes"]}
    produits = produits_actifs()
    apres = {p["handle"]: p["variantes"] for p in produits}
    liste = montes(avant, apres)
    print(f"{len(liste)} produits montes depuis le releve du 30/09, barre libre le {LIBRE_INITIAL} :")
    for h in liste:
        print(f"  {h}")
    if sec:
        print("\na blanc. Relancer avec --ecrire.")
        return liste
    ids = {p["handle"]: p["id"] for p in produits}
    ecrire([(ids[h], "libre_des", "single_line_text_field", LIBRE_INITIAL) for h in liste])
    print("ecrit")
    return liste


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--allumer" in a:
        basculer(True)
    elif "--couper" in a:
        basculer(False)
    elif a[:1] == ["initialiser"]:
        initialiser(sec="--ecrire" not in a)
    elif a[:1] == ["marquer"]:
        from offres import ROTATION
        from verif_offres import offre_en_base

        val = json.loads(offre_en_base()["value"])
        offre = next(o for o in ROTATION if o["cle"] == val["cle"])
        marquer(offre, val["fin"], fin_remplacee=val["fin"], sec="--ecrire" not in a)
    elif a[:1] == ["etat"]:
        print(f"interrupteur : {'allume' if interrupteur() else 'coupe'}")
        for p in produits_actifs():
            if p["libre_des"] or p["barre_fin"]:
                print(f"  {p['handle']:55} libre_des {p['libre_des']}  barre_fin {p['barre_fin']}")
    else:
        raise SystemExit(__doc__)
