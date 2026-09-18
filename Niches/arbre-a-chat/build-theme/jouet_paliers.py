#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Remet 'jouet' dans les paliers PACK des familles eligibles (2026-09-17).

`gmc_promesses.py` (14/09, lot 1) avait retire 'jouet' de tous les paliers :
plus aucune remise ne le donnait, la promesse etait donc fausse. Decision de
Raji du 17/09 : le jouet redevient un cadeau REEL, expedie avec la commande,
sans passer par une remise Shopify -- les quatre regles CH-REMISE-* et une
regle « jouet offert » partagent leurs produits declencheurs, et Shopify ne
consomme une ligne que pour UNE regle (eprouve sur trois paniers reels le
13/09, voir verif_offerts.py). Le jouet comme ligne de panier remise est donc
definitivement ecarte ; il part du stock, a 1,92 EUR de cout.

Ce script ne REGENERE pas les paliers (ecrire_paliers.py les recalculerait
entierement et effacerait les corrections ciblees du 14 et du 15 septembre) :
il lit chaque metachamp fiche.paliers en ligne et n'ajoute 'jouet' qu'aux
paliers dont la cle n'est pas 'seul', exactement la regle de paliers.py
(calculer(), branche pack). Idempotent : relance = zero ecriture.

Usage :
    python3 jouet_paliers.py            # essai a blanc
    python3 jouet_paliers.py --ecrire   # applique, apres sauvegarde
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from paliers import OFFERTS_JOUET  # noqa: E402
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
SAUVEGARDE = Path(__file__).parent / "backup-jouet-990-2026-09-17"

LIRE = """{ products(first:250){nodes{ id handle status
  metafield(namespace:"fiche", key:"paliers"){ id namespace key type value } }}}"""
MAJ = """mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
  metafields{ key } userErrors{ field message } } }"""


def main():
    r = gql(LIRE)
    par_handle = {n["handle"]: n for n in r["data"]["products"]["nodes"]}
    absents = sorted(h for h in OFFERTS_JOUET if h not in par_handle)
    if absents:
        raise SystemExit(f"ARRET : handle(s) absent(s) du catalogue : {absents}")

    avant, plan = {}, []
    for handle in sorted(OFFERTS_JOUET):
        n = par_handle[handle]
        if n["status"] != "ACTIVE":
            print(f"  {handle} : {n['status']}, ignore")
            continue
        if not n["metafield"]:
            print(f"  {handle} : aucun fiche.paliers, ignore")
            continue
        paliers = json.loads(n["metafield"]["value"])
        ajouts = []
        for pal in paliers:
            if pal.get("cle") == "seul":
                continue
            offerts = pal.get("offerts") or []
            if "jouet" not in offerts:
                pal["offerts"] = offerts + ["jouet"]
                ajouts.append(pal["cle"])
        if not ajouts:
            print(f"  {handle} : deja a jour")
            continue
        avant[handle] = n["metafield"]["value"]
        print(f"  {handle} : jouet ajoute au(x) palier(s) {', '.join(ajouts)}")
        plan.append((handle, n["id"], n["metafield"], json.dumps(paliers, ensure_ascii=False)))

    print(f"\n{len(plan)} fiche(s) a ecrire")
    if not ECRIRE:
        print("Essai a blanc. Relancer avec --ecrire pour appliquer.")
        return
    if not plan:
        return

    SAUVEGARDE.mkdir(exist_ok=True)
    (SAUVEGARDE / "paliers-avant.json").write_text(json.dumps(avant, ensure_ascii=False, indent=1))
    lot = [{"ownerId": pid, "namespace": m["namespace"], "key": m["key"],
            "type": m["type"], "value": v} for _, pid, m, v in plan]
    for i in range(0, len(lot), 25):
        rep = gql(MAJ, {"m": lot[i:i + 25]})
        errs = rep["data"]["metafieldsSet"]["userErrors"]
        if errs:
            raise SystemExit(f"ARRET : {errs}")
    print(f"Ecrit. Sauvegarde : {SAUVEGARDE / 'paliers-avant.json'}")

    # relecture
    r2 = gql(LIRE)
    manque = []
    for n in r2["data"]["products"]["nodes"]:
        if n["handle"] not in OFFERTS_JOUET or n["status"] != "ACTIVE" or not n["metafield"]:
            continue
        for pal in json.loads(n["metafield"]["value"]):
            if pal.get("cle") != "seul" and "jouet" not in (pal.get("offerts") or []):
                manque.append(f"{n['handle']}/{pal.get('cle')}")
            if pal.get("cle") == "seul" and "jouet" in (pal.get("offerts") or []):
                manque.append(f"{n['handle']}/seul PORTE le jouet a tort")
    print("Relecture :", "tous les paliers pack portent le jouet" if not manque else f"ECHEC {manque}")
    if manque:
        raise SystemExit(1)


main()
