"""Collections Calinuage : une page par groupe de requetes (volumes Ubersuggest FR, 12/10/2026)."""
ORDRE = ["peluche", "tous", "perso", "lapin", "ours", "plat", "cadeau", "garcon"]
CATS = {
    "peluche": {
        "nom": "CollectionPelucheV2", "url": "/collections/peluche", "tab": "Toutes les peluches", "court": "Peluches",
        "h1": "Peluches toutes douces, à câliner et à offrir",
        "sous": "Chats, vaches, phoques, dinosaures : des peluches si douces qu'on ne peut plus les lâcher. Livraison offerte.",
        "filtre": "p.type === 'peluche'",
        "title": "Peluche toute douce à offrir, de 9 à 100 cm | Calinuage",
        "meta": "Peluche chat, vache, phoque, requin ou dinosaure : des peluches toutes douces de 9 à 100 cm. Le cadeau qui fait fondre. Livraison offerte.",
        "h2": "Bien choisir sa peluche",
        "texte": [
            "Une peluche, c'est souvent le premier confident : on la serre le soir, on l'emmène en vacances, on lui raconte ses secrets. Chez Calinuage, chaque peluche est choisie pour sa douceur et pour sa bouille, celle qui donne envie de la prendre dans les bras.",
            "Petite peluche à glisser dans la poche, peluche allongée pour la sieste ou grand dinosaure qui veille sur la chambre : choisissez la taille selon les câlins qu'elle va recevoir.",
        ],
        "faq": [
            ("Comment choisir la bonne taille ?", "Les petites peluches, de 9 à 17 cm, suivent partout : poche, sac, cartable. Les moyennes, de 25 à 42 cm, sont parfaites pour les câlins du soir. Les grandes, jusqu'à 100 cm, deviennent les reines de la chambre."),
            ("Puis-je l'envoyer directement à la personne qui la reçoit ?", "Oui : indiquez simplement son adresse de livraison au moment de la commande."),
            ("Puis-je la retourner ?", "Oui, vous avez 14 jours pour changer d'avis."),
        ],
    },
    "tous": {
        "nom": "CollectionV2", "url": "/collections/doudou", "tab": "Tous les doudous", "court": "Doudou bébé",
        "h1": "Doudou bébé, tous nos doudous",
        "sous": "Doudous plats et peluches tout doux, à serrer très fort et à emporter partout.",
        "filtre": "true",
        "title": "Doudou bébé : des doudous tout doux à câliner | Calinuage",
        "meta": "Doudou bébé, doudou lapin, ours en peluche : des doudous tout doux, choisis pour les câlins du soir. Prévu en double. Livraison offerte.",
        "h2": "Bien choisir un doudou pour bébé",
        "texte": [
            "Un doudou accompagne bébé dès les premiers mois : il se serre, se traîne, se mâchouille et passe à la machine. Chez Calinuage, chaque doudou est choisi pour sa douceur et pour sa bouille.",
            "Doudou plat léger pour les premiers câlins, doudou lapin ou ourson à serrer pour s'endormir : choisissez celui qui tient bien dans ses mains. Et pensez à son jumeau : le même doudou en double, un pour la maison, un pour la crèche.",
        ],
        "faq": [
            ("Pourquoi prendre son doudou en double ?", "Le jour où il se perd, ou le jour de la lessive, son jumeau prend le relais. Les deux arrivent ensemble, dans le même colis."),
        ],
    },
    "perso": {
        "nom": "CollectionPersoV2", "url": "/collections/doudou-personnalise", "tab": "Doudou personnalisé", "court": "Doudou personnalisé",
        "h1": "Doudou personnalisé au prénom",
        "sous": "Un doudou plat en gaze, brodé au prénom de bébé : une oie toute ronde, en seize coloris. Le cadeau qui n'appartient qu'à lui.",
        "filtre": "p.type === 'perso'",
        "title": "Doudou personnalisé au prénom de bébé, brodé | Calinuage",
        "meta": "Doudou personnalisé brodé au prénom de bébé : lapin, lion, panda ou oie en gaze de coton. Le cadeau qui n'appartient qu'à lui. Livraison offerte.",
        "h2": "Un doudou brodé à son prénom",
        "texte": [
            "Le prénom brodé fait du doudou un cadeau qui n'appartient qu'à lui. Vous choisissez l'animal, le coloris, l'écriture et la couleur du fil ; l'aperçu vous montre le résultat avant de commander.",
            "Le jour où il le découvre, son prénom brodé lui dit qu'il a été choisi rien que pour lui.",
        ],
        "faq": [
            ("Combien de lettres peut-on broder ?", "[Nombre maximum de lettres, à confirmer avec le fabricant.]"),
            ("Peut-on retourner un doudou personnalisé ?", "Non : brodé pour votre enfant, il est exclu du droit de rétractation (art. L221-28). Un défaut de fabrication reste pris en charge."),
            ("Sous quel délai arrive-t-il ?", "[Délai constaté sur commande test : broderie + acheminement.]"),
        ],
    },
    "lapin": {
        "nom": "CollectionLapinV2", "url": "/collections/doudou-lapin", "tab": "Doudou lapin", "court": "Doudou lapin",
        "h1": "Doudou lapin",
        "sous": "Le doudou aux grandes oreilles, léger et tout doux, qu'on serre pour s'endormir.",
        "filtre": "p.animal === 'Lapin'",
        "title": "Doudou lapin bébé, tout doux aux grandes oreilles | Calinuage",
        "meta": "Doudou lapin pour bébé, tout doux, aux grandes oreilles qui consolent. Prévu en double pour la crèche. Livraison offerte.",
        "h2": "Le doudou lapin, le grand classique des tout-petits",
        "texte": [
            "Ses longues oreilles se saisissent facilement, et ce sont souvent elles que bébé attrape en premier. Le doudou lapin existe en doudou plat, léger pour les premiers mois, et en lapin en peluche, plus rond, à serrer contre soi.",
            "Ses longues oreilles se tiennent, se mâchouillent, se caressent pour s'endormir : c'est souvent le doudou qu'on ne lâche plus.",
        ],
        "faq": [
            ("Doudou lapin plat ou lapin en peluche ?", "Le doudou plat est léger et facile à attraper pour les premiers mois. Le lapin en peluche se serre davantage. Les deux font fondre."),
            ("Puis-je avoir le même doudou lapin en double ?", "Oui : choisissez « En double » sur la fiche. Le second vous coûte [AVANTAGE] € de moins et les deux arrivent ensemble."),
            ("Quelle taille fait le doudou lapin ?", "La taille exacte est indiquée sur chaque fiche, avec une photo à côté d'un repère."),
        ],
    },
    "ours": {
        "nom": "CollectionOursV2", "url": "/collections/ours-en-peluche", "tab": "Ours en peluche", "court": "Ours en peluche",
        "h1": "Ours en peluche",
        "sous": "L'ourson qu'on serre pour s'endormir. Des ours en peluche tout doux, à la frimousse qui rassure.",
        "filtre": "p.animal === 'Ourson'",
        "title": "Ours en peluche tout doux, le premier ami | Calinuage",
        "meta": "Ours en peluche tout doux, à la frimousse qui rassure. Crème, bleu ciel ou cacao, prévu en double. Livraison offerte.",
        "h2": "L'ours en peluche, le premier ami de bébé",
        "texte": [
            "Le nounours est souvent le tout premier ami : une frimousse qui rassure, un corps rond à serrer. Nos oursons sont pensés comme des doudous, à la bonne taille pour les petites mains.",
            "Crème, bleu ciel ou cacao : choisissez celui qui deviendra son confident des nuits et des siestes.",
        ],
        "faq": [
            ("Quelle taille fait l'ourson ?", "La taille exacte est indiquée sur chaque fiche, avec une photo à côté d'un repère."),
            ("L'ours en peluche existe-t-il en double ?", "Oui : choisissez « En double » sur la fiche, un pour la maison et un pour la crèche."),
        ],
    },
    "plat": {
        "nom": "CollectionPlatsV2", "url": "/collections/doudou-plat", "tab": "Doudou plat", "court": "Doudou plat",
        "h1": "Doudou plat",
        "sous": "Le format des premiers câlins : léger, facile à attraper, tout doux.",
        "filtre": "p.type === 'plat'",
        "title": "Doudou plat bébé : doudou lange tout doux | Calinuage",
        "meta": "Doudou plat et doudou lange pour bébé, légers et tout doux, pour les premiers câlins. Prévu en double. Livraison offerte.",
        "h2": "Le doudou plat, ou doudou lange",
        "texte": [
            "Un doudou plat est un petit carré de tissu doux avec une tête d'animal. Léger, il se glisse dans la main de bébé et l'accompagne dès les premiers mois.",
            "Léger comme un mouchoir, doux comme une caresse : il se froisse, se serre et se retrouve toujours au creux du cou.",
        ],
        "faq": [
            ("Qu'est-ce qu'un doudou plat ?", "Un petit carré de tissu doux surmonté d'une tête d'animal, aussi appelé doudou lange. Il est léger et facile à attraper."),
            ("Puis-je le prendre en double ?", "Oui, avec l'option « En double » sur la fiche : les deux arrivent dans le même colis."),
        ],
    },
    "cadeau": {
        "nom": "CollectionCadeauV2", "url": "/collections/cadeau-naissance", "tab": "Cadeau de naissance", "court": "Cadeau de naissance",
        "h1": "Cadeau de naissance",
        "sous": "Nos idées tout doux pour accueillir bébé : un doudou, son jumeau, ou le coffret prêt à offrir. Livraison offerte, même chez les parents.",
        "filtre": "true",
        "title": "Cadeau de naissance : idées doudou et coffret naissance | Calinuage",
        "meta": "Idées de cadeau de naissance : coffret doudou et plaid bébé prêt à offrir, doudou en double, ours en peluche. Livraison offerte, même chez les parents.",
        "h2": "Quel cadeau de naissance offrir ?",
        "texte": [
            "Un doudou est un cadeau de naissance qui sert dès les premiers jours. Pour aller plus loin, le coffret naissance réunit un doudou, un plaid bébé tout doux et une carte avec votre message, dans une boîte qui se garde.",
            "L'ourson crème et le lapin conviennent à tous les bébés. Et pour les parents, le doudou en double est un cadeau qui sert : un pour la maison, un pour la crèche.",
        ],
        "faq": [
            ("Puis-je faire livrer le cadeau chez les parents ?", "Oui. Indiquez leur adresse comme adresse de livraison au moment de commander."),
            ("Le prix apparaît-il dans le colis ?", "[À confirmer avec le fournisseur : colis neutre, sans prix ni facture.]"),
            ("Peut-on ajouter un message ?", "Oui, la carte du coffret porte votre message, jusqu'à 120 caractères."),
        ],
    },
    "garcon": {
        "nom": "CollectionGarconV2", "url": "/collections/cadeau-naissance-garcon", "tab": "Cadeau garçon", "court": "Cadeau de naissance garçon",
        "h1": "Cadeau de naissance garçon",
        "sous": "Des idées tout douces pour accueillir un petit garçon : l'ourson bleu ciel, le doudou lapin, le coffret au plaid bleu ciel. Livraison offerte.",
        "filtre": "p.color === 'Bleu ciel' || p.color === 'Crème'",
        "title": "Cadeau de naissance garçon : doudou et coffret bleu ciel | Calinuage",
        "meta": "Cadeau de naissance pour un garçon : ourson bleu ciel, doudou lapin, coffret naissance au plaid bleu. Livraison offerte.",
        "h2": "Quel cadeau de naissance pour un garçon ?",
        "texte": [
            "Pour un petit garçon, le bleu ciel reste un classique tout doux : l'ourson Nuage en bleu ciel, ou le coffret naissance avec son plaid bébé bleu ciel et votre carte.",
            "Le doudou lapin crème convient aussi très bien. Et le coffret peut être livré directement chez les parents.",
        ],
        "faq": [
            ("Puis-je faire livrer chez les parents ?", "Oui. Indiquez leur adresse comme adresse de livraison au moment de commander."),
            ("Le coffret existe-t-il en bleu ?", "Oui, le plaid bébé du coffret existe en bleu ciel ou en crème."),
            ("Le prix apparaît-il dans le colis ?", "[À confirmer avec le fournisseur : colis neutre, sans prix ni facture.]"),
        ],
    },
}
