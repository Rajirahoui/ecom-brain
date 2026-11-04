#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le seul bloc ajoute aux descriptions de fiche : les deux liens internes dus.

Histoire de ce fichier, parce qu'elle explique sa taille. Une premiere version
posait un bloc colis, une FAQ de quatre questions et un lien soeur sur les 37
fiches generiques. La revue du 2026-11-04 a montre deux choses :

  - les 37 fiches portent DEJA une FAQ, rendue par `sections/ch-fiche-socle.liquid`
    depuis le metachamp `fiche.bandes`, et celle du 184 cm repond deja « Qu'est-ce
    qui arrive dans le carton ? Toutes les pieces a plat, la visserie et la
    notice. » La FAQ et le bloc colis ajoutes faisaient donc doublon, et se
    contredisaient sur le contenu du carton ;
  - le bloc colis du 184 cm annoncait « la sangle murale », qui n'appartient
    qu'au Massif : une description fausse, donc un veto HALAL.

Ce qui manque reellement a la page, et que la section generique ne rend pas, ce
sont les deux liens internes de `Mots_Cles_SEO_GEO` § 6 : un vers la collection
la plus profonde qui contient le produit, un vers une autre fiche. Zero
occurrence de `/products/` et de `/collections/` dans les 38 descriptions avant
cette passe. C'est tout ce que ce fichier pose.

Regles : ancre descriptive, jamais « cliquez ici » · la raison de cliquer vient
d'un fait de la fiche visee, jamais d'un superlatif · aucun mot de colis, aucune
cote : ce bloc n'annonce rien, il oriente.
"""

# handle : (collection la plus profonde, ancre de collection,
#           phrase de bascule, fiche soeur, ancre de la fiche soeur)
CIBLES = {
    # ---- arbres au sol
    "arbre-a-chat-184-cm-gris-clair": ("arbres-a-chat", "arbres à chat en bois et sisal",
        "Pour une hauteur réglable plutôt que fixe", "le-massif",
        "Massif, arbre à chat réglable de 144 à 180 cm"),
    "arbre-a-chat-184-cm-gris-anthracite": ("arbres-a-chat", "arbres à chat en bois et sisal",
        "Pour une hauteur réglable plutôt que fixe", "le-massif",
        "Massif, arbre à chat réglable de 144 à 180 cm"),
    "arbre-a-chat-184-cm-vert": ("arbres-a-chat", "arbres à chat en bois et sisal",
        "Pour une hauteur réglable plutôt que fixe", "le-massif",
        "Massif, arbre à chat réglable de 144 à 180 cm"),
    "arbre-a-chat-184-cm-noir-et-rouge": ("arbres-a-chat", "arbres à chat en bois et sisal",
        "Pour une hauteur réglable plutôt que fixe", "le-massif",
        "Massif, arbre à chat réglable de 144 à 180 cm"),
    "arbre-a-chat-184-cm-rose-et-bleu": ("arbres-a-chat", "arbres à chat en bois et sisal",
        "Pour une hauteur réglable plutôt que fixe", "le-massif",
        "Massif, arbre à chat réglable de 144 à 180 cm"),
    "arbre-a-chat-184-cm-rose-et-vert": ("arbres-a-chat", "arbres à chat en bois et sisal",
        "Pour une hauteur réglable plutôt que fixe", "le-massif",
        "Massif, arbre à chat réglable de 144 à 180 cm"),
    "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac": ("arbres-a-chat",
        "arbres à chat en bois et sisal",
        "Si c'est le sol qui manque plutôt que la hauteur", "arbre-a-chat-sol-plafond-256-cm-beige",
        "arbre à chat sol-plafond 256 cm, beige et hamac"),
    "arbre-a-chat-170-cm-multi-niveaux": ("arbres-a-chat", "arbres à chat en bois et sisal",
        "Pour des cotes publiées au centimètre", "arbre-a-chat-184-cm-vert",
        "arbre à chat 184 cm vert, hamac et deux niches"),
    "arbre-a-chat-compact-2-configurations": ("arbres-a-chat", "arbres à chat en bois et sisal",
        "Pour un chaton qui découvre", "arbre-a-chat-nid-ferme-entree-de-gamme",
        "arbre à chat pour chaton à nid fermé"),
    "arbre-a-chat-multi-niveaux-double-niche": ("arbres-a-chat", "arbres à chat en bois et sisal",
        "Pour deux chats avec des cotes publiées", "arbre-a-chat-184-cm-gris-clair",
        "arbre à chat 184 cm gris clair"),
    "arbre-a-chat-nid-ferme-entree-de-gamme": ("arbres-a-chat", "arbres à chat en bois et sisal",
        "Quand le chaton grandit et réclame un plateau en hauteur",
        "arbre-a-chat-compact-2-configurations",
        "petit arbre à chat compact, deux configurations"),
    "arbre-a-chat-cactus-143-cm": ("arbres-a-chat", "arbres à chat en bois et sisal",
        "Pour la même silhouette en griffoir seul", "griffoir-cactus-chat-83-cm-base-verte",
        "griffoir cactus de 83 cm à base verte"),
    # ---- sol plafond
    "arbre-a-chat-sol-plafond-252-cm-vert": ("arbre-a-chat-sol-plafond",
        "arbres à chat sol-plafond", "Pour une plage de réglage plus haute",
        "arbre-a-chat-sol-plafond-256-cm-beige", "arbre à chat sol-plafond 256 cm, beige et hamac"),
    "arbre-a-chat-sol-plafond-252-cm-brun": ("arbre-a-chat-sol-plafond",
        "arbres à chat sol-plafond", "Pour le même format en crème et bois clair",
        "arbre-a-chat-sol-plafond-256-cm-beige", "arbre à chat sol-plafond 256 cm, beige et hamac"),
    "arbre-a-chat-sol-plafond-256-cm-beige": ("arbre-a-chat-sol-plafond",
        "arbres à chat sol-plafond", "Pour un plafond entre 230 et 252 cm",
        "arbre-a-chat-sol-plafond-252-cm-vert",
        "arbre à chat sol-plafond 252 cm, colonne verte et hamac"),
    "arbre-a-chat-du-sol-au-plafond-5-niveaux": ("arbre-a-chat-sol-plafond",
        "arbres à chat sol-plafond", "Pour une plage de réglage et une charge annoncées au chiffre",
        "arbre-a-chat-sol-plafond-256-cm-beige", "arbre à chat sol-plafond 256 cm, beige et hamac"),
    # ---- griffoirs
    "griffoir-vertical-42-cm-base-stable": ("griffoirs", "griffoirs pour chat",
        "Pour un chat adulte qui s'étire de tout son long", "griffoir-cactus-chat-83-cm-base-verte",
        "griffoir cactus de 83 cm à base verte"),
    "griffoir-mural-sisal-forme-feuille": ("griffoirs", "griffoirs pour chat",
        "Pour composer la zone avec un second motif", "griffoir-mural-sisal-forme-souris",
        "griffoir mural en sisal, forme souris"),
    "griffoir-mural-sisal-forme-souris": ("griffoirs", "griffoirs pour chat",
        "Pour couvrir une bande plutôt qu'un motif", "planche-murale-sisal-lot-de-2",
        "lot de deux planches murales en sisal"),
    "planche-murale-sisal-lot-de-2": ("griffoirs", "griffoirs pour chat",
        "Pour habiller la même zone d'un motif", "griffoir-mural-sisal-forme-feuille",
        "griffoir mural en sisal, forme feuille"),
    "griffoir-cactus-chat-83-cm-base-verte": ("griffoirs", "griffoirs pour chat",
        "Pour accorder le socle à un parquet clair", "griffoir-cactus-chat-83-cm-base-jute",
        "même griffoir cactus à base couleur jute"),
    "griffoir-cactus-chat-83-cm-base-jute": ("griffoirs", "griffoirs pour chat",
        "Pour un cactus vert jusqu'au socle", "griffoir-cactus-chat-83-cm-base-verte",
        "même griffoir cactus à base verte"),
    # ---- muraux
    "parcours-mural-3-elements": ("arbres-muraux", "arbres à chat muraux",
        "Pour un parcours plus long, avec maisonnette et poteau de sisal", "parcours-mural-5-elements",
        "parcours mural en pin massif à 5 éléments"),
    "parcours-mural-5-elements": ("arbres-muraux", "arbres à chat muraux",
        "Pour terminer le trajet par un couchage à hauteur de fenêtre", "hamac-mural",
        "hamac mural pour chat"),
    "ensemble-mural-chat-5-pieces-bois-clair": ("arbres-muraux", "arbres à chat muraux",
        "Pour le même parcours en brun foncé et noir", "ensemble-mural-chat-5-pieces-noir",
        "même ensemble mural en brun foncé et noir"),
    "ensemble-mural-chat-5-pieces-noir": ("arbres-muraux", "arbres à chat muraux",
        "Pour le même parcours en bois clair", "ensemble-mural-chat-5-pieces-bois-clair",
        "même ensemble mural en bois clair"),
    "perchoir-mural-chat-incurve": ("arbres-muraux", "arbres à chat muraux",
        "Pour un parcours entier plutôt qu'un perchoir seul", "ensemble-mural-chat-5-pieces-bois-clair",
        "ensemble mural pour chat en 5 pièces"),
    "hamac-mural": ("hamac-chat", "hamacs pour chat",
        "Pour que le hamac termine un trajet complet au mur", "parcours-mural-5-elements",
        "parcours mural en pin massif à 5 éléments"),
    # ---- hamacs
    "hamac-fenetre-chat-ventouses": ("hamac-chat", "hamacs pour chat",
        "Pour l'hiver, et sans vitre à préparer", "hamac-radiateur-chat-beige",
        "hamac de radiateur pour chat"),
    "hamac-radiateur-chat-beige": ("hamac-chat", "hamacs pour chat",
        "Pour un couchage qui reste en place hors saison de chauffe", "hamac-mural",
        "hamac mural pour chat"),
    # ---- niche
    "cabane-chat-bois-toit-sisal": ("niche-pour-chat", "niches pour chat",
        "Pour une cachette en hauteur plutôt qu'au sol", "arbre-a-chat-nid-ferme-entree-de-gamme",
        "arbre à chat pour chaton à nid fermé"),
    # ---- accessoires
    "herbe-a-chat-sechee": ("accessoires", "herbe à chat et accessoires",
        "Pour occuper le chat une fois l'arbre adopté", "jouet-a-macher-a-lherbe-a-chat",
        "jouet à mâcher garni d'herbe à chat"),
    "jouet-a-macher-a-lherbe-a-chat": ("accessoires", "herbe à chat et accessoires",
        "Pour faire adopter un griffoir ou un arbre neuf", "herbe-a-chat-sechee",
        "sachet d'herbe à chat séchée"),
    # ---- pieces de rechange
    "poteau-sisal-de-rechange": ("pieces-de-rechange", "pièces de rechange pour arbre à chat",
        "Pour une autre fibre, au toron plus gros", "poteau-jute-de-rechange",
        "poteau de rechange en jute"),
    "poteau-sisal-de-rechange-vert": ("pieces-de-rechange", "pièces de rechange pour arbre à chat",
        "Pour la teinte naturelle de la corde", "poteau-sisal-de-rechange",
        "poteau de rechange en sisal écru"),
    "poteau-sisal-de-rechange-brun": ("pieces-de-rechange", "pièces de rechange pour arbre à chat",
        "Pour la teinte naturelle de la corde", "poteau-sisal-de-rechange",
        "poteau de rechange en sisal écru"),
    "poteau-jute-de-rechange": ("pieces-de-rechange", "pièces de rechange pour arbre à chat",
        "Pour du sisal, une fibre plus dure que le jute", "poteau-sisal-de-rechange",
        "poteau de rechange en sisal"),
}

BLOCS = {
    h: (f'<p>Cette fiche est dans nos <a href="/collections/{coll}">{ancre_coll}</a>. '
        f'{phrase}, voyez le <a href="/products/{soeur}">{ancre_soeur}</a>.</p>')
    for h, (coll, ancre_coll, phrase, soeur, ancre_soeur) in CIBLES.items()
}
