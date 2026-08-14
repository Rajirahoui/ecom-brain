#!/usr/bin/env python3
"""Tests de _Scripts/route.py — le routeur qui lit les tables de 00_Orchestrateur §3.

Lancer : python3 _Scripts/test_route.py
Zero dependance externe : ce vault ne porte pas de venv de test.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import route  # noqa: E402

FAILED = []


def check(nom, condition, detail=""):
    if condition:
        print(f"  ok   {nom}")
    else:
        print(f"  FAIL {nom} {detail}")
        FAILED.append(nom)


def routes_de(matches):
    return [m.pilote for m in matches]


def main():
    print("parse")
    routes = route.charger_routes()
    check("les tables se parsent", len(routes) >= 20, f"({len(routes)} routes)")
    check("les trois modes sont presents",
          {r.mode for r in routes} == {"OPERATIONNEL", "INTELLIGENCE", "ATELIER"},
          f"({sorted({r.mode for r in routes})})")
    check("chaque route a au moins un mot-cle",
          all(r.signaux for r in routes),
          str([r.pilote for r in routes if not r.signaux]))
    check("chaque route a un pilote", all(r.pilote for r in routes))
    check("les etapes OPE sont renseignees",
          all(r.etape for r in routes if r.mode == "OPERATIONNEL"))

    print("match")
    m = route.router("on lance une nouvelle niche")
    check("nouvelle niche -> etape 0-1", m and m[0].etape.startswith("0"),
          str(routes_de(m)))
    check("nouvelle niche -> mode OPE", m and m[0].mode == "OPERATIONNEL")

    m = route.router("le graph Obsidian est parti en vrille")
    check("graph -> ATELIER", m and m[0].mode == "ATELIER", str(routes_de(m)))

    m = route.router("qu'est-ce qu'on sait sur le CAC ?")
    check("query -> INTELLIGENCE", m and m[0].mode == "INTELLIGENCE",
          str(routes_de(m)))

    m = route.router("ca a converti ce mois-ci ?")
    check("accents ignores (ca/ça a converti)", m and m[0].etape == "10",
          str([(x.etape, x.pilote[:20]) for x in m]))

    m = route.router("ecris la copy du hero")
    check("copy -> etape 5", m and any(x.etape == "5" for x in m),
          str(routes_de(m)))

    m = route.router("il fait beau aujourd'hui")
    check("aucun signal -> aucune route", m == [], str(routes_de(m)))

    m = route.router("le digital et les magistrats")
    check("pas de match sur sous-chaine (git dans digital)", m == [],
          str(routes_de(m)))

    print("rendu")
    rendu = route.rendre(route.router("build le store shopify"))
    check("le rendu nomme les skills", "shopify-liquid-themes" in rendu, rendu[:200])
    check("le rendu nomme le gate", "DRAFT" in rendu, rendu[:200])
    check("le rendu rappelle le pre-vol", "superpowers" in rendu, rendu[:300])
    check("le rendu reste court", len(rendu.splitlines()) <= 14,
          f"({len(rendu.splitlines())} lignes)")

    print("hook")
    sortie = route.depuis_hook('{"prompt": "on peut publier ?"}')
    check("le hook lit le JSON stdin", "SHIP GATE" in sortie, sortie[:200])
    check("un prompt vide ne rend rien", route.depuis_hook('{"prompt": ""}') == "")
    check("un JSON casse ne plante pas", route.depuis_hook("pas du json") == "")

    print()
    if FAILED:
        print(f"{len(FAILED)} test(s) en echec : {', '.join(FAILED)}")
        return 1
    print("tous les tests passent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
