#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Quel fichier sert quel emplacement d'image, hors carrousel.

Source unique de verite pour les 66 emplacements et les 70 fichiers.
Les cles de maquette sont celles de porter_bandes.HANDLES.
"""

GABARITS = {
    "bandeau": (1600, 587),
    "carre": (1200, 1200),
    "duo": (1400, 1176),
    "vignette": (1200, 1200),
    # le schema cote est en portrait et servi en object-fit: contain :
    # le recadrer en paysage couperait la ligne de cote qu'il porte
    "schema": (1128, 1400),
    "une": (1600, 900),      # image a la une d'un article de blog
}

# (cle_maquette, indice_bande) -> (fichier, gabarit, alt)
BANDES = {
    ("a1", 0): ("ch-a1-deux-chats.webp", "bandeau", "Deux chats installes a deux niveaux differents de l'arbre de 184 cm, dans un salon"),
    ("a1", 1): ("ch-a1-matieres.webp", "carre", "Poteau gaine de sisal naturel contre un plateau en peluche beige, vus de pres"),
    ("a1", 2): ("ch-a1-emprise.webp", "carre", "Base de l'arbre de 184 cm posee au sol entre un canape et un mur"),
    ("a2", 0): ("ch-a2-etages.webp", "bandeau", "Chat en observation sur le plateau haut de l'arbre de 170 cm, devant une fenetre"),
    ("a2", 1): ("ch-a1-matieres.webp", "carre", "Poteau de sisal naturel et plateforme en peluche beige, vus de pres"),
    ("a2", 2): ("ch-a2-autoportant.webp", "carre", "Arbre de 170 cm debout contre un mur, sans fixation ni percage"),
    ("a3", 0): ("ch-a3-cinq-niveaux.webp", "bandeau", "Arbre du sol au plafond dresse dans l'angle d'un petit salon"),
    ("a3", 1): ("ch-a3-matieres.webp", "carre", "Tronc gaine de corde de sisal et embout reglable en appui sous le plafond"),
    ("a3", 2): ("ch-a3-sans-percage.webp", "carre", "Embout superieur en appui contre le plafond, aucun trou dans le mur"),
    ("a4", 0): ("ch-a4-cotes.webp", "bandeau", "Arbre compact pose au sol a cote d'un fauteuil, echelle visible"),
    ("a4", 1): ("ch-a4-matieres.webp", "carre", "Poteau en sisal beige et couchage en peluche grise, vus de pres"),
    ("a4", 2): ("ch-a4-configurations.webp", "carre", "Les memes elements assembles de deux facons, cote a cote"),
    ("a5", 0): ("ch-a5-deux-niches.webp", "bandeau", "Deux chats, chacun dans une niche fermee du meme arbre"),
    ("a5", 1): ("ch-a4-matieres.webp", "carre", "Sisal beige du poteau et peluche grise du couchage, vus de pres"),
    ("a5", 2): ("ch-a5-rebord.webp", "carre", "Perchoir a rebord releve, un chat couche contre le bord"),
    ("a6", 0): ("ch-a6-premier-arbre.webp", "bandeau", "Chaton devant le nid ferme en feutre camel, pose au sol"),
    ("a6", 1): ("ch-a6-matieres.webp", "carre", "Feutre camel epais et tenons de bois clair, vus de pres"),
    ("a6", 2): ("ch-a6-modules.webp", "carre", "Les trois blocs du nid empiles, alignes au ras"),
    ("g1", 0): ("ch-g1-ou-le-poser.webp", "bandeau", "Griffoir vertical de 42 cm pose contre l'accoudoir d'un canape"),
    ("g1", 1): ("ch-g1-cotes.webp", "carre", "Griffoir vertical de face, base ronde visible au sol"),
    ("g1", 2): ("ch-g1-base.webp", "carre", "Base ronde et plate du griffoir, a ras du parquet"),
    ("g3", 0): ("ch-g3-ou-ca-se-pose.webp", "bandeau", "Griffoir feuille fixe au mur pres du canape, a hauteur de chat"),
    ("g3", 1): ("ch-g3-matiere.webp", "carre", "Sisal tisse serre et nervures brodees de la feuille, vus de pres"),
    ("g3", 2): ("ch-g3-objet.webp", "carre", "La feuille seule sur un mur clair, rien ne trahit un accessoire pour chat"),
    ("g4", 0): ("ch-g4-boucle.webp", "bandeau", "Griffoir souris suspendu a un crochet mural par sa boucle de corde"),
    ("g4", 1): ("ch-g4-matiere.webp", "carre", "Corde de sisal tressee en spirale, vue de pres"),
    ("g4", 2): ("ch-g4-composition.webp", "carre", "La souris et la feuille posees ensemble sur le meme mur"),
    ("g5", 0): ("ch-g5-deux-planches.webp", "bandeau", "Les deux planches murales fixees l'une au-dessus de l'autre, un chat en appui"),
    ("g5", 1): ("ch-g5-matiere.webp", "carre", "Sisal tisse fin et dense d'une planche, vu de pres"),
    ("g5", 2): ("ch-g5-bord.webp", "carre", "Surjet cousu sur le bord d'une planche, vu de pres"),
    ("m1", 0): ("ch-m1-trajet.webp", "bandeau", "Les trois elements du parcours alignes sur un mur, un chat en mouvement"),
    ("m1", 1): ("ch-m1-matieres.webp", "carre", "Bois clair et equerre apparente d'une marche du parcours"),
    ("m1", 2): ("ch-m1-avant-de-percer.webp", "carre", "Trace au crayon du trajet sur le mur, avant la pose"),
    ("m2", 0): ("ch-m2-elements.webp", "bandeau", "Les cinq elements du parcours en pin massif montes sur un mur"),
    ("m2", 1): ("ch-m2-matieres.webp", "carre", "Veine du pin massif d'une passerelle, vue de pres"),
    ("m2", 2): ("ch-m1-avant-de-percer.webp", "carre", "Repere au crayon sur le mur avant le percage du parcours"),
    ("m3", 0): ("ch-m3-ou-le-poser.webp", "bandeau", "Hamac mural pose sous une fenetre, un chat couche au soleil"),
    ("m3", 1): ("ch-m3-matieres.webp", "carre", "Toile de coton matelassee et traverse en pin, vues de pres"),
    ("m3", 2): ("ch-m3-fixation.webp", "carre", "Les deux tourillons de pin et la traverse fixes au mur, sol degage dessous"),
    ("b1", 0): ("ch-b1-premier-jour.webp", "bandeau", "Sachet kraft d'herbe sechee ouvert au pied d'un arbre a chat neuf"),
    ("b1", 1): ("ch-b1-sachet.webp", "carre", "Sachet kraft refermable pose a plat, herbe sechee visible"),
    ("b1", 2): ("ch-b1-reaction.webp", "carre", "Chat qui renifle une pincee d'herbe sechee posee sur un plateau"),
    ("j1", 0): ("ch-j1-ce-quil-fait.webp", "bandeau", "Chat qui mache le jouet souris, seul sur un tapis"),
    ("j1", 1): ("ch-j1-format.webp", "carre", "Le jouet souris dans une main ouverte, pour donner l'echelle"),
    ("j1", 2): ("ch-j1-offert.webp", "carre", "Le jouet souris pose dans le carton d'un arbre, avant fermeture"),
    ("bs", 0): ("ch-bs-deux-points.webp", "bandeau", "L'arbre au fond du salon et le griffoir contre le canape, dans la meme piece"),
    ("bs", 1): ("ch-bs-contenu.webp", "carre", "L'arbre Le Massif et le griffoir de 42 cm cote a cote sur fond clair"),
    ("bs", 2): ("ch-bs-ou-poser.webp", "carre", "Griffoir de 42 cm cale contre l'accoudoir du canape"),
    ("bd", 0): ("ch-bd-usure.webp", "bandeau", "Poteau de sisal use a cote d'un poteau neuf, sur le meme arbre"),
    ("bd", 1): ("ch-bd-contenu.webp", "carre", "L'arbre, deux poteaux de rechange et la housse lavable, reunis"),
    ("bd", 2): ("ch-bd-remplacement.webp", "carre", "Deux vis retirees, le poteau se depose de l'arbre"),
    ("bc", 0): ("ch-bc-composition.webp", "bandeau", "La feuille et la souris decalees sur le meme mur, vue large"),
    ("bc", 1): ("ch-bc-contenu.webp", "carre", "Les deux motifs du lot poses a plat, cote a cote"),
    ("bc", 2): ("ch-bc-ou-les-poser.webp", "carre", "Les deux motifs poses a hauteur de chat, decales l'un de l'autre"),
    ("bm", 0): ("ch-bm-mur-fini.webp", "bandeau", "Le parcours mural et le hamac montes sur le meme mur, un chat au hamac"),
    ("bm", 1): ("ch-bm-contenu.webp", "carre", "Les elements du parcours en pin et le hamac en toile, poses a plat"),
    ("bm", 2): ("ch-m1-avant-de-percer.webp", "carre", "Trace au crayon du mur complet, le hamac place en premier"),
    ("p1", 0): ("ch-p1-usure.webp", "bandeau", "Poteau de sisal mange par les griffes sur un arbre par ailleurs intact"),
    ("p1", 1): ("ch-p1-contenu.webp", "carre", "Poteau gaine de sisal, ses inserts et sa visserie, poses a plat"),
    ("p1", 2): ("ch-p1-compatibilite.webp", "carre", "Insert du poteau presente face au logement de l'arbre Le Massif"),
}

# Emplacement qui reprend le fichier d'un autre : la macro appartient a la famille.
MUTUALISE = {
    ("a2", 1): ("a1", 1),
    ("a5", 1): ("a4", 1),
    ("m2", 2): ("m1", 2),
    ("bm", 2): ("m1", 2),
}

# Le Massif : sections/ch-fiche.liquid, hors generateur. Cle -> (fichier, gabarit, alt)
MASSIF = {
    "maison_salon": ("ch-massif-salon.webp", "duo", "Chat installe sur le perchoir du Massif dans un salon"),
    "maison_sisal": ("ch-massif-sisal.webp", "duo", "Griffes d'un chat sur le poteau de sisal du Massif"),
    "maison_bouclette": ("ch-massif-bouclette.webp", "duo", "Chat endormi sur la bouclette d'un couchage du Massif"),
    "maison_niche": ("ch-massif-niche.webp", "duo", "Niche fermee du Massif, entree ronde en bois clair"),
    "onglet_matieres": ("ch-massif-matieres.webp", "duo", "Poteau de sisal et panneau de chene du Massif, vus de pres"),
    "onglet_livraison": ("ch-massif-carton.webp", "duo", "Carton du Massif ouvert au sol, pieces calees dans la mousse"),
    "onglet_infos": ("ch-massif-cotes-v5.webp", "schema", "Le Massif cote : hauteur reglable de 144 a 180 cm"),
}

# Bloc « dans le carton ». Cle du metachamp fiche.offerts -> (fichier, gabarit, alt)
VIGNETTES = {
    "guide": ("ch-off-guide-v3.webp", "vignette", "Guide Les 7 premiers jours, couverture au chaton endormi"),
    "jouet": ("ch-off-jouet-v2.webp", "vignette", "Jouet souris a l'herbe a chat, seul sur fond clair"),
    "visserie": ("ch-off-visserie-v2.webp", "vignette", "Sachet de visserie ouvert, vis et cle visibles"),
    "chevilles": ("ch-off-chevilles-v2.webp", "vignette", "Chevilles murales en tas sur fond clair"),
    "sangle": ("ch-off-sangle-v2.webp", "vignette", "Sangle de fixation murale a cliquet, enroulee"),
    "tenons": ("ch-off-tenons-v2.webp", "vignette", "Deux tenons de bois clair poses cote a cote"),
    "boucle": ("ch-off-boucle-v2.webp", "vignette", "Boucle de corde de sisal posee a plat"),
    "deux-planches": ("ch-off-planches-v2.webp", "vignette", "Les deux planches murales empilees, vues de dessus"),
}


def fichier_de(cle, indice):
    """Le fichier a servir, mutualisation resolue."""
    src = MUTUALISE.get((cle, indice), (cle, indice))
    return BANDES[src][0]
