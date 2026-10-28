"""Fiches des peluches importees par DSERS (20/10/2026) : titre SEO, copy, options en francais, prix, photos.

Les produits restent ceux de DSERS (memes variantes, memes SKU : le mapping fournisseur ne bouge pas).
On renomme, on reecrit, on trie les photos ; rien n'est publie sur la boutique en ligne ici.
Photos retirees : femme visible (meme une main), autre article, texte etranger (gate HALAL, description vraie).
Usage : python3 donnees/fiches_peluches.py [cle]   (sans cle : toutes les fiches)
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from boutique import charger_env, graphql, verifier_boutique  # noqa: E402
import seo_jotaro as sj  # noqa: E402

BOUTIQUE = "016bth-kb.myshopify.com"
GID = "gid://shopify/Product/"
MEDIA = "gid://shopify/MediaImage/"

FICHES = {
    "kawaii-16": {
        "id": GID + "16100435984715",
        "titre": "Petite peluche kawaii 16 cm, 14 animaux tout doux",
        "handle": "petite-peluche-kawaii-16-cm",
        "seo_titre": "Petite peluche kawaii 16 cm, 14 animaux | Calinuage",
        "seo_desc": "Ours, panda roux, pingouin, lapin : 14 petites peluches kawaii de 16 cm, toutes rondes et "
                    "toutes douces. Le cadeau qui tient dans la main. Livraison offerte.",
        "tags": ["peluche:ours", "peluche:lapin", "peluche:panda", "peluche:renard", "peluche:mouton",
                 "peluche:cochon", "peluche:chien", "peluche:chat", "taille:petite"],
        "accroche": "Elle tient dans une petite main, et ne la quitte plus.",
        "benefices": ["Un poil si doux qu'on la serre",
                      "16 cm, elle suit partout",
                      "14 bouilles au choix, il y a forcément la sienne"],
        "pourquoi": {"titre": "La petite amie qu'on emporte partout", "cartes": [
            {"titre": "Douce comme un nuage",
             "texte": "Son poil long et soyeux appelle le câlin. Le soir, elle se cale sous la joue, juste à la bonne place."},
            {"titre": "Toujours dans la poche",
             "texte": "Assez petite pour le sac de la sieste ou la poche du manteau. Chez mamie, en voiture, à l'école : elle est de toutes les aventures."},
            {"titre": "Le cadeau qui fait sourire",
             "texte": "Ours, panda roux, poussin ou pingouin : vous choisissez celle qui lui ressemble. Le paquet s'ouvre, et le sourire arrive tout de suite."}]},
        "histoire": [
            "Il y a les peluches qu'on range sur une étagère. Et il y a celle qu'on emmène partout, qu'on serre fort le soir et qu'on cherche dans toute la maison le matin.",
            "Toute ronde, avec ses joues roses et ses yeux qui brillent, cette petite peluche est faite pour les câlins. Son poil long est d'une douceur folle, et ses 16 cm tiennent pile dans une petite main.",
            "Ours, lapin aux grandes oreilles, panda, pingouin, renard, mouton : quatorze bouilles à offrir seule, ou à collectionner."],
        "details": ["Taille : 16 cm de haut",
                    "Toucher : peluche à poil long, rembourrage moelleux en fibre",
                    "14 animaux : ours, lapin, panda, panda roux, pingouin, renard, mouton, éléphant, cochon, poussin, chien, chat, loutre, tigre"],
        "dimensions": "16 cm de haut",
        "matiere": "Peluche à poil long, rembourrage en fibre",
        "options": {
            "Color": ("Animal", {"A": "Ours", "B": "Éléphant", "C": "Lapin", "D": "Pingouin", "E": "Panda",
                                 "F": "Loutre", "G": "Tigre", "H": "Mouton", "I": "Cochon", "J": "Chien",
                                 "K": "Renard", "L": "Panda roux", "M": "Poussin", "N": "Chat"}),
            "Height": ("Taille", {"16cm": "16 cm"}),
        },
        "prix": {"*": "19.90"},
        "photos": [  # ordre final ; toute autre photo du produit est supprimee
            ("74859214242123", "Famille de petites peluches kawaii : ours, mouton, pingouin, loutre, cochon, tigre, éléphant et lapin"),
            ("74859214602571", "Petite peluche ours de 16 cm, toute ronde et toute douce"),
            ("74859214504267", "Petite peluche lapin crème aux grandes oreilles de 16 cm, toute ronde et toute douce"),
            ("74859214569803", "Petite peluche panda de 16 cm, toute ronde et toute douce"),
            ("74859214635339", "Petite peluche panda roux de 16 cm, toute ronde et toute douce"),
            ("74859214274891", "Petite peluche pingouin gris de 16 cm, toute ronde et toute douce"),
            ("74859214307659", "Petite peluche renard de 16 cm, toute ronde et toute douce"),
            ("74859214471499", "Petite peluche mouton blanc de 16 cm, toute ronde et toute douce"),
            ("74859214537035", "Petite peluche éléphant bleu de 16 cm, toute ronde et toute douce"),
            ("74859214438731", "Petite peluche cochon rose de 16 cm, toute ronde et toute douce"),
            ("74859214668107", "Petite peluche poussin jaune de 16 cm, toute ronde et toute douce"),
            ("74859214340427", "Petite peluche chien blanc de 16 cm, toute ronde et toute douce"),
            ("74859214373195", "Petite peluche chat siamois de 16 cm, toute ronde et toute douce"),
            ("74859214700875", "Petite peluche loutre de 16 cm, toute ronde et toute douce"),
            ("74859214405963", "Petite peluche tigre roux de 16 cm, toute ronde et toute douce"),
        ],
    },
    "chat-couche-25": {"id": GID + "16100435722571",
     'titre': 'Peluche chat couché 25 cm, siamois, gris ou tricolore',
     'handle': 'peluche-chat-couche-25-cm',
     'seo_titre': 'Peluche chat couché 25 cm, toute douce | Calinuage',
     'seo_desc': 'Un petit chat allongé aux grands yeux brillants : siamois, gris ou tricolore. 25 cm de douceur à '
                 'câliner ou à offrir. Livraison offerte.',
     'tags': ['peluche:chat'],
     'accroche': 'Il se roule contre vous, comme un vrai chaton.',
     'benefices': ['De grands yeux qui font fondre',
                   "25 cm allongé, parfait pour la sieste",
                   'Trois chatons au choix : siamois, gris ou tricolore'],
     'pourquoi': {'titre': 'Un chaton qui ne griffe jamais',
                  'cartes': [{'titre': 'Tout doux, tout calme',
                              'texte': 'Son poil velouté invite à le caresser encore et encore. Couché sur le lit, il '
                                       "attend sagement l'heure du dodo."},
                             {'titre': 'Pour les amoureux des chats',
                              'texte': "Pour l'enfant qui rêve d'un chaton, ou qui veut le même que le chat de la "
                                       'maison. Il trouve vite sa place au creux des bras.'},
                             {'titre': "Le cadeau qu'on ne lâche plus",
                              'texte': "Ses grands yeux et sa bouille ronde se remarquent dès qu'on ouvre le paquet. Un "
                                       "compagnon qu'on n'a plus envie de quitter."}]},
     'histoire': ['Les oreilles un peu en arrière, la queue relevée, de grands yeux qui vous regardent : ce petit chat '
                  'est allongé, prêt pour la sieste.',
                  'Son poil est doux et velouté, sa forme ronde se glisse contre la joue. Siamois, gris ou tricolore : '
                  'choisissez celui qui ressemble au chat de vos rêves.'],
     'details': ['Taille : 25 cm, allongé',
                 'Toucher : peluche douce et veloutée',
                 '3 chatons : siamois, gris, tricolore'],
     'dimensions': '25 cm, allongé',
     'matiere': 'Peluche douce et veloutée',
     'options': {'Color': ('Modèle', {'A': 'Tricolore', 'B': 'Siamois', 'C': 'Gris'}),
                 'Height': ('Taille', {'25cm': '25 cm'})},
     'prix': {'*': '27.90'},
     'photos': [('74859212702027', 'Trois peluches chat couché : tricolore, siamois et gris'),
                ('74859212734795', 'Peluche chat siamois couché sur un livre'),
                ('74859212865867', 'Peluche chat tricolore couché, 25 cm'),
                ('74859212800331', 'Peluches chat siamois et chat gris côte à côte'),
                ('74859212833099', 'Peluche chat gris couché aux yeux dorés'),
                ('74859212767563', 'Peluche chat gris couché, vue de profil')]},
    "lapin-grognon": {"id": GID + "16100435820875",
     'titre': 'Peluche lapin grognon 30 ou 38 cm, tout bouclé',
     'handle': 'peluche-lapin-grognon',
     'seo_titre': 'Peluche lapin grognon tout bouclé, 30 ou 38 cm | Calinuage',
     'seo_desc': 'Sourcils froncés, poil bouclé, longues oreilles : ce lapin grognon fait rire toute la maison. Un gros '
                 'câlin en 30 ou 38 cm. Livraison offerte.',
     'tags': ['peluche:lapin'],
     'accroche': 'Il boude, mais il adore les câlins.',
     'benefices': ['Il boude, et toute la famille rit', 'Ses oreilles autour du cou, au coucher', 'Son jumeau chez mamie, même bouderie'],
     'pourquoi': {'titre': 'Le grognon le plus câlin de la maison',
                  'cartes': [{'titre': 'Il fait rire, même les jours gris',
                              'texte': 'Ses sourcils froncés et sa moue boudeuse ont un effet immédiat : on éclate de '
                                       'rire. Impossible de rester fâché devant lui.'},
                             {'titre': 'Fait pour les gros câlins',
                              'texte': "Ses longues oreilles s'enroulent autour du cou, son poil bouclé est doux sous la "
                                       'joue. Il se serre fort, le soir comme au réveil.'},
                             {'titre': 'Le cadeau dont on parle',
                              'texte': "Drôle et tendre à la fois : le genre de cadeau qu'on montre à tout le monde en "
                                       'le déballant.'}]},
     'histoire': ["Les sourcils froncés, la moue boudeuse, l'air de dire « laissez-moi tranquille ». Et pourtant, ce "
                  "lapin ne demande qu'une chose : qu'on le prenne dans les bras.",
                  "Son poil tout bouclé est d'une grande douceur, ses longues oreilles retombent comme celles d'un "
                  'doudou. En 30 ou 38 cm, il a la taille idéale pour les gros câlins du soir.'],
     'details': ['Taille : 30 cm ou 38 cm',
                 'Toucher : poil bouclé très doux, longues oreilles souples',
                 'Coloris : beige et blanc'],
     'dimensions': '30 cm ou 38 cm',
     'matiere': 'Poil bouclé très doux',
     'options': {'Color': ('Coloris', {'WHITE': 'Beige'}), 'Height': ('Taille', {'30cm': '30 cm', '38cm': '38 cm'})},
     'prix': {'30 cm': '31.90', '38 cm': '47.90'},
     'photos': [('74859213291851', 'Peluche lapin grognon beige aux longues oreilles, avec des lunettes')]},
    "chat-noir-rond": {"id": GID + "16100435853643",
     'titre': 'Peluche chat noir tout rond, 9, 15 ou 25 cm',
     'handle': 'peluche-chat-noir-tout-rond',
     'seo_titre': 'Peluche chat noir tout rond kawaii, 9 à 25 cm | Calinuage',
     'seo_desc': 'Un petit chat noir tout rond aux grands yeux dorés, en 9, 15 ou 25 cm. Oreilles noires ou violettes. '
                 'Le compagnon kawaii qui fait craquer.',
     'tags': ['peluche:chat', 'taille:petite'],
     'accroche': 'Une petite boule de douceur aux grands yeux dorés.',
     'benefices': ['Tout rond, tout doux, à serrer fort',
                   '3 tailles, du mini au coussin câlin',
                   'Oreilles noires ou violettes, à vous de choisir'],
     'pourquoi': {'titre': "Le chat noir qu'on adopte au premier regard",
                  'cartes': [{'titre': 'Une bouille irrésistible',
                              'texte': 'Ses grands yeux dorés et sa forme toute ronde font craquer petits et grands. '
                                       'Posé sur le lit, il illumine la chambre.'},
                             {'titre': 'Partout avec vous',
                              'texte': "En 9 cm, il s'accroche au sac ou au cartable. En 15 cm, il tient dans la main. "
                                       'En 25 cm, il devient un coussin à câlins.'},
                             {'titre': "La famille s'agrandit",
                              'texte': "Le grand et le petit côte à côte, c'est encore plus mignon. Un pour soi, un pour "
                                       'offrir.'}]},
     'histoire': ['Noir comme la nuit, rond comme une balle, avec de grands yeux dorés qui vous regardent tendrement : '
                  'ce petit chat a tout pour plaire.',
                  'Son tissu velouté est doux sous les doigts, sa petite queue se dresse fièrement. Choisissez sa taille '
                  'et la couleur de ses oreilles : noires, ou violettes pour une touche de fantaisie.'],
     'details': ['Tailles : 9 cm, 15 cm ou 25 cm',
                 'Toucher : peluche veloutée, forme toute ronde',
                 'Oreilles : noires ou violettes'],
     'dimensions': '9 cm, 15 cm ou 25 cm',
     'matiere': 'Peluche veloutée',
     'options': {'Color': ('Oreilles', {'black': 'Noires', 'purple': 'Violettes'}),
                 'Height': ('Taille', {'9cm': '9 cm', '15cm': '15 cm', '25cm': '25 cm'})},
     'prix': {'9 cm': '19.90', '15 cm': '19.90', '25 cm': '24.90'},
     'photos': [('74859213488459', 'Peluche chat noir tout rond aux grands yeux dorés'),
                ('74859213717835', 'Peluche chat noir tout rond aux oreilles violettes'),
                ('74859213521227', 'Deux peluches chat noir tout rond, oreilles noires et violettes'),
                ('74859213685067', 'Peluche chat noir tout rond, vue de face'),
                ('74859213619531', 'Petit chat noir tout rond posé sur un grand')]},
    "phoque-40": {"id": GID + "16100435886411",
     'titre': "Peluche phoque tout rond 40 cm, l'oreiller câlin",
     'handle': 'peluche-phoque-40-cm',
     'seo_titre': 'Peluche phoque tout rond 40 cm, ultra doux | Calinuage',
     'seo_desc': "Un phoque tout rond de 40 cm, les yeux fermés comme s'il dormait. Brun, bleu ou blanc, il se serre "
                 'comme un oreiller. Livraison offerte.',
     'tags': ['peluche:phoque'],
     'accroche': "Il dort déjà. Il n'attend plus que vos bras.",
     'benefices': ['Les yeux fermés, il invite à la sieste',
                   '40 cm tout ronds, comme un oreiller',
                   'Poil long et duveteux, en trois coloris doux'],
     'pourquoi': {'titre': 'Le compagnon des siestes réussies',
                  'cartes': [{'titre': 'Un oreiller qui fait des câlins',
                              'texte': 'Rond et moelleux, il se cale sous la tête ou dans les bras. Pour la sieste, la '
                                       'lecture ou un film sous la couette.'},
                             {'titre': 'Une bouille toute paisible',
                              'texte': "Ses petits yeux fermés et son museau tout doux respirent le calme. Rien qu'à le "
                                       'regarder, on a envie de bâiller.'},
                             {'titre': 'Trois phoques, trois caractères',
                              'texte': 'Le brun chocolat, le bleu tacheté, le blanc comme neige. On choisit le sien, ou '
                                       'on réunit la famille.'}]},
     'histoire': ["Les yeux fermés, le museau tout rond, il a l'air de faire le plus beau rêve du monde. Ce phoque en "
                  'peluche est une invitation à ralentir.',
                  'Avec ses 40 cm et son poil long et duveteux, il se serre comme un oreiller. On le prend pour la '
                  'sieste, on le garde pour la nuit.'],
     'details': ['Taille : 40 cm',
                 'Toucher : poil long et duveteux, forme toute ronde',
                 'Coloris : brun, bleu tacheté ou blanc'],
     'dimensions': '40 cm',
     'matiere': 'Poil long et duveteux',
     'options': {'Color': ('Coloris', {'A': 'Brun', 'B': 'Bleu', 'C': 'Blanc'})},
     'prix': {'Blanc': '44.90', '*': '31.90'},
     'photos': [('74859213947211', 'Trois peluches phoque endormies : blanc, bleu tacheté et brun')]},
    "westie-42": {"id": GID + "16100436017483",
     'titre': 'Peluche chien westie 42 cm, poil tout bouclé',
     'handle': 'peluche-chien-westie-42-cm',
     'seo_titre': 'Peluche chien westie 42 cm, poil bouclé | Calinuage',
     'seo_desc': "Un petit westie blanc de 42 cm, allongé, au poil tout bouclé et aux oreilles roses. Le chiot qu'on "
                 'serre sans jamais le promener. Livraison offerte.',
     'tags': ['peluche:chien'],
     'accroche': 'Le chiot dont il rêvait, sans les promenades sous la pluie.',
     'benefices': ["Le chiot qu'il réclamait, enfin à lui", 'Allongé contre lui, il veille la nuit', 'Son jumeau chez mamie, même chiot'],
     'pourquoi': {'titre': 'Le meilleur ami à quatre pattes',
                  'cartes': [{'titre': "Pour l'enfant qui réclame un chien",
                              'texte': "Il l'attendait depuis longtemps. Ce westie arrive avec sa bouille craquante, et "
                                       'il ne quitte plus la chambre.'},
                             {'titre': 'Un câlin grand format',
                              'texte': 'Allongé de tout son long, il se serre comme un vrai chiot endormi. Son poil '
                                       'bouclé est un bonheur sous les doigts.'},
                             {'titre': 'Le cadeau qui fait crier de joie',
                              'texte': "Le moment où l'on ouvre la boîte et qu'on découvre ce petit chien blanc, on ne "
                                       "l'oublie pas."}]},
     'histoire': ['La truffe noire, les oreilles roses dressées, le poil blanc tout bouclé : allongé sur le tapis, ce '
                  "westie a l'air de vous attendre.",
                  "Avec ses 42 cm, c'est un vrai compagnon de câlins. Il se pose au pied du lit, se glisse sous le bras "
                  'devant un dessin animé, et devient vite le meilleur ami de la maison.'],
     'details': ['Taille : 42 cm, allongé', 'Toucher : poil bouclé très doux', 'Coloris : blanc, oreilles roses'],
     'dimensions': '42 cm, allongé',
     'matiere': 'Poil bouclé très doux',
     'options': {'Color': ('Modèle', {'A': 'Westie'}), 'Height': ('Taille', {'42cm': '42 cm'})},
     'prix': {'*': '30.90'},
     'photos': [('74859214733643', 'Peluche chien westie blanc allongé sur un tapis')]},
    "highland-25": {"id": GID + "16100436050251",
     'titre': 'Peluche vache highland 25 cm, toute poilue',
     'handle': 'peluche-vache-highland-25-cm',
     'seo_titre': 'Peluche vache highland 25 cm, poil long | Calinuage',
     'seo_desc': 'La vache des Highlands en peluche : longue frange, petites cornes et poil tout ébouriffé. 25 cm, en '
                 'roux, noir ou blanc. Livraison offerte.',
     'tags': ['peluche:vache'],
     'accroche': 'Sa frange cache ses yeux, pas son charme.',
     'benefices': ['Longue frange et poil ébouriffé',
                   "25 cm assise, elle trône sur le lit",
                   'Rousse, noire ou blanche, comme en Écosse'],
     'pourquoi': {'titre': "Un petit bout d'Écosse dans la chambre",
                  'cartes': [{'titre': 'Une bouille qui fait craquer',
                              'texte': 'Sa frange qui tombe sur les yeux, son museau tout doux et ses petites cornes : '
                                       'on fond dès le premier regard.'},
                             {'titre': 'Toute douce, toute poilue',
                              'texte': 'Son long poil se caresse sans fin. Assise bien droite, elle veille sur le lit et '
                                       'attend le câlin du soir.'},
                             {'titre': 'Le cadeau qui sort du lot',
                              'texte': 'Pour celui qui a déjà des ours et des lapins, la vache highland apporte une '
                                       "touche d'originalité qui plaît aux petits comme aux grands."}]},
     'histoire': ['Comme ses cousines des Highlands, cette petite vache a la frange en bataille, de petites cornes et un '
                  'long poil qui donne envie de la caresser.',
                  'Assise bien droite du haut de ses 25 cm, elle a tout le charme de la campagne écossaise. Rousse, '
                  'noire ou blanche : laquelle va-t-il choisir ?'],
     'details': ['Taille : 25 cm, assise',
                 'Toucher : poil long et doux, petites cornes en peluche',
                 'Coloris : roux, noir ou blanc'],
     'dimensions': '25 cm, assise',
     'matiere': 'Poil long et doux',
     'options': {'Color': ('Coloris', {'Black': 'Noir', 'Brown': 'Roux', 'White': 'Blanc'}),
                 'Height': ('Taille', {'25cm': '25 cm'})},
     'prix': {'*': '27.90'},
     'photos': [('74859214930251', 'Peluche vache highland rousse assise, longue frange'),
                ('74859215159627', 'Peluche vache highland blanche assise'),
                ('74859215192395', 'Peluche vache highland noire assise'),
                ('74859214963019', 'Peluche vache highland rousse vue de dos'),
                ('74859215126859', 'Peluche vache highland rousse, 25 cm')]},
    "vache-30": {"id": GID + "16100436083019",
     'titre': 'Peluche vache toute douce 30 cm, 4 coloris',
     'handle': 'peluche-vache-30-cm',
     'seo_titre': 'Peluche vache toute douce 30 cm, 4 coloris | Calinuage',
     'seo_desc': 'Une petite vache au grand sourire, assise et toute douce : noire, rose, bleue ou violette. 30 cm de '
                 'tendresse à câliner ou à offrir. Livraison offerte.',
     'tags': ['peluche:vache'],
     'accroche': 'Son grand sourire est contagieux.',
     'benefices': ['Un sourire brodé qui met en joie',
                   'Poil doux et sabots tout moelleux',
                   'Noire, rose, bleue ou violette, pour chaque chambre'],
     'pourquoi': {'titre': 'La vache la plus joyeuse du pré',
                  'cartes': [{'titre': 'Un sourire qui fait du bien',
                              'texte': 'Avec son museau tout rond et son large sourire, elle donne envie de sourire à '
                                       "son tour. Le matin, c'est la première qu'on embrasse."},
                             {'titre': 'Douce de la tête aux sabots',
                              'texte': 'Son poil tout doux et ses gros sabots moelleux appellent les câlins. Assise, '
                                       'elle tient compagnie sur le lit ou dans le canapé.'},
                             {'titre': 'Une couleur pour chaque enfant',
                              'texte': 'La classique noire et blanche, ou une touche de rose, de bleu ou de violet. On '
                                       'choisit celle qui lui ressemble.'}]},
     'histoire': ['Le museau tout rond, de petites cornes et un sourire qui ne la quitte jamais : cette vache en '
                  "peluche, c'est la bonne humeur faite câlin.",
                  'Assise sur ses gros sabots moelleux, elle mesure 30 cm, la taille parfaite pour se blottir dans les '
                  'bras. Noire et blanche comme au pré, ou en rose, bleu ou violet pour plus de fantaisie.'],
     'details': ['Taille : 30 cm, assise',
                 'Toucher : poil doux, sabots moelleux',
                 'Coloris : noir, rose, bleu ou violet'],
     'dimensions': '30 cm, assise',
     'matiere': 'Poil doux',
     'options': {'Color': ('Coloris', {'Black': 'Noir', 'Pink': 'Rose', 'Blue': 'Bleu', 'Purple': 'Violet'}),
                 'Height': ('Taille', {'30cm': '30 cm'})},
     'prix': {'*': '28.90'},
     'photos': [('74859215225163', "Peluche vache noire et blanche assise dans l'herbe"),
                ('74859215421771', 'Peluche vache rose et blanche au grand sourire'),
                ('74859215454539', 'Peluche vache bleue et blanche au grand sourire'),
                ('74859215487307', 'Peluche vache violette et blanche au grand sourire'),
                ('74859215520075', 'Peluche vache noire et blanche, 30 cm'),
                ('74859215257931', 'Peluche vache noire et blanche posée sur un plaid'),
                ('74859215290699', 'Deux peluches vache noire et blanche côte à côte')]},
    "requin": {"id": GID + "16100436115787",
     'titre': 'Grande peluche requin 40 ou 58 cm, toute douce',
     'handle': 'grande-peluche-requin',
     'seo_titre': 'Grande peluche requin 40 ou 58 cm, toute douce | Calinuage',
     'seo_desc': 'Un grand requin bleu tout doux, avec ses petites dents en tissu, qui se serre comme un traversin. 40 '
                 'ou 58 cm, seul ou en lot de 2. Livraison offerte.',
     'tags': ['peluche:requin'],
     'accroche': 'Le plus gentil requin des océans.',
     'benefices': ["L'air féroce, mais un vrai nounours", 'Son traversin des aventures du soir', 'Seul ou à deux, jamais de dispute'],
     'pourquoi': {'titre': 'Un grand requin au cœur tendre',
                  'cartes': [{'titre': 'Le copain des grandes aventures',
                              'texte': 'Il plonge sous la couette, traverse le salon et part en mission au fond du lit. '
                                       'Avec lui, chaque soir devient une aventure.'},
                             {'titre': 'Un traversin à serrer',
                              'texte': "Long et moelleux, il se serre de tout son long. Parfait pour s'endormir blotti, "
                                       'ou pour caler la tête devant un dessin animé.'},
                             {'titre': 'Seul ou à deux',
                              'texte': 'Un requin pour la chambre, ou le lot de deux pour les frères et sœurs. Personne '
                                       'ne se dispute le plus gros câlin.'}]},
     'histoire': ['La nageoire fière, le ventre blanc et une rangée de petites dents en tissu : de loin, il '
                  "impressionne. De près, c'est le plus câlin des requins.",
                  "En 40 ou 58 cm, il a la taille d'un vrai traversin : on le serre, on le traîne partout, on s'endort "
                  'contre lui. Et comme il est encore meilleur à deux, il existe aussi en lot.'],
     'details': ['Taille : 40 cm ou 58 cm',
                 'Toucher : tissu doux, ventre blanc moelleux',
                 "Format : à l'unité, ou en lot de 2 en 40 cm"],
     'dimensions': '40 cm ou 58 cm',
     'matiere': 'Tissu doux',
     'options': {'Color': ('Format', {'Blue': "À l'unité", '2pcs': 'Lot de 2'}),
                 'Height': ('Taille', {'40cm': '40 cm', '58cm': '58 cm'})},
     'supprimer': [{'Color': '2pcs', 'Height': '58cm'}, {'Format': 'Lot de 2', 'Taille': '58 cm'}],
     'prix': {"À l'unité|58 cm": '42.90', "À l'unité|40 cm": '29.90', 'Lot de 2|40 cm': '42.90'},
     'photos': [('74859215749451', 'Grande peluche requin bleu allongée, ventre blanc')]},
    "loup-17": {"id": GID + "16100436181323",
     'titre': 'Peluche loup gris 17 cm, petit museau tout doux',
     'handle': 'peluche-loup-gris',
     'seo_titre': 'Peluche loup gris 17 cm, toute douce | Calinuage',
     'seo_desc': 'Un petit loup gris au poil frisé et au regard tendre, assis sur ses grosses pattes. 17 cm de douceur '
                 'pour les histoires du soir. Livraison offerte.',
     'tags': ['peluche:loup', 'taille:petite'],
     'accroche': 'Le seul loup qui fait des câlins.',
     'benefices': ['Le seul loup qui le rassure le soir', 'Un regard tendre, rien de méchant', 'Son jumeau chez mamie, même gardien'],
     'pourquoi': {'titre': 'Le gentil loup des histoires du soir',
                  'cartes': [{'titre': 'Le gardien du sommeil',
                              'texte': "Assis au bord de l'oreiller, il veille toute la nuit. Avec lui, le loup des "
                                       "histoires n'a plus rien d'effrayant."},
                             {'titre': 'Doux comme un agneau',
                              'texte': 'Son poil frisé gris et blanc et ses grosses pattes rembourrées sont un bonheur à '
                                       'câliner.'},
                             {'titre': 'Un héros à inventer',
                              'texte': 'Le Petit Chaperon rouge, Pierre et le loup : il devient le héros des histoires '
                                       "qu'on invente ensemble."}]},
     'histoire': ['Oubliez le grand méchant loup. Celui-ci a le regard doux, le museau tout rond et de grosses pattes '
                  "qui ne demandent qu'à être serrées.",
                  "Son poil frisé gris et blanc est d'une grande douceur. Du haut de ses 17 cm, il se glisse dans les "
                  'bras, dans le lit ou dans le sac, et devient vite le héros des histoires du soir.'],
     'details': ['Taille : 17 cm, assis', 'Toucher : poil frisé gris et blanc', 'Pattes : grosses et moelleuses'],
     'dimensions': '17 cm, assis',
     'matiere': 'Poil frisé très doux',
     'options': {'Color': ('Modèle', {'17CM': 'Loup gris', '20CM': 'Coq'}), 'Height': ('Taille', {'17cm': '17 cm'})},
     'supprimer': [{'Color': '20CM'}, {'Modèle': 'Coq'}],
     'prix': {'*': '28.90'},
     'photos': [('74859216208203', "Peluche loup gris assis dans l'herbe"),
                ('74859216404811', 'Peluche loup gris au poil frisé, au soleil'),
                ('74859216240971', 'Peluche loup gris assis, vue de face')]},
    "dinosaure": {"id": GID + "16100436312395",
     'titre': 'Peluche dinosaure T-rex géant, de 40 à 100 cm',
     'handle': 'peluche-dinosaure-t-rex',
     'seo_titre': 'Peluche dinosaure T-rex géant, 40 à 100 cm | Calinuage',
     'seo_desc': 'Un T-rex vert ou gris au grand sourire, de 40 à 100 cm. Le dinosaure géant qui fait rêver tous les '
                 'fans de dinos, version câlin. Livraison offerte.',
     'tags': ['peluche:dinosaure'],
     'accroche': 'Un T-rex terrible, mais de tendresse.',
     'benefices': ["Un sourire plein de dents, rigolo",
                   'De 40 à 100 cm, du copain au géant',
                   'Vert ou gris, pour tous les fans de dinosaures'],
     'pourquoi': {'titre': 'Le roi des dinosaures, version câlin',
                  'cartes': [{'titre': 'Le rêve des fans de dinos',
                              'texte': "Pour l'enfant qui connaît tous les dinosaures par cœur, recevoir son propre "
                                       "T-rex, c'est le cadeau de l'année."},
                             {'titre': 'Une taille qui impressionne',
                              'texte': 'En 70 ou 100 cm, il devient le gardien de la chambre. En 40 ou 55 cm, il se '
                                       'glisse dans le lit pour la nuit.'},
                             {'titre': 'Doux malgré les dents',
                              'texte': 'Ses dents sont en tissu et son ventre est tout moelleux. Il impressionne les '
                                       'copains, mais il ne fait peur à personne.'}]},
     'histoire': ["De grosses pattes, une longue queue et un sourire plein de dents : ce T-rex-là ne chasse qu'une "
                  'chose, les câlins.',
                  "Choisissez sa taille : 40 cm pour dormir avec lui, jusqu'à 100 cm pour un géant qui en impose dans la "
                  'chambre. Vert comme dans les livres, ou gris comme un vrai seigneur du Crétacé.'],
     'details': ['Tailles : 40, 55, 70 ou 100 cm', 'Toucher : peluche douce, ventre moelleux', 'Coloris : vert ou gris'],
     'dimensions': '40, 55, 70 ou 100 cm',
     'matiere': 'Peluche douce',
     'options': {'Color': ('Coloris', {'black': 'Gris', 'green': 'Vert'}),
                 'Height': ('Taille', {'40cm': '40 cm', '55cm': '55 cm', '70cm': '70 cm', '100cm': '100 cm'})},
     'prix': {'40 cm': '38.90', '55 cm': '64.90', '70 cm': '96.90', '100 cm': '209.90'},
     'photos': [('74859217256779', 'Peluches dinosaure T-rex vert et gris côte à côte'),
                ('74859217453387', 'Peluche dinosaure T-rex vert au grand sourire'),
                ('74859217486155', 'Peluche dinosaure T-rex gris au grand sourire'),
                ('74859217289547', 'Peluches T-rex gris et vert, vue de face')]},
    "allongee-35": {"id": GID + "16100436377931",
     'titre': 'Peluche allongée 35 cm, lion, lapin, cochon, éléphant ou vache',
     'handle': 'peluche-allongee-35-cm',
     'seo_titre': 'Grande peluche allongée 35 cm, 5 animaux | Calinuage',
     'seo_desc': 'Lion, lapin, cochon, éléphant ou vache : cinq peluches allongées de 35 cm, au poil soyeux, prêtes pour '
                 "la sieste. Le câlin qui s'étire. Livraison offerte.",
     'tags': ['peluche:lion', 'peluche:lapin', 'peluche:cochon', 'peluche:elephant', 'peluche:vache'],
     'accroche': 'Allongée de tout son long, elle attend le câlin du soir.',
     'benefices': ["Un poil soyeux, doux à caresser",
                   '35 cm allongée, pour se blottir',
                   'Cinq animaux tendres, à choisir selon son cœur'],
     'pourquoi': {'titre': 'La peluche qui fait la sieste avec vous',
                  'cartes': [{'titre': 'Toute molle, toute douce',
                              'texte': "Ses pattes s'étirent, son corps se laisse aller dans les bras. Elle épouse "
                                       'chaque câlin, comme un petit animal endormi.'},
                             {'titre': 'Pour la sieste et la nuit',
                              'texte': 'Posée sur la couette, elle invite au repos. On se blottit contre elle, et les '
                                       'yeux se ferment tout seuls.'},
                             {'titre': 'Cinq amis à choisir',
                              'texte': "Le lion à la belle crinière, le lapin crème, le cochon rose, l'éléphant tout "
                                       'doux ou la vache tachetée. Chacun a sa petite bouille.'}]},
     'histoire': ["Elle s'étire de tout son long sur le lit, les pattes en avant, comme un animal qui fait la sieste au "
                  'soleil. Cette peluche allongée est une invitation au câlin.',
                  'Son poil soyeux et son corps tout mou se lovent dans les bras. Avec ses 35 cm, elle accompagne la '
                  "sieste, l'histoire du soir et les longues nuits."],
     'details': ['Taille : 35 cm, allongée',
                 'Toucher : poil soyeux, corps tout mou',
                 '5 animaux : lion, lapin, cochon, éléphant, vache'],
     'dimensions': '35 cm, allongée',
     'matiere': 'Poil soyeux',
     'options': {'Color': ('Animal',
                           {'lion': 'Lion', 'rabbit': 'Lapin', 'pig': 'Cochon', 'elephant': 'Éléphant', 'cow': 'Vache'}),
                 'Height': ('Taille', {'35cm': '35 cm'})},
     'prix': {'*': '34.90'},
     'photos': [('74859217879371', 'Cinq peluches allongées réunies : lion, éléphant, lapin, cochon et vache'),
                ('74859218010443', 'Peluche lion allongée à la belle crinière'),
                ('74859218043211', 'Peluche lapin crème allongée aux oreilles tombantes'),
                ('74859218075979', 'Peluche cochon rose allongée'),
                ('74859218108747', 'Peluche éléphant gris allongée'),
                ('74859218141515', 'Peluche vache tachetée allongée'),
                ('74859217846603', 'Peluches éléphant et lapin allongées sur un lit'),
                ('74859217977675', 'Peluches vache et lapin allongées côte à côte')]},
}


def _description(f):
    corps = "".join(f"<p>{p}</p>" for p in f["histoire"])
    return sj.description_fiche(f.get("handle"), corps + "<ul>" + "".join(f"<li>{d}</li>" for d in f["details"]) + "</ul>")


def _mf(cle, valeur, type_="single_line_text_field"):
    return {"namespace": "cal", "key": cle, "type": type_, "value": valeur}


def metachamps(f):
    return [_mf("format", f.get("format", "peluche")), _mf("accroche", f["accroche"]),
            _mf("benefices", json.dumps(f["benefices"], ensure_ascii=False), "list.single_line_text_field"),
            _mf("pourquoi", json.dumps(f["pourquoi"], ensure_ascii=False), "json"),
            *[_mf(k, f[k]) for k in ("dimensions", "matiere") if f[k]]]  # vide = refuse par Shopify


def prix_variante(f, options):
    """options : {nom d'option final: valeur finale}, dans l'ordre des options.
    Cherche la combinaison 'v1|v2', puis chaque valeur seule, puis '*'."""
    valeurs = list(options.values())
    for cle in ["|".join(valeurs), *valeurs, "*"]:
        if cle in f["prix"]:
            return f["prix"][cle]
    raise KeyError(f"aucun prix pour {options}")


def _ok(rep, quoi):
    if rep.get("errors"):
        raise RuntimeError(f"{quoi} : {rep['errors']}")
    corps = next(iter(rep["data"].values()))
    erreurs = corps.get("userErrors") or corps.get("mediaUserErrors") or []
    if erreurs:
        raise RuntimeError(f"{quoi} : {erreurs}")
    return corps


LIRE = """query($id: ID!) { product(id: $id) { id handle status
  options { id name optionValues { id name } }
  media(first: 50) { nodes { id ... on MediaImage { image { url } } } }
  variants(first: 100) { nodes { id selectedOptions { name value } } } } }"""


def poser_fiche(env, cle, transport=None, fiches=None):
    f = (fiches or FICHES)[cle]
    p = graphql(env, LIRE, {"id": f["id"]}, transport=transport)["data"]["product"]
    if not p:
        raise RuntimeError(f"{cle} : produit {f['id']} introuvable")
    # Revue du 24/10 : la fiche date d'avant les carrousels maison et la mise en ligne ; la rejouer les effacerait.
    import photos_fournisseur as pf
    if p.get("status") == "ACTIVE" and f.get("statut", "ACTIVE") != "ACTIVE":
        raise SystemExit(f"{cle} : produit ACTIVE, la fiche le repasserait en {f['statut']}")
    gardees = {MEDIA + i for i, _ in f["photos"]}
    maison = [m["id"] for m in p["media"]["nodes"]
              if m["id"] not in gardees and not pf.est_fournisseur((m.get("image") or {}).get("url"))]
    if maison:
        raise SystemExit(f"{cle} : {len(maison)} photo(s) de carrousel seraient supprimees ; copy : outils/poser_copy.py")
    # Variantes a retirer (autre article, lot plus cher que deux unites) : motifs en noms d'origine ou finaux.
    a_retirer = [v["id"] for v in p["variants"]["nodes"]
                 if any(all({s["name"]: s["value"] for s in v["selectedOptions"]}.get(k) == val for k, val in motif.items())
                        for motif in f.get("supprimer", []))]
    if a_retirer:
        _ok(graphql(env, """mutation($pid: ID!, $ids: [ID!]!) { productVariantsBulkDelete(productId: $pid, variantsIds: $ids) {
          product { id } userErrors { field message } } }""", {"pid": f["id"], "ids": a_retirer}, transport=transport), f"{cle} variantes")
        p = graphql(env, LIRE, {"id": f["id"]}, transport=transport)["data"]["product"]
    # Options sans choix reel (« Ships From » = China Mainland) : retirees, pas traduites.
    retirees = set(f.get("options_retirees", []))
    if retirees:
        ids = [o["id"] for o in p["options"] if o["name"] in retirees]
        if ids:
            _ok(graphql(env, """mutation($pid: ID!, $ids: [ID!]!) { productOptionsDelete(productId: $pid, options: $ids, strategy: DEFAULT) {
              product { id } userErrors { field message } } }""", {"pid": f["id"], "ids": ids}, transport=transport), f"{cle} options retirees")
            p = graphql(env, LIRE, {"id": f["id"]}, transport=transport)["data"]["product"]
        p["options"] = [o for o in p["options"] if o["name"] not in retirees]
        for v in p["variants"]["nodes"]:
            v["selectedOptions"] = [so for so in v["selectedOptions"] if so["name"] not in retirees]
    maj = {"id": f["id"], "title": f["titre"], "handle": f["handle"], "redirectNewHandle": True,
           "descriptionHtml": _description(f), "productType": f.get("type", "Peluche"), "vendor": "Calinuage",
           "tags": f["tags"], "seo": sj.seo(f["handle"], f["seo_titre"], f["seo_desc"]), "metafields": metachamps(f)}
    if "statut" in f:
        maj["status"] = f["statut"]
    _ok(graphql(env, """mutation($p: ProductUpdateInput!) { productUpdate(product: $p) {
      product { id } userErrors { field message } } }""", {"p": maj}, transport=transport), f"{cle} productUpdate")

    # Options : renommage en place (memes variantes, le mapping DSERS reste valable).
    noms_finaux = {}
    for o in p["options"]:
        cible = f["options"].get(o["name"]) or next((v for v in f["options"].values() if v[0] == o["name"]), None)
        if not cible:
            raise RuntimeError(f"{cle} : option {o['name']} sans traduction")
        nom, valeurs = cible
        inverse = set(valeurs.values())
        manquantes = [v["name"] for v in o["optionValues"] if v["name"] not in valeurs and v["name"] not in inverse]
        if manquantes:
            raise RuntimeError(f"{cle} : valeurs {manquantes} de {o['name']} sans traduction")
        maj = [{"id": v["id"], "name": valeurs[v["name"]]} for v in o["optionValues"] if v["name"] in valeurs]
        _ok(graphql(env, """mutation($pid: ID!, $o: OptionUpdateInput!, $v: [OptionValueUpdateInput!]) {
          productOptionUpdate(productId: $pid, option: $o, optionValuesToUpdate: $v) { product { id } userErrors { field message } } }""",
                    {"pid": f["id"], "o": {"id": o["id"], "name": nom}, "v": maj}, transport=transport), f"{cle} option {nom}")
        noms_finaux[o["name"]] = (nom, valeurs)

    # Ordre des valeurs = ordre de la traduction (tailles croissantes, unite avant lot).
    ordre = []
    for o in p["options"]:
        nom, valeurs = noms_finaux[o["name"]]
        presentes = {valeurs.get(v["name"], v["name"]) for v in o["optionValues"]}
        ordre.append({"name": nom, "values": [{"name": v} for v in dict.fromkeys(valeurs.values()) if v in presentes]})
    _ok(graphql(env, """mutation($pid: ID!, $o: [OptionReorderInput!]!) { productOptionsReorder(productId: $pid, options: $o) {
      product { id } userErrors { field message } } }""", {"pid": f["id"], "o": ordre}, transport=transport), f"{cle} ordre options")

    def final(so):
        nom, valeurs = noms_finaux.get(so["name"]) or next(v for v in noms_finaux.values() if v[0] == so["name"])
        return nom, valeurs.get(so["value"], so["value"])

    variantes = [{"id": v["id"], "price": prix_variante(f, dict(final(s) for s in v["selectedOptions"]))}
                 for v in p["variants"]["nodes"]]
    _ok(graphql(env, """mutation($pid: ID!, $v: [ProductVariantsBulkInput!]!) {
      productVariantsBulkUpdate(productId: $pid, variants: $v) { product { id } userErrors { field message } } }""",
                {"pid": f["id"], "v": variantes}, transport=transport), f"{cle} prix")

    # Photos : alt, suppression des refusees, ordre.
    garder = [MEDIA + i for i, _ in f["photos"]]
    presentes = [m["id"] for m in p["media"]["nodes"]]
    absentes = [g for g in garder if g not in presentes]
    if absentes:
        raise RuntimeError(f"{cle} : photos absentes du produit {absentes}")
    _ok(graphql(env, """mutation($f: [FileUpdateInput!]!) { fileUpdate(files: $f) { files { id } userErrors { field message } } }""",
                {"f": [{"id": MEDIA + i, "alt": alt} for i, alt in f["photos"]]}, transport=transport), f"{cle} alt")
    retirer = [m for m in presentes if m not in garder]
    if retirer:
        _ok(graphql(env, """mutation($ids: [ID!]!) { fileDelete(fileIds: $ids) { deletedFileIds userErrors { field message } } }""",
                    {"ids": retirer}, transport=transport), f"{cle} suppression photos")
    _ok(graphql(env, """mutation($id: ID!, $m: [MoveInput!]!) { productReorderMedia(id: $id, moves: $m) {
      job { id } mediaUserErrors { field message } } }""",
                {"id": f["id"], "m": [{"id": g, "newPosition": str(i)} for i, g in enumerate(garder)]},
                transport=transport), f"{cle} ordre photos")
    print(f"fiche posee : {cle} -> {f['handle']} ({len(variantes)} variantes, {len(garder)} photos, {len(retirer)} retirees)")


# Familles scindees le 21/10 (une couleur = une fiche) : titre, copy et variantes vivent dans
# fiches_couleurs.py ; les rejouer ici remettrait les 14 animaux sur une seule fiche.
SCINDEES = {"kawaii-16", "chat-couche-25", "chat-noir-rond", "phoque-40", "highland-25", "vache-30", "dinosaure", "allongee-35"}


def poser(env, cles=None, transport=None):
    verifier_boutique(env, BOUTIQUE, transport=transport)
    for cle in cles or [c for c in FICHES if c not in SCINDEES]:
        if cle in SCINDEES:
            raise SystemExit(f"{cle} est scindee : passer par fiches_couleurs.py")
        poser_fiche(env, cle, transport=transport)


if __name__ == "__main__":
    poser(charger_env("~/.shopify-calinuage.env"), sys.argv[1:] or None)
