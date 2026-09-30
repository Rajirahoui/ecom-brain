#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose la pastille d'offre sur les cartes, et unifie le vocabulaire des formules.

Trois choses :
  1. la carte produit recoit position:relative et un appel a ch-badge-offre ;
  2. le bloc formules disait « Economie de X € », sans accent et dans une
     formulation a lui : il dit desormais ECONOMISEZ, comme partout ailleurs ;
  3. le minuteur entre en tete du bloc formules, la ou Raji l'a place dans la
     maquette.

Idempotent, et refuse d'ecrire si un motif attendu a change.

Usage : python3 poser_badge_offre.py [--dry-run]
"""
import io
import sys

REMPLACEMENTS = [
    (
        "snippets/ch-carte-produit.liquid",
        '  <a href="{{ product.url }}" style="display: block;">\n',
        '  <a href="{{ product.url }}" style="display: block; position: relative;">\n'
        "    {%- render 'ch-badge-offre', product: product -%}\n",
        "ch-badge-offre",
    ),
    (
        "snippets/ch-formules.liquid",
        "white-space: nowrap;\">Economie de {{ ch_p.economie | times: 100 | round | money_without_currency }} €</span>",
        "white-space: nowrap;\">ÉCONOMISEZ {{ ch_p.economie | times: 100 | round | money_without_currency }} €</span>",
        "ÉCONOMISEZ {{ ch_p.economie",
    ),
    (
        "snippets/ch-formules.liquid",
        '<div id="ch-formules-{{ product.id }}-{{ ch_instance }}" role="radiogroup" aria-label="Votre formule"',
        '<div style="display: flex; align-items: center; justify-content: space-between; gap: 16px; margin-bottom: 12px;">'
        '<span style="font-size: 13px; font-weight: 800; letter-spacing: 0.09em; color: #5C4B3A;">VOTRE FORMULE</span>'
        "{%- render 'ch-minuteur' -%}</div>\n"
        '<div id="ch-formules-{{ product.id }}-{{ ch_instance }}" role="radiogroup" aria-label="Votre formule"',
        "VOTRE FORMULE",
    ),
]


def poser(sec=False):
    touches, deja, absents = {}, 0, []
    for chemin, motif, remplacement, marqueur in REMPLACEMENTS:
        texte = touches.get(chemin) or io.open(chemin, encoding="utf-8").read()
        if marqueur in texte:
            deja += 1
            print(f"  deja  {chemin} : {marqueur[:34]}")
            continue
        if motif not in texte:
            absents.append((chemin, motif))
            continue
        touches[chemin] = texte.replace(motif, remplacement, 1)
        print(f"  pose  {chemin} : {marqueur[:34]}")
    if absents:
        for chemin, motif in absents:
            print(f"MOTIF INTROUVABLE dans {chemin} : {motif[:90]}")
        raise SystemExit(f"{len(absents)} motifs introuvables, rien n'est ecrit.")
    if sec:
        print(f"a blanc : {len(touches)} fichiers seraient ecrits, {deja} deja en place")
        return touches
    for chemin, texte in touches.items():
        io.open(chemin, "w", encoding="utf-8").write(texte)
        print(f"ecrit {chemin}")
    return touches


if __name__ == "__main__":
    poser(sec="--dry-run" in sys.argv)
