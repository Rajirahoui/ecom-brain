#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Metafields de fiche produit : definitions et ecriture du contenu.

  python3 metafields_fiche.py --definitions   cree les 5 definitions fiche.*
  python3 metafields_fiche.py --ecrire        pousse fiche_contenu.json sur les produits
  python3 metafields_fiche.py --lire          relit ce qui est en place, produit par produit
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
CONTENU = RACINE / "fiche_contenu.json"

DEFINITIONS = [
    ("benefices", "Benefices", "multi_line_text_field",
     "Trois a cinq lignes, format « Promesse : preuve ». Rendu en gras puis texte."),
    ("offerts", "Offerts dans le carton", "list.single_line_text_field",
     "Cles parmi sangle, guide, jouet."),
    ("formules", "Formules proposees", "list.product_reference",
     "Les bundles proposes sur cette fiche. Le produit lui-meme est toujours la premiere formule."),
    ("formule_reco", "Formule recommandee", "product_reference",
     "Celle qui porte le badge NOTRE RECOMMANDATION."),
    ("formule_note", "Note sous les formules", "single_line_text_field",
     "Ligne grise sous le selecteur. Optionnelle."),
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
        r = gql(M_DEF, {"d": {"name": nom, "namespace": "fiche", "key": key,
                              "description": desc, "type": typ, "ownerType": "PRODUCT"}})
        d = r["data"]["metafieldDefinitionCreate"]
        errs = [e for e in d["userErrors"] if e.get("code") != "TAKEN"]
        if errs:
            print(f"  ERREUR {key} : {errs}")
        else:
            print(f"  ok {key}")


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
        oid = ids[handle]
        if champs.get("benefices"):
            lot.append({"ownerId": oid, "namespace": "fiche", "key": "benefices",
                        "type": "multi_line_text_field", "value": "\n".join(champs["benefices"])})
        if champs.get("offerts"):
            lot.append({"ownerId": oid, "namespace": "fiche", "key": "offerts",
                        "type": "list.single_line_text_field", "value": json.dumps(champs["offerts"])})
        if champs.get("formules"):
            for h in champs["formules"]:
                if h not in ids:
                    print(f"  FORMULE INCONNUE {handle} -> {h}")
            refs = [ids[h] for h in champs["formules"] if h in ids]
            lot.append({"ownerId": oid, "namespace": "fiche", "key": "formules",
                        "type": "list.product_reference", "value": json.dumps(refs)})
        if champs.get("formule_reco"):
            if champs["formule_reco"] not in ids:
                print(f"  RECO INCONNUE {handle} -> {champs['formule_reco']}")
            else:
                lot.append({"ownerId": oid, "namespace": "fiche", "key": "formule_reco",
                            "type": "product_reference", "value": ids[champs["formule_reco"]]})
        if champs.get("formule_note"):
            lot.append({"ownerId": oid, "namespace": "fiche", "key": "formule_note",
                        "type": "single_line_text_field", "value": champs["formule_note"]})
    for i in range(0, len(lot), 25):
        r = gql(M_SET, {"m": lot[i:i + 25]})
        d = r["data"]["metafieldsSet"]
        if d["userErrors"]:
            print(f"  ERREURS {d['userErrors']}")
        print(f"  {len(d['metafields'])} metafield(s) ecrit(s)")


def lire():
    q = """{ products(first: 50) { nodes { handle status
      metafields(first: 10, namespace: "fiche") { nodes { key value } } } } }"""
    for n in gql(q)["data"]["products"]["nodes"]:
        mf = {m["key"]: m["value"] for m in n["metafields"]["nodes"]}
        print(f"{n['handle'][:44]:45} {n['status']:7} {sorted(mf)}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--definitions" in a:
        definitions()
    if "--ecrire" in a:
        ecrire()
    if "--lire" in a or not a:
        lire()
