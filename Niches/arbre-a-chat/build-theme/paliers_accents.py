#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Accents des libelles de paliers (2026-09-17), metachamps ET source.

Le bloc formules affiche le nom et le sous-titre de chaque palier, tels qu'ils
sont ecrits dans `paliers.py` puis poses dans `fiche.paliers`. Dix libelles
etaient sans accents et partaient tels quels a l'ecran : « le griffoir du
canape », « la ou le chat griffe deja », « le coin fenetre ». Meme demarche que
`accents_metachamps.py` : on n'ajoute QUE des signes diacritiques, aucun mot
n'est ajoute, retire ni deplace.

Deux cibles, sinon la correction ne tient pas :
  - les metachamps `fiche.paliers` en ligne (effet immediat a l'ecran) ;
  - `paliers.py`, sinon la prochaine regeneration ecraserait les accents.

Usage :
    python3 paliers_accents.py            essai a blanc
    python3 paliers_accents.py --ecrire   applique
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
SOURCE = Path(__file__).parent / "paliers.py"
SAUVEGARDE = Path(__file__).parent / "backup-jouet-990-2026-09-17"

REMPL = {
    "L'arbre et le griffoir du canape": "L'arbre et le griffoir du canapé",
    "L'arbre, le griffoir et la piece d'usure": "L'arbre, le griffoir et la pièce d'usure",
    "La feuille et la souris, posees ensemble": "La feuille et la souris, posées ensemble",
    "La souris et la feuille, posees ensemble": "La souris et la feuille, posées ensemble",
    "Le coin fenetre": "Le coin fenêtre",
    "Le griffoir se pose la ou le chat griffe deja": "Le griffoir se pose là où le chat griffe déjà",
    "Le parcours et le hamac a hauteur de fenetre": "Le parcours et le hamac à hauteur de fenêtre",
    "Le trajet, sans point d'arrivee": "Le trajet, sans point d'arrivée",
    "Un point au sol, un point a hauteur d'etirement": "Un point au sol, un point à hauteur d'étirement",
    "Une place, pres de la fenetre": "Une place, près de la fenêtre",
}

LIRE = """{ products(first:250){nodes{ id handle status
  metafield(namespace:"fiche", key:"paliers"){ id namespace key type value } }}}"""
MAJ = """mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
  metafields{ key } userErrors{ field message } } }"""


def sans_accents_restants(txt):
    return [a for a in REMPL if a in txt]


def main():
    r = gql(LIRE)
    avant, lot = {}, []
    for n in r["data"]["products"]["nodes"]:
        if n["status"] != "ACTIVE" or not n["metafield"]:
            continue
        v = n["metafield"]["value"]
        touches = sans_accents_restants(v)
        if not touches:
            continue
        neuf = v
        for a, b in REMPL.items():
            neuf = neuf.replace(a, b)
        avant[n["handle"]] = v
        print(f"  {n['handle']} : {len(touches)} libelle(s) -> {touches}")
        m = n["metafield"]
        lot.append({"ownerId": n["id"], "namespace": m["namespace"], "key": m["key"],
                    "type": m["type"], "value": neuf})

    src = SOURCE.read_text()
    src_touches = sans_accents_restants(src)
    print(f"\n{len(lot)} fiche(s) a ecrire, {len(src_touches)} libelle(s) a corriger dans paliers.py")
    if not ECRIRE:
        print("Essai a blanc. Relancer avec --ecrire.")
        return
    if lot:
        SAUVEGARDE.mkdir(exist_ok=True)
        (SAUVEGARDE / "paliers-accents-avant.json").write_text(json.dumps(avant, ensure_ascii=False, indent=1))
        for i in range(0, len(lot), 25):
            rep = gql(MAJ, {"m": lot[i:i + 25]})
            err = rep["data"]["metafieldsSet"]["userErrors"]
            if err:
                raise SystemExit(f"ARRET : {err}")
        print("Metachamps ecrits.")
    if src_touches:
        for a, b in REMPL.items():
            src = src.replace(a, b)
        SOURCE.write_text(src)
        print("paliers.py corrige.")

    r2 = gql(LIRE)
    reste = []
    for n in r2["data"]["products"]["nodes"]:
        if n["status"] == "ACTIVE" and n["metafield"] and sans_accents_restants(n["metafield"]["value"]):
            reste.append(n["handle"])
    print("Relecture :", "aucun libelle sans accent" if not reste else f"ECHEC {reste}")
    if reste:
        raise SystemExit(1)


main()
