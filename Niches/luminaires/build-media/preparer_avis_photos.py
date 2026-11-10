#!/usr/bin/env python3
"""Prepare un fichier d'avis a poser : televerse les photos, garde les champs publics.

Le fichier de travail (`avis/<produit>.json`) garde la trace de chaque avis : texte
d'origine Temu, texte avant traduction, photos en reserve. Rien de cela ne doit
partir dans le metachamp. Ce script ecrit une copie propre, ou `photo` devient
l'URL du fichier dans les Fichiers Shopify, puis on la pose avec `poser_avis.py`.

Usage :
    python3 Niches/luminaires/build-media/preparer_avis_photos.py <avis.json> <sortie.json> \\
        --prefixe avis-table-basse --alt "Table basse relevable, photo d'un acheteur" [--dry-run]
"""
import argparse
import json
import pathlib
import shutil
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from poser_sections import attendre, televerser  # noqa: E402
from swap_galet_media import gql  # noqa: E402

PUBLICS = ("texte", "note", "date", "pays", "nom", "carrousel", "verifie")

Q_URL = """
query($ids:[ID!]!){ nodes(ids:$ids){ ... on MediaImage { id image { url } } } }
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("fichier")
    ap.add_argument("sortie")
    ap.add_argument("--prefixe", required=True, help="nom des fichiers sur le CDN, sans nom de client")
    ap.add_argument("--alt", required=True)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    source = pathlib.Path(args.fichier)
    avis = json.loads(source.read_text())
    propre = []
    a_televerser = []
    for i, a in enumerate(avis, 1):
        p = {k: a[k] for k in PUBLICS if k in a}
        if a.get("photo"):
            chemin = source.parent / a["photo"]
            if not chemin.exists():
                sys.exit("Photo absente : %s" % chemin)
            a_televerser.append((len(propre), chemin, "%s-%02d%s" % (args.prefixe, i, chemin.suffix)))
        propre.append(p)

    for _, chemin, nom in a_televerser:
        print("  %s  ->  %s" % (chemin.name, nom))
    if args.dry_run:
        print(json.dumps(propre, ensure_ascii=False, indent=2))
        return

    with tempfile.TemporaryDirectory() as tmp:
        ids = []
        for idx, chemin, nom in a_televerser:
            copie = pathlib.Path(tmp) / nom
            shutil.copy(chemin, copie)
            ids.append((idx, televerser(copie, args.alt)))
    if not attendre([i for _, i in ids]):
        sys.exit("Fichiers pas prets apres 90 s : %s" % [i for _, i in ids])
    urls = {n["id"]: n["image"]["url"] for n in gql(Q_URL, {"ids": [i for _, i in ids]})["nodes"]}
    for idx, fid in ids:
        propre[idx]["photo"] = urls[fid]

    pathlib.Path(args.sortie).write_text(json.dumps(propre, ensure_ascii=False, indent=2) + "\n")
    print("ecrit : %s" % args.sortie)


if __name__ == "__main__":
    main()
