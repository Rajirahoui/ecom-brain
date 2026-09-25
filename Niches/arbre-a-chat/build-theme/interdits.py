#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Les chaines que le site ne doit plus servir, en un seul endroit.

Deux consommateurs, et c'est la raison d'etre du fichier : `verif_gmc_theme.py`
les cherche dans les pages RENDUES, `garde_gmc.py` les cherche dans les fichiers
qu'on s'apprete a POUSSER. Les deux listes avaient vocation a diverger, ce qui
aurait laisse passer en push une phrase que le controle refuse en lecture.

Chaque entree a ete retiree pour une raison ecrite dans
`Niches/arbre-a-chat/Registre des retraits GMC (2026-09-14)`.
"""

INTERDITS_SITE = [
    "constaté sur une commande réelle", "part dans le carton", "pas dans l'aggloméré",
    "délai réel est écrit", "refusons d'annoncer", "entre à l'atelier",
    "existe en pack", "existent sur la boutique", "composition sur la boutique", "lot des deux",
    "En stock, livraison", "Expédition depuis la France", "Expédié de France", "bois véritable",
    "Les remises sont automatiques", "sur la fiche de chaque produit", "indiqué sur la fiche Produit",
    "72 heures", "GUIDE OFFERT", "7 premiers jours offert", "Où Chateliers gagne",
    ">Submit<", "{{ phone }}", "{{ email }}", "{% if", "adressecontact",
    "INCLUS AVEC CHAQUE ARBRE", "massif-12-carton", "fiche à venir", "en sourcing",
    # Les deux bannieres du guide retirees le 14/09, nommees. Le marqueur nu
    # « ch-off-guide » attrapait aussi ch-off-guide-v3.webp, la vignette de
    # couverture que `images_sections.py` declare et que le bloc formules sert
    # aujourd'hui : il refusait donc tout push de snippets/ch-formules.liquid
    # pour une image sanctionnee, deja en ligne. Constate le 2026-09-25.
    "ch-off-guide.webp", "ch-off-guide-v2",
    "150 rue Elgin", "tribunaux compétents de Lille", "lois en vigueur à Paris",
    # audit coherence 15/09 (coherence_site.py) : promesses reformulees
    "qu'il choisisse l'arbre", "qu'il monte au mur", "Il ne l'adopte pas", "reprise à trente jours",
    "écrits sur chaque fiche", "Chaque fiche donne la hauteur", "chaque dimension est publiée",
    "dites en clair sur chaque fiche", "dite en clair sur chaque fiche", "vissé dans l'aggloméré", "et sur cette fiche", "envoie avec chaque commande",
    "prévu pour les arbres", "trois chats et un canapé", "repérer avant de percer", "ne cache le poids",
    "Dimensions vraies", "Pièces d'usure remplaçables", "sous quatorze jours",
    # Couche avis, 17/09 : tant qu'aucun client n'a ecrit, le site ne peut pas
    # parler d'avis CLIENTS. Il parle d'avis FOURNISSEUR, et il le dit.
    "avis clients", "avis vérifiés", "avis de nos clients", "clients satisfaits",
    "note moyenne de nos clients", "aggregateRating", "ratingValue", "reviewCount",
    # Retrait du positionnement bois, 17/09. Le catalogue n'est pas tout en bois :
    # l'arbre 184 est en panneau de particules et sa fiche le dit, et un avis du
    # Massif decrit ses poteaux comme des cubes de carton. Les FAITS matiere
    # restent permis (« panneau de particules », « pin massif annonce par le
    # fabricant ») : c'est l'opposition bois contre carton, comme argument de
    # vente, qui ne l'est plus.
    "DU BOIS, PAS DU CARTON", "Du bois, pas du carton", "arbres à chat en bois",
    "vis tient dans le bois", "arbre à chat en bois",
]


# Rallumees le 17/09 avec le retour du bloc formules : la phrase redevient vraie,
# et c'est nier la remise qui serait faux. Voir `verif_gmc_theme.py --formules`.
EXEMPTES_FORMULES = {"Les remises sont automatiques"}

# Ces trois la n'ont de sens que sur une page RENDUE : un gabarit Liquid qui fuit
# jusqu'au navigateur. Dans un fichier source, `{% if` est partout, et les
# chercher la bloquerait tous les pushes.
MARQUEURS_RENDU = {"{{ phone }}", "{{ email }}", "{% if"}


def interdits_pour_push():
    """Les chaines a refuser dans un fichier qu'on pousse."""
    return [m for m in INTERDITS_SITE
            if m not in EXEMPTES_FORMULES and m not in MARQUEURS_RENDU]
