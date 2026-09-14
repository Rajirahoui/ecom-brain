#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pousse des fichiers de theme vers la boutique par themeFilesUpsert.

`build_assemble.py` est hors service : il lit `theme_out/*.html` dans un
scratchpad de session morte. Les sections se patchent donc directement dans
`sections/` (verifiees byte-identiques au live le 2026-08-30) et se poussent
ici.

Usage :
    python3 push_sections.py sections/                 # tout le dossier, theme EN LIGNE
    python3 push_sections.py --theme=199333577087 sections/ch-fiche.liquid   # theme d'apercu
    python3 push_sections.py sections/ch-fiche.liquid  # un fichier
    python3 push_sections.py --dry-run sections/
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402  helper existant du build
from garde_gmc import fichiers_interdits  # noqa: E402  refuse formules et bump vers un theme GMC minimal

RACINE = Path(__file__).parent
MUTATION = """
mutation($id: ID!, $files: [OnlineStoreThemeFilesUpsertFileInput!]!) {
  themeFilesUpsert(themeId: $id, files: $files) {
    upsertedThemeFiles { filename }
    userErrors { filename message }
  }
}"""


def theme_principal():
    r = gql("{ themes(first:1, roles:[MAIN]) { nodes { id name } } }")
    n = r["data"]["themes"]["nodes"][0]
    print(f"theme : {n['name']}  {n['id']}")
    return n["id"], n["name"]


def nom_distant(p: Path):
    """Chemin tel que le theme l'attend : sections/x.liquid, snippets/y.liquid."""
    parties = p.parts
    for dossier in ("sections", "snippets", "layout", "templates", "assets"):
        if dossier in parties:
            return "/".join(parties[parties.index(dossier):])
    return f"sections/{p.name}"


def theme_cible():
    """Le theme vise par --theme=<gid ou id>, sinon le theme MAIN. Rend (id, nom)."""
    for a in sys.argv[1:]:
        if a.startswith("--theme="):
            v = a.split("=", 1)[1]
            gid = v if v.startswith("gid://") else f"gid://shopify/OnlineStoreTheme/{v}"
            r = gql("query($id:ID!){ theme(id:$id){ id name role } }", {"id": gid})
            n = r["data"]["theme"]
            assert n["role"] != "MAIN", "refus : --theme vise le theme en ligne"
            print(f"theme : {n['name']}  {n['id']}  ({n['role']})")
            return n["id"], n["name"]
    return theme_principal()


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    dry = "--dry-run" in sys.argv
    if not args:
        print(__doc__)
        return 2

    fichiers = []
    for a in args:
        p = (RACINE / a) if not Path(a).is_absolute() else Path(a)
        if p.is_dir():
            # les sections et snippets sont en .liquid, les templates en .json
            fichiers += sorted(list(p.glob("*.liquid")) + list(p.glob("*.json")))
        else:
            fichiers.append(p)

    manquants = [f for f in fichiers if not f.exists()]
    if manquants:
        print("introuvables :", [str(m) for m in manquants])
        return 2

    payload = [{"filename": nom_distant(f),
                "body": {"type": "TEXT", "value": f.read_text(encoding="utf-8")}}
               for f in fichiers]

    print(f"{len(payload)} fichier(s) :")
    for p in payload:
        print(f"  {p['filename']:44} {len(p['body']['value']):>7} octets")
    if dry:
        print("\nmode simulation, rien pousse")
        return 0

    tid, nom = theme_cible()
    interdits = fichiers_interdits(nom, [(p["filename"], p["body"]["value"]) for p in payload])
    if interdits and "--forcer" not in sys.argv:
        print(f"ARRET : le theme {nom!r} est un theme GMC minimal, ces fichiers y remettraient "
              f"formules ou bump : {interdits}. Relire garde_gmc.py, ou --forcer en connaissance de cause.")
        return 1
    echecs, pousses = [], 0
    for i in range(0, len(payload), 10):        # l'API plafonne le lot
        lot = payload[i:i + 10]
        r = gql(MUTATION, {"id": tid, "files": lot})
        if "errors" in r:
            echecs.append(str(r["errors"]))
            continue
        d = r["data"]["themeFilesUpsert"]
        pousses += len(d["upsertedThemeFiles"])
        echecs += [f"{e['filename']} : {e['message']}" for e in d["userErrors"]]

    print(f"\n{pousses} fichier(s) pousse(s)")
    if echecs:
        print("ERREURS :")
        for e in echecs:
            print("  " + e)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
