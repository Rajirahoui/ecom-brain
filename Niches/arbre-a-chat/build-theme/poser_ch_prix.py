#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Remplace les rendus de prix PRODUIT par un appel au snippet ch-prix.

Le plan annoncait 38 remplacements, comptes au grep. La lecture des sites dit
autre chose : sur 38 rendus, 8 seulement sont un prix produit susceptible de
porter un barre et une etiquette. Les autres sont des totaux de panier, des
libelles de bouton pilotes en JS (ils ont deja leur propre ch-cta-barre), des
order bumps et les cents calcules du bloc formules. Les convertir aurait casse
le panier et les formules.

Le script est idempotent : un fichier qui porte deja son appel est laisse tel
quel. Il refuse d'ecrire si un motif attendu ne se trouve pas, plutot que de
passer en silence.

Usage : python3 poser_ch_prix.py [--dry-run]
"""
import os
import sys

# (fichier, motif exact a remplacer, appel de remplacement)
REMPLACEMENTS = [
    (
        "snippets/ch-carte-produit.liquid",
        '<span style="font-size: {{ ch_fp }}px; font-weight: 700; color: #2B1F14;">{{ product.price | money_without_currency }} €</span>',
        "{%- render 'ch-prix', product: product, px: ch_fp, carte: true -%}",
    ),
    (
        "snippets/ch-encart-produit.liquid",
        '<span class="ch-encart-prod-prix">{{ p.price | money_without_currency }} €</span>',
        "{%- render 'ch-prix', product: p, px: 16, carte: true -%}",
    ),
    (
        "sections/ch-collection-generique.liquid",
        '<span style="font-size: 16px; font-weight: 700; color: #2B1F14; white-space: nowrap;">{{ product.price | money_without_currency }} €</span>',
        "{%- render 'ch-prix', product: product, px: 16, carte: true -%}",
    ),
    (
        "sections/ch-collection-generique.liquid",
        '<div style="font-size: 18px; font-weight: 700; color: #2B1F14;">{{ product.price | money_without_currency }} €</div>',
        "{%- render 'ch-prix', product: product, px: 18, carte: true -%}",
    ),
    (
        "sections/ch-fiche.liquid",
        '<span style="font-family: \'Young Serif\', Georgia, serif; font-size: 21px; color: #2B1F14;">{{ product.selected_or_first_available_variant.price | money_without_currency }} €</span>',
        "{%- render 'ch-prix', product: product, variant: product.selected_or_first_available_variant, px: 21, serif: true -%}",
    ),
    (
        "sections/ch-fiche.liquid",
        '<span style="font-family: \'Young Serif\', Georgia, serif; font-size: 19px; color: #2B1F14;">{{ product.selected_or_first_available_variant.price | money_without_currency }} €</span>',
        "{%- render 'ch-prix', product: product, variant: product.selected_or_first_available_variant, px: 19, serif: true -%}",
    ),
    (
        "sections/ch-fiche-produit.liquid",
        '<span style="font-family: \'Young Serif\', Georgia, serif; font-size: 21px; color: #2B1F14;">{{ variant.price | money_without_currency }} €</span>',
        "{%- render 'ch-prix', product: product, variant: variant, px: 21, serif: true -%}",
    ),
    (
        "sections/ch-fiche-produit.liquid",
        '<span style="font-family: \'Young Serif\', Georgia, serif; font-size: 19px; color: #2B1F14;">{{ variant.price | money_without_currency }} €</span>',
        "{%- render 'ch-prix', product: product, variant: variant, px: 19, serif: true -%}",
    ),
]


def poser(sec=False):
    touches, deja, absents = {}, 0, []
    for chemin, motif, appel in REMPLACEMENTS:
        fichier = chemin
        texte = touches.get(chemin) or open(chemin).read()
        if motif in texte:
            texte = texte.replace(motif, appel)
            touches[chemin] = texte
            print(f"  pose  {fichier} : {motif[:58]}...")
        elif appel in texte:
            deja += 1
            print(f"  deja  {fichier}")
        else:
            absents.append((fichier, motif))
    if absents:
        for fichier, motif in absents:
            print(f"MOTIF INTROUVABLE dans {fichier} : {motif[:80]}")
        raise SystemExit(
            f"{len(absents)} motifs introuvables, rien n'est ecrit. "
            "Le fichier a change depuis le tirage, ou le motif est faux."
        )
    if sec:
        print(f"a blanc : {len(touches)} fichiers seraient ecrits, {deja} appels deja en place")
        return touches
    for chemin, texte in touches.items():
        with open(chemin, "w") as f:
            f.write(texte)
        print(f"ecrit {chemin}")
    return touches


if __name__ == "__main__":
    poser(sec="--dry-run" in sys.argv)
