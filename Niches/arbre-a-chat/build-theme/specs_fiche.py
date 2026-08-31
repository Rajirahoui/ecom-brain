#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Metafields specs.* : cotes et matieres des fiches produit.

  python3 specs_fiche.py --definitions   cree les definitions specs.dimensions et specs.matieres
  python3 specs_fiche.py --ecrire        pousse specs_contenu.json sur les produits
  python3 specs_fiche.py --lire          relit ce qui est en place, produit par produit

Regle de la niche : un champ non releve reste vide. Un metafield vide fait
disparaitre son accordeon, il ne le remplit jamais d'une valeur devinee.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
CONTENU = RACINE / "specs_contenu.json"

DEFINITIONS = [
    ("dimensions", "Dimensions annoncees par le fabricant", "multi_line_text_field",
     "Cotes telles que publiees par le fabricant, avec leur asterisque tant qu'elles ne sont pas verifiees sur piece."),
    ("matieres", "Matieres et entretien", "multi_line_text_field",
     "Matieres et consignes d'entretien relevees chez le fabricant, suivies de la source du releve."),
]

M_DEF = """
mutation($d: MetafieldDefinitionInput!) {
  metafieldDefinitionCreate(definition: $d) {
    createdDefinition { id key }
    userErrors { field message code }
  }
}"""

M_SET = """
mutation($m: [MetafieldsSetInput!]!) {
  metafieldsSet(metafields: $m) {
    metafields { key namespace }
    userErrors { field message }
  }
}"""


def definitions():
    for key, nom, typ, desc in DEFINITIONS:
        r = gql(M_DEF, {"d": {"name": nom, "namespace": "specs", "key": key,
                              "description": desc, "type": typ, "ownerType": "PRODUCT"}})
        d = r["data"]["metafieldDefinitionCreate"]
        errs = [e for e in d["userErrors"] if e.get("code") != "TAKEN"]
        print(f"  ERREUR {key} : {errs}" if errs else f"  ok {key}")


def ids_par_handle():
    q = """{ products(first: 50) { nodes { id handle } } }"""
    return {n["handle"]: n["id"] for n in gql(q)["data"]["products"]["nodes"]}


def ecrire():
    contenu = json.loads(CONTENU.read_text(encoding="utf-8"))
    ids = ids_par_handle()
    lot = []
    for handle, champs in contenu.items():
        if handle not in ids:
            print(f"  INCONNU {handle}")
            continue
        for key in ("dimensions", "matieres"):
            valeur = (champs.get(key) or "").strip()
            if valeur:
                lot.append({"ownerId": ids[handle], "namespace": "specs", "key": key,
                            "type": "multi_line_text_field", "value": valeur})
    for i in range(0, len(lot), 25):
        d = gql(M_SET, {"m": lot[i:i + 25]})["data"]["metafieldsSet"]
        if d["userErrors"]:
            print(f"  ERREURS {d['userErrors']}")
        print(f"  {len(d['metafields'])} metafield(s) ecrit(s)")


def lire():
    q = """{ products(first: 50) { nodes { handle status templateSuffix
      metafields(first: 10, namespace: "specs") { nodes { key } } } } }"""
    for n in gql(q)["data"]["products"]["nodes"]:
        cles = sorted(m["key"] for m in n["metafields"]["nodes"])
        print(f"{n['handle'][:44]:45} {n['status']:7} {str(n['templateSuffix']):12} {cles}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--definitions" in a:
        definitions()
    if "--ecrire" in a:
        ecrire()
    if "--lire" in a or not a:
        lire()
