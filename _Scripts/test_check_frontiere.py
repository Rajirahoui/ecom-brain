#!/usr/bin/env python3
"""Tests de _Scripts/check_frontiere.py — la frontiere wiki <-> cerveaux.

Lancer : python3 _Scripts/test_check_frontiere.py
Zero dependance externe : ce vault ne porte pas de venv de test.

Trois corrections au brief d'origine (mesurees sur le vault reel, 2026-08-15) :
  R1 — un hub inclut aussi 00_Orchestrateur.md, pas seulement 00_Cerveau*.
  R2 — la regle de date ne vise que les paragraphes de decision (mot
       "Decision"), pas toute citation wiki/... ; fonction renommee
       decisions_mal_formees.
  R3 — une cible de wikilink qui contient "..." est un gabarit, ignoree.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_frontiere as cf  # noqa: E402

FAILED = []


def check(nom, condition, detail=""):
    if condition:
        print(f"  ok   {nom}")
    else:
        print(f"  FAIL {nom} {detail}")
        FAILED.append(nom)


NOMS = {
    "Validation de niche",
    "wiki/concepts/Validation de niche",
    "index",
    "wiki/index",
    "_SCHEMA",
    "wiki/_SCHEMA",
}


def main():
    print("regle 1 — aucun wikilink cerveau -> wiki")
    check("un wikilink vers une page wiki est refuse",
          cf.liens_interdits("voir [[Validation de niche]] pour le detail", NOMS, hub=False)
          == ["Validation de niche"])
    check("le meme contenu cite en chemin inline passe",
          cf.liens_interdits("voir `wiki/concepts/Validation de niche`", NOMS, hub=False) == [])
    check("un hub garde le droit de lier wiki/index (anneau de relais)",
          cf.liens_interdits("relais vers [[wiki/index]]", NOMS, hub=True) == [])
    check("un hub garde le droit de lier wiki/_SCHEMA",
          cf.liens_interdits("[[wiki/_SCHEMA]]", NOMS, hub=True) == [])
    check("un fichier non-hub ne peut pas lier wiki/index",
          cf.liens_interdits("[[wiki/index]]", NOMS, hub=False) == ["wiki/index"])
    check("un lien vers un fichier hors wiki n'est pas concerne",
          cf.liens_interdits("[[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)]]",
                             NOMS, hub=False) == [])

    print("regle 1 (R3) — une cible gabarit (...) est ignoree")
    check("[[wiki/entities/...]] n'est pas un lien reel, ignore",
          cf.liens_interdits("| | | | | [[wiki/entities/...]] |", NOMS, hub=False) == [])
    check("meme sur un hub, le gabarit reste ignore",
          cf.liens_interdits("[[wiki/entities/...]]", NOMS, hub=True) == [])

    print("regle 1 (R1) — 00_Orchestrateur.md est un hub")
    check("00_Orchestrateur.md est reconnu comme hub",
          cf.est_hub("00_Orchestrateur.md") is True)
    check("un fichier 00_Cerveau <NOM>.md est reconnu comme hub",
          cf.est_hub("00_Cerveau NICHE.md") is True)
    check("un fichier ordinaire n'est pas un hub",
          cf.est_hub("marque.md") is False)

    print("regle 2 (R2) — decisions_mal_formees ne vise que les paragraphes de decision")
    check("une decision datee et sourcee passe",
          cf.decisions_mal_formees(
              "Decision du 2026-08-15 : plancher retenu 30 000. "
              "Sources : `wiki/concepts/Volume de recherche`.") == [])
    check("une decision sans date, avec citation wiki, est signalee",
          cf.decisions_mal_formees(
              "Decision : on retient ce plancher, cf `wiki/concepts/Volume de recherche`.")
          != [])
    check("la date doit etre dans le meme paragraphe que la decision citee",
          cf.decisions_mal_formees(
              "Decision : plancher retenu, cf `wiki/concepts/Volume de recherche`.\n\n"
              "Date d'effet : 2026-08-15.")
          != [])
    check("un paragraphe ordinaire citant wiki/... sans date n'est PAS signale",
          cf.decisions_mal_formees("Plancher 30 000, cf `wiki/concepts/Volume de recherche`.")
          == [])
    check("une decision sans aucune citation wiki n'est pas signalee "
          "(rien a dater, cf 00_CERVEAU_MERE/03_Strategie_Generale.md)",
          cf.decisions_mal_formees(
              "Decision sur trop peu de volume — arreter ou accelerer avant les seuils "
              "revient a interpreter du bruit.") == [])
    check("un paragraphe sans le mot Decision n'est jamais signale",
          cf.decisions_mal_formees("Un paragraphe ordinaire, sans citation.") == [])

    print("le vault reel")
    check("pages_wiki trouve les pages du wiki", len(cf.pages_wiki()) > 100)
    check("le vault passe le controle aujourd'hui", cf.main() == 0)

    print()
    if FAILED:
        print(f"{len(FAILED)} test(s) en echec : {', '.join(FAILED)}")
        return 1
    print("tous les tests passent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
