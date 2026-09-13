#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fusion du 2026-09-13 (point 1) : `le-massif` est la seule fiche sans
metachamp `fiche.offerts` — son carton etait ecrit en dur dans
`sections/ch-fiche.liquid` (sangle + guide), jamais lu par
`build-theme/paliers.py`. Consequence relevee par le proprietaire : la
sangle de fixation murale n'apparaissait dans aucun palier de l'accordeon.

Ce script pose `fiche.offerts = ["sangle", "guide"]` sur `le-massif`, pour
qu'il cesse d'etre un cas particulier : `paliers.calculer()` lit desormais
ce metachamp comme toute autre fiche (moins 'jouet', plus 'jouet' si le
palier est un pack — le-massif est dans `OFFERTS_JOUET`).

Rejouable : n'ecrit que si la valeur actuelle differe de la cible, relit et
verifie apres ecriture.

Usage : python3 ecrire_offerts_massif.py --verifier   n'ecrit rien
        python3 ecrire_offerts_massif.py --ecrire      ecrit si besoin
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
HANDLE = "le-massif"
CIBLE = ["sangle", "guide"]

M_SET = """mutation($m: [MetafieldsSetInput!]!) {
  metafieldsSet(metafields: $m) { metafields { key namespace } userErrors { field message } } }"""


def lire():
    q = """{ products(first:1, query:"handle:%s"){ nodes{ id handle
             metafield(namespace:"fiche", key:"offerts"){ value } } } }""" % HANDLE
    r = gql(q)
    nodes = r["data"]["products"]["nodes"]
    if not nodes:
        raise SystemExit(f"ARRET : {HANDLE} introuvable au catalogue")
    return nodes[0]


def main():
    n = lire()
    actuel = json.loads(n["metafield"]["value"]) if n["metafield"] else []
    if actuel == CIBLE:
        print(f"  ok      {HANDLE} porte deja {actuel}")
        return 0

    print(f"  {'ecrit' if ECRIRE else 'a ecrire':7} {HANDLE} {actuel} -> {CIBLE}")
    if not ECRIRE:
        print("\n(--verifier, rien ecrit)")
        return 0

    r = gql(M_SET, {"m": [{"ownerId": n["id"], "namespace": "fiche", "key": "offerts",
                            "type": "list.single_line_text_field",
                            "value": json.dumps(CIBLE)}]})
    err = r["data"]["metafieldsSet"]["userErrors"]
    if err:
        raise SystemExit(f"ERREUR metafieldsSet : {err}")

    apres = lire()
    valeur = json.loads(apres["metafield"]["value"]) if apres["metafield"] else []
    assert valeur == CIBLE, f"ECHEC verification post-ecriture : {valeur}"
    print(f"\n{HANDLE} : relu et verifie, fiche.offerts = {valeur}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
