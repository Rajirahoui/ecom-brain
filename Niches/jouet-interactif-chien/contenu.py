"""Contenu des templates du thème Tildane — base copiée de bennyandbailey.com (2026-11-10), traduite en français.
Tout est modifiable ensuite dans l'éditeur de thème Shopify."""

def section(type_, settings=None, blocs=None):
    s = {'type': type_, 'settings': settings or {}}
    if blocs:
        s['blocks'] = {f'b{i}': {'type': t, 'settings': st} for i, (t, st) in enumerate(blocs, 1)}
        s['block_order'] = [f'b{i}' for i in range(1, len(blocs) + 1)]
    return s

def template(*paires):
    return {'sections': {k: v for k, v in paires}, 'order': [k for k, _ in paires]}

ACCUEIL = template(
    ('accroche', section('tdl-hero-texte', {
        'titre': 'Pour la version la plus heureuse et la plus épanouie',
        'titre_couleur': 'de votre chien.',
        'sous_titre': "Tout ce dont il a besoin pour jouer plus et se sentir mieux."}, [
        ('bouton', {'petit': 'Stimulation mentale', 'nom': 'Jouets interactifs', 'lien': '/products/jouet-de-stimulation-interactif'}),
        ('bouton', {'petit': 'Enrichissement', 'nom': 'La gamelle CalmFeeder', 'lien': '/collections/all'}),
    ])),
    ('banniere', section('tdl-banniere', {'asset': 'tdl-banniere-accueil.jpg', 'asset_mobile': 'tdl-banniere-accueil-mobile.jpg',
                                         'alt': 'Des chiens heureux, clients Tildane'})),
    ('avis', section('tdl-avis-accueil', {
        'label': 'De vrais chiens. De vrais résultats.',
        'titre': '70 000+ maîtres',
        'titre_couleur': 'qui ne regrettent rien.',
        'note': '4,9', 'note_texte': 'Noté « Excellent »',
        'cta_texte': 'Rejoignez <strong>plus de 70 000 maîtres</strong> qui sont passés à Tildane.',
        'bouton': 'Découvrir toute la gamme', 'lien': '/collections/all'}, [
        ('avis', {'titre': '« C\'est un tout autre chien »',
                  'texte': "Ma cavapoo aboyait sans arrêt dès que je partais travailler. Les voisins se plaignaient. Trois semaines avec le pack stimulation et elle remarque à peine mon départ. Je n'en reviens toujours pas.",
                  'initiales': 'SL', 'auteur': 'Sarah L.', 'race': "Maîtresse d'une cavapoo", 'commande': 'Commande : pack stimulation ultime'}),
        ('avis', {'titre': "« J'ai commencé tôt et je ne le regrette pas »",
                  'texte': "Ma teckel n'a que 3 ans, mais je connais les risques. Le vétérinaire a même remarqué à son dernier contrôle à quel point elle bouge bien. Il m'a dit de continuer comme ça. C'est tout ce que j'avais besoin d'entendre.",
                  'initiales': 'MR', 'auteur': 'Michelle R.', 'race': "Maîtresse d'une teckel", 'commande': 'Commande : friandises mobilité'}),
        ('avis', {'titre': "« Le premier jouet qu'il n'a pas détruit »",
                  'texte': "J'ai dépensé une fortune en jouets qui duraient 10 minutes. Celui-ci tient toujours après 2 mois. Il joue avec tous les jours et s'excite encore à chaque fois qu'il s'allume. Il vaut chaque centime.",
                  'initiales': 'TM', 'auteur': 'Talia M.', 'race': "Maîtresse d'un golden retriever", 'commande': 'Commande : jouet interactif'}),
        ('avis', {'titre': '« Il est obsédé, dans le bon sens »',
                  'texte': "Biscuit se lassait de chaque jouet en une journée. Maintenant il rebondit partout d'excitation dès qu'il s'allume. Bien plus de stimulation mentale que je ne l'imaginais, et il s'amuse comme jamais.",
                  'initiales': 'JK', 'auteur': 'Jamie K.', 'race': "Maître d'un bouledogue français", 'commande': 'Commande : pack stimulation ultime'}),
    ])),
    ('icones', section('tdl-icones', {}, [
        ('item', {'texte': 'Satisfait ou remboursé 90 jours'}),
        ('item', {'texte': 'Livraison express OFFERTE'}),
    ])),
    ('histoire', section('tdl-image-texte', {
        'asset': 'tdl-tilou-et-dana.jpg', 'position': 'gauche',
        'titre': 'Voici Tilou et Dana',
        'texte': ("<p>Les deux chiens à l'origine de tout.</p>"
                  "<p>Dana, notre adorable teckel miniature à poil long.</p>"
                  "<p>Tilou, notre magnifique golden retriever.</p>"
                  "<p>Chaque jour avec eux était différent : certains jours pleins d'énergie, d'autres pleins de siestes, d'autres où ils voulaient seulement rester près de nous.</p>"
                  "<p>Nous avons créé Tildane grâce à eux. Voir deux chiens si différents s'épanouir chacun à leur manière nous a appris que chaque chien mérite d'être vu tel qu'il est, et de recevoir ce dont il a vraiment besoin pour s'épanouir.</p>"
                  "<p>Alors quand vous voyez le nom Tildane, sachez que c'est une promesse, la même que nous leur avons faite, aujourd'hui faite à chaque chien et à chaque maître qui fait partie de cette famille.</p>")})),
)

GALERIE = 'tdl-galerie-1.jpg, tdl-galerie-2.jpg, tdl-galerie-3.jpg, tdl-galerie-4.jpg'

PRODUIT = template(
    ('main', section('tdl-produit', {
        'badge': 'Dernières heures pour en profiter',
        'sous_titre': 'Des heures de jeu pour un chien plus heureux et plus calme',
        'note_texte': 'Excellent | 7 388+ avis',
        'separateur': 'Rouge et vert inclus',
        'sous_texte_offre': 'Livraison express offerte',
        'badge_offre_1': '-50 %', 'badge_offre_2': 'MEILLEURE OFFRE', 'badge_offre_3': '',
        'offre_par_defaut': 'derniere',
        'bouton': 'Ajouter au panier',
        'regardent_texte': '30 personnes regardent',
        'stock_texte': 'Plus que 8 en stock',
        'livraison_texte': "Votre livraison offerte d'ici le :",
        'livraison_jours': 3,
        'assets_galerie': GALERIE}, [
        ('avantage', {'icone': 'coeur', 'texte': "Stimule et réduit l'anxiété"}),
        ('avantage', {'icone': 'coeur', 'texte': "Joue avec lui et l'occupe"}),
        ('avantage', {'icone': 'coeur', 'texte': 'Résistant et adoré par plus de 77 000 chiens'}),
        ('avantage', {'icone': 'bouclier', 'texte': 'Adoré sous 90 jours, ou remboursé'}),
    ])),
    ('videos', section('tdl-videos', {}, [
        ('video', {'asset': 'tdl-video-W1.webp'}), ('video', {'asset': 'tdl-video-W2.webp'}),
        ('video', {'asset': 'tdl-video-W4.webp'}), ('video', {'asset': 'tdl-video-W6.webp'}),
    ])),
    ('avis_titre', section('tdl-avis-titre', {
        'titre': 'Rejoignez des milliers de maîtres comblés !', 'note': '4,8', 'nombre': '(7 388+ avis)',
        'texte': 'Avec plus de 7 000 avis 5 étoiles, ils ne peuvent pas tous se tromper...'})),
    ('avis_1', section('tdl-avis-cartes', {}, [
        ('avis', {'titre': 'Je ne l\'ai jamais vu aussi excité !', 'auteur': 'Bella C.',
                  'texte': "Dès qu'il se met à bouger, il devient fou ! D'habitude il est si paresseux, maintenant il joue des heures chaque jour. Ça vaut vraiment le coup."}),
        ('avis', {'titre': "Le seul jouet qu'il n'a pas détruit", 'auteur': 'Talia M.',
                  'texte': "J'ai acheté tellement de jouets qui ne tenaient qu'une journée. Celui-ci tient toujours, et il en est fou. J'adore sa solidité !"}),
        ('avis', {'titre': 'Une bouée de sauvetage quand je suis occupée', 'auteur': 'Renee F.',
                  'texte': "Je peux enfin travailler sans culpabiliser. Il reste occupé et heureux, même quand je ne suis pas dans la pièce."}),
        ('avis', {'titre': 'La garde calme et occupée', 'auteur': 'Zoe B.',
                  'texte': "Ma chienne aboyait comme une folle quand elle restait seule. Maintenant elle joue avec et remarque à peine que je suis partie."}),
    ])),
    ('faq_1', section('tdl-faq', {'fond': 'corail'}, [
        ('question', {'question': 'Comment ça marche ?',
                      'reponse': "<p>Il s'active d'une simple pression et se déplace de façon imprévisible pour que votre chien le poursuive, bondisse dessus et reste occupé pendant des heures.</p><p>Il suffit de le charger, de l'allumer, et que la fête commence !</p>"}),
        ('question', {'question': 'Fonctionne-t-il sur la moquette ou les surfaces souples ?',
                      'reponse': "<p><strong>Oui !</strong> Il est conçu pour rouler, rebondir et se déplacer facilement sur <strong>toutes les surfaces intérieures courantes</strong>.</p><p>Parfait sur la <strong>moquette</strong>, les <strong>tapis</strong>, le <strong>carrelage</strong> et le <strong>parquet</strong>, et plus encore. Ses mouvements intelligents <strong>lui évitent de rester bloqué</strong>, pour que votre chien s'amuse partout dans la maison !</p>"}),
        ('question', {'question': 'Est-il sans danger pour les chiens ?',
                      'reponse': "<p>Oui ! Il est fabriqué avec des <strong>matériaux résistants</strong> et <strong>spécialement conçu pour les chiens de petite et moyenne taille</strong>.</p><p>Il est toutefois pensé pour le jeu interactif et non pour être mâchouillé : nous déconseillons de laisser votre chien jouer avec sans surveillance.</p>"}),
        ('question', {'question': 'Est-il solide ? Mon chien va-t-il le casser ?',
                      'reponse': "<p>Il est conçu pour durer et pour résister au jeu énergique des petits chiens les plus déterminés.</p>"}),
        ('question', {'question': 'Mon chien va-t-il vraiment l\'utiliser ?',
                      'reponse': "<p>Des milliers de maîtres comblés le disent : <strong>c'est devenu le jouet préféré de leur chien dès le premier jour.</strong></p><p>Si votre chien <strong>adore courir après</strong>, <strong>explorer</strong> ou <strong>s'ennuie vite</strong>, ce jouet est fait pour lui.</p>"}),
        ('question', {'question': 'Que contient le colis ?',
                      'reponse': "<p>Dans votre commande Tildane, vous recevrez :</p><p><strong>2</strong> jouets de stimulation interactifs (rouge et bleu)<br><strong>2</strong> câbles de charge USB<br><strong>1</strong> notice d'utilisation<br><strong>1</strong> cadeau OFFERT (d'une valeur de 19 €)<br><strong>1</strong> garantie complète de 3 ans</p>"}),
    ])),
    ('vague_faq', section('tdl-vague', {'forme': '#EF5C57', 'fond': '#FFFFFF', 'retourner': True, 'bas_m': 27, 'bas_d': 36, 'bas_couleur': '#FFFFFF'})),
    ('it_1', section('tdl-image-texte', {'asset': 'tdl-galerie-2.jpg', 'position': 'gauche',
        'titre': 'Du jeu sans culpabiliser',
        'texte': "<p>Il garde votre chien occupé, actif et heureux... sans que vous ayez rien à faire !</p>"})),
    ('it_2', section('tdl-image-texte', {'asset': 'tdl-galerie-3.jpg', 'position': 'droite',
        'titre': "L'ennui ? Réglé.",
        'texte': "<p>Il garde son esprit stimulé et son corps en mouvement... adieu aboiements, mâchouillage et ennui.</p>"})),
    ('it_3', section('tdl-image-texte', {'asset': 'tdl-galerie-4.jpg', 'position': 'gauche',
        'titre': 'Conçu pour les chiens, fait pour durer',
        'texte': "<p>Résistant, rebondissant et sans frustration... enfin un jouet qu'il adore et qui tient vraiment le coup.</p>"})),
    ('faq_2', section('tdl-faq', {'fond': 'blanc'}, [
        ('question', {'question': 'Pourquoi ça vaut le coup :',
                      'reponse': "<p>Plus qu'un jouet : la tranquillité d'esprit.</p><p>Conçu pour garder les petits chiens actifs, stimulés et calmes sans attention constante, il règle de vrais problèmes du quotidien comme les aboiements, le mâchouillage et l'ennui.</p><p>La plupart des jouets sont oubliés au bout de quelques minutes, celui-ci devient leur préféré. Et avec <strong>2 jouets dans chaque pack</strong>, cela revient à moins de 20 € chacun pour des mois de bonheur.</p>"}),
        ('question', {'question': 'Comment se passe la livraison ?',
                      'reponse': "<p><strong>Rapide et OFFERTE !</strong></p><p>Nous sommes fiers d'offrir la <strong>livraison prioritaire gratuite</strong> sur toutes les commandes Tildane.</p><p>Dans la plupart des cas, vous recevrez vos balles interactives <strong>en 1 à 4 jours</strong> !</p>"}),
        ('question', {'question': 'Comment fonctionne la garantie satisfait ou remboursé ?',
                      'reponse': "<p>Nous savons que votre chien va ADORER son jouet Tildane !</p><p>Mais si ce n'est pas le cas, <strong>nous vous remboursons l'intégralité du montant payé, sans poser de questions.</strong></p>"}),
    ])),
    ('avis_2', section('tdl-avis-cartes', {}, [
        ('avis', {'titre': '« Il le poursuit sans arrêt »', 'auteur': 'Anita D.',
                  'texte': "Je ne l'ai jamais vu aussi obsédé par un jouet. Dès qu'il s'allume, il part en courant. C'est le meilleur achat que j'ai fait pour lui."}),
        ('avis', {'titre': '« Ça a vraiment tout changé »', 'auteur': 'Mike A.',
                  'texte': "Mon chien souffre d'anxiété de séparation, mais ce jouet le distrait tellement quand je pars de la maison. Il reste vraiment calme maintenant."}),
        ('avis', {'titre': '« Elle est occupée, je peux souffler »', 'auteur': 'James F.',
                  'texte': "Je culpabilisais de ne pas pouvoir jouer avec elle 24 h/24. Ce jouet l'occupe et me donne une pause bien méritée."}),
        ('avis', {'titre': '« Elle en est obsédée »', 'auteur': 'Zara L.',
                  'texte': "D'habitude elle ignore ses jouets au bout de cinq minutes, mais pas celui-ci. Il bouge tout seul et la garde curieuse et occupée."}),
    ])),
    ('vague_lentille_1', section('tdl-vague', {'forme': '#EF5C57', 'fond': '#FFFFFF', 'retourner': False, 'cacher_mobile': True})),
    ('vague_lentille_2', section('tdl-vague', {'forme': '#EF5C57', 'fond': '#FFFFFF', 'retourner': True, 'cacher_mobile': True})),
    ('resultats', section('tdl-resultats', {
        'titre': 'Ce que disent les maîtres comme vous…',
        'note': "D'après les retours de plus de 70 000 clients Tildane !",
        'bouton': 'Commandez le vôtre', 'lien': '#tdl-achat'}, [
        ('ligne', {'pourcentage': 98, 'texte': "Ont constaté que leur chien jouait plus longtemps et restait occupé sans attention constante."}),
        ('ligne', {'pourcentage': 97, 'texte': "Ont remarqué moins de comportements destructeurs comme le mâchouillage ou les aboiements avec un jeu régulier."}),
        ('ligne', {'pourcentage': 99, 'texte': "Se sentaient plus détendus en sachant leur chien heureux et stimulé pendant qu'ils étaient occupés."}),
    ])),
)

HISTOIRE_TEXTE = ("<p>Les deux chiens à l'origine de tout.</p>"
                  "<p>Dana, notre adorable teckel miniature à poil long.</p>"
                  "<p>Tilou, notre magnifique golden retriever.</p>"
                  "<p>Chaque jour avec eux était différent : certains jours pleins d'énergie, d'autres pleins de siestes, d'autres où ils voulaient seulement rester près de nous.</p>"
                  "<p>Nous avons créé Tildane grâce à eux. Voir deux chiens si différents s'épanouir chacun à leur manière nous a appris que chaque chien mérite d'être vu tel qu'il est, et de recevoir ce dont il a vraiment besoin pour s'épanouir.</p>"
                  "<p>Alors quand vous voyez le nom Tildane, sachez que c'est une promesse, la même que nous leur avons faite, aujourd'hui faite à chaque chien et à chaque maître qui fait partie de cette famille.</p>")

PAGE_HISTOIRE = template(
    ('intro', section('tdl-texte', {
        'titre': 'Notre histoire',
        'accroche': '« Parce que chaque chien mérite plus »',
        'alignement': 'center',
        'texte': ("<p>Chez Tildane, nous pensons que nos chiens sont bien plus que des animaux de compagnie… ils font partie de la famille.</p>"
                  "<p>Ils ressentent la joie, l'ennui, la solitude et l'amour.</p>"
                  "<p>C'est pour cela que nous voulons offrir à chaque chien bien plus que l'essentiel.</p>"
                  "<p>Nous sommes là pour aider les chiens à recevoir la stimulation mentale, la joie et la compagnie qu'ils méritent vraiment… même quand leurs maîtres sont occupés.</p>")})),
    ('histoire', section('tdl-image-texte', {'asset': 'tdl-tilou-et-dana.jpg', 'position': 'gauche', 'arrondi': True,
                                            'titre': 'Voici Tilou et Dana', 'texte': HISTOIRE_TEXTE})),
)

PAGE_CONTACT = template(
    ('texte', section('tdl-texte', {
        'titre': 'Contactez Tildane',
        'alignement': 'left',
        'texte': ("<p>Une question sur votre commande, besoin d'aide pour utiliser votre jouet Tildane, ou simplement envie de nous dire bonjour : nous sommes là pour vous.</p>"
                  "<p>Pour toute demande, écrivez-nous à :<br><strong>contact@tildane.com</strong><br>Notre équipe répond en général sous <strong>24 heures</strong> (hors week-ends et jours fériés).</p>"
                  "<p>Si votre question concerne une commande, indiquez votre <strong>numéro de commande</strong> dans l'e-mail pour que nous puissions vous aider plus vite.</p>"
                  "<p><strong>🕒 Horaires du service client</strong></p>"
                  "<p><strong>Du lundi au vendredi :</strong> 9 h – 18 h.</p>"
                  "<p>Merci de votre confiance, nous ferons tout pour que vous adoriez votre expérience Tildane.</p>")})),
    ('formulaire', section('tdl-contact', {'titre': 'Écrivez-nous directement 👇'})),
)
