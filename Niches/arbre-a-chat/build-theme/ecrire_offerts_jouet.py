#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Point 4 de la passe de corrections du 2026-09-13 : aligne le metachamp
`fiche.offerts` (le bloc « DANS LE CARTON », affiche statique au-dessus du
selecteur de formules) sur la decision deja prise dans `paliers.py` :
`OFFERTS_JOUET` liste les handles dont au moins un palier pack annonce le
jouet dans l'accordeon. Si un handle y figure, son carton doit le dire
aussi, sinon la meme page tient deux discours differents sur le meme objet
et c'est le carton qui sert de reference d'expedition.

`le-massif` est hors champ de ce script : son carton est ecrit en dur dans
`sections/ch-fiche.liquid` (pas de metachamp fiche.offerts sur ce produit),
corrige separement dans ce meme fichier Liquid.

Rejouable : n'ecrit que les handles auxquels 'jouet' manque encore, ajoute
en fin de liste sans toucher aux autres inclusions deja presentes
(chevilles, boucle...).

Usage : python3 ecrire_offerts_jouet.py --verifier   n'ecrit rien
        python3 ecrire_offerts_jouet.py --ecrire      ecrit les manquants
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from paliers import OFFERTS_JOUET  # noqa: E402
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv

# le-massif est corrige a la main dans ch-fiche.liquid, pas via metachamp.
HANDLES_METACHAMP = sorted(OFFERTS_JOUET - {"le-massif"})

M_SET = """mutation($m: [MetafieldsSetInput!]!) {
  metafieldsSet(metafields: $m) { metafields { key namespace } userErrors { field message } } }"""


def lire():
    q = """{ products(first:100){ nodes{ id handle
             metafield(namespace:"fiche", key:"offerts"){ value } } } }"""
    r = gql(q)
    return {n["handle"]: n for n in r["data"]["products"]["nodes"] if n["handle"] in HANDLES_METACHAMP}


def main():
    par_handle = lire()
    manquants = [h for h in HANDLES_METACHAMP if h not in par_handle]
    if manquants:
        raise SystemExit(f"ARRET : handle(s) absent(s) du catalogue : {manquants}")

    lot = []
    for h in HANDLES_METACHAMP:
        n = par_handle[h]
        actuel = json.loads(n["metafield"]["value"]) if n["metafield"] else []
        if "jouet" in actuel:
            print(f"  ok      {h:45} deja present {actuel}")
            continue
        nouveau = actuel + ["jouet"]
        print(f"  {'ecrit' if ECRIRE else 'a ecrire':7} {h:45} {actuel} -> {nouveau}")
        lot.append({"ownerId": n["id"], "namespace": "fiche", "key": "offerts",
                    "type": "list.single_line_text_field", "value": json.dumps(nouveau)})

    if not ECRIRE:
        print(f"\n(--verifier, {len(lot)} ecriture(s) prevue(s), rien ecrit)")
        return 0

    if not lot:
        print("\nrien a ecrire")
        return 0

    r = gql(M_SET, {"m": lot})
    err = r["data"]["metafieldsSet"]["userErrors"]
    if err:
        raise SystemExit(f"ERREUR metafieldsSet : {err}")
    print(f"\n{len(lot)} metafield(s) ecrit(s)")

    # Relecture : chaque handle vise doit desormais porter 'jouet'.
    apres = lire()
    for h in HANDLES_METACHAMP:
        val = json.loads(apres[h]["metafield"]["value"]) if apres[h]["metafield"] else []
        assert "jouet" in val, f"ECHEC verification post-ecriture : {h} -> {val}"
    print("relu et verifie : les six fiches portent desormais 'jouet' dans fiche.offerts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
