#!/usr/bin/env python3
"""Pose les deux metachamps lus par la carte produit des pages collection.

- `custom.nom_carte`  : « Nom — Type ». La carte affiche le nom en Marcellus et le
  type en petit gris. Le titre produit, lui, reste tel quel (Google Shopping).
- `custom.photo_carte` : packshot fond blanc pur, pour les produits dont la
  premiere photo est en decor ou sur fond beige. La fiche produit n'est pas touchee.

Demande de Raji du 2026-10-04 (refonte mobile des collections).

Usage :
    python3 Niches/luminaires/build-media/poser_cartes_collection.py [--dry-run]
"""
import argparse
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import gql  # noqa: E402
from poser_sections import attendre, televerser  # noqa: E402

DOSSIER = pathlib.Path(__file__).resolve().parents[1] / "assets" / "cartes-collection"

NOMS = {
    "galet-applique-murale-verre-aluminium": "Galet — Applique murale en verre",
    "trait-applique-miroir-salle-de-bain-noir": "Trait — Applique de miroir, noir mat",
    "pivot-350-applique-murale-led-orientable": "Pivot 350 — Applique LED orientable",
    "atelier-27-abat-jour-metal": "Atelier 27 — Abat-jour en métal",
    "nebuleuse-32-abat-jour-sculptural-blanc": "Nébuleuse 32 — Abat-jour sculptural",
    "nuage-abat-jour-a-deplier": "Nuage — Abat-jour à déplier",
    "waveline-suspension-lineaire-led-noire": "Waveline — Suspension LED linéaire",
    "bille-veilleuse-usb-tactile": "Bille — Veilleuse tactile USB",
    "liseuse-30-applique-murale-led-spot-lecture": "Liseuse 30 — Applique à spot de lecture",
    "silex-30-applique-murale-pierre-noyer": "Silex 30 — Applique pierre et noyer",
    "coupole-lampe-a-poser-verre-laiton": "Coupole — Lampe à poser, verre et laiton",
    "colonne-183-lampadaire-led-variation": "Colonne 183 — Lampadaire LED",
    "halo-lampe-de-table-champignon-sans-fil": "Halo — Lampe sans fil, rouge",
    "fuseau-lampe-de-table-conique-sans-fil": "Fuseau — Lampe sans fil, noire",
    "epingle-55-applique-murale-double-tube-55-cm": "Épingle 55 — Applique LED double tube",
    "macaron-suspension-deux-coques": "Macaron — Suspension à deux coques",
}

# Fichier local a televerser, ou rang d'un media deja dans la galerie du produit.
PHOTOS = {
    "trait-applique-miroir-salle-de-bain-noir": ("carte-trait.png", "Applique de miroir Trait noir mat sur fond blanc"),
    "pivot-350-applique-murale-led-orientable": ("carte-pivot-350.png", "Applique murale Pivot 350 sur fond blanc"),
    "nebuleuse-32-abat-jour-sculptural-blanc": ("carte-nebuleuse-32.png", "Abat-jour Nébuleuse 32 blanc sur fond blanc"),
    "galet-applique-murale-verre-aluminium": 12,  # packshot de la variante « Strié ambre »
}

DEFINITIONS = [
    {"name": "Nom de carte (collection)", "namespace": "custom", "key": "nom_carte",
     "type": "single_line_text_field", "ownerType": "PRODUCT",
     "description": "« Nom — Type », affiché par la carte produit des collections."},
    {"name": "Photo de carte (collection)", "namespace": "custom", "key": "photo_carte",
     "type": "file_reference", "ownerType": "PRODUCT",
     "description": "Packshot fond blanc pour la carte produit des collections.",
     "validations": [{"name": "file_type_options", "value": "[\"Image\"]"}]},
]

Q_DEFS = """{ metafieldDefinitions(first:100, ownerType:PRODUCT, namespace:"custom"){ nodes{ key } } }"""
M_DEF = """
mutation($d:MetafieldDefinitionInput!){ metafieldDefinitionCreate(definition:$d){
  createdDefinition{ key } userErrors{ field message } } }
"""
Q_PRODUIT = """
query($h:String!){ productByHandle(handle:$h){ id title media(first:30){ nodes{ id } } } }
"""
M_SET = """
mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
  metafields{ key } userErrors{ field message } } }
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    existantes = {n["key"] for n in gql(Q_DEFS)["metafieldDefinitions"]["nodes"]}
    for d in DEFINITIONS:
        if d["key"] in existantes:
            print("definition deja la : custom.%s" % d["key"])
            continue
        print("definition a creer : custom.%s" % d["key"])
        if not args.dry_run:
            rep = gql(M_DEF, {"d": d})["metafieldDefinitionCreate"]
            if rep["userErrors"]:
                sys.exit("metafieldDefinitionCreate : %s" % rep["userErrors"])

    produits = {}
    for h in NOMS:
        p = gql(Q_PRODUIT, {"h": h})["productByHandle"]
        if not p:
            sys.exit("Produit introuvable : %s" % h)
        produits[h] = p

    champs = [{"ownerId": produits[h]["id"], "namespace": "custom", "key": "nom_carte",
               "type": "single_line_text_field", "value": nom} for h, nom in NOMS.items()]

    a_attendre = []
    for h, source in PHOTOS.items():
        if isinstance(source, int):
            fichier_id = produits[h]["media"]["nodes"][source]["id"]
            print("%s ← media n° %d de la galerie (%s)" % (h, source, fichier_id))
        else:
            nom, alt = source
            chemin = DOSSIER / nom
            if not chemin.exists():
                sys.exit("Fichier absent : %s" % chemin)
            print("%s ← %s" % (h, chemin.name))
            if args.dry_run:
                continue
            fichier_id = televerser(chemin, alt)
            a_attendre.append(fichier_id)
        champs.append({"ownerId": produits[h]["id"], "namespace": "custom", "key": "photo_carte",
                       "type": "file_reference", "value": fichier_id})

    for c in champs:
        if c["key"] == "nom_carte":
            print("  nom_carte : %s" % c["value"])
    if args.dry_run:
        return

    if a_attendre and not attendre(a_attendre):
        sys.exit("Fichiers pas prets apres 90 s : %s" % a_attendre)

    for i in range(0, len(champs), 25):
        rep = gql(M_SET, {"m": champs[i:i + 25]})["metafieldsSet"]
        if rep["userErrors"]:
            sys.exit("metafieldsSet : %s" % rep["userErrors"])
    print("metachamps poses : %d" % len(champs))


if __name__ == "__main__":
    main()
