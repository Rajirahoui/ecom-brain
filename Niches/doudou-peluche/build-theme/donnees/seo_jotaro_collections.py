"""Textes Jotaro des collections (passe SEO du 28/10) : COLLECTIONS[handle] = {"blocs", "desc"[, "title", "h2", "intro"]}.

Le bloc se rend sous la grille, après le H2 (cal.seo_h2) : intro, puis 3 ou 4 H3 suivis chacun d'un paragraphe.
H3 = vraies « Autres questions posées » Google (relevé du 28/10, _donnees/sourcing-seo/paa_lot*.json) quand elles
servent l'acheteur, sinon une question d'achat réelle ; jamais deux fois la même question sur le site, jamais celle
d'une FAQ déjà posée sur la page. Pas de conseil de sécurité ou de santé : la page sécurité en a la charge.
"""


def _c(desc, chapo, *qr, **extra):
    blocs = [("p", chapo)]
    for q, r in qr:
        blocs += [("h3", q), ("p", r)]
    return {"desc": desc, "blocs": blocs, **extra}


COLLECTIONS = {
    "doudou": _c(
        "Choisir un doudou bébé tout doux : doudou plat lapin en gaze de coton ou doudou oie brodé au prénom. Livraison offerte.",
        "Un **doudou bébé**, c'est le premier objet qu'un enfant choisit d'aimer. Chez Calinuage, il prend deux formes : "
        "le [doudou plat lapin](/collections/doudou-plat), carré de gaze de coton de 30 x 30 cm aux quatre coins noués, "
        "et le [doudou personnalisé](/collections/doudou-personnalise) en forme d'oie, brodé au prénom de l'enfant. Les "
        "deux sont légers, se tiennent d'une main et se glissent partout : sac à langer, poussette, sac de crèche.",
        ("Quand un bébé prend-il un doudou ?",
         "Il n'y a pas d'âge fixé : l'attachement se fait à son rythme, souvent au cours de la première année, quand "
         "l'enfant commence à chercher un repère rassurant pour s'endormir ou se séparer de ses parents. Le doudou fait "
         "le lien entre la maison et le reste du monde. Le plus souvent, c'est l'enfant qui choisit : un doudou présent "
         "tous les jours, à portée de main, a plus de chances d'être adopté."),
        ("Quel est le doudou préféré des enfants ?",
         "Le lapin et l'ours restent les grands classiques, faciles à reconnaître et à nommer. Mais la forme compte "
         "autant que l'animal : le **doudou plat** se froisse, se tient par un coin et se porte contre la joue, ce qui "
         "en fait souvent le compagnon préféré des tout-petits. Voir nos [doudous lapin](/collections/doudou-lapin) et "
         "nos [ours en peluche](/collections/ours-en-peluche)."),
        ("Doudou plat ou doudou personnalisé : lequel offrir ?",
         "Le doudou plat lapin existe en onze imprimés, du blanc uni au léopard : on le choisit selon la chambre ou le "
         "style des parents. Le doudou oie porte le prénom brodé sur la gaze : c'est le **cadeau de naissance** qui "
         "n'appartient qu'à un seul enfant, et qu'on retrouve sans hésiter dans le panier de la crèche. Un article brodé "
         "n'est ni repris ni échangé : relisez bien l'orthographe du prénom avant de commander."),
    ),
    "doudou-personnalise": _c(
        "Offrir un doudou personnalisé brodé au prénom de bébé : doudou plat oie en gaze, seize coloris. Livraison offerte.",
        "Le **doudou personnalisé** Calinuage est un doudou plat en forme d'oie : une tête toute ronde, un grand "
        "triangle de gaze, deux petites pattes, et le prénom de l'enfant brodé sur la gaze. Il existe en seize coloris : "
        "des unis (bleu, brique, crème, gris, kaki, rose poudré, vert sapin) et des imprimés (dinosaures, lapins, "
        "oursons, étoiles, cerises, vichy, fleuri, petits nœuds, feuillages). Tous sont aussi rangés parmi "
        "[nos doudous plats](/collections/doudou-plat).",
        ("Pourquoi offrir un doudou brodé au prénom ?",
         "Parce qu'il n'appartient qu'à un seul enfant. Le prénom en fait un **cadeau de naissance** personnel, qu'on "
         "garde longtemps après l'âge du doudou, parfois jusqu'à le transmettre. Il a aussi un avantage très concret : "
         "à la crèche, chez la nounou ou chez les grands-parents, impossible de le confondre avec celui d'un autre."),
        ("Comment bien saisir le prénom à broder ?",
         "Le prénom se saisit sur la fiche, au moment de l'ajout au panier. Relisez l'orthographe, les accents et les "
         "traits d'union : la broderie reproduit exactement ce qui est écrit. Un article personnalisé est fabriqué pour "
         "vous : il n'est ni repris ni échangé, mais un défaut de fabrication reste toujours pris en charge."),
        ("Quel coloris choisir pour une fille ou un garçon ?",
         "Les unis crème, gris, kaki et brique conviennent à tous et laissent toute la place au prénom. Les imprimés "
         "racontent une histoire : dinosaures pour un futur passionné, lapins ou oursons pour les amoureux des "
         "animaux, cerises ou petits nœuds pour une touche coquette. En cas de doute, un **doudou brodé** au ton neutre "
         "plaît toujours. D'autres idées dans [nos cadeaux de naissance](/collections/cadeau-naissance)."),
        intro="Un doudou plat en gaze, brodé au prénom de bébé : une oie toute ronde, en seize coloris. Le cadeau qui n'appartient qu'à lui.",
    ),
    "doudou-lapin": _c(
        "Choisir un doudou lapin bébé : doudou plat en gaze de coton aux oreilles souples, onze imprimés. Livraison offerte.",
        "Le **doudou lapin** Calinuage est un doudou plat : une petite tête de lapin aux oreilles souples, cousue sur "
        "un carré de **gaze de coton** de 30 x 30 cm aux quatre coins noués. Il pèse 38 g, se tient d'une main et "
        "existe en onze imprimés, du blanc uni aux fleurs des champs, des oursons au léopard. Il fait partie de "
        "[nos doudous plats](/collections/doudou-plat).",
        ("Où trouver un doudou en forme de lapin ?",
         "Ici même : les onze imprimés de notre doudou plat lapin sont réunis sur cette page, et chaque fiche montre "
         "les autres juste au-dessus. Si vous cherchez plutôt un lapin à serrer dans les bras, avec du volume, "
         "passez par [nos peluches lapin](/collections/peluche-lapin) : un petit lapin kawaii, un lapin allongé tout "
         "mou et un lapin grognon tout bouclé."),
        ("Pourquoi le lapin plaît-il autant aux tout-petits ?",
         "Ses longues oreilles se prennent comme une poignée, se mâchonnent du regard, se caressent pour s'endormir. "
         "Le lapin est aussi l'un des premiers animaux que l'enfant reconnaît dans les imagiers et les comptines : il "
         "lui est familier avant même de savoir parler. Un **doudou lapin bébé** devient ainsi un compagnon qu'il "
         "nomme vite, et qu'il réclame."),
        ("Quel imprimé de doudou lapin choisir ?",
         "Pour une chambre sobre : blanc uni, arc-en-ciel gris ou têtes d'ours. Pour de la gaieté : fleurs jaunes, "
         "bouquet ou arc-en-ciel. Pour un style affirmé : le léopard. Et si l'enfant s'attache, prévoir le même imprimé "
         "en double évite bien des drames le soir où le doudou reste à la crèche."),
    ),
    "ours-en-peluche": _c(
        "Offrir un ours en peluche tout doux : nounours bouclé, petit ours kawaii ou ours au cœur « Love ». Livraison offerte.",
        "L'**ours en peluche** est le premier ami de bien des enfants, celui qu'on serre pour s'endormir et qu'on "
        "garde ensuite des années. Notre sélection en réunit quatre : deux nounours assis au poil tout bouclé de 29 cm, "
        "en beige ou en brun, un ours de 25 cm qui serre un cœur rouge brodé « Love », et une petite **peluche ours** "
        "kawaii de 16 cm qui tient dans la main. D'autres compagnons vous attendent dans "
        "[toutes nos peluches](/collections/peluche).",
        ("Quelle est la signification d'un ours en peluche ?",
         "L'ours en peluche symbolise la protection et la tendresse : un animal puissant dans la nature, devenu tout "
         "doux pour veiller sur le sommeil. Offrir un nounours, c'est dire « je suis là » sans un mot. C'est pour cela "
         "qu'on le choisit si souvent pour une naissance, un anniversaire ou pour consoler."),
        ("Comment s'appelle l'ours en peluche ?",
         "En français, on dit volontiers **nounours**, un mot d'enfant devenu le nom de tous les oursons. En anglais, "
         "c'est le teddy bear, en hommage au président américain Theodore « Teddy » Roosevelt, à qui l'on doit la "
         "légende de l'ourson épargné lors d'une chasse au début du vingtième siècle. Depuis, l'ours en peluche n'a "
         "plus quitté les chambres d'enfant."),
        ("Ours bouclé, kawaii ou au cœur : lequel choisir ?",
         "Le nounours bouclé est l'ours classique, à serrer dans les bras et à garder longtemps. L'ours au cœur "
         "« Love » porte un message, pour dire qu'on aime sans attendre d'occasion. Le petit ours kawaii se glisse dans "
         "une poche et suit partout. Pour un doudou plus plat, voir aussi [nos doudous](/collections/doudou)."),
    ),
    "doudou-plat": _c(
        "Choisir un doudou plat bébé en gaze : doudou lange lapin ou doudou oie brodé au prénom. Léger, à nouer. Livraison offerte.",
        "Le **doudou plat**, qu'on appelle aussi **doudou lange**, associe une tête d'animal à un carré ou un triangle "
        "de tissu. C'est le format des premiers câlins : léger, facile à attraper, tout doux contre la joue. Le nôtre "
        "existe en deux modèles, tous deux en gaze : le [doudou plat lapin](/collections/doudou-lapin) en onze imprimés "
        "et le doudou oie [brodé au prénom](/collections/doudou-personnalise) en seize coloris.",
        ("Quelle est la taille d'un doudou plat ?",
         "Il n'existe pas de taille standard : un bon doudou plat doit être assez grand pour se froisser dans la main, "
         "et assez petit pour ne pas encombrer. Notre doudou plat lapin mesure 30 x 30 cm pour 38 g, ce qui le rend facile "
         "à glisser dans une poche de manteau ou dans le sac de crèche."),
        ("Pourquoi la gaze de coton pour un doudou ?",
         "La **gaze de coton** est légère et respirante : elle ne tient pas chaud, se froisse sans s'abîmer et devient "
         "plus douce au fil des câlins. C'est la matière des langes d'autrefois, celle que l'on retrouve aujourd'hui "
         "dans les plus beaux doudous plats. Sa texture fine se reconnaît du bout des doigts."),
        ("Doudou plat ou peluche : que préfère un tout-petit ?",
         "Le doudou plat se tient par un coin, se porte au visage et se froisse : il convient bien aux tout-petits qui "
         "explorent avec les mains. La peluche, plus volumineuse, se serre dans les bras quand l'enfant grandit. Beaucoup "
         "de familles finissent par avoir les deux : le doudou plat pour la nuit, une [peluche](/collections/peluche) "
         "pour jouer."),
    ),
    "cadeau-naissance": _c(
        "Trouver une idée cadeau naissance tout doux : doudou brodé au prénom, plaid bébé, lange ou trio naissance. Livraison offerte.",
        "Un **cadeau de naissance** réussi accompagne le bébé dès ses premiers jours et touche les parents. Notre "
        "sélection réunit ce qui sert vraiment, en douceur : doudous plats en gaze, doudous brodés au prénom, plaids "
        "bébé tricotés en coton, lange en mousseline et le [trio naissance](/collections/coffret-naissance) tout "
        "assorti. Chaque pièce peut être livrée directement chez les parents, et la livraison est offerte.",
        ("Quel est un cadeau symbolique pour une naissance ?",
         "Le doudou est sans doute le plus symbolique : c'est le premier ami de l'enfant, celui qu'il garde parfois "
         "toute sa vie. Brodé à son prénom, il devient un souvenir unique, la trace de sa toute première année. Voir "
         "[nos doudous personnalisés](/collections/doudou-personnalise)."),
        ("Quel est le cadeau idéal pour un nouveau-né ?",
         "Celui qui sert tous les jours. Un **plaid bébé** en coton pour la poussette, un lange pour les petits soins, "
         "un doudou plat pour les moments de câlin : ce sont des objets qu'on attrape sans y penser, et qu'on remercie "
         "d'avoir reçus. Notre [univers bébé](/collections/bebe) rassemble ces essentiels."),
        ("Quelle est la règle des quatre cadeaux ?",
         "Elle propose d'offrir quatre choses : quelque chose qu'il veut, quelque chose dont il a besoin, quelque chose "
         "à porter et quelque chose à lire. Pour une naissance, on l'adapte volontiers : un doudou pour l'envie, un "
         "lange pour le besoin, un plaid pour envelopper, et un livre de comptines. Une **idée cadeau naissance** "
         "simple, qui évite les doublons."),
        ("Que peut-on offrir à une femme qui vient d'accoucher ?",
         "Un cadeau pour le bébé qui pense aussi à elle : un plaid tout doux pour les tétées sur le canapé, un lange "
         "qui lui facilite les journées, ou un doudou brodé qu'elle aura plaisir à montrer. Et surtout, une livraison "
         "directement chez elle, pour qu'elle n'ait rien à aller chercher."),
    ),
    "coffret-naissance": _c(
        "Offrir un coffret naissance : peluche kawaii au choix, doudou plat lapin et lange en mousseline assortis. Livraison offerte.",
        "Notre **coffret naissance** s'appelle le trio naissance : une petite peluche kawaii de 16 cm dont vous "
        "choisissez l'animal, un doudou plat lapin en gaze de coton et un lange en mousseline, tous deux imprimés "
        "d'ours. Un **coffret cadeau naissance** pensé pour couvrir les premiers besoins de bébé, du câlin au petit "
        "soin. Pour composer autrement, voir [tous nos cadeaux de naissance](/collections/cadeau-naissance).",
        ("Que contient le trio naissance ?",
         "Trois pièces, chacune identique à celle de sa propre fiche : la peluche kawaii toute ronde de 16 cm, le "
         "doudou plat lapin de 30 x 30 cm imprimé de têtes d'ours, et le lange de 80 x 65 cm en mousseline imprimé "
         "d'oursons. Les imprimés se répondent, pour un cadeau cohérent, qu'on peut offrir dès la maternité ou lors de la première visite à la maison."),
        ("Comment le coffret est-il livré ?",
         "Les trois pièces sont expédiées séparément, en trois colis, sans boîte cadeau. Elles peuvent donc arriver "
         "séparément. Vous pouvez les faire livrer directement chez les parents, et la livraison est "
         "offerte. Pensez à indiquer leur nom complet et leur adresse exacte au moment de la commande : chaque colis "
         "porte son propre numéro de suivi."),
        ("Quel animal choisir pour la peluche ?",
         "La peluche kawaii existe en quatorze animaux : ours, lapin, chat, chien, panda, panda roux, renard, "
         "tigre, éléphant, cochon, mouton, pingouin, poussin et loutre. L'ours prolonge les imprimés du "
         "doudou et du lange ; le lapin rappelle la tête du doudou. Le chat, le panda ou le renard "
         "font sourire les parents qui aiment l'originalité. Voir [nos ours en peluche](/collections/ours-en-peluche)."),
        h2="Le coffret naissance, trois cadeaux en un",
    ),
    "peluche": _c(
        "Choisir une peluche toute douce à offrir, de 9 à 100 cm : chats, vaches, dinosaures, phoques, oies géantes. Livraison offerte.",
        "Une **peluche toute douce** se choisit d'abord au toucher, puis au caractère. Notre collection en réunit "
        "plus de soixante : petites peluches kawaii de 16 cm qui tiennent dans la main, peluches allongées toutes "
        "molles, oies géantes de 50 cm, T-rex jusqu'à 100 cm. Les animaux ont chacun leur page : "
        "[peluches dinosaure](/collections/peluche-dinosaure), [peluches chat](/collections/peluche-chat), "
        "[peluches vache](/collections/peluche-vache) ou [ours en peluche](/collections/ours-en-peluche).",
        ("Quelle est la différence entre peluche et nounours ?",
         "La peluche désigne tout animal en tissu doux et rembourré ; le nounours, c'est l'ours en peluche en "
         "particulier, le plus ancien et le plus célèbre d'entre eux. Tout nounours est donc une peluche, mais "
         "toutes les peluches ne sont pas des nounours : chats, dinosaures et vaches ont aussi leurs fans."),
        ("D'où vient le mot peluche ?",
         "À l'origine, la peluche est une étoffe à poils longs et doux, tissée pour l'ameublement et les vêtements. "
         "Le mot a ensuite désigné les jouets fabriqués dans ce tissu, jusqu'à devenir le nom de l'animal lui-même. "
         "On parle aujourd'hui de **peluche** pour tout compagnon moelleux, quelle que soit sa matière."),
        ("Quelle peluche offrir à un enfant qui a déjà tout ?",
         "Misez sur l'inattendu : un avocat géant qui fait coussin, une vache highland à la frange en bataille, un "
         "singe aux bras à scratch qui s'accroche partout, ou une **grande peluche** oie toute molle. Un animal qu'il "
         "n'a pas encore, dans un format qui le surprend, fera toujours plus d'effet qu'un énième ourson, et trouvera vite sa place dans le lit."),
    ),
    "bebe": _c(
        "Trouver un cadeau bébé utile et doux : plaid tricoté en coton, lange en mousseline, couverture doudou. Livraison offerte.",
        "Un **cadeau bébé** utile, c'est un objet qu'on attrape tous les jours. Cette page rassemble les textiles "
        "doux qui accompagnent les premiers mois : [plaids bébé](/collections/plaid-bebe) tricotés en 100 % coton, "
        "lange en mousseline imprimé d'oursons et [couvertures doudou](/collections/couverture-doudou) qui se roulent "
        "en doudou ou se déplient en plaid.",
        ("Quels sont les essentiels pour un bébé de 0 à 6 mois ?",
         "Côté textile, trois indispensables reviennent sur toutes les listes : un **lange bébé** pour l'épaule au "
         "moment du rot et les petits soins, un **plaid bébé** pour la poussette et le transat, et un doudou ou une "
         "couverture doudou pour les moments de câlin. Ce sont des cadeaux qu'on est sûr de voir servir, matin et soir, bien au-delà des premières semaines."),
        ("Plaid, lange ou couverture doudou : à quoi sert chacun ?",
         "Le plaid tricoté de 90 x 70 cm couvre les jambes en promenade et habille la chambre. Le lange de 80 x 65 cm, "
         "léger, sert à tout : protège-épaule, petite couverture des jours chauds, carré propre pour poser bébé. La "
         "couverture doudou de 76 x 76 cm fait les deux : roulée, c'est un doudou ; dépliée, un petit plaid."),
        ("Comment composer un cadeau assorti ?",
         "Jouez sur les couleurs : un plaid crème avec la couverture doudou agneau blanc, un plaid rose avec "
         "l'éléphant rose, un plaid bleu avec l'ours bleu. Ajoutez un lange, et vous avez un ensemble cohérent, prêt "
         "à offrir, sans fausse note. D'autres idées dans [nos cadeaux de naissance](/collections/cadeau-naissance)."),
        h2="Les essentiels textiles de bébé",
    ),
}

# Collections par animal (vague 2) : chapo factuel, puis questions ; liens vers la collection mère et une voisine.
PELUCHES = "[toutes nos peluches](/collections/peluche)"

COLLECTIONS.update({
    "peluche-lapin": _c(
        "Choisir une peluche lapin toute douce : petit lapin kawaii, lapin allongé tout mou ou lapin grognon bouclé. Livraison offerte.",
        "Nos **peluches lapin** ont chacune leur caractère. Le lapin kawaii de 16 cm, tout rond, tient dans une petite "
        "main. Le lapin allongé de 35 cm, au poil soyeux, s'étire sur le lit comme pour une sieste au soleil. Le lapin "
        "grognon, en 30 ou 38 cm, cache sous sa moue boudeuse un poil tout bouclé et de longues oreilles souples. Pour "
        "un lapin plus plat, voir [nos doudous lapin](/collections/doudou-lapin).",
        ("Quelle est la signification d'une peluche de lapin ?",
         "Le lapin évoque la douceur, la vivacité et le renouveau du printemps. Offrir un **lapin en peluche**, c'est "
         "souhaiter un bon départ : on le choisit volontiers pour une naissance, un anniversaire ou une rentrée. Ses "
         "longues oreilles en font aussi un compagnon facile à attraper et à emporter."),
        ("Lapin kawaii, allongé ou grognon : lequel choisir ?",
         "Le kawaii pour suivre partout, dans une poche ou un cartable. L'allongé pour dormir, parce qu'il se cale "
         "sous la joue sans rouler du lit. Le grognon pour rire : il plaît aux enfants qui boudent et aux grands qui "
         "se reconnaissent dans sa moue."),
        ("Peut-on offrir un lapin en peluche à un adulte ?",
         "Bien sûr. Le lapin grognon fait un cadeau plein d'humour pour un collègue ou un ami, le lapin allongé un "
         "coussin câlin pour le canapé. Les peluches ne sont plus réservées aux enfants : beaucoup d'adultes en gardent "
         "une sur leur lit. D'autres idées dans " + PELUCHES + "."),
        ('Comment garder une peluche lapin toute douce ?',
         "Brossez de temps en temps le poil bouclé du lapin grognon avec une brosse souple pour lui garder son gonflant, et secouez le lapin allongé pour redonner du volume à son rembourrage. Rangée au sec et à l'abri du soleil direct, une peluche garde longtemps ses couleurs."),
    ),
    "peluche-renard": _c(
        "Offrir une peluche renard kawaii de 16 cm, toute ronde, au poil long et doux : le renard des contes. Livraison offerte.",
        "Notre **peluche renard** est un petit renard kawaii de 16 cm de haut : tout rond, les yeux qui brillent, un "
        "poil long d'une douceur folle et un rembourrage moelleux en fibre. Il tient dans une petite main et se glisse "
        "dans une poche ou un cartable. Il a treize copains dans la même série, dont le [loup](/collections/peluche-loup) "
        "et le [panda roux](/collections/peluche-panda-roux).",
        ("Pourquoi le renard plaît-il tant aux enfants ?",
         "Le renard est le héros rusé des fables, des contes et des albums du soir. Les enfants le connaissent avant "
         "d'en avoir vu un, et ils aiment son côté malin. En **renard en peluche**, il garde son charme roux et perd sa "
         "ruse : il ne reste que la tendresse."),
        ("À qui offrir une peluche renard ?",
         "Aux enfants qui aiment les animaux de la forêt, aux lecteurs de contes, aux amoureux de l'automne. Sa petite "
         "taille en fait aussi un bon cadeau pour accompagner un livre, une rentrée ou un séjour loin de la maison, "
         "glissé dans la valise."),
        ("Comment compléter sa collection kawaii ?",
         "Le renard fait partie d'une série de quatorze animaux de 16 cm : ours, lapin, chat, chien, panda, tigre, "
         "pingouin et bien d'autres. Beaucoup d'enfants commencent par un seul, puis réclament les autres au fil des "
         "occasions. Retrouvez-les dans " + PELUCHES + "."),
        ('Que veut dire kawaii ?',
         'Kawaii est un mot japonais qui signifie « mignon ». Il désigne un style tout en rondeurs, avec de grands yeux et des formes simples, qui donne envie de protéger et de câliner. Notre renard en est un bon exemple : une silhouette ronde, une petite taille, une douceur qui fait fondre.'),
    ),
    "peluche-loup": _c(
        "Offrir une peluche loup gris de 17 cm, au regard doux et au poil frisé : bien loin du grand méchant loup. Livraison offerte.",
        "Notre **peluche loup** est un petit loup gris de 17 cm, assis, au regard doux et au museau tout rond. Son poil "
        "frisé gris et blanc est d'une grande douceur, ses grosses pattes ne demandent qu'à être serrées. Il se glisse "
        "dans les bras, dans le lit ou dans le sac, et devient vite le héros des histoires du soir. Voir aussi notre "
        "[renard kawaii](/collections/peluche-renard).",
        ("Est-ce la peluche loup de la publicité ?",
         "Non. Notre loup gris est un modèle à part, plus petit, au poil frisé gris et blanc. Si vous cherchez la "
         "peluche d'une enseigne vue à la télévision, elle n'est vendue que par cette enseigne. Le nôtre a sa propre "
         "bouille, et il ne demande qu'à être adopté."),
        ("Pourquoi offrir un loup en peluche à un enfant ?",
         "Parce que le loup fait peur dans les contes, et qu'en faire un ami aide à apprivoiser cette peur. Un **loup en "
         "peluche** devient le gardien du lit, celui qui chasse les cauchemars. Les enfants sensibles y trouvent un "
         "allié pour les nuits agitées."),
        ("Quelle place pour un petit loup de 17 cm ?",
         "Sa taille en fait un compagnon de poche : il tient sur l'oreiller, dans un sac à dos ou une valise, et "
         "accompagne les nuits chez les grands-parents. Assez petit pour suivre partout, assez dodu pour être serré. "
         "D'autres animaux dans " + PELUCHES + "."),
        ('Le loup est-il un bon doudou ?',
         "Oui, à condition qu'il soit doux et rassurant, ce qui est le cas de ce petit loup au regard tendre. Il change des ours et des lapins, et il donne à l'enfant un compagnon plus aventurier. Beaucoup de petits le choisissent justement parce qu'il est le loup des histoires, enfin devenu gentil."),
    ),
    "peluche-herisson": _c(
        "Offrir une peluche hérisson toute douce, de 11 à 22 cm, au dos qui ne pique pas. Quatre tailles au choix. Livraison offerte.",
        "Notre **peluche hérisson** est assise sur son derrière, les pattes en avant, avec un ventre beige tout doux et "
        "un dos de piquants... en peluche. Il ne pique pas : son dos à poil long se caresse comme un nuage. Il se choisit "
        "en quatre tailles, 11, 13, 17 ou 22 cm, du porte-bonheur de poche au compagnon de lit. D'autres petites bêtes "
        "dans [notre renard kawaii](/collections/peluche-renard) et " + PELUCHES + ".",
        ("Pourquoi les enfants aiment-ils le hérisson ?",
         "C'est l'animal du jardin qu'on croise un soir d'été, qu'on observe en silence et qui se roule en boule. Il "
         "fascine par ses piquants, et le **hérisson en peluche** offre ce qu'on ne peut pas faire avec le vrai : le "
         "caresser sans se piquer."),
        ("Quelle taille de hérisson offrir ?",
         "En 11 ou 13 cm, il tient dans une main et se glisse dans une trousse ou une poche de manteau. En 17 cm, il "
         "accompagne les jeux. En 22 cm, il devient un vrai compagnon de lit, qu'on serre pour s'endormir."),
        ("Un hérisson pour qui ?",
         "Pour les petits naturalistes, les amoureux du jardin, les lecteurs d'albums où il tient souvent le premier "
         "rôle. Il plaît aussi aux grands : posé sur un bureau, ce petit hérisson tout doux rappelle qu'on peut être "
         "piquant dehors et tendre dedans."),
        ('Le hérisson en peluche convient-il aux tout-petits ?',
         "Son dos ne pique pas : les piquants sont en peluche à poil long, aussi doux que le ventre. Les petites tailles se tiennent bien dans une main d'enfant, et sa position assise le rend stable sur une étagère. Choisissez simplement la taille selon l'usage, de la poche au lit."),
    ),
    "peluche-panda-roux": _c(
        "Offrir une peluche panda roux kawaii de 16 cm, toute ronde, au poil long et doux. Un animal rare à câliner. Livraison offerte.",
        "Notre **peluche panda roux** est un petit panda roux kawaii de 16 cm de haut : tout rond, les yeux qui "
        "brillent, un poil long d'une douceur folle. Il tient pile dans une petite main et se glisse partout, de la "
        "poche au cartable. Il fait partie d'une série de quatorze animaux, aux côtés du [panda](/collections/peluche-panda) "
        "et du [renard](/collections/peluche-renard).",
        ("Qu'est-ce qu'un panda roux ?",
         "Malgré son nom, le panda roux n'est pas un ours comme le panda géant. C'est un petit mammifère des forêts "
         "d'Asie, au pelage roux, à la longue queue annelée et au masque blanc. Il passe beaucoup de temps dans les "
         "arbres et fait craquer tous ceux qui le découvrent."),
        ("Pourquoi choisir un panda roux en peluche ?",
         "Parce qu'il change des classiques. Un **panda roux en peluche** plaît aux enfants curieux, aux fans "
         "d'animation et aux adultes qui aiment les animaux rares. C'est le cadeau qu'on ne retrouve pas en double "
         "chez les cousins."),
        ("Peut-on le collectionner avec les autres ?",
         "Oui : il appartient à la même série kawaii que l'ours, le lapin, le chat ou le pingouin, tous de 16 cm. "
         "Réunis sur une étagère, ils forment une petite ménagerie toute douce. Retrouvez-les dans " + PELUCHES + "."),
        ('À qui offrir un panda roux ?',
         "Aux enfants qui adorent les animaux d'Asie, aux fans de dessins animés où il tient souvent la vedette, et aux adultes qui veulent une petite touche de douceur sur leur bureau. Sa couleur rousse et sa bouille ronde font sourire tout le monde, sans distinction d'âge."),
    ),
    "peluche-vache": _c(
        "Choisir une peluche vache toute douce : vache au grand sourire, vache highland poilue ou vache allongée. Livraison offerte.",
        "Nos **peluches vache** se déclinent en trois familles. La vache au grand sourire, assise sur ses sabots "
        "moelleux, mesure 30 cm et existe en bleu, rose, violet ou noir et blanc. La **vache highland**, 25 cm, a la "
        "frange en bataille et un long poil, en blanc, noir ou roux. La vache allongée, 35 cm, s'étire de tout son long "
        "pour la sieste. Voir aussi [nos peluches cochon](/collections/peluche-cochon), voisines de ferme.",
        ("Qu'est-ce qu'une vache highland ?",
         "La highland est une race de vache venue des Highlands d'Écosse, reconnaissable à son long poil, à sa frange "
         "qui tombe sur les yeux et à ses cornes. Robuste, elle vit dehors toute l'année. Sa bouille ébouriffée en a "
         "fait une star des photos et des peluches."),
        ("Pourquoi une peluche vache plaît-elle autant ?",
         "La vache est l'un des premiers animaux que l'enfant reconnaît et imite, avec un « meuh » dès ses premiers "
         "mots. Elle évoque la campagne, le calme, les vacances. Et ses versions colorées font rire : une vache bleue ou "
         "violette, ça n'existe que pour les câlins."),
        ("Assise, highland ou allongée : laquelle choisir ?",
         "La vache au grand sourire pour la bonne humeur et les couleurs. La highland pour son charme poilu et sa "
         "place sur une étagère autant que dans les bras. L'allongée pour dormir, parce qu'elle se cale sans rouler. "
         "D'autres animaux de la ferme dans " + PELUCHES + "."),
        ('Quelle peluche vache pour un tout petit enfant ?',
         'La vache au grand sourire de 30 cm, assise sur ses sabots moelleux, se tient facilement dans les bras et ne bascule pas. Pour la sieste, la vache allongée de 35 cm se cale contre le corps. La highland, plus décorative avec sa frange, ravira plutôt les enfants un peu plus grands.'),
    ),
})

KAWAII = ("Elle fait partie d'une série de quatorze animaux kawaii de 16 cm : ours, lapin, chat, chien, panda, tigre, "
          "pingouin, renard et bien d'autres, à collectionner au fil des occasions.")

COLLECTIONS.update({
    "peluche-cochon": _c(
        "Choisir une peluche cochon toute douce : petit cochon kawaii de 16 cm ou cochon allongé de 35 cm tout mou. Livraison offerte.",
        "Nos **peluches cochon** existent en deux formats. Le cochon kawaii mesure 16 cm de haut : tout rond, au poil "
        "long d'une douceur folle, il tient dans une petite main. Le cochon allongé mesure 35 cm : au poil soyeux et au "
        "corps tout mou, il s'étire sur le lit pour la sieste et sert volontiers d'oreiller. Ses voisines de ferme sont "
        "[nos peluches vache](/collections/peluche-vache).",
        ("Pourquoi le cochon est-il un animal porte-bonheur ?",
         "Dans plusieurs pays d'Europe, le cochon symbolise l'abondance et la chance : on l'offre pour souhaiter une "
         "bonne année ou une belle réussite. Un **cochon en peluche** reprend ce sens joyeux, avec en plus une bouille "
         "ronde qui fait rire dès qu'on ouvre le paquet."),
        ("Kawaii ou allongé : quel cochon choisir ?",
         "Le kawaii pour suivre partout : poche, cartable, valise. L'allongé pour les câlins du soir, parce qu'il se "
         "cale contre le corps sans rouler du lit. Les deux se complètent bien, l'un pour le jour, l'autre pour la nuit."),
        ("À qui offrir une peluche cochon ?",
         "Aux enfants qui aiment la ferme et les animaux qu'ils y ont vus, à ceux qui adorent les dessins animés où le "
         "cochon tient la vedette, et aux grands qui ont un faible pour cet animal rigolo. C'est un cadeau qui met de "
         "bonne humeur."),
        ("Le cochon fait-il un bon doudou ?",
         "Oui : sa forme ronde se serre facilement, et son air rieur rassure. Le modèle allongé, tout mou, est le plus "
         "adapté pour dormir. D'autres compagnons de sieste dans " + PELUCHES + "."),
    ),
    "peluche-mouton": _c(
        "Offrir une peluche mouton kawaii de 16 cm, toute ronde, au poil long et doux comme un nuage. Livraison offerte.",
        "Notre **peluche mouton** est un petit mouton kawaii de 16 cm de haut : tout rond, les yeux qui brillent, un "
        "poil long d'une douceur folle et un rembourrage moelleux en fibre. " + KAWAII + " Voir aussi le "
        "[cochon](/collections/peluche-cochon), son voisin de ferme.",
        ("Pourquoi compte-t-on les moutons pour s'endormir ?",
         "Compter des moutons qui sautent une barrière est une image ancienne : une tâche simple et répétitive, qui "
         "occupe l'esprit et le détourne des pensées qui empêchent de dormir. Avec un **mouton en peluche**, l'enfant "
         "n'a même plus besoin de compter : il lui suffit de le serrer."),
        ("Le mouton, un compagnon du coucher ?",
         "Tout rond et doux comme un nuage, le mouton s'invite naturellement dans le rituel du soir : la berceuse, "
         "l'histoire, la lumière qui baisse. Sa petite taille lui permet de rester sur l'oreiller sans encombrer."),
        ("À qui offrir un petit mouton ?",
         "Aux enfants qui ont du mal à s'endormir, aux amoureux de la campagne, à ceux qui partent dormir chez les "
         "grands-parents. Glissé dans une valise, il rappelle la maison, son odeur et ses habitudes, et rend la première nuit ailleurs beaucoup plus douce."),
        ("Comment l'associer à d'autres cadeaux ?",
         "Avec un livre du soir, un plaid bébé ou un doudou plat, il compose un cadeau cohérent autour du sommeil. "
         "Retrouvez d'autres idées dans " + PELUCHES + "."),
    ),
    "peluche-poussin": _c(
        "Offrir une peluche poussin kawaii de 16 cm, toute ronde, au poil long et doux. Un rayon de soleil à serrer. Livraison offerte.",
        "Notre **peluche poussin** est un petit poussin kawaii de 16 cm de haut : tout rond, les yeux qui brillent, un "
        "poil long d'une douceur folle. Il tient pile dans une petite main et se glisse partout. " + KAWAII + " Voir "
        "aussi le [pingouin](/collections/peluche-pingouin), autre oiseau de la série.",
        ("Que symbolise le poussin ?",
         "Le poussin, c'est la vie qui commence : il évoque la naissance, le printemps et les nouveaux départs. Un "
         "**poussin en peluche** a donc toute sa place dans un cadeau de naissance, pour fêter le printemps ou "
         "accueillir un petit frère ou une petite sœur."),
        ("Pourquoi offrir un petit poussin ?",
         "Parce qu'il fait sourire dès qu'on ouvre le paquet. Tout rond, il illumine une étagère et se repère vite "
         "dans un lit. Sa petite taille en fait un cadeau facile à glisser avec un autre."),
        ("Un poussin pour quel âge ?",
         "Pour tous les âges : les tout-petits le serrent, les plus grands le collectionnent avec les autres animaux de "
         "la série, les adultes le posent sur un bureau. C'est un petit plaisir sans occasion, qu'on offre juste pour dire qu'on a pensé à quelqu'un, et qui trouve toujours sa place."),
        ("Comment l'offrir pour une naissance ?",
         "Associez-le à un doudou plat ou à un plaid bébé : le poussin apporte la touche de gaieté. D'autres idées "
         "dans [nos cadeaux de naissance](/collections/cadeau-naissance) et " + PELUCHES + "."),
    ),
    "peluche-lion": _c(
        "Offrir une peluche lion allongée de 35 cm, toute molle, au poil soyeux : le roi des câlins. Livraison offerte.",
        "Notre **peluche lion** est un lion allongé de 35 cm : il s'étire de tout son long sur le lit, les pattes en "
        "avant, comme un animal qui fait la sieste au soleil. Son poil soyeux et son corps tout mou se lovent dans les "
        "bras. Il accompagne la sieste, l'histoire du soir et les longues nuits. Il partage ce format avec "
        "[l'éléphant](/collections/peluche-elephant) et la [vache](/collections/peluche-vache).",
        ("Quelle est la symbolique des lions ?",
         "Le lion symbolise le courage, la force et la protection : il est le roi des animaux dans les contes et les "
         "fables. Offrir un **lion en peluche**, c'est offrir un gardien, un compagnon qui aide à se sentir fort et à "
         "affronter le noir."),
        ("Pourquoi un lion allongé ?",
         "Allongé, il se cale sous la joue, contre le ventre ou entre les bras sans jamais gêner. Son corps mou épouse "
         "les mouvements de l'enfant pendant la nuit, là où une peluche assise roule et tombe du lit."),
        ("À qui offrir une peluche lion ?",
         "Aux enfants qui ont besoin de se sentir protégés, à ceux qui aiment la savane et les grands félins, et aux "
         "familles qui veulent un compagnon de sieste au caractère bien trempé, mais au corps tout mou, qu'on serre sans retenue."),
        ("Le lion, un bon cadeau pour un anniversaire ?",
         "Oui, surtout pour un enfant qui grandit et veut se sentir grand. Le lion dit « tu es courageux », et c'est un message qu'un enfant aime entendre. D'autres "
         "fauves et animaux de la savane dans " + PELUCHES + "."),
    ),
    "peluche-elephant": _c(
        "Choisir une peluche éléphant toute douce : petit éléphant kawaii de 16 cm ou éléphant allongé de 35 cm. Livraison offerte.",
        "Nos **peluches éléphant** existent en deux formats. L'éléphant kawaii mesure 16 cm de haut : tout rond, au poil "
        "long d'une douceur folle, il tient dans une petite main. L'éléphant allongé mesure 35 cm : au poil soyeux et "
        "au corps tout mou, il s'étire sur le lit et sert d'oreiller. Pour un éléphant plat à rouler, voir "
        "[nos couvertures doudou](/collections/couverture-doudou).",
        ("Que symbolise l'éléphant ?",
         "L'éléphant symbolise la sagesse, la mémoire et la protection de la famille : dans la nature, le troupeau "
         "veille sur les petits. Offrir un **éléphant en peluche**, c'est offrir un compagnon bienveillant, qui « "
         "n'oublie jamais » les câlins."),
        ("Kawaii ou allongé : quel éléphant choisir ?",
         "Le kawaii pour emporter partout, du cartable à la valise. L'allongé pour dormir, parce qu'il se cale contre "
         "le corps sans rouler. Les deux font de beaux cadeaux, l'un pour le jeu, l'autre pour la nuit."),
        ("Pourquoi les tout-petits aiment-ils l'éléphant ?",
         "Sa trompe et ses grandes oreilles le rendent reconnaissable entre tous, et il fait partie des premiers "
         "animaux des imagiers. Sa silhouette ronde est rassurante, sa taille de géant le rend fascinant, et sa lenteur tranquille apaise les enfants agités."),
        ("Comment offrir un éléphant pour une naissance ?",
         "Associez la couverture doudou éléphant rose ou taupe à un petit éléphant kawaii : un ensemble assorti, du "
         "berceau à l'étagère. L'éléphant se prête bien aux cadeaux assortis : sa silhouette se reconnaît d'un objet à "
         "l'autre, et l'enfant retrouve le même ami partout. D'autres idées dans " + PELUCHES + "."),
    ),
    "peluche-tigre": _c(
        "Offrir une peluche tigre kawaii de 16 cm, toute ronde et rayée, au poil long et doux : un fauve qui rassure. Livraison offerte.",
        "Notre **peluche tigre** est un petit tigre kawaii de 16 cm de haut : tout rond, rayé, les yeux qui brillent, au "
        "poil long d'une douceur folle. Il tient dans une petite main et se glisse dans une poche. " + KAWAII.replace("Elle fait", "Il fait")
        + " Voir aussi le [lion](/collections/peluche-lion), autre grand félin.",
        ("Quel est le symbolisme du tigre ?",
         "Le tigre symbolise la force, le courage et la protection. Dans de nombreuses cultures d'Asie, il éloigne les "
         "mauvais esprits. Un **tigre en peluche** reprend ce rôle de gardien : il veille sur l'enfant et lui donne du "
         "courage."),
        ("Pourquoi offrir un petit tigre ?",
         "Il plaît aux enfants qui veulent se sentir forts : ils l'emportent à l'école, chez le médecin ou pour une "
         "première nuit ailleurs, pour se donner du courage. Sa petite taille permet de le garder toujours sur soi, au fond d'une poche ou d'un cartable."),
        ("Un fauve qui ne fait pas peur ?",
         "Ses rayures lui donnent l'allure d'un grand, sa bouille ronde celle d'un doudou. C'est ce mélange qui le rend "
         "si attachant : il impressionne les copains, et il rassure son propriétaire, surtout le soir quand la lumière s'éteint."),
        ("Avec quels autres animaux le collectionner ?",
         "Avec le panda, le panda roux ou le renard, il forme une petite bande d'animaux sauvages tout ronds. "
         "Retrouvez la série complète dans " + PELUCHES + "."),
    ),
    "peluche-panda": _c(
        "Offrir une peluche panda kawaii de 16 cm, toute ronde, au poil long et doux : la star des animaux kawaii. Livraison offerte.",
        "Notre **peluche panda** est un petit panda kawaii de 16 cm de haut : tout rond, en noir et blanc, les yeux qui "
        "brillent, au poil long d'une douceur folle. Il tient pile dans une petite main. " + KAWAII.replace("Elle fait", "Il fait")
        + " Voir aussi le [panda roux](/collections/peluche-panda-roux), son cousin roux.",
        ("Pourquoi le panda est-il si populaire ?",
         "Avec sa silhouette ronde et ses taches noires autour des yeux, le panda géant est l'un des animaux les plus "
         "aimés au monde. Il est devenu un symbole de la protection de la nature, et l'icône du style kawaii. Un "
         "**panda en peluche** plaît donc à tous les âges."),
        ("Que mange un panda ?",
         "Dans la nature, le panda géant se nourrit presque uniquement de bambou, qu'il mâche pendant de longues "
         "heures chaque jour. Une anecdote qui amuse les enfants, et qui fait de lui le champion de la sieste et du "
         "grignotage."),
        ("À qui offrir un petit panda ?",
         "Aux tout-petits comme aux adolescents, qui l'accrochent à leur sac ou l'installent sur leur bureau. C'est un "
         "cadeau qu'on peut offrir sans connaître les goûts de l'enfant : le panda fait l'unanimité, chez les filles comme chez les garçons, et même chez les parents."),
        ("Comment compléter la série ?",
         "Le panda est souvent le premier d'une collection : viennent ensuite le panda roux, le tigre ou le pingouin. "
         "Toute la série est dans " + PELUCHES + "."),
    ),
    "peluche-singe": _c(
        "Choisir une peluche singe de 70 cm à longs bras et mains à scratch : brun, orange, rose ou rouge. Livraison offerte.",
        "Nos **peluches singe** ont une bouille rieuse, une longue queue et surtout des bras immenses : 70 cm de long, "
        "bras compris. Leurs mains se referment par un scratch : elles s'accrochent au cou, à une branche de lit ou à "
        "la poussette, se suspendent et font le clown. Quatre coloris : brun, orange, rose et rouge. D'autres grandes "
        "peluches dans [nos dinosaures](/collections/peluche-dinosaure) et " + PELUCHES + ".",
        ("Quelle est la symbolique du singe ?",
         "Le singe symbolise l'intelligence, la malice et la joie de vivre. Il est le farceur des contes et des dessins "
         "animés. Un **singe en peluche** apporte cette énergie dans la chambre : il invite au jeu et au rire."),
        ("À quoi servent les mains à scratch ?",
         "Elles permettent au singe de s'accrocher partout : autour du cou comme une écharpe, à un montant de lit, au "
         "dossier d'une chaise. L'enfant invente ses jeux, le suspend, le fait grimper. C'est une **grande peluche** "
         "qui bouge avec lui."),
        ("Quel coloris de singe choisir ?",
         "Le brun pour un singe proche de la nature, l'orange pour l'énergie, le rose pour la tendresse, le rouge pour "
         "se faire remarquer. Tous ont la même taille et les mêmes bras à scratch : seul le caractère change."),
        ("À qui offrir un grand singe ?",
         "Aux enfants qui aiment bouger, grimper et faire rire, aux fans de jungle, et aux ados qui en font une "
         "mascotte de chambre. Un cadeau joyeux pour un anniversaire ou des vacances, qui transforme n'importe quelle chambre en terrain d'aventure."),
    ),
})

COLLECTIONS.update({
    "peluche-girafe": _c(
        "Offrir une peluche girafe de 20 ou 30 cm, toute tachetée, debout sur ses quatre pattes. Livraison offerte.",
        "Notre **peluche girafe** a un long cou, de petites cornes, une crinière brune et des taches orange partout. "
        "Elle se tient debout sur ses quatre pattes et regarde avec ses grands yeux, en 20 ou 30 cm : assez petite pour "
        "une étagère ou une table de nuit, assez grande pour les jeux de savane. Voir aussi [nos peluches "
        "éléphant](/collections/peluche-elephant) et [lion](/collections/peluche-lion), ses voisins d'Afrique.",
        ("Comment s'appelle le bébé de la girafe ?",
         "Le petit de la girafe s'appelle le girafon. À sa naissance, il mesure déjà près de deux mètres et tient "
         "debout en moins d'une heure. Une anecdote qui émerveille les enfants, et qui donne envie de tout savoir sur "
         "cet animal hors norme."),
        ("Quelle est la symbolique de la girafe ?",
         "Avec son long cou, la girafe voit plus loin que les autres : elle symbolise la curiosité, la clairvoyance et "
         "la douceur, car c'est un animal paisible. Offrir une **girafe en peluche**, c'est souhaiter à l'enfant de "
         "regarder loin et de grandir sereinement."),
        ("Debout, ça change quoi ?",
         "Une peluche debout se pose et tient en place : elle décore une étagère, se range parmi les figurines d'un jeu "
         "de safari, veille près du lit. C'est autant un objet de décoration qu'un compagnon de jeu, ce qui plaît "
         "aux enfants qui mettent en scène leurs animaux."),
        ("À qui offrir une peluche girafe ?",
         "Aux amoureux de l'Afrique et des animaux de la savane, aux enfants qui posent mille questions, et à ceux qui "
         "décorent leur chambre sur le thème du voyage. Un cadeau joyeux pour tous les âges. D'autres animaux dans "
         + PELUCHES + "."),
    ),
    "peluche-pingouin": _c(
        "Offrir une peluche pingouin kawaii de 16 cm, toute ronde, au poil long et doux : un câlin venu du froid. Livraison offerte.",
        "Notre **peluche pingouin** est un petit pingouin kawaii de 16 cm de haut : tout rond, les yeux qui brillent, au "
        "poil long d'une douceur folle et au rembourrage moelleux. Il tient pile dans une petite main et se glisse dans "
        "une poche ou un cartable. Il fait partie d'une série de quatorze animaux, avec le [phoque](/collections/peluche-phoque) "
        "et le [poussin](/collections/peluche-poussin) pour compagnons à plumes et à nageoires.",
        ("Le pingouin existe-t-il encore ?",
         "Oui, le petit pingouin vit toujours dans l'Atlantique Nord, y compris sur quelques côtes de France. C'est "
         "son grand cousin, le grand pingouin, qui a disparu au dix-neuvième siècle. On le confond souvent avec le "
         "manchot, qui vit dans l'hémisphère sud et ne vole pas, alors que le pingouin vole."),
        ("Comment s'appelle le bébé d'un pingouin ?",
         "Comme celui de la poule, le petit du pingouin s'appelle un poussin. Une réponse qui fait toujours sourire "
         "les enfants, et qui rappelle que notre **pingouin en peluche** a, lui aussi, un petit air de poussin tout "
         "rond."),
        ("Pourquoi offrir un petit pingouin ?",
         "Parce qu'il réchauffe tous ceux qui le serrent. Sa silhouette ronde en fait l'un des préférés de la série : "
         "un cadeau parfait pour l'hiver, une fin d'année scolaire ou une simple envie de faire plaisir, à glisser "
         "dans une chaussette ou une valise."),
        ("Peut-on le collectionner ?",
         "Oui : il appartient à la même série que l'ours, le lapin, le panda ou le renard, tous de 16 cm. Réunis, ils "
         "forment une petite ménagerie toute douce sur une étagère. Toute la série est dans " + PELUCHES + "."),
    ),
    "peluche-phoque": _c(
        "Choisir une peluche phoque toute ronde de 40 cm, au poil long et duveteux : blanc, bleu ou brun. Livraison offerte.",
        "Nos **peluches phoque** ont les yeux fermés et le museau tout rond : elles ont l'air de faire le plus beau rêve "
        "du monde. Avec leurs 40 cm et leur poil long et duveteux, elles se serrent comme un oreiller, pour la sieste "
        "et pour la nuit. Trois coloris : blanc, bleu et brun. Autres animaux marins : [notre requin](/collections/peluche-requin) "
        "et [notre loutre](/collections/peluche-loutre).",
        ("Pourquoi un phoque aux yeux fermés ?",
         "Ses yeux clos invitent au calme : le phoque dort, et donne envie de faire comme lui. C'est une **peluche "
         "phoque** pensée pour ralentir, idéale pour les enfants qui ont du mal à se poser le soir et pour les adultes "
         "qui cherchent un coussin câlin."),
        ("Le phoque peut-il servir d'oreiller ?",
         "Oui : sa forme toute ronde et son poil duveteux en font un oreiller de sieste parfait, sur le canapé, en "
         "voiture ou en vacances. Avec ses 40 cm, il se cale sous la tête ou se serre contre le ventre, et il ne "
         "glisse pas."),
        ("Quel coloris de phoque choisir ?",
         "Le blanc rappelle les bébés phoques sur la banquise et s'accorde avec les chambres claires. Le bleu évoque "
         "l'océan et apaise. Le brun, plus naturel, se marie avec le bois et les tons terre. Les trois ont la même "
         "douceur et la même taille."),
        ("À qui offrir un phoque en peluche ?",
         "Aux amoureux de la mer et des animaux marins, aux enfants qui aiment dormir en serrant quelque chose de rond, "
         "aux grands qui veulent un coussin tout doux. Un cadeau apaisant pour tous les âges, à retrouver aussi dans "
         + PELUCHES + "."),
    ),
    "peluche-requin": _c(
        "Offrir une grande peluche requin de 40 ou 58 cm, ventre blanc moelleux, à l'unité ou en lot de deux. Livraison offerte.",
        "Notre **peluche requin** a la nageoire fière, le ventre blanc et une rangée de petites dents en tissu : de loin, "
        "il impressionne ; de près, c'est le plus câlin des requins. En 40 ou 58 cm, il a la taille d'un vrai "
        "traversin, et il existe aussi en lot de deux en 40 cm. Autres animaux marins : [nos phoques](/collections/peluche-phoque) "
        "et [notre loutre](/collections/peluche-loutre).",
        ("Pourquoi le requin en peluche est-il si populaire ?",
         "Parce qu'il joue sur le contraste : un prédateur redouté devenu doudou géant. Les enfants adorent apprivoiser "
         "ce qui fait peur, et les ados comme les adultes en ont fait une mascotte, jusque sur les réseaux sociaux. Le "
         "**requin en peluche** est devenu un compagnon culte."),
        ("40 ou 58 cm : quelle taille choisir ?",
         "En 40 cm, il se serre dans les bras et se glisse dans le lit. En 58 cm, il devient un vrai traversin, à poser "
         "sur le canapé ou à caler contre soi pour regarder un film. Le lot de deux en 40 cm permet d'en offrir un à "
         "chaque enfant, sans dispute."),
        ("Un requin pour quel âge ?",
         "Pour tous : les petits aiment le serrer, les plus grands l'emmènent en voyage, les adultes s'en servent de "
         "coussin. C'est l'une des rares peluches qui traversent les âges sans paraître enfantine."),
        ("Les dents font-elles peur ?",
         "Non : elles sont en tissu, toutes douces, et la bouche du requin ressemble plus à un sourire qu'à une menace. "
         "C'est justement ce qui fait son charme : un air de dur, un cœur tout mou. Voir aussi " + PELUCHES + "."),
    ),
    "peluche-loutre": _c(
        "Offrir une peluche loutre kawaii de 16 cm, toute ronde, au poil long et doux : un animal joueur à câliner. Livraison offerte.",
        "Notre **peluche loutre** est une petite loutre kawaii de 16 cm de haut : toute ronde, les yeux qui brillent, au "
        "poil long d'une douceur folle. Elle tient pile dans une petite main et se glisse dans une poche ou un "
        "cartable. Elle fait partie d'une série de quatorze animaux. Autres amis de l'eau : [nos phoques](/collections/peluche-phoque) "
        "et [notre requin](/collections/peluche-requin).",
        ("Est-ce légal d'avoir une loutre ?",
         "En France, la loutre d'Europe est une espèce protégée : on ne peut ni la capturer ni la garder chez soi. La "
         "seule loutre qu'on peut adopter sans enfreindre la loi, c'est une **loutre en peluche**. Et celle-ci ne "
         "demande ni rivière ni poisson, juste des câlins."),
        ("Pourquoi la loutre fait-elle craquer ?",
         "Joueuse, curieuse, souvent vue en train de flotter sur le dos ou de se tenir la main avec ses congénères, la "
         "loutre est devenue l'une des stars des vidéos animalières. Sa bouille ronde en peluche reprend tout ce "
         "charme, en version toute douce et sans une goutte d'eau."),
        ("À qui offrir une petite loutre ?",
         "Aux enfants curieux, aux amoureux des rivières et de la mer, aux grands qui aiment les animaux originaux. "
         "C'est une peluche qui change des classiques, à offrir à ceux qui ont déjà un ours et un lapin, et qui aiment qu'on les surprenne avec un animal moins attendu."),
        ("Peut-on la collectionner avec les autres ?",
         "Oui : elle appartient à la même série que l'ours, le panda, le pingouin ou le renard, tous de 16 cm. "
         "Retrouvez-les dans " + PELUCHES + "."),
    ),
    "peluche-chat": _c(
        "Choisir une peluche chat toute douce : chat couché de 25 cm, chat noir tout rond ou petit chat kawaii. Livraison offerte.",
        "Nos **peluches chat** se déclinent en trois familles. Les chats couchés de 25 cm, gris, siamois ou tricolore, "
        "ont les oreilles un peu en arrière et la queue relevée, prêts pour la sieste. Le chat noir tout rond, aux "
        "grands yeux dorés, existe en 9, 15 ou 25 cm, avec des oreilles noires ou violettes. Et le chat kawaii de 16 cm "
        "tient dans une petite main. Voir aussi [nos peluches chien](/collections/peluche-chien).",
        ("Pourquoi offrir un chat en peluche ?",
         "Beaucoup d'enfants réclament un chat bien avant que la maison soit prête à l'accueillir. Un **chat en "
         "peluche** leur en donne un tout de suite, qui ne griffe pas et ne demande pas de litière. Il console aussi "
         "ceux qui ont dû dire au revoir à leur animal."),
        ("Quel chat choisir selon l'usage ?",
         "Le chat couché pour la sieste et la décoration, posé au pied du lit ou sur un coussin. Le chat noir tout rond "
         "pour le choix de taille, du porte-bonheur de 9 cm au câlin de 25 cm. Le chat kawaii pour suivre partout, "
         "dans une poche ou un cartable."),
        ("Le chat noir porte-t-il malheur ?",
         "C'est une vieille superstition, mais dans de nombreux pays, le chat noir porte au contraire bonheur. Le nôtre, "
         "tout rond et aux yeux dorés, n'a qu'un pouvoir : donner envie de le serrer. Il plaît aux enfants comme aux "
         "adultes amoureux des chats."),
        ("Un chat pour les grands aussi ?",
         "Oui : posé sur un bureau, un lit ou une étagère, un chat en peluche apporte de la douceur à tout âge. Le "
         "siamois et le tricolore, très réalistes, plaisent particulièrement aux adultes. D'autres idées dans " + PELUCHES + "."),
    ),
    "peluche-chien": _c(
        "Choisir une peluche chien toute douce : westie allongé de 42 cm au poil bouclé ou petit chien kawaii de 16 cm. Livraison offerte.",
        "Nos **peluches chien** existent en deux formats. Le westie allongé mesure 42 cm : truffe noire, oreilles roses "
        "dressées et poil blanc tout bouclé, il a l'air de vous attendre sur le tapis. Le chien kawaii mesure 16 cm de "
        "haut : tout rond, au poil long d'une douceur folle, il tient dans une petite main. Voir aussi "
        "[nos peluches chat](/collections/peluche-chat), ses éternels rivaux.",
        ("Pourquoi offrir un chien en peluche ?",
         "Les enfants qui rêvent d'un chien le réclament parfois pendant des années. Un **chien en peluche** leur en "
         "offre un tout de suite, sans promenade sous la pluie. Il devient le meilleur ami de la maison, celui qu'on "
         "promène dans le jardin et qu'on couche à côté de soi."),
        ("Westie ou kawaii : lequel choisir ?",
         "Le westie pour une présence : avec ses 42 cm, il occupe le pied du lit ou le canapé et se serre comme un vrai "
         "chien. Le kawaii pour suivre partout, dans une poche, une valise ou un cartable, et rassurer loin de la "
         "maison."),
        ("Un chien en peluche peut-il consoler ?",
         "Oui. Pour un enfant qui a perdu son animal, ou qui part dormir ailleurs pour la première fois, un chien en "
         "peluche est un compagnon fidèle et rassurant. Il ne remplace rien, mais il accompagne."),
        ("À qui offrir un westie ?",
         "Aux amoureux des chiens, aux enfants qui attendent le leur, aux adultes qui ont un westie à la maison et "
         "aimeraient le retrouver en version câline. Un cadeau qui touche à tout âge. D'autres animaux dans " + PELUCHES + "."),
    ),
    "peluche-dinosaure": _c(
        "Choisir une peluche dinosaure toute douce : T-rex de 40 à 100 cm, dinos tout ronds ou tout doux de 30 cm. Livraison offerte.",
        "Nos **peluches dinosaure** forment trois familles. Les dinos tout doux de 30 cm, au poil long et brodés sur le "
        "flanc : brachiosaure, stégosaure, T-rex et tricératops. Les dinos tout ronds en 30 ou 50 cm, au gros ventre "
        "moelleux : brontosaure, ptérodactyle, stégosaure, T-rex et tricératops. Et le grand **T-rex en peluche**, en 40, "
        "55, 70 ou 100 cm, gris ou vert. Pour d'autres grandes peluches, voir [nos singes](/collections/peluche-singe) "
        "et " + PELUCHES + ".",
        ("Pourquoi les enfants adorent-ils les dinosaures ?",
         "Les dinosaures sont immenses, mystérieux et disparus : de quoi nourrir l'imagination pendant des années. Les "
         "enfants apprennent leurs noms compliqués avec fierté et les collectionnent. Une **peluche dinosaure** leur "
         "permet de serrer contre eux ces géants qui les fascinent."),
        ("Quel dinosaure choisir ?",
         "Le T-rex pour les amateurs de grands chefs, le tricératops pour les protecteurs, le brachiosaure pour les "
         "amoureux des géants paisibles, le stégosaure pour sa crête reconnaissable, le ptérodactyle pour ceux qui "
         "rêvent de voler. Chaque espèce a sa personnalité : laissez l'enfant choisir la sienne."),
        ("Quelle taille de T-rex offrir ?",
         "En 40 cm, il se glisse dans le lit pour la nuit. En 55 ou 70 cm, il devient un compagnon de jeu qu'on traîne "
         "partout. En 100 cm, c'est un géant qui trône dans la chambre et sert de fauteuil : un cadeau que l'enfant "
         "n'oublie pas."),
        ("Un dinosaure peut-il servir de doudou ?",
         "Oui : les dinos tout doux de 30 cm, au poil long, sont pensés pour les câlins du soir, et les dinos tout "
         "ronds deviennent de vrais coussins. Un dinosaure en peluche rassure les enfants qui veulent un compagnon "
         "fort, mais tendre au moment de s'endormir."),
    ),
    "couverture-doudou": _c(
        "Choisir une couverture doudou de 76 x 76 cm au toucher velours : doudou roulé, plaid déplié. Cinq animaux. Livraison offerte.",
        "La **couverture doudou** réunit deux câlins en un : une tête d'animal en peluche à serrer, et un grand carré "
        "de 76 x 76 cm en polyester au toucher velours. Roulée, c'est un doudou ; dépliée, un petit plaid pour la "
        "poussette, le transat ou le canapé. Cinq animaux au choix : agneau blanc, éléphant rose, éléphant taupe, lapin "
        "gris et ours bleu. Voir aussi [nos plaids bébé](/collections/plaid-bebe) et [notre univers bébé](/collections/bebe).",
        ("Où trouver une couverture en peluche ?",
         "Ici : nos cinq couvertures doudou associent une tête d'animal en peluche à un grand carré velours. Elles se "
         "distinguent d'une simple couverture par leur double usage, doudou et plaid, ce qui en fait un **cadeau de "
         "naissance** apprécié des parents."),
        ("Quelle est la couverture la plus douce ?",
         "La douceur tient à la matière et au toucher. Notre polyester au toucher velours est très doux sous la joue "
         "et ne gratte pas. Pour une maille plus naturelle, le plaid tricoté en 100 % coton offre une autre douceur, "
         "plus légère et aérée."),
        ("Couverture doudou ou plaid : quelle différence ?",
         "Le plaid couvre ; la couverture doudou couvre et console. Sa tête d'animal donne à l'enfant un repère à "
         "attraper, et elle se roule en doudou pour les déplacements. Le plaid, lui, reste un textile à poser sur les "
         "jambes ou à plier au pied du lit."),
        ("Quel animal choisir ?",
         "L'agneau blanc pour la douceur intemporelle, l'éléphant rose pour la tendresse, l'éléphant taupe pour une "
         "teinte neutre, le lapin gris pour le classique, l'ours bleu pour la fraîcheur. Chacun peut s'accorder avec "
         "un plaid ou un doudou de la même couleur."),
    ),
    "plaid-bebe": _c(
        "Choisir un plaid bébé tricoté en 100 % coton, 90 x 70 cm, maille ajourée et bord picot : cinq coloris doux. Livraison offerte.",
        "Notre **plaid bébé** est tricoté en **100 % coton**, avec de petits jours ajourés et un bord picot tout autour. "
        "Il mesure 90 x 70 cm et existe en cinq coloris : beige, bleu, crème, rose et vert sauge. Il se pose sur les "
        "jambes dans la poussette, se plie dans le sac à langer et habille le transat ou le canapé. Voir aussi "
        "[nos couvertures doudou](/collections/couverture-doudou) et [notre univers bébé](/collections/bebe).",
        ("Quelle taille de plaid pour bébé ?",
         "Un plaid bébé doit couvrir l'enfant dans la poussette ou le transat sans traîner par terre. Avec ses 90 x 70 "
         "cm, le nôtre couvre les jambes en promenade, se plie en deux dans un sac à langer et reste utile quand "
         "l'enfant grandit, sur le canapé ou au pied du lit."),
        ("Quel tissu pour une couverture bébé ?",
         "Le coton est une valeur sûre : naturel, doux, respirant, il ne tient pas trop chaud. Tricoté en maille "
         "ajourée, il laisse passer l'air tout en apportant une couche de douceur. C'est la matière de notre **plaid "
         "tricoté**, pensée pour les promenades et les moments d'éveil."),
        ("Pourquoi gigoteuse et pas couverture ?",
         "Pour la nuit, les recommandations de sécurité préconisent la gigoteuse plutôt qu'une couverture dans le lit "
         "de bébé : elle le garde au chaud sans risque de recouvrir son visage. Le plaid sert aux moments d'éveil, sous "
         "le regard d'un adulte : poussette, transat, tapis d'éveil, câlin sur le canapé."),
        ("Quel coloris de plaid choisir ?",
         "Le beige et le crème vont avec tout et se transmettent d'un enfant à l'autre. Le rose et le bleu font de "
         "beaux cadeaux assortis à une couverture doudou. Le vert sauge, très actuel, convient à toutes les chambres "
         "modernes."),
    ),
    "lange-bebe": _c(
        "Choisir un lange bébé en mousseline imprimée d'oursons, 80 x 65 cm, bord à franges : léger et utile chaque jour. Livraison offerte.",
        "Notre **lange bébé** est un grand carré de **mousseline** coton et polyester, imprimé d'oursons et bordé de "
        "franges. Il mesure 80 x 65 cm, se plie dans un sac et sert à mille choses : protège-épaule au moment du rot, "
        "petite couverture des jours chauds, carré propre pour poser bébé. Il fait aussi partie du "
        "[trio naissance](/collections/coffret-naissance). Voir [notre univers bébé](/collections/bebe).",
        ("Combien de langes faut-il pour un bébé ?",
         "Les jeunes parents en utilisent souvent plusieurs par jour : un sur l'épaule, un dans le sac, un en réserve. "
         "Avoir quelques langes d'avance évite de courir après le dernier propre. C'est pour cela que le lange est un "
         "cadeau qu'on ne reçoit jamais en trop."),
        ("Qu'est-ce que la mousseline ?",
         "La mousseline est un tissu fin, léger et souple, au tissage aéré. Elle sèche vite, se plie en tout petit et "
         "devient plus douce au fil des lavages. C'est la matière idéale pour un lange, qu'on attrape et qu'on salit "
         "plusieurs fois par jour."),
        ("Lange ou doudou plat : quelle différence ?",
         "Le lange est un textile utilitaire, assez grand pour couvrir l'épaule ou poser bébé. Le doudou plat est plus "
         "petit et porte une tête d'animal : c'est un compagnon, pas un accessoire. Les deux se complètent très bien "
         "dans un cadeau de naissance."),
        ("Pourquoi offrir un lange imprimé ?",
         "Parce qu'un lange joli sort du sac sans complexe, en promenade comme chez les amis. Ses oursons et ses franges "
         "lui donnent un air soigné, et il se marie avec le doudou plat aux têtes d'ours pour un ensemble assorti."),
    ),
})
