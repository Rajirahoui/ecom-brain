# -*- coding: utf-8 -*-
"""Table de correspondance des titres, lue par build_headings.py.

Rien ici n'est une heuristique de rendu : ce fichier declare QUI porte un H1,
et les rares cas ou la structure du markup demande un traitement particulier.
Le reste (H2 contre H3) se calcule dans build_headings.py, par section.
"""

# --- Qui porte le H1 -------------------------------------------------------
# Une page rend plusieurs sections. Seule la section PRINCIPALE d'un gabarit
# porte un h1. Les sections montees SOUS une autre n'en portent jamais, sinon
# la page en aurait deux, ce que le gate SEO refuse.
PORTE_H1 = {
    "ch-404.liquid": True,
    "ch-accueil.liquid": True,
    "ch-aide.liquid": True,
    "ch-collection-generique.liquid": True,
    "ch-collection.liquid": True,
    "ch-fiche-bundle.liquid": True,
    "ch-fiche-griffoir.liquid": True,
    "ch-fiche-mural.liquid": True,
    "ch-fiche-piece.liquid": True,
    "ch-fiche.liquid": True,
    "ch-guide.liquid": True,
    "ch-guide7.liquid": True,
    "ch-histoire.liquid": True,
    "ch-legal.liquid": True,
    "ch-recherche.liquid": True,
    # Montees sous une autre section, ou hors <main> : jamais de h1.
    "ch-fiche-socle.liquid": False,   # rendue sous chaque fiche
    "ch-header.liquid": False,        # header-group
    "ch-footer.liquid": False,        # footer-group
}

# --- Seuil d'admission -----------------------------------------------------
# Sous cette taille, un div en Young Serif n'est pas un titre mais un libelle
# (ex. l'en-tete « LE CHATELIER » du tableau comparatif, a 18px).
TAILLE_MIN = 24.0

# La branche mobile redescend les memes titres a des tailles plus petites :
# ch-guide7 rend a 24px en desktop ce qu'il rend a 22px en mobile. Le seuil y
# est donc plus bas, et le niveau ne vient JAMAIS de la taille en mobile : il
# est repris du jumeau desktop, apparie par le texte du titre.
TAILLE_MIN_MOB = 18.0

# Un titre dont la taille est sous ce rapport du plus grand titre non-h1 de sa
# branche descend en h3. Cale sur les cas reels : « Vladimir » et « Simba »
# (24px) sous « Vladimir et Simba » (38px) dans ch-histoire.
RATIO_H3 = 0.8

# --- Cas particulier : le hero de l'accueil --------------------------------
# La ligne 66px « Le salon est a lui aussi. » ne contient pas le mot-cle.
# Le h1 enveloppe donc la ligne ET sa sous-ligne, qui le porte. Le parent est
# un flex a gap 22px : le h1 reprend display/direction/gap, rendu identique.
# La sous-ligne est reecrite pour porter `arbre a chat` tot dans l'intro.
HERO_ACCUEIL = {
    "fichier": "ch-accueil.liquid",
    "sous_ligne_avant": "Assez beau pour rester dans le salon, assez solide pour qu'il ose tous ses sauts",
    "sous_ligne_apres": "Des arbres à chat en bois, assez beaux pour rester dans le salon, "
                        "assez solides pour qu'il ose tous ses sauts",
    "style_h1": "display: flex; flex-direction: column; gap: 22px; margin: 0; font-weight: inherit;",
}

# --- H1 des collections ----------------------------------------------------
# `collection.title` vaut « Arbres a chat », ce qui ne porte pas le mot-cle
# arbitre dans la carte. Le h1 se lit dans un metafield, avec repli sur le
# titre : le libelle de menu et le titre admin restent intacts.
H1_METAFIELD = "{%- assign ch_h1 = collection.metafields.custom.h1 | default: collection.title -%}"
H1_METAFIELD_SECTIONS = ("ch-collection.liquid", "ch-collection-generique.liquid")
