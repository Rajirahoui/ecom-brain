"""Les 12 pages du guide « Les 7 premiers jours » (Calinuage).

Lecteur : le parent d'un enfant de 3 à 12 ans qui vient de recevoir la peluche.
Voix du BRIEF § 0 : vouvoiement, « nous », phrases courtes, zéro emoji, zéro tiret cadratin.
Pivot du 20/10 : aucune mention de certificat, de norme ni d'âge minimum.
Rien ne s'affirme sur le contenu du colis : aucune commande n'a encore été reçue.
Le gate (`gate_ebook.py`) refuse tout ce qui sortirait de ces règles.

Chaque page porte `type`, qui dit à `rendu.py` quel gabarit monter.
Les clés `image` renvoient aux clés de `images.SCENES`.
"""

CONTACT = "contact@calinuage.com"
LIEN_CONTACT = "https://calinuage.com/pages/contact"

# Relevées et relues le 01/11. ameli.fr est le seul domaine externe que la niche
# autorise déjà (voir LIENS_EXTERNES_AUTORISES dans outils/gate_articles.py).
# La seconde dit mot pour mot « proposez un doudou à votre enfant pour l'apaiser ».
SOURCES = [
    ("Assurance Maladie · Une bonne hygiène de vie pour que mon enfant dorme bien",
     "https://www.ameli.fr/assure/sante/themes/troubles-sommeil-enfant/hygiene-vie-bon-sommeil-enfant"),
    ("Assurance Maladie · Mon enfant dort mal, comment réagir ?",
     "https://www.ameli.fr/assure/sante/themes/troubles-sommeil-enfant/que-faire-enfant-dort-mal"),
]

JOURS = [
    dict(
        cle="jour1", image="jour1",
        titre="Laissez-le<br>la découvrir.",
        legende="IL OUVRE · IL CHOISIT",
        geste="Posez le paquet devant lui et laissez-le l’ouvrir seul. Il la touche, la retourne, "
              "la repose. Vous restez à côté, sans rien ajouter.",
        repere="S’il la laisse au bout de deux minutes, c’est très bien. Elle est entrée dans la maison.",
        eviter="Lui mettre la peluche dans les bras et décider à sa place que c’est son doudou.",
    ),
    dict(
        cle="jour2", image="jour2",
        titre="Demandez-lui<br>son nom.",
        legende="IL NOMME · VOUS REPRENEZ",
        geste="Posez la question une fois, puis laissez venir. Le nom tombe le soir même, ou dans "
              "trois jours. C’est lui qui le trouve, et c’est ce nom qui fait d’une peluche un personnage.",
        repere="Un nom bizarre est un bon nom. Reprenez-le tel quel, à chaque fois.",
        eviter="Proposer un nom, insister, ou corriger le sien.",
    ),
    dict(
        cle="jour3", image="jour3",
        titre="Donnez-lui<br>une place.",
        legende="À SA HAUTEUR · TOUJOURS LA MÊME",
        geste="Choisissez ensemble un endroit visible et à sa hauteur : une étagère basse, le coin "
              "du lit, le bout du bureau. Elle y dort la nuit, elle y attend la journée.",
        repere="Une place qu’il atteint seul vaut mieux qu’une belle place trop haute.",
        eviter="Le bac à jouets, où elle redevient une peluche parmi trente.",
    ),
    dict(
        cle="jour4", image="jour4",
        titre="Faites-la entrer<br>dans le soir.",
        legende="LE MÊME ORDRE · CHAQUE SOIR",
        geste="Donnez-lui un rôle court et toujours le même : elle écoute l’histoire, puis elle se "
              "couche la première. L’Assurance Maladie conseille un petit rituel qui marque le temps du coucher.",
        repere="Deux minutes suffisent. C’est la répétition qui compte, pas la durée.",
        eviter="S’en servir comme récompense ou comme menace. Une peluche qu’on retire punit deux fois.",
    ),
    dict(
        cle="jour5", image="jour5",
        titre="Emmenez-la<br>dehors.",
        legende="QUELQU’UN LA PORTE · TOUJOURS",
        geste="La voiture, l’école, chez mamie. Une sortie courte pour commencer. Avant de partir, "
              "posez la règle à voix haute : elle sort quand quelqu’un la porte.",
        repere="Une peluche qui revient de trois sorties est adoptée pour de bon.",
        eviter="La glisser dans un sac ouvert, ou l’oublier dans la voiture de quelqu’un d’autre.",
    ),
    dict(
        cle="jour6", image="jour6",
        titre="Donnez-lui<br>son premier bain.",
        legende="30 DEGRÉS · À PLAT · SANS SÈCHE-LINGE",
        geste="À la main, à l’eau tiède, avec une noisette de lessive douce. Ou en machine à 30 degrés "
              "dans un filet, cycle délicat, essorage au minimum.",
        repere="Séchage à plat, loin du radiateur. Jamais de sèche-linge : la fibre feutre et ne revient pas.",
        eviter="La laver trop souvent. L’odeur de la maison fait partie de l’attachement.",
        note="Une étiquette d’entretien cousue sur la peluche prime toujours sur ce guide.",
    ),
    dict(
        cle="jour7", image="jour7",
        titre="Faites-la<br>durer.",
        legende="UNE COUTURE · UN PEIGNE · UN SECOND",
        geste="Regardez les coutures et les yeux une fois par mois. Une couture reprise à temps tient "
              "des années. Les bouloches se retirent à la main ou au peigne fin.",
        repere="Le même modèle reste commandable. Le jour où elle se perd, un second est possible.",
        eviter="La remplacer en cachette par un modèle presque pareil. Les enfants voient la différence "
               "avant les adultes.",
    ),
]

PAGES = [
    dict(
        type="couverture", cle="couverture", image="couverture",
        eyebrow="SA PELUCHE, SES PREMIERS JOURS",
        titre="Les 7<br>premiers jours",
        chapeau="Des gestes simples pour qu’elle devienne la sienne.",
        bas="Un geste par jour. Quelques minutes suffisent.",
    ),
    dict(
        type="intro", cle="ouverture", image="ouverture",
        eyebrow="ON COMMENCE ICI",
        titre="D’abord,<br>son rythme.",
        chapeau="Ce guide tient en sept repères, pas en sept jours. Votre enfant donne le tempo, vous suivez.",
        puces=[
            "Un repère peut se refaire autant de fois qu’il le faut.",
            "Un repère sauté n’est pas un retard.",
            "Si elle arrive un peu tassée du voyage, ébouriffez-la à la main, elle retrouve son volume.",
        ],
        note_titre="Le bon rythme",
        note="Certains enfants adoptent leur peluche en une soirée. D’autres mettent trois semaines. "
             "Les deux sont normaux.",
    ),
    *[dict(type="jour", numero=i, **j) for i, j in enumerate(JOURS, 1)],
    dict(
        type="depannage", cle="depannage",
        eyebrow="LE DÉPANNAGE EXPRESS",
        titre="Ça ne prend<br>pas encore ?",
        chapeau="Changez une seule chose à la fois, puis laissez trois jours.",
        cas=[
            ("Il ne la regarde pas.",
             "Rapprochez-la des endroits où il vit. Une peluche posée là où il joue finit par exister."),
            ("Elle est perdue.",
             "Refaites le trajet de la veille avant de racheter. Prévenez l’école, la nounou et la voiture."),
            ("Elle sent encore le neuf.",
             "Un passage à l’air libre, puis une nuit dans sa taie d’oreiller. L’odeur de la maison fait le reste."),
            ("Un frère ou une sœur la réclame.",
             "Ne la partagez pas. Une peluche à deux n’est la peluche de personne."),
        ],
        note_titre="Et si ça dure ?",
        note="Un enfant qui s’isole, qui mange moins ou qui dort mal depuis plusieurs semaines : "
             "parlez-en à votre médecin.",
    ),
    dict(
        type="memo", cle="memo",
        eyebrow="À GARDER SUR VOTRE TÉLÉPHONE",
        titre="Sa peluche,<br>en 5 points.",
        points=[
            "Il l’ouvre, il la découvre, il décide.",
            "Il lui donne son nom, vous le reprenez.",
            "Elle a une place à lui, à sa hauteur.",
            "Elle a un rôle court et répété le soir.",
            "Elle sort portée, elle se lave peu, elle se recoud vite.",
        ],
        lignes=["Son nom", "Sa place", "Le jour où elle est arrivée"],
        note_titre="Plusieurs enfants à la maison ?",
        note="Chacun la sienne, et chacune sa place. Une peluche partagée ne devient celle de personne.",
    ),
    dict(
        type="fin", cle="fin",
        eyebrow="ON RESTE À VOS CÔTÉS",
        titre="Un doute ?<br>Écrivez-nous.",
        chapeau="Dites-nous l’âge de votre enfant, le modèle reçu, et ce qui coince. Nous répondons "
                "du lundi au vendredi, de 9 h à 18 h.",
        contact=CONTACT,
        lien_contact=LIEN_CONTACT,
        sources=SOURCES,
        signature="Chaque enfant adopte à son rythme.",
    ),
]
