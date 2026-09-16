#!/usr/bin/env python3
"""Remet les cinq packshots sur fond blanc de Galet, un par finition.

La fiche n'en portait que trois. Les cinq viennent de applique-modulaire-v1.
Ordre final : les decors deja en place, puis les cinq packshots, puis la planche de cotes.

Usage :
    python3 Niches/luminaires/build-media/remettre_packshots_galet.py --dry-run
    python3 Niches/luminaires/build-media/remettre_packshots_galet.py
"""
import argparse
import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import (  # noqa: E402
    M_CREATE, M_DELETE, M_REORDER, PRODUCT_GID, Q_MEDIA, VAULT, envoyer, gql, nom,
)

SOURCE = VAULT / "Niches/luminaires/assets/carrousels/applique-modulaire-v1"
PACKSHOTS = [
    "12-packshot-strie-ambre.png",
    "13-packshot-strie-clair.png",
    "14-packshot-anneau-fume.png",
    "15-packshot-anneau-clair.png",
    "16-packshot-anneau-ambre.png",
]
FINITIONS = {
    "12": "Strié ambre", "13": "Strié clair", "14": "Anneau fumé",
    "15": "Anneau clair", "16": "Anneau ambre",
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    fichiers = [SOURCE / f for f in PACKSHOTS]
    absents = [f.name for f in fichiers if not f.exists()]
    if absents:
        sys.exit("Absents de %s : %s" % (SOURCE, absents))

    media = gql(Q_MEDIA, {"id": PRODUCT_GID})["product"]["media"]["nodes"]
    anciens = [m for m in media if "packshot" in nom(m)]
    cotes = [m for m in media if "dimensions" in nom(m)]
    decors = [m for m in media if m not in anciens and m not in cotes]

    print("Produit : %d visuels — %d decors gardes, %d packshots remplaces par 5, %d planche de cotes"
          % (len(media), len(decors), len(anciens), len(cotes)))
    for m in anciens:
        print("  retire   %s" % nom(m))
    for f in fichiers:
        print("  ajoute   %s  (%s)" % (f.name, FINITIONS[f.name[:2]]))
    if args.dry_run:
        return

    entrees = []
    for f in fichiers:
        entrees.append({
            "originalSource": envoyer(f), "mediaContentType": "IMAGE",
            "alt": "Applique murale en verre Estrora — finition %s sur fond blanc" % FINITIONS[f.name[:2]],
        })
        print("charge %s" % f.name)

    cree = gql(M_CREATE, {"id": PRODUCT_GID, "media": entrees})["productCreateMedia"]
    if cree["mediaUserErrors"]:
        sys.exit("productCreateMedia : %s" % cree["mediaUserErrors"])
    ids_neufs = [m["id"] for m in cree["media"]]
    print("%d packshots crees" % len(ids_neufs))

    # Shopify traite les images en asynchrone : laisser le temps au media d'exister.
    time.sleep(10)

    if anciens:
        supprime = gql(M_DELETE, {"id": PRODUCT_GID, "ids": [m["id"] for m in anciens]})["productDeleteMedia"]
        if supprime["mediaUserErrors"]:
            sys.exit("productDeleteMedia : %s" % supprime["mediaUserErrors"])
        print("%d anciens packshots supprimes" % len(supprime["deletedMediaIds"]))

    ordre = [m["id"] for m in decors] + ids_neufs + [m["id"] for m in cotes]
    moves = [{"id": mid, "newPosition": str(i)} for i, mid in enumerate(ordre)]
    reordonne = gql(M_REORDER, {"id": PRODUCT_GID, "moves": moves})["productReorderMedia"]
    if reordonne["userErrors"]:
        sys.exit("productReorderMedia : %s" % reordonne["userErrors"])
    print("ordre applique : %d decors, 5 packshots, %d planche de cotes"
          % (len(decors), len(cotes)))


if __name__ == "__main__":
    main()
