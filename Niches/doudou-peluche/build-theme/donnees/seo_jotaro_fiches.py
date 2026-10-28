"""Textes Jotaro des fiches (passe SEO du 28/10) : FICHES[handle] = {"blocs": [...], "desc": str[, "title": str]}.

Sans "title", le title actuel de la fiche est gardé. Format : puces de caractéristiques, H2 synonyme du H1,
paragraphe, H3, paragraphe ; 150 à 200 mots ; **strong** = mot-clé SEO, __b__ = caractéristique.
Toute affirmation vient des données de la fiche (titre, description d'origine, métachamps) : rien d'inventé.
Chaque déclinaison d'une famille a son angle propre (moment, destinataire, usage) contre le quasi-doublon.
"""


def _fiche(desc, puces, h2, p1, h3, p2):
    return {"desc": desc, "blocs": [("ul", puces), ("h2", h2), ("p", p1), ("h3", h3), ("p", p2)]}


FICHES = {}

# Doudous plats lapin en gaze de coton (11 imprimés) ---------------------------------------------

def _plat(imprime, motif, desc, h2, h3, p2):
    p1 = (f"Le **doudou plat** {imprime} réunit une petite tête de lapin aux oreilles souples et un carré de "
          f"**gaze de coton** {motif}. Léger et respirant, il pèse __38 g__ et mesure __30 x 30 cm__ : il se tient "
          "d'une main, se froisse entre les doigts et se glisse dans la poche du sac à langer. Ses quatre coins noués "
          "donnent quelque chose à attraper au moment de s'endormir. Le même modèle existe en dix autres imprimés, "
          "tous réunis dans [nos doudous plats](/collections/doudou-plat).")
    puces = ["Taille : __30 x 30 cm__", "Poids : __38 g__", "Matière : __gaze de coton__", f"Imprimé : {imprime}"]
    return _fiche(desc, puces, h2, p1, h3, p2)


FICHES.update({
    "doudou-plat-lapin-arc-en-ciel": _plat(
        "arc-en-ciel", "semé d'arcs-en-ciel aux tons doux",
        "Offrir un doudou plat lapin en gaze de coton semée d'arcs-en-ciel aux tons doux, 30 x 30 cm, aux quatre coins noués. Livraison offerte.",
        "Un doudou lapin semé d'arcs-en-ciel",
        "Pour qui choisir l'imprimé arc-en-ciel ?",
        "Ses arcs-en-ciel aux tons doux ne crient pas : ils vont aussi bien à une chambre pastel qu'à un faire-part "
        "coloré. C'est l'imprimé qu'on choisit quand on ne connaît pas encore les goûts des parents, ou pour saluer "
        "l'arrivée d'un bébé longtemps attendu. Glissé dans [un cadeau de naissance](/collections/cadeau-naissance), "
        "il raconte déjà une petite histoire, sans un mot."),
    "doudou-plat-lapin-arc-en-ciel-gris": _plat(
        "arc-en-ciel gris", "semé de petits arcs-en-ciel bruns sur fond grège",
        "Choisir un doudou plat lapin en gaze de coton, petits arcs-en-ciel bruns sur fond grège, 30 x 30 cm. Un imprimé sobre. Livraison offerte.",
        "Le doudou lapin aux arcs-en-ciel bruns",
        "Un imprimé neutre, pour une fille ou un garçon",
        "Fond grège, petits arcs-en-ciel bruns : la version la plus sobre de la série. Elle plaît aux parents qui "
        "fuient le rose et le bleu, et se marie avec le lin, le bois clair et les chambres aux tons naturels. "
        "Pratique quand on prépare un cadeau avant de connaître le sexe du bébé : cet imprimé convient à tout le "
        "monde, et il vieillit bien."),
    "doudou-plat-lapin-blanc-uni": _plat(
        "blanc uni", "tout blanc, sans motif",
        "Offrir un doudou plat lapin tout blanc en gaze de coton, sans motif, 30 x 30 cm, aux quatre coins noués. Un classique. Livraison offerte.",
        "Le doudou lapin tout blanc, sans motif",
        "Pourquoi choisir un doudou plat uni ?",
        "Pas d'imprimé, rien que la gaze blanche et la petite tête de lapin : c'est le doudou dans sa forme la plus "
        "pure. Il ressemble à celui que beaucoup de parents ont eux-mêmes serré enfant, et il ne se démode pas. Le "
        "blanc met en valeur le moelleux de la gaze ; il se photographie à merveille sur un faire-part de "
        "naissance, et il se reconnaît au premier coup d'œil."),
    "doudou-plat-lapin-bouquet": _plat(
        "bouquet", "couvert de bouquets de fleurs ocre et jaunes",
        "Offrir un doudou plat lapin en gaze de coton couverte de bouquets de fleurs ocre et jaunes, 30 x 30 cm. Livraison offerte.",
        "Un doudou lapin couvert de bouquets",
        "L'imprimé chaleureux de la série",
        "Ocre et jaune, ses bouquets réchauffent tout ce qu'ils touchent : la couverture du lit, les bras d'une "
        "mamie, la photo du premier sourire. C'est l'imprimé des bébés d'automne et des chambres aux couleurs "
        "chaudes. Il se marie bien avec le **doudou lapin** en peluche ou un lange uni pour composer un cadeau "
        "doux et lumineux, sans tomber dans le rose ou le bleu attendus."),
    "doudou-plat-lapin-fleurs-jaunes": _plat(
        "fleurs jaunes", "semé de petites fleurs jaunes",
        "Choisir un doudou plat lapin en gaze de coton semée de petites fleurs jaunes, 30 x 30 cm, aux quatre coins noués. Livraison offerte.",
        "Le doudou lapin aux petites fleurs jaunes",
        "Un imprimé de printemps",
        "Ses petites fleurs jaunes sentent les premiers beaux jours. C'est le cadeau tout trouvé pour une naissance "
        "au printemps, une première promenade au jardin ou une fête en plein air. Le jaune est une couleur qui "
        "attire l'œil : on retrouve le doudou plus vite au fond du lit, du sac ou du panier de la crèche, et ce "
        "n'est pas un détail les soirs de fatigue."),
    "doudou-plat-lapin-leopard": _plat(
        "léopard", "imprimé de taches léopard brun chocolat",
        "Oser un doudou plat lapin en gaze de coton imprimée de taches léopard brun chocolat, 30 x 30 cm. Le plus audacieux. Livraison offerte.",
        "Le doudou lapin à taches léopard",
        "Pour les parents qui aiment sortir du lot",
        "Des taches léopard brun chocolat sur une gaze toute douce : ce **doudou lapin** a du caractère. Il plaît aux "
        "parents qui aiment la mode et les intérieurs affirmés, et il change des imprimés sages qu'on reçoit en "
        "série à la naissance. Offert à une amie qui a du style, il ne finira pas au fond d'un placard : il sera "
        "le premier qu'elle sortira."),
    "doudou-plat-lapin-oursons": _plat(
        "oursons", "semé de petits oursons bruns",
        "Offrir un doudou plat lapin en gaze de coton semée de petits oursons bruns, 30 x 30 cm, aux quatre coins noués. Livraison offerte.",
        "Un doudou lapin semé de petits oursons",
        "Deux animaux dans un seul doudou",
        "Une tête de lapin, des oursons bruns partout sur la gaze : ce doudou réunit les deux animaux préférés des "
        "tout-petits. Les oursons racontent une histoire qu'on montre du doigt, qu'on compte, qu'on nomme. C'est un "
        "imprimé gai mais doux, qui se marie avec un [ours en peluche](/collections/ours-en-peluche) pour un "
        "cadeau tout en cohérence."),
    "doudou-plat-lapin-oursons-calins": _plat(
        "oursons câlins", "semé d'oursons qui se font un câlin",
        "Offrir un doudou plat lapin en gaze de coton semée d'oursons qui se font un câlin, 30 x 30 cm. Tout un symbole. Livraison offerte.",
        "Le doudou lapin aux oursons qui se câlinent",
        "Un imprimé qui dit ce qu'il fait",
        "Sur la gaze, des oursons se serrent l'un contre l'autre : exactement ce que fera votre enfant avec ce "
        "doudou. L'imprimé parle aux frères et sœurs, aux jumeaux, aux grands-parents qui offrent pour dire « on "
        "est là ». Avec ses oursons câlins, ce **doudou lapin** devient le cadeau qu'on choisit pour une "
        "naissance très entourée."),
    "doudou-plat-lapin-petites-fleurs": _plat(
        "petites fleurs", "semé de petits brins de fleurs des champs",
        "Offrir un doudou plat lapin en gaze de coton semée de fleurs des champs, 30 x 30 cm, aux quatre coins noués. Livraison offerte.",
        "Le doudou lapin aux fleurs des champs",
        "Un air de campagne au creux de la main",
        "De petits brins de fleurs des champs, éparpillés comme dans une prairie : l'imprimé le plus délicat de la "
        "série. Il va aux chambres d'inspiration bohème, aux parents qui aiment le linge ancien et les tissus "
        "fleuris. Discret de loin, charmant de près, il se laisse découvrir à mesure que l'enfant grandit et "
        "commence à montrer chaque fleur du doigt."),
    "doudou-plat-lapin-pissenlits": _plat(
        "pissenlits", "semé d'aigrettes de pissenlit",
        "Choisir un doudou plat lapin en gaze de coton semée d'aigrettes de pissenlit, 30 x 30 cm, aux coins noués. Livraison offerte.",
        "Un doudou lapin semé d'aigrettes de pissenlit",
        "Le doudou des vœux qu'on fait tout bas",
        "Qui n'a jamais soufflé sur un pissenlit en faisant un vœu ? Ses aigrettes légères, semées sur la gaze, "
        "portent ce geste-là. C'est un imprimé poétique pour accueillir un bébé, ou pour l'accompagner dans ses "
        "premières nuits. Son trait fin et clair laisse toute la place à la douceur de la **gaze de coton**, "
        "sans surcharger le doudou."),
    "doudou-plat-lapin-tetes-d-ours": _plat(
        "têtes d'ours", "semé de petites têtes d'ours brunes",
        "Offrir un doudou plat lapin en gaze de coton semée de petites têtes d'ours brunes, 30 x 30 cm. Celui du trio naissance. Livraison offerte.",
        "Le doudou lapin aux petites têtes d'ours",
        "L'imprimé du trio naissance",
        "Ses petites têtes d'ours brunes sont celles du [trio naissance](/collections/coffret-naissance) : ce "
        "doudou plat y voisine avec une petite peluche et un lange assortis. Vendu seul, il garde ce même esprit "
        "tendre, facile à associer à tout ce que les parents ont déjà reçu. C'est le choix sûr quand on veut un "
        "imprimé animal sans risque."),
})

# Doudous oie personnalisés, prénom brodé (16 coloris) ---------------------------------------------

def _oie_perso(coloris, motif, desc, h2, h3, p2):
    p1 = (f"Ce **doudou personnalisé** en forme d'oie porte le prénom de votre enfant, brodé sur la gaze. Une tête "
          f"toute ronde, un grand triangle de gaze {motif}, deux petites pattes : il se tient d'une main et se serre "
          "contre soi. Comme tout **doudou plat**, il reste léger et suit partout, du lit à la poussette. La même "
          "oie existe en quinze autres coloris, tous réunis dans "
          "[nos doudous personnalisés](/collections/doudou-personnalise).")
    puces = ["Prénom __brodé sur la gaze__", "Matière : __gaze__", f"Coloris : {coloris}",
             "Forme : tête d'oie ronde, deux petites pattes"]
    return _fiche(desc, puces, h2, p1, h3, p2)


FICHES.update({
    "doudou-oie-personnalise-blanc-dinosaures": _oie_perso(
        "blanc dinosaures", "blanche imprimée de petits dinosaures",
        "Offrir un doudou oie personnalisé, gaze blanche à petits dinosaures, prénom de l'enfant brodé. Un cadeau unique. Livraison offerte.",
        "Le doudou oie brodé au prénom, version dinosaures",
        "Pour les petits fans de dinosaures",
        "Les dinosaures fascinent les enfants bien avant qu'ils sachent les nommer. Sur fond blanc, ces petits "
        "dinosaures restent tendres, jamais effrayants. C'est le coloris qu'on choisit pour un aîné qui en raffole "
        "déjà et qui veut un doudou comme le sien pour le bébé, ou pour un enfant qui retrouvera plus tard ses "
        "animaux préférés dans les livres. Avec son prénom brodé, impossible de le confondre à la crèche."),
    "doudou-oie-personnalise-bleu": _oie_perso(
        "bleu", "bleue unie",
        "Offrir un doudou oie personnalisé en gaze bleue unie, prénom de l'enfant brodé. Sobre, doux, unique. Livraison offerte.",
        "Le doudou oie bleu, brodé à son prénom",
        "Le bleu uni, un classique qui ne lasse pas",
        "Une gaze bleue unie, sans motif : tout le regard va au prénom brodé. C'est le coloris des parents qui "
        "aiment les lignes simples et des cadeaux de naissance qui durent. Le bleu va avec presque tout, des "
        "chambres blanches aux tons bois, et le prénom ressort net sur la gaze. Un choix sûr quand on offre sans "
        "connaître la déco, et un doudou qu'on retrouve d'un coup d'œil."),
    "doudou-oie-personnalise-brique": _oie_perso(
        "brique", "brique unie",
        "Choisir un doudou oie personnalisé en gaze brique unie, prénom de l'enfant brodé. Chaleureux et original. Livraison offerte.",
        "Le doudou oie couleur brique, à son prénom",
        "Une couleur chaude, loin du rose et du bleu",
        "Brique, c'est la teinte de la terre cuite et des feuilles d'automne. Elle sort des codes rose et bleu et "
        "convient aussi bien à une fille qu'à un garçon. Les parents qui aiment les intérieurs chaleureux, les "
        "tons naturels et le linge lavé la reconnaissent tout de suite. Le prénom brodé sur cette gaze unie "
        "donne un cadeau personnel, qui ne ressemble à aucun autre."),
    "doudou-oie-personnalise-creme": _oie_perso(
        "crème", "crème unie, bec et pattes moutarde",
        "Offrir un doudou oie personnalisé en gaze crème, bec et pattes moutarde, prénom de l'enfant brodé. Livraison offerte.",
        "Le doudou oie crème brodé au prénom",
        "Le plus doux de la série",
        "Gaze crème, bec et pattes moutarde : c'est l'oie dans ses couleurs les plus naturelles. Le crème est "
        "lumineux sans être blanc pur, et il met en valeur la broderie du prénom avec beaucoup de douceur. C'est "
        "le coloris qu'on offre pour une naissance quand on veut faire simple et juste, et celui qui s'accorde "
        "le mieux avec un [plaid bébé](/collections/plaid-bebe) crème ou beige."),
    "doudou-oie-personnalise-fleuri": _oie_perso(
        "fleuri", "crème à petites fleurs brunes",
        "Offrir un doudou oie personnalisé en gaze crème à petites fleurs brunes, prénom de l'enfant brodé. Livraison offerte.",
        "Le doudou oie fleuri, brodé à son prénom",
        "Un fleuri discret, presque rétro",
        "Des petites fleurs brunes sur une gaze crème : l'imprimé rappelle les tissus d'autrefois, ceux des "
        "robes et des rideaux de grand-mère. Il apporte du charme sans en faire trop. Sur ce fond fleuri, le "
        "prénom brodé devient le détail qu'on remarque en second, comme une surprise. Un beau choix pour une "
        "naissance au printemps ou pour les amateurs de style champêtre."),
    "doudou-oie-personnalise-gris": _oie_perso(
        "gris", "grise unie",
        "Choisir un doudou oie personnalisé en gaze grise unie, prénom de l'enfant brodé. Neutre et élégant. Livraison offerte.",
        "Le doudou oie gris, à son prénom",
        "Le gris, neutre et élégant",
        "Le gris uni convient à tous les enfants et à toutes les chambres. Il fait ressortir la broderie du "
        "prénom sans rien lui voler. C'est le coloris des listes de naissance épurées, des parents qui aiment le "
        "minimalisme et des cadeaux offerts avant de connaître le sexe du bébé. Il se marie sans effort avec "
        "une [couverture doudou](/collections/couverture-doudou) ou un lange."),
    "doudou-oie-personnalise-gris-lapins": _oie_perso(
        "gris lapins", "grise imprimée de petits lapins",
        "Offrir un doudou oie personnalisé en gaze grise à petits lapins, prénom de l'enfant brodé. Tendre et malicieux. Livraison offerte.",
        "Le doudou oie aux petits lapins, brodé au prénom",
        "Une oie qui a des lapins pour amis",
        "Sur sa gaze grise, de petits lapins gambadent : un clin d'œil pour les familles qui ont déjà adopté le "
        "lapin comme animal fétiche. L'enfant y retrouve un animal qu'il connaît, qu'il montre du doigt et qu'il "
        "apprend à nommer. Ce coloris s'accorde avec nos [doudous lapin](/collections/doudou-lapin), si l'on "
        "veut prévoir un second doudou assorti pour la maison."),
    "doudou-oie-personnalise-gris-oursons": _oie_perso(
        "gris oursons", "grise imprimée de têtes d'ours colorées",
        "Offrir un doudou oie personnalisé en gaze grise à têtes d'ours colorées, prénom de l'enfant brodé. Livraison offerte.",
        "Le doudou oie aux oursons colorés, à son prénom",
        "Des oursons pour égayer le gris",
        "Des têtes d'ours colorées réveillent cette gaze grise : c'est le plus gai des imprimés neutres. Il plaît "
        "aux parents qui veulent de la couleur sans tomber dans le criard. Les oursons sont ronds et souriants, "
        "faciles à repérer pour un tout-petit. Avec le prénom brodé, c'est un cadeau de naissance personnel qui "
        "garde une vraie joie de vivre."),
    "doudou-oie-personnalise-kaki": _oie_perso(
        "kaki", "kaki unie",
        "Choisir un doudou oie personnalisé en gaze kaki unie, prénom de l'enfant brodé. Nature et moderne. Livraison offerte.",
        "Le doudou oie kaki brodé au prénom",
        "Le kaki, une teinte nature et moderne",
        "Le kaki uni évoque les sous-bois et les feuillages. Il est devenu l'une des couleurs préférées des "
        "chambres d'enfant modernes, avec le bois, le lin et le beige. Sur cette gaze, la broderie du prénom "
        "ressort avec élégance. Un coloris qui convient aux filles comme aux garçons, et qu'on garde avec "
        "plaisir quand l'enfant grandit."),
    "doudou-oie-personnalise-kaki-etoiles": _oie_perso(
        "kaki étoiles", "crème semée de petites étoiles kaki",
        "Offrir un doudou oie personnalisé en gaze crème à petites étoiles kaki, prénom de l'enfant brodé. Livraison offerte.",
        "Le doudou oie étoilé, brodé à son prénom",
        "Un doudou pour les nuits étoilées",
        "De petites étoiles kaki sur une gaze crème : un imprimé doux, tout désigné pour le doudou du soir. Les "
        "étoiles accompagnent les rituels du coucher, les berceuses et les histoires qu'on raconte à voix basse. "
        "Avec le prénom brodé, c'est un cadeau qui dit « bonne nuit » à sa façon, pour une naissance ou un "
        "premier anniversaire."),
    "doudou-oie-personnalise-moutarde-imprime": _oie_perso(
        "moutarde imprimé", "moutarde imprimée de feuillages",
        "Oser un doudou oie personnalisé en gaze moutarde à feuillages, prénom de l'enfant brodé. Le plus solaire. Livraison offerte.",
        "Le doudou oie moutarde à feuillages, à son prénom",
        "Une touche de soleil dans la chambre",
        "Moutarde et feuillages : c'est le coloris le plus solaire de la série. Il réchauffe une chambre aux tons "
        "neutres et fait sourire au premier regard. Les feuillages donnent du relief à la gaze sans la "
        "surcharger, et le prénom brodé s'y fond avec élégance. Un choix original pour les parents qui aiment "
        "la couleur et les cadeaux qui ont du caractère."),
    "doudou-oie-personnalise-rose": _oie_perso(
        "rose", "rose poudré unie",
        "Offrir un doudou oie personnalisé en gaze rose poudré unie, prénom de l'enfant brodé. Tout en douceur. Livraison offerte.",
        "Le doudou oie rose poudré, brodé au prénom",
        "Le rose poudré, tendre sans être sucré",
        "Un rose poudré, pas un rose bonbon : la nuance est douce et chic à la fois. Sur cette gaze unie, le "
        "prénom brodé devient le vrai motif du doudou. C'est un cadeau de naissance qui plaît aux parents comme "
        "aux grands-parents, et qui s'accorde avec un [plaid bébé](/collections/plaid-bebe) rose pour un "
        "ensemble tout en harmonie."),
    "doudou-oie-personnalise-rose-a-noeuds": _oie_perso(
        "rose à nœuds", "rose semée de petits nœuds",
        "Offrir un doudou oie personnalisé en gaze rose à petits nœuds, prénom de l'enfant brodé. Le plus coquet. Livraison offerte.",
        "Le doudou oie rose à petits nœuds, à son prénom",
        "Le coloris le plus coquet",
        "De petits nœuds semés sur une gaze rose : un imprimé coquet, tendance, qui rappelle les rubans des "
        "cadeaux. Il plaît aux parents qui aiment les détails et les tenues assorties. Avec le prénom brodé, ce "
        "doudou se photographie à merveille pour le faire-part ou les premières photos, et il devient vite "
        "l'objet qu'on cherche dans toute la maison."),
    "doudou-oie-personnalise-vert-cerises": _oie_perso(
        "vert cerises", "vert d'eau semée de petites cerises",
        "Offrir un doudou oie personnalisé en gaze vert d'eau à petites cerises, prénom de l'enfant brodé. Livraison offerte.",
        "Le doudou oie aux cerises, brodé au prénom",
        "Un imprimé gourmand et frais",
        "Des petites cerises sur un fond vert d'eau : l'imprimé a un parfum d'été et de vergers. Il est frais, "
        "gai, et sort des motifs qu'on voit partout. C'est le doudou idéal pour une naissance en été ou pour une "
        "famille qui aime les imprimés vintage. Le prénom brodé y prend place comme une étiquette faite main."),
    "doudou-oie-personnalise-vert-sapin": _oie_perso(
        "vert sapin", "vert sapin unie",
        "Choisir un doudou oie personnalisé en gaze vert sapin unie, prénom de l'enfant brodé. Profond et chic. Livraison offerte.",
        "Le doudou oie vert sapin, à son prénom",
        "Un vert profond pour un cadeau d'hiver",
        "Le vert sapin a la profondeur des forêts en hiver. Il fait un très beau cadeau pour une naissance en "
        "décembre ou en plein hiver, et il change des couleurs pastel. La broderie du prénom ressort avec netteté "
        "sur cette gaze unie. Un coloris élégant, qui convient à tous et qui garde son charme bien après les "
        "fêtes."),
    "doudou-oie-personnalise-vichy-vert": _oie_perso(
        "vichy vert", "en vichy vert et blanc",
        "Offrir un doudou oie personnalisé en gaze vichy vert et blanc, prénom de l'enfant brodé. Champêtre et frais. Livraison offerte.",
        "Le doudou oie en vichy vert, brodé au prénom",
        "Le vichy, un motif de toujours",
        "Le vichy vert et blanc rappelle les nappes de pique-nique et les tabliers d'autrefois. C'est un motif "
        "intemporel, frais, qui ne se démode jamais. Sur cette gaze à carreaux, le prénom brodé apporte la "
        "touche personnelle qui fait la différence. Un cadeau de naissance au style champêtre, qu'on transmet "
        "volontiers aux suivants."),
})

# Couvertures doudou 76 x 76 cm (5 animaux) ----------------------------------------------------------

def _couverture(animal, desc, h2, h3, p2):
    p1 = (f"Une tête de {animal} en peluche, un grand carré tout doux : cette **couverture doudou** fait deux choses "
          "à la fois. Roulée, c'est un doudou qu'on serre fort ; dépliée, ses __76 x 76 cm__ deviennent un petit "
          "plaid pour la poussette, le transat ou les câlins sur le canapé. Son polyester au toucher velours est "
          "très doux sous la joue. Retrouvez les autres animaux dans "
          "[nos couvertures doudou](/collections/couverture-doudou).")
    puces = ["Taille : __76 x 76 cm__ dépliée", "Matière : __polyester au toucher velours__", f"Animal : {animal}",
             "Usage : doudou roulé ou plaid déplié"]
    return _fiche(desc, puces, h2, p1, h3, p2)


FICHES.update({
    "couverture-doudou-agneau-blanc": _couverture(
        "agneau blanc",
        "Offrir une couverture doudou agneau blanc de 76 x 76 cm, au toucher velours : doudou roulé, plaid déplié. Livraison offerte.",
        "Le plaid doudou à tête d'agneau blanc",
        "L'agneau, symbole de douceur",
        "Tout blanc, l'agneau est l'animal de la douceur par excellence. Il va à toutes les chambres et à toutes "
        "les listes de naissance, sans jamais faire trop. C'est la couverture qu'on choisit quand on veut un "
        "**cadeau de naissance** lumineux et intemporel, qui se photographie bien sur le premier portrait de "
        "bébé et qui trouve sa place dans le lit comme dans la poussette."),
    "couverture-doudou-elephant-rose": _couverture(
        "éléphant rose",
        "Offrir une couverture doudou éléphant rose de 76 x 76 cm, au toucher velours : doudou roulé, plaid déplié. Livraison offerte.",
        "Le plaid doudou à tête d'éléphant rose",
        "Un éléphant tout en tendresse",
        "Avec sa trompe et ses grandes oreilles, l'éléphant rose est l'un des animaux préférés des tout-petits. "
        "Sa teinte douce égaye la chambre sans l'envahir. Cette couverture fait un **cadeau de naissance** plein "
        "de tendresse, qu'on peut associer à un doudou plat ou à un lange pour composer un ensemble assorti, "
        "facile à offrir et à utiliser chaque jour."),
    "couverture-doudou-elephant-taupe": _couverture(
        "éléphant taupe",
        "Choisir une couverture doudou éléphant taupe de 76 x 76 cm, au toucher velours. Neutre et douce, pour tous. Livraison offerte.",
        "Le plaid doudou à tête d'éléphant taupe",
        "Le taupe, une couleur pour tous les bébés",
        "Le taupe est une couleur neutre, chaude et élégante : elle convient aux filles comme aux garçons, et "
        "s'accorde avec le bois, le lin et les tons naturels. C'est le **cadeau de naissance** qu'on offre avant de connaître "
        "le sexe du bébé, ou pour une chambre déjà décorée dans des teintes sobres. L'éléphant y gagne un air "
        "calme et rassurant."),
    "couverture-doudou-lapin-gris": _couverture(
        "lapin gris",
        "Offrir une couverture doudou lapin gris de 76 x 76 cm, au toucher velours : doudou roulé, plaid déplié. Livraison offerte.",
        "Le plaid doudou à tête de lapin gris",
        "Le lapin, l'animal doudou par excellence",
        "Le lapin est le compagnon le plus classique des premières années, et ses longues oreilles se prêtent à "
        "tous les câlins. En gris, il reste sobre et passe partout. Cette **couverture lapin** se marie avec un "
        "[doudou lapin](/collections/doudou-lapin) assorti, pour que l'enfant retrouve le même ami à la maison "
        "et en promenade."),
    "couverture-doudou-ours-bleu": _couverture(
        "ours bleu",
        "Offrir une couverture doudou ours bleu de 76 x 76 cm, au toucher velours : doudou roulé, plaid déplié. Livraison offerte.",
        "Le plaid doudou à tête d'ours bleu",
        "Un ourson pour les grandes siestes",
        "L'ours est l'ami des siestes et des histoires du soir. En bleu, cette couverture apporte une touche "
        "fraîche à la chambre et fait un très beau **cadeau de naissance** pour un petit garçon, ou pour toute "
        "famille qui aime cette couleur. Déplié dans la poussette, le grand carré protège les jambes ; roulé, "
        "l'ours se serre contre soi."),
})

# Plaids bébé tricotés 100 % coton (5 coloris) ---------------------------------------------------------

def _plaid(coloris, desc, h2, h3, p2):
    p1 = (f"Ce **plaid bébé** {coloris} est tricoté en **100 % coton**, avec de petits jours ajourés et un bord "
          "picot tout autour. Ses __90 x 70 cm__ se posent sur les jambes dans la poussette, se plient dans le sac "
          "à langer et habillent le transat ou le canapé. La maille ajourée lui donne de la légèreté et un vrai "
          "charme fait main. Les autres coloris sont réunis dans [nos plaids bébé](/collections/plaid-bebe).")
    puces = ["Taille : __90 x 70 cm__", "Matière : __100 % coton__", "Maille ajourée, bord picot", f"Coloris : {coloris}"]
    return _fiche(desc, puces, h2, p1, h3, p2)


FICHES.update({
    "plaid-bebe-tricote-beige": _plaid(
        "beige",
        "Offrir un plaid bébé tricoté beige en 100 % coton, 90 x 70 cm, maille ajourée et bord picot. Livraison offerte.",
        "La couverture bébé tricotée en beige",
        "Le beige, la base de toutes les chambres",
        "Le beige va avec tout : bois clair, blanc, lin, rotin. C'est le coloris le plus facile à offrir, parce "
        "qu'il s'accorde forcément avec ce que les parents ont déjà choisi. Il met en valeur la maille ajourée "
        "et le bord picot, et il reste beau des années, plié au pied du lit ou posé sur un fauteuil."),
    "plaid-bebe-tricote-bleu": _plaid(
        "bleu",
        "Offrir un plaid bébé tricoté bleu en 100 % coton, 90 x 70 cm, maille ajourée et bord picot. Livraison offerte.",
        "La couverture bébé tricotée en bleu",
        "Un bleu doux pour un cadeau de naissance",
        "Un bleu tendre, ni trop vif ni trop pâle : la couleur des cadeaux de naissance pour un garçon, mais "
        "aussi celle des chambres apaisantes. Associé à un doudou ou à une couverture doudou bleue, il compose "
        "un ensemble cohérent, prêt à offrir. Le coton tricoté reste agréable au toucher, jour après jour."),
    "plaid-bebe-tricote-creme": _plaid(
        "crème",
        "Choisir un plaid bébé tricoté crème en 100 % coton, 90 x 70 cm, maille ajourée et bord picot. Livraison offerte.",
        "La couverture bébé tricotée en crème",
        "Le crème, lumineux et intemporel",
        "Plus doux que le blanc, plus lumineux que le beige, le crème est la couleur des layettes d'autrefois. "
        "Ce plaid a l'air d'avoir été tricoté par une grand-mère, et c'est tout son charme. Il fait un cadeau de "
        "naissance qu'on garde, qu'on transmet et qu'on ressort pour le bébé suivant."),
    "plaid-bebe-tricote-rose": _plaid(
        "rose",
        "Offrir un plaid bébé tricoté rose en 100 % coton, 90 x 70 cm, maille ajourée et bord picot. Livraison offerte.",
        "La couverture bébé tricotée en rose",
        "Un rose tendre, sans excès",
        "Un rose doux, qui reste élégant : ce plaid apporte de la tendresse à la chambre sans la rendre "
        "sucrée. Il se marie avec un doudou rose poudré ou une couverture doudou éléphant rose pour un cadeau "
        "tout en harmonie. Sur le canapé ou dans la poussette, il se remarque, et on le complimente."),
    "plaid-bebe-tricote-vert-sauge": _plaid(
        "vert sauge",
        "Choisir un plaid bébé tricoté vert sauge en 100 % coton, 90 x 70 cm, maille ajourée et bord picot. Livraison offerte.",
        "La couverture bébé tricotée en vert sauge",
        "Le vert sauge, la couleur des chambres d'aujourd'hui",
        "Le vert sauge est devenu la teinte phare des chambres d'enfant : apaisant, naturel, il convient aux "
        "filles comme aux garçons. Ce plaid s'accorde avec le bois, le blanc et les plantes. Un cadeau de "
        "naissance moderne, pour les parents qui ont déjà une idée précise de leur décoration."),
})

FICHES.update({
    "lange-bebe-mousseline-oursons": _fiche(
        "Offrir un lange bébé en mousseline imprimée d'oursons, 80 x 65 cm, bord à franges. Léger et doux, utile chaque jour. Livraison offerte.",
        ["Taille : __80 x 65 cm__", "Matière : __mousseline coton et polyester__", "Imprimé oursons, bord à franges"],
        "Le lange en mousseline imprimé d'oursons",
        "Ce **lange bébé** est l'accessoire qu'on attrape tous les jours. Grand carré de **mousseline** coton et "
        "polyester imprimé d'oursons, il est léger, doux et bordé de franges. Ses __80 x 65 cm__ couvrent l'épaule "
        "au moment du rot, servent de petite couverture les jours chauds ou de tapis d'appoint pour un change en "
        "balade. On en a toujours un dans le sac. Découvrez aussi [notre univers bébé](/collections/bebe) : "
        "plaids, couvertures doudou et langes.",
        "À quoi sert un lange au quotidien ?",
        "Le lange, c'est le couteau suisse des jeunes parents : protège-épaule, petite couverture, pare-soleil "
        "sur la poussette, carré propre pour poser bébé. Son imprimé oursons le rend aussi joli qu'utile, et il "
        "complète un doudou ou une peluche pour un cadeau de naissance pratique, qu'on est sûr de voir servir."),
    "trio-naissance-peluche-doudou-plat-lange": _fiche(
        "Offrir le trio naissance : peluche kawaii 16 cm au choix, doudou plat lapin en gaze et lange en mousseline assortis. Livraison offerte.",
        ["Peluche kawaii : __16 cm__, animal au choix", "Doudou plat lapin : __30 x 30 cm__, gaze de coton",
         "Lange : __80 x 65 cm__, mousseline", "Livraison : trois colis séparés, sans boîte cadeau"],
        "Un cadeau de naissance en trois pièces assorties",
        "Ce **trio naissance** réunit trois premiers compagnons : une petite peluche kawaii de 16 cm dont vous "
        "choisissez l'animal, un **doudou plat** lapin en gaze de coton et un **lange** en mousseline, tous deux "
        "imprimés d'ours. Chaque pièce est la même que sur sa propre fiche. Elles sont expédiées séparément, en "
        "trois colis, sans boîte cadeau. Les autres idées sont dans [nos cadeaux de naissance](/collections/cadeau-naissance).",
        "Pourquoi offrir un trio plutôt qu'un seul cadeau ?",
        "Parce que chaque pièce sert à un moment différent : la peluche pour jouer et se rassurer, le doudou plat "
        "pour s'endormir, le lange pour tous les petits soins de la journée. Assorties par leurs imprimés d'ours, "
        "elles forment un cadeau cohérent, qu'on offre pour une naissance ou une visite à la maternité."),
})

# Peluches kawaii 16 cm (14 animaux) ------------------------------------------------------------------

def _kawaii(animal, lien, ancre, desc, h2, h3, p2):
    p1 = (f"Cette **peluche {animal}** kawaii mesure __16 cm__ de haut : toute ronde, les yeux qui brillent, elle "
          "tient pile dans une petite main. Son poil long est d'une douceur folle et son rembourrage en fibre reste "
          "moelleux. Elle se glisse dans une poche, un cartable ou un sac de voyage, et elle suit partout. Elle a "
          f"treize copines dans la même série, à offrir seule ou à collectionner. Voir aussi [{ancre}]({lien}).")
    puces = ["Taille : __16 cm__ de haut", "Toucher : __poil long__, rembourrage moelleux en fibre",
             f"Animal : {animal}, treize autres dans la même série"]
    return _fiche(desc, puces, h2, p1, h3, p2)


FICHES.update({
    "peluche-chat-kawaii-16-cm": _kawaii(
        "chat", "/collections/peluche-chat", "toutes nos peluches chat",
        "Offrir une petite peluche chat kawaii de 16 cm, toute ronde, au poil long et doux. À collectionner. Livraison offerte.",
        "Un petit chat tout rond qui tient dans la main",
        "Pour les enfants qui rêvent d'un chat",
        "Beaucoup d'enfants réclament un chat bien avant que la maison soit prête à l'accueillir. Cette "
        "**petite peluche** leur en donne un tout de suite, qui ronronne en silence et ne griffe jamais. Elle fait "
        "une belle surprise pour un anniversaire, une récompense ou un retour d'école difficile."),
    "peluche-chien-kawaii-16-cm": _kawaii(
        "chien", "/collections/peluche-chien", "toutes nos peluches chien",
        "Offrir une petite peluche chien kawaii de 16 cm, toute ronde, au poil long et doux. À collectionner. Livraison offerte.",
        "Un petit chien tout rond, fidèle compagnon",
        "Le plus fidèle des amis de poche",
        "Le chien, c'est l'ami fidèle par excellence, et cette version de poche ne quitte jamais son maître. Elle "
        "accompagne la rentrée, les vacances chez les grands-parents, la première nuit hors de la maison. Une "
        "**petite peluche** qui rassure, à glisser dans la valise ou sous l'oreiller."),
    "peluche-cochon-kawaii-16-cm": _kawaii(
        "cochon", "/collections/peluche-cochon", "toutes nos peluches cochon",
        "Offrir une petite peluche cochon kawaii de 16 cm, toute ronde, au poil long et doux. À collectionner. Livraison offerte.",
        "Un petit cochon tout rond et rigolo",
        "Le plus rigolo de la série",
        "Avec sa bouille ronde, le cochon fait rire avant même qu'on le serre. C'est la **petite "
        "peluche** qu'on offre pour mettre de la bonne humeur, qu'on glisse dans un colis d'anniversaire ou qu'on "
        "rapporte d'un voyage. Les enfants qui aiment la ferme et les animaux qu'ils y ont vus l'adoptent tout de "
        "suite."),
    "peluche-elephant-kawaii-16-cm": _kawaii(
        "éléphant", "/collections/peluche-elephant", "toutes nos peluches éléphant",
        "Offrir une petite peluche éléphant kawaii de 16 cm, toute ronde, au poil long et doux. À collectionner. Livraison offerte.",
        "Un petit éléphant tout rond, trompe comprise",
        "Un géant en miniature",
        "L'éléphant est l'animal le plus grand de la savane, et le voici réduit à la taille d'une main. Ce "
        "contraste amuse les enfants, qui aiment avoir un « géant » rien qu'à eux. Une **petite peluche** pleine "
        "de tendresse, avec sa trompe et ses grandes oreilles, à offrir dès qu'on en a envie."),
    "peluche-lapin-kawaii-16-cm": _kawaii(
        "lapin", "/collections/peluche-lapin", "toutes nos peluches lapin",
        "Offrir une petite peluche lapin kawaii de 16 cm, toute ronde, au poil long et doux. À collectionner. Livraison offerte.",
        "Un petit lapin tout rond aux longues oreilles",
        "Le lapin, premier ami des tout-petits",
        "Le lapin est souvent le tout premier animal que l'enfant apprend à reconnaître. Avec ses longues "
        "oreilles et sa bouille ronde, cette **petite peluche** se prend par l'oreille et se transporte partout. "
        "Elle accompagne aussi très bien un [doudou lapin](/collections/doudou-lapin), pour un cadeau tout en "
        "cohérence."),
    "peluche-loutre-kawaii-16-cm": _kawaii(
        "loutre", "/collections/peluche-loutre", "toutes nos peluches loutre",
        "Offrir une petite peluche loutre kawaii de 16 cm, toute ronde, au poil long et doux. À collectionner. Livraison offerte.",
        "Une petite loutre toute ronde et câline",
        "Un animal qui sort de l'ordinaire",
        "On ne croise pas une loutre tous les jours, et c'est ce qui la rend si attachante. Joueuse dans la "
        "nature, câline en peluche, elle plaît aux enfants curieux et aux grands qui aiment les animaux "
        "originaux. Une **petite peluche** qui change des classiques, à offrir à ceux qui ont déjà tout."),
    "peluche-mouton-kawaii-16-cm": _kawaii(
        "mouton", "/collections/peluche-mouton", "toutes nos peluches mouton",
        "Offrir une petite peluche mouton kawaii de 16 cm, toute ronde, au poil long et doux. À collectionner. Livraison offerte.",
        "Un petit mouton tout rond, doux comme un nuage",
        "Le mouton qu'on compte pour s'endormir",
        "On compte les moutons pour trouver le sommeil : celui-ci, on n'a qu'à le serrer. Tout rond, doux comme "
        "un nuage, il s'invite naturellement dans le rituel du coucher. Une **petite peluche** apaisante, qui "
        "trouve sa place sur l'oreiller ou au creux du bras."),
    "peluche-ours-kawaii-16-cm": _kawaii(
        "ours", "/collections/ours-en-peluche", "tous nos ours en peluche",
        "Offrir une petite peluche ours kawaii de 16 cm, toute ronde, au poil long et doux. À collectionner. Livraison offerte.",
        "Un petit ourson tout rond qui tient dans la main",
        "Le nounours dans sa version de poche",
        "L'ours est le doudou de toujours, celui que les parents ont eux-mêmes serré enfant. En version kawaii, "
        "il devient tout petit et tout rond, facile à emporter. C'est la **petite peluche** qu'on choisit pour un "
        "premier cadeau, sûr de faire plaisir, et celle qu'on retrouve souvent dans le trio naissance."),
    "peluche-panda-kawaii-16-cm": _kawaii(
        "panda", "/collections/peluche-panda", "toutes nos peluches panda",
        "Offrir une petite peluche panda kawaii de 16 cm, toute ronde, au poil long et doux. À collectionner. Livraison offerte.",
        "Un petit panda tout rond, noir et blanc",
        "Le panda, star des animaux kawaii",
        "Noir et blanc, tout rond, le panda est l'icône du style kawaii, ce goût japonais pour les bouilles mignonnes. Il plaît aux tout-petits "
        "comme aux adolescents, qui l'accrochent à leur sac ou l'installent sur leur bureau. Une **petite "
        "peluche** qui traverse les âges, à offrir sans hésiter."),
    "peluche-panda-roux-kawaii-16-cm": _kawaii(
        "panda roux", "/collections/peluche-panda-roux", "toutes nos peluches panda roux",
        "Offrir une petite peluche panda roux kawaii de 16 cm, toute ronde, au poil long et doux. À collectionner. Livraison offerte.",
        "Un petit panda roux tout rond et tout doux",
        "Le panda roux, l'animal qui fait craquer",
        "Moins connu que son cousin noir et blanc, le panda roux fait craquer tous ceux qui le découvrent : "
        "pelage roux, masque blanc, air espiègle. Cette **petite peluche** séduit les enfants qui aiment les "
        "animaux rares et les fans d'animation. Un cadeau original, qu'on ne retrouve pas partout."),
    "peluche-pingouin-kawaii-16-cm": _kawaii(
        "pingouin", "/collections/peluche-pingouin", "toutes nos peluches pingouin",
        "Offrir une petite peluche pingouin kawaii de 16 cm, toute ronde, au poil long et doux. À collectionner. Livraison offerte.",
        "Un petit pingouin tout rond, prêt à se dandiner",
        "Un pingouin pour réchauffer l'hiver",
        "Le pingouin vit dans le froid, mais celui-ci réchauffe tous ceux qui le serrent. Sa silhouette toute "
        "ronde en fait l'un des préférés de la série. Une **petite peluche** parfaite pour un cadeau "
        "d'hiver, une fin d'année scolaire ou une simple envie de faire plaisir."),
    "peluche-poussin-kawaii-16-cm": _kawaii(
        "poussin", "/collections/peluche-poussin", "toutes nos peluches poussin",
        "Offrir une petite peluche poussin kawaii de 16 cm, toute ronde, au poil long et doux. À collectionner. Livraison offerte.",
        "Un petit poussin tout rond et tout gai",
        "Le poussin, symbole des débuts",
        "Le poussin, c'est la vie qui commence : il a toute sa place dans un cadeau de naissance ou pour fêter le "
        "printemps. Tout rond, il illumine une étagère et se repère vite dans un lit. Une **petite "
        "peluche** gaie, qui fait sourire dès qu'on ouvre le paquet."),
    "peluche-renard-kawaii-16-cm": _kawaii(
        "renard", "/collections/peluche-renard", "toutes nos peluches renard",
        "Offrir une petite peluche renard kawaii de 16 cm, toute ronde, au poil long et doux. À collectionner. Livraison offerte.",
        "Un petit renard tout rond au regard malin",
        "Le renard des contes, en version câline",
        "Le renard est le héros rusé de mille histoires, des fables aux albums du soir. En peluche kawaii, il "
        "perd sa malice et garde son charme roux. Les enfants qui aiment les animaux de la forêt l'adoptent tout "
        "de suite. Une **petite peluche** pour accompagner les lectures du coucher."),
    "peluche-tigre-kawaii-16-cm": _kawaii(
        "tigre", "/collections/peluche-tigre", "toutes nos peluches tigre",
        "Offrir une petite peluche tigre kawaii de 16 cm, toute ronde, au poil long et doux. À collectionner. Livraison offerte.",
        "Un petit tigre tout rond, rayé et câlin",
        "Un fauve qui ne fait peur à personne",
        "Des rayures de fauve, une bouille toute ronde : ce tigre a le courage d'un grand et la douceur d'un "
        "doudou. Il plaît aux enfants qui veulent se sentir forts, qui l'emportent à l'école ou chez le médecin "
        "pour se donner du courage. Une **petite peluche** qui rassure les plus vaillants."),
})

# Peluches allongées 35 cm (5 animaux) ----------------------------------------------------------------

def _allongee(animal, lien, ancre, desc, h2, h3, p2):
    p1 = (f"Cette **peluche {animal}** allongée s'étire de tout son long sur le lit, les pattes en avant, comme un "
          "animal qui fait la sieste au soleil. Son poil soyeux et son corps tout mou se lovent dans les bras. Avec "
          "ses __35 cm__, elle accompagne la sieste, l'histoire du soir et les longues nuits, et sert volontiers "
          f"d'oreiller. Elle se pose aussi sur le canapé, pour un câlin devant un dessin animé. "
          f"Retrouvez-la parmi [{ancre}]({lien}).")
    puces = ["Taille : __35 cm__, allongée", "Toucher : __poil soyeux__, corps tout mou", f"Animal : {animal}"]
    return _fiche(desc, puces, h2, p1, h3, p2)


FICHES.update({
    "peluche-cochon-allongee-35-cm": _allongee(
        "cochon", "/collections/peluche-cochon", "nos peluches cochon",
        "Offrir une peluche cochon allongée de 35 cm, toute molle, au poil soyeux. Idéale pour la sieste. Livraison offerte.",
        "Un cochon tout mou, étiré pour la sieste",
        "Pourquoi une peluche allongée plutôt qu'assise ?",
        "Une **peluche allongée** se cale sous la joue, contre le ventre ou entre les bras sans jamais gêner. "
        "Son corps mou épouse les mouvements de l'enfant pendant la nuit, là où une peluche assise roule et "
        "tombe du lit. Le cochon ajoute la bonne humeur : il fait rire au réveil autant qu'il "
        "apaise au coucher."),
    "peluche-elephant-allongee-35-cm": _allongee(
        "éléphant", "/collections/peluche-elephant", "nos peluches éléphant",
        "Offrir une peluche éléphant allongée de 35 cm, toute molle, au poil soyeux. Idéale pour la sieste. Livraison offerte.",
        "Un éléphant tout mou, étiré pour la sieste",
        "Un éléphant qui veille sur les nuits",
        "On dit que l'éléphant n'oublie jamais : celui-ci se souvient de chaque câlin. Allongé, il devient un "
        "compagnon de lit idéal, assez long pour être serré à deux bras, assez mou pour servir d'oreiller. Une "
        "**peluche allongée** apaisante pour les enfants qui ont du mal à trouver le sommeil."),
    "peluche-lapin-allongee-35-cm": _allongee(
        "lapin", "/collections/peluche-lapin", "nos peluches lapin",
        "Offrir une peluche lapin allongée de 35 cm, toute molle, au poil soyeux. Idéale pour la sieste. Livraison offerte.",
        "Un lapin tout mou, étiré pour la sieste",
        "Le lapin qui se serre de tout son long",
        "Ses longues oreilles et son corps étiré font de ce lapin un vrai compagnon de nuit. On le serre comme "
        "un petit traversin, on le traîne par une oreille au réveil. C'est la **peluche allongée** qu'on choisit "
        "quand l'enfant aime déjà les lapins et qu'il a passé l'âge du tout petit doudou."),
    "peluche-lion-allongee-35-cm": _allongee(
        "lion", "/collections/peluche-lion", "nos peluches lion",
        "Offrir une peluche lion allongée de 35 cm, toute molle, au poil soyeux. Idéale pour la sieste. Livraison offerte.",
        "Un lion tout mou, étiré pour la sieste",
        "Le roi de la savane fait la sieste",
        "Même le roi des animaux a besoin de dormir. Ce lion allongé garde la chambre et "
        "rassure dans le noir. Les enfants qui aiment se sentir protégés l'adoptent comme un gardien. Une "
        "**peluche allongée** au caractère bien trempé, mais au corps tout mou."),
    "peluche-vache-allongee-35-cm": _allongee(
        "vache", "/collections/peluche-vache", "nos peluches vache",
        "Offrir une peluche vache allongée de 35 cm, toute molle, au poil soyeux. Idéale pour la sieste. Livraison offerte.",
        "Une vache toute molle, étirée pour la sieste",
        "La vache, tranquille comme un dimanche",
        "La vache est l'animal du calme : elle rumine, elle prend son temps, elle se couche dans l'herbe. Cette "
        "**peluche allongée** apporte cette tranquillité au moment du coucher. Sa bouille douce "
        "plaît aux enfants qui aiment la ferme, et aux parents qui cherchent un compagnon de sieste apaisant."),
})

# Peluches dinosaure ------------------------------------------------------------------------------------

DINOS = "[toutes nos peluches dinosaure](/collections/peluche-dinosaure)"


def _dino_doux(nom, desc, h2, h3, p2):
    p1 = (f"Ce {nom} a un poil long et doux, de grands yeux noirs et une petite broderie sur le flanc. Avec ses "
          f"__30 cm__, cette **peluche dinosaure** accompagne les jeux, les histoires et les câlins du soir, sans "
          "jamais faire peur. Elle se tient bien en main, se range dans un sac et trouve sa place dans le lit. "
          f"Trois autres dinosaures l'attendent dans la même série : retrouvez {DINOS}.")
    puces = ["Taille : __30 cm__", "Toucher : __poil long et doux__, rembourrage en fibre", "Une broderie sur le flanc"]
    return _fiche(desc, puces, h2, p1, h3, p2)


def _dino_rond(nom, desc, h2, h3, p2):
    p1 = (f"Ce {nom} a troqué ses griffes contre un gros ventre moelleux et une bouille toute ronde. Cette "
          "**peluche dinosaure** se choisit en deux tailles : en __30 cm__, elle suit partout ; en __50 cm__, c'est "
          "un vrai coussin à câlins, qu'on serre devant un dessin animé ou qu'on cale dans le lit. Son rembourrage en "
          f"fibre reste doux et rebondi. Il a quatre copains dans la même série, à retrouver dans {DINOS}.")
    puces = ["Tailles : __30 ou 50 cm__", "Toucher : __peluche douce__, rembourrage en fibre", f"Dinosaure : {nom}"]
    return _fiche(desc, puces, h2, p1, h3, p2)


def _trex_geant(coloris, desc, h2, h3, p2):
    p1 = ("De grosses pattes, une longue queue et un sourire plein de dents : ce **T-rex en peluche** ne chasse "
          "qu'une chose, les câlins. Choisissez sa taille : __40 cm__ pour dormir avec lui, __55__ ou __70 cm__ pour "
          f"jouer, jusqu'à __100 cm__ pour un géant qui en impose dans la chambre. Son ventre moelleux, {coloris}, "
          f"invite à s'y blottir. Voir aussi {DINOS}.")
    puces = ["Tailles : __40, 55, 70 ou 100 cm__", "Toucher : __peluche douce__, ventre moelleux", f"Coloris : {coloris}"]
    return _fiche(desc, puces, h2, p1, h3, p2)


FICHES.update({
    "peluche-brachiosaure-turquoise-tout-doux": _dino_doux(
        "brachiosaure turquoise",
        "Offrir une peluche brachiosaure turquoise de 30 cm, au poil long et doux, brodée sur le flanc. Livraison offerte.",
        "Le brachiosaure turquoise au long cou",
        "Le brachiosaure, le géant au long cou",
        "Dans la réalité, le brachiosaure était l'un des plus grands dinosaures, avec un cou qui montait à la "
        "cime des arbres. Paisible mangeur de feuilles, il a tout pour devenir un **doudou dinosaure** rassurant. "
        "Sa couleur turquoise le rend gai et facile à retrouver, et son long cou se prend comme une poignée."),
    "peluche-stegosaure-vert-tout-doux": _dino_doux(
        "stégosaure vert",
        "Offrir une peluche stégosaure verte de 30 cm, au poil long et doux, brodée sur le flanc. Livraison offerte.",
        "Le stégosaure vert à crête toute douce",
        "Le stégosaure, reconnaissable entre tous",
        "Avec les plaques qui hérissaient son dos, le stégosaure est l'un des dinosaures que les enfants "
        "reconnaissent le plus vite. Ici, plus rien ne pique : tout est doux sous la main. Vert comme une forêt "
        "préhistorique, ce **doudou dinosaure** plaît aux petits passionnés qui collectionnent les espèces."),
    "peluche-t-rex-vert-tout-doux": _dino_doux(
        "T-rex vert",
        "Offrir une peluche T-rex verte de 30 cm, au poil long et doux, brodée sur le flanc. Le roi, en câlin. Livraison offerte.",
        "Le petit T-rex vert, tout doux",
        "Le roi des dinosaures, version câline",
        "Le tyrannosaure est le plus célèbre des dinosaures, celui qui fascine tous les enfants. Ce T-rex vert "
        "garde son allure de chef mais troque les crocs contre un poil long et doux. C'est le **doudou "
        "dinosaure** idéal pour ceux qui veulent un compagnon impressionnant, mais tendre au moment du coucher."),
    "peluche-triceratops-vert-tout-doux": _dino_doux(
        "tricératops vert",
        "Offrir une peluche tricératops verte de 30 cm, au poil long et doux, brodée sur le flanc. Livraison offerte.",
        "Le tricératops vert, cornes en douceur",
        "Le tricératops, le protecteur à trois cornes",
        "Trois cornes et une collerette : le tricératops savait se défendre. En peluche, il devient le protecteur "
        "des nuits, celui qui garde le lit contre les monstres imaginaires. Ce **doudou dinosaure** vert plaît "
        "aux enfants qui ont besoin de se sentir en sécurité pour s'endormir, et qui le veulent tout près d'eux."),
    "peluche-brontosaure-vert": _dino_rond(
        "brontosaure vert",
        "Offrir une peluche brontosaure verte toute ronde, en 30 ou 50 cm, au gros ventre moelleux. Livraison offerte.",
        "Le brontosaure vert tout rond",
        "Le brontosaure, le doux géant",
        "Herbivore et paisible, le brontosaure est le géant au grand cœur des livres de dinosaures. En version "
        "toute ronde, il devient un **dino câlin** qu'on serre sans retenue. Son vert tendre convient à tous les "
        "enfants, et sa grande taille de 50 cm en fait un vrai coussin pour lire ensemble."),
    "peluche-pterodactyle-violet": _dino_rond(
        "ptérodactyle violet",
        "Offrir une peluche ptérodactyle violette toute ronde, en 30 ou 50 cm, au gros ventre moelleux. Livraison offerte.",
        "Le ptérodactyle violet tout rond",
        "Le reptile volant de la bande",
        "Le ptérodactyle n'était pas tout à fait un dinosaure, mais un reptile volant de la même époque : de quoi "
        "épater les petits curieux. Avec sa couleur violette, il apporte de l'originalité à la "
        "série. Un **dino câlin** pour les enfants qui rêvent de voler."),
    "peluche-stegosaure-beige": _dino_rond(
        "stégosaure beige",
        "Offrir une peluche stégosaure beige toute ronde, en 30 ou 50 cm, au gros ventre moelleux. Livraison offerte.",
        "Le stégosaure beige tout rond",
        "Un dinosaure aux couleurs douces",
        "Le beige donne à ce stégosaure un air tranquille, qui se fond dans toutes les chambres. C'est le **dino "
        "câlin** des parents qui aiment les tons naturels, et des enfants qui veulent un dinosaure sans couleurs "
        "criardes. Il se serre fort, se pose sur l'étagère et se retrouve toujours au même endroit : dans les bras."),
    "peluche-t-rex-corail": _dino_rond(
        "T-rex corail",
        "Offrir une peluche T-rex corail toute ronde, en 30 ou 50 cm, au gros ventre moelleux. Livraison offerte.",
        "Le T-rex corail tout rond",
        "Un T-rex qui sort des sentiers battus",
        "Un tyrannosaure couleur corail : voilà qui change des dinosaures verts. Cette teinte chaude plaît aux "
        "filles comme aux garçons, et montre que les dinosaures sont à tout le monde. Un **dino câlin** plein "
        "de peps, avec sa bouille ronde et son gros ventre."),
    "peluche-triceratops-turquoise": _dino_rond(
        "tricératops turquoise",
        "Offrir une peluche tricératops turquoise toute ronde, en 30 ou 50 cm, au gros ventre moelleux. Livraison offerte.",
        "Le tricératops turquoise tout rond",
        "Trois cornes, zéro danger",
        "Le tricératops et ses trois cornes impressionnent sur les planches des encyclopédies. En peluche toute "
        "ronde et turquoise, il ne garde que son côté protecteur. Un **dino câlin** qu'on reconnaît de loin, "
        "parfait pour un enfant qui commence sa collection et qui veut déjà tous les connaître par leur nom."),
    "peluche-dinosaure-t-rex-gris": _trex_geant(
        "gris",
        "Choisir une peluche T-rex grise, de 40 à 100 cm : du câlin du soir au géant de la chambre. Livraison offerte.",
        "Un tyrannosaure gris, du câlin au géant",
        "Quelle taille choisir pour son T-rex ?",
        "En 40 cm, il se glisse dans le lit et se serre toute la nuit. En 55 ou 70 cm, il devient un compagnon "
        "de jeu qu'on traîne partout. En 100 cm, c'est une **grande peluche** qui trône dans la chambre et sert "
        "de fauteuil. Le gris lui donne un air réaliste, proche des dinosaures des musées."),
    "peluche-dinosaure-t-rex-vert": _trex_geant(
        "vert",
        "Choisir une peluche T-rex verte, de 40 à 100 cm : du câlin du soir au géant de la chambre. Livraison offerte.",
        "Un tyrannosaure vert, du câlin au géant",
        "Un cadeau qui marque les esprits",
        "Offrir un T-rex de 100 cm, c'est offrir un souvenir : l'enfant qui le déballe ne l'oublie pas. Plus "
        "raisonnable, la version de 40 cm reste un vrai compagnon de nuit. Le vert, couleur classique des "
        "dinosaures dans les livres et les dessins animés, en fait une **grande peluche** que tous les petits passionnés reconnaissent."),
})

# Peluches chat ------------------------------------------------------------------------------------------

CHATS = "[toutes nos peluches chat](/collections/peluche-chat)"


def _chat_couche(modele, desc, h2, h3, p2):
    p1 = (f"Les oreilles un peu en arrière, la queue relevée, de grands yeux qui vous regardent : cette **peluche "
          f"chat** {modele} est allongée, prête pour la sieste. Son poil est doux et velouté, sa forme ronde se glisse "
          "contre la joue. Avec ses __25 cm__, elle se pose au pied du lit, sur un coussin ou au creux des bras. Ce "
          f"chat a deux frères dans la même famille : choisissez celui qui ressemble au chat de vos rêves, parmi {CHATS}.")
    puces = ["Taille : __25 cm__, allongé", "Toucher : __peluche douce et veloutée__", f"Modèle : {modele}"]
    return _fiche(desc, puces, h2, p1, h3, p2)


def _chat_noir(oreilles, desc, h2, h3, p2):
    p1 = ("Noir comme la nuit, rond comme une balle, avec de grands yeux dorés qui vous regardent tendrement : cette "
          f"**peluche chat noir** a tout pour plaire. Son tissu velouté est doux sous les doigts, sa petite queue se "
          f"dresse fièrement et ses oreilles {oreilles} lui donnent sa bouille à elle. Elle se choisit en trois "
          f"tailles, __9__, __15__ ou __25 cm__, du mini porte-bonheur au grand câlin. Voir aussi {CHATS}.")
    puces = ["Tailles : __9, 15 ou 25 cm__", "Toucher : __peluche veloutée__, forme toute ronde", f"Oreilles : {oreilles}"]
    return _fiche(desc, puces, h2, p1, h3, p2)


FICHES.update({
    "peluche-chat-gris-couche-25-cm": _chat_couche(
        "gris",
        "Offrir une peluche chat gris couché de 25 cm, au poil doux et velouté, prête pour la sieste. Livraison offerte.",
        "Un chat gris allongé, prêt pour la sieste",
        "Le chat gris, le plus classique des matous",
        "Gris comme le chat de la voisine ou celui des grands-parents, ce modèle rappelle un animal que beaucoup "
        "d'enfants connaissent déjà. Sa couleur sobre convient à toutes les chambres. C'est le **chat en "
        "peluche** qu'on offre à un enfant qui réclame un chat, ou à celui qui vient de dire au revoir au sien."),
    "peluche-chat-siamois-couche-25-cm": _chat_couche(
        "siamois",
        "Offrir une peluche chat siamois couché de 25 cm, au poil doux et velouté, prête pour la sieste. Livraison offerte.",
        "Un chat siamois allongé, élégant et câlin",
        "Le siamois, le plus élégant de la famille",
        "Le siamois est le chat de race par excellence, avec ses extrémités plus foncées et son regard qui "
        "captive. En peluche, il garde son élégance et gagne une douceur irrésistible. Un **chat en peluche** "
        "pour les amoureux des chats, petits ou grands, qui reconnaîtront tout de suite le modèle."),
    "peluche-chat-tricolore-couche-25-cm": _chat_couche(
        "tricolore",
        "Offrir une peluche chat tricolore couché de 25 cm, au poil doux et velouté, prête pour la sieste. Livraison offerte.",
        "Un chat tricolore allongé, unique en son genre",
        "Le tricolore, le chat porte-bonheur",
        "Dans de nombreux pays, le chat tricolore passe pour un porte-bonheur. Ses trois couleurs le rendent "
        "unique, et c'est souvent le plus remarqué des trois frères. Un **chat en peluche** joyeux, à offrir pour "
        "un anniversaire, une rentrée ou un nouveau départ."),
    "peluche-chat-noir-tout-rond": _chat_noir(
        "noires",
        "Offrir une peluche chat noir toute ronde, en 9, 15 ou 25 cm, aux grands yeux dorés et au toucher velouté. Livraison offerte.",
        "Un chat noir tout rond aux yeux dorés",
        "Le chat noir, tout simplement",
        "Tout noir, des oreilles à la queue, avec pour seule couleur ses grands yeux dorés : c'est la version la "
        "plus pure de ce petit chat. Il plaît aux enfants comme aux adultes qui aiment les chats noirs et leur "
        "regard intense. En 9 cm, il se cache dans une trousse ; en 25 cm, c'est un vrai **chat câlin**."),
    "peluche-chat-noir-oreilles-violettes": _chat_noir(
        "violettes",
        "Offrir une peluche chat noir aux oreilles violettes, en 9, 15 ou 25 cm, toute ronde et veloutée. Livraison offerte.",
        "Un chat noir aux oreilles violettes",
        "Une touche de violet qui change tout",
        "Ses oreilles violettes donnent à ce chat noir une fantaisie qu'on ne voit nulle part ailleurs. Elles "
        "plaisent aux enfants qui aiment les couleurs et aux adolescents fans d'univers kawaii. Le petit format "
        "de 9 cm s'accroche à un sac, le grand de 25 cm se serre la nuit : un **chat câlin** pour tous les âges."),
})

# Peluches oie 50 cm (7 coloris) ---------------------------------------------------------------------------

def _oie(coloris, desc, h2, h3, p2):
    p1 = (f"Elle s'étale de tout son long, ailes ouvertes et pattes en arrière : cette **peluche oie** {coloris} de "
          "__50 cm__ est une invitation au câlin. Son poil est doux, son corps tout mou ; elle se plie dans les bras "
          "et se serre comme un coussin. Elle se pose sur le canapé, se cale devant un dessin animé et suit partout, "
          "de la chambre au salon. Les six autres coloris et toute la bande sont dans "
          "[nos peluches](/collections/peluche).")
    puces = ["Taille : __50 cm__", "Toucher : __peluche douce__, corps tout mou", f"Coloris : {coloris}"]
    return _fiche(desc, puces, h2, p1, h3, p2)


FICHES.update({
    "peluche-oie-arc-en-ciel": _oie(
        "arc-en-ciel",
        "Offrir une grande peluche oie arc-en-ciel de 50 cm, toute molle, qui se serre comme un coussin. Livraison offerte.",
        "La grande oie arc-en-ciel toute molle",
        "La plus joyeuse des oies",
        "Toutes les couleurs sur une seule oie : c'est la version la plus gaie de la bande. Elle égaye une "
        "chambre, un canapé, une journée grise. C'est la **grande peluche** qu'on offre pour faire rire, pour un "
        "anniversaire ou pour remonter le moral, et celle qui finit sur toutes les photos."),
    "peluche-oie-beige": _oie(
        "beige",
        "Offrir une grande peluche oie beige de 50 cm, toute molle, aux longues pattes orange. Se serre comme un coussin. Livraison offerte.",
        "La grande oie beige toute molle",
        "Un beige doux qui va partout",
        "Le beige donne à cette oie un air naturel, presque réaliste, qui s'accorde avec toutes les "
        "décorations. C'est la **grande peluche** qu'on installe dans un salon sans qu'elle jure, et que les "
        "adultes empruntent volontiers pour une sieste. Un cadeau qui plaît autant aux enfants qu'aux parents."),
    "peluche-oie-blanche": _oie(
        "blanche",
        "Offrir une grande peluche oie blanche de 50 cm, toute molle, qui se serre comme un coussin. Livraison offerte.",
        "La grande oie blanche toute molle",
        "L'oie blanche, la plus fidèle à la nature",
        "Blanche comme les oies des fermes et des contes, celle-ci est la plus classique de la bande. Elle "
        "rappelle les promenades à la campagne et les histoires d'autrefois. Une **grande peluche** intemporelle, "
        "qui se marie avec une chambre claire et qu'on garde longtemps, bien après l'enfance."),
    "peluche-oie-bleue": _oie(
        "bleue",
        "Offrir une grande peluche oie bleue de 50 cm, toute molle, qui se serre comme un coussin. Livraison offerte.",
        "La grande oie bleue toute molle",
        "Une oie couleur ciel",
        "Une oie bleue, ça n'existe pas dans la nature : c'est ce qui la rend si drôle. Sa couleur fraîche "
        "apporte une touche de fantaisie à la chambre et plaît aux enfants qui aiment l'originalité. Une **grande "
        "peluche** qui fait sourire au premier regard, et qu'on reconnaît de loin."),
    "peluche-oie-grise": _oie(
        "grise",
        "Offrir une grande peluche oie grise de 50 cm, toute molle, qui se serre comme un coussin. Livraison offerte.",
        "La grande oie grise toute molle",
        "Le gris, pour un câlin tout en sobriété",
        "Grise comme les oies sauvages qui passent dans le ciel en automne, celle-ci a un charme discret. Elle "
        "convient aux chambres d'ados, aux salons sobres et aux adultes qui assument leur amour des peluches. "
        "Une **grande peluche** élégante, qui sert aussi de coussin de lecture."),
    "peluche-oie-jaune": _oie(
        "jaune",
        "Offrir une grande peluche oie jaune de 50 cm, toute molle, qui se serre comme un coussin. Livraison offerte.",
        "La grande oie jaune toute molle",
        "Un rayon de soleil à serrer",
        "Jaune comme un poussin qui aurait grandi trop vite, cette oie est un rayon de soleil. Elle illumine une "
        "chambre et donne le sourire dès le réveil. Une **grande peluche** pleine d'énergie, qu'on offre pour "
        "fêter une bonne nouvelle ou pour réchauffer un long hiver gris."),
    "peluche-oie-rose": _oie(
        "rose",
        "Offrir une grande peluche oie rose de 50 cm, toute molle, qui se serre comme un coussin. Livraison offerte.",
        "La grande oie rose toute molle",
        "La plus tendre de la bande",
        "Le rose donne à cette oie un air tendre et rêveur. Elle plaît aux enfants qui aiment les couleurs "
        "douces, et aux grandes qui décorent leur lit de coussins. Une **grande peluche** qu'on serre fort le "
        "soir, et qu'on retrouve chaque matin étalée en travers du lit."),
})

# Peluches vache --------------------------------------------------------------------------------------------

VACHES = "[toutes nos peluches vache](/collections/peluche-vache)"


def _vache_sourire(coloris, desc, h2, h3, p2):
    p1 = ("Le museau tout rond, de petites cornes et un sourire qui ne la quitte jamais : cette **peluche vache** "
          f"{coloris}, c'est la bonne humeur faite câlin. Assise sur ses gros sabots moelleux, elle mesure __30 cm__ : "
          "la taille parfaite pour se blottir dans les bras, s'asseoir sur l'oreiller ou voyager sous le bras. Son "
          f"poil est doux, sa silhouette ronde : une **peluche toute douce** qui ne demande qu'à sortir de sa boîte. Elle a trois sœurs d'autres couleurs, parmi {VACHES}.")
    puces = ["Taille : __30 cm__, assise", "Toucher : __poil doux__, sabots moelleux", f"Coloris : {coloris}"]
    return _fiche(desc, puces, h2, p1, h3, p2)


def _highland(coloris, desc, h2, h3, p2):
    p1 = ("Comme ses cousines des Highlands, cette petite **vache highland** a la frange en bataille, de petites "
          f"cornes et un long poil qui donne envie de la caresser. Assise bien droite du haut de ses __25 cm__, toute "
          f"{coloris}, elle a tout le charme de la campagne écossaise. Une **peluche vache** à poser sur l'étagère "
          f"autant qu'à serrer, et son petit format la suit partout, du lit au bureau. Elle existe en trois coloris, à retrouver avec {VACHES}.")
    puces = ["Taille : __25 cm__, assise", "Toucher : __poil long et doux__, petites cornes en peluche", f"Coloris : {coloris}"]
    return _fiche(desc, puces, h2, p1, h3, p2)


FICHES.update({
    "peluche-vache-bleue-30-cm": _vache_sourire(
        "bleue",
        "Offrir une peluche vache bleue de 30 cm au grand sourire, assise sur ses sabots moelleux. Livraison offerte.",
        "La vache bleue au grand sourire",
        "Une vache qui ne ressemble à aucune autre",
        "Une vache bleue, voilà qui étonne et fait rire. Cette couleur inattendue en fait un compagnon unique, "
        "que l'enfant ne confondra avec aucune autre peluche. Fraîche et douce, elle va aussi bien dans une "
        "chambre de garçon que de fille, et elle transforme chaque câlin en moment de bonne humeur."),
    "peluche-vache-noire-et-blanche-30-cm": _vache_sourire(
        "noire et blanche",
        "Offrir une peluche vache noire et blanche de 30 cm au grand sourire, assise sur ses sabots moelleux. Livraison offerte.",
        "La vache noire et blanche au grand sourire",
        "La vache comme dans les livres d'images",
        "Noire et blanche, c'est la vache des premiers imagiers, celle que l'enfant reconnaît et imite avec un "
        "« meuh » dès ses premiers mots. Elle accompagne l'éveil, les jeux de ferme et les chansons. Une peluche "
        "classique, au sourire contagieux, qu'on offre sans se tromper."),
    "peluche-vache-rose-30-cm": _vache_sourire(
        "rose",
        "Offrir une peluche vache rose de 30 cm au grand sourire, assise sur ses sabots moelleux. Livraison offerte.",
        "La vache rose au grand sourire",
        "Une vache tendre comme un bonbon",
        "Toute rose, cette vache a un air de bonbon qui fait craquer. Elle plaît aux enfants qui aiment les "
        "couleurs douces et aux collectionneuses de peluches mignonnes. Sur un lit ou un fauteuil, elle apporte "
        "une touche de tendresse, et son grand sourire met de bonne humeur dès le matin."),
    "peluche-vache-violette-30-cm": _vache_sourire(
        "violette",
        "Offrir une peluche vache violette de 30 cm au grand sourire, assise sur ses sabots moelleux. Livraison offerte.",
        "La vache violette au grand sourire",
        "Le violet, pour les esprits rêveurs",
        "Le violet est la couleur des rêveurs et des magiciens : cette vache n'en est que plus attachante. Elle "
        "change des animaux de ferme habituels et séduit les enfants qui aiment les couleurs franches. Une "
        "peluche originale, qui trouve vite sa place au milieu des autres sur le lit."),
    "peluche-vache-highland-blanche-25-cm": _highland(
        "blanche",
        "Offrir une peluche vache highland blanche de 25 cm, au long poil et à la frange en bataille. Livraison offerte.",
        "La vache des Highlands, version blanche",
        "Une highland blanche, rare et lumineuse",
        "Les vaches des Highlands blanches sont plus rares que les rousses, et d'autant plus remarquées. Cette "
        "version lumineuse s'accorde avec les chambres claires et les décorations scandinaves. Un cadeau qui "
        "plaît aux enfants comme aux adultes amoureux de la campagne et des grands espaces."),
    "peluche-vache-highland-noire-25-cm": _highland(
        "noire",
        "Offrir une peluche vache highland noire de 25 cm, au long poil et à la frange en bataille. Livraison offerte.",
        "La vache des Highlands, version noire",
        "Une highland noire au charme mystérieux",
        "Toute noire, cette highland a un air sauvage et mystérieux. Sa frange en bataille et son long poil "
        "ressortent d'autant plus. Elle plaît aux enfants qui aiment les animaux un peu à part, et fait un bel "
        "objet de déco dans une chambre aux tons sombres ou un bureau d'adulte."),
    "peluche-vache-highland-rousse-25-cm": _highland(
        "rousse",
        "Offrir une peluche vache highland rousse de 25 cm, au long poil et à la frange en bataille. Livraison offerte.",
        "La vache des Highlands, version rousse",
        "La rousse, la plus emblématique",
        "Rousse comme les vraies vaches des Highlands qu'on photographie dans la brume écossaise, celle-ci est "
        "la plus fidèle au modèle. C'est la couleur qu'on associe tout de suite à cette race, celle qu'on reconnaît au "
        "premier coup d'œil. Un cadeau chaleureux, pour les voyageurs et les rêveurs."),
})

# Singes à longs bras 70 cm, phoques 40 cm, ours bouclés 29 cm --------------------------------------------

def _singe(coloris, desc, h2, h3, p2):
    p1 = (f"Cette **peluche singe** {coloris} a une bouille rieuse, une longue queue et surtout des bras immenses. "
          "Ses mains se referment par un scratch : elle s'accroche au cou, à une branche de lit, à la poussette, se "
          "suspend et fait le clown. Avec ses __70 cm__ bras compris, c'est une **grande peluche** qui se porte comme "
          "une écharpe. Les bras s'ouvrent pour un câlin, se referment autour d'un oreiller, et le jeu peut durer des heures. Les autres coloris sont dans [nos peluches singe](/collections/peluche-singe).")
    puces = ["Longueur : __70 cm__, bras compris", "Mains __à scratch__", f"Coloris : {coloris}"]
    return _fiche(desc, puces, h2, p1, h3, p2)


def _phoque(coloris, desc, h2, h3, p2):
    p1 = ("Les yeux fermés, le museau tout rond, il a l'air de faire le plus beau rêve du monde. Cette **peluche "
          f"phoque** {coloris} est une invitation à ralentir. Avec ses __40 cm__ et son poil long et duveteux, elle se "
          "serre comme un oreiller : on la prend pour la sieste, on la garde pour la nuit. Sa forme toute ronde "
          "épouse les bras et se cale sous la tête. Les autres coloris sont dans [nos peluches phoque](/collections/peluche-phoque).")
    puces = ["Taille : __40 cm__", "Toucher : __poil long et duveteux__, forme toute ronde", f"Coloris : {coloris}"]
    return _fiche(desc, puces, h2, p1, h3, p2)


def _ours_boucle(coloris, desc, h2, h3, p2):
    p1 = (f"Assis, les pattes en avant, cet **ours en peluche** {coloris} a le poil tout bouclé et un museau tout "
          "doux. Avec ses __29 cm__, il se prend dans les bras, s'assoit sur l'oreiller et trouve sa place partout, de "
          "la chambre au salon. Son rembourrage en fibre le garde moelleux, câlin après câlin. C'est le **nounours** dans sa forme la plus classique, celui qu'on reconnaît entre mille. Il existe en beige et "
          "en brun, à retrouver avec [tous nos ours en peluche](/collections/ours-en-peluche).")
    puces = ["Taille : __29 cm__, assis", "Toucher : __poil bouclé très doux__", f"Coloris : {coloris}"]
    return _fiche(desc, puces, h2, p1, h3, p2)


FICHES.update({
    "peluche-singe-brun-a-longs-bras": _singe(
        "brun",
        "Offrir une peluche singe brune de 70 cm à longs bras et mains à scratch : elle s'accroche partout. Livraison offerte.",
        "Le singe brun aux bras immenses",
        "Le brun, comme un vrai petit singe",
        "Brun comme les singes des documentaires, ce modèle est le plus réaliste de la série. Il plaît aux "
        "enfants qui aiment la jungle et les animaux sauvages. Ses longs bras à scratch en font un compagnon de "
        "jeu inépuisable : il se pend, se cache, s'accroche au dos d'un grand frère."),
    "peluche-singe-orange-a-longs-bras": _singe(
        "orange",
        "Offrir une peluche singe orange de 70 cm à longs bras et mains à scratch : elle s'accroche partout. Livraison offerte.",
        "Le singe orange aux bras immenses",
        "Un singe plein de vitamines",
        "Orange vif, ce singe déborde d'énergie. Il se repère de loin, dans une chambre en désordre comme au "
        "parc. Les enfants qui aiment bouger, grimper et faire rire l'adoptent tout de suite. Un cadeau joyeux, "
        "parfait pour un anniversaire ou pour les vacances."),
    "peluche-singe-rose-a-longs-bras": _singe(
        "rose",
        "Offrir une peluche singe rose de 70 cm à longs bras et mains à scratch : elle s'accroche partout. Livraison offerte.",
        "Le singe rose aux bras immenses",
        "Un singe tendre et farceur",
        "Rose et rieur, ce singe mêle la tendresse et la farce. Il s'enroule autour du cou comme une écharpe "
        "toute douce et accompagne les jeux de rôle. Un compagnon qui plaît aux enfants qui aiment les couleurs "
        "douces sans renoncer à l'aventure, ni aux grandes acrobaties."),
    "peluche-singe-rouge-a-longs-bras": _singe(
        "rouge",
        "Offrir une peluche singe rouge de 70 cm à longs bras et mains à scratch : elle s'accroche partout. Livraison offerte.",
        "Le singe rouge aux bras immenses",
        "Le plus audacieux de la bande",
        "Rouge vif, ce singe ne passe pas inaperçu. Il plaît aux enfants qui aiment se faire remarquer et aux "
        "familles qui aiment la couleur. Accroché au lit ou au portemanteau, il devient la mascotte de la "
        "chambre, celle qu'on salue en rentrant de l'école."),
    "peluche-phoque-blanc-tout-rond-40-cm": _phoque(
        "blanche",
        "Offrir une peluche phoque blanc tout rond de 40 cm, au poil long et duveteux, qui se serre comme un oreiller. Livraison offerte.",
        "Le phoque blanc tout rond, endormi",
        "Comme un bébé phoque sur la banquise",
        "Tout blanc, il rappelle les bébés phoques sur la banquise, l'image même de la douceur. Ce coloris "
        "lumineux s'accorde avec les chambres claires et les lits blancs. C'est le **doudou géant** qu'on offre "
        "à un enfant qui aime dormir en serrant quelque chose de rond et de doux."),
    "peluche-phoque-bleu-tout-rond-40-cm": _phoque(
        "bleue",
        "Offrir une peluche phoque bleu tout rond de 40 cm, au poil long et duveteux, qui se serre comme un oreiller. Livraison offerte.",
        "Le phoque bleu tout rond, endormi",
        "Le bleu, la couleur de l'océan et du sommeil",
        "Bleu comme l'océan où il nage, ce phoque apporte une touche de fraîcheur au lit. Le bleu est aussi une "
        "couleur réputée apaisante, idéale pour les rituels du coucher. Un **doudou géant** pour les enfants qui "
        "aiment les animaux marins et les longues nuits."),
    "peluche-phoque-brun-tout-rond-40-cm": _phoque(
        "brune",
        "Offrir une peluche phoque brun tout rond de 40 cm, au poil long et duveteux, qui se serre comme un oreiller. Livraison offerte.",
        "Le phoque brun tout rond, endormi",
        "Le brun, chaud et naturel",
        "Brun comme les phoques des côtes bretonnes, ce modèle a un air naturel et chaleureux. Il se marie avec "
        "le bois, le beige et les tons terre. Un **doudou géant** qui convient aux filles comme aux garçons, et "
        "aux adultes qui cherchent un coussin câlin pour le canapé."),
    "peluche-ours-beige-tout-boucle": _ours_boucle(
        "beige",
        "Offrir un ours en peluche beige tout bouclé de 29 cm, assis, au museau tout doux. Le nounours classique. Livraison offerte.",
        "Le nounours beige au poil bouclé",
        "Le beige, couleur du nounours d'autrefois",
        "Beige et bouclé, cet ours rappelle les nounours qu'on se transmettait de génération en génération. Il a "
        "ce charme rassurant des jouets anciens, avec la douceur d'une peluche d'aujourd'hui. Un cadeau de "
        "naissance ou d'anniversaire qui a vocation à durer, et à être gardé."),
    "peluche-ours-brun-tout-boucle": _ours_boucle(
        "brun",
        "Offrir un ours en peluche brun tout bouclé de 29 cm, assis, au museau tout doux. Le nounours classique. Livraison offerte.",
        "Le nounours brun au poil bouclé",
        "Le brun, l'ours tel qu'on l'imagine",
        "Brun comme un ours des forêts, ce nounours est celui que tout le monde dessine quand on dit « ours en "
        "peluche ». Sa couleur chaude cache les petites taches des aventures quotidiennes. Un compagnon solide "
        "pour les câlins, les pique-niques et les histoires du soir."),
})

# Pièces uniques ----------------------------------------------------------------------------------------------

FICHES.update({
    "peluche-ours-coeur-love": _fiche(
        "Offrir un ours en peluche de 25 cm qui serre un cœur rouge brodé « Love ». Un mot doux à offrir. Livraison offerte.",
        ["Taille : __25 cm__, assis", "Toucher : __poil soyeux__", "Cœur rouge brodé « Love »"],
        "Le nounours au cœur rouge brodé « Love »",
        "Assis, cet **ours en peluche** serre contre lui un grand cœur rouge brodé du mot « Love ». Son poil beige "
        "est soyeux, son museau tout doux. Avec ses __25 cm__, il se pose sur une table de nuit, un bureau ou un "
        "oreiller, et dit ce qu'on n'ose pas toujours dire. Il rejoint "
        "[tous nos ours en peluche](/collections/ours-en-peluche).",
        "À qui offrir un ours au cœur ?",
        "À un enfant pour lui dire qu'on l'aime, à une maman qui vient d'accoucher, à un ami qu'on veut "
        "réconforter, à son amoureux ou à sa grand-mère. Ce **nounours** n'a pas besoin d'occasion : c'est un "
        "message en peluche, simple et sincère, qu'on garde ensuite sur une étagère comme un souvenir. Il voyage aussi très bien dans une valise."),
    "peluche-chien-westie-42-cm": _fiche(
        "Offrir une peluche chien westie de 42 cm au poil blanc tout bouclé, allongé, oreilles roses. Livraison offerte.",
        ["Taille : __42 cm__, allongé", "Toucher : __poil bouclé très doux__", "Coloris : blanc, oreilles roses"],
        "Le westie blanc allongé, au poil bouclé",
        "La truffe noire, les oreilles roses dressées, le poil blanc tout bouclé : allongée sur le tapis, cette "
        "**peluche chien** westie a l'air de vous attendre. Avec ses __42 cm__, c'est un vrai compagnon de câlins. "
        "Elle se pose au pied du lit, se glisse sous le bras devant un dessin animé et devient vite le meilleur "
        "ami de la maison. Voir aussi [toutes nos peluches chien](/collections/peluche-chien).",
        "Le chien qu'on peut avoir sans promener",
        "Les enfants qui rêvent d'un chien le réclament parfois des années. Ce westie leur en offre un tout de "
        "suite, sans promenade sous la pluie. Sa grande taille le rend présent, son poil bouclé invite aux "
        "caresses. Un **chien en peluche** qui console aussi ceux qui ont perdu le leur, et qui ne quitte plus le lit."),
    "grande-peluche-requin": _fiche(
        "Offrir une grande peluche requin de 40 ou 58 cm, ventre blanc moelleux, à l'unité ou en lot de 2. Livraison offerte.",
        ["Taille : __40 cm ou 58 cm__", "Toucher : __tissu doux__, ventre blanc moelleux",
         "Format : à l'unité, ou en lot de 2 en 40 cm"],
        "Le requin en peluche, terreur des câlins",
        "La nageoire fière, le ventre blanc et une rangée de petites dents en tissu : de loin, il impressionne. De "
        "près, c'est la plus câline des **peluches requin**. En __40__ ou __58 cm__, il a la taille d'un vrai "
        "traversin : on le serre, on le traîne partout, on s'endort contre lui. Il nage aussi dans "
        "[nos peluches requin](/collections/peluche-requin).",
        "Pourquoi le requin en peluche plaît autant ?",
        "Parce qu'il joue sur le contraste : un prédateur redouté devenu doudou géant. Les enfants adorent "
        "apprivoiser ce qui fait peur, les ados et les adultes en ont fait une mascotte. Et comme il est encore "
        "meilleur à deux, la **grande peluche** existe aussi en lot de deux, en 40 cm : un pour chaque enfant."),
    "peluche-avocat": _fiche(
        "Offrir une peluche avocat toute ronde de 45 ou 60 cm, gros noyau et clin d'œil : peluche et coussin. Livraison offerte.",
        ["Tailles : __45 ou 60 cm__", "Toucher : __peluche douce__, rembourrage en fibre", "Noyau et jambes en peluche marron"],
        "L'avocat géant tout rond, peluche et coussin",
        "Vert tendre, un gros noyau marron au milieu, un clin d'œil et deux petites jambes : cette **peluche "
        "avocat** a tout pour plaire. Toute ronde et moelleuse, elle sert de coussin autant que de compagnon de "
        "câlins. En __45__ ou __60 cm__, elle trône sur un lit, un canapé ou un fauteuil de lecture. Découvrez "
        "toute la bande dans [nos peluches](/collections/peluche).",
        "Une peluche qui fait sourire à tout âge",
        "L'avocat est devenu une icône pleine d'humour, et cette peluche en joue. Elle plaît aux enfants pour son "
        "clin d'œil, aux ados pour décorer leur chambre, aux adultes pour un cadeau décalé. Une **peluche "
        "originale**, qu'on offre pour faire rire et qu'on garde pour le confort. Elle a sa place dans un salon autant que dans une chambre."),
    "peluche-girafe": _fiche(
        "Offrir une peluche girafe de 20 ou 30 cm, toute tachetée, debout sur ses quatre pattes. Livraison offerte.",
        ["Tailles : __20 ou 30 cm__", "Toucher : __peluche douce__, rembourrage en fibre", "Debout sur quatre pattes"],
        "La girafe tachetée, debout sur ses pattes",
        "Un long cou, des petites cornes, une crinière brune et des taches orange partout : cette **peluche "
        "girafe** a tout d'une grande, en version câlin. Elle se tient debout sur ses quatre pattes et regarde "
        "avec ses grands yeux. En __20__ ou __30 cm__, elle trouve sa place sur une étagère, un bureau ou une "
        "table de nuit. Voir aussi [nos peluches girafe](/collections/peluche-girafe).",
        "La girafe, une amie qui regarde loin",
        "La girafe est l'animal qui voit plus loin que les autres, et les enfants l'adorent pour son long cou. "
        "Debout, cette **girafe en peluche** décore une chambre de savane, se range parmi les animaux d'un jeu de "
        "rôle ou se tient près du lit pour veiller. Un cadeau joyeux pour tous les âges, des tout-petits aux grands."),
    "peluche-herisson": _fiche(
        "Offrir une peluche hérisson toute douce, de 11 à 22 cm, au dos qui ne pique pas. Quatre tailles. Livraison offerte.",
        ["Tailles : __11, 13, 17 ou 22 cm__", "Toucher : __peluche douce__, dos à poil long", "Assis, pattes en avant"],
        "Le hérisson tout doux qui ne pique pas",
        "Assis sur son derrière, les pattes en avant, ce petit hérisson a un ventre beige tout doux et un dos de "
        "piquants... en peluche. Cette **peluche hérisson** ne pique pas : son dos à poil long se caresse comme "
        "un nuage. Choisissez sa taille, de __11__ à __22 cm__, de la poche au câlin. Retrouvez-le dans "
        "[nos peluches hérisson](/collections/peluche-herisson).",
        "Quelle taille choisir ?",
        "En 11 ou 13 cm, il tient dans une main et se glisse dans une trousse ou une poche de manteau : un "
        "porte-bonheur de poche. En 17 ou 22 cm, il devient un vrai compagnon de lit. Le **hérisson en peluche** "
        "plaît aux enfants qui aiment les animaux du jardin et de la forêt, et à ceux qui en croisent le soir."),
    "peluche-lapin-grognon": _fiche(
        "Offrir une peluche lapin grognon de 30 ou 38 cm, tout bouclé, à la moue boudeuse et aux longues oreilles. Livraison offerte.",
        ["Taille : __30 cm ou 38 cm__", "Toucher : __poil bouclé très doux__, longues oreilles souples", "Coloris : beige et blanc"],
        "Le lapin boudeur au poil tout bouclé",
        "Les sourcils froncés, la moue boudeuse, l'air de dire « laissez-moi tranquille ». Et pourtant, cette "
        "**peluche lapin** ne demande qu'une chose : qu'on la prenne dans les bras. Son poil tout bouclé est d'une "
        "grande douceur, ses longues oreilles retombent comme celles d'un doudou. En __30__ ou __38 cm__, elle a "
        "la taille idéale pour les gros câlins du soir. Voir [nos peluches lapin](/collections/peluche-lapin).",
        "Un lapin qui comprend les jours sans",
        "Tout le monde a ses jours de mauvaise humeur, et ce **lapin grognon** les comprend mieux que personne. Il "
        "fait rire les enfants qui boudent, et les adultes qui se reconnaissent en lui. Un cadeau plein d'humour, pour un enfant, un ado ou un collègue, qui finit toujours par se faire câliner malgré sa moue."),
    "peluche-loup-gris": _fiche(
        "Offrir une peluche loup gris de 17 cm, au petit museau rond et au poil frisé tout doux. Livraison offerte.",
        ["Taille : __17 cm__, assis", "Toucher : __poil frisé__ gris et blanc", "Pattes : grosses et moelleuses"],
        "Le petit loup gris au museau tout doux",
        "Oubliez le grand méchant loup. Cette **peluche loup** a le regard doux, le museau tout rond et de grosses "
        "pattes qui ne demandent qu'à être serrées. Son poil frisé gris et blanc est d'une grande douceur. Du haut "
        "de ses __17 cm__, il se glisse dans les bras, dans le lit ou dans le sac, et devient vite le héros des "
        "histoires du soir. Voir [nos peluches loup](/collections/peluche-loup).",
        "Un loup pour apprivoiser ses peurs",
        "Le loup fait peur dans les contes : l'avoir pour ami aide à apprivoiser cette peur. Ce **loup en "
        "peluche** devient le gardien du lit, celui qui chasse les cauchemars. Un compagnon de poche qui "
        "rassure les enfants sensibles et les accompagne dans les nuits agitées, jusqu'à ce que la peur passe."),
    "peluche-tortue-de-mer": _fiche(
        "Offrir une peluche tortue de mer toute verte de 22 ou 28 cm, carapace à motifs et grandes nageoires. Livraison offerte.",
        ["Tailles : __22 ou 28 cm__", "Toucher : __peluche douce__, rembourrage en fibre", "Carapace à motifs"],
        "La tortue marine toute verte et toute douce",
        "Une tête ronde aux grands yeux noirs, une carapace à motifs et quatre grandes nageoires : cette "
        "**peluche tortue de mer** a quitté l'océan pour un câlin. Toute verte et toute douce, elle se pose sur "
        "l'étagère ou se glisse dans le sac. En __22__ ou __28 cm__, elle accompagne les jeux de bain imaginaires "
        "et les siestes. Découvrez toute la bande dans [nos peluches](/collections/peluche).",
        "La tortue, symbole de calme et de patience",
        "Lente et sage, la tortue apprend à prendre son temps. C'est une jolie compagne pour les enfants "
        "pressés comme pour les rêveurs qui regardent passer les nuages. Les petits fans d'animaux marins l'adorent, et cette **tortue en "
        "peluche** fait un beau souvenir de vacances au bord de la mer, ou une promesse de vacances à venir."),
})
