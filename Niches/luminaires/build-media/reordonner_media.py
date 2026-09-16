#!/usr/bin/env python3
"""Reordonne le carrousel d'une fiche produit Estrora, sans rien ajouter ni supprimer.

L'ordre est donne en arguments : des fragments de nom de fichier, dans l'ordre voulu.
Tout visuel non nomme ferme la serie, dans son ordre actuel.

Usage :
    python3 Niches/luminaires/build-media/reordonner_media.py <handle> <frag> [<frag> ...] [--dry-run]
"""
import argparse
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import M_REORDER, gql, nom  # noqa: E402
from retirer_media import Q_PRODUIT  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("handle")
    ap.add_argument("fragments", nargs="+")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    produit = gql(Q_PRODUIT, {"handle": args.handle})["productByHandle"]
    if not produit:
        sys.exit("Produit introuvable : %s" % args.handle)
    media = produit["media"]["nodes"]

    ordre, restants = [], list(media)
    for frag in args.fragments:
        trouve = next((m for m in restants if frag in nom(m)), None)
        if not trouve:
            sys.exit("Rien ne correspond a : %s" % frag)
        ordre.append(trouve)
        restants.remove(trouve)
    ordre += restants

    for n, m in enumerate(ordre, 1):
        print("%-3d %s" % (n, nom(m)))
    if args.dry_run:
        return

    moves = [{"id": m["id"], "newPosition": str(i)} for i, m in enumerate(ordre)]
    rep = gql(M_REORDER, {"id": produit["id"], "moves": moves})["productReorderMedia"]
    if rep["userErrors"]:
        sys.exit("productReorderMedia : %s" % rep["userErrors"])
    print("ordre applique sur %d visuels" % len(ordre))


if __name__ == "__main__":
    main()
