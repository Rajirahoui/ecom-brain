#!/usr/bin/env python3
"""Ajoute des visuels a une fiche produit Estrora, puis applique un ordre.

Les visuels deja en place sont conserves. L'ordre final est donne par ORDRE :
chaque entree est un fragment de nom de fichier, cherche d'abord dans les
nouveaux fichiers, sinon dans les visuels deja sur la fiche.

Usage :
    python3 Niches/luminaires/build-media/ajouter_media.py <handle> <dossier> [--dry-run]
"""
import argparse
import pathlib
import sys
import time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import M_CREATE, M_REORDER, envoyer, gql, nom  # noqa: E402
from retirer_media import Q_PRODUIT  # noqa: E402

# Ordre par defaut : celui du carrousel Atelier 27, arrete le 2026-09-15.
# Passer --ordre pour un autre produit.
ORDRE = [
    "01-cover-fond-blanc",              # packshot d'ouverture, fond blanc
    "01-table-montpellier",             # les cinq decors neufs
    "02-repas-maison-lyon",
    "03-cuisine-paris-meslay",
    "04-bureau-famille-paris",
    "05-cuisine-table-nantes",
    "02-bauhaus-parisien",              # les decors deja en place
    "03-escalier-georgien",
    "07-bistrot-fifties",
    "04-atelier-verriere",
    "01-salle-manger-new-forest",
    "09-neuf-coloris",                  # la palette, fond neutre
    "06-contenu-colis",                 # ce que contient la boite
    "07-cotes-fil-et-abat-jour",        # les cotes reelles
    "10-dimensions",                    # ancienne planche, cote 27 cm
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("handle")
    ap.add_argument("dossier", help="dossier de PNG, ou un fichier PNG unique")
    ap.add_argument("--sauf", nargs="+", default=[],
                    help="fragments de noms a NE PAS televerser")
    ap.add_argument("--ordre", nargs="+", default=None,
                    help="fragments de noms, dans l'ordre voulu ; defaut : ORDRE du script")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    ordre_voulu = args.ordre or ORDRE

    source = pathlib.Path(args.dossier)
    if source.is_file():
        fichiers = [source]
    else:
        fichiers = sorted(source.glob("*.png"))
    if args.sauf:
        fichiers = [f for f in fichiers if not any(s in f.name for s in args.sauf)]
    if not fichiers:
        sys.exit("Aucun PNG dans %s" % source)

    produit = gql(Q_PRODUIT, {"handle": args.handle})["productByHandle"]
    if not produit:
        sys.exit("Produit introuvable : %s" % args.handle)
    media = produit["media"]["nodes"]

    print("%s — %d visuels en place, %d ajoutes" % (produit["title"], len(media), len(fichiers)))
    for f in fichiers:
        print("  ajoute %s" % f.name)
    if args.dry_run:
        apercu = [f.name for f in fichiers] + [nom(m) for m in media]
        for n, frag in enumerate(ordre_voulu, 1):
            trouve = next((x for x in apercu if frag in x), "MANQUANT")
            print("%-3d %s" % (n, trouve))
        return

    entrees = [{"originalSource": envoyer(f), "mediaContentType": "IMAGE",
                "alt": "%s — %s" % (produit["title"], f.stem)} for f in fichiers]
    for f in fichiers:
        print("charge %s" % f.name)

    cree = gql(M_CREATE, {"id": produit["id"], "media": entrees})["productCreateMedia"]
    if cree["mediaUserErrors"]:
        sys.exit("productCreateMedia : %s" % cree["mediaUserErrors"])
    print("%d visuels crees" % len(cree["media"]))

    # Shopify traite les images en asynchrone : laisser le temps au media d'exister.
    time.sleep(12)

    media = gql(Q_PRODUIT, {"handle": args.handle})["productByHandle"]["media"]["nodes"]
    ordre, restants = [], list(media)
    for frag in ordre_voulu:
        trouve = next((m for m in restants if frag in nom(m)), None)
        if not trouve:
            print("  ATTENTION : rien ne correspond a %s" % frag)
            continue
        ordre.append(trouve)
        restants.remove(trouve)
    ordre += restants  # tout visuel non prevu par l'ordre ferme la serie

    moves = [{"id": m["id"], "newPosition": str(i)} for i, m in enumerate(ordre)]
    rep = gql(M_REORDER, {"id": produit["id"], "moves": moves})["productReorderMedia"]
    if rep["userErrors"]:
        sys.exit("productReorderMedia : %s" % rep["userErrors"])
    for n, m in enumerate(ordre, 1):
        print("%-3d %s" % (n, nom(m)))


if __name__ == "__main__":
    main()
