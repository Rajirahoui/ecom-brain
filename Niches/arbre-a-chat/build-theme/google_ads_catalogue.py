#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Les sept fiches de la premiere campagne Google Ads : source unique des scripts.

Recopie de `Google Ads — Structure compte` § 3 (spec du 30/09/2026). Si la spec
change, ce fichier change dans le meme commit, et test_google_ads_catalogue.py
le confronte aux valeurs publiees dans la spec.
"""

# handle, groupe, produit, variante, sku, prix, cout, marge nette
_LIGNES = [
    ("parcours-mural-5-elements", "Muraux", 15867447705983, 58302478745983, "CHAT-M2-PARCOURS5", 149.00, 31.30, 112.91),
    ("parcours-mural-3-elements", "Muraux", 15867447640447, 58302478680447, "CHAT-M1-PARCOURS3", 119.00, 32.11, 82.49),
    ("ensemble-mural-chat-5-pieces-noir", "Muraux", 15913806037375, 58553762251135, "CHAT-M4-MURAL5-NOIR", 149.00, 67.69, 74.70),
    ("ensemble-mural-chat-5-pieces-bois-clair", "Muraux", 15913805152639, 58553757598079, "CHAT-M4-MURAL5-CLAIR", 149.00, 67.69, 74.70),
    ("le-massif", "Arbres", 15867385610623, 58302018912639, "CHAT-MASSIF-01", 229.00, 97.33, 121.61),
    ("arbre-a-chat-170-cm-multi-niveaux", "Arbres", 15867446821247, 58302477205887, "CHAT-A2-170", 199.00, 65.60, 125.39),
    ("arbre-a-chat-compact-2-configurations", "Arbres", 15867447017855, 58302477664639, "CHAT-A4-COMPACT", 129.00, 40.84, 82.44),
]

# Ecartes par decision (spec § 2, decision 6) : jamais dans le test 1.
ECARTES = (
    "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac",
    "arbre-a-chat-sol-plafond-256-cm-brun",
    "arbre-a-chat-sol-plafond-256-cm-beige",
    "arbre-a-chat-sol-plafond-256-cm-vert",
)


def cpc_plafond(marge):
    """Le clic le plus cher qui laisse la vente a zero a 1 % de conversion."""
    return round(marge / 100, 2)


def coupe(marge):
    """Troisieme verrou de coupe : 2 x la marge nette, a l'euro."""
    return round(2 * marge)


def roas_point_mort(prix, marge):
    return round(prix / marge, 2)


FICHES = [
    {"handle": h, "groupe": g, "produit": p, "variante": v, "sku": s,
     "prix": prix, "cout": cout, "marge": m,
     "plafond": cpc_plafond(m), "coupe": coupe(m), "roas_pm": roas_point_mort(prix, m)}
    for (h, g, p, v, s, prix, cout, m) in _LIGNES
]
