# -*- coding: utf-8 -*-
"""Contenu des maquettes de fiche, un dictionnaire par produit.

Regle du cadre : aucune phrase ne depasse la fiche d'identite portee par
l'annotation du canvas. Un mecanisme non constate ne devient pas un argument,
il est liste comme ecarte, avec sa raison.
"""

SOURCE_PRIX = ("Prix canapé relevé chez IKEA France le 1er septembre 2026 : "
               "22 canapés trois places, de 249 à 1 149 €.")

CARTON = [
    ("Guide « Les 7 premiers jours »", "Pour qu'il soit adopté, pas ignoré", "OFFERT"),
    ("Jouet à mâcher à l'herbe à chat", "De quoi l'attirer dessus le premier jour", "OFFERT"),
    ("Visserie complète et notice", "Rien à acheter en plus pour le monter", "INCLUS"),
]

BUMP = ("Ajouter l'herbe à chat séchée", "Pour l'attirer les premiers jours", "9,90 €")

GARANTIE = (
    "Il n'y monte pas ? Repris sous 30 jours, port compris*",
    "Personne ne peut vous promettre qu'un chat adoptera un meuble. Trente jours pour "
    "qu'il choisisse. S'il préfère le canapé, on organise le retour et on rembourse. "
    "Le transport est pour nous.*",
)

FAQ_CARTON = ("Qu'est-ce qui arrive dans le carton ?",
              "Toutes les pièces à plat, la visserie et la notice, le guide et le jouet à mâcher. "
              "Le montage se fait par vos soins, il n'y a rien d'autre à acheter.")

FAQ_ADOPTION = ("Et si mon chat ne l'adopte pas ?",
                "Vous nous écrivez, on organise le retour et on rembourse, port compris, pendant "
                "trente jours.* Le guide « Les 7 premiers jours » part dans le carton justement "
                "pour que ça n'arrive pas.")

BULLET_CANAPE = ("Un canapé neuf ? 249 € minimum", "")


def canvas(titre_desk, titre_mob, h_desk, h_mob, identite, problemes, ecarts=None):
    notes = [
        {"id": "note-identite", "x": 0, "y": -460, "w": 700, "text": identite},
        {"id": "note-problemes", "x": 760, "y": -460, "w": 700, "text": problemes},
    ]
    if ecarts:
        notes.append({"id": "note-ecarts", "x": 0, "y": h_desk + 160, "w": 700, "text": ecarts})
    return {
        "artboards": [
            {"file": "Main.dc.html", "x": 0, "y": 0, "w": 1440, "h": h_desk, "title": titre_desk},
            {"file": "MobileFiche.dc.html", "x": 1600, "y": 0, "w": 390, "h": h_mob, "title": titre_mob},
        ],
        "annotations": notes,
        "launch": {"view": "canvas"},
    }


SPECS = {}

# ------------------------------------------------------------------ A1, 184 cm

SPECS["a1"] = {
    "titre": "Arbre à chat 184 cm, 7 poteaux sisal, 2 condos, hamac",
    "court": "Arbre 184 cm",
    "prix": "169,00 €",
    "fil": "Arbres à chat",
    "n_visuels": 10,
    "packshot": ("a1-packshot.jpg", "Arbre à chat 184 cm beige, vue d'ensemble sur fond neutre"),
    "grille": [
        ("a1-salon.jpg", "Arbre à chat 184 cm dans un salon, le chat installé sur le plateau haut"),
        ("a1-hauteur.jpg", "Arbre à chat de 184 cm et huit niveaux, hauteur comparée à la porte du salon"),
        ("a1-matiere.jpg", "Peluche beige et poteau en sisal naturel, détail de matière"),
        ("a1-niche.jpg", "Chat installé dans la niche fermée de l'arbre à chat 184 cm"),
        ("a1-carton.jpg", "Carton de livraison de l'arbre à chat 184 cm"),
    ],
    "bullets": [
        ('184 cm de haut, 53 × 43 au sol*', ''),
        ('Sept poteaux gainés de sisal', ''),
        ('Deux chats, deux niches fermées', ''),
        ('10 kg une fois monté*', ''),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ('184 cm de haut, 53 × 43 au sol*', ''),
        ('Sept poteaux gainés de sisal', ''),
        ('Deux chats, deux niches fermées', ''),
        ('10 kg une fois monté*', ''),
        BULLET_CANAPE,
    ],
    "source_prix": SOURCE_PRIX,
    "carton": CARTON,
    "garantie": GARANTIE,
    "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "Deux chats, deux territoires",
         "titre": "À deux, le problème n'est pas la place. C'est qui dort au-dessus de l'autre.",
         "chapo": "Deux chats dans un appartement se partagent mal un seul perchoir. Celui-ci en "
                  "propose deux, plus un hamac et deux niches fermées : chacun peut se retirer sans "
                  "négocier avec l'autre.",
         "colonnes": [
             ("Tout en haut", "Le plateau du sommet, à 184 cm annoncés. Le poste que personne ne partage.*"),
             ("Le hamac", "Suspendu sous un plateau. Dormir en hauteur sans occuper le perchoir."),
             ("Les deux niches", "Fermées, l'une au-dessus de l'autre. Deux endroits où disparaître."),
             ("Les sept poteaux", "Gainés de sisal, plus un griffoir au pied. La griffade sur toute la hauteur."),
         ],
         "image": "a1-salon.jpg",
         "alt": "Arbre à chat 184 cm dans un salon, le chat installé sur le plateau haut"},
        {"type": "texte_image", "kicker": "Les matières",
         "titre": "Du sisal naturel sur les poteaux, de la peluche sur les plateaux",
         "chapo": "On dit ce qu'il y a. La structure est en panneau de particules habillé de peluche, "
                  "pas en bois massif : c'est ce qui tient ce prix. Les poteaux, eux, sont gainés de "
                  "sisal 100 % naturel, et c'est là que tout se joue pour vos meubles.*",
         "specs": [("Hauteur", "184 cm annoncés*"), ("Empreinte au sol", "53 × 43 cm*"),
                   ("Poids une fois monté", "10 kg*"), ("Poteaux", "sisal 100 % naturel*"),
                   ("Structure", "panneau de particules, peluche*"),
                   ("Entretien", "nettoyage localisé, housses non amovibles*")],
         "image": "a1-matiere.jpg",
         "alt": "Peluche beige et poteau en sisal naturel, détail de matière"},
        {"type": "image_texte", "kicker": "L'emprise au sol",
         "titre": "53 × 43 cm. C'est la place qu'il vous prend, et c'est écrit.",
         "paras": [
             "Un arbre haut fait peur au petit salon. Celui-ci monte à 184 cm annoncés en ne posant "
             "que 53 cm sur 43 par terre, soit à peu près l'empreinte d'un fauteuil de bureau.*",
             "Sortez un mètre avant de commander. C'est la seule façon honnête de savoir s'il passe "
             "chez vous, et c'est pour ça qu'on affiche la cote au lieu de dire « compact ».",
         ],
         "note": "Ces trois cotes viennent de la fiche fabricant PAWZ Road et de son jumeau vendu sur "
                 "Amazon. Nous ne les avons pas encore mesurées nous-mêmes sur pièce.*",
         "image": "a1-hauteur.jpg",
         "alt": "Arbre à chat de 184 cm et huit niveaux, hauteur comparée à la porte du salon"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur cet arbre de 184 cm",
         "questions": [
             ("Il convient vraiment à deux chats ?",
              "C'est ce pour quoi il est dessiné : deux niches fermées, deux perchoirs et un hamac. "
              "Trois couchages séparés plus un quatrième en hauteur, ça suffit à éviter la plupart "
              "des conflits de territoire."),
             FAQ_ADOPTION, FAQ_CARTON,
         ]},
    ],
    "canvas": canvas(
        "Arbre 184 cm · desktop 1440", "Arbre 184 cm · mobile 390", 5600, 7200,
        "ARBRE A CHAT 184 CM, 7 POTEAUX SISAL, 2 CONDOS, HAMAC · 169 €\n"
        "Vague 1 des arbres. Cadre de copy par produit.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  reference    AliExpress 1005009660693142, fiche fabricant PAWZ Road, jumeau Amazon\n"
        "  cotes        184 cm de haut, 53 x 43 cm au sol, 10 kg monte. ANNONCEES.\n"
        "  poteaux      sept, gaines de sisal 100 % naturel, plus un griffoir au pied\n"
        "  couchages    deux niches fermees, deux perchoirs, un hamac\n"
        "  structure    panneau de particules, revetement peluche. PAS du bois massif.\n"
        "  entretien    nettoyage localise, les housses ne se retirent pas\n"
        "  cout / prix  55,39 € / 169 € = x3,05, soit +54 % du plafond Amazon FR\n"
        "  preuve       +4 000 ventes, 4,9 sur 5 cote fournisseur\n\n"
        "Aucune phrase de la maquette ne depasse ce tableau.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles, le produit porte le mecanisme :\n"
        "  8  les cotes au centimetre : c'est LA fiche qui peut le dire. Trois cotes\n"
        "     publiees, la hauteur, l'emprise au sol et le poids. La bande 3 est batie\n"
        "     dessus, et repond au verbatim « chaton de 7 mois deja trop gros ».\n"
        "  5  le canape griffe : sept poteaux sisal plus un griffoir au pied\n"
        "  4  « rien ne garantit qu'il s'y installe » : hauteur, sisal, poste d'observation\n"
        "  1  partiellement : les 10 kg annonces repondent a « il se renverse ».\n"
        "     MAIS la structure est en panneau de particules : interdiction d'ecrire\n"
        "     « la vis tient dans le bois », qui est l'argument du Massif, pas celui-ci.\n\n"
        "Ecartes, faute de donnee :\n"
        "  7  le montage en X minutes : non constate\n"
        "  2 et 9  les pieces d'usure : compatibilite du poteau de rechange non constatee\n"
        " 10  l'absence d'odeur : non constate\n\n"
        "Emotion porteuse : le foyer a deux chats. Pas la place, la hierarchie.\n"
        "Deux chats se disputent le point haut. La fiche vend deux points hauts."),
}

# ------------------------------------------------------------ A3, sol au plafond

SPECS["a3"] = {
    "titre": "Arbre à chat du sol au plafond, 5 niveaux",
    "court": "Sol au plafond",
    "prix": "149,00 €",
    "fil": "Arbres à chat",
    "n_visuels": 10,
    "packshot": ("a3-packshot.jpg", "Arbre à chat cactus du sol au plafond, vue d'ensemble sur fond neutre"),
    "grille": [
        ("a3-salon.jpg", "Arbre à chat cactus calé du sol au plafond dans un salon parisien habité"),
        ("a3-plafond.jpg", "Embout réglable de l'arbre à chat pressé contre le plafond, sans perçage"),
        ("a3-matiere.jpg", "Corde de sisal verte du tronc cactus, détail de matière"),
        ("a3-hamac.jpg", "Chat endormi dans le hamac suspendu en haut de l'arbre cactus"),
        ("a3-carton.jpg", "Carton de livraison de l'arbre à chat cactus dans l'entrée"),
    ],
    "bullets": [
        ('Calé entre le sol et le plafond', ''),
        ('Rien à percer, rien à visser', ''),
        ('Le tronc est gainé de sisal', ''),
        ('Cinq niveaux et un hamac', ''),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ('Calé entre le sol et le plafond', ''),
        ('Rien à percer, rien à visser', ''),
        ('Le tronc est gainé de sisal', ''),
        ('Cinq niveaux et un hamac', ''),
        BULLET_CANAPE,
    ],
    "source_prix": SOURCE_PRIX,
    "carton": CARTON,
    "garantie": GARANTIE,
    "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "Cinq niveaux",
         "titre": "Dans un petit appartement, la place ne s'étale pas. Elle monte.",
         "chapo": "Un arbre classique mange un mètre carré de salon. Celui-ci occupe la colonne d'air "
                  "entre votre parquet et votre plafond, celle que personne n'utilise.",
         "colonnes": [
             ("Le hamac", "Tout en haut, sous le plafond. Le point que le chat atteint en dernier."),
             ("Les plateaux", "Cinq niveaux échelonnés le long du tronc, pour monter par étapes."),
             ("Le tronc", "Gainé de corde de sisal sur la hauteur. On griffe en montant."),
             ("Le sol", "Une embase, et c'est tout. Le reste de la pièce vous reste."),
         ],
         "image": "a3-salon.jpg",
         "alt": "Arbre à chat cactus calé du sol au plafond dans un salon parisien habité"},
        {"type": "texte_image", "kicker": "Les matières",
         "titre": "De la corde de sisal sur le tronc, un embout réglable sous le plafond",
         "chapo": "Le sisal est une fibre végétale. Elle accroche la griffe et elle s'effiloche, "
                  "ce qui est exactement son travail : s'user à la place de l'accoudoir. En haut, "
                  "un embout se visse jusqu'à venir en appui contre le plafond.",
         "specs": [("Hauteur", "réglable, sol au plafond"), ("Niveaux", "cinq, plus un hamac"),
                   ("Tronc", "gainé de corde de sisal"), ("Fixation", "en appui, sans perçage"),
                   ("Montage", "par vos soins, visserie fournie")],
         "image": "a3-matiere.jpg",
         "alt": "Corde de sisal verte du tronc cactus, détail de matière"},
        {"type": "image_texte", "kicker": "Sans perçage",
         "titre": "Aucun trou dans le mur, aucune caution en jeu",
         "paras": [
             "C'est la question que se pose tout locataire avant d'acheter de la hauteur pour son "
             "chat. Ici elle ne se pose pas : rien ne se visse dans le mur ni dans le plafond. "
             "L'arbre tient par pression entre les deux.",
             "Il se démonte comme il se pose. Vous déménagez, il vous suit, et le plafond ne garde "
             "aucune trace du passage.",
         ],
         "note": "Le fabricant ne publie ni l'empreinte au sol, ni la charge admissible du hamac. "
                 "Les cotes arrivent ici dès qu'on les mesure sur pièce.*",
         "image": "a3-plafond.jpg",
         "alt": "Embout réglable de l'arbre à chat pressé contre le plafond, sans perçage"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur cet arbre du sol au plafond",
         "questions": [
             ("Il tient vraiment sans percer ?",
              "Il tient par appui : l'embout haut se règle jusqu'à venir en pression contre le "
              "plafond, et l'embase répartit la charge au sol. Rien ne se visse ni dans le mur ni "
              "dans le plafond, c'est ce qui le rend compatible avec une location."),
             ("Et si mon plafond est très haut ?",
              "La hauteur se règle, mais dans une plage. Le fabricant ne publie pas ses limites "
              "hautes et basses.* Écrivez-nous avec la hauteur sous plafond de votre pièce avant de "
              "commander, on vérifie ensemble."),
             FAQ_ADOPTION,
         ]},
    ],
    "canvas": canvas(
        "Sol au plafond · desktop 1440", "Sol au plafond · mobile 390", 5600, 7200,
        "ARBRE A CHAT DU SOL AU PLAFOND, 5 NIVEAUX · 149 €\n"
        "Vague 1 des arbres. Modele cactus, vert.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  reference    AliExpress 1005010173549875\n"
        "  hauteur      REGLABLE, en appui entre le sol et le plafond. Aucune cote publiee.\n"
        "  niveaux      cinq, plus un hamac suspendu en haut\n"
        "  tronc        gaine de corde de sisal\n"
        "  fixation     par pression, embout reglable. AUCUN percage.\n"
        "  montage      par vos soins, visserie fournie\n"
        "  cout / prix  49,69 € / 149 € = x3,00, soit +149 % du plafond Amazon FR\n"
        "  preuve       +900 ventes, 4,9 sur 5 cote fournisseur\n\n"
        "Aucune phrase de la maquette ne depasse ce tableau.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles, le produit porte le mecanisme :\n"
        "  6  « pas de trous dans les murs, pas de sueur froide pour les locataires ».\n"
        "     C'est LE produit du catalogue qui porte cet argument le plus fort : il ne\n"
        "     tient par aucune vis. La bande 3 est batie dessus.\n"
        "  5  le canape griffe : le tronc est gaine de sisal sur toute la hauteur\n"
        "  4  « rien ne garantit qu'il s'y installe » : hauteur, sisal, poste d'observation\n\n"
        "Ecartes, faute de donnee, et c'est le point dur :\n"
        "  8  les cotes : le fabricant ne publie NI l'empreinte au sol, NI la plage de\n"
        "     hauteur reglable, NI la charge du hamac. La FAQ transforme le manque en\n"
        "     invitation a nous ecrire plutot qu'en aveu.\n"
        "  1  la non-bascule : un arbre en appui ne se renverse pas de la meme facon,\n"
        "     mais rien n'est mesure. On n'ecrit rien.\n"
        "  7  le montage en X minutes : non constate\n"
        "  2 et 9  les pieces d'usure : non constate sur cette reference\n\n"
        "Emotion porteuse : echelle 2 et 3 melees, le petit appartement.\n"
        "Le maitre veut de la hauteur pour son chat sans sacrifier son metre carre\n"
        "ni sa caution. L'angle est la colonne d'air que personne n'utilise."),
}

# ---------------------------------------------------------------- A4, compact

SPECS["a4"] = {
    "titre": "Arbre à chat compact, 2 configurations",
    "court": "Arbre compact",
    "prix": "129,00 €",
    "fil": "Arbres à chat",
    "n_visuels": 10,
    "packshot": ("a4-packshot.jpg", "Arbre à chat compact gris, vue d'ensemble sur fond neutre"),
    "grille": [
        ("a4-salon.jpg", "Arbre à chat compact gris dans un salon parisien habité, le chat sur le perchoir"),
        ("a4-niche.jpg", "Chat installé dans la niche fermée de l'arbre à chat compact"),
        ("a4-matiere.jpg", "Peluche grise et poteau en sisal beige, détail de matière"),
        ("a4-hauteur.jpg", "Arbre à chat compact de 71,8 cm posé au sol du salon"),
        ("a4-carton.jpg", "Carton de livraison de l'arbre à chat compact dans l'entrée"),
    ],
    "bullets": [
        ('Niche de 34 × 27 × 30 cm*', ''),
        ('Deux configurations de montage', ''),
        ('Le sisal prend les griffes', ', pas le canapé'),
        ('71,8 cm, base 38 × 27 cm*', ''),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ('Niche de 34 × 27 × 30 cm*', ''),
        ('Deux configurations de montage', ''),
        ('Le sisal prend les griffes', ', pas le canapé'),
        ('71,8 cm, base 38 × 27 cm*', ''),
        BULLET_CANAPE,
    ],
    "source_prix": SOURCE_PRIX,
    "carton": CARTON,
    "garantie": GARANTIE,
    "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "Chaque cote, en clair",
         "titre": "« Il ne pourra pas s'allonger dans le panier. » Ici, vous le savez avant de payer.",
         "chapo": "C'est la mauvaise surprise du déballage, et le reproche qui revient le plus dans "
                  "les avis du marché. Le fabricant de celui-ci publie toutes ses cotes. Sortez un "
                  "mètre, mesurez votre chat couché, comparez.*",
         "colonnes": [
             ("Hauteur", "71,8 cm au total. Un meuble bas, pas une tour."),
             ("Base", "38 × 27 cm. L'empreinte d'une boîte à chaussures."),
             ("Niche", "34 × 27 × 30 cm. La cote qui décide si votre chat y dort."),
             ("Plateau", "37 × 30 cm. De quoi s'asseoir et surveiller."),
         ],
         "image": "a4-salon.jpg",
         "alt": "Arbre à chat compact gris dans un salon parisien habité, le chat sur le perchoir"},
        {"type": "texte_image", "kicker": "Les matières",
         "titre": "Du sisal beige sur les poteaux, de la peluche grise sur les couchages",
         "chapo": "Le sisal est une fibre végétale. Elle accroche la griffe et elle s'effiloche, "
                  "ce qui est exactement son travail : s'user à la place de l'accoudoir. Les "
                  "couchages sont habillés de peluche grise.",
         "specs": [("Hauteur", "71,8 cm*"), ("Base", "38 × 27 cm*"),
                   ("Niche", "34 × 27 × 30 cm*"), ("Plateau", "37 × 30 cm*"),
                   ("Poteaux", "27,5 et 34 cm, gainés de sisal*"),
                   ("Montage", "par vos soins, deux configurations")],
         "image": "a4-matiere.jpg",
         "alt": "Peluche grise et poteau en sisal beige, détail de matière"},
        {"type": "image_texte", "kicker": "Deux configurations",
         "titre": "Le même carton, deux façons de l'assembler",
         "paras": [
             "Les modules se montent en hauteur, ou côte à côte. Un angle de studio n'appelle pas "
             "le même assemblage qu'un bout de couloir, et vous décidez au moment du montage, pas "
             "au moment de la commande.",
             "Le montage se refait. Si la première disposition ne lui plaît pas, vous démontez et "
             "vous recommencez dans l'autre sens, avec la même visserie.",
         ],
         "note": "Les cinq cotes ci-dessus sont celles publiées par le fabricant. Nous ne les avons "
                 "pas encore mesurées nous-mêmes sur pièce.*",
         "image": "a4-niche.jpg",
         "alt": "Chat installé dans la niche fermée de l'arbre à chat compact"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur cet arbre compact",
         "questions": [
             ("Mon chat est grand, il tiendra dans la niche ?",
              "La niche fait 34 cm sur 27, sur 30 de haut.* Mesurez votre chat couché en boule, du "
              "museau à la base de la queue : s'il tient dans 34 cm, il y dormira. C'est la seule "
              "réponse honnête, et elle est chiffrée."),
             ("Il est assez haut pour lui ?",
              "Non, si vous cherchez un poste d'observation : 71,8 cm, c'est la hauteur d'un plan "
              "de travail. C'est un arbre pour un petit espace ou un chaton. Pour de la hauteur, "
              "regardez plutôt les modèles de 170 et 184 cm."),
             FAQ_CARTON,
         ]},
    ],
    "canvas": canvas(
        "Arbre compact · desktop 1440", "Arbre compact · mobile 390", 5600, 7200,
        "ARBRE A CHAT COMPACT, 2 CONFIGURATIONS · 129 €\n"
        "Vague 1 des arbres. Gris, entree de gamme haute.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  reference    AliExpress 1005006864981420\n"
        "  hauteur      71,8 cm\n"
        "  base         38 x 27 cm\n"
        "  niche        34 x 27 x 30 cm\n"
        "  plateau      37 x 30 cm\n"
        "  poteaux      27,5 et 34 cm, gaines de sisal\n"
        "  matieres     peluche grise, sisal beige\n"
        "  montage      deux configurations, par vos soins\n"
        "  cout / prix  40,19 € / 129 € = x3,21, soit +126 % du plafond Amazon FR\n"
        "  preuve       +500 ventes, 4,8 sur 5 cote fournisseur\n\n"
        "TOUTES les cotes sont publiees, c'est la seule fiche du catalogue dans ce cas.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles, le produit porte le mecanisme :\n"
        "  8  LES COTES AU CENTIMETRE. C'est le differenciateur de cette fiche et le\n"
        "     seul endroit du catalogue ou le probleme 8 se resout completement.\n"
        "     Verbatims : « chaton de 7 mois deja trop gros », « les cases pas adaptees\n"
        "     aux gros chats », « il ne pourra pas s'allonger dans le panier ».\n"
        "     La bande 1 EST la reponse, cote par cote. La FAQ 1 aussi.\n"
        "  5  le canape griffe : deux poteaux gaines de sisal\n"
        "  4  « rien ne garantit qu'il s'y installe » : niche, perchoir, reprise 30 jours\n\n"
        "Ecartes, faute de donnee :\n"
        "  1  la non-bascule : aucun poids publie\n"
        "  7  le montage en X minutes : non constate\n"
        "  2 et 9  les pieces d'usure : non constate sur cette reference\n"
        " 10  l'absence d'odeur : non constate\n\n"
        "ARBITRAGE ASSUME, FAQ 2 : la fiche dit qu'a 71,8 cm ce n'est PAS un poste\n"
        "d'observation, et renvoie vers les 170 et 184 cm. On perd la vente ici, on la\n"
        "garde dans le catalogue, et on evite un retour. Interdit du BRIEF : promettre\n"
        "de la hauteur a un produit qui n'en a pas.",
        "ECART A INSTRUIRE\n\n"
        "Le sourcing du 30/08 note A5 comme « doublon de gamme avec A4 ». Les deux\n"
        "maquettes ont ete ecrites separement pour verifier : A4 tient par les cotes\n"
        "publiees et le petit espace, A5 par la double niche et le duo de chats.\n"
        "Les angles ne se recouvrent pas, mais les produits se ressemblent en rayon.\n"
        "A trancher au moment de choisir lesquels partent au lancement."),
}

# --------------------------------------------------------------- A5, double niche

SPECS["a5"] = {
    "titre": "Arbre à chat multi-niveaux, double niche",
    "court": "Double niche",
    "prix": "139,00 €",
    "fil": "Arbres à chat",
    "n_visuels": 10,
    "packshot": ("a5-packshot.jpg", "Arbre à chat multi-niveaux gris, vue d'ensemble sur fond neutre"),
    "grille": [
        ("a5-salon.jpg", "Arbre à chat gris dans un salon parisien habité, le chat sur le plateau rond"),
        ("a5-niche.jpg", "Chat installé dans la niche fermée de l'arbre à chat gris"),
        ("a5-matiere.jpg", "Peluche grise et poteau en sisal beige, détail de matière"),
        ("a5-perchoir.jpg", "Perchoir supérieur à rebord de l'arbre à chat gris"),
        ("a5-carton.jpg", "Carton de livraison de l'arbre à chat gris dans l'entrée"),
    ],
    "bullets": [
        ('Deux niches fermées', ' : chacun la sienne'),
        ('Un perchoir à rebord tout en haut', ''),
        ('Le sisal prend les griffes', ', pas le canapé'),
        ('Une corde suspendue pour jouer seul', ''),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ('Deux niches fermées', ' : chacun la sienne'),
        ('Un perchoir à rebord tout en haut', ''),
        ('Le sisal prend les griffes', ', pas le canapé'),
        ('Une corde suspendue pour jouer seul', ''),
        BULLET_CANAPE,
    ],
    "source_prix": SOURCE_PRIX,
    "carton": CARTON,
    "garantie": GARANTIE,
    "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "Deux niches",
         "titre": "Deux chats ne se partagent pas une cachette. Ils s'en disputent une.",
         "chapo": "Une niche pour deux, c'est une niche pour le plus fort. Celui-ci en porte deux, "
                  "fermées, à des hauteurs différentes, plus un perchoir au sommet. Trois places "
                  "où se retirer au lieu d'une.",
         "colonnes": [
             ("Le perchoir", "En haut, à rebord. Le point que le dominant occupe, et il le sait."),
             ("La niche haute", "Fermée. Se cacher sans renoncer à la hauteur."),
             ("La niche basse", "Fermée aussi. Celle du chat qui préfère qu'on l'oublie."),
             ("La corde", "Suspendue le long du tronc. Le jeu qui ne demande personne."),
         ],
         "image": "a5-salon.jpg",
         "alt": "Arbre à chat gris dans un salon parisien habité, le chat sur le plateau rond"},
        {"type": "texte_image", "kicker": "Les matières",
         "titre": "Du sisal beige sur les poteaux, de la peluche grise sur les couchages",
         "chapo": "Le sisal est une fibre végétale. Elle accroche la griffe et elle s'effiloche, "
                  "ce qui est exactement son travail : s'user à la place de l'accoudoir. Les niches "
                  "et les plateaux sont habillés de peluche grise.",
         "specs": [("Couchages", "deux niches fermées, un perchoir"),
                   ("Perchoir", "supérieur, à rebord"),
                   ("Poteaux", "gainés de sisal beige"),
                   ("Jeu", "une corde suspendue le long du tronc"),
                   ("Montage", "par vos soins, visserie fournie")],
         "image": "a5-matiere.jpg",
         "alt": "Peluche grise et poteau en sisal beige, détail de matière"},
        {"type": "image_texte", "kicker": "Le rebord",
         "titre": "Un perchoir à rebord, pas une planche",
         "paras": [
             "Un chat qui dort en hauteur se détend quand il ne risque pas de glisser. Le plateau "
             "du sommet porte un rebord sur son pourtour : il s'y couche en boule contre le bord "
             "au lieu de rester en équilibre au milieu.",
             "C'est un détail de dessin, et c'est souvent ce qui décide s'il y monte deux fois ou "
             "s'il retourne sur le dossier du canapé.",
         ],
         "note": "Le fabricant ne publie ni la hauteur totale, ni les cotes des niches, ni le poids. "
                 "Elles arrivent ici dès qu'on les mesure sur pièce.*",
         "image": "a5-perchoir.jpg",
         "alt": "Perchoir supérieur à rebord de l'arbre à chat gris"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur cet arbre à double niche",
         "questions": [
             ("Mes deux chats vont-ils se le partager ?",
              "C'est le pari de ce modèle : deux niches fermées à des hauteurs différentes plus un "
              "perchoir, soit trois retraites au lieu d'une. Ça ne réconcilie pas deux chats qui se "
              "détestent, ça leur évite d'avoir à choisir."),
             ("Quelle taille fait-il exactement ?",
              "Le fabricant ne publie pas ses cotes.* Si la place est votre contrainte principale, "
              "prenez plutôt l'arbre compact, dont les cinq cotes sont affichées au centimètre."),
             FAQ_ADOPTION,
         ]},
    ],
    "canvas": canvas(
        "Double niche · desktop 1440", "Double niche · mobile 390", 5600, 7200,
        "ARBRE A CHAT MULTI-NIVEAUX, DOUBLE NICHE · 139 €\n"
        "Vague 1 des arbres. Gris.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  reference    AliExpress 1005008824677113\n"
        "  couchages    DEUX niches fermees, un perchoir superieur a rebord\n"
        "  poteaux      gaines de sisal beige\n"
        "  jeu          une corde suspendue le long du tronc\n"
        "  matieres     peluche grise, sisal beige\n"
        "  cotes        AUCUNE publiee par le fabricant\n"
        "  cout / prix  45,19 € / 139 € = x3,08, soit +132 % du plafond Amazon FR\n"
        "  preuve       +500 ventes, 4,6 sur 5 cote fournisseur.\n"
        "               C'est la note la plus basse des six arbres. A surveiller aux\n"
        "               premiers retours, pas a afficher.\n\n"
        "Aucune phrase de la maquette ne depasse ce tableau.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles, le produit porte le mecanisme :\n"
        "  5  le canape griffe : poteaux gaines de sisal\n"
        "  4  « rien ne garantit qu'il s'y installe » : le rebord du perchoir est un vrai\n"
        "     mecanisme d'adoption, un chat se couche contre un bord, pas au milieu\n"
        "     d'une planche. La bande 3 est batie dessus.\n\n"
        "Ecartes, faute de donnee :\n"
        "  8  les cotes : le fabricant n'en publie AUCUNE. La FAQ 2 assume et renvoie\n"
        "     vers l'arbre compact, qui les affiche toutes. On perd la vente ici, on la\n"
        "     garde dans le catalogue.\n"
        "  1  la non-bascule : aucun poids publie\n"
        "  7  le montage en X minutes : non constate\n"
        "  2 et 9  les pieces d'usure : non constate sur cette reference\n\n"
        "Emotion porteuse : le foyer a deux chats, cote hierarchie.\n"
        "Angle distinct de l'A1, qui vend deux chats PAR LA HAUTEUR. Celui-ci vend deux\n"
        "chats PAR LE NOMBRE DE RETRAITES. Deux niches fermees, pas deux perchoirs."),
}

# ------------------------------------------------------------------- A6, tour-nid

SPECS["a6"] = {
    "titre": "Arbre à chat, nid fermé, entrée de gamme",
    "court": "Tour-nid",
    "prix": "99,00 €",
    "fil": "Arbres à chat",
    "n_visuels": 10,
    "packshot": ("a6-packshot.jpg", "Tour-nid pour chat en feutre camel, vue d'ensemble sur fond neutre"),
    "grille": [
        ("a6-salon.jpg", "Tour-nid en feutre camel dans un salon parisien habité, le chat sur le plateau du haut"),
        ("a6-nid.jpg", "Chat installé dans le nid fermé, ouverture ronde et pompon suspendu"),
        ("a6-matiere.jpg", "Feutre épais camel et tenon de bois clair, détail de matière"),
        ("a6-modules.jpg", "Les modules empilés de la tour-nid et leurs tenons de bois"),
        ("a6-carton.jpg", "Carton de livraison de la tour-nid dans l'entrée"),
    ],
    "bullets": [
        ('Du feutre et du bois', ''),
        ('Un nid fermé pour un chaton', ''),
        ('La paroi de feutre se gratte', ''),
        ("Des modules qui s'empilent", ''),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ('Du feutre et du bois', ''),
        ('Un nid fermé pour un chaton', ''),
        ('La paroi de feutre se gratte', ''),
        ("Des modules qui s'empilent", ''),
        BULLET_CANAPE,
    ],
    "source_prix": SOURCE_PRIX,
    "carton": [
        ("Guide « Les 7 premiers jours »", "Pour qu'il soit adopté, pas ignoré", "OFFERT"),
        ("Jouet à mâcher à l'herbe à chat", "De quoi l'attirer dessus le premier jour", "OFFERT"),
        ("Les modules et leurs tenons", "Ils s'emboîtent, rien à visser", "INCLUS"),
    ],
    "garantie": GARANTIE,
    "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "Un premier arbre",
         "titre": "Le premier arbre décide si le chaton en voudra d'autres.",
         "chapo": "Un chaton n'a pas besoin de trois mètres de hauteur. Il a besoin d'un endroit "
                  "fermé où il se sent invisible, et de quelque chose à escalader qui ne bouge pas "
                  "sous lui.",
         "colonnes": [
             ("Le nid", "Fermé, ouverture ronde, un pompon suspendu à l'entrée."),
             ("Le module bas", "Une ouverture carrée, une deuxième cachette au ras du sol."),
             ("Le plateau", "Au sommet. La hauteur qu'un chaton atteint sans se faire peur."),
             ("Les parois", "En feutre épais. C'est là qu'il gratte, et ça se voit à l'usage."),
         ],
         "image": "a6-salon.jpg",
         "alt": "Tour-nid en feutre camel dans un salon parisien habité, le chat sur le plateau du haut"},
        {"type": "texte_image", "kicker": "Les matières",
         "titre": "Du feutre épais camel, des tenons de bois clair",
         "chapo": "Pas de moquette grise, pas de peluche synthétique, pas de plastique. Les modules "
                  "sont en feutre épais et s'emboîtent sur des tenons de bois clair, visibles. "
                  "C'est ce qui lui permet de rester dans une pièce qu'on montre.",
         "specs": [("Matière", "feutre épais camel"), ("Assemblage", "tenons de bois clair"),
                   ("Couchages", "un nid fermé, un module bas ouvert"),
                   ("Griffade", "la paroi en feutre"),
                   ("Montage", "modules empilés, par vos soins")],
         "image": "a6-matiere.jpg",
         "alt": "Feutre épais camel et tenon de bois clair, détail de matière"},
        {"type": "image_texte", "kicker": "Les modules",
         "titre": "Trois blocs qui s'empilent, et rien qui dépasse",
         "paras": [
             "La tour se monte en empilant ses modules sur des tenons de bois. Il n'y a ni équerre, "
             "ni tige filetée, ni poteau à visser : c'est ce qui la rend montable en une fois, et "
             "démontable de la même façon.",
             "Elle occupe l'emprise d'un module, pas davantage. Dans une chambre d'étudiant ou un "
             "coin de salon, c'est souvent la seule forme qui passe.",
         ],
         "note": "Le fabricant ne publie ni la hauteur, ni l'emprise au sol, ni les cotes du nid. "
                 "Elles arrivent ici dès qu'on les mesure sur pièce.*",
         "image": "a6-modules.jpg",
         "alt": "Les modules empilés de la tour-nid et leurs tenons de bois"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur cette tour-nid",
         "questions": [
             ("Il n'y a pas de sisal ?",
              "Non, et c'est volontaire sur ce modèle : la griffade se fait sur la paroi en feutre. "
              "Si vous cherchez du sisal, tous nos autres arbres en portent, et le griffoir vertical "
              "se pose à côté de celui-ci pour 44,90 €."),
             ("C'est pour un chaton ou pour un chat adulte ?",
              "Pour un chaton, un chat âgé, ou un adulte qui vit dans peu de mètres carrés. Un chat "
              "adulte en pleine forme qui cherche de la hauteur sera mieux sur un modèle de 170 ou "
              "184 cm."),
             FAQ_CARTON,
         ]},
    ],
    "canvas": canvas(
        "Tour-nid · desktop 1440", "Tour-nid · mobile 390", 5600, 7200,
        "ARBRE A CHAT, NID FERME, ENTREE DE GAMME · 99 €\n"
        "Vague 1 des arbres. Tour-nid en feutre camel. Marche d'entree du catalogue.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  reference    AliExpress 1005010285586174, variante camel\n"
        "  matiere      FEUTRE epais camel, tenons de bois clair\n"
        "  griffade     la paroi en feutre. IL N'Y A PAS DE SISAL SUR CE PRODUIT.\n"
        "  couchages    un nid ferme a ouverture ronde, un module bas a ouverture carree\n"
        "  assemblage   modules empiles sur tenons\n"
        "  cotes        AUCUNE publiee par le fabricant\n"
        "  cout / prix  31,99 € / 99 € = x3,09, soit +147 % du plafond Amazon FR\n"
        "  preuve       +1 000 ventes, 4,9 sur 5 cote fournisseur\n\n"
        "Aucune phrase de la maquette ne depasse ce tableau.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles, le produit porte le mecanisme :\n"
        "  3  « ma mere n'en veut pas dans le salon », « couleur moche ». Le feutre camel\n"
        "     et les tenons de bois apparents portent vraiment cet argument, la ou les\n"
        "     cinq autres arbres sont en peluche sur panneau. La bande 2 est batie dessus.\n"
        "  5  le canape griffe, MAIS reformule : c'est le FEUTRE qui encaisse, pas le sisal.\n"
        "  4  « rien ne garantit qu'il s'y installe » : le nid ferme est le mecanisme\n"
        "     d'adoption le plus fiable chez un chaton.\n\n"
        "Ecartes, faute de donnee :\n"
        "  8  les cotes : aucune publiee\n"
        "  1  la non-bascule : aucun poids publie\n"
        "  7  le montage en X minutes : non constate\n"
        "  2 et 9  les pieces d'usure : non constate\n\n"
        "Emotion porteuse : le premier achat. Le maitre vient d'adopter, il ne sait pas\n"
        "encore ce que son chat aimera, il ne veut pas se tromper de 200 €.",
        "CORRECTION APPORTEE LE 02/09\n\n"
        "Le bullet canape avait ete pose ici le 01/09 dans sa formule unique :\n"
        "« le sisal encaisse a sa place ». CE PRODUIT N'A PAS DE SISAL. Sa surface de\n"
        "griffade est en feutre. La formule est donc reecrite sur cette seule fiche,\n"
        "« le feutre encaisse a sa place », et le metachamp a ete corrige en base.\n\n"
        "Consequence sur la regle : la formule reste unique mot pour mot sur les 16\n"
        "fiches a sisal. A6 fait exception pour une raison factuelle, pas de style.\n"
        "La FAQ 1 assume l'absence de sisal au lieu de la masquer, et renvoie vers le\n"
        "griffoir vertical a 44,90 €, qui se pose a cote."),
}

# ------------------------------------------------------------------ A2, 170 cm

SPECS["a2"] = {
    "titre": "Arbre à chat 170 cm multi-niveaux",
    "court": "Arbre 170 cm",
    "prix": "199,00 €",
    "fil": "Arbres à chat",
    "n_visuels": 10,
    "packshot": ("a2-packshot.jpg", "Arbre à chat 170 cm beige, vue d'ensemble sur fond neutre"),
    "grille": [
        ("a2-salon.jpg", "Arbre à chat 170 cm dans un salon parisien habité, le chat sur le perchoir haut"),
        ("a2-hauteur.jpg", "Arbre à chat de 170 cm annoncés posé contre le mur du salon"),
        ("a2-matiere.jpg", "Peluche beige et poteau en sisal naturel, détail de matière"),
        ("a2-niche.jpg", "Chat installé dans la niche fermée de l'arbre à chat 170 cm"),
        ("a2-carton.jpg", "Carton de livraison de l'arbre à chat 170 cm dans l'entrée"),
    ],
    "bullets": [
        ('170 cm, il voit tout de là-haut*', ''),
        ('Le sisal prend les griffes', ', pas le canapé'),
        ('Chacun son étage', ' : niche, panier, hamac'),
        ('Il tient debout seul', ' : rien à percer'),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ('170 cm, il voit tout de là-haut*', ''),
        ('Le sisal prend les griffes', ', pas le canapé'),
        ('Chacun son étage', ' : niche, panier, hamac'),
        ('Il tient debout seul', ' : rien à percer'),
        BULLET_CANAPE,
    ],
    "source_prix": SOURCE_PRIX,
    "carton": CARTON,
    "garantie": GARANTIE,
    "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "À chaque étage son usage",
         "titre": "Un chat d'appartement ne veut pas un meuble de plus. Il veut un poste d'observation.",
         "chapo": "Il dort en hauteur parce que c'est là qu'il se sent en sécurité, et il surveille "
                  "la pièce parce que c'est son métier. Les 170 cm annoncés servent à ça, pas à "
                  "impressionner le salon.*",
         "colonnes": [
             ("En haut", "Le perchoir. La vue sur toute la pièce, et personne au-dessus de lui."),
             ("Au milieu", "Le panier suspendu et le hamac. Deux façons de dormir sans toucher le sol."),
             ("En bas", "La niche fermée. L'endroit où disparaître quand la maison reçoit."),
             ("Partout", "Les poteaux habillés de sisal. Sur toute la hauteur, pas seulement au pied."),
         ],
         "image": "a2-salon.jpg",
         "alt": "Arbre à chat 170 cm dans un salon parisien habité, le chat sur le perchoir haut"},
        {"type": "texte_image", "kicker": "Les matières",
         "titre": "Du sisal naturel sur les poteaux, de la peluche sur les plateformes",
         "chapo": "Le sisal est une fibre végétale. Elle accroche la griffe, elle s'effiloche, et "
                  "c'est exactement ce qu'on lui demande : s'user à la place de l'accoudoir. Les "
                  "plateformes sont habillées de peluche beige, le tapis se lave.*",
         "specs": [("Hauteur", "170 cm annoncés*"), ("Poteaux", "habillés de sisal naturel"),
                   ("Couchages", "niche, panier suspendu, hamac"),
                   ("Entretien", "tapis lavable annoncé*"),
                   ("Montage", "par vos soins, visserie fournie")],
         "image": "a2-matiere.jpg",
         "alt": "Peluche beige et poteau en sisal naturel, détail de matière"},
        {"type": "image_texte", "kicker": "Pourquoi 170 cm",
         "titre": "Assez haut pour qu'il monte, autoportant pour que vous ne perciez rien",
         "paras": [
             "Un arbre bas se contourne : le chat lui préfère la bibliothèque. À 170 cm annoncés, "
             "le perchoir devient le point le plus haut qu'il ait le droit d'occuper.*",
             "Il tient debout tout seul, posé sur sa base. Aucun trou dans le mur, aucune caution "
             "en jeu, et il déménage avec vous.",
         ],
         "note": "Le fabricant publie la hauteur et rien d'autre. Les cotes des plateformes et de "
                 "la niche arrivent ici dès qu'on les mesure sur pièce.*",
         "image": "a2-hauteur.jpg",
         "alt": "Arbre à chat de 170 cm annoncés posé contre le mur du salon"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur cet arbre à chat de 170 cm",
         "questions": [
             ("Il tient debout tout seul ?",
              "Oui. Il est autoportant, posé sur sa base large. Rien à percer, rien à visser dans "
              "le mur : c'est la raison pour laquelle il convient à une location."),
             FAQ_ADOPTION, FAQ_CARTON,
         ]},
    ],
    "canvas": canvas(
        "Arbre 170 cm · desktop 1440", "Arbre 170 cm · mobile 390", 5600, 7200,
        "ARBRE A CHAT 170 CM MULTI-NIVEAUX · 199 €\n"
        "Vague 1 des arbres, premiere du lot. Cadre de copy par produit, comme la m2.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  reference    AliExpress 1005008998367322\n"
        "  hauteur      170 cm ANNONCES par le fabricant. Seule cote publiee.\n"
        "  poteaux      habilles de sisal naturel\n"
        "  couchages    niche fermee, panier rond suspendu, hamac en toile, perchoirs etages\n"
        "  base         large, l'arbre est autoportant\n"
        "  entretien    tapis lavable ANNONCE\n"
        "  montage      par vos soins, visserie fournie\n"
        "  cout / prix  65,39 € / 199 € = x3,04, soit +184 % du plafond Amazon FR\n"
        "  preuve       +1 000 ventes, 4,9 sur 5 cote fournisseur\n\n"
        "Aucune phrase de la maquette ne depasse ce tableau.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles, le produit porte le mecanisme :\n"
        "  5  le canape griffe : les poteaux sisal prennent les griffes\n"
        "  4  « rien ne garantit qu'il s'y installe » : hauteur, sisal, poste d'observation,\n"
        "     plus la reprise 30 jours qui assume l'incertitude au lieu de la nier\n"
        "  6  « aucun trou dans le mur » : l'arbre est autoportant, argument locataire\n\n"
        "ECARTES, faute de donnee, et c'est le point dur de cette fiche :\n"
        "  8  les cotes au centimetre : le fabricant ne publie QUE la hauteur.\n"
        "     Le bullet « dimensions en clair » est donc interdit ici, alors qu'il porte\n"
        "     la fiche du Massif et celle de l'arbre compact.\n"
        "  7  le montage en X minutes : non constate\n"
        "  1  la non-bascule : demande du bois reel et un poids publie, on n'a ni l'un ni l'autre\n"
        "  2 et 9  les pieces d'usure : compatibilite non constatee sur cette reference\n"
        " 10  l'absence d'odeur : non constate\n\n"
        "Emotion porteuse : echelle 3, l'usage. Le chat vit toute sa vie dans le salon du\n"
        "maitre. L'angle : ce n'est pas un meuble de plus, c'est un poste d'observation.",
        "ECARTS A INSTRUIRE\n\n"
        "1. LE COMPARATIF DE FAMILLE NE TIENT PAS ICI.\n"
        "   ch-fiche-socle rend, pour la collection arbres, un H2 « Un arbre a chat meuble,\n"
        "   pas un objet d'animalerie ». C'est le positionnement du Massif, qui est en bois.\n"
        "   Cet arbre-ci est en panneau habille de peluche. La bande ment par heritage.\n"
        "   Cette maquette la remplace par « Pourquoi 170 cm ».\n\n"
        "2. LES ASTERISQUES N'ONT PLUS DE LEGENDE depuis le 31/08.\n\n"
        "3. LE CARROUSEL COMPTE 10 VISUELS EN LIGNE, la maquette n'en embarque que 5."),
}

# =================================================================== VAGUE 2
# Les muraux et les griffoirs. Deux differences de fond avec les arbres :
# ces produits se VISSENT, donc l'objection principale devient le percage ;
# et ils n'emportent pas le jouet, seulement le guide.

CARTON_MUR = [
    ("Guide « Les 7 premiers jours »", "Pour qu'il s'en serve, pas qu'il l'ignore", "OFFERT"),
    ("Visserie et chevilles", "Rien à acheter en plus pour le poser", "INCLUS"),
]

GARANTIE_MUR = (
    "Il ne s'en sert pas ? Repris sous 30 jours*",
    "Un mur, ça se décide. Si votre chat préfère rester au sol, on organise le retour et "
    "on rembourse, le transport est pour nous. Les trous se rebouchent, la déception non.*",
)

GARANTIE_GRIFFOIR = (
    "Il l'ignore ? Repris sous 30 jours, port compris*",
    "Un chat choisit sa zone de griffade, personne ne la choisit pour lui. Trente jours "
    "pour qu'il valide celle-ci. Sinon on organise le retour et on rembourse.*",
)

FAQ_PERCER = ("Il faut vraiment percer ?",
              "Oui. C'est le prix de la hauteur sans emprise au sol. La visserie et les chevilles "
              "sont dans le colis, et le guide explique comment repérer avant de percer. Si vous "
              "ne pouvez pas percer, regardez plutôt nos arbres autoportants.")

SPECS["m3"] = {
    "titre": "Hamac mural", "court": "Hamac mural", "prix": "49,90 €",
    "fil": "Arbres muraux", "n_visuels": 8,
    "packshot": ("m3-packshot.jpg", "Hamac mural en toile de coton et pin, vue de trois quarts sur fond neutre"),
    "grille": [
        ("m3-ou-le-poser.jpg", "Le hamac mural posé près de la fenêtre ou au-dessus du canapé"),
        ("m3-chat.jpg", "Chat couché de tout son long dans le hamac mural près de la fenêtre"),
        ("m3-coton.jpg", "Toile de coton matelassée piquée en carrés, détail de matière"),
        ("m3-fixation.jpg", "Traverse en pin du hamac mural vissée au mur, détail de fixation"),
        ("m3-cotes.jpg", "Cotes du hamac mural : 53 × 37 cm de surface de couchage"),
    ],
    "bullets": [
        ("Un hamac à hauteur de fenêtre", ""),
        ("Rien au sol", " : il se fixe au mur"),
        ("Il se pose sur un mur déjà équipé", ""),
    ],
    "bullets_mob": [
        ("Un hamac à hauteur de fenêtre", ""),
        ("Rien au sol", " : il se fixe au mur"),
        ("Il se pose sur un mur déjà équipé", ""),
    ],
    "source_prix": "",
    "carton": CARTON_MUR, "garantie": GARANTIE_MUR, "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "Où le poser",
         "titre": "La fenêtre. Un chat qui a le choix dort toujours devant la fenêtre.",
         "chapo": "Ce n'est pas une préférence de décoration, c'est une préférence de chat : de la "
                  "lumière, de la hauteur, et le trottoir à surveiller. Posez-le là d'abord.",
         "colonnes": [
             ("Devant la fenêtre", "Le premier choix. Chaleur, lumière et spectacle toute la journée."),
             ("Au-dessus du canapé", "Il vous surveille de haut, et le canapé reste à vous."),
             ("Dans un angle", "Deux murs porteurs, un couchage qui ne gêne aucun passage."),
             ("En bout de parcours", "Sur un mur déjà équipé, il devient la dernière étape du trajet."),
         ],
         "image": "m3-ou-le-poser.jpg",
         "alt": "Le hamac mural posé près de la fenêtre ou au-dessus du canapé"},
        {"type": "texte_image", "kicker": "Les matières",
         "titre": "De la toile de coton matelassée, une traverse en pin massif",
         "chapo": "La toile est écrue, matelassée et piquée en carrés, ce qui l'empêche de se creuser "
                  "en sac. La traverse et les tourillons qui la tiennent sont en pin massif, à visser "
                  "au mur. Un pompon de feutrine pend au cordon.",
         "specs": [("Surface de couchage", "53 × 37 cm*"), ("Toile", "coton écru matelassé"),
                   ("Traverse et tourillons", "pin massif"), ("Fixation", "à visser au mur"),
                   ("Détail", "un pompon de feutrine au cordon")],
         "image": "m3-coton.jpg",
         "alt": "Toile de coton matelassée piquée en carrés, détail de matière"},
        {"type": "image_texte", "kicker": "La fixation",
         "titre": "Deux tourillons de pin, une traverse, et le sol reste libre",
         "paras": [
             "Le hamac ne pose rien par terre. Toute la charge passe par la traverse vissée au mur, "
             "ce qui libère le mètre carré qu'un couchage au sol vous aurait pris.",
             "C'est aussi ce qui le rend invisible quand le chat n'est pas dedans : une pièce de "
             "bois contre le mur, pas un panier au milieu du passage.",
         ],
         "note": "La charge supportée n'est pas publiée par le fabricant, et nous ne l'avons pas "
                 "mesurée. Nous ne l'annoncerons pas tant qu'elle ne sera pas constatée.*",
         "image": "m3-fixation.jpg",
         "alt": "Traverse en pin du hamac mural vissée au mur, détail de fixation"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur ce hamac mural",
         "questions": [
             ("Quel poids de chat supporte-t-il ?",
              "Le fabricant ne publie pas cette valeur, et nous ne l'avons pas encore mesurée.* "
              "Nous ne l'annoncerons pas avant de l'avoir constatée : un chiffre de portance inventé "
              "n'a aucun sens sur un objet qui porte un animal."),
             FAQ_PERCER,
             ("Il va vraiment dedans ?",
              "S'il dort déjà en hauteur ou devant la fenêtre, la probabilité est bonne. Sinon, le "
              "guide « Les 7 premiers jours » explique comment l'y amener, et la reprise à trente "
              "jours couvre le cas où il refuse.*"),
         ]},
    ],
    "canvas": canvas("Hamac mural · desktop 1440", "Hamac mural · mobile 390", 5600, 7200,
        "HAMAC MURAL · 49,90 €\n"
        "Vague 2, les muraux.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  toile        coton ecru matelasse, pique en carres\n"
        "  ossature     traverse et tourillons en PIN MASSIF, a visser au mur\n"
        "  couchage     53 x 37 cm. Seule cote publiee.\n"
        "  detail       un pompon de feutrine suspendu au cordon\n"
        "  charge       NON PUBLIEE par le fabricant, non mesuree par nous\n"
        "  offert       le guide seul, pas de jouet\n\n"
        "Aucune phrase de la maquette ne depasse ce tableau.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles :\n"
        "  4  « rien ne garantit qu'il s'y installe ». Le hamac a un avantage rare :\n"
        "     la fenetre est un choix que le chat fait DEJA. La bande 1 part de la.\n"
        "  3  le salon : replie, c'est une piece de bois contre un mur, pas un panier\n"
        "     au milieu du passage.\n\n"
        "Ecartes :\n"
        "  5  le canape griffe : CE PRODUIT NE GRIFFE RIEN. Pas de sisal, pas de surface\n"
        "     de griffade. Il est hors du perimetre du bullet canape, et c'est pour ca\n"
        "     qu'il n'y figure pas.\n"
        "  1  la non-bascule : sans objet au mur\n"
        "  8  les cotes : seule la surface de couchage est publiee. La charge ne l'est\n"
        "     pas, et la FAQ 1 refuse de l'inventer. C'est le point le plus sensible de\n"
        "     cette fiche : un chiffre de portance faux sur un objet qui porte un animal\n"
        "     serait une faute, pas une approximation.\n\n"
        "Objection principale inversee : il faut percer. D'ou la FAQ 2."),
}

SPECS["m1"] = {
    "titre": "Parcours mural bois, 3 éléments", "court": "Parcours 3 él.", "prix": "119,00 €",
    "fil": "Arbres muraux", "n_visuels": 6,
    "packshot": ("m1-packshot.jpg", "Parcours mural bois 3 éléments : maisonnette, pont suspendu, échelle et lit rond"),
    "grille": [
        ("m1-mur-habite.jpg", "Le parcours mural posé sur un pan de mur, le chat qui traverse le pont"),
        ("m1-pont.jpg", "Chat qui traverse le pont suspendu en lattes de bois du parcours mural"),
        ("m1-maison.jpg", "Chat installé dans la maisonnette fermée en bois clair fixée au mur"),
        ("m1-lit.jpg", "Chat couché dans le lit mural rond du parcours"),
        ("m1-fixation.jpg", "Équerre en bois clair vissée au mur, détail de fixation du parcours"),
    ],
    "bullets": [
        ("Un pont, une échelle, un lit mural", ""),
        ("Il monte, votre sol ne bouge pas", ""),
        ("Sa cachette en hauteur, fermée", ""),
        ("Un seul colis, visserie comprise", ""),
    ],
    "bullets_mob": [
        ("Un pont, une échelle, un lit mural", ""),
        ("Il monte, votre sol ne bouge pas", ""),
        ("Sa cachette en hauteur, fermée", ""),
        ("Un seul colis, visserie comprise", ""),
    ],
    "source_prix": "",
    "carton": CARTON_MUR, "garantie": GARANTIE_MUR, "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "Un trajet, pas des étagères",
         "titre": "Un chat qui tourne en rond dans un appartement ne manque pas de place. Il manque de trajet.",
         "chapo": "Trois étagères vissées au hasard ne font pas un parcours. Ces éléments sont "
                  "pensés pour s'enchaîner : on monte, on traverse, on se cache, on dort.",
         "colonnes": [
             ("L'échelle", "L'entrée du parcours. C'est par là qu'il quitte le sol."),
             ("Le pont", "Des lattes de bois suspendues. La partie qu'il traverse en marchant."),
             ("La maison", "Fermée, au bout. L'endroit où il disparaît quand vous recevez."),
             ("Le lit rond", "Le couchage mural. La fin du trajet, et la vue sur la pièce."),
         ],
         "image": "m1-mur-habite.jpg",
         "alt": "Le parcours mural posé sur un pan de mur, le chat qui traverse le pont"},
        {"type": "texte_image", "kicker": "Les matières",
         "titre": "Du bois clair, des équerres qui se voient, et rien de plus",
         "chapo": "Les éléments sont en bois clair et se fixent sur des équerres apparentes. Rien "
                  "n'est caché, ce qui vous permet de vérifier ce qui tient quoi avant de laisser "
                  "un chat de cinq kilos sauter dessus.",
         "specs": [("Composition", "pont, échelle, maison fermée, lit rond"),
                   ("Fixation", "équerres à visser au mur"),
                   ("Colis", "un seul, visserie comprise"),
                   ("Origine", "expédié depuis la Pologne, donc de l'Union européenne"),
                   ("Montage", "par vos soins")],
         "image": "m1-maison.jpg",
         "alt": "Chat installé dans la maisonnette fermée en bois clair fixée au mur"},
        {"type": "image_texte", "kicker": "Avant de percer",
         "titre": "Dessinez le trajet au crayon avant de sortir la perceuse",
         "paras": [
             "L'ordre des éléments compte plus que leur nombre. Un chat monte par le point le plus "
             "bas et progresse vers le plus haut : placez l'échelle près d'un meuble d'appui, et "
             "faites finir le parcours par la maison ou le lit.",
             "Marquez les positions au crayon, faites monter le chat sur un meuble pour vérifier "
             "les écarts, et percez seulement après. Un trou mal placé se rebouche, mais un "
             "parcours mal ordonné ne s'utilise pas.",
         ],
         "note": "Cet ensemble est expédié depuis la Pologne, donc depuis l'Union européenne. Aucun "
                 "délai chiffré ne sera annoncé avant d'avoir été constaté sur une commande réelle.",
         "image": "m1-fixation.jpg",
         "alt": "Équerre en bois clair vissée au mur, détail de fixation du parcours"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur ce parcours mural",
         "questions": [
             FAQ_PERCER,
             ("Quelle différence avec le parcours en pin massif ?",
              "Celui-ci compte trois éléments et se pose sur un pan de mur. Le parcours en pin "
              "massif en compte cinq, ajoute un poteau gainé de sisal, et coûte 149 €. Si la "
              "griffade fait partie de vos raisons d'acheter, prenez celui-là."),
             ("Il tient combien de temps à monter ?",
              "Nous ne l'annoncerons pas avant de l'avoir constaté sur une commande réelle. Ce que "
              "nous savons : tout arrive dans un seul colis, visserie comprise, et rien d'autre "
              "n'est à acheter."),
         ]},
    ],
    "canvas": canvas("Parcours 3 éléments · desktop 1440", "Parcours 3 éléments · mobile 390", 5600, 7200,
        "PARCOURS MURAL BOIS, 3 ELEMENTS · 119 €\n"
        "Vague 2, les muraux.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  composition  un pont suspendu, une echelle, une maison fermee, un lit mural\n"
        "  matiere      bois clair, equerres apparentes\n"
        "  fixation     a visser au mur\n"
        "  colis        un seul, visserie comprise\n"
        "  origine      Pologne, donc Union europeenne\n"
        "  cotes        AUCUNE publiee\n"
        "  offert       le guide seul\n\n"
        "IL N'Y A PAS DE SISAL SUR CE PRODUIT. C'est ce qui le distingue du parcours\n"
        "en pin massif a 149 €, et c'est pour ca qu'il est hors du perimetre du bullet\n"
        "canape.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles :\n"
        "  4  « rien ne garantit qu'il s'y installe ». Le mecanisme est le TRAJET :\n"
        "     un chat monte du point bas vers le point haut. La bande 3 en fait une\n"
        "     methode de pose plutot qu'une promesse.\n"
        "  6  inverse : ici il FAUT percer. L'objection devient la bande 3 et la FAQ 1,\n"
        "     comme sur la m2.\n\n"
        "Ecartes :\n"
        "  5  le canape griffe : pas de sisal, pas de surface de griffade. Hors perimetre.\n"
        "  8  les cotes : aucune publiee\n"
        "  7  le montage : non constate, la FAQ 3 le dit au lieu de l'inventer\n\n"
        "ARBITRAGE ASSUME, FAQ 2 : la fiche envoie vers le parcours en pin massif a\n"
        "149 € si la griffade compte. On monte le panier moyen au lieu de vendre le\n"
        "mauvais produit."),
}

# ------------------------------------------------------------- les griffoirs

SPECS["g3"] = {
    "titre": "Griffoir mural sisal, forme feuille", "court": "Griffoir feuille", "prix": "44,90 €",
    "fil": "Griffoirs", "n_visuels": 6,
    "packshot": ("g3-packshot.jpg", "Griffoir en sisal tissé, forme feuille, vue d'ensemble sur fond neutre"),
    "grille": [
        ("g3-ou-ca-se-pose.jpg", "Griffoir feuille fixé au mur ou posé à plat au sol"),
        ("g3-chat.jpg", "Chat qui griffe le griffoir feuille fixé au mur du salon"),
        ("g3-matiere.jpg", "Sisal tissé serré et nervures brodées du griffoir feuille, détail de matière"),
    ],
    "bullets": [
        ("Fini le papier peint griffé", ""),
        ("Posé là où il griffe debout", ""),
        ("Une forme feuille, pas un accessoire", ""),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ("Fini le papier peint griffé", ""),
        ("Posé là où il griffe debout", ""),
        ("Une forme feuille, pas un accessoire", ""),
        BULLET_CANAPE,
    ],
    "source_prix": SOURCE_PRIX,
    "carton": CARTON_MUR, "garantie": GARANTIE_GRIFFOIR, "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "Où ça se pose",
         "titre": "Un chat ne griffe pas n'importe où. Il griffe toujours au même endroit.",
         "chapo": "C'est une bonne nouvelle : la zone est déjà désignée, vous n'avez pas à la "
                  "choisir. Regardez le mur ou le canapé, trouvez les traces, et posez le griffoir "
                  "dessus.",
         "colonnes": [
             ("Sur SA zone", "Là où les marques sont déjà. Ailleurs, il l'ignorera."),
             ("À sa hauteur", "Un chat griffe debout, bras tendus. Le griffoir monte avec lui."),
             ("Au mur", "Il protège la cloison et le papier peint derrière."),
             ("Ou à plat", "Posé au parquet, pour un chat qui griffe couché."),
         ],
         "image": "g3-ou-ca-se-pose.jpg",
         "alt": "Griffoir feuille fixé au mur ou posé à plat au sol"},
        {"type": "texte_image", "kicker": "La matière",
         "titre": "Du sisal tissé serré, avec des nervures brodées",
         "chapo": "Le sisal est une fibre végétale : elle accroche la griffe et elle s'effiloche, "
                  "ce qui est exactement son travail. Tissé serré, il tient plus longtemps qu'une "
                  "corde enroulée. Les nervures sont brodées, pas imprimées.",
         "specs": [("Matière", "sisal naturel tissé"), ("Forme", "feuille, nervures brodées"),
                   ("Pose", "au mur ou à plat au sol"),
                   ("Fixation", "au mur, visserie fournie"),
                   ("Collection", "se combine avec la souris")],
         "image": "g3-matiere.jpg",
         "alt": "Sisal tissé serré et nervures brodées du griffoir feuille, détail de matière"},
        {"type": "image_texte", "kicker": "Un objet",
         "titre": "Une feuille sur un mur. Personne ne devine que c'est pour le chat.",
         "paras": [
             "C'est le reproche qui revient partout : on refuse un accessoire d'animalerie dans un "
             "salon qu'on montre. Une forme découpée en sisal sur un mur crème se lit comme une "
             "décoration murale, et ça n'enlève rien à sa fonction.",
             "Deux ou trois motifs posés ensemble font une composition. La souris à 34,90 € se "
             "combine avec celle-ci, et le lot des deux existe à 71,90 €.",
         ],
         "image": "g3-chat.jpg",
         "alt": "Chat qui griffe le griffoir feuille fixé au mur du salon"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur ce griffoir mural",
         "questions": [
             ("À quelle hauteur le poser ?",
              "À la hauteur où votre chat s'étire debout, pattes tendues. Le plus simple est de le "
              "regarder griffer une fois, de marquer le point haut au crayon, et de poser le "
              "griffoir en partant de là."),
             FAQ_PERCER,
             ("Ça remplace vraiment le canapé ?",
              "Ça remplace la zone que vous couvrez. Un chat qui griffe l'accoudoir gauche ne "
              "changera pas parce qu'un griffoir est à l'autre bout de la pièce. Posez-le sur sa "
              "zone, et la reprise à trente jours couvre le cas où il n'en veut pas.*"),
         ]},
    ],
    "canvas": canvas("Griffoir feuille · desktop 1440", "Griffoir feuille · mobile 390", 5400, 6800,
        "GRIFFOIR MURAL SISAL, FORME FEUILLE · 44,90 €\n"
        "Vague 2, les griffoirs.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  matiere      sisal naturel TISSE, nervures brodees\n"
        "  forme        feuille\n"
        "  pose         au mur, ou a plat au sol\n"
        "  fixation     visserie fournie\n"
        "  collection   se combine avec la souris a 34,90 €, lot des deux a 71,90 €\n"
        "  cotes        AUCUNE publiee\n"
        "  offert       le guide seul\n\n"
        "Aucune phrase de la maquette ne depasse ce tableau.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles :\n"
        "  5  le canape et le papier peint griffes. C'est le produit dont c'est la\n"
        "     SEULE fonction, donc l'argument porte a plein.\n"
        "  3  « ma mere n'en veut pas dans le salon ». Une forme decoupee en sisal sur\n"
        "     un mur creme se lit comme une decoration. La bande 3 est batie dessus.\n"
        "  4  « rien ne garantit qu'il s'en serve » : le mecanisme est la ZONE. Un chat\n"
        "     griffe toujours au meme endroit, donc la zone est deja designee. La FAQ 3\n"
        "     le dit franchement au lieu de promettre.\n\n"
        "Ecartes :\n"
        "  8  les cotes : aucune publiee\n"
        "  1  la non-bascule : sans objet au mur\n"
        "  2 et 9  les pieces d'usure : sans objet, l'objet EST la piece d'usure\n\n"
        "Objection principale inversee : il faut percer. FAQ 2."),
}

SPECS["g4"] = {
    "titre": "Griffoir mural sisal, forme souris", "court": "Griffoir souris", "prix": "34,90 €",
    "fil": "Griffoirs", "n_visuels": 7,
    "packshot": ("g4-packshot.jpg", "Griffoir en corde de sisal, forme souris, vue d'ensemble sur fond neutre"),
    "grille": [
        ("g4-ou-ca-se-pose.jpg", "Griffoir souris suspendu par sa boucle ou posé à plat au sol"),
        ("g4-chat.jpg", "Chat qui griffe le griffoir souris posé sur le parquet"),
        ("g4-sisal.jpg", "Corde de sisal tressée en spirale, détail de matière du griffoir"),
        ("g4-fixation.jpg", "La boucle de corde du griffoir souris passée sur un crochet mural"),
    ],
    "bullets": [
        ("Fini le papier peint griffé", ""),
        ("Posé là où il griffe debout", ""),
        ("Il se compose avec les autres motifs", ""),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ("Fini le papier peint griffé", ""),
        ("Posé là où il griffe debout", ""),
        ("Il se compose avec les autres motifs", ""),
        BULLET_CANAPE,
    ],
    "source_prix": SOURCE_PRIX,
    "carton": [("Guide « Les 7 premiers jours »", "Pour qu'il s'en serve, pas qu'il l'ignore", "OFFERT"),
               ("La boucle de corde", "Il se pend, rien à percer", "INCLUS")],
    "garantie": GARANTIE_GRIFFOIR, "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "Une boucle, pas des vis",
         "titre": "Celui-ci se pend à un crochet. C'est le seul du catalogue qui ne se visse pas.",
         "chapo": "Une boucle de corde suffit : un crochet, un clou, une patère existante. C'est "
                  "la version du griffoir mural qui ne demande aucune décision définitive.",
         "colonnes": [
             ("Suspendu", "Par sa boucle, sur n'importe quel crochet déjà en place."),
             ("Ou à plat", "Posé au parquet au pied du canapé, pour griffer couché."),
             ("Déplaçable", "Il ne lui plaît pas là ? Vous le décrochez et vous essayez ailleurs."),
             ("Composable", "Avec la feuille, il fait une composition murale, pas un empilement."),
         ],
         "image": "g4-ou-ca-se-pose.jpg",
         "alt": "Griffoir souris suspendu par sa boucle ou posé à plat au sol"},
        {"type": "texte_image", "kicker": "La matière",
         "titre": "De la corde de sisal, tressée en spirale",
         "chapo": "Ici la corde n'est pas tissée à plat mais enroulée en spirale, ce qui donne du "
                  "relief sous la griffe. Le sisal est une fibre végétale : elle accroche, elle "
                  "s'effiloche, et c'est exactement son travail.",
         "specs": [("Matière", "corde de sisal tressée"), ("Forme", "souris, spirale"),
                   ("Pose", "suspendue par sa boucle, ou à plat"),
                   ("Fixation", "un crochet, aucun perçage obligatoire"),
                   ("Collection", "se combine avec la feuille")],
         "image": "g4-sisal.jpg",
         "alt": "Corde de sisal tressée en spirale, détail de matière du griffoir"},
        {"type": "image_texte", "kicker": "La composition",
         "titre": "Deux motifs valent mieux qu'un grand griffoir",
         "paras": [
             "Un chat ne griffe pas une zone, il griffe plusieurs points. Deux formes posées "
             "ensemble couvrent mieux qu'une seule surface, et se lisent comme une composition "
             "voulue plutôt que comme un accessoire agrandi.",
             "La feuille est à 44,90 €, celle-ci à 34,90 €, et le lot des deux à 71,90 €.",
         ],
         "image": "g4-fixation.jpg",
         "alt": "La boucle de corde du griffoir souris passée sur un crochet mural"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur ce griffoir souris",
         "questions": [
             ("Il faut percer ?",
              "Non, pas forcément. Il se pend par une boucle de corde : un crochet existant, une "
              "patère, un clou suffisent. C'est le seul griffoir du catalogue qui n'impose aucun "
              "trou, et c'est ce qui le rend facile à déplacer."),
             ("Quelle différence avec la feuille ?",
              "La matière et la pose. La feuille est en sisal tissé à plat et se visse au mur, "
              "celle-ci est en corde tressée en spirale et se suspend. Le relief n'est pas le même "
              "sous la griffe, et certains chats ont une préférence nette."),
             ("Il l'ignore, je fais quoi ?",
              "Vous le décrochez et vous le déplacez : c'est justement l'avantage de la boucle. "
              "Si après plusieurs essais il n'en veut pas, la reprise à trente jours s'applique, "
              "port compris.*"),
         ]},
    ],
    "canvas": canvas("Griffoir souris · desktop 1440", "Griffoir souris · mobile 390", 5400, 6800,
        "GRIFFOIR MURAL SISAL, FORME SOURIS · 34,90 €\n"
        "Vague 2, les griffoirs. Le produit le moins cher du catalogue apres les\n"
        "accessoires.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  matiere      CORDE de sisal tressee en spirale, pas du sisal tisse a plat\n"
        "  forme        souris\n"
        "  pose         SUSPENDUE par une boucle de corde, ou a plat au sol\n"
        "  fixation     un crochet suffit, AUCUN percage obligatoire\n"
        "  collection   se combine avec la feuille a 44,90 €, lot a 71,90 €\n"
        "  cotes        AUCUNE publiee\n"
        "  offert       le guide seul\n\n"
        "Aucune phrase de la maquette ne depasse ce tableau.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles :\n"
        "  6  « pas de trous dans les murs ». C'EST LE SEUL GRIFFOIR MURAL QUI NE SE\n"
        "     VISSE PAS. La boucle est le differenciateur de cette fiche, la bande 1 et\n"
        "     la FAQ 1 sont baties dessus. Les autres griffoirs muraux perdent cet\n"
        "     argument, celui-ci le gagne.\n"
        "  5  le canape et le papier peint griffes\n"
        "  3  le salon : une composition murale, pas un accessoire\n"
        "  4  la zone : deplaçable, donc l'essai ne coute rien\n\n"
        "Ecartes :\n"
        "  8  les cotes : aucune publiee\n"
        "  2 et 9  les pieces d'usure : sans objet, l'objet EST la piece d'usure\n\n"
        "ARBITRAGE, FAQ 2 : la fiche explique la difference avec la feuille au lieu de\n"
        "la masquer, et laisse le client choisir. Deux produits proches se cannibalisent\n"
        "moins quand chacun dit ce qu'il est."),
}

SPECS["g1"] = {
    "titre": "Griffoir vertical 42 cm, base stable", "court": "Griffoir vertical", "prix": "44,90 €",
    "fil": "Griffoirs", "n_visuels": 8,
    "packshot": ("g1-packshot.jpg", "Griffoir vertical en sisal sur base ronde, vue d'ensemble sur fond neutre"),
    "grille": [
        ("g1-ou-le-poser.jpg", "Le griffoir posé à côté du canapé ou dans un angle du salon"),
        ("g1-chat.jpg", "Chat dressé qui griffe le poteau en sisal près du canapé"),
        ("g1-base.jpg", "Base ronde de 30 cm du griffoir, sisal et liseré bleu marine"),
        ("g1-sisal.jpg", "Corde de sisal naturel enroulée sur le poteau, détail de matière"),
        ("g1-cotes.jpg", "Cotes du griffoir vertical : 42 cm de haut, base de 30 cm de diamètre"),
    ],
    "bullets": [
        ("Posé là où il griffe déjà", ""),
        ("Base large", " : il ne bascule pas"),
        ("Fini les griffes sur le tissu", ""),
        ("Il s'occupe seul", " : jouets suspendus"),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ("Posé là où il griffe déjà", ""),
        ("Base large", " : il ne bascule pas"),
        ("Fini les griffes sur le tissu", ""),
        ("Il s'occupe seul", " : jouets suspendus"),
        BULLET_CANAPE,
    ],
    "source_prix": SOURCE_PRIX,
    "carton": [
        ("Guide « Les 7 premiers jours »", "Pour qu'il s'en serve, pas qu'il l'ignore", "OFFERT"),
        ("Trois jouets suspendus", "Un pompon et deux poissons en feutrine", "INCLUS"),
    ],
    "garantie": GARANTIE_GRIFFOIR, "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "Où le poser",
         "titre": "À côté du canapé. Pas à l'autre bout de la pièce.",
         "chapo": "C'est l'erreur qui fait dire que les griffoirs ne servent à rien. Un chat "
                  "n'abandonne pas l'accoudoir pour un poteau situé à trois mètres : il faut poser "
                  "l'alternative à touche-touche avec ce qu'il griffe déjà.",
         "colonnes": [
             ("Contre l'accoudoir", "La position qui marche. Il change de support sans changer de place."),
             ("Dans son angle", "S'il griffe un coin de mur, le poteau prend l'angle."),
             ("Sur son passage", "Beaucoup de chats griffent au réveil, près du couchage."),
             ("Pas au fond", "Un griffoir qu'on range dans un coin ne sert à personne."),
         ],
         "image": "g1-ou-le-poser.jpg",
         "alt": "Le griffoir posé à côté du canapé ou dans un angle du salon"},
        {"type": "texte_image", "kicker": "Les cotes",
         "titre": "42 cm de haut, base ronde de 30 cm. Les deux comptent.",
         "chapo": "La hauteur décide s'il peut s'étirer dessus, la base décide s'il ose tirer "
                  "dessus. Un poteau qui bascule à la première traction est abandonné le jour même, "
                  "et c'est pour ça que la base fait presque les trois quarts de la hauteur.",
         "specs": [("Hauteur", "42 cm*"), ("Base", "ronde, 30 cm de diamètre*"),
                   ("Poteau et base", "corde de sisal naturel enroulée"),
                   ("Jouets", "un pompon et deux poissons en feutrine"),
                   ("Finition", "liseré bleu marine sur la base")],
         "image": "g1-cotes.jpg",
         "alt": "Cotes du griffoir vertical : 42 cm de haut, base de 30 cm de diamètre"},
        {"type": "image_texte", "kicker": "La base",
         "titre": "Large et plate, parce qu'un chat ne gratte pas, il tire",
         "paras": [
             "Le geste de griffade n'est pas un frottement, c'est une traction : le chat plante ses "
             "griffes et tire vers le bas de tout son poids. Un pied étroit se soulève, l'objet "
             "part en arrière, et l'expérience ne se répète pas.",
             "Ici la base fait 30 cm pour 42 cm de haut, et elle est enroulée de sisal elle aussi : "
             "elle sert de seconde surface pour les chats qui griffent à plat.",
         ],
         "note": "Les deux cotes ci-dessus sont celles publiées par le fabricant. Nous ne les avons "
                 "pas encore mesurées nous-mêmes sur pièce.*",
         "image": "g1-base.jpg",
         "alt": "Base ronde de 30 cm du griffoir, sisal et liseré bleu marine"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur ce griffoir vertical",
         "questions": [
             ("42 cm, ce n'est pas un peu court ?",
              "Pour un chat adulte qui s'étire debout de tout son long, oui, ça l'est. Ce poteau "
              "vise le chat qui griffe à mi-hauteur, à côté du canapé. Si le vôtre s'étire au "
              "maximum, prenez un arbre dont les poteaux montent sur toute la hauteur."),
             ("Le sisal va s'user, et après ?",
              "C'est son travail de s'user. Sur ce modèle, le poteau ne se remplace pas à l'unité : "
              "c'est un objet entier. Notre poteau de rechange à 14,90 € est prévu pour les arbres, "
              "pas pour ce griffoir."),
             ("Mon chat s'en servira ?",
              "S'il est posé sur sa zone, la probabilité est bonne : les trois jouets suspendus "
              "servent justement à l'attirer les premiers jours. Sinon la reprise à trente jours "
              "s'applique, port compris.*"),
         ]},
    ],
    "canvas": canvas("Griffoir vertical · desktop 1440", "Griffoir vertical · mobile 390", 5600, 7000,
        "GRIFFOIR VERTICAL 42 CM, BASE STABLE · 44,90 €\n"
        "Vague 2, les griffoirs.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  hauteur      42 cm\n"
        "  base         ronde, 30 cm de diametre, enroulee de sisal elle aussi\n"
        "  matiere      corde de sisal naturel enroulee sur le poteau et la base\n"
        "  jouets       trois suspendus : un pompon, deux poissons en feutrine\n"
        "  finition     lisere bleu marine sur la base\n"
        "  offert       le guide seul\n\n"
        "Les deux cotes sont publiees. Aucune autre donnee ne l'est.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles :\n"
        "  1  « il se renverse ». C'est LA fiche ou l'argument tient sans bois massif :\n"
        "     la base fait 30 cm pour 42 cm de haut, soit presque les trois quarts.\n"
        "     La bande 3 explique le geste reel du chat, une traction, pas un frottement.\n"
        "  5  le canape griffe : c'est la fonction unique du produit\n"
        "  4  la zone : la bande 1 dit ou le poser, et surtout ou NE PAS le poser.\n"
        "     C'est l'erreur qui fait croire que les griffoirs ne marchent pas.\n"
        "  8  les cotes : deux publiees, hauteur et base. La bande 2 les affiche.\n\n"
        "Ecartes :\n"
        "  2 et 9  les pieces d'usure : le poteau NE se remplace PAS sur ce modele.\n"
        "     La FAQ 2 le dit franchement et precise que le rechange a 14,90 € est\n"
        "     prevu pour les arbres, pas pour lui. Ne jamais laisser croire l'inverse.\n"
        "  7  le montage : sans objet, rien a monter\n\n"
        "ARBITRAGE ASSUME, FAQ 1 : la fiche reconnait que 42 cm est court pour un chat\n"
        "qui s'etire au maximum, et renvoie vers les arbres. On perd la vente ici, on\n"
        "la garde au catalogue, on evite un retour."),
}

SPECS["g5"] = {
    "titre": "Planche murale sisal, lot de 2", "court": "Planches x2", "prix": "39,90 €",
    "fil": "Griffoirs", "n_visuels": 8,
    "packshot": ("g5-packshot.jpg", "Lot de deux planches à griffer en sisal, vue d'ensemble sur fond neutre"),
    "grille": [
        ("g5-ou-la-poser.jpg", "La planche fixée au mur ou plaquée sur le flanc du canapé"),
        ("g5-chat.jpg", "Chat dressé qui griffe une planche fixée au mur du salon"),
        ("g5-sisal.jpg", "Sisal tissé fin et dense de la planche, détail de matière"),
        ("g5-bord.jpg", "Bord surjeté cousu tout autour de la planche, détail"),
        ("g5-cotes.jpg", "Cotes des planches : 60 × 30 cm chacune, lot de 2"),
    ],
    "bullets": [
        ("Deux planches, côte à côte ou empilées", ""),
        ("Fini le papier peint griffé", ""),
        ("Le lot couvre plus de hauteur", ""),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ("Deux planches, côte à côte ou empilées", ""),
        ("Fini le papier peint griffé", ""),
        ("Le lot couvre plus de hauteur", ""),
        BULLET_CANAPE,
    ],
    "source_prix": SOURCE_PRIX,
    "carton": [
        ("Guide « Les 7 premiers jours »", "Pour qu'il s'en serve, pas qu'il l'ignore", "OFFERT"),
        ("Visserie et chevilles", "Rien à acheter en plus pour le poser", "INCLUS"),
        ("Deux planches, pas une", "60 × 30 cm chacune*", "INCLUS"),
    ],
    "garantie": GARANTIE_GRIFFOIR, "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "Deux, et pas une",
         "titre": "Une planche couvre une zone. Deux couvrent une habitude.",
         "chapo": "Un chat ne griffe pas un point, il griffe une bande, souvent plus haute que "
                  "large. Deux planches de 60 sur 30 se posent l'une au-dessus de l'autre et "
                  "couvrent 60 cm de hauteur de griffade au lieu de 30.*",
         "colonnes": [
             ("Empilées", "L'une sur l'autre. 60 cm de hauteur, pour un chat qui s'étire."),
             ("Côte à côte", "En bande horizontale, pour une zone large de canapé."),
             ("Au mur", "Le cas classique : la cloison et le papier peint derrière."),
             ("Sur le canapé", "Plaquée sur un flanc, exactement là où il a commencé."),
         ],
         "image": "g5-ou-la-poser.jpg",
         "alt": "La planche fixée au mur ou plaquée sur le flanc du canapé"},
        {"type": "texte_image", "kicker": "La matière",
         "titre": "Du sisal tissé fin et dense, bordé d'un surjet cousu",
         "chapo": "Un tissage dense s'effiloche moins vite qu'une corde enroulée, et le bord "
                  "surjeté empêche la planche de se déliter par les angles, qui est l'endroit où "
                  "un griffoir plat lâche en premier.",
         "specs": [("Dimensions", "60 × 30 cm chacune*"), ("Quantité", "lot de deux"),
                   ("Matière", "sisal tissé fin et dense"),
                   ("Finition", "bord surjeté cousu tout autour"),
                   ("Pose", "au mur, ou plaquée sur un flanc de canapé")],
         "image": "g5-sisal.jpg",
         "alt": "Sisal tissé fin et dense de la planche, détail de matière"},
        {"type": "image_texte", "kicker": "Le bord",
         "titre": "Le surjet, c'est ce qui décide de la durée de vie",
         "paras": [
             "Une planche à griffer ne meurt pas par le milieu, elle meurt par les angles : la "
             "griffe accroche un fil au bord, le chat tire, et la trame se défait de proche en "
             "proche. Un bord surjeté cousu ferme ce chemin.",
             "C'est un détail de confection, invisible sur une photo de catalogue, et c'est "
             "pourtant la différence entre une saison et plusieurs.",
         ],
         "image": "g5-bord.jpg",
         "alt": "Bord surjeté cousu tout autour de la planche, détail"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur ces planches à griffer",
         "questions": [
             ("Je peux n'en poser qu'une ?",
              "Oui, elles se posent indépendamment. Le lot existe parce qu'un chat qui s'étire "
              "debout dépasse souvent 30 cm : la seconde planche sert à monter la zone, pas à "
              "doubler le stock."),
             ("Ça tient sur un canapé ?",
              "Une planche se plaque contre un flanc de canapé, oui. Sur du tissu, il n'y a pas de "
              "fixation prévue : elle tient par appui ou par un lien que vous ajoutez. La fixation "
              "fournie est murale."),
             FAQ_PERCER,
         ]},
    ],
    "canvas": canvas("Planches × 2 · desktop 1440", "Planches × 2 · mobile 390", 5600, 7000,
        "PLANCHE MURALE SISAL, LOT DE 2 · 39,90 €\n"
        "Vague 2, les griffoirs.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  dimensions   60 x 30 cm chacune\n"
        "  quantite     lot de DEUX\n"
        "  matiere      sisal tisse fin et dense\n"
        "  finition     bord surjete cousu tout autour\n"
        "  pose         au mur, ou plaquee sur un flanc de canape\n"
        "  fixation     murale, visserie fournie. Rien de prevu pour le tissu.\n"
        "  offert       le guide seul\n\n"
        "Aucune phrase de la maquette ne depasse ce tableau.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles :\n"
        "  5  le canape et le papier peint griffes\n"
        "  8  les cotes : 60 x 30 publiees. La bande 1 s'en sert pour justifier le LOT :\n"
        "     un chat qui s'etire debout depasse 30 cm, donc deux planches empilees\n"
        "     couvrent 60 cm. Le chiffre porte l'argument commercial, pas l'inverse.\n"
        "  4  la zone : quatre facons de poser, dont sur le canape lui-meme\n\n"
        "Ecartes :\n"
        "  1  la non-bascule : sans objet, c'est plat\n"
        "  2 et 9  les pieces d'usure : sans objet, l'objet EST la piece d'usure\n"
        "  7  le montage : rien a monter, seulement a fixer\n\n"
        "HONNETETE, FAQ 2 : la fiche dit qu'AUCUNE fixation n'est prevue pour le tissu.\n"
        "L'alt de la photo montre la planche plaquee sur un canape : sans cette reponse,\n"
        "l'image promettrait une pose que le produit ne fournit pas.\n\n"
        "La bande 3 sur le surjet est le seul argument de DUREE du catalogue qui ne\n"
        "repose sur aucun chiffre : il decrit un mecanisme de rupture observable, pas\n"
        "une promesse de longevite."),
}

# ============================================================ VAGUES 3 ET 4
# Les bundles, les accessoires et la piece de rechange. Trois familles qui ne
# se vendent pas comme un arbre : un bundle se justifie par sa composition, un
# accessoire par son usage du premier jour, une piece par ce qu'elle evite.

CARTON_BUNDLE = [
    ("Guide « Les 7 premiers jours »", "Pour qu'il soit adopté, pas ignoré", "OFFERT"),
    ("Jouet à mâcher à l'herbe à chat", "De quoi l'attirer dessus le premier jour", "OFFERT"),
    ("Visserie complète et notice", "Rien à acheter en plus pour le monter", "INCLUS"),
]

CARTON_PETIT = [
    ("Guide « Les 7 premiers jours »", "Pour qu'il s'en serve, pas qu'il l'ignore", "OFFERT"),
]

GARANTIE_SIMPLE = (
    "Il n'en veut pas ? Repris sous 30 jours, port compris*",
    "Trente jours pour que votre chat décide. S'il n'en veut pas, on organise le retour "
    "et on rembourse. Le transport est pour nous.*",
)

BUMP_JOUET = ("Ajouter un jouet à mâcher", "Garni d'herbe à chat", "4,90 €")

SPECS["bs"] = {
    "titre": "Bundle Salon · Le Massif + griffoir vertical", "court": "Bundle Salon", "prix": "279,00 €",
    "fil": "Arbres à chat", "n_visuels": 5,
    "packshot": ("bs-salon.jpg", "L'arbre à chat Le Massif et le griffoir vertical installés dans le même salon"),
    "grille": [
        ("bs-griffe-massif.jpg", "Chat qui griffe le poteau en sisal de l'arbre Le Massif"),
        ("bs-griffoir-angle.jpg", "Le griffoir vertical posé dans un angle du salon"),
        ("bs-griffe-griffoir.jpg", "Chat dressé qui griffe le poteau du griffoir vertical"),
        ("bs-base.jpg", "Base de l'arbre à chat Le Massif posée au sol"),
    ],
    "bullets": [
        ("L'arbre et un griffoir vertical*", ""),
        ("Du bois", " : le Massif, 144 à 180 cm*"),
        ("Fini les griffes sur le canapé", ""),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ("L'arbre et un griffoir vertical*", ""),
        ("Du bois", " : le Massif, 144 à 180 cm*"),
        ("Fini les griffes sur le canapé", ""),
        BULLET_CANAPE,
    ],
    "source_prix": SOURCE_PRIX,
    "carton": CARTON_BUNDLE, "garantie": GARANTIE, "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "Deux points, pas un",
         "titre": "Un chat ne griffe pas là où vous avez posé l'arbre. Il griffe là où il est.",
         "chapo": "C'est l'angle mort du bel arbre unique : il occupe un coin, et l'accoudoir du "
                  "canapé reste le point le plus pratique pour un chat qui se lève d'une sieste. "
                  "Deux surfaces couvrent deux endroits.",
         "colonnes": [
             ("L'arbre", "Le Massif, au coin de la pièce. La hauteur, la niche, les poteaux."),
             ("Le griffoir", "42 cm, à poser contre l'accoudoir. Là où ça commence."),
             ("Deux zones", "Celle qu'il a choisie, et celle que vous lui proposez."),
             ("Un seul achat", "Les deux arrivent ensemble, montés par vos soins."),
         ],
         "image": "bs-salon.jpg",
         "alt": "L'arbre à chat Le Massif et le griffoir vertical installés dans le même salon"},
        {"type": "texte_image", "kicker": "Ce que contient le pack",
         "titre": "Le Massif en bois, et le poteau de 42 cm à poser ailleurs",
         "chapo": "Rien n'est spécifique au pack : ce sont les deux produits du catalogue, vendus "
                  "ensemble. Vous pouvez les acheter séparément, et la fiche de chacun donne le "
                  "détail complet.",
         "specs": [("Le Massif", "144 à 180 cm, hauteur réglable*"),
                   ("Le griffoir", "42 cm, base ronde de 30 cm*"),
                   ("Griffade", "poteaux gainés de sisal sur les deux"),
                   ("Séparément", "249 € et 44,90 €, soit 293,90 €"),
                   ("Montage", "par vos soins, visserie fournie")],
         "image": "bs-griffe-massif.jpg",
         "alt": "Chat qui griffe le poteau en sisal de l'arbre Le Massif"},
        {"type": "image_texte", "kicker": "Où poser le second",
         "titre": "Le griffoir va contre le canapé, pas à côté de l'arbre",
         "paras": [
             "Poser les deux dans le même coin annule l'intérêt du pack. Le poteau de 42 cm existe "
             "pour couvrir la zone que l'arbre ne couvre pas : contre l'accoudoir, dans l'angle du "
             "mur, ou sur son passage de réveil.",
             "Cherchez les marques avant de poser. Elles sont déjà là, et elles vous disent où le "
             "chat a décidé de griffer.",
         ],
         "image": "bs-griffoir-angle.jpg",
         "alt": "Le griffoir vertical posé dans un angle du salon"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur ce pack",
         "questions": [
             ("Combien je gagne à prendre le pack ?",
              "Le Massif est à 249 € et le griffoir vertical à 44,90 €, soit 293,90 € "
              "séparément. Ce pack est à 279 €, donc 14,90 € de moins, soit le prix d'un "
              "poteau de rechange. Les deux fiches restent disponibles à l'unité."),
             ("Je peux prendre l'arbre seul ?",
              "Oui, et le griffoir aussi. Les deux fiches existent séparément sur la boutique. Le "
              "pack n'a d'intérêt que si vous vouliez déjà les deux."),
             FAQ_CARTON,
         ]},
    ],
    "canvas": canvas("Bundle Salon · desktop 1440", "Bundle Salon · mobile 390", 5400, 6800,
        "BUNDLE SALON, LE MASSIF + GRIFFOIR VERTICAL · 299 €\n"
        "Vague 3, les bundles.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  contenu      Le Massif (249 €) + griffoir vertical 42 cm (44,90 €)\n"
        "  griffade     poteaux gaines de sisal sur les deux\n"
        "  separement   293,90 €\n"
        "  en pack      279 €, soit 14,90 € de moins\n\n"
        "Aucune phrase de la maquette ne depasse ce tableau.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles :\n"
        "  5  le canape griffe. L'angle du pack est precisement l'angle mort du bel\n"
        "     arbre unique : il occupe un coin, l'accoudoir reste le point pratique.\n"
        "  4  la zone : la bande 3 dit ou poser le SECOND, et surtout ou ne pas le poser.\n\n"
        "Ecartes : les memes que sur la fiche du Massif.",
        "ECART DE PRIX, TROUVE PUIS CORRIGE LE 02/09\n\n"
        "Le pack coutait PLUS CHER que la somme de ses deux produits :\n"
        "  Le Massif             249,00 €\n"
        "  Griffoir vertical      44,90 €\n"
        "  ------------------------------\n"
        "  Separement            293,90 €\n"
        "  En pack, avant        299,00 €   soit +5,10 €\n"
        "  En pack, apres        279,00 €   soit -14,90 €\n\n"
        "Un client qui verifie l'aurait trouve, et un pack plus cher que ses composants\n"
        "detruit la confiance sur tout le catalogue. Le prix est descendu a 279 € le\n"
        "02/09 sur GO de Raji, ce qui donne au pack une vraie raison d'exister :\n"
        "l'ecart vaut exactement un poteau de rechange.\n\n"
        "La FAQ affiche les trois montants : les deux prix unitaires et celui du pack,\n"
        "tous verifiables sur nos propres fiches.\n"
        ""),
}

SPECS["bd"] = {
    "titre": "Bundle Durabilité · Le Massif + kit d'usure", "court": "Bundle Durabilité", "prix": "309,00 €",
    "fil": "Arbres à chat", "n_visuels": 5,
    "packshot": ("bd-massif.jpg", "Arbre à chat Le Massif, vue d'ensemble sur fond neutre"),
    "grille": [
        ("bd-poteau.jpg", "Poteau sisal de rechange et sa visserie"),
        ("bd-devisse.jpg", "Le poteau usé se dévisse, le poteau neuf prend sa place"),
        ("bd-griffe.jpg", "Chat qui griffe le poteau en sisal de l'arbre Le Massif, la pièce qui s'use"),
        ("bd-cotes.jpg", "Cotes du poteau de rechange : 6,5 cm de diamètre, insert M8, vis fournies"),
    ],
    "bullets": [
        ("Le sisal s'use ? Deux poteaux fournis*", ""),
        ("Housse de plateforme lavable*", ""),
        ("Du bois", " : le Massif, 144 à 180 cm*"),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ("Le sisal s'use ? Deux poteaux fournis*", ""),
        ("Housse de plateforme lavable*", ""),
        ("Du bois", " : le Massif, 144 à 180 cm*"),
        BULLET_CANAPE,
    ],
    "source_prix": SOURCE_PRIX,
    "carton": CARTON_BUNDLE, "garantie": GARANTIE, "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "Ce qui s'use, et ce qui reste",
         "titre": "Un arbre à chat ne meurt pas. Ce sont ses poteaux qui s'usent.",
         "chapo": "C'est le reproche qui revient partout : un arbre par an, jeté parce que la corde "
                  "est mangée alors que la structure tient encore. Ce pack sépare les deux et vous "
                  "donne les pièces d'avance.",
         "colonnes": [
             ("La structure", "Le Massif. Le bois, les plateformes, la niche. Ça ne s'use pas."),
             ("Les poteaux", "Deux de rechange dans le carton. Deux vis, et c'est reparti.*"),
             ("La housse", "De plateforme, lavable. Le textile part en machine.*"),
             ("Le reste", "Rien. Il n'y a rien d'autre à racheter."),
         ],
         "image": "bd-devisse.jpg",
         "alt": "Le poteau usé se dévisse, le poteau neuf prend sa place"},
        {"type": "texte_image", "kicker": "Ce que contient le pack",
         "titre": "L'arbre, deux poteaux d'avance et une housse lavable",
         "chapo": "Le poteau de rechange existe aussi seul, à 14,90 € l'unité et 27,90 € le lot de "
                  "deux. Ce pack vous les met dans le même carton que l'arbre, pour que la pièce "
                  "d'usure soit là le jour où elle sert.",
         "specs": [("Le Massif", "144 à 180 cm, hauteur réglable*"),
                   ("Poteaux de rechange", "deux, avec leur visserie*"),
                   ("Housse", "de plateforme, lavable en machine*"),
                   ("Poteau seul", "14,90 € l'unité, 27,90 € par deux"),
                   ("Montage", "par vos soins, visserie fournie")],
         "image": "bd-poteau.jpg",
         "alt": "Poteau sisal de rechange et sa visserie"},
        {"type": "image_texte", "kicker": "Le remplacement",
         "titre": "Deux vis. Ce n'est pas une réparation, c'est un changement de pièce.",
         "paras": [
             "Le poteau se dévisse par ses deux extrémités et le neuf reprend exactement sa place. "
             "Aucun démontage complet, aucun outil spécial, et l'arbre ne bouge pas de son coin "
             "pendant l'opération.",
             "C'est ce qui sépare un meuble d'un consommable : sur un arbre en carton habillé de "
             "moquette collée, la corde usée condamne l'objet entier.",
         ],
         "image": "bd-cotes.jpg",
         "alt": "Cotes du poteau de rechange : 6,5 cm de diamètre, insert M8, vis fournies"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur ce pack",
         "questions": [
             ("Combien de temps tient un poteau ?",
              "Nous ne l'annoncerons pas avant de l'avoir constaté. Ça dépend du chat, de ses "
              "griffes et de sa fréquence. Ce que nous savons : le jour où il est mangé, vous avez "
              "les deux suivants sous la main."),
             ("Je peux acheter les poteaux plus tard ?",
              "Oui. Le poteau de rechange est au catalogue à 14,90 € l'unité, 27,90 € le lot de "
              "deux et 49,90 € le lot de quatre. Ce pack sert si vous préférez les avoir tout de "
              "suite plutôt que de commander en urgence."),
             FAQ_CARTON,
         ]},
    ],
    "canvas": canvas("Bundle Durabilité · desktop 1440", "Bundle Durabilité · mobile 390", 5400, 6800,
        "BUNDLE DURABILITE, LE MASSIF + KIT D'USURE · 309 €\n"
        "Vague 3, les bundles. CE PRODUIT EST EN DRAFT, il n'est pas en vente.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  contenu      Le Massif (249 €) + deux poteaux de rechange + une housse\n"
        "               de plateforme lavable\n"
        "  poteau seul  14,90 € l'unite, 27,90 € par deux, 49,90 € par quatre\n"
        "  duree        NON CONSTATEE. On n'annonce aucune longevite.\n\n"
        "Aucune phrase de la maquette ne depasse ce tableau.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles :\n"
        "  2  « un arbre par an a 30 € », « racheter avant l'ete ». C'est LA fiche du\n"
        "     catalogue batie sur ce probleme, et la seule ou le mecanisme est reellement\n"
        "     dans le carton : deux poteaux d'avance.\n"
        "  9  « piece detachee introuvable ». La FAQ 2 donne les trois prix du catalogue.\n"
        "  5  le canape griffe\n\n"
        "Ecartes :\n"
        "  la DUREE de vie d'un poteau. Le verbatim appelle une promesse de longevite,\n"
        "  et la FAQ 1 refuse de la donner : rien n'est constate. La fiche vend la\n"
        "  DISPONIBILITE de la piece, pas sa duree.",
        "A INSTRUIRE\n\n"
        "1. LE PRODUIT EST EN DRAFT. La maquette est prete, la fiche n'est pas en vente.\n"
        "   A activer ou a retirer du plan.\n\n"
        "2. LA HOUSSE DE PLATEFORME N'EST PAS AU CATALOGUE a l'unite. Elle n'existe que\n"
        "   dans ce pack. Si le sisal se remplace mais pas la housse, l'argument\n"
        "   « chaque piece existe a l'unite » ne tient qu'a moitie."),
}

SPECS["bc"] = {
    "titre": "La composition · feuille + souris", "court": "La composition", "prix": "71,90 €",
    "fil": "Griffoirs", "n_visuels": 5,
    "packshot": ("bc-les-deux.jpg", "Les deux griffoirs muraux, feuille et souris, accrochés ensemble au mur"),
    "grille": [
        ("bc-feuille.jpg", "Griffoir mural sisal, forme feuille, vue d'ensemble"),
        ("bc-souris.jpg", "Griffoir mural sisal, forme souris, vue d'ensemble"),
        ("bc-chat-feuille.jpg", "Chat qui griffe le motif feuille fixé au mur"),
        ("bc-chat-souris.jpg", "Chat qui griffe le motif souris posé au sol"),
    ],
    "bullets": [
        ("La feuille et la souris ensemble", ""),
        ("Fini le papier peint griffé", ""),
        ("Deux formes pensées pour aller ensemble", ""),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ("La feuille et la souris ensemble", ""),
        ("Fini le papier peint griffé", ""),
        ("Deux formes pensées pour aller ensemble", ""),
        BULLET_CANAPE,
    ],
    "source_prix": SOURCE_PRIX,
    "carton": CARTON_MUR, "garantie": GARANTIE_GRIFFOIR, "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "Une composition",
         "titre": "Deux formes au mur se lisent comme une intention. Une seule se lit comme un accessoire.",
         "chapo": "C'est la différence entre un objet de décoration et un truc pour le chat. Deux "
                  "motifs posés avec un écart voulu font un ensemble ; le même motif seul reste un "
                  "griffoir accroché au mur.",
         "colonnes": [
             ("La feuille", "Sisal tissé à plat, nervures brodées. Elle se visse."),
             ("La souris", "Corde tressée en spirale. Elle se pend par une boucle."),
             ("Deux reliefs", "Deux surfaces différentes sous la griffe, pas deux fois la même."),
             ("Deux zones", "Un chat griffe plusieurs points. Deux formes en couvrent deux."),
         ],
         "image": "bc-les-deux.jpg",
         "alt": "Les deux griffoirs muraux, feuille et souris, accrochés ensemble au mur"},
        {"type": "texte_image", "kicker": "Ce que contient le lot",
         "titre": "Les deux motifs du catalogue, dans le même colis",
         "chapo": "Rien de spécifique au lot : ce sont les deux griffoirs muraux, vendus ensemble. "
                  "La fiche de chacun donne le détail de sa matière et de sa pose.",
         "specs": [("La feuille", "sisal tissé, se visse au mur, 44,90 €"),
                   ("La souris", "corde tressée, se pend, 34,90 €"),
                   ("Séparément", "79,80 €"),
                   ("En lot", "71,90 €"),
                   ("Fixation", "visserie fournie pour la feuille, un crochet pour la souris")],
         "image": "bc-feuille.jpg",
         "alt": "Griffoir mural sisal, forme feuille, vue d'ensemble"},
        {"type": "image_texte", "kicker": "Où les poser",
         "titre": "Pas côte à côte au centimètre. Décalés, et à sa hauteur.",
         "paras": [
             "Un alignement parfait fait panneau de signalisation. Décalez-les en hauteur et en "
             "largeur, comme on accroche deux cadres, et l'ensemble se lit comme voulu.",
             "La contrainte du chat passe avant celle de l'œil : le point bas doit être à la "
             "hauteur où il griffe debout. Regardez-le faire une fois, marquez au crayon, "
             "composez à partir de là.",
         ],
         "image": "bc-chat-feuille.jpg",
         "alt": "Chat qui griffe le motif feuille fixé au mur"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur cette composition",
         "questions": [
             ("Combien je gagne à prendre le lot ?",
              "La feuille est à 44,90 € et la souris à 34,90 €, soit 79,80 € séparément. Le lot est "
              "à 71,90 €, donc 7,90 € de moins. Les deux fiches restent disponibles à l'unité."),
             ("Il faut percer pour les deux ?",
              "Pour la feuille seulement : elle se visse. La souris se pend par une boucle de "
              "corde, un crochet existant suffit. C'est un point pratique si vous hésitez à "
              "percer deux fois."),
             ("Mon chat va griffer les deux ?",
              "Pas forcément, et c'est prévu : les deux reliefs ne sont pas les mêmes sous la "
              "griffe, certains chats ont une préférence nette. Celui qu'il boude peut se déplacer "
              "ailleurs dans la pièce."),
         ]},
    ],
    "canvas": canvas("La composition · desktop 1440", "La composition · mobile 390", 5400, 6800,
        "LA COMPOSITION, FEUILLE + SOURIS · 71,90 €\n"
        "Vague 3, les bundles.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  contenu      griffoir feuille (44,90 €) + griffoir souris (34,90 €)\n"
        "  feuille      sisal TISSE a plat, se visse\n"
        "  souris       CORDE tressee en spirale, se pend par une boucle\n"
        "  separement   79,80 €\n"
        "  en lot       71,90 €, soit 7,90 € de moins\n\n"
        "Aucune phrase de la maquette ne depasse ce tableau.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles :\n"
        "  3  « ma mere n'en veut pas dans le salon ». C'est l'argument central : deux\n"
        "     formes se lisent comme une intention, une seule comme un accessoire.\n"
        "  5  le papier peint et le canape griffes\n"
        "  4  la zone : un chat griffe plusieurs points, deux formes en couvrent deux\n\n"
        "L'ECART DE PRIX EST REEL ET DANS LE BON SENS, contrairement au Bundle Salon :\n"
        "79,80 € separement contre 71,90 € en lot. La FAQ 1 l'affiche en clair, avec les\n"
        "deux prix unitaires, ce qui est verifiable sur nos propres fiches. Ce n'est pas\n"
        "un prix barre au sens Omnibus : c'est la somme de deux prix de vente courants,\n"
        "pas un prix de reference anterieur."),
}

SPECS["bm"] = {
    "titre": "Le mur complet · parcours + hamac", "court": "Le mur complet", "prix": "184,90 €",
    "fil": "Arbres muraux", "n_visuels": 8,
    "packshot": ("bm-les-deux.jpg", "Le parcours en pin et le hamac en toile installés sur le même mur"),
    "grille": [
        ("bm-parcours.jpg", "Parcours mural en pin massif : maisonnette, poteau sisal, étagères et passerelle"),
        ("bm-hamac.jpg", "Chat couché de tout son long dans le hamac mural"),
        ("bm-passerelle.jpg", "Chat qui traverse la passerelle du parcours mural"),
        ("bm-angle.jpg", "Le hamac mural installé dans l'angle d'un salon, près de la fenêtre"),
        ("bm-coton.jpg", "Toile de coton matelassée piquée en carrés, détail de matière"),
    ],
    "bullets": [
        ("Le parcours et le hamac, même mur", ""),
        ("Du vrai bois", " : le parcours est en pin"),
        ("Rien au sol", " : tout se fixe au mur"),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ("Le parcours et le hamac, même mur", ""),
        ("Du vrai bois", " : le parcours est en pin"),
        ("Rien au sol", " : tout se fixe au mur"),
        BULLET_CANAPE,
    ],
    "source_prix": SOURCE_PRIX,
    "carton": CARTON_MUR, "garantie": GARANTIE_MUR, "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "Le mur fini",
         "titre": "Un parcours sans point d'arrivée, c'est un couloir. Le hamac en fait une destination.",
         "chapo": "Le chat monte, traverse, se cache, griffe. Ce qui manque au parcours seul, c'est "
                  "l'endroit où il s'arrête et dort une heure au soleil. C'est ce que le hamac "
                  "ajoute, sur le même mur.",
         "colonnes": [
             ("L'échelle", "L'entrée. C'est par là qu'il quitte le sol."),
             ("La passerelle", "Des lattes de pin. La partie qu'il traverse en marchant."),
             ("Le poteau sisal", "Sur le trajet. La griffade se fait en passant."),
             ("Le hamac", "La destination. Toile de coton, à hauteur de fenêtre."),
         ],
         "image": "bm-les-deux.jpg",
         "alt": "Le parcours en pin et le hamac en toile installés sur le même mur"},
        {"type": "texte_image", "kicker": "Ce que contient le pack",
         "titre": "Le parcours en pin massif, et le hamac en toile de coton",
         "chapo": "Deux produits du catalogue, vendus ensemble. Le parcours apporte le bois, la "
                  "griffade et la cachette ; le hamac apporte le couchage. Chacun a sa fiche, avec "
                  "le détail de ses matières.",
         "specs": [("Le parcours", "pin massif, cinq éléments, 149 €"),
                   ("Le hamac", "toile de coton, traverse en pin, 49,90 €"),
                   ("Couchage du hamac", "53 × 37 cm*"),
                   ("Séparément", "198,90 €"),
                   ("En pack", "184,90 €")],
         "image": "bm-parcours.jpg",
         "alt": "Parcours mural en pin massif : maisonnette, poteau sisal, étagères et passerelle"},
        {"type": "image_texte", "kicker": "Avant de percer",
         "titre": "Placez le hamac en premier, le reste vient à lui",
         "paras": [
             "Le hamac a une contrainte que le parcours n'a pas : il veut la fenêtre. Repérez-la, "
             "posez-le là, puis dessinez le trajet qui y mène en partant d'un meuble d'appui.",
             "Marquez tout au crayon avant de sortir la perceuse, faites monter le chat sur un "
             "meuble pour vérifier les écarts, et percez ensuite. Un trou se rebouche, un parcours "
             "mal ordonné ne s'utilise pas.",
         ],
         "note": "La charge supportée par le hamac n'est pas publiée par le fabricant, et nous ne "
                 "l'avons pas mesurée. Nous ne l'annoncerons pas tant qu'elle ne sera pas "
                 "constatée.*",
         "image": "bm-angle.jpg",
         "alt": "Le hamac mural installé dans l'angle d'un salon, près de la fenêtre"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur ce pack mural",
         "questions": [
             ("Combien je gagne à prendre le pack ?",
              "Le parcours en pin massif est à 149 € et le hamac à 49,90 €, soit 198,90 € "
              "séparément. Le pack est à 184,90 €, donc 14 € de moins. Les deux fiches restent "
              "disponibles à l'unité."),
             FAQ_PERCER,
             ("Il faut un grand mur ?",
              "Un pan dégagé, oui, et de préférence près d'une fenêtre pour le hamac. Le fabricant "
              "ne publie pas l'encombrement total du parcours,* donc mesurez votre mur et "
              "écrivez-nous en cas de doute avant de commander."),
         ]},
    ],
    "canvas": canvas("Le mur complet · desktop 1440", "Le mur complet · mobile 390", 5600, 7000,
        "LE MUR COMPLET, PARCOURS + HAMAC · 184,90 €\n"
        "Vague 3, les bundles.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  contenu      parcours mural en pin massif (149 €) + hamac mural (49,90 €)\n"
        "  parcours     pin massif, cinq elements, un poteau gaine de sisal\n"
        "  hamac        toile de coton matelassee, traverse en pin, couchage 53 x 37 cm\n"
        "  separement   198,90 €\n"
        "  en pack      184,90 €, soit 14 € de moins\n"
        "  charge       du hamac : NON PUBLIEE, non mesuree\n\n"
        "Aucune phrase de la maquette ne depasse ce tableau.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles :\n"
        "  4  « rien ne garantit qu'il s'y installe ». L'angle du pack : un parcours sans\n"
        "     point d'arrivee est un couloir. Le hamac lui donne une destination, et la\n"
        "     fenetre est un choix que le chat fait deja.\n"
        "  5  le canape griffe : le poteau sisal est sur le trajet\n"
        "  6  inverse : il faut percer, deux fois. FAQ 2.\n\n"
        "Ecartes :\n"
        "  8  ni l'encombrement du parcours, ni la charge du hamac ne sont publies.\n"
        "     La FAQ 3 invite a mesurer et a ecrire, plutot qu'a deviner.\n\n"
        "L'ECART DE PRIX EST DANS LE BON SENS : 198,90 € separement contre 184,90 €.\n"
        "La FAQ 1 l'affiche avec les deux prix unitaires, verifiables sur nos fiches."),
}

# -------------------------------------------------- vague 4, petits produits

SPECS["b1"] = {
    "titre": "Herbe à chat séchée", "court": "Herbe à chat", "prix": "9,90 €",
    "fil": "Accessoires", "n_visuels": 4,
    "packshot": ("b1-packshot.jpg", "Sachet kraft refermable d'herbe à chat séchée, vue d'ensemble sur fond neutre"),
    "grille": [
        ("b1-saupoudrer.jpg", "Herbe à chat séchée saupoudrée à la main sur un poteau en sisal"),
        ("b1-chat.jpg", "Chat qui renifle le poteau en sisal saupoudré d'herbe à chat"),
        ("b1-sachet.jpg", "Le sachet de 10 g d'herbe à chat séchée tenu dans une main"),
    ],
    "bullets": [
        ("À saupoudrer sur son arbre neuf", ""),
        ("Herbe séchée, sans additif annoncé*", ""),
        ("Tous les chats n'y réagissent pas", ""),
    ],
    "bullets_mob": [
        ("À saupoudrer sur son arbre neuf", ""),
        ("Herbe séchée, sans additif annoncé*", ""),
        ("Tous les chats n'y réagissent pas", ""),
    ],
    "source_prix": "",
    "carton": CARTON_PETIT, "garantie": GARANTIE_SIMPLE, "bump": BUMP_JOUET,
    "bandes": [
        {"type": "colonnes", "kicker": "Le premier jour",
         "titre": "Un arbre neuf ne sent rien. C'est exactement le problème.",
         "chapo": "Un chat évalue un meuble au nez avant d'y monter. Un objet sorti du carton n'a "
                  "aucune odeur qui lui parle, et c'est souvent pour ça qu'il le contourne pendant "
                  "une semaine.",
         "colonnes": [
             ("Sur le poteau", "Une pincée frottée sur le sisal. C'est là qu'il faut qu'il gratte."),
             ("Sur la niche", "Une pincée au fond, pour qu'il y entre une première fois."),
             ("Pas partout", "Trois points suffisent. Saupoudrer l'arbre entier ne sert à rien."),
             ("Puis on arrête", "Une fois qu'il l'a adopté, l'herbe n'a plus de rôle à jouer."),
         ],
         "image": "b1-saupoudrer.jpg",
         "alt": "Herbe à chat séchée saupoudrée à la main sur un poteau en sisal"},
        {"type": "texte_image", "kicker": "Le sachet",
         "titre": "De l'herbe séchée, dans un kraft qui se referme",
         "chapo": "Le sachet se referme, ce qui compte pour une plante séchée : à l'air libre elle "
                  "perd son intérêt en quelques semaines. Gardez-le fermé entre deux usages, et "
                  "hors de sa portée, sinon il s'en occupera lui-même.",
         "specs": [("Contenu", "herbe à chat séchée"), ("Additifs", "aucun annoncé*"),
                   ("Sachet", "kraft refermable"),
                   ("Usage", "à saupoudrer ou à frotter"),
                   ("Conservation", "sachet fermé, à l'abri de l'air")],
         "image": "b1-sachet.jpg",
         "alt": "Le sachet de 10 g d'herbe à chat séchée tenu dans une main"},
        {"type": "image_texte", "kicker": "Ce qu'on ne vous promet pas",
         "titre": "Entre un et deux chats sur trois n'y réagissent pas du tout",
         "paras": [
             "La sensibilité à l'herbe à chat est héréditaire, et les chatons de moins de six mois "
             "n'y répondent en général pas. Ce n'est ni un défaut du produit, ni un défaut de "
             "votre chat.",
             "C'est pour cette raison que ce sachet coûte 9,90 € et pas davantage, et qu'il est "
             "proposé en complément d'un arbre plutôt que vendu comme une solution.",
         ],
         "image": "b1-chat.jpg",
         "alt": "Chat qui renifle le poteau en sisal saupoudré d'herbe à chat"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur cette herbe à chat",
         "questions": [
             ("Mon chat n'a aucune réaction, c'est normal ?",
              "Oui, c'est fréquent. La sensibilité est héréditaire et une partie des chats n'y "
              "répond pas, les chatons de moins de six mois notamment. Nous le disons avant "
              "l'achat plutôt qu'après."),
             ("J'en mets combien ?",
              "Une pincée sur deux ou trois points, pas plus : le poteau, le fond de la niche, le "
              "perchoir. Un arbre entièrement saupoudré ne l'attire pas davantage."),
             ("C'est dangereux ?",
              "Ce que nous savons vient de la fiche fournisseur : herbe séchée, sans additif "
              "annoncé.* Pour toute question de santé sur votre chat en particulier, votre "
              "vétérinaire répondra mieux que nous."),
         ]},
    ],
    "canvas": canvas("Herbe à chat · desktop 1440", "Herbe à chat · mobile 390", 5200, 6600,
        "HERBE A CHAT SECHEE · 9,90 €\n"
        "Vague 4, les accessoires. Sert aussi de bump sur les fiches d'arbre.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  contenu      herbe a chat sechee\n"
        "  additifs     AUCUN ANNONCE par le fournisseur\n"
        "  sachet       kraft refermable\n"
        "  contenance   l'alt d'un visuel dit 10 g. NON confirme par la fiche\n"
        "               fournisseur, donc la maquette ne l'ecrit nulle part.\n\n"
        "Aucune phrase de la maquette ne depasse ce tableau.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles :\n"
        "  4  « ca ne garantit pas que le chat s'y installe », « un an d'ignorance\n"
        "     totale ». Ce produit EST la reponse tactique a ce probleme : il sert le\n"
        "     premier jour, sur l'arbre neuf. La bande 1 explique ou en mettre.\n\n"
        "Ecartes :\n"
        "  5  le canape griffe : ce produit ne griffe rien, hors perimetre du bullet\n"
        "     canape, et c'est pour ca qu'il n'y figure pas.\n\n"
        "HONNETETE, ET C'EST LE CŒUR DE LA FICHE :\n"
        "La bande 3 et la FAQ 1 disent qu'une partie des chats n'y reagit pas. C'est\n"
        "un interdit du mining retourne en argument : le client SAIT que la promesse\n"
        "d'adoption est fausse, donc l'admettre est un differenciateur.\n\n"
        "La contenance de 10 g apparait dans l'alt d'un visuel deja en ligne mais n'est\n"
        "pas dans la fiche fournisseur. Elle n'est donc ecrite nulle part dans la\n"
        "maquette. A lever au prochain relevé fournisseur."),
}

SPECS["j1"] = {
    "titre": "Jouet à mâcher à l'herbe à chat", "court": "Jouet à mâcher", "prix": "4,90 €",
    "fil": "Accessoires", "n_visuels": 4,
    "packshot": ("j1-packshot.jpg", "Jouet à mâcher à l'herbe à chat, les cinq coloris alignés sur fond neutre"),
    "grille": [
        ("j1-chat.jpg", "Chat couché qui mord le jouet à mâcher garni d'herbe à chat"),
        ("j1-paume.jpg", "Le jouet à mâcher posé dans une paume, taille d'une souris en peluche"),
        ("j1-plateau.jpg", "Le jouet à mâcher posé sur le plateau d'un arbre à chat"),
    ],
    "bullets": [
        ("Il émet un son quand le chat mord", ""),
        ("Garni d'herbe à chat", ""),
        ("Offert avec un arbre", ""),
    ],
    "bullets_mob": [
        ("Il émet un son quand le chat mord", ""),
        ("Garni d'herbe à chat", ""),
        ("Offert avec un arbre", ""),
    ],
    "source_prix": "",
    "carton": CARTON_PETIT, "garantie": GARANTIE_SIMPLE, "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "Ce qu'il fait",
         "titre": "Un jouet qui répond. C'est la seule chose qui retient un chat seul.",
         "chapo": "Une balle ne fait rien quand personne ne la lance. Celui-ci émet un son sous la "
                  "morsure, ce qui suffit à relancer la séquence sans que vous soyez dans la pièce.",
         "colonnes": [
             ("Il sonne", "Sous la dent. Le bruit relance le jeu tout seul."),
             ("Il sent", "Garni d'herbe à chat, pour ceux qui y sont sensibles."),
             ("Sa taille", "Celle d'une souris. De quoi le tenir entre les pattes."),
             ("Sur l'arbre", "Posé sur un plateau, il donne une raison d'y monter."),
         ],
         "image": "j1-chat.jpg",
         "alt": "Chat couché qui mord le jouet à mâcher garni d'herbe à chat"},
        {"type": "texte_image", "kicker": "Le format",
         "titre": "La taille d'une souris, cinq coloris",
         "chapo": "Il tient dans une paume, ce qui veut dire qu'un chat peut le bloquer entre ses "
                  "pattes avant et le mordre à deux mâchoires. C'est le format qui déclenche la "
                  "séquence de jeu, pas la couleur.",
         "specs": [("Format", "celui d'une souris"), ("Coloris", "cinq"),
                   ("Garniture", "herbe à chat"), ("Son", "à la morsure"),
                   ("Offert", "avec tout arbre à chat")],
         "image": "j1-paume.jpg",
         "alt": "Le jouet à mâcher posé dans une paume, taille d'une souris en peluche"},
        {"type": "image_texte", "kicker": "Offert",
         "titre": "Il part dans le carton de tout arbre à chat, sans rien demander",
         "paras": [
             "Nous ne le vendons pas comme un accessoire à rajouter : il est offert avec chaque "
             "arbre du catalogue, parce qu'un objet à lui posé sur un plateau neuf est ce qui "
             "l'y fait monter la première fois.",
             "Commandé seul, il est facturé à son prix. C'est le seul cas où vous le payez.",
         ],
         "image": "j1-plateau.jpg",
         "alt": "Le jouet à mâcher posé sur le plateau d'un arbre à chat"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur ce jouet",
         "questions": [
             ("Je choisis la couleur ?",
              "Non. Cinq coloris existent et celui qui part est celui qui est en stock. Un chat ne "
              "distingue pas le rouge du vert comme nous : la couleur est un choix humain, pas un "
              "critère de jeu."),
             ("Mon chat ne réagit pas à l'herbe à chat.",
              "Le son fonctionne indépendamment : c'est la morsure qui le déclenche, pas l'odeur. "
              "Une partie des chats ne répond pas à l'herbe, et ce jouet a deux mécanismes "
              "justement pour cette raison."),
             ("Il est offert, vraiment ?",
              "Oui, avec tout arbre à chat du catalogue. Il apparaît dans la liste du carton sur "
              "chaque fiche d'arbre. Commandé seul, il est facturé 4,90 €."),
         ]},
    ],
    "canvas": canvas("Jouet à mâcher · desktop 1440", "Jouet à mâcher · mobile 390", 5200, 6600,
        "JOUET A MACHER A L'HERBE A CHAT · 4,90 €\n"
        "Vague 4, les accessoires. Produit le moins cher du catalogue, et cadeau\n"
        "dans le carton de tout arbre.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  mecanisme    emet un son a la morsure\n"
        "  garniture    herbe a chat\n"
        "  format       celui d'une souris, tient dans une paume\n"
        "  coloris      cinq, non choisis par le client\n"
        "  offert       avec tout arbre a chat. Facture 4,90 € commande seul.\n\n"
        "Aucune phrase de la maquette ne depasse ce tableau.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles :\n"
        "  4  « ca ne garantit pas que le chat s'y installe ». Le jouet pose sur un\n"
        "     plateau neuf est un declencheur, et c'est pour ca qu'il est offert avec\n"
        "     les arbres plutot que vendu a cote.\n\n"
        "Ecartes :\n"
        "  5  le canape griffe : ne griffe rien, hors perimetre du bullet canape.\n"
        "  8  aucune cote publiee. La bande 2 parle de « la taille d'une souris » et\n"
        "     s'appuie sur un visuel qui le montre dans une paume, pas sur un chiffre.\n\n"
        "La FAQ 2 assume que l'herbe ne marche pas sur tous les chats et met en avant le\n"
        "SON, qui lui fonctionne toujours. Deux mecanismes, on cite celui qui tient.\n\n"
        "ATTENTION AU GATE : ce produit est offert par une remise automatique, pas par\n"
        "une ligne de commande. Si la remise est desactivee, la bande 3 et la FAQ 3\n"
        "deviennent fausses. A verifier avant toute mise en ligne de cette fiche."),
}

SPECS["p1"] = {
    "titre": "Poteau sisal de rechange", "court": "Poteau rechange", "prix": "14,90 €",
    "fil": "Pièces de rechange", "n_visuels": 8,
    "packshot": ("p1-packshot.jpg", "Poteau sisal de rechange et sa visserie, vue d'ensemble sur fond neutre"),
    "grille": [
        ("p1-devisse.jpg", "Le poteau usé se dévisse, le poteau neuf prend sa place"),
        ("p1-remonte.jpg", "Chat qui griffe le poteau de rechange remonté sur son arbre"),
        ("p1-insert.jpg", "Insert fileté M8 à l'extrémité du poteau et sa tige en acier"),
        ("p1-sisal.jpg", "Corde de sisal enroulée serré sur le poteau, détail de matière"),
        ("p1-cotes.jpg", "Cotes du poteau de rechange : 6,5 cm de diamètre, insert M8, vis fournies"),
    ],
    "bullets": [
        ("L'arbre reste, la pièce change", ""),
        ("La pièce d'usure se vend à l'unité", ""),
        ("À l'unité, par 2 ou par 4", ""),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ("L'arbre reste, la pièce change", ""),
        ("La pièce d'usure se vend à l'unité", ""),
        ("À l'unité, par 2 ou par 4", ""),
        BULLET_CANAPE,
    ],
    "source_prix": SOURCE_PRIX,
    "carton": CARTON_PETIT, "garantie": GARANTIE_SIMPLE, "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "Ce qui s'use",
         "titre": "On ne jette pas un meuble parce qu'une corde est mangée.",
         "chapo": "C'est pourtant ce que le marché organise : des arbres dont le sisal est collé, "
                  "agrafé ou noyé dans la structure, donc irremplaçable. Un an, et l'objet entier "
                  "part à la benne.",
         "colonnes": [
             ("La structure", "Le bois, les plateformes, la niche. Ça ne s'use pas."),
             ("Le poteau", "La corde. C'est lui qui prend les griffes, donc lui qui part."),
             ("Deux vis", "Un insert fileté à chaque extrémité. Rien d'autre à démonter."),
             ("Cinq minutes", "L'arbre ne quitte pas son coin pendant le changement."),
         ],
         "image": "p1-devisse.jpg",
         "alt": "Le poteau usé se dévisse, le poteau neuf prend sa place"},
        {"type": "texte_image", "kicker": "Ce que vous recevez",
         "titre": "Un poteau gainé de sisal, ses inserts et sa visserie",
         "chapo": "La corde est enroulée serré sur toute la longueur. Aux deux extrémités, un "
                  "insert fileté M8 reçoit soit la vis courte, soit la tige à double filetage, "
                  "selon la position du poteau sur l'arbre.",
         "specs": [("Diamètre", "6,5 cm*"), ("Gaine", "corde de sisal enroulée serré"),
                   ("Extrémités", "un insert fileté M8 à chaque bout*"),
                   ("Visserie fournie", "une vis M8 de 3,5 cm, une tige de 7 cm*"),
                   ("Conditionnement", "à l'unité, par 2 ou par 4")],
         "image": "p1-insert.jpg",
         "alt": "Insert fileté M8 à l'extrémité du poteau et sa tige en acier"},
        {"type": "image_texte", "kicker": "La compatibilité",
         "titre": "Prévu pour Le Massif. Vérifiez avant de commander pour un autre arbre.",
         "paras": [
             "Ce poteau est celui du Massif : c'est sur cet arbre que la compatibilité est établie. "
             "Le diamètre, l'entraxe et le filetage M8 y correspondent.",
             "Sur un autre arbre, même de notre catalogue, nous ne l'affirmons pas tant que nous ne "
             "l'avons pas vérifié. Mesurez le diamètre de votre poteau et écrivez-nous : on vous "
             "répond avant que vous commandiez, pas après.",
         ],
         "note": "Les cotes ci-dessus sont celles publiées par le fabricant. Nous ne les avons pas "
                 "encore mesurées nous-mêmes sur pièce.*",
         "image": "p1-sisal.jpg",
         "alt": "Corde de sisal enroulée serré sur le poteau, détail de matière"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur ce poteau de rechange",
         "questions": [
             ("Il va sur n'importe quel arbre à chat ?",
              "Non, et nous ne le prétendrons pas. Il est prévu pour Le Massif, où la compatibilité "
              "est établie. Pour un autre arbre, mesurez le diamètre du poteau et son mode de "
              "fixation, puis écrivez-nous à contact@chateliers.com."),
             ("J'en prends combien ?",
              "Un par poteau à remplacer. Le lot de deux à 27,90 € et celui de quatre à 49,90 € "
              "existent pour ceux qui préfèrent en avoir d'avance plutôt que de recommander en "
              "urgence."),
             ("Combien de temps tient un poteau ?",
              "Nous ne l'annoncerons pas avant de l'avoir constaté. Ça dépend du chat et de sa "
              "fréquence de griffade. Ce que nous pouvons dire, c'est que le jour où il est mangé, "
              "la pièce existe."),
         ]},
    ],
    "canvas": canvas("Poteau de rechange · desktop 1440", "Poteau de rechange · mobile 390", 5600, 7000,
        "POTEAU SISAL DE RECHANGE · 14,90 € l'unite\n"
        "Vague 4. Piece de rechange, passee ACTIVE le 01/09.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  diametre     6,5 cm\n"
        "  gaine        corde de sisal enroulee serre\n"
        "  extremites   un insert filete M8 a chaque bout\n"
        "  visserie     une vis M8 de 3,5 cm, une tige double filetage de 7 cm\n"
        "  conditions   14,90 € l'unite, 27,90 € par 2, 49,90 € par 4\n"
        "  compatible   LE MASSIF. Rien d'autre n'est etabli.\n"
        "  duree        NON CONSTATEE\n\n"
        "Aucune phrase de la maquette ne depasse ce tableau.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles :\n"
        "  2  « un arbre par an a 30 € », « racheter avant l'ete »\n"
        "  9  « piece detachee introuvable », et le verbatim 5 etoiles « le vendeur m'a\n"
        "     renvoye un poteau ». C'est la fiche qui incarne ces deux problemes.\n\n"
        "Ecartes :\n"
        "  la DUREE de vie. La FAQ 3 refuse de la donner : rien n'est constate. La fiche\n"
        "  vend la DISPONIBILITE de la piece, pas sa longevite.\n\n"
        "LE POINT DUR, ET LA BANDE 3 EST BATIE DESSUS :\n"
        "la compatibilite n'est etablie QUE pour Le Massif. Laisser croire que ce poteau\n"
        "va sur n'importe quel arbre generait des retours et un mensonge. La fiche le\n"
        "dit, et renvoie vers contact@chateliers.com avant l'achat.\n"
        "C'est aussi pour ca que le 14,90 € ne figure QUE sur la fiche du Massif.",
        "A DOCUMENTER, PAS A CORRIGER\n\n"
        "Deux des huit medias de cette fiche n'ont PAS d'alt, en position 4 et 5.\n"
        "Ils ne sont pas repris dans la maquette. Ils n'ont pas ete supprimes : Raji\n"
        "travaille dans l'admin en parallele, et l'absence d'alt ne prouve pas qu'un\n"
        "media est parasite. A lui de trancher."),
}

# ------------------------------------- M2, le parcours en pin massif, rapatrie
# Ecrit a la main le 01/09, hors generateur. Rapatrie le 02/09 : sans spec, il
# n'avait pas de metachamp fiche.bandes, et le socle reecrit ne rend rien sans.
# Il avait donc perdu ses bandes en ligne.

SPECS["m2"] = {
    "titre": "Parcours mural en pin massif", "court": "Parcours pin", "prix": "149,00 €",
    "fil": "Arbres muraux", "n_visuels": 6,
    "packshot": ("m2-packshot.jpg", "Parcours mural en pin massif : maisonnette, poteau sisal, étagères et passerelle"),
    "grille": [
        ("m2-mur-habite.jpg", "Le parcours mural posé sur un pan de mur, le chat en train de monter"),
        ("m2-passerelle.jpg", "Chat qui traverse la passerelle en lattes de pin entre deux étagères"),
        ("m2-matiere.jpg", "Pin massif et corde de sisal du poteau à gratter, détail de matière"),
        ("m2-maisonnette.jpg", "Chat installé dans la maisonnette fermée en pin, découpe tête de chat"),
        ("m2-fixation.jpg", "Équerre en pin massif vissée au mur, détail de fixation"),
    ],
    "bullets": [
        ("Du vrai bois", " : maisonnette en pin"),
        ("Tout est mural, zéro cm au sol", ""),
        ("Un poteau de sisal dans le parcours", ""),
        ("Expédié de France*, un seul colis", ""),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ("Du vrai bois", " : maisonnette en pin"),
        ("Tout est mural, zéro cm au sol", ""),
        ("Un poteau de sisal dans le parcours", ""),
        ("Expédié de France*, un seul colis", ""),
        BULLET_CANAPE,
    ],
    "source_prix": SOURCE_PRIX,
    "carton": CARTON_MUR, "garantie": GARANTIE_MUR, "bump": BUMP,
    "bandes": [
        {"type": "colonnes", "kicker": "Élément par élément",
         "titre": "Cinq pièces qui s'enchaînent, et un poteau qui prend les griffes au passage.",
         "chapo": "Un parcours ne vaut que par son ordre : on monte, on traverse, on griffe, on se "
                  "cache. Chaque élément a sa fonction, et aucun n'est là pour faire nombre.",
         "colonnes": [
             ("L'échelle", "L'entrée du parcours. C'est par là qu'il quitte le sol."),
             ("La passerelle", "Des lattes de pin entre deux étagères. La partie qu'il traverse."),
             ("Le poteau sisal", "Sur le trajet. La griffade se fait en passant, pas en détour."),
             ("La maisonnette", "Fermée, en pin massif. L'endroit où il disparaît."),
         ],
         "image": "m2-mur-habite.jpg",
         "alt": "Le parcours mural posé sur un pan de mur, le chat en train de monter"},
        {"type": "texte_image", "kicker": "Les matières",
         "titre": "Du pin massif, et on le montre de près",
         "chapo": "C'est le seul mural du catalogue en pin massif, et c'est ce qui sépare un meuble "
                  "d'une étagère détournée. Le poteau, lui, est habillé de corde de sisal : c'est "
                  "la pièce qui prend les griffes.",
         "specs": [("Matière", "pin massif"), ("Composition", "cinq éléments"),
                   ("Griffade", "un poteau habillé de corde de sisal"),
                   ("Fixation", "équerres en pin, à visser au mur"),
                   ("Origine", "expédié depuis la France*")],
         "image": "m2-matiere.jpg",
         "alt": "Pin massif et corde de sisal du poteau à gratter, détail de matière"},
        {"type": "image_texte", "kicker": "Avant de percer",
         "titre": "Trois décisions, et le mur est à lui",
         "paras": [
             "Où il monte, par où il passe, où il s'arrête. Placez l'échelle près d'un meuble "
             "d'appui, faites passer la passerelle à hauteur de saut, et terminez par la "
             "maisonnette : le trajet se lit tout seul.",
             "Marquez les positions au crayon, faites monter le chat sur un meuble pour vérifier "
             "les écarts, et percez seulement après. Un trou se rebouche, un parcours mal ordonné "
             "ne s'utilise pas.",
         ],
         "note": "Cet ensemble est expédié depuis la France. Nous n'annoncerons un délai chiffré "
                 "qu'une fois une commande réellement reçue et chronométrée.*",
         "image": "m2-fixation.jpg",
         "alt": "Équerre en pin massif vissée au mur, détail de fixation"},
        {"type": "faq", "kicker": "Questions fréquentes",
         "titre": "Trois questions sur ce parcours mural",
         "questions": [
             FAQ_PERCER,
             ("Quelle différence avec le parcours à 119 € ?",
              "Celui-ci est en pin massif, compte cinq éléments et porte un poteau gainé de sisal. "
              "Le parcours à trois éléments est en bois clair, sans poteau de griffade. Si la "
              "griffade fait partie de vos raisons d'acheter, c'est celui-ci qu'il vous faut."),
             ("Il tient combien de temps à monter ?",
              "Nous ne l'annoncerons pas avant de l'avoir constaté sur une commande réelle. Ce que "
              "nous savons : tout arrive dans un seul colis, et rien d'autre n'est à acheter."),
         ]},
    ],
    "canvas": canvas("Parcours pin massif · desktop 1440", "Parcours pin massif · mobile 390", 5600, 7200,
        "PARCOURS MURAL EN PIN MASSIF · 149 €\n"
        "Ecrit a la main le 01/09, rapatrie dans le generateur le 02/09.\n\n"
        "FICHE D'IDENTITE, qui sert de gate :\n"
        "  matiere      PIN MASSIF, le seul mural du catalogue dans ce cas\n"
        "  composition  5 elements : maisonnette, poteau sisal, echelle, etageres\n"
        "  griffade     un poteau habille de corde de sisal, sur le trajet\n"
        "  fixation     equerres en pin, a visser au mur\n"
        "  origine      France, 3 jours au sourcing\n"
        "  cout / prix  31,30 € / 149 € = x4,76\n"
        "  preuve       4,8 sur 5, +3 000 ventes cote fournisseur\n\n"
        "Aucune phrase de la maquette ne depasse ce tableau.",
        "PROBLEMES RETENUS, banque des 90 verbatims\n\n"
        "Eligibles :\n"
        "  3  le salon : le pin massif se montre, il ne se cache pas\n"
        "  5  le canape : le poteau sisal prend les griffes\n"
        "  9  les pieces a l'unite : c'est un parcours compose\n\n"
        "Inverse en objection principale :\n"
        "  6  « aucun trou dans le mur » devient ici « il faut percer ». D'ou la bande\n"
        "     AVANT DE PERCER et la premiere question de la FAQ.\n\n"
        "Ecartes, faute de donnee :\n"
        "  1  le basculement : sans objet au mur\n"
        "  7  le montage en X minutes : non constate\n"
        "  8  les cotes au centimetre : la charge n'est pas publiee",
        "POURQUOI CETTE SPEC EXISTE\n\n"
        "La maquette m2 avait ete ecrite a la main, donc absente de specs_maquettes.py\n"
        "et de la table HANDLES de porter_bandes.py. Le portage du 02/09 l'a sautee.\n"
        "Le socle reecrit ne rendant RIEN sans metachamp, cette fiche a perdu ses bandes\n"
        "en ligne le temps que Raji le signale.\n\n"
        "Lecon : un socle qui ne rend rien sans donnee est le bon choix, mais il rend\n"
        "toute fiche oubliee visiblement vide. C'est preferable a une fiche qui ment,\n"
        "et ca demande un controle de couverture apres chaque portage."),
}
