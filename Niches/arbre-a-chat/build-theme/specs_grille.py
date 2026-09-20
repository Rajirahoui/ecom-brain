#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose les metachamps de la grille Caracteristiques sur les six arbres.

La table vient de specs/grille-2026-09-20.json, jamais du code : une valeur de
fiche produit se relit, se date et se discute, un litteral perdu dans un script
ne se relit pas.

Les cles `dimensions_grille` et `entretien_grille` ne s'appellent pas
`dimensions` ni `entretien` pour ne pas ecraser `specs.dimensions`, encore lu
par les treize autres fiches.

Sourcer ~/.shopify-ecombrain.env avant.
Usage : python3 specs_grille.py --dry-run
        python3 specs_grille.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
DONNEES = RACINE / "specs" / "grille-2026-09-20.json"

# Ordre d'affichage. Le snippet le rejoue tel quel.
AXES = ("dimensions_grille", "matiere", "nb_chats", "profil_chat", "entretien_grille", "montage")
CLE_NOTE = "grille_note"

DEFINITIONS = [
    (AXES[0], "Grille : dimensions"),
    (AXES[1], "Grille : matiere"),
    (AXES[2], "Grille : nombre de chats"),
    (AXES[3], "Grille : pour quel chat"),
    (AXES[4], "Grille : entretien"),
    (AXES[5], "Grille : montage"),
    (CLE_NOTE, "Grille : ligne de source"),
]

Q_DEFS = """
mutation($d: MetafieldDefinitionInput!) {
  metafieldDefinitionCreate(definition: $d) {
    createdDefinition { id key }
    userErrors { code message }
  }
}"""

Q_PRODUIT = """
query($h: String!) {
  products(first: 1, query: $h) { nodes { id handle } }
}"""

Q_DEL = """
mutation($m: [MetafieldIdentifierInput!]!) {
  metafieldsDelete(metafields: $m) {
    deletedMetafields { key }
    userErrors { message }
  }
}"""

Q_SET = """
mutation($m: [MetafieldsSetInput!]!) {
  metafieldsSet(metafields: $m) {
    metafields { key }
    userErrors { field message }
  }
}"""


def charger():
    return json.loads(DONNEES.read_text(encoding="utf-8"))


def definir():
    """Cree les sept definitions. Une definition deja la rend TAKEN, on passe."""
    for cle, nom in DEFINITIONS:
        d = {"name": nom, "namespace": "specs", "key": cle,
             "type": "single_line_text_field", "ownerType": "PRODUCT"}
        r = gql(Q_DEFS, {"d": d})
        err = r["data"]["metafieldDefinitionCreate"]["userErrors"]
        etat = "deja la" if any(e["code"] == "TAKEN" for e in err) else ("cree" if not err else err)
        print(f"  definition specs.{cle} : {etat}")


def id_produit(handle):
    r = gql(Q_PRODUIT, {"h": f"handle:{handle}"})
    n = r["data"]["products"]["nodes"]
    if not n:
        raise SystemExit(f"produit introuvable : {handle}")
    return n[0]["id"]


def mutations(pid, fiche):
    """Les metachamps a ecrire. Seuls les axes renseignes : metafieldsSet
    refuse une valeur vide."""
    m = []
    for cle in AXES:
        champ = fiche["axes"].get(cle)
        if champ:
            m.append({"ownerId": pid, "namespace": "specs", "key": cle,
                      "type": "single_line_text_field", "value": champ["valeur"]})
    m.append({"ownerId": pid, "namespace": "specs", "key": CLE_NOTE,
              "type": "single_line_text_field", "value": fiche["note"]})
    return m


def suppressions(pid, fiche):
    """Les axes absents de la table. Sans cette passe, une valeur posee hier et
    retiree aujourd'hui resterait servie."""
    return [{"ownerId": pid, "namespace": "specs", "key": cle}
            for cle in AXES if cle not in fiche["axes"]]


def main():
    sec = "--dry-run" in sys.argv
    grille = charger()
    if not sec:
        definir()
    for handle, fiche in grille.items():
        n = len(fiche["axes"])
        if sec:
            print(f"{handle} : {n} axes")
            for cle in AXES:
                champ = fiche["axes"].get(cle)
                if champ:
                    print(f"    {cle:20} {champ['valeur']}")
            print(f"    {CLE_NOTE:20} {fiche['note']}")
            continue
        pid = id_produit(handle)
        r = gql(Q_SET, {"m": mutations(pid, fiche)})
        err = r["data"]["metafieldsSet"]["userErrors"]
        if err:
            raise SystemExit(f"{handle} : {err}")
        vides = suppressions(pid, fiche)
        efface = 0
        if vides:
            r = gql(Q_DEL, {"m": vides})
            err = r["data"]["metafieldsDelete"]["userErrors"]
            if err:
                raise SystemExit(f"{handle} : {err}")
            efface = len(r["data"]["metafieldsDelete"]["deletedMetafields"] or [])
        print(f"{handle} : {n} axes ecrits, {efface} efface(s)")


if __name__ == "__main__":
    main()
