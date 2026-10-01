#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Les sept fiches de la premiere campagne Google Ads : source unique des scripts.

Recopie de `Google Ads — Structure compte` § 3. Si la spec change, ce fichier
change dans le meme commit, et test_google_ads_catalogue.py le confronte aux
valeurs publiees dans la spec.

Prix du 01/10/2026 a 14 h, apres l'annulation de la hausse de reference
(commits f6f1708, 12b51c5) : ceux du 29/09, sauf les deux ensembles muraux
restes a 153 € depuis la passe a x2,25 (ea3d4f6). La marge se calcule au
PIRE jour de la rotation des remises de commande (offres.py, ROTATION) : une
commande d'une seule fiche perd 10 € des 120 €, 20 € des 200 €, 35 € des 300 €.
Le plafond de CPC reste ainsi sur quel que soit le jour.

Franchise en base de TVA (confirmee par Raji le 01/10/2026) : la TVA de 20 %
sur la depense publicitaire ne se recupere pas, chaque euro de pub coute
1,20 €. Les seuils se lisent donc en depense HT, celle que Google Ads affiche.
Arrondis prudents : plafond et coupe vers le bas, ROAS de point mort vers le haut.
"""
import math

# TVA sur la depense publicitaire, non recuperable en franchise en base.
TVA_PUB = 1.20

# Remises de commande de la rotation (seuil, montant), de la plus forte a la plus faible.
PALIERS_REMISE = ((300, 35), (200, 20), (120, 10))

# handle, groupe, produit, variante, sku, prix, cout, port retour forfaitaire
_LIGNES = [
    ("parcours-mural-5-elements", "Muraux", 15867447705983, 58302478745983, "CHAT-M2-PARCOURS5", 149.00, 31.30, 15),
    ("parcours-mural-3-elements", "Muraux", 15867447640447, 58302478680447, "CHAT-M1-PARCOURS3", 119.00, 32.11, 15),
    ("ensemble-mural-chat-5-pieces-noir", "Muraux", 15913806037375, 58553762251135, "CHAT-M4-MURAL5-NOIR", 153.00, 67.69, 15),
    ("ensemble-mural-chat-5-pieces-bois-clair", "Muraux", 15913805152639, 58553757598079, "CHAT-M4-MURAL5-CLAIR", 153.00, 67.69, 15),
    ("le-massif", "Arbres", 15867385610623, 58302018912639, "CHAT-MASSIF-01", 229.00, 97.33, 30),
    ("arbre-a-chat-170-cm-multi-niveaux", "Arbres", 15867446821247, 58302477205887, "CHAT-A2-170", 199.00, 65.60, 30),
    ("arbre-a-chat-compact-2-configurations", "Arbres", 15867447017855, 58302477664639, "CHAT-A4-COMPACT", 129.00, 40.84, 30),
]

# Ecartes par decision (spec § 2, decision 6) : jamais dans le test 1.
# Handles du 01/10 : les 256 cm vert et brun sont devenus des 252 cm.
ECARTES = (
    "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac",
    "arbre-a-chat-sol-plafond-252-cm-brun",
    "arbre-a-chat-sol-plafond-256-cm-beige",
    "arbre-a-chat-sol-plafond-252-cm-vert",
)


def remise_max(prix):
    """La plus forte remise de commande qu'une commande de cette seule fiche peut recevoir."""
    return next((montant for seuil, montant in PALIERS_REMISE if prix >= seuil), 0)


def marge_nette(prix, cout, port_retour):
    """Encaisse - cout - paiement (1,5 % + 0,25 €) - provision retours (5 % de cout + port)."""
    encaisse = prix - remise_max(prix)
    return round(encaisse - cout - (0.015 * encaisse + 0.25) - 0.05 * (cout + port_retour), 2)


def _vers_le_bas(x, decimales=2):
    f = 10 ** decimales
    return math.floor(x * f + 1e-9) / f


def _vers_le_haut(x, decimales=2):
    f = 10 ** decimales
    return math.ceil(x * f - 1e-9) / f


def cpc_plafond(marge):
    """Le clic HT le plus cher qui laisse la vente a zero a 1 % de conversion, TVA de la pub comprise."""
    return _vers_le_bas(marge / 100 / TVA_PUB)


def coupe(marge):
    """Troisieme verrou de coupe : 2 x la marge nette, exprime en depense HT, a l'euro."""
    return int(_vers_le_bas(2 * marge / TVA_PUB, 0))


def roas_point_mort(encaisse, marge):
    """Valeur de commande recue par Google Ads / depense HT qui consomme toute la marge."""
    return _vers_le_haut(encaisse / marge * TVA_PUB)


def _fiche(h, g, p, v, s, prix, cout, port):
    encaisse = prix - remise_max(prix)
    m = marge_nette(prix, cout, port)
    return {"handle": h, "groupe": g, "produit": p, "variante": v, "sku": s,
            "prix": prix, "remise": remise_max(prix), "encaisse": encaisse, "cout": cout,
            "marge": m, "plafond": cpc_plafond(m), "coupe": coupe(m),
            "roas_pm": roas_point_mort(encaisse, m)}


FICHES = [_fiche(*ligne) for ligne in _LIGNES]
