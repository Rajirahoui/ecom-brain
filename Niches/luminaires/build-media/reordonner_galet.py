#!/usr/bin/env python3
"""Reordonne le carrousel Galet sans rien ajouter ni supprimer.

Ordre arrete avec Raji le 2026-09-15 : strié ambre en ouverture, puis le lit,
puis le miroir a lumieres claires, puis le salon. Le reste garde son ordre relatif.
Les packshots sur fond blanc et la planche de cotes ferment la serie.

Usage :
    python3 Niches/luminaires/build-media/reordonner_galet.py --dry-run
    python3 Niches/luminaires/build-media/reordonner_galet.py
"""
import argparse
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from swap_galet_media import M_DELETE, M_REORDER, PRODUCT_GID, Q_MEDIA, gql, nom  # noqa: E402

# Prefixes des decors, dans l'ordre voulu. Un decor absent de cette liste est
# retire de la fiche quand on passe --supprimer-absents.
# 04-tete-lit retire le 2026-09-15 : Raji lui prefere 07, ou le lit est vu en entier.
DECORS = ["05", "07", "09", "08", "03", "06", "01", "02", "10", "12", "13", "11"]
# Packshots fond blanc, une finition chacun.
PACKSHOTS = ["12-packshot", "13-packshot", "14-packshot", "15-packshot", "16-packshot"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--supprimer-absents", action="store_true",
                    help="retire de la fiche les decors absents de DECORS")
    args = ap.parse_args()

    media = gql(Q_MEDIA, {"id": PRODUCT_GID})["product"]["media"]["nodes"]
    decors = {nom(m)[:2]: m for m in media if "packshot" not in nom(m) and "dimensions" not in nom(m)}
    packshots = {p: m for m in media for p in PACKSHOTS if nom(m).startswith(p)}
    cotes = [m for m in media if "dimensions" in nom(m)]

    manquants = [k for k in DECORS if k not in decors]
    if manquants:
        sys.exit("Decors absents de la fiche : %s" % manquants)
    absents = [k for k in sorted(decors) if k not in DECORS]
    if absents and not args.supprimer_absents:
        sys.exit("Decors en trop sur la fiche : %s — relancer avec --supprimer-absents" % absents)
    if len(packshots) != len(PACKSHOTS):
        sys.exit("%d packshots trouves, %d attendus" % (len(packshots), len(PACKSHOTS)))

    ordre = [decors[k] for k in DECORS] + [packshots[p] for p in PACKSHOTS] + cotes
    for k in absents:
        print("retire  %s" % nom(decors[k]))
    for n, m in enumerate(ordre, 1):
        print("%-3d %s" % (n, nom(m)))
    if args.dry_run:
        return

    if absents:
        rep = gql(M_DELETE, {"id": PRODUCT_GID,
                             "ids": [decors[k]["id"] for k in absents]})["productDeleteMedia"]
        if rep["mediaUserErrors"]:
            sys.exit("productDeleteMedia : %s" % rep["mediaUserErrors"])
        print("%d visuel(s) supprime(s)" % len(rep["deletedMediaIds"]))

    moves = [{"id": m["id"], "newPosition": str(i)} for i, m in enumerate(ordre)]
    rep = gql(M_REORDER, {"id": PRODUCT_GID, "moves": moves})["productReorderMedia"]
    if rep["userErrors"]:
        sys.exit("productReorderMedia : %s" % rep["userErrors"])
    print("ordre applique sur %d visuels" % len(ordre))


if __name__ == "__main__":
    main()
