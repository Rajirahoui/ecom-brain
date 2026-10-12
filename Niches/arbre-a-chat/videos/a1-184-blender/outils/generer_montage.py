"""Variables de montage d'une variante, tirées de plans_table (source unique des textes).

Usage : python generer_montage.py <A|B|C> <dossier>
Écrit <dossier>/variables-<x>.json, passé au rendu par `--variables`. Les textes sont échappés
(html.escape) : index.html les pose en innerHTML, une apostrophe brute casserait le JSON en attribut.
"""
import sys, json, html, pathlib
from plans_table import ACCROCHES, PLANS


def variables(x):
    v = {"accroche": html.escape(ACCROCHES[x])}
    for p in PLANS:
        if p["texte"]:
            v[p["id"]] = html.escape(p["texte"])
    return v


if __name__ == "__main__":
    x, dossier = sys.argv[1], pathlib.Path(sys.argv[2])
    dossier.mkdir(parents=True, exist_ok=True)
    (dossier / f"variables-{x}.json").write_text(json.dumps(variables(x), ensure_ascii=False, indent=1), encoding="utf-8")
