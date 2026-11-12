"""Préfixe un CSS de maquette par une portée (.tb) pour l'isoler du thème hôte.

body et html deviennent la portée elle-même, * devient « portée, portée * »,
:root et les @keyframes restent tels quels, les @media sont traités récursivement.
"""
from __future__ import annotations

import re

COMMENTAIRE = re.compile(r"/\*.*?\*/", re.S)


def _prefixe_selecteur(sel: str, scope: str) -> str:
    sel = sel.strip()
    if not sel:
        return sel
    if sel in (":root",):
        return sel
    if sel in ("html", "body", "html,body"):
        return scope
    if sel == "*":
        return f"{scope},{scope} *"
    if sel.startswith("*"):
        return f"{scope} {sel}"
    for racine in ("html ", "body "):
        if sel.startswith(racine):
            return f"{scope} {sel[len(racine):].strip()}"
    return f"{scope} {sel}"


def _blocs(css: str):
    """Découpe au premier niveau : renvoie (prelude, corps) pour chaque bloc {...}."""
    i, n = 0, len(css)
    while i < n:
        j = css.find("{", i)
        if j == -1:
            return
        prelude = css[i:j].strip()
        prof, k = 1, j + 1
        while k < n and prof:
            if css[k] == "{":
                prof += 1
            elif css[k] == "}":
                prof -= 1
            k += 1
        yield prelude, css[j + 1:k - 1]
        i = k


def prefix_css(css: str, scope: str = ".tb") -> str:
    css = COMMENTAIRE.sub("", css)
    sortie = []
    for prelude, corps in _blocs(css):
        if prelude.startswith("@media") or prelude.startswith("@supports"):
            sortie.append(f"{prelude}{{{prefix_css(corps, scope)}}}")
        elif prelude.startswith("@"):
            sortie.append(f"{prelude}{{{corps}}}")
        else:
            sels = [_prefixe_selecteur(s, scope) for s in prelude.split(",")]
            # « html,body » éclaté en deux sélecteurs : dédoublonner la portée
            vus, propres = set(), []
            for s in sels:
                if s and s not in vus:
                    vus.add(s)
                    propres.append(s)
            sortie.append(f"{','.join(propres)}{{{corps.strip()}}}")
    return "\n".join(sortie)
