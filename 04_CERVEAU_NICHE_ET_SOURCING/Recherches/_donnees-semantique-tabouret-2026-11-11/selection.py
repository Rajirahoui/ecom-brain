# Sélection finale de la sémantique par page du méga menu tabouret de bar (2026-11-11).
# Règles de la formation (La Meute 9.7, leçon 14 de l'appli) :
#   - mots sémantiques (LSI) = proches du sujet, PAS des synonymes, glissés naturellement dans le texte ;
#   - 3 ou 4 questions par page, qui deviennent les H2/H3 ; une question ne sert qu'une fois sur tout le site ;
#   - des noms propres réels pour sortir du texte générique ;
#   - un prompt différent par collection (d'où des listes différentes, jamais un gabarit).
# Source des questions : G = suggestion Google FR relevée le 2026-11-11 (requête exacte dans `q`),
#                        C = question posée par un client (avis, forum), I = proposée (IA), à confirmer par les PAA.
# `client` = mots exacts des acheteurs, à reprendre tels quels (raw/avis-tabouret-de-bar-2026-11-11/).

S = {}

S['tabouret de bar'] = dict(
  lsi=['îlot central', 'plan de travail', 'plan snack', 'comptoir', "hauteur d'assise", 'repose-pieds', 'piètement',
       'assise rembourrée', 'dossier', 'vérin à gaz', 'coin repas', 'cuisine ouverte', 'petit-déjeuner', 'apéritif'],
  q=[('Quelle hauteur de tabouret de bar choisir ?', 'G', 'quelle hauteur de tabouret de bar choisir'),
     ('Combien mesure un tabouret de bar ?', 'G', 'combien mesure un tabouret de bar'),
     ('Pourquoi les tabourets de bar sont-ils hauts ?', 'G', 'pourquoi les tabourets de bar sont hauts'),
     ('Combien coûte un tabouret de bar ?', 'G', 'combien coûte un tabouret de bar')],
  noms=[], client=['la touche finale à ma cuisine', 'chacun se positionne selon son envie', "elle est devenue l'endroit où on parle"])

# ---------------- Chaises de bar
S['chaise de bar'] = dict(
  lsi=['dossier enveloppant', 'assise profonde', 'maintien du dos', 'accoudoirs', 'repas quotidien', 'chaises assorties',
       'salle à manger', 'coque', 'quatre pieds', 'patins de protection', 'confort prolongé', 'îlot'],
  q=[('Comment choisir une chaise de bar ?', 'G', 'comment choisir chaise de bar'),
     ('Quelle hauteur de chaise de bar pour un bar de 110 cm ?', 'G', 'quelle hauteur de chaise pour bar 110 cm'),
     ('Chaise de bar ou tabouret : que choisir pour manger tous les jours ?', 'C', 'Forum Construire, « Manger sur des tabourets bar, votre avis ? »')],
  noms=['Calligaris (cité par les acheteurs sur Forum Construire)'],
  client=['c pour manger midi et soir', "éviter les choses trop design sans dossier"])

S['chaise de bar bois'] = dict(
  lsi=['chêne massif', 'hêtre', 'noyer', 'bois courbé', 'veinage', 'finition huilée', 'vernis mat', 'cannage',
       'assise paillée', 'teinte naturelle', 'entretien à la cire', 'bois clair'],
  q=[('Bois massif ou placage : comment reconnaître une vraie chaise de bar en bois ?', 'C', 'avis : « les photos font apparaître du vrai bois alors qu’il s’agit d’une imitation »'),
     ('Comment entretenir une chaise de bar en bois ?', 'I', ''),
     ('Comment fabriquer une chaise de bar en bois ?', 'G', 'comment fabriquer une chaise de bar en bois')],
  noms=['Thonet (chaise de bistrot n° 14 en bois courbé, 1859)'], client=['Joli bois, assise confortable, un petit côté authentique'])

S['chaise de bar cuisine'] = dict(
  lsi=['îlot central', 'plan snack', 'hauteur plan de travail', 'cuisine ouverte', 'petit-déjeuner', 'préparation des repas',
       'entretien facile', 'assise lavable', 'dossier', 'repose-pieds', 'cuisine équipée', 'cuisiniste'],
  q=[('Quelle chaise pour un îlot central ?', 'G', 'quelle chaise pour ilot central'),
     ('Quelle chaise haute choisir pour un plan de travail snack ?', 'G', 'quel chaise haute choisir pour plan de travail cuisine snack'),
     ('Une chaise de bar convient-elle aux enfants ?', 'C', 'Forum Construire, « Tabourets pour ilot?? »')],
  noms=[], client=['nous mangeons tous les jours sur notre ilot de cuisine', 'chez les cuisinistes ils sont hors prix'])

S['chaise de bar rotin'] = dict(
  lsi=['fibre naturelle', 'tressage à la main', 'cannage', 'rotin naturel', 'bohème', 'esprit bord de mer', 'coussin d’assise',
       'structure en métal noir', 'légèreté', 'teinte miel', 'bistrot', 'ambiance vacances'],
  q=[('Rotin ou osier : quelle différence ?', 'I', ''),
     ('Une chaise de bar en rotin est-elle solide ?', 'I', ''),
     ('Comment entretenir une chaise de bar en rotin ?', 'I', '')],
  noms=['Indonésie (l’essentiel du rotin mondial y pousse)', 'Bloomingville (marque danoise, relevée dans les recherches)'], client=[])

S['chaise de bar pliante'] = dict(
  lsi=['gain de place', 'rangement facile', 'pliage en un geste', 'petite cuisine', 'studio', 'recevoir des invités',
       'places d’appoint', 'verrouillage', 'stabilité une fois dépliée', 'légère', 'assise rembourrée', 'accrochable au mur'],
  q=[('Une chaise de bar pliante est-elle stable ?', 'C', 'avis : « étonnamment stable »'),
     ('Où ranger des chaises de bar pliantes ?', 'I', ''),
     ('Chaise pliante ou tabouret pliant : que choisir pour un studio ?', 'I', '')],
  noms=['Fermob (chaises hautes pliantes, présent sur cette page Google)'], client=['en vu de recevoir du monde'])

S['chaise de bar réglable'] = dict(
  lsi=['vérin à gaz', 'manette de réglage', 'course du vérin', 'hauteur variable', 'position basse', 'position haute',
       'piètement rond', 'embase lestée', 'pivotante', 'classe du vérin', 'repose-pieds chromé', 'famille'],
  q=[('Comment baisser une chaise de bar ?', 'G', 'comment baisser une chaise de bar'),
     ('Quelle amplitude de réglage pour une chaise de bar ?', 'I', ''),
     ('Une chaise de bar réglable tient-elle en position haute ?', 'C', 'avis : « le vérin est redescendu »')],
  noms=['DIN 4550 (norme des vérins de siège, classes 1 à 4)'], client=['chacun a trouvé sa place et sa hauteur'])

S['chaise de bar extérieur'] = dict(
  lsi=['terrasse', 'mange-debout', 'aluminium', 'résine tressée', 'teck', 'traitement anti-UV', 'séchage rapide',
       'empilable', 'balcon', 'cuisine d’été', 'bord de piscine', 'polypropylène'],
  q=[('Quelle hauteur de tabouret pour une table haute ?', 'G', 'quelle hauteur de tabouret pour table haute'),
     ('Peut-on laisser une chaise de bar dehors toute l’année ?', 'C', 'avis : « ne doivent pas être sortis en extérieur (non mentionné) »'),
     ('Quel matériau résiste le mieux au soleil et à la pluie ?', 'I', '')],
  noms=['Fermob (mobilier d’extérieur français)'], client=['ne doivent pas être sortis en extérieur (non mentionné)'])

S['chaise de bar design'] = dict(
  lsi=['ligne épurée', 'pièce signature', 'coque moulée', 'acier chromé', 'piètement luge', 'contemporain', 'galbe',
       'couleur forte', 'mobilier d’architecte', 'salon', 'objet de déco', 'édition'],
  q=[('Comment reconnaître une chaise de bar design de qualité ?', 'I', ''),
     ('Design ou confortable : faut-il choisir ?', 'C', 'Forum Construire : « éviter les choses trop design sans dossier »'),
     ('Quelle chaise de bar design pour une petite cuisine ?', 'I', '')],
  noms=['Kartell', 'Magis'], client=['qu’on ne voit pas dans toute les maisons'])

S['chaise de bar noire'] = dict(
  lsi=['noir mat', 'acier thermolaqué', 'contraste', 'cuisine blanche', 'laiton', 'bois clair', 'esprit loft',
       'élégance sobre', 'traces de doigts', 'peinture époxy', 'structure tubulaire', 'cuisine contemporaine'],
  q=[('Quelle couleur de cuisine avec des chaises de bar noires ?', 'I', ''),
     ('Le noir mat marque-t-il les traces ?', 'I', ''),
     ('Métal noir ou bois noirci : que choisir ?', 'I', '')],
  noms=['Tolix (chaise A, Xavier Pauchard, 1934)'], client=[])

S['chaise de bar confortable'] = dict(
  lsi=['mousse haute densité', 'assise galbée', 'dossier enveloppant', 'soutien lombaire', 'accoudoirs', 'repose-pieds bien placé',
       'profondeur d’assise', 'rembourrage', 'longues soirées', 'repas en famille', 'tissu doux', 'maintien'],
  q=[("Quelle hauteur d'assise pour une chaise de bar ?", 'G', "quelle hauteur d'assise pour une chaise de bar"),
     ('Est-ce confortable de manger sur une chaise de bar tous les jours ?', 'C', 'Forum Construire : « pour les repas, à long terme, les chaises restent plus agréables »'),
     ('Quelle profondeur d’assise pour être bien assis ?', 'C', 'avis : « 31 cm et non 40 cm… on est très mal assis »')],
  noms=[], client=['on glisse', 'mal aux fesses', 'La mousse de l’assise très dense apporte un bon confort'])

S['chaise de bar verte'] = dict(
  lsi=['vert sauge', 'vert olive', 'vert émeraude', 'kaki', 'vert d’eau', 'ambiance végétale', 'laiton doré', 'bois naturel',
       'velours', 'cuisine blanche', 'touche de couleur', 'tons naturels'],
  q=[('Quelle cuisine avec des chaises de bar vertes ?', 'I', ''),
     ('Quel vert choisir : sauge, olive ou émeraude ?', 'I', ''),
     ('Le vert se marie-t-il avec le bois ?', 'I', '')],
  noms=[], client=[])

S['chaise de bar pivotante'] = dict(
  lsi=['rotation à 360°', 'platine de rotation', 'embase ronde', 'se lever facilement', 'conversation', 'retour automatique',
       'roulement', 'cuisine ouverte', 'pied central', 'stabilité', 'patin', 'silencieuse'],
  q=[('Comment bloquer une chaise de bar pivotante ?', 'G', 'comment bloquer un tabouret de bar'),
     ('Une chaise pivotante abîme-t-elle le sol ?', 'C', 'avis : « le caoutchouc… se détache… cela raye »'),
     ('Pivotante avec ou sans retour automatique ?', 'I', '')],
  noms=[], client=['un bruit strident quand ils tournent'])

S['chaise de bar beige'] = dict(
  lsi=['écru', 'crème', 'sable', 'lin', 'bouclette', 'chenille', 'tons naturels', 'bois clair', 'japandi', 'lumière douce',
       'déhoussable', 'traitement anti-taches'],
  q=[('Une chaise de bar beige est-elle salissante ?', 'I', ''),
     ('Bouclette, chenille ou lin : quel tissu beige choisir ?', 'I', ''),
     ('Comment éviter que le beige jaunisse au soleil ?', 'C', 'fiche concurrente : « éviter la lumière directe du soleil »')],
  noms=[], client=[])

S['chaise de bar tissu'] = dict(
  lsi=['tissu déperlant', 'polyester', 'bouclette', 'chenille', 'tissu chiné', 'coutures', 'mousse', 'confort chaleureux',
       'déhoussable', 'résistance à l’usure', 'boulochage', 'teinte'],
  q=[('Comment changer le tissu d’une chaise de bar ?', 'G', 'comment changer le tissu chaise de bar'),
     ('Comment nettoyer une tache sur une chaise de bar en tissu ?', 'C', 'avis : « une notice pour savoir comment les nettoyer si on fait des taches ? »'),
     ('Tissu ou simili cuir pour une cuisine ?', 'I', '')],
  noms=['Martindale (test d’usure des tissus, en tours)'], client=['tissu tendu de façon irrégulière, juste agraphé'])

S['chaise de bar scandinave'] = dict(
  lsi=['bois clair', 'hêtre', 'frêne', 'pieds compas', 'lignes épurées', 'tons pastel', 'blanc et bois', 'minimalisme',
       'hygge', 'lumière nordique', 'coque', 'assise tissu'],
  q=[('Qu’est-ce qui définit le style scandinave ?', 'I', ''),
     ('Quel bois pour une chaise de bar scandinave ?', 'I', ''),
     ('Comment associer chaises de bar scandinaves et cuisine blanche ?', 'I', '')],
  noms=['Hay (Danemark)', 'Muuto (Danemark)'], client=[])

S['chaise de bar avec accoudoir'] = dict(
  lsi=['maintien des bras', 'fauteuil de bar', 'assise enveloppante', 's’asseoir et se relever', 'seniors', 'confort de repas',
       'largeur', 'passer sous le plan', 'accoudoirs bas', 'cocooning', 'dossier haut', 'repose-pieds'],
  q=[('Comment monter une chaise de bar ?', 'G', 'comment monter une chaise de bar'),
     ('Les accoudoirs passent-ils sous le plan de travail ?', 'C', 'Forum Construire : « savoir si les dossiers passaient sous le plan de travail »'),
     ('Accoudoirs ou pas : que choisir pour les enfants ?', 'C', 'Forum Construire : « stable et avec accoudoirs pour les enfants »')],
  noms=[], client=['stable et avec accoudoirs pour les enfants'])

S['chaise de bar en osier'] = dict(
  lsi=['saule', 'vannerie', 'tressage', 'fibre végétale', 'naturel', 'artisanal', 'bohème chic', 'légèreté',
       'coussin', 'bord de mer', 'teinte blonde', 'patine'],
  q=[('Comment retaper des chaises de bar en osier ?', 'G', 'comment retaper des chaises de bar en osier et plastique'),
     ('L’osier supporte-t-il l’humidité d’une cuisine ?', 'I', ''),
     ('Osier naturel ou résine tressée ?', 'I', '')],
  noms=[], client=[])

S['chaise de bar 65 cm'] = dict(
  lsi=['hauteur snack', 'plan de travail à 90 cm', 'mi-hauteur', 'genoux sous le plan', '25 à 30 cm d’écart',
       'cuisine standard', 'îlot bas', 'enfants', 'dossier bas', 'pieds qui touchent le repose-pieds', 'assise fixe', 'mesurer avant d’acheter'],
  q=[('Quelle hauteur de chaise pour une table de 90 cm ?', 'G', 'quelle hauteur chaise pour table 90 cm'),
     ('65 ou 75 cm : quelle différence ?', 'I', ''),
     ('Comment mesurer la bonne hauteur d’assise ?', 'C', 'avis : « Hauteur d’assise sur le site 54 à 74 cm La réalité 62 cm a 80 cm »')],
  noms=['Kartell Masters (version 65 cm, Starck et Eugeni Quitllet)'], client=['Ne pas faire confiance aux dimensions'])

S['chaise de bar cuir'] = dict(
  lsi=['cuir pleine fleur', 'croûte de cuir', 'patine', 'cuir vieilli', 'cognac', 'surpiqûres', 'entretien au lait',
       'chrome brossé', 'capitonnage', 'toucher', 'durabilité', 'simili cuir'],
  q=[('Comment nettoyer des chaises de bar en simili cuir blanc ?', 'G', 'comment nettoyer des chaises de bar en simili cuir blanc'),
     ('Cuir véritable, croûte de cuir ou simili : comment faire la différence ?', 'C', 'avis : « La croûte de cuir est du similicuir… vous jouez sur les mots »'),
     ('Le cuir craquelle-t-il avec le temps ?', 'C', 'avis : « le simili cuir a commencé à craqueler »')],
  noms=['Chesterfield (capitonnage)'], client=['La croûte de cuir est du similicuir', 'soit disant tout cuir'])

S['chaise de bar terracotta'] = dict(
  lsi=['rouille', 'brique', 'ocre', 'argile', 'ambiance méditerranéenne', 'velours côtelé', 'tons chauds', 'bois naturel',
       'béton ciré', 'cuisine blanche', 'touche de couleur', 'laiton'],
  q=[('Avec quelles couleurs associer le terracotta ?', 'I', ''),
     ('Terracotta en velours ou en tissu ?', 'I', ''),
     ('Le terracotta passe-t-il de mode ?', 'I', '')],
  noms=[], client=[])

S['chaise de bar velours'] = dict(
  lsi=['velours côtelé', 'velours ras', 'toucher doux', 'capitonnage', 'Art déco', 'piètement doré', 'reflets', 'brosse douce',
       'cocooning', 'tons profonds', 'poils d’animaux', 'résistance Martindale'],
  q=[('Comment entretenir une chaise de bar en velours ?', 'C', 'avis : « le velours tient bien, simple au nettoyage »'),
     ('Le velours est-il adapté à une cuisine ?', 'I', ''),
     ('Velours côtelé ou velours ras ?', 'I', '')],
  noms=['Art déco'], client=['un velours qui fait très "synthétique"', 'agréable au toucher'])

# ---------------- Par matière
S['tabouret de bar bois'] = dict(
  lsi=['bois massif', 'chêne', 'acacia', 'teck', 'bois brut', 'bois recyclé', 'assise ronde', 'finition naturelle',
       'chaleur', 'rustique', 'nœuds du bois', 'huile de protection'],
  q=[('Comment stabiliser des tabourets de bar en bois ?', 'G', 'comment stabiliser des tabouret de bar en bois'),
     ('Comment relooker un tabouret de bar en bois ?', 'G', 'comment relooker tabouret de bar en bois'),
     ('Quel bois résiste le mieux en cuisine ?', 'I', '')],
  noms=['Thonet'], client=['tout est en vrai bois naturel', 'le bois a travaillé et a craquelé'])

S['tabouret de bar industriel'] = dict(
  lsi=['acier brut', 'métal noir', 'style atelier', 'loft', 'rivets', 'bois recyclé', 'patine', 'soudures apparentes',
       'esprit usine', 'brique', 'manivelle', 'repose-pieds en barre'],
  q=[('Comment fabriquer un tabouret de bar industriel ?', 'G', 'comment fabriquer un tabouret de bar industriels'),
     ('Le style industriel convient-il à une petite cuisine ?', 'I', ''),
     ('Métal brut ou thermolaqué : lequel rouille le moins ?', 'C', 'avis : « points de rouille (peinture trop légère) »')],
  noms=['Tolix (Xavier Pauchard, Autun, 1934)'], client=['points de rouille'])

S['tabouret de bar rotin'] = dict(
  lsi=['fibre naturelle', 'tressage', 'cannage', 'bohème', 'bord de mer', 'teinte miel', 'structure métal', 'légèreté',
       'coussin', 'vacances', 'naturel', 'résine tressée'],
  q=[('Le rotin est-il solide pour un tabouret de bar ?', 'I', ''),
     ('Comment nettoyer un tabouret en rotin ?', 'I', ''),
     ('Rotin naturel ou synthétique : que choisir ?', 'I', '')],
  noms=['Indonésie'], client=[])

S['tabouret de bar cuir'] = dict(
  lsi=['cuir véritable', 'cuir pleine fleur', 'cuir vieilli', 'camel', 'chrome brossé', 'surpiqûres', 'patine', 'cuir de vachette',
       'entretien', 'assise rembourrée', 'club', 'élégance'],
  q=[('Comment changer le cuir d’un tabouret de bar ?', 'G', 'comment changer le cuir d un tabouret de bar'),
     ('Comment retapisser l’assise d’un tabouret de bar en cuir ?', 'G', "comment retapisser l'assise de tabouret de bar en cuir"),
     ('Le cuir est-il vraiment plus durable que le simili ?', 'C', 'avis : « nous aurions préféré… en cuir véritable »')],
  noms=['Club (fauteuil club)'], client=['soit disant tout cuir', 'on dirait vraiment un simili cuir'])

S['tabouret de bar métal'] = dict(
  lsi=['acier thermolaqué', 'inox brossé', 'chrome', 'piètement', 'soudure', 'structure tubulaire', 'embouts', 'patins',
       'résistance', 'facile à nettoyer', 'empilable', 'finition mate'],
  q=[('Quels sont les différents modèles de pieds de tabouret de bar ?', 'G', 'quels sont les differents modèles de pieds des tabouret bar'),
     ('Comment nettoyer les pieds d’un tabouret de bar ?', 'G', 'comment nettoyer les pieds de tabouret de bar'),
     ('Un tabouret en métal raye-t-il le sol ?', 'C', 'avis : « cela raye le métal »')],
  noms=['Bertoia (tabouret en fil d’acier, Knoll)'], client=['Les plateaux en acier brossé sont rayés'])

S['tabouret de bar bois et métal'] = dict(
  lsi=['assise en bois', 'piètement acier', 'contraste des matières', 'style industriel', 'chêne et noir', 'robuste',
       'facile à vivre', 'vis apparentes', 'embouts', 'compact', 'atelier', 'loft'],
  q=[('Comment monter un tabouret de bar ?', 'G', 'comment monter un tabouret de bar'),
     ('Bois et métal : quelle couleur de pied choisir ?', 'I', ''),
     ('Le bois d’assise se raye-t-il ?', 'C', 'avis : « coups sur le bois de l’assise »')],
  noms=[], client=[])

S['tabouret de bar tissu'] = dict(
  lsi=['tissu chiné', 'bouclette', 'chenille', 'microfibre', 'déperlant', 'coutures', 'mousse dense', 'chaleur',
       'déhoussable', 'boulochage', 'coloris', 'housse'],
  q=[('Comment recouvrir un tabouret de bar ?', 'G', 'comment recouvrir un tabouret de bar'),
     ('Comment faire une housse de tabouret de bar ?', 'G', 'comment faire une housse de tabouret de bar'),
     ('Le tissu est-il plus confortable que le simili ?', 'C', 'avis : « j’ai choisi du tissu pour plus de confort »')],
  noms=['Martindale'], client=['Pour ce genre de tissus, prévoir une mousse plus dense'])

S['tabouret de bar velours'] = dict(
  lsi=['velours côtelé', 'velours ras', 'toucher doux', 'capitonné', 'piètement doré', 'Art déco', 'reflets', 'cocooning',
       'brosse', 'tons profonds', 'poils d’animaux', 'élégance'],
  q=[('Comment nettoyer un tabouret de bar en velours ?', 'G', 'comment nettoyer des tabouret de bar'),
     ('Le velours se tache-t-il facilement ?', 'C', 'avis : « simple au nettoyage » / « tache »'),
     ('Velours et chat : bonne idée ?', 'I', '')],
  noms=['Art déco'], client=['Matière hyper agréable au toucher avec un effet velours'])

S['tabouret de bar osier'] = dict(
  lsi=['saule', 'vannerie', 'tressage', 'artisanal', 'naturel', 'bohème', 'légèreté', 'coussin', 'teinte blonde', 'patine',
       'esprit campagne', 'bord de mer'],
  q=[('Comment retaper un tabouret en osier ?', 'I', ''),
     ('L’osier se casse-t-il avec le temps ?', 'I', ''),
     ('Osier ou rotin pour une cuisine ?', 'I', '')],
  noms=[], client=[])

S['tabouret de bar transparent'] = dict(
  lsi=['polycarbonate', 'plexiglas', 'effet invisible', 'petite cuisine', 'légèreté visuelle', 'fumé', 'rayures',
       'traces de doigts', 'coque', 'luminosité', 'transparence', 'chocs'],
  q=[('Un tabouret transparent se raye-t-il ?', 'C', 'avis : « Le plexiglass de l’assise… comportent des rayures »'),
     ('Polycarbonate ou plexiglas : quelle différence ?', 'I', ''),
     ('Le transparent jaunit-il au soleil ?', 'I', '')],
  noms=['Kartell Charles Ghost (Philippe Starck)'], client=['gare aux traces de doigts', 'les rivets de jeans… ça raye'])

S['tabouret de bar plastique'] = dict(
  lsi=['polypropylène', 'coque moulée', 'empilable', 'léger', 'lavable', 'couleurs vives', 'résistant à l’eau', 'enfants',
       'terrasse', 'injection', 'entretien facile', 'pas cher'],
  q=[('Un tabouret en plastique est-il solide ?', 'C', 'avis : « c’est du plastique qui se désagrège au bout de 3 ans »'),
     ('Peut-on mettre un tabouret en plastique dehors ?', 'I', ''),
     ('Comment nettoyer un tabouret en plastique ?', 'I', '')],
  noms=['Kartell One More (Philippe Starck)'], client=['assise plastique rayée'])

# ---------------- Par fonction
S['tabouret de bar pliant'] = dict(
  lsi=['mécanisme de pliage', 'se range à plat', 'gain de place', 'appoint', 'studio', 'recevoir', 'verrouillage', 'léger',
       'stabilité', 'marchepied', 'derrière une porte', 'balcon'],
  q=[('Un tabouret de bar pliant est-il stable ?', 'C', 'avis : « Malgré sa conception légère… étonnamment stable »'),
     ('Où acheter un tabouret de bar pliant en magasin à Paris ?', 'G', 'peut-on acheter tabouret de bar pliant en magasin à paris'),
     ('Quelle hauteur pour un tabouret pliant ?', 'I', '')],
  noms=[], client=['se range facilement'])

S['tabouret de bar réglable'] = dict(
  lsi=['vérin à gaz', 'manette', 'hauteur variable', 'course', 'position haute', 'chacun sa hauteur', 'classe du vérin',
       'embase ronde', 'pivotant', 'enfants', 'plan de travail', 'cache-vérin'],
  q=[('Pourquoi mon tabouret de bar descend-il tout seul ?', 'G', 'pourquoi mon tabouret de bar descend tout seul'),
     ('Comment réparer un vérin de tabouret de bar ?', 'G', 'comment réparer un vérin de tabouret de bar'),
     ('Comment baisser un tabouret de bar ?', 'G', 'comment baisser un tabouret de bar')],
  noms=['DIN 4550 (classes de vérin)'], client=['le vérin est redescendu', 'redescend jusqu’en bas'])

S['tabouret de bar pivotant'] = dict(
  lsi=['rotation à 360°', 'platine', 'roulement', 'se lever sans reculer', 'conversation', 'grincement', 'pied central',
       'embase', 'cuisine ouverte', 'retour automatique', 'graisse', 'silence'],
  q=[('Comment réparer un tabouret de bar qui grince ?', 'G', 'comment réparer un tabouret de bar qui grince'),
     ('Comment démonter le pied d’un tabouret de bar ?', 'G', "comment demonter le pied d'un tabouret de bar"),
     ('Pivotant et réglable : est-ce plus fragile ?', 'C', 'avis : « Gros bruit en rotation »')],
  noms=[], client=['un bruit strident quand ils tournent'])

S['tabouret de bar 65 cm'] = dict(
  lsi=['hauteur snack', 'plan de travail à 90 cm', 'mi-hauteur', 'îlot standard', '25 à 30 cm sous le plan',
       'genoux', 'repose-pieds', 'mesure au sol', 'assise fixe', 'cuisine', 'enfants', 'hauteur d’assise réelle'],
  q=[('Quelle hauteur de tabouret pour un plan de travail de 90 cm ?', 'G', 'quelle hauteur tabouret pour plan de travail 90 cm'),
     ('Quelle hauteur de tabouret pour un îlot de 90 cm ?', 'G', 'quelle hauteur tabouret pour ilot 90 cm'),
     ('Un tabouret de 65 cm convient-il à un bar ?', 'I', '')],
  noms=[], client=['la hauteur de 68 cm est peu haute pour un plan de 90 cm'])

S['tabouret de bar avec dossier'] = dict(
  lsi=['dossier bas', 'dossier haut', 'maintien lombaire', 'soutien du dos', 'repas', 'confort', 'passe sous le plan',
       'sécurité des enfants', 'dossier ajouré', 'coque', 'assise enveloppante', 'repose-pieds'],
  q=[('Comment recouvrir un tabouret de bar avec dossier ?', 'G', 'comment recouvrir un tabouret de bar avec dossier'),
     ('Le dossier passe-t-il sous le plan de travail ?', 'C', 'Forum Construire : « si les dossiers passaient sous le plan de travail »'),
     ('Dossier bas ou haut : que choisir pour manger ?', 'C', 'avis : « le dossier est trop bas pour avoir une assise confortable »')],
  noms=[], client=['Le dossier est suffisamment haut pour reposer son dos'])

S['tabouret de bar avec accoudoir'] = dict(
  lsi=['fauteuil de bar', 'appui des bras', 'se relever', 'seniors', 'assise enveloppante', 'cocooning', 'largeur',
       'accoudoirs bas', 'confort de repas', 'dossier', 'stabilité', 'rembourrage'],
  q=[('Les accoudoirs gênent-ils sous un îlot ?', 'I', ''),
     ('Un tabouret à accoudoirs est-il plus sûr pour les enfants ?', 'C', 'Forum Construire : « avec accoudoirs pour les enfants »'),
     ('Quelle largeur prévoir par tabouret à accoudoirs ?', 'I', '')],
  noms=[], client=[])

S['tabouret de bar sans dossier'] = dict(
  lsi=['assise ronde', 'se glisse sous le plan', 'gain de place', 'minimaliste', 'petite cuisine', 'appoint', 'léger',
       'repose-pieds', 'assise fixe', 'apéritif', 'comptoir', 'pied central'],
  q=[('Comment couper les pieds d’un tabouret trop haut ?', 'G', "comment couper les pieds d'un tabouret trop haut"),
     ('Comment habiller un tabouret de bar rond ?', 'G', 'comment habiller un tabouret de bar rond en cuir'),
     ('Sans dossier, est-ce confortable pour manger ?', 'C', 'Forum Construire : « éviter… sans dossier… pour le petit déj ou le repas »')],
  noms=[], client=[])

# ---------------- Par couleur
S['tabouret de bar noir'] = dict(
  lsi=['noir mat', 'noir laqué', 'contraste', 'laiton', 'cuisine blanche', 'bois clair', 'élégance', 'intemporel',
       'poussière visible', 'acier thermolaqué', 'cuisine contemporaine', 'graphique'],
  q=[('Avec quelle cuisine associer des tabourets noirs ?', 'I', ''),
     ('Noir mat ou noir brillant ?', 'I', ''),
     ('Un tabouret noir montre-t-il la poussière ?', 'I', '')],
  noms=[], client=[])

S['tabouret de bar blanc et bois'] = dict(
  lsi=['scandinave', 'bois clair', 'hêtre', 'chêne naturel', 'lumineux', 'douceur', 'cuisine blanche', 'pieds compas',
       'nordique', 'frais', 'naturel', 'minimaliste'],
  q=[('Comment rénover un tabouret de cuisine en bois blanc ?', 'G', 'comment rénover un tabouret de cuisine en bois blanc'),
     ('Blanc et bois avec une cuisine noire ?', 'I', ''),
     ('Le blanc se salit-il vite ?', 'C', 'avis : « je regrette les tâches brunes… sur les dossiers blancs »')],
  noms=[], client=[])

S['tabouret de bar blanc'] = dict(
  lsi=['blanc laqué', 'blanc cassé', 'lumineux', 'simili cuir blanc', 'taches', 'nettoyage', 'cuisine noire', 'contraste',
       'moderne', 'pureté', 'polypropylène', 'cuisine épurée'],
  q=[('Quelle couleur de tabouret avec une cuisine noire laquée ?', 'G', 'quelle couleur de tabouret avec une cuisine noire laquée'),
     ('Comment garder un tabouret blanc propre ?', 'C', 'avis : « LE REVETEMENT TACHE EN PROFONDEUR… NE PAS PRENDRE EN BLANC »'),
     ('Blanc pur ou blanc cassé ?', 'C', 'avis : « La couleur n’était pas blanche mais blanc cassé »')],
  noms=[], client=['NE PAS PRENDRE EN BLANC', 'blanc cassé'])

S['tabouret de bar noir et bois'] = dict(
  lsi=['noyer', 'chêne foncé', 'métal noir', 'contraste', 'industriel', 'chaleureux', 'loft', 'bois naturel',
       'élégance', 'cuisine noire', 'graphique', 'mat'],
  q=[('Quels tabourets pour une cuisine noir et bois ?', 'G', 'quels tabourets pour une cuisine noir et bois'),
     ('Noir et bois : style industriel ou scandinave ?', 'I', ''),
     ('Quel bois avec du noir ?', 'I', '')],
  noms=[], client=[])

S['tabouret de bar rouge'] = dict(
  lsi=['rouge cerise', 'bordeaux', 'lie-de-vin', 'diner américain', 'années 50', 'chromé', 'skaï', 'rétro', 'pop',
       'cuisine blanche', 'couleur vive', 'vintage'],
  q=[('Avec quelle cuisine associer des tabourets rouges ?', 'I', ''),
     ('Comment mettre un tissu rouge sur des tabourets de bar ronds ?', 'G', 'comment mettre un tissu rouge sur tabourets de bar rond'),
     ('Rouge vif ou bordeaux ?', 'C', 'avis : « Le modèle de couleur lie de vin en photo est vendu comme rouge »')],
  noms=['Diner américain des années 50'], client=['Le modèle de couleur lie de vin en photo est vendu comme rouge'])

S['tabouret de bar beige'] = dict(
  lsi=['écru', 'crème', 'sable', 'taupe', 'bouclette', 'chenille', 'lin', 'tons naturels', 'japandi', 'pied noir',
       'pied doré', 'douceur'],
  q=[('Un tabouret beige va-t-il avec une cuisine blanche ?', 'I', ''),
     ('Beige, crème ou écru : quelle différence ?', 'I', ''),
     ('Le tissu beige est-il salissant ?', 'I', '')],
  noms=['Japandi (style japonais et scandinave)'], client=[])

S['tabouret de bar vert'] = dict(
  lsi=['vert sauge', 'vert olive', 'vert émeraude', 'kaki', 'vert d’eau', 'vert anis', 'végétal', 'laiton', 'bois',
       'velours', 'nature', 'apaisant'],
  q=[('Quel vert choisir pour des tabourets de cuisine ?', 'I', ''),
     ('Tabourets verts avec une cuisine en bois ?', 'I', ''),
     ('Le vert sauge est-il tendance ?', 'I', '')],
  noms=[], client=[])

S['tabouret de bar gris'] = dict(
  lsi=['gris anthracite', 'gris perle', 'gris clair', 'béton ciré', 'neutre', 'tissu chiné', 'simili', 'cuisine blanche',
       'cuisine bois', 'intemporel', 'facile à associer', 'discret'],
  q=[('Quelle couleur de tabouret de bar avec sa cuisine ?', 'G', 'quelle couleur de tabouret de bar avec cuisine'),
     ('Gris clair ou anthracite ?', 'I', ''),
     ('Le gris est-il salissant ?', 'I', '')],
  noms=[], client=[])

S['tabouret de bar bleu'] = dict(
  lsi=['bleu nuit', 'bleu marine', 'bleu pétrole', 'bleu ciel', 'turquoise', 'laiton doré', 'bois clair', 'velours',
       'cuisine blanche', 'profondeur', 'élégance', 'bord de mer'],
  q=[('Quelle cuisine avec des tabourets bleus ?', 'I', ''),
     ('Bleu nuit ou bleu marine ?', 'I', ''),
     ('Le bleu se marie-t-il avec le bois ?', 'I', '')],
  noms=[], client=[])

S['tabouret de bar bleu canard'] = dict(
  lsi=['bleu pétrole', 'vert-bleu', 'jaune moutarde', 'velours', 'laiton', 'bois foncé', 'profond', 'ambiance cosy',
       'cuisine blanche', 'Art déco', 'contraste', 'chaleureux'],
  q=[('Avec quelles couleurs associer le bleu canard ?', 'I', ''),
     ('Bleu canard et jaune moutarde : bonne idée ?', 'I', ''),
     ('Bleu canard ou bleu pétrole ?', 'I', '')],
  noms=['Art déco'], client=[])

S['tabouret de bar marron'] = dict(
  lsi=['cognac', 'camel', 'chocolat', 'cuir vieilli', 'noyer', 'chaleureux', 'vintage', 'club', 'patine', 'brun',
       'esprit bistrot', 'tons naturels'],
  q=[('Avec quelle cuisine associer des tabourets marron ?', 'I', ''),
     ('Cognac ou chocolat : quel marron choisir ?', 'I', ''),
     ('Le marron fait-il daté ?', 'I', '')],
  noms=[], client=[])

# ---------------- Par style
S['tabouret de bar design'] = dict(
  lsi=['ligne épurée', 'pièce maîtresse', 'designer', 'coque moulée', 'piètement luge', 'contemporain', 'original',
       'couleur', 'galbe', 'édition', 'objet', 'architecture'],
  q=[('Comment choisir un tabouret de bar design ?', 'I', ''),
     ('Design et confort sont-ils compatibles ?', 'C', 'Forum Construire : « éviter les choses trop design sans dossier »'),
     ('Un tabouret design vaut-il son prix ?', 'C', 'Forum Construire : « 300 € le tabouret, pour moi c’est du vol »')],
  noms=['Magis Bombo (Stefano Giovannoni, 1997)', 'Bertoia'], client=['qu’on ne voit pas dans toute les maisons'])

S['tabouret de bar scandinave'] = dict(
  lsi=['bois clair', 'hêtre', 'frêne', 'pieds compas', 'blanc', 'tons pastel', 'minimalisme', 'hygge', 'coque',
       'lignes simples', 'nordique', 'lumière'],
  q=[('Comment reconnaître un tabouret de bar scandinave ?', 'I', ''),
     ('Scandinave avec une cuisine moderne ?', 'I', ''),
     ('Quel bois pour le style scandinave ?', 'I', '')],
  noms=['Hay', 'Muuto'], client=[])

S['tabouret de bar design italien'] = dict(
  lsi=['savoir-faire', 'finitions', 'Milan', 'élégance', 'polycarbonate', 'cuir', 'acier chromé', 'lignes fluides',
       'designer', 'haut de gamme', 'luxe discret', 'hôtel'],
  q=[('Quelles marques de tabourets de bar italiens ?', 'I', ''),
     ('Comment reconnaître un vrai design italien ?', 'I', ''),
     ('Un tabouret italien est-il plus solide ?', 'I', '')],
  noms=['Kartell', 'Magis', 'Calligaris', 'Pedrali', 'Salone del Mobile (Milan)'], client=[])

S['tabouret de bar vintage'] = dict(
  lsi=['années 50', 'années 70', 'bistrot', 'diner américain', 'skaï', 'chromé', 'patine', 'cuir vieilli', 'rétro',
       'manivelle', 'brocante', 'atelier'],
  q=[('Où trouver un tabouret de bar vintage ?', 'I', ''),
     ('Vintage, rétro ou industriel : quelle différence ?', 'I', ''),
     ('Comment donner un style vintage à sa cuisine ?', 'I', '')],
  noms=['Tolix', 'diner américain'], client=[])

S['tabouret de bar moderne'] = dict(
  lsi=['lignes sobres', 'contemporain', 'cuisine ouverte', 'îlot', 'finition mate', 'tons neutres', 'élégant',
       'polyvalent', 'confort', 'design simple', 'intérieur actuel', 'facile à associer'],
  q=[('Quel tabouret de bar choisir ?', 'G', 'quel tabouret de bar choisir'),
     ('Moderne ou contemporain : quelle différence ?', 'I', ''),
     ('Quel tabouret moderne pour une cuisine ouverte ?', 'I', '')],
  noms=[], client=[])

# ---------------- Par usage
S['tabouret de bar cuisine'] = dict(
  lsi=['îlot central', 'plan snack', 'cuisine ouverte', 'coin repas', 'petit-déjeuner', 'préparation', 'enfants',
       '60 cm par personne', 'espace pour les jambes', 'cuisiniste', 'cuisine équipée', 'convivialité'],
  q=[('Combien de tabourets pour un îlot ?', 'G', 'combien de tabouret pour un ilot'),
     ('Quel tabouret de bar choisir pour la cuisine ?', 'G', 'quel tabouret de bar choisir pour cuisine'),
     ('Combien de cm entre un tabouret et une table haute ?', 'G', 'combien de cm entre un tabouret et une table haute')],
  noms=[], client=['ma fille adore se trouver sur un de ses sieges pendant que je cuisine', 'nous mangeons tous les jours sur notre ilot'])

S['tabouret de bar extérieur'] = dict(
  lsi=['terrasse', 'mange-debout', 'aluminium', 'résine tressée', 'teck', 'anti-UV', 'pluie', 'empilable', 'jardin',
       'cuisine d’été', 'piscine', 'séchage rapide'],
  q=[('Quelle hauteur de tabouret pour un mange-debout ?', 'G', 'quelle hauteur de tabouret pour mange debout'),
     ('Quel matériau pour un tabouret qui reste dehors ?', 'I', ''),
     ('Comment protéger ses tabourets l’hiver ?', 'I', '')],
  noms=['Fermob'], client=['ne doivent pas être sortis en extérieur (non mentionné)'])

S['tabouret de bar professionnel'] = dict(
  lsi=['CHR', 'usage intensif', 'bar', 'restaurant', 'comptoir', 'acier soudé', 'empilable', 'charge maximale',
       'entretien rapide', 'classement au feu', 'EN 16139', 'tarifs pro'],
  q=[('Quelle hauteur de tabouret pour un comptoir de 110 cm ?', 'G', 'quel tabouret pour une table de 110cm de haut'),
     ('Quelle norme pour un tabouret de bar professionnel ?', 'I', ''),
     ('Quel tabouret résiste à un usage intensif ?', 'I', '')],
  noms=['EN 16139 (sièges à usage non domestique)', 'Metro (fournisseur des pros, présent sur cette page Google)'], client=[])
