"""Textes du thème « Tildane — base lekverk (13/11) » : rendu de lekverk.no traduit du norvégien et adapté.
Règles : aucune allégation non prouvable, aucun avis inventé, aucune remise ni prix barré fictifs.
Là où la source en avait : « [À REMPLIR] » ou « [À VÉRIFIER] », visible, pour Raji.
Angles des pubs du concurrent repris : pause sans écran (n° 1), jeu créatif qui s'illumine (n° 2),
du trait de feutre au dessin qui brille, le dinosaure (n° 3)."""

HANDLE = 'ardoise-lumineuse-led-12-feutres'

def section(type_, settings=None, blocs=None):
    s = {'type': type_, 'settings': settings or {}}
    if blocs:
        s['blocks'] = {f'b{i}': {'type': t, 'settings': st} for i, (t, st) in enumerate(blocs, 1)}
        s['block_order'] = [f'b{i}' for i in range(1, len(blocs) + 1)]
    return s

def template(*paires):
    return {'sections': {k: v for k, v in paires}, 'order': [k for k, _ in paires]}

ANNONCE = "Le jeu sans écran qui donne envie d'apprendre"

ACCUEIL = template(
    ('hero', section('tdn-hero', {
        'kicker': 'Lumière & jeu', 'ligne_1': 'ÉCRAN', 'ligne_2': 'ÉTEINT.',
        'accroche': 'Plus de place pour le jeu.',
        'bouton': 'Découvrir les jouets', 'bouton_lien': '#produits',
        'lien_texte': 'Comment nous choisissons nos jouets', 'lien_url': '/pages/notre-histoire',
        'puces': 'Jeu sans écran\nApprendre en jouant\nPaiement sécurisé',
        'images': 'tdn-g01.jpg, tdn-g03.jpg, tdn-g05.jpg', 'lien_images': f'/products/{HANDLE}',
        'alt_images': 'Ardoise lumineuse LED Tildane et ses feutres'})),
    ('bande', section('tdn-bande', {'texte': 'Petits moments. Grand jeu.'})),
    ('puces', section('tdn-puces', {}, [
        ('puce', {'texte': 'Jeu sans écran'}),
        ('puce', {'texte': "Objectifs d'apprentissage clairs"}),
        ('puce', {'texte': 'Plusieurs niveaux de difficulté'}),
        ('puce', {'texte': 'Pour les enfants de 3 à 12 ans'}),
    ])),
    ('produits', section('tdn-produits', {
        'kicker': 'Jouets sélectionnés', 'titre': 'Trouvez votre prochain jeu',
        'texte': "Des jouets qui invitent l'enfant à construire, tester, dessiner et résoudre des problèmes à sa façon."}, [
        ('carte', {'produit': HANDLE, 'image': 'tdn-g01.jpg', 'prix_texte': 'À partir de 39,90 € [prix provisoire]', 'lien': f'/products/{HANDLE}', 'age': '3-12 ans', 'surtitre': 'Lumière, couleurs et créativité',
                   'titre': 'Ardoise lumineuse – dessine, écris et illumine',
                   'texte': "Dessinez, écrivez et jouez avec la lumière sur une ardoise réutilisable encore et encore."}),
        ('carte', {'produit': '', 'age': '', 'surtitre': '[À REMPLIR] 2e jouet', 'titre': '[À REMPLIR] Nom du 2e jouet',
                   'texte': 'La source montre ici un 2e jouet (cubes magnétiques). Tildane ne le vend pas : carte à remplir ou à supprimer.'}),
        ('carte', {'produit': '', 'age': '', 'surtitre': '[À REMPLIR] 3e jouet', 'titre': '[À REMPLIR] Nom du 3e jouet',
                   'texte': 'La source montre ici un 3e jouet (planche de formes en bois). Tildane ne le vend pas : carte à remplir ou à supprimer.'}),
    ])),
    ('stim', section('tdn-stem', {
        'kicker': 'Apprendre en jouant', 'titre': 'Que veut dire STIM ?',
        'texte': ("STIM réunit quatre domaines qui aident les enfants à comprendre comment le monde fonctionne. "
                  "Chez Tildane, on apprend en explorant librement, avec des défis concrets et la joie d'y arriver."),
        'lien_texte': 'Notre façon de choisir', 'lien_url': '/pages/notre-histoire'}, [
        ('carte', {'lettre': 'S', 'titre': 'Sciences', 'texte': "Observer, s'étonner et tester ce qui se passe."}),
        ('carte', {'lettre': 'T', 'titre': 'Technologie', 'texte': 'Comprendre les systèmes, les étapes et le fonctionnement des choses.'}),
        ('carte', {'lettre': 'I', 'titre': 'Ingénierie', 'texte': 'Construire, améliorer et trouver des solutions qui tiennent.'}),
        ('carte', {'lettre': 'M', 'titre': 'Mathématiques', 'texte': 'Découvrir les motifs, les formes, les tailles et les directions.'}),
    ])),
    ('principes', section('tdn-principes', {'kicker': 'Nos principes', 'titre': 'Quatre exigences pour chaque jouet Tildane.'}, [
        ('principe', {'titre': 'Jeu ouvert', 'texte': "Le jouet a plus d'une solution et laisse de la place aux idées de l'enfant."}),
        ('principe', {'titre': "L'erreur fait partie du jeu", 'texte': "L'enfant peut essayer, ajuster et recommencer sans que le jouet décide à sa place."}),
        ('principe', {'titre': 'Sans écran', 'texte': "L'attention va à la matière, au défi et à ce que l'enfant crée lui-même."}),
        ('principe', {'titre': 'Le bon niveau', 'texte': "Facile à prendre en main, avec assez de profondeur pour grandir avec l'enfant."}),
    ])),
    ('apropos', section('tdn-apropos', {
        'kicker': 'À propos de Tildane', 'titre': 'Nous choisissons des jouets qui ont un vrai rôle.',
        'texte': ("<p>Tildane part d'une question simple : pourquoi tant de jouets éducatifs sont-ils soit ennuyeux, "
                  "soit un écran sous une autre forme ?</p>"
                  "<p>Nous vous aidons à trouver des jouets que les enfants utilisent vraiment, et qui font travailler "
                  "la curiosité, la patience et la résolution de problèmes.</p>"),
        'bouton': 'Lire notre histoire', 'lien': '/pages/notre-histoire'})),
    ('faq', section('tdn-faq', {
        'fond': 'creme', 'kicker': 'Questions fréquentes', 'titre': 'Bon à savoir avant de choisir.',
        'texte': 'Vous ne trouvez pas la réponse ? Écrivez-nous, nous sommes là pour vous aider.'}, [
        ('question', {'question': "Qu'est-ce qu'un jouet STIM ?",
                      'reponse': "<p>STIM veut dire sciences, technologie, ingénierie et mathématiques. Ces jouets font découvrir ces matières en construisant, en testant, en repérant des motifs et en résolvant des problèmes.</p>"}),
        ('question', {'question': 'Comment choisir le bon jouet ?',
                      'reponse': "<p>Partez de l'âge et des goûts de l'enfant. Sur chaque fiche, nous indiquons l'âge conseillé, ce que l'enfant travaille et comment le jouet s'utilise à différents niveaux.</p>"}),
        ('question', {'question': 'Les jouets sont-ils sans écran ?',
                      'reponse': "<p>Oui. Tildane choisit des jouets que l'enfant utilise avec ses mains et sa tête, sans application ni écran.</p>"}),
        ('question', {'question': 'Sous quel délai expédiez-vous ?',
                      'reponse': "<p>[À REMPLIR] Délai réel de préparation et de livraison (selon le fournisseur retenu).</p>"}),
        ('question', {'question': 'Comment vous contacter ?',
                      'reponse': "<p>Écrivez-nous à contact@tildane.com. Nous répondons volontiers à vos questions sur les produits ou sur votre commande.</p>"}),
    ])),
)

PRODUIT = template(
    ('bandeau', section('tdn-bandeau', {'titre': 'BLACK FRIDAY', 'texte': 'Petits moments. Grand jeu.'})),  # 16/11, Raji : Black Friday en haut ET sur l'offre, comme « Black Month » chez lekverk
    ('main', section('tdn-produit', {
        'kicker': 'Dessine, écris et illumine',
        'intro': ("Rendez le temps de dessin sans écran un peu plus magique. L'enfant dessine directement sur l'ardoise "
                  "transparente et voit ses couleurs s'illuminer à la lumière des LED."),
        'puces': ("Une créativité sans écran qui capte l'attention\nDes couleurs qui brillent dès que la lumière s'allume\n"
                  "On essuie et on recommence, encore et encore\nLumière LED alimentée par USB"),
        'offre_titre': 'Offre Black Friday',
        'offre_texte': 'Choisissez votre formule : les prix ci-dessous sont nos offres Black Friday.',
        'ajout_titre': 'Ajouter 7 feutres en plus', 'ajout_texte': '14 feutres au total',
        'bouton': 'Ajouter au panier', 'paiement_texte': 'Paiement sécurisé avec',
        'onglet_1': 'Informations produit',
        'onglet_1_texte': ("<p>Une ardoise lumineuse transparente et réutilisable qui fait briller dessins et textes. "
                           "L'enfant dessine directement sur l'ardoise, essuie et recommence.</p>"
                           "<ul><li>Ardoise avec éclairage LED</li><li>Feutres de couleur [À VÉRIFIER : 7 ou 12 selon le fournisseur]</li>"
                           "<li>Dimensions : 30 × 20 cm</li>"
                           "<li>Câble USB et chiffon fournis</li>"
                           "<li>Âge conseillé : [À VÉRIFIER sur la notice du fournisseur], avec un adulte pour les plus jeunes</li></ul>"),
        'onglet_2': 'Livraison',
        'onglet_2_texte': ("<p>[À REMPLIR] Délai réel de préparation et de livraison (selon le fournisseur retenu).</p>"
                           "<p>Les options et les frais de livraison s'affichent au paiement. Vous recevez le suivi par e-mail dès l'expédition.</p>")}, [
        # 16/11, Raji : prix et offre « pareils que chez le concurrent » (lekverk : 1x -25 %, 2x -33 %, 3x -39 % sur le prix barré).
        # Prix barré = compare_at du produit (53,20 € pour 39,90 €). « remise_fixe » = réduction de lot RÉELLE au paiement, en euros
        # (réductions automatiques « Offre Black Friday · 2/3 ardoises », remise_lots.py) : 2 x 39,90 -> 70,90 €, 3 x 39,90 -> 97,90 €.
        # La pastille (-25 %, -33 %, -39 %) est calculée par la page : 1 - prix payé / prix barré.
        ('palier', {'quantite': 1, 'titre': '1x Ardoise', 'badge': '', 'sous_titre': 'Un kit complet', 'remise': 0, 'remise_fixe': 0}),
        ('palier', {'quantite': 2, 'titre': '2x Ardoises', 'badge': '', 'sous_titre': 'Le plus populaire', 'remise': 0, 'remise_fixe': 8.9}),
        ('palier', {'quantite': 3, 'titre': '3x Ardoises', 'badge': '', 'sous_titre': 'Le plus avantageux', 'remise': 0, 'remise_fixe': 21.8}),
    ])),
    ('histoire', section('tdn-histoire', {
        'fond': 'creme', 'image_gauche': False, 'kicker': 'Une pause sans écran',
        'titre': "Une raison lumineuse de poser l'écran.",
        'texte': ("<p>Une feuille de papier finit vite au fond d'un tiroir. Ici, chaque trait s'illumine aussitôt : "
                  "l'enfant a envie d'essayer d'autres couleurs, d'autres lettres, d'autres idées.</p>"
                  "<p>L'ardoise sert aussi aux petits mots, au planning de la semaine ou à décorer la chambre. "
                  "Une fois l'idée terminée, on essuie et on recommence.</p>"),
        'image': 'tdn-dessin-anime.webp', 'alt': "Main qui dessine une fleur et un soleil lumineux sur l'ardoise LED"})),
    ('avantages', section('tdn-cartes', {'fond': 'beige', 'numeros': True, 'kicker': 'Un jeu créatif qui a du sens',
                                         'titre': 'Petites mains. Grandes idées.'}, [
        ('carte', {'titre': "Éveille l'envie de créer",
                   'texte': "La douce lumière LED fait briller chaque trait : dessiner, écrire et inventer ses motifs devient un jeu qui s'illumine."}),
        ('carte', {'titre': 'Un jeu qui fait travailler la main',
                   'texte': "En traçant lettres, formes et motifs, l'enfant exerce sa main et sa précision, tout en jouant."}),
        ('carte', {'titre': 'Une réussite qui se voit',
                   'texte': "Le trait de feutre devient un dessin qui brille, comme ce dinosaure tout vert : on a envie de finir, de montrer, puis de recommencer."}),
    ])),
    ('cadeau', section('tdn-histoire', {
        'fond': 'beige', 'image_gauche': True, 'fondu': True, 'kicker': 'Un cadeau qui sert vraiment',
        'titre': 'Ouvrez. Dessinez. Regardez briller.',
        'texte': ("<p>L'ardoise lumineuse plaît aux enfants qui aiment créer, et aux parents qui veulent plus de moments calmes "
                  "sans écran à la maison. Les feutres de couleur laissent place à tout, des animaux imaginaires aux petits mots doux.</p>"),
        'image': 'tdn-noel.jpg', 'alt': "Ardoise lumineuse avec un dessin « Joyeux Noël » au milieu des cadeaux"})),
    ('contenu_boite', section('tdn-cartes', {'fond': 'creme', 'numeros': False, 'kicker': 'Dans la boîte',
                                             'titre': "Tout ce qu'il faut pour commencer."}, [
        ('carte', {'titre': 'Ardoise lumineuse', 'texte': 'Ardoise en acrylique transparent avec socle lumineux et support.'}),
        ('carte', {'titre': 'Feutres de couleur', 'texte': "Des feutres faits pour dessiner et écrire nettement sur l'ardoise. Ajoutez 7 feutres en plus dans l'offre si vous en voulez davantage. [À VÉRIFIER : 7 ou 12 feutres de base]"}),
        ('carte', {'titre': 'Câble USB et chiffon', 'texte': "Branchez la lumière, essuyez l'ardoise et recommencez."}),
    ])),
    ('faq', section('tdn-faq', {
        'fond': 'beige', 'kicker': 'Questions fréquentes', 'titre': 'Bon à savoir.',
        'texte': 'Vous ne trouvez pas la réponse ? Écrivez-nous par e-mail.'}, [
        ('question', {'question': "Comment nettoyer l'ardoise ?",
                      'reponse': "<p>Passez le chiffon fourni sur l'ardoise sèche. Si besoin, humidifiez-le légèrement, puis séchez bien l'ardoise.</p>"}),
        ('question', {'question': "L'ardoise est-elle réutilisable ?",
                      'reponse': "<p>Oui. Dessins et textes s'effacent : l'enfant peut créer quelque chose de nouveau aussi souvent qu'il le veut.</p>"}),
        ('question', {'question': "Comment l'ardoise est-elle alimentée ?",
                      'reponse': "<p>Par le câble USB fourni, branché sur un chargeur USB, une batterie externe ou un ordinateur.</p>"}),
        ('question', {'question': "À quoi l'enfant peut-il l'utiliser ?",
                      'reponse': "<p>Dessin libre, lettres à s'entraîner, petits mots, plannings simples et décoration de la chambre.</p>"}),
        ('question', {'question': 'À partir de quel âge ?',
                      'reponse': "<p>[À VÉRIFIER] Âge et marquage CE à reprendre de la notice du fournisseur. Pour les plus jeunes, nous conseillons de jouer avec un adulte.</p>"}),
    ])),
    ('cta', section('tdn-cta', {'kicker': 'Prêt pour plus de jeu créatif ?', 'titre': 'Offrez-lui son ardoise lumineuse.',
                                'texte': 'Dessiner, écrire, effacer et recommencer, encore et encore.',
                                'bouton': 'Acheter', 'lien': '#tdn-achat'})),
    ('avis', section('tdn-avis', {
        'kicker': 'Leurs retours au quotidien', 'titre': "Avis sur l'ardoise", 'bouton': 'Écrire un avis', 'lien': '#',
        'note_vide': 'Note moyenne et répartition des étoiles : à brancher sur une application d’avis (ex. Judge.me) avec de vrais avis clients.',
        'texte_vide': "<p>Les avis des clients s'afficheront ici. La source affiche 25 avis à 4,9/5 : ce ne sont pas les nôtres, rien n'est recopié.</p>"})),
)

HEADER_GROUP = {'sections': {
    'tdn_annonce': {'type': 'tdn-annonce', 'settings': {'texte': ANNONCE}},
    'tdn_header': {'type': 'tdn-header', 'settings': {'menu': 'menu-ardoise', 'logo_hauteur': 40}}},
    'order': ['tdn_annonce', 'tdn_header'], 'name': 'Header group', 'type': 'header'}

FOOTER_GROUP = {'sections': {
    'tdn_footer': {'type': 'tdn-footer', 'settings': {
        'titre_menu': 'Raccourcis', 'menu': 'pied-ardoise', 'titre_texte': 'Le jeu qui apprend aux enfants à réfléchir',
        'texte': 'Des jouets STIM sans écran pour les enfants de 3 à 12 ans.', 'email': 'contact@tildane.com'}}},
    'order': ['tdn_footer'], 'name': 'Footer group', 'type': 'footer'}
