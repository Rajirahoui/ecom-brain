#!/usr/bin/env python3
"""Verifie la frontiere wiki <-> cerveaux.

Spec : docs/superpowers/specs/2026-08-15-arc-retour-wiki-cerveaux-design.md

Deux regles mecaniques :
  1. un fichier de cerveau ne wikilinke jamais une page wiki — sinon les deux
     lobes se recousent et le graph refait une boule par un autre chemin.
     Exception : un hub porte l'anneau de relais vers wiki/index et
     wiki/_SCHEMA, autorise par CLAUDE.md regle 3. Un hub, c'est un fichier
     00_Cerveau <NOM>.md, ou 00_Orchestrateur.md — le chef du vault, qui
     porte 7 des wikilinks legitimes du vault vers le mode INTELLIGENCE.
  2. un paragraphe de decision (qui porte le mot "Decision") qui cite un
     chemin wiki/... en code inline doit aussi porter une date — une
     decision sans date n'est pas une decision, c'est une recopie. Un
     paragraphe de decision qui ne cite rien du wiki n'a rien a dater et
     n'est jamais signale ; un paragraphe ordinaire (sans le mot Decision)
     n'est jamais concerne par cette regle.

Une cible de wikilink qui contient "..." est un gabarit de template
(ex. `[[wiki/entities/...]]` dans un tableau vide a remplir), pas un lien
reel : elle est ignoree par les deux regles.

Lancer : python3 _Scripts/check_frontiere.py
Zero dependance externe.
"""

import re
import sys
import unicodedata
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent

CERVEAUX = [
    "00_CERVEAU_MERE",
    "01_CERVEAU_INTENTION_ET_VEILLE",
    "02_CERVEAU_CREATION_ET_CONVERSION",
    "03_CERVEAU_TECHNIQUE_ET_EXPERIENCE",
    "04_CERVEAU_NICHE_ET_SOURCING",
    "05_CERVEAU_META_ADS",
]

# l'anneau de relais : seul un hub franchit son lobe vers le wiki
ANNEAU = {"index", "wiki/index", "_SCHEMA", "wiki/_SCHEMA"}

WIKILINK = re.compile(r"\[\[([^\]|#]+)")
CHEMIN_WIKI = re.compile(r"`(wiki/[^`]+)`")
DATE = re.compile(r"\b20\d\d-\d\d-\d\d\b")
GABARIT = "..."


def _sans_accent(texte):
    decompose = unicodedata.normalize("NFD", texte)
    return "".join(c for c in decompose if unicodedata.category(c) != "Mn")


MOT_DECISION = re.compile(r"decisions?", re.IGNORECASE)


def est_hub(nom_fichier):
    """Un hub porte le droit de franchir son lobe vers wiki/ (anneau de relais).

    00_Orchestrateur.md est le chef du vault : il porte 7 des 10 wikilinks
    legitimes du vault vers wiki/index et wiki/_SCHEMA. Sans cette exception,
    le controle condamnerait son propre chef.
    """
    return nom_fichier.startswith("00_Cerveau") or nom_fichier == "00_Orchestrateur.md"


def pages_wiki():
    """Noms sous lesquels Obsidian peut resoudre une page wiki."""
    noms = set()
    for p in (VAULT / "wiki").rglob("*.md"):
        noms.add(p.stem)
        noms.add(str(p.relative_to(VAULT)).removesuffix(".md"))
    return noms


def liens_interdits(texte, noms, hub):
    trouves = []
    for cible in WIKILINK.findall(texte):
        cible = cible.strip()
        if GABARIT in cible:
            continue  # gabarit de template, pas un lien reel
        if hub and cible in ANNEAU:
            continue
        if cible in noms or cible.startswith("wiki/"):
            trouves.append(cible)
    return trouves


def decisions_mal_formees(texte):
    """Paragraphes de decision qui citent le wiki sans porter de date.

    Ne vise que les paragraphes qui portent le mot "Decision" ET citent au
    moins un chemin wiki/... en code inline : un paragraphe de decision qui
    ne cite rien n'a rien a dater, un paragraphe ordinaire qui cite le wiki
    sans le mot "Decision" n'est pas concerne (ce sont des renvois
    preexistants legitimes, pas des decisions non datees).
    """
    fautes = []
    for para in re.split(r"\n\s*\n", texte):
        if not MOT_DECISION.search(_sans_accent(para)):
            continue
        if not CHEMIN_WIKI.search(para):
            continue
        if not DATE.search(para):
            fautes.append(para.strip()[:60])
    return fautes


def main():
    noms = pages_wiki()
    erreurs = 0
    for dossier in CERVEAUX:
        for p in sorted((VAULT / dossier).rglob("*.md")):
            texte = p.read_text(encoding="utf-8")
            rel = p.relative_to(VAULT)
            hub = est_hub(p.name)
            for cible in liens_interdits(texte, noms, hub):
                print(f"  LIEN INTERDIT       {rel} -> [[{cible}]]")
                erreurs += 1
            for extrait in decisions_mal_formees(texte):
                print(f"  DECISION SANS DATE  {rel} -> {extrait}...")
                erreurs += 1
    if erreurs:
        print(f"\n{erreurs} violation(s) de la frontiere")
        return 1
    print("frontiere respectee : 0 wikilink cerveau->wiki, 0 decision sans date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
