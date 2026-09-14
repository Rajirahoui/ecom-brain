#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Garde fou : les sections locales de build-theme/ restent la version complete
(bloc formules, bump). Une fois le theme « GMC minimal » en ligne, un push par
defaut (theme MAIN) les y reinjecterait sans aucune erreur. Les deux scripts
de push refusent donc, vers un theme dont le nom commence par ce prefixe, tout
fichier portant un des trois marqueurs, sauf --forcer."""

PREFIXE_GMC = "GMC minimal"
MARQUEURS = ('data-ch-bloc="formules"', 'class="ch-bump"', "render 'ch-formules'")


def est_theme_gmc(nom):
    return bool(nom) and nom.startswith(PREFIXE_GMC)


def fichiers_interdits(nom_theme, fichiers):
    """fichiers : iterable de (filename, contenu). Les filenames a refuser."""
    if not est_theme_gmc(nom_theme):
        return []
    return [f for f, contenu in fichiers if any(m in contenu for m in MARQUEURS)]
