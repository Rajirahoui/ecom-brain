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

BULLET_CANAPE = ("Un canapé neuf ? 249 € minimum", " : le sisal encaisse à sa place")
BULLET_CANAPE_FEUTRE = ("Un canapé neuf ? 249 € minimum", " : le feutre encaisse à sa place")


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
        ("a1-salon.jpg", "L'arbre à chat 184 cm dans un salon, le chat installé sur le plateau haut"),
        ("a1-hauteur.jpg", "L'arbre à chat de 184 cm, hauteur comparée à la porte du salon"),
        ("a1-matiere.jpg", "Peluche beige et poteau en sisal naturel, détail de matière"),
        ("a1-niche.jpg", "Chat installé dans la niche fermée de l'arbre à chat 184 cm"),
        ("a1-carton.jpg", "Carton de livraison de l'arbre à chat 184 cm"),
    ],
    "bullets": [
        ("184 cm de haut, 53 × 43 cm au sol", " : il monte sans manger le salon*"),
        ("Sept poteaux gainés de sisal", " : les griffes ont enfin où aller"),
        ("Deux chats, deux cachettes", " : deux niches fermées, deux perchoirs et un hamac"),
        ("10 kg une fois monté", " : il ne se dérobe pas sous le saut*"),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ("184 cm de haut, 53 × 43 au sol*", ""),
        ("Sept poteaux gainés de sisal", " : les griffes ont où aller"),
        ("Deux chats, deux cachettes", " : deux niches, un hamac"),
        ("10 kg une fois monté*", ""),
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
         "alt": "L'arbre à chat 184 cm dans un salon, le chat installé sur le plateau haut"},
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
         "alt": "L'arbre à chat de 184 cm, hauteur comparée à la porte du salon"},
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
        ("a3-salon.jpg", "Arbre à chat cactus calé du sol au plafond dans un salon habité"),
        ("a3-plafond.jpg", "Embout réglable de l'arbre à chat pressé contre le plafond, sans perçage"),
        ("a3-matiere.jpg", "Corde de sisal verte du tronc cactus, détail de matière"),
        ("a3-hamac.jpg", "Chat endormi dans le hamac suspendu en haut de l'arbre cactus"),
        ("a3-carton.jpg", "Carton de livraison de l'arbre à chat cactus dans l'entrée"),
    ],
    "bullets": [
        ("Il se cale entre le sol et le plafond", " : la hauteur s'ajuste à votre pièce"),
        ("Rien à percer, rien à visser", " : il se démonte comme il se pose"),
        ("Le tronc est gainé de sisal", " : les griffes montent avec le chat"),
        ("Cinq niveaux et un hamac", " : de quoi grimper, guetter et dormir"),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ("Calé entre le sol et le plafond", " : hauteur réglable"),
        ("Rien à percer, rien à visser", ""),
        ("Le tronc est gainé de sisal", ""),
        ("Cinq niveaux et un hamac", ""),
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
         "alt": "Arbre à chat cactus calé du sol au plafond dans un salon habité"},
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
        ("a4-salon.jpg", "Arbre à chat compact gris dans un salon habité, le chat sur le perchoir"),
        ("a4-niche.jpg", "Chat installé dans la niche fermée de l'arbre à chat compact"),
        ("a4-matiere.jpg", "Peluche grise et poteau en sisal beige, détail de matière"),
        ("a4-hauteur.jpg", "Arbre à chat compact de 71,8 cm posé au sol du salon"),
        ("a4-carton.jpg", "Carton de livraison de l'arbre à chat compact dans l'entrée"),
    ],
    "bullets": [
        ("La niche fait 34 × 27 × 30 cm", " : vous savez avant d'acheter s'il y tiendra*"),
        ("Deux configurations de montage", " : il s'adapte au coin que vous avez"),
        ("Le sisal prend les griffes", ", votre canapé souffle"),
        ("71,8 cm de haut, 38 × 27 au sol", " : il tient dans un studio*"),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ("Niche de 34 × 27 × 30 cm*", ""),
        ("Deux configurations de montage", ""),
        ("Le sisal prend les griffes", ", pas le canapé"),
        ("71,8 cm, base 38 × 27*", ""),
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
         "alt": "Arbre à chat compact gris dans un salon habité, le chat sur le perchoir"},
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
        ("a5-salon.jpg", "Arbre à chat gris dans un salon habité, le chat sur le plateau rond"),
        ("a5-niche.jpg", "Chat installé dans la niche fermée de l'arbre à chat gris"),
        ("a5-matiere.jpg", "Peluche grise et poteau en sisal beige, détail de matière"),
        ("a5-perchoir.jpg", "Perchoir supérieur à rebord de l'arbre à chat gris"),
        ("a5-carton.jpg", "Carton de livraison de l'arbre à chat gris dans l'entrée"),
    ],
    "bullets": [
        ("Deux niches fermées", " : chacun la sienne, sans négociation"),
        ("Un perchoir à rebord tout en haut", " : celui qui gagne dort au-dessus"),
        ("Le sisal prend les griffes", ", votre canapé souffle"),
        ("Une corde suspendue le long du tronc", " : de quoi s'occuper seul"),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ("Deux niches fermées", " : chacun la sienne"),
        ("Un perchoir à rebord en haut", ""),
        ("Le sisal prend les griffes", ", pas le canapé"),
        ("Une corde suspendue", " : de quoi s'occuper seul"),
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
         "alt": "Arbre à chat gris dans un salon habité, le chat sur le plateau rond"},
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
        ("a6-salon.jpg", "Tour-nid en feutre camel dans un salon habité, le chat sur le plateau du haut"),
        ("a6-nid.jpg", "Chat installé dans le nid fermé, ouverture ronde et pompon suspendu"),
        ("a6-matiere.jpg", "Feutre épais camel et tenon de bois clair, détail de matière"),
        ("a6-modules.jpg", "Les modules empilés de la tour-nid et leurs tenons de bois"),
        ("a6-carton.jpg", "Carton de livraison de la tour-nid dans l'entrée"),
    ],
    "bullets": [
        ("Du feutre et du bois", " : ni moquette grise, ni plastique"),
        ("Un nid fermé", " : l'endroit où un chaton se sent en sécurité"),
        ("La paroi se gratte", " : le feutre prend les griffes à la place du canapé"),
        ("Des modules empilés", " : il monte sans prendre la place d'un meuble"),
        BULLET_CANAPE_FEUTRE,
    ],
    "bullets_mob": [
        ("Du feutre et du bois", " : ni moquette, ni plastique"),
        ("Un nid fermé", " : la sécurité d'un chaton"),
        ("La paroi se gratte", " : pas le canapé"),
        ("Des modules empilés", ""),
        BULLET_CANAPE_FEUTRE,
    ],
    "source_prix": SOURCE_PRIX,
    "carton": CARTON,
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
         "alt": "Tour-nid en feutre camel dans un salon habité, le chat sur le plateau du haut"},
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
        ("a2-salon.jpg", "L'arbre à chat 170 cm dans un salon habité, le chat sur le perchoir haut"),
        ("a2-hauteur.jpg", "L'arbre à chat de 170 cm annoncés posé contre le mur du salon"),
        ("a2-matiere.jpg", "Peluche beige et poteau en sisal naturel, détail de matière"),
        ("a2-niche.jpg", "Chat installé dans la niche fermée de l'arbre à chat 170 cm"),
        ("a2-carton.jpg", "Carton de livraison de l'arbre à chat 170 cm dans l'entrée"),
    ],
    "bullets": [
        ("170 cm, il voit tout de là-haut", " : la hauteur annoncée par le fabricant*"),
        ("Le sisal prend les griffes", ", votre canapé souffle"),
        ("Chacun son étage", " : perchoirs, niche fermée, panier suspendu et hamac"),
        ("Il tient debout tout seul", " : rien à percer, rien à fixer au mur"),
        BULLET_CANAPE,
    ],
    "bullets_mob": [
        ("170 cm, il voit tout de là-haut*", ""),
        ("Le sisal prend les griffes", ", pas le canapé"),
        ("Chacun son étage", " : niche, panier, hamac"),
        ("Il tient debout seul", " : rien à percer"),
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
         "alt": "L'arbre à chat 170 cm dans un salon habité, le chat sur le perchoir haut"},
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
         "alt": "L'arbre à chat de 170 cm annoncés posé contre le mur du salon"},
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
