#!/usr/bin/env python3
"""Cree la fiche produit « Macaron » en brouillon, avec ses six modeles.

Brouillon par defaut : l'invariant Shopify du vault veut qu'un produit neuf reste
en DRAFT jusqu'au SHIP GATE. Le prix est laisse a 0,00 EUR comme les sept autres
fiches du magasin ; c'est un point ouvert, pas un oubli.

Usage :
    python3 Niches/luminaires/build-media/creer_macaron.py [--dry-run]
"""
import argparse
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import gql  # noqa: E402

HANDLE = "macaron-suspension-deux-coques"
TITRE = "Macaron — Suspension à deux coques, six modèles"

MODELES = [
    ("Moutarde et rose", "18 × 24 cm"),
    ("Rose et marine", "18 × 24 cm"),
    ("Anthracite et marine", "22 × 22 cm"),
    ("Rose et vert menthe", "22 × 22 cm"),
    ("Bleu ciel et jaune", "29 × 28 cm"),
    ("Bleu ciel et orange", "29 × 28 cm"),
]

DESCRIPTION = """<p>Deux coques posées l'une sur l'autre, séparées par un disque clair. La coque haute
contient la lumière, la coque basse l'ouvre vers la table. De loin, une forme simple ; de près,
deux couleurs franches qui se répondent.</p>

<h3>Six modèles, trois tailles</h3>
<p>Moutarde et rose, Rose et marine, Anthracite et marine, Rose et vert menthe, Bleu ciel et jaune,
Bleu ciel et orange. Les deux premiers mesurent 18 cm de large sur 24 cm de haut, les deux suivants
22 × 22 cm, les deux derniers 29 × 28 cm. Ces cotes sont lues sur les planches du fabricant.</p>

<h3>Ce que contient le colis</h3>
<p>La suspension montée, son câble textile noir de 150 cm et son cache-fil de 14 cm.
<strong>L'ampoule n'est pas fournie</strong> : la douille est une E27 à vis, standard.
La hauteur du câble se règle à la pose.</p>

<h3>Matière</h3>
<p>Coques en acrylique sur monture fer, finition mate à l'extérieur, claire à l'intérieur pour
renvoyer la lumière. Tension 90 à 260 V. Montage à faire soi-même, raccordement au plafond.</p>

<h3>Ce que cette fiche ne dit pas encore</h3>
<p>Le fabricant n'annonce ni le poids, ni l'indice de protection, ni une durée de vie. La variation
d'intensité dépend de l'ampoule et de l'interrupteur que vous choisirez, pas de la suspension.
Nous n'avancerons ces chiffres qu'une fois mesurés.</p>"""

M_CREER = """
mutation($p:ProductCreateInput!){ productCreate(product:$p){
  product{ id handle title status options{ name optionValues{ name } } }
  userErrors{ field message } } }
"""

M_VARIANTES = """
mutation($id:ID!,$v:[ProductVariantsBulkInput!]!){
  productVariantsBulkCreate(productId:$id, variants:$v, strategy: REMOVE_STANDALONE_VARIANT){
    productVariants{ id title } userErrors{ field message } } }
"""

Q_EXISTE = """query($h:String!){ productByHandle(handle:$h){ id handle status } }"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    deja = gql(Q_EXISTE, {"h": HANDLE})["productByHandle"]
    if deja:
        sys.exit("Le produit existe deja : %s (%s)" % (deja["handle"], deja["status"]))

    print("%s" % TITRE)
    print("  handle : %s" % HANDLE)
    print("  statut : DRAFT")
    for nom, cotes in MODELES:
        print("  modele : %-24s %s" % (nom, cotes))
    if args.dry_run:
        return

    entree = {
        "handle": HANDLE,
        "title": TITRE,
        "descriptionHtml": DESCRIPTION,
        "vendor": "Estrora",
        "productType": "Suspension",
        "status": "DRAFT",
        "tags": ["suspension", "macaron", "couleur", "salle a manger", "cuisine", "salon"],
        "productOptions": [{
            "name": "Modèle",
            "values": [{"name": nom} for nom, _ in MODELES],
        }],
    }
    rep = gql(M_CREER, {"p": entree})["productCreate"]
    if rep["userErrors"]:
        sys.exit("productCreate : %s" % rep["userErrors"])
    produit = rep["product"]
    print("cree : %s (%s)" % (produit["handle"], produit["id"]))

    variantes = [{
        "optionValues": [{"optionName": "Modèle", "name": nom}],
        "price": "0.00",
        "inventoryItem": {"tracked": False},
    } for nom, _ in MODELES]
    rep = gql(M_VARIANTES, {"id": produit["id"], "v": variantes})["productVariantsBulkCreate"]
    if rep["userErrors"]:
        sys.exit("productVariantsBulkCreate : %s" % rep["userErrors"])
    print("variantes : %s" % [v["title"] for v in rep["productVariants"]])


if __name__ == "__main__":
    main()
