# -*- coding: utf-8 -*-
"""Reecriture des Hn pour qu'ils portent la demande reelle.

Chaque ligne est un remplacement de TEXTE, pas de balise : la hierarchie a ete
posee le 30/08, on ne fait ici qu'y mettre des mots que les gens tapent.

Regle tenue, et elle vient du cerveau 01 (Mots_Cles_SEO_GEO § 5 bis et
anti-pattern 1) : **aucune densite imposee, le mot-cle s'adapte a la phrase,
jamais l'inverse**. Un titre qui ne peut pas accueillir un mot-cle sans devenir
faux ou illisible reste tel quel. On ne bourre pas.

Volumes : Ubersuggest FR locId 2250, releves le 2026-08-31, graphie sans
accents. Ils sont notes en commentaire de chaque ligne pour que la passe
suivante sache ce qui a motive le choix.
"""

# (fichier, texte avant, texte apres, requete visee + volume)
REECRITURES = [

    # ---- Accueil ----------------------------------------------------------
    ("ch-accueil.liquid",
     "Il ne griffe pas pour vous embêter.",
     "Pourquoi votre chat griffe le canapé et pas le griffoir",
     "griffoir chat canapé, 590/mois, SD 22"),
    ("ch-accueil.liquid",
     "Trois façons de lui donner de la hauteur",
     "Arbre à chat, mural ou griffoir : trois façons de lui donner de la hauteur",
     "arbre a chat mural, 4 400/mois, SD 21"),
    ("ch-accueil.liquid",
     "Nos arbres, et ce qui va avec",
     "Nos arbres à chat en bois, et ce qui va avec",
     "arbre a chat en bois, 6 600/mois, SD 25"),
    ("ch-accueil.liquid",
     "Les arbres qui basculent meurent tous pareil.",
     "Les arbres à chat qui basculent meurent tous pareil.",
     "arbre a chat stable, 90/mois, SD 21"),

    # ---- Fiche Le Massif --------------------------------------------------
    # Le H1 valait « Le Massif » : zero mot-cle sur le produit phare.
    # Ancres precises : « >Le Massif< » apparait 5 fois, mais 3 sont des fils
    # d'ariane et un libelle court, qui doivent rester courts. Seuls le h1
    # desktop et son jumeau mobile portent le titre de page.
    ("ch-fiche.liquid",
     'margin: 0;">Le Massif</h1>',
     'margin: 0;">Le Massif, arbre à chat en bois massif</h1>',
     "arbre a chat bois massif, 390/mois, SD 15"),
    ("ch-fiche.liquid",
     'aria-level="1">Le Massif</div>',
     'aria-level="1">Le Massif, arbre à chat en bois massif</div>',
     "arbre a chat bois massif, 390/mois, SD 15"),
    ("ch-fiche.liquid",
     "À chaque étage son usage",
     "Un arbre à chat en hauteur : à chaque étage son usage",
     "arbre a chat en hauteur, 170/mois, SD 19"),
    ("ch-fiche.liquid",
     "Le Massif, de plus près",
     "Le Massif de plus près : bois, sisal et finitions",
     "sisal arbre a chat, 170/mois, SD 11"),
    ("ch-fiche.liquid",
     "La longévité d'un arbre",
     "La longévité : un arbre à chat solide qui se répare",
     "arbre a chat solide, 590/mois, SD 26"),
    ("ch-fiche.liquid",
     "La dimension vraie",
     "Les dimensions vraies, de 144 à 180 cm",
     "arbre a chat 180 cm, 110/mois, SD 19"),
    ("ch-fiche.liquid",
     ">Questions fréquentes<",
     ">Questions fréquentes sur cet arbre à chat<",
     "arbre a chat, 90 500/mois"),

    # ---- Socle commun, branche par collection ------------------------------
    ("ch-fiche-socle.liquid",
     "Un meuble pour le chat, pas un objet d'animalerie.",
     "Un arbre à chat meuble, pas un objet d'animalerie.",
     "arbre a chat meuble, 480/mois, SD 21"),
    ("ch-fiche-socle.liquid",
     "Un griffoir qu'on ne cache pas.",
     "Un griffoir pour chat qu'on ne cache pas.",
     "griffoir chat, 14 800/mois, SD 26"),
    ("ch-fiche-socle.liquid",
     "Un meuble mural, pas des étagères détournées.",
     "Un arbre à chat mural, pas des étagères détournées.",
     "arbre a chat mural, 4 400/mois, SD 21"),
    ("ch-fiche-socle.liquid",
     "À chaque étage son usage",
     "Un arbre à chat en hauteur : à chaque étage son usage",
     "arbre a chat en hauteur, 170/mois, SD 19"),
    ("ch-fiche-socle.liquid",
     "Trois raisons pour lesquelles il griffera là",
     "Griffoir ou canapé : trois raisons pour lesquelles il griffera là",
     "griffoir chat canapé, 590/mois, SD 22"),
    ("ch-fiche-socle.liquid",
     "À chaque élément son usage",
     "Un parcours mural pour chat : à chaque élément son usage",
     "parcours mural chat, secondaire de arbre a chat mural"),
    ("ch-fiche-socle.liquid",
     "La bonne hauteur, c'est la sienne",
     "Griffoir mural : la bonne hauteur, c'est la sienne",
     "griffoir mural chat, 720/mois, SD 18"),
    ("ch-fiche-socle.liquid",
     "Un trajet se dessine avant de se percer",
     "Fixer un arbre à chat mural : le trajet se dessine avant de percer",
     "arbre a chat mural bois, 210/mois, SD 26"),

    # Note : les blocs « La bonne hauteur » et « Un trajet se dessine » ont
    # migre de ch-fiche-griffoir et ch-fiche-mural vers le socle le 30/08
    # (source unique). Les reecrire ici suffit, ils ne vivent plus ailleurs.

    # ---- Guide Maine Coon -------------------------------------------------
    ("ch-guide.liquid",
     "1. La charge par plateau, pas la hauteur",
     "1. La charge par plateau, pas la hauteur de l'arbre à chat",
     "arbre a chat maine coon, 5 400/mois, SD 16"),
    ("ch-guide.liquid",
     "3. La taille réelle des couchages",
     "3. La taille réelle des couchages pour un gros chat",
     "arbre a chat gros chat, 390/mois, SD 18"),
    ("ch-guide.liquid",
     "Et nos arbres, alors ?",
     "Nos arbres à chat pour un Maine Coon",
     "arbre a chat maine coon, 5 400/mois, SD 16"),

    # ---- Guide 7 premiers jours -------------------------------------------
    ("ch-guide7.liquid",
     "Rendez le canapé moins intéressant que le sisal",
     "Rendre le canapé moins intéressant que le griffoir en sisal",
     "griffoir chat sisal, 140/mois, SD 18"),
    ("ch-guide7.liquid",
     "Un arbre qui porte les trois usages",
     "Un arbre à chat qui porte les trois usages",
     "arbre a chat, 90 500/mois"),

    # ---- Notre histoire ---------------------------------------------------
    ("ch-histoire.liquid",
     "Deux ou trois arbres, entre soixante et quatre-vingt-dix euros.",
     "Deux ou trois arbres à chat, entre soixante et quatre-vingt-dix euros.",
     "arbre a chat pas cher, 4 400/mois, SD 34"),

    # ---- Maillage ---------------------------------------------------------
    ("ch-maillage.liquid",
     ">Continuer la visite<",
     ">Continuer la visite dans {{ coll.title | downcase }}<",
     "reprend le mot-cle de la collection courante"),
]

# Graphie de marque : une seule partout (Optimisations_GEO § 6).
# « Le Chatelier » et « CHATELIER » sont des variantes qui cassent le signal
# d'entite. Traite ici parce que ce sont des titres.
MARQUE = [
    ("Où Le Chatelier gagne.", "Où Chateliers gagne"),
    ("Où Le Chatelier gagne", "Où Chateliers gagne"),
    ("LE CHATELIER", "CHATELIERS"),
]

# H1 de collection : ils vivent dans le metafield custom.h1, pas dans le Liquid.
H1_COLLECTIONS = {
    "pieces-de-rechange": ("Pièces détachées pour arbre à chat : ce qui s'use se remplace",
                           "piece détachée arbre a chat, 110/mois, SD 16"),
    "accessoires": ("Herbe à chat séchée et compléments pour arbre à chat",
                    "herbe a chat, 14 800/mois, SD 15"),
}


# H1 de fiche produit. Le rendu lit `product.metafields.custom.h1` avec repli
# sur `product.title` : on ne renomme pas le catalogue, qui sert aussi de
# libelle de carte et de titre de flux. Ne sont listes que les produits dont
# le titre ne porte pas la requete, « chat » compris.
H1_PRODUITS = {
    "parcours-mural-5-elements":          ("Parcours mural pour chat en pin massif", "parcours mural chat"),
    "parcours-mural-3-elements":          ("Parcours mural pour chat en bois, 3 éléments", "parcours mural chat"),
    "hamac-mural":                        ("Hamac mural pour chat, à fixer près de la fenêtre", "hamac pour arbre a chat, 590/mois"),
    "griffoir-mural-sisal-forme-souris":  ("Griffoir mural pour chat en sisal, forme souris", "griffoir mural chat, 720/mois"),
    "griffoir-mural-sisal-forme-feuille": ("Griffoir mural pour chat en sisal, forme feuille", "griffoir mural chat, 720/mois"),
    "griffoir-vertical-42-cm-base-stable":("Griffoir vertical pour chat, 42 cm, base large", "griffoir chat vertical, 110/mois, SD 10"),
    "planche-murale-sisal-lot-de-2":      ("Planches murales à griffer en sisal, lot de 2", "griffoir chat sisal, 140/mois"),
    "poteau-sisal-de-rechange":           ("Poteau sisal de rechange pour arbre à chat", "poteau pour arbre a chat, 880/mois"),
    "composition-feuille-souris":         ("Composition de griffoirs muraux, feuille et souris", "griffoir mural chat, 720/mois"),
    "mur-complet-parcours-hamac":         ("Mur complet pour chat : parcours mural et hamac", "arbre a chat mural, 4 400/mois"),
    "bundle-salon":                       ("Arbre à chat Le Massif et son griffoir vertical", "arbre a chat, 90 500/mois"),
    "bundle-durabilite":                  ("Arbre à chat Le Massif et son kit de pièces d'usure", "arbre a chat, 90 500/mois"),
    "herbe-a-chat-sechee":                ("Herbe à chat séchée pour griffoir et arbre à chat", "herbe a chat, 14 800/mois"),
}
