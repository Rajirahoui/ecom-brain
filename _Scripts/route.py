#!/usr/bin/env python3
"""Routeur du vault — lit les tables de 00_CERVEAU_MERE/00_Orchestrateur.md § 3
et rend la ligne de route qui correspond a une demande.

Source de verite UNIQUE : le bloc <!-- ROUTES:START --> ... <!-- ROUTES:END -->
de 00_Orchestrateur.md. Ajouter une route = ajouter une ligne la-bas. Ce script
ne connait aucune route en dur.

Usages
    python3 _Scripts/route.py --lint              verifie que les tables parsent
    python3 _Scripts/route.py --test "ma phrase"  montre ou ca route
    python3 _Scripts/route.py --hook              lit le JSON du hook sur stdin

Hook (a poser par Raji dans .claude/settings.json) :
    "hooks": {"UserPromptSubmit": [{"hooks": [{"type": "command",
      "command": "python3 \"$CLAUDE_PROJECT_DIR/_Scripts/route.py\" --hook"}]}]}
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SOURCE = RACINE / "00_CERVEAU_MERE" / "00_Orchestrateur.md"

DEBUT = "<!-- ROUTES:START -->"
FIN = "<!-- ROUTES:END -->"

# Un mot-cle plus court que ca matcherait n'importe quoi.
LONGUEUR_MIN = 3
# Au-dela, on noie la reponse au lieu de la router.
MAX_ROUTES = 3

MODES = {"3A": "OPERATIONNEL", "3B": "INTELLIGENCE", "3C": "ATELIER", "3D": "ETUDES"}

PRE_VOL = (
    "construire ce qui n'existe pas -> `superpowers:brainstorming` "
    "(design approuve AVANT d'ecrire) · "
    "\"ca marche pas\" -> `superpowers:systematic-debugging` · "
    "avant de dire \"c'est fait\" -> `superpowers:verification-before-completion`"
)


@dataclass
class Route:
    mode: str
    signaux: list[str]
    pilote: str
    skills: str
    gate: str
    etape: str = ""
    _match: str = field(default="", repr=False)


def sans_accent(texte: str) -> str:
    decompose = unicodedata.normalize("NFD", texte)
    return "".join(c for c in decompose if unicodedata.category(c) != "Mn")


def normaliser(texte: str) -> str:
    texte = sans_accent(texte.lower())
    # Les apostrophes typographiques et les tirets longs cassent les matchs.
    for source, cible in (("’", "'"), ("‘", "'"), ("–", "-"), ("—", "-")):
        texte = texte.replace(source, cible)
    return texte


def _cellules(ligne: str) -> list[str]:
    return [c.strip() for c in ligne.strip().strip("|").split("|")]


def _signaux(cellule: str) -> list[str]:
    """Colonne 1 : des mots-cles en backticks, separes par des points medians."""
    mots = re.findall(r"`([^`]+)`", cellule)
    return [normaliser(m) for m in mots if len(m) >= LONGUEUR_MIN]


def charger_routes(chemin: Path | None = None) -> list[Route]:
    chemin = chemin or SOURCE
    texte = chemin.read_text(encoding="utf-8")
    if DEBUT not in texte or FIN not in texte:
        raise SystemExit(f"balises {DEBUT}/{FIN} absentes de {chemin}")
    bloc = texte.split(DEBUT, 1)[1].split(FIN, 1)[0]

    routes: list[Route] = []
    mode = ""
    entetes: list[str] = []

    for ligne in bloc.splitlines():
        titre = re.match(r"^###\s+(3[A-D])\.", ligne)
        if titre:
            mode = MODES[titre.group(1)]
            entetes = []
            continue
        if not ligne.lstrip().startswith("|") or not mode:
            continue
        cellules = _cellules(ligne)
        if not entetes:
            entetes = [normaliser(c) for c in cellules]
            continue
        if all(set(c) <= set("-: ") for c in cellules):  # ligne de separation
            continue
        if len(cellules) != len(entetes):
            continue

        champs = dict(zip(entetes, cellules))
        signaux = _signaux(cellules[0])
        if not signaux:
            continue
        routes.append(Route(
            mode=mode,
            signaux=signaux,
            etape=champs.get("etape", "") or champs.get("operation", ""),
            pilote=champs.get("pilote", ""),
            skills=champs.get("skills exacts", ""),
            gate=champs.get("gate", ""),
        ))
    return routes


def router(demande: str, routes: list[Route] | None = None) -> list[Route]:
    """Rend les routes dont un mot-cle apparait dans la demande, mieux d'abord."""
    if not demande or not demande.strip():
        return []
    routes = routes if routes is not None else charger_routes()
    cible = normaliser(demande)

    trouvees: list[tuple[int, Route]] = []
    for r in routes:
        meilleur = ""
        for mot in r.signaux:
            motif = r"(?<!\w)" + re.escape(mot) + r"(?!\w)"
            if re.search(motif, cible) and len(mot) > len(meilleur):
                meilleur = mot
        if meilleur:
            copie = Route(r.mode, r.signaux, r.pilote, r.skills, r.gate, r.etape, meilleur)
            trouvees.append((len(meilleur), copie))

    trouvees.sort(key=lambda t: -t[0])
    return [r for _, r in trouvees[:MAX_ROUTES]]


def rendre(trouvees: list[Route]) -> str:
    if not trouvees:
        return ""
    lignes = ["[ROUTAGE — 00_Orchestrateur § 3, source unique des routes]"]
    for r in trouvees:
        etape = f" · etape {r.etape}" if r.etape and r.etape != "—" else ""
        lignes.append(f"· {r.mode}{etape} (signal « {r._match} »)")
        lignes.append(f"  pilote : {r.pilote}")
        if r.skills and r.skills != "—":
            lignes.append(f"  skills : {r.skills}")
        if r.gate and r.gate != "—":
            lignes.append(f"  gate   : {r.gate}")
    lignes.append(f"Pre-vol § 2 : {PRE_VOL}")
    return "\n".join(lignes)


def depuis_hook(charge: str) -> str:
    try:
        donnees = json.loads(charge)
    except (json.JSONDecodeError, TypeError):
        return ""
    if not isinstance(donnees, dict):
        return ""
    try:
        return rendre(router(str(donnees.get("prompt", ""))))
    except SystemExit:
        raise
    except Exception:
        # Un hook qui plante bloquerait chaque prompt. Il se tait plutot.
        return ""


def lint() -> int:
    routes = charger_routes()
    print(f"{len(routes)} routes chargees depuis {SOURCE.name}")
    for mode in ("OPERATIONNEL", "INTELLIGENCE", "ATELIER", "ETUDES"):
        n = sum(1 for r in routes if r.mode == mode)
        print(f"  {mode:<13} {n:>2} routes")

    vus: dict[str, list[str]] = {}
    for r in routes:
        for mot in r.signaux:
            vus.setdefault(mot, []).append(f"{r.mode}/{r.etape or r.pilote[:24]}")
    collisions = {m: o for m, o in vus.items() if len(o) > 1}
    if collisions:
        print(f"\n{len(collisions)} mot(s)-cle(s) partages — le plus long gagne :")
        for mot, ou in sorted(collisions.items()):
            print(f"  « {mot} » -> {', '.join(ou)}")
    else:
        print("\naucune collision de mot-cle")

    orphelines = [r.pilote for r in routes if not r.skills or r.skills == "—"]
    if orphelines:
        print(f"\n{len(orphelines)} route(s) sans skill (normal si le pilote suffit) :")
        for p in orphelines:
            print(f"  {p[:70]}")
    return 0


def main(argv: list[str]) -> int:
    if "--hook" in argv:
        sortie = depuis_hook(sys.stdin.read())
        if sortie:
            print(sortie)
        return 0
    if "--lint" in argv:
        return lint()
    if "--test" in argv:
        i = argv.index("--test")
        phrase = " ".join(argv[i + 1:])
        if not phrase:
            print("usage : route.py --test \"la phrase a router\"")
            return 2
        sortie = rendre(router(phrase))
        print(sortie or "aucune route — remonter d'un cran (mode, puis cerveau proprietaire)")
        return 0
    print(__doc__)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
