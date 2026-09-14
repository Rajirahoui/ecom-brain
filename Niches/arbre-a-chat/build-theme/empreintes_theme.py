#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Empreintes checksumMd5 de tous les fichiers d'un theme, paginees (theme.files
plafonne a 250 par page : sans pagination un audit rate la fin du theme).
Usage :
    python3 empreintes_theme.py <id theme> [sortie.json]     # releve, JSON sur stdout ou fichier
    python3 empreintes_theme.py --diff <id A> <id B>          # fichiers qui different
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

GID = "gid://shopify/OnlineStoreTheme/{}"
PAGE = """query($id: ID!, $after: String) {
  theme(id: $id) { id name role files(first: 250, after: $after) {
    pageInfo { hasNextPage endCursor }
    nodes { filename size checksumMd5 } } } }"""


def gid(brut):
    brut = str(brut)
    return brut if brut.startswith("gid://") else GID.format(brut)


def empreintes(theme_id):
    """filename -> (checksumMd5, size), tous les fichiers, toutes les pages."""
    out, cursor = {}, None
    while True:
        r = gql(PAGE, {"id": gid(theme_id), "after": cursor})
        if "errors" in r:
            raise RuntimeError(r["errors"])
        t = r["data"]["theme"]
        if t is None:
            raise RuntimeError(f"theme {theme_id} introuvable")
        f = t["files"]
        for n in f["nodes"]:
            out[n["filename"]] = (n["checksumMd5"], n["size"])
        if not f["pageInfo"]["hasNextPage"]:
            break
        cursor = f["pageInfo"]["endCursor"]
    return out


def diff(a, b):
    """(modifies, seulement dans a, seulement dans b), chaque liste triee.
    Seule l'empreinte compte, jamais la taille."""
    modifies = sorted(k for k in a if k in b and a[k][0] != b[k][0])
    return modifies, sorted(set(a) - set(b)), sorted(set(b) - set(a))


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    if argv[0] == "--diff":
        a, b = empreintes(argv[1]), empreintes(argv[2])
        m, sa, sb = diff(a, b)
        print(f"{len(a)} fichiers dans {argv[1]}, {len(b)} dans {argv[2]}")
        print(f"modifies ({len(m)}) :", *m, sep="\n  ")
        print(f"seulement dans {argv[1]} ({len(sa)}) :", *sa, sep="\n  ")
        print(f"seulement dans {argv[2]} ({len(sb)}) :", *sb, sep="\n  ")
        return 0
    e = empreintes(argv[0])
    texte = json.dumps(e, ensure_ascii=False, indent=1, sort_keys=True)
    if len(argv) > 1:
        Path(argv[1]).parent.mkdir(parents=True, exist_ok=True)
        Path(argv[1]).write_text(texte, encoding="utf-8")
        print(f"{len(e)} fichiers, ecrits dans {argv[1]}")
    else:
        print(texte)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
