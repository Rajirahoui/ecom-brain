#!/usr/bin/env python3
"""Pousse un fichier local dans le theme Shopify publie, ou relit un fichier du theme.

Usage :
    python3 Niches/luminaires/build-theme/push_theme_file.py --lire layout/theme.liquid
    python3 Niches/luminaires/build-theme/push_theme_file.py --ecrire snippets/x.liquid <chemin_local> [--dry-run]
    ... --theme 208991322442   vise un autre theme que le theme publie (copie de travail)
"""
import argparse
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "build-media"))
from swap_galet_media import gql  # noqa: E402

THEME = "gid://shopify/OnlineStoreTheme/210343100746"  # « Estrora — DA table basse (copie de travail) », role MAIN depuis le 2026-10-22

Q_LIRE = """
query($id:ID!,$f:[String!]){ theme(id:$id){ name files(first:5, filenames:$f){ nodes{
  filename body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }
"""

M_ECRIRE = """
mutation($id:ID!,$files:[OnlineStoreThemeFilesUpsertFileInput!]!){
  themeFilesUpsert(themeId:$id, files:$files){
    upsertedThemeFiles{ filename }
    userErrors{ filename message }
  } }
"""


def lire(chemin, theme=THEME):
    d = gql(Q_LIRE, {"id": theme, "f": [chemin]})["theme"]
    noeuds = d["files"]["nodes"]
    if not noeuds:
        sys.exit("Absent du theme : %s" % chemin)
    return noeuds[0]["body"]["content"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lire")
    ap.add_argument("--ecrire", nargs=2, metavar=("CHEMIN_THEME", "FICHIER_LOCAL"))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--theme", help="id du theme vise (defaut : le theme publie)")
    args = ap.parse_args()
    theme = THEME
    if args.theme:
        theme = args.theme if args.theme.startswith("gid://") else "gid://shopify/OnlineStoreTheme/" + args.theme

    if args.lire:
        sys.stdout.write(lire(args.lire, theme))
        return

    if not args.ecrire:
        sys.exit("Rien a faire : passer --lire ou --ecrire.")

    cible, source = args.ecrire
    contenu = pathlib.Path(source).read_text()
    print("%s ← %s (%d caracteres)%s" % (cible, source, len(contenu), "" if theme == THEME else " [theme " + theme.rsplit("/", 1)[1] + "]"))
    if args.dry_run:
        return

    rep = gql(M_ECRIRE, {"id": theme, "files": [{"filename": cible, "body": {"type": "TEXT", "value": contenu}}]})
    rep = rep["themeFilesUpsert"]
    if rep["userErrors"]:
        sys.exit("themeFilesUpsert : %s" % rep["userErrors"])
    print("ecrit : %s" % [f["filename"] for f in rep["upsertedThemeFiles"]])


if __name__ == "__main__":
    main()
