#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Garde fou des pushes de sections : aucune phrase retiree ne revient en ligne.

Version du 14/09 : le garde refusait le bloc formules et le bump vers un theme
nomme « GMC minimal ». Cette regle est morte le 17/09, le bloc formules etant
revenu par decision de Raji.

Ce qu'elle protegeait reellement, en revanche, est toujours vrai et bien plus
large : les sections locales de `build-theme/sections/` sont restees a leur etat
d'avant le 14/09. Elles portent encore « constate sur une commande reelle »,
« En stock, livraison », « bois veritable », le comparatif « Ou Chateliers
gagne » et « GUIDE OFFERT ». Un push par defaut les remettrait en ligne sans la
moindre erreur, et le nom du theme n'y change rien.

Le garde refuse donc, vers N'IMPORTE QUEL theme, tout fichier qui porte une des
chaines de `interdits.py` -- la meme liste que celle du harnais de controle,
pour qu'un push ne puisse jamais reintroduire ce qu'une lecture refuse. `--forcer`
reste la porte de sortie, en connaissance de cause.
"""
from interdits import interdits_pour_push

MARQUEURS = interdits_pour_push()


def fichiers_interdits(nom_theme, fichiers):
    """fichiers : iterable de (filename, contenu). Rend les filenames a refuser,
    avec les chaines fautives. Le nom du theme n'entre plus dans la decision :
    il est garde dans la signature parce que les deux scripts de push le passent,
    et parce qu'un message d'erreur qui nomme le theme vise est plus clair."""
    fautifs = []
    for nom, contenu in fichiers:
        trouve = [m for m in MARQUEURS if m in contenu]
        if trouve:
            fautifs.append(nom)
    return fautifs


def chaines_fautives(contenu):
    """Le detail, pour un message d'erreur qui dit QUOI retirer."""
    return [m for m in MARQUEURS if m in contenu]
