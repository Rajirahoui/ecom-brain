// Fiches issues d'AliExpress. Relevé du 7 septembre 2026, sur les pages fr.aliexpress.com.
// Chaque valeur vient du tableau de caractéristiques, du sélecteur de variantes ou d'un
// visuel coté de la fiche fournisseur. Les contradictions du fournisseur sont conservées
// telles quelles dans `unknowns` : on ne tranche pas à sa place.
import { size, SHIPPING_DRAFT, WARRANTY_LEGAL, RETURN_GUARANTEE } from './products.shared.mjs';

export const ALIEXPRESS = [
  // ─────────────────────────────────────────────────────────────────────────
  {
    dir: 'ae-1005010439434189',
    assetDir: 'ae-1005010439434189',
    name: 'Pivot 350',
    heading: 'Applique murale LED orientable Pivot 350, 20 à 50 cm',
    category: 'Appliques murales',
    colorLabel: 'Version',
    sizeLabel: 'Longueur',
    defaultColor: 'detecteur',
    colors: {
      detecteur: { label: 'Avec détecteur', g: ['#4A4744', '#26241F'], tile: '#3A3733', pitch: 'La version à détecteur s’allume au passage : le fournisseur l’annonce sous le nom « Sensor ».' },
      filaire: { label: 'Sans détecteur', g: ['#4A4744', '#26241F'], tile: '#57534E', pitch: 'La version « Wiring » se commande par l’interrupteur du circuit, sans détecteur de mouvement.' }
    },
    sizes: [
      size('s', '20 cm', '12 W annoncés', 20, 'la plus courte', 'À 20 cm, l’applique reste un point lumineux discret, pour un couloir ou une entrée. Puissance annoncée : 12 W.', 'Format court'),
      size('m', '30 cm', '18 W annoncés', 30, 'format intermédiaire', 'À 30 cm, l’applique se lit comme une barre horizontale au-dessus d’une porte ou d’un lit. Puissance annoncée : 18 W.', 'Format intermédiaire'),
      size('l', '40 cm', '24 W annoncés', 40, 'format large', 'À 40 cm, l’applique devient un élément visible de la façade ou du mur. Puissance annoncée : 24 W.', 'Format large'),
      size('xl', '50 cm', '30 W annoncés', 50, 'la plus longue', 'À 50 cm, c’est le format le plus imposant de la série. Puissance annoncée : 30 W.', 'Format long')
    ],
    // Galerie Estrora : serie generee le 07/09 en img2img ChatGPT a partir des photos
    // fournisseur, recette carrousel du cerveau TECHNIQUE. Aucune valeur nouvelle n'y est
    // gravee : les cotes et les puissances sont celles du tableau fournisseur.
    views: [
      ['../carrousels/pivot-350-v1/01-cover.png', 'L’applique', 'Applique murale LED noire allumée sur un mur d’entrée, détecteur visible sous le corps'],
      ['../carrousels/pivot-350-v1/02-ambiance-entree.png', 'À l’entrée', 'L’applique éclaire une porte d’entrée à la tombée du jour'],
      ['../carrousels/pivot-350-v1/03-detail-produit.png', 'Le corps', 'Vue rapprochée du corps en aluminium, du diffuseur et du détecteur'],
      ['../carrousels/pivot-350-v1/04-rotation-350.png', 'Rotation 350°', 'Schéma de la rotation du corps sur 350°, du plafond vers le sol'],
      ['../carrousels/pivot-350-v1/05-eclairage-acces.png', 'Sur les marches', 'La lumière descend sur les marches d’un accès extérieur'],
      ['../carrousels/pivot-350-v1/06-avec-sans-detecteur.png', 'Les deux versions', 'Comparaison de la version avec détecteur et de la version sans détecteur'],
      ['../carrousels/pivot-350-v1/07-design-sans-detecteur.png', 'Sans détecteur', 'La version sans détecteur, montée près d’une porte'],
      ['../carrousels/pivot-350-v1/08-guide-tailles.png', 'Les quatre formats', 'Guide des formats : 20 cm 12 W, 30 cm 18 W, 40 cm 24 W, 50 cm 30 W, hauteur 16 cm, profondeur 13 cm']
    ],
    sections: [
      ['../sections/pivot-350-v1/01-entree-accueillante.png', 'L’applique allumée au-dessus d’un accès extérieur, le soir'],
      ['../sections/pivot-350-v1/02-orientation-reelle.png', 'Le corps orienté vers le bas, la lumière rasant le mur'],
      ['../sections/pivot-350-v1/03-finition-de-jour.png', 'La finition en aluminium noir, vue de jour']
    ],
    shortDesc: 'Une applique murale LED en aluminium, orientable sur 350°, proposée en quatre longueurs et en deux versions : avec ou sans détecteur de mouvement. Indice de protection annoncé IP65.',
    bullets: [
      'Installation facile sur platine murale.',
      '20, 30, 40 ou 50 cm. Hauteur 16 cm.',
      'Noir mat : s’accorde à tout décor.',
      'LED intégrée, aucune ampoule à acheter.',
    ],
    badges: ['20 à 50 cm', 'Aluminium', 'IP65 annoncé', 'Orientable 350°'],
    specs: [
      ['Type', 'Applique murale à LED intégrée'],
      ['Matière du corps', 'Aluminium'],
      ['Longueurs proposées', '20, 30, 40 et 50 cm'],
      ['Hauteur', '16 cm'], ['Profondeur', '13 cm'],
      ['Orientation', '350° selon le schéma fournisseur'],
      ['Puissances annoncées', '12 W (20 cm), 18 W (30 cm), 24 W (40 cm), 30 W (50 cm)'],
      ['Température de lumière', 'Blanc chaud, seule option proposée'],
      ['Tension indiquée', '220 V'],
      ['Indice de protection annoncé', 'IP65'],
      ['Détecteur de mouvement', 'Selon la version choisie'],
      ['Origine indiquée', 'Chine'], ['Référence fournisseur', 'Mood light']
    ],
    carton: [
      ['Applique murale', '1, dans la longueur et la version choisies'],
      ['Source lumineuse', 'LED intégrée, non remplaçable'],
      ['Visserie de fixation', 'non communiquée par le fournisseur'],
      ['Notice', 'non communiquée par le fournisseur']
    ],
    pose: [
      ['1. Couper le courant', 'au disjoncteur'],
      ['2. Fixer la platine', 'sur un support plein'],
      ['3. Raccorder', 'phase, neutre, terre'],
      ['Raccordement extérieur', 'électricien conseillé']
    ],
    details: [
      ['Le corps orientable', 'Le schéma fournisseur annonce une rotation de 350° : le faisceau se dirige vers le haut, vers le bas ou en éclairage rasant.'],
      ['Les quatre longueurs', '20, 30, 40 et 50 cm, toutes avec la même hauteur de 16 cm et la même profondeur de 13 cm.'],
      ['Les deux versions', 'Une version à détecteur de mouvement et une version sans, à choisir avant la commande : elles ne se transforment pas l’une en l’autre.'],
      ['La lumière', 'Une seule température est proposée par le fournisseur : le blanc chaud.'],
      ['L’aluminium', 'Le corps est annoncé en aluminium. Aucune information n’est donnée sur le traitement de surface.'],
      ['L’usage extérieur', 'Le fournisseur annonce un indice IP65. Nous reprenons cette valeur en la présentant comme une annonce fournisseur, pas comme un essai vérifié.']
    ],
    descriptionLines: [
      'Pivot 350 est une applique murale à LED intégrée, au corps rectangulaire en aluminium monté sur une platine. Le schéma du fournisseur annonce une rotation de 350°, ce qui permet de diriger la lumière vers le haut, vers le bas ou le long du mur.',
      'Quatre longueurs sont proposées (20, 30, 40 et 50 cm) pour une hauteur de 16 cm et une profondeur de 13 cm. Les puissances annoncées suivent la longueur : 12, 18, 24 et 30 W. La seule température de lumière proposée est le blanc chaud.',
      'Deux versions existent : avec détecteur de mouvement, ou sans. L’indice IP65 et la tension de 220 V sont ceux annoncés par le fournisseur ; ils devront être confirmés par la documentation de conformité avant la mise en vente.'
    ],
    faqs: [
      ['Quelle différence entre les deux versions ?', 'La version « avec détecteur » intègre un capteur de mouvement, visible sous le corps de l’applique. La version « sans détecteur » se commande par l’interrupteur du circuit. Le choix se fait à la commande.'],
      ['Peut-on l’installer dehors ?', 'Le fournisseur annonce un indice de protection IP65. Nous reprenons cette annonce sans l’avoir mesurée nous-mêmes ; la documentation de conformité sera vérifiée avant la mise en vente.'],
      ['Faut-il une ampoule ?', 'Non. La LED est intégrée à l’applique et n’est pas remplaçable.'],
      ['Quelles sont les dimensions ?', 'La longueur dépend du modèle : 20, 30, 40 ou 50 cm. La hauteur est de 16 cm et la profondeur de 13 cm sur tous les modèles, d’après les visuels cotés du fournisseur.'],
      ['La lumière est-elle réglable ?', 'Non. Le fournisseur ne propose qu’une température, le blanc chaud, et n’annonce aucune variation d’intensité.']
    ],
    benefits: [
      ['Deux versions, dites avant l’achat', ''],
      ['Quatre longueurs cotées', 'Chaque longueur est publiée avec ses cotes relevées sur les visuels du fournisseur : 20, 30, 40 ou 50 cm, hauteur 16 cm, profondeur 13 cm.'],
      ['Ce qui est annoncé, et par qui', 'L’indice IP65 et les puissances sont des annonces du fournisseur. Nous l’écrivons ainsi plutôt que de les présenter comme des mesures Estrora.']
    ],
    guarantee: RETURN_GUARANTEE,
    scale: {
      kicker: 'La bonne longueur',
      title: 'Voyez la longueur réelle',
      intro: 'Les quatre longueurs sont dessinées à l’échelle. Le plan de référence mesure 160 cm de large : comparez-le à votre mur avant de choisir.',
      reference: 'repère : plan de 160 cm'
    },
    bulbLine: 'Ampoule : aucune. La LED est intégrée à l’applique.',
    installSteps: [
      'Coupez le courant au disjoncteur, puis déposez l’ancien luminaire s’il y en a un.',
      'Fixez la platine sur un support plein, à l’emplacement choisi.',
      'Raccordez phase, neutre et terre, remontez le corps de l’applique, puis rétablissez le courant.'
    ],
    installNote: 'Une pose en extérieur engage l’étanchéité du raccordement. Si vous n’êtes pas à l’aise, faites-la réaliser par un électricien.',
    emptyCartText: 'Choisissez une version et une longueur, puis ajoutez la pièce.',
    emptyCartButton: 'Voir les appliques',
    infosShipping: SHIPPING_DRAFT,
    infosWarranty: WARRANTY_LEGAL,
    unknowns: [
      'Contradiction fournisseur : la fiche indique « ampoules incluses : non » alors que la LED est intégrée. À clarifier.',
      'Indice IP65 et tension 220 V : annonces fournisseur, sans document de conformité fourni.',
      'Portée et angle du détecteur de mouvement : non communiqués.',
      'Poids, flux lumineux réel et durée de vie annoncée : non communiqués de façon fiable.',
      'Contenu exact du carton (visserie, notice, langue de la notice) : non communiqué.',
      'Prix de vente TTC : à fixer.'
    ],
    blocking: []
  },
  // ─────────────────────────────────────────────────────────────────────────
  {
    dir: 'ae-1005007059518926',
    assetDir: 'ae-1005007059518926',
    name: 'Reflet',
    heading: 'Applique de miroir LED Reflet, 40 ou 60 cm',
    category: 'Appliques murales',
    colorLabel: 'Finition',
    sizeLabel: 'Longueur',
    defaultColor: 'noir',
    colors: {
      blanc: { label: 'Blanc', g: ['#F4F1EA', '#D9D5CC'], tile: '#EEEAE2', pitch: 'La finition blanche disparaît sur un mur clair : c’est la barre de lumière que l’on voit, pas le support.' },
      or: { label: 'Doré', g: ['#E2CFA4', '#B9A272'], tile: '#CBB489', pitch: 'La finition dorée donne un accent chaud au-dessus d’un miroir, sur un mur sombre comme sur un carrelage clair.' },
      noir: { label: 'Noir', g: ['#3A3735', '#1B1A18'], tile: '#2B2A27', pitch: 'La finition noire trace une ligne nette au-dessus du miroir, dans l’esprit des salles d’eau contemporaines.' }
    },
    sizes: [
      size('m', '40 cm', '8 W annoncés', 40, 'petit miroir', 'À 40 cm, l’applique convient à un miroir étroit ou à un lavabo simple. Puissance annoncée : 8 W.', 'Miroir jusqu’à 60 cm'),
      size('l', '60 cm', '11 à 12 W annoncés', 60, 'miroir large', 'À 60 cm, l’applique couvre la largeur d’un miroir de meuble double. Puissance annoncée entre 11 et 12 W selon les visuels du fournisseur.', 'Miroir de 60 à 90 cm')
    ],
    views: [
      ['01-b69c2931.jpg', 'Au-dessus du miroir', 'Applique LED noire allumée au-dessus d’un miroir de salle de bain'],
      ['02-58c03439.jpg', 'Sur un miroir ovale', 'Applique LED noire fixée au-dessus d’un miroir ovale'],
      ['03-2be72f80.jpg', 'Vue rapprochée', 'Vue rapprochée de l’applique de miroir et de sa fixation'],
      ['04-0e6ef5db.jpg', 'Salle de bain', 'Applique LED installée au-dessus d’un grand miroir rectangulaire'],
      ['05-7d3c9c02.jpg', 'Le profil', 'Détail du profil en aluminium et du bras de fixation'],
      ['06-66e1c171.jpg', 'Le tableau fournisseur', 'Tableau fournisseur des longueurs proposées'],
      ['09-0e2d045d.png', 'Cotes du 40 cm', 'Cotes fournisseur du modèle 40 cm : 40 cm de long, 4,5 cm de large, 11 cm de haut'],
      ['10-9b1bafb9.png', 'Cotes du 60 cm', 'Cotes fournisseur du modèle 60 cm : 60 cm de long, 4,5 cm de large, 11 cm de haut'],
    ],
    shortDesc: 'Une barre de lumière LED pour le dessus d’un miroir, en aluminium, proposée en 40 et 60 cm et en trois finitions. Trois températures de lumière sont annoncées par le fournisseur.',
    bullets: [
      'Installation facile au-dessus du miroir.',
      '40 ou 60 cm, 4,5 cm d’épaisseur.',
      'Blanc, doré ou noir : tout décor.',
      'Indice de protection non annoncé.',
    ],
    badges: ['40 ou 60 cm', 'Aluminium', '3 finitions', 'LED intégrée'],
    specs: [
      ['Type', 'Applique de miroir à LED intégrée'],
      ['Matière du corps', 'Aluminium'],
      ['Longueurs proposées', '40 et 60 cm'],
      ['Largeur', '4,5 cm'], ['Hauteur', '11 cm'],
      ['Puissances annoncées', '8 W (40 cm) ; 11 à 12 W (60 cm) selon les visuels'],
      ['Températures annoncées', 'Blanc chaud 3000 K, blanc froid 5500 K, ou tricolore'],
      ['Finitions', 'Blanc, doré, noir'],
      ['Tension indiquée', '220 V, 110 V ou 90-260 V selon la fiche fournisseur'],
      ['Indice de protection', 'Non communiqué par le fournisseur'],
      ['Origine indiquée', 'Chine'], ['Référence fournisseur', 'LWL039']
    ],
    carton: [
      ['Applique de miroir', '1, dans la longueur et la finition choisies'],
      ['Source lumineuse', 'LED intégrée, non remplaçable'],
      ['Visserie de fixation', 'non communiquée par le fournisseur'],
      ['Notice', 'non communiquée par le fournisseur']
    ],
    pose: [
      ['1. Couper le courant', 'au disjoncteur'],
      ['2. Fixer le bras', 'au-dessus du miroir'],
      ['3. Raccorder', 'phase, neutre, terre'],
      ['Pièce d’eau', 'électricien conseillé']
    ],
    details: [
      ['Le profil', 'Une barre en aluminium de 4,5 cm de large et 11 cm de haut, montée sur un bras plat.'],
      ['Les deux longueurs', '40 cm pour un miroir étroit, 60 cm pour un miroir de meuble double. Les deux cotes viennent des visuels du fournisseur.'],
      ['Les trois finitions', 'Blanc, doré et noir : la finition se choisit avant la commande, elle ne se repeint pas.'],
      ['La température de lumière', 'Le fournisseur annonce trois options : 3000 K, 5500 K, ou une version tricolore. Le mode de commutation entre les trois n’est pas précisé.'],
      ['La LED intégrée', 'Aucune ampoule à acheter, mais aucune ampoule à remplacer non plus : la source fait partie du luminaire.'],
      ['L’usage en pièce d’eau', 'Le fournisseur n’indique aucun indice de protection. Ce point doit être tranché avant toute mise en vente pour une salle de bain.']
    ],
    descriptionLines: [
      'Reflet est une barre de lumière LED conçue pour être posée au-dessus d’un miroir. Le corps en aluminium mesure 4,5 cm de large et 11 cm de haut ; il se fixe au mur par un bras plat et se règle en inclinaison.',
      'Deux longueurs sont proposées : 40 cm pour un miroir étroit, 60 cm pour un miroir large. Le fournisseur annonce 8 W pour le modèle de 40 cm ; pour le 60 cm, ses visuels indiquent tantôt 11 W, tantôt 12 W.',
      'Trois températures de lumière sont annoncées (blanc chaud 3000 K, blanc froid 5500 K et une version tricolore) ainsi que trois finitions : blanc, doré et noir. Aucun indice de protection n’est communiqué : ce point est bloquant pour un usage en salle de bain.'
    ],
    faqs: [
      ['Peut-on l’installer dans une salle de bain ?', 'Le fournisseur ne communique aucun indice de protection. Tant que cette valeur n’est pas confirmée, nous ne présentons pas ce luminaire comme adapté à une zone humide.'],
      ['Quelle longueur choisir ?', 'Comptez une applique plus courte que le miroir. Le 40 cm convient à un miroir étroit, le 60 cm à un miroir de meuble double.'],
      ['Faut-il acheter une ampoule ?', 'Non. La LED est intégrée au luminaire et n’est pas remplaçable.'],
      ['Quelle est la puissance exacte ?', 'Le fournisseur annonce 8 W pour le 40 cm. Pour le 60 cm, ses propres visuels indiquent 11 W à un endroit et 12 W à un autre : nous publions les deux valeurs telles quelles.'],
      ['Comment choisit-on la température de lumière ?', 'Le fournisseur propose trois versions : 3000 K, 5500 K et une version tricolore. Le mode de sélection entre les trois teintes n’est pas décrit sur sa fiche.']
    ],
    benefits: [
      ['La finition change la lecture du mur', ''],
      ['Deux longueurs, cotées au millimètre près', 'Les cotes publiées (40 ou 60 cm de long, 4,5 cm de large, 11 cm de haut) sont relevées sur les visuels du fournisseur, pas estimées.'],
      ['Le point manquant est signalé', 'Aucun indice de protection n’est communiqué. Nous l’écrivons plutôt que de laisser croire à un produit certifié pour la salle de bain.']
    ],
    guarantee: RETURN_GUARANTEE,
    scale: {
      kicker: 'La bonne longueur',
      title: 'Voyez la longueur réelle',
      intro: 'Les deux longueurs sont dessinées à l’échelle. Le plan de référence mesure 160 cm : comparez-le à la largeur de votre miroir.',
      reference: 'repère : plan de 160 cm'
    },
    bulbLine: 'Ampoule : aucune. La LED est intégrée à l’applique.',
    installSteps: [
      'Coupez le courant au disjoncteur avant toute intervention.',
      'Fixez le bras au mur, au-dessus du miroir, avec une visserie adaptée au support.',
      'Raccordez phase, neutre et terre, puis rétablissez le courant et réglez l’inclinaison.'
    ],
    installNote: 'Une installation en pièce d’eau obéit à des règles de distance précises. Faites-la valider par un électricien.',
    emptyCartText: 'Choisissez une finition et une longueur, puis ajoutez la pièce.',
    emptyCartButton: 'Voir les appliques',
    infosShipping: SHIPPING_DRAFT,
    infosWarranty: WARRANTY_LEGAL,
    unknowns: [
      'Indice de protection : non communiqué. Bloquant pour un usage en salle de bain, qui est pourtant l’usage montré par le fournisseur.',
      'Puissance du modèle 60 cm : 11 W ou 12 W selon les visuels du fournisseur.',
      'Matière du diffuseur : « acrylique » dans le tableau, « silicone » sur les visuels.',
      'Contradiction fournisseur : « ampoules incluses : non » alors que la LED est intégrée.',
      'Mode de sélection des trois températures de lumière : non décrit.',
      'Tension d’alimentation réelle du modèle vendu : la fiche annonce 220 V, 110 V et 90-260 V.',
      'Prix de vente TTC : à fixer.'
    ],
    blocking: [
      'Aucun indice de protection annoncé alors que la fiche fournisseur met en scène le produit en salle de bain. À obtenir avant publication.'
    ]
  },
  // ─────────────────────────────────────────────────────────────────────────
  {
    dir: 'ae-1005009508646245',
    assetDir: 'ae-1005009508646245',
    name: 'Halo Lin',
    heading: 'Suspension en tissu Halo Lin, 45, 58 ou 70 cm',
    category: 'Suspensions',
    colorLabel: 'Finition',
    sizeLabel: 'Diamètre',
    defaultColor: 'blanc',
    colors: {
      blanc: { label: 'Blanc', g: ['#F2ECE0', '#DACFBB'], tile: '#EBE3D4', pitch: 'Le tissu clair laisse passer une lumière diffuse et garde un volume léger, même sur un grand diamètre.' }
    },
    sizes: [
      size('m', 'Ø 45 cm', 'petite table, chambre', 45, 'le plus discret', 'À 45 cm, la suspension reste mesurée : une chambre, un bureau, une petite table.', 'Table jusqu’à 120 cm'),
      size('l', 'Ø 58 cm', 'table de six', 58, 'format intermédiaire', 'À 58 cm, la suspension occupe une place franche au-dessus d’une table de six couverts.', 'Table de 140 à 180 cm'),
      size('xl', 'Ø 70 cm', 'grande table', 70, 'le plus large', 'À 70 cm, la suspension devient l’élément principal de la pièce. Vérifiez la hauteur sous plafond avant de choisir ce format.', 'Table de 200 cm et plus')
    ],
    views: [
      ['01-3083260f.jpg', 'Sous la rosace', 'Suspension en tissu à deux étages, fixée sous une rosace de plafond moulurée'],
      ['03-723a564d.jpg', 'Dans la chambre', 'Suspension en tissu au-dessus d’un lit, dans une chambre claire'],
      ['04-a40e37ab.jpg', 'Le tissu', 'Vue rapprochée du tissu et des deux étages de l’abat-jour'],
      ['05-3011b0b4.jpg', 'Vue d’ensemble', 'Suspension en tissu allumée, vue d’ensemble'],
      ['06-20dfe9de.jpg', 'De trois quarts', 'Suspension en tissu vue de trois quarts, câble et embout en bois visibles'],
      ['07-e810e5a7.jpg', 'Cotes du 45 cm', 'Cotes fournisseur du modèle 45 cm : diamètre 45 cm, rosace 10 cm, câble 150 cm réglable, douille E27'],
      ['08-2927179f.jpg', 'Cotes du 70 cm', 'Cotes fournisseur du modèle 70 cm : diamètre 70 cm, rosace 10 cm, câble 150 cm réglable, douille E27'],
      ['09-f53259c8.jpg', 'Cotes du 58 cm', 'Cotes fournisseur du modèle 58 cm : diamètre 58 cm, rosace 10 cm, câble 150 cm réglable, douille E27']
    ],
    shortDesc: 'Une suspension en tissu à étages, montée sur une structure métallique et un câble réglable de 150 cm. Trois diamètres : 45, 58 et 70 cm. Douille E27 annoncée par le fournisseur.',
    bullets: [
      'Installation facile sur rosace de 10 cm.',
      'Ø 45, 58 ou 70 cm, câble de 150 cm.',
      'Tissu clair : s’accorde à tout décor.',
      'Délai fournisseur au-delà de 30 jours.',
    ],
    badges: ['45, 58 ou 70 cm', 'Tissu et métal', 'Douille E27', 'Câble 150 cm'],
    specs: [
      ['Type', 'Suspension'],
      ['Matières', 'Tissu et métal'],
      ['Diamètres proposés', '45, 58 et 70 cm'],
      ['Hauteur de l’abat-jour', 'Non communiquée par le fournisseur'],
      ['Longueur de câble', '150 cm, annoncée réglable'],
      ['Diamètre de la rosace', '10 cm'],
      ['Douille', 'E27, d’après la fiche fournisseur'],
      ['Ampoule', 'Annoncée incluse par le fournisseur, à confirmer'],
      ['Couleur du câble', 'Noir par défaut, blanc possible d’après le fournisseur'],
      ['Tension indiquée', '90-260 V'],
      ['Origine indiquée', 'Chine'], ['Référence fournisseur', 'FSDMS011']
    ],
    carton: [
      ['Suspension complète', '1, dans le diamètre choisi'],
      ['Câble et rosace', 'inclus, 150 cm'],
      ['Ampoule', 'annoncée incluse, à confirmer'],
      ['Visserie', 'non communiquée par le fournisseur']
    ],
    pose: [
      ['1. Couper le courant', 'au disjoncteur'],
      ['2. Fixer la rosace', 'au plafond'],
      ['3. Régler le câble', '150 cm ajustables'],
      ['Raccordement électrique', 'électricien conseillé']
    ],
    details: [
      ['Les étages de tissu', 'Deux volumes se superposent : le plus large en haut, le plus étroit en bas. La lumière sort par les deux ouvertures.'],
      ['Les trois diamètres', '45, 58 et 70 cm, relevés sur les visuels cotés du fournisseur.'],
      ['Le câble', 'Annoncé à 150 cm et réglable à la pose. Le fournisseur indique un câble noir par défaut, blanc en option.'],
      ['La rosace', 'Annoncée à 10 cm de diamètre, à comparer à la taille de votre boîte d’encastrement.'],
      ['La douille', 'Le fournisseur annonce une douille E27, le culot le plus répandu en France.'],
      ['Le tissu', 'Il diffuse la lumière au lieu de la renvoyer. Aucune information n’est donnée sur sa composition ni sur son entretien.']
    ],
    descriptionLines: [
      'Halo Lin superpose deux volumes de tissu tendus sur une structure métallique. L’ensemble descend d’une rosace de 10 cm par un câble annoncé à 150 cm, réglable à la pose.',
      'Trois diamètres sont proposés : 45, 58 et 70 cm. La hauteur de l’abat-jour n’est pas communiquée par le fournisseur, et nous ne la déduisons pas des photos.',
      'La fiche fournisseur annonce une douille E27 et une ampoule incluse. Ces deux points seront confirmés à la réception d’un échantillon avant toute mise en vente.'
    ],
    faqs: [
      ['Quel diamètre choisir ?', 'Le simulateur plus haut place les trois diamètres à côté d’un plan de 160 cm. Comparez d’abord à la largeur du meuble ou de la table que la suspension doit surplomber.'],
      ['L’ampoule est-elle fournie ?', 'La fiche fournisseur l’annonce comme incluse. Nous attendons la confirmation sur un échantillon avant de l’écrire comme un fait sur la fiche de vente.'],
      ['Quelle est la longueur du câble ?', 'Le fournisseur annonce 150 cm, réglables à la pose.'],
      ['Quelle est la hauteur de l’abat-jour ?', 'Elle n’est pas communiquée par le fournisseur. Nous ne l’estimons pas à partir des photos.'],
      ['De quel tissu s’agit-il ?', 'Le fournisseur indique un abat-jour en tissu sur structure métallique, sans préciser la composition ni le mode d’entretien.']
    ],
    benefits: [
      ['Un volume en tissu, pas un dôme rigide', ''],
      ['Trois diamètres, tous cotés', 'Les trois diamètres (45, 58 et 70 cm) figurent sur les visuels cotés du fournisseur, avec la rosace et la longueur de câble.'],
      ['Un délai qui bloque la publication', 'Le délai annoncé par ce fournisseur dépasse notre plafond de 30 jours. La fiche reste en brouillon tant qu’une autre source n’est pas trouvée.']
    ],
    guarantee: RETURN_GUARANTEE,
    scale: {
      kicker: 'Le bon diamètre',
      title: 'Voyez-la au-dessus de votre table',
      intro: 'Les trois diamètres sont dessinés à l’échelle au-dessus d’un plan de 160 cm, la largeur d’une table pour six.',
      reference: 'repère : plan de 160 cm'
    },
    bulbLine: 'Ampoule : annoncée incluse par le fournisseur, à confirmer sur échantillon.',
    installSteps: [
      'Coupez le courant au disjoncteur, puis déposez l’ancien luminaire.',
      'Fixez la rosace au plafond, puis réglez la longueur du câble avant de bloquer.',
      'Raccordez phase, neutre et terre, remontez l’abat-jour, puis rétablissez le courant.'
    ],
    installNote: 'Le raccordement au plafond se fait en 230 V. Si vous n’êtes pas à l’aise, faites-le faire par un électricien.',
    emptyCartText: 'Choisissez un diamètre, puis ajoutez la pièce.',
    emptyCartButton: 'Voir les suspensions',
    infosShipping: SHIPPING_DRAFT,
    infosWarranty: WARRANTY_LEGAL,
    unknowns: [
      'Hauteur de l’abat-jour : non communiquée.',
      'Composition et entretien du tissu : non communiqués.',
      'Ampoule incluse : annoncée, non confirmée.',
      'Poids de la suspension : non communiqué.',
      'Finition noire annoncée dans le tableau fournisseur mais absente du sélecteur de variantes.',
      'Prix de vente TTC : à fixer.'
    ],
    blocking: [
      'Délai fournisseur annoncé du 12 octobre au 8 novembre 2026, soit bien au-delà du plafond interne de 30 jours. Produit non publiable en l’état.'
    ]
  },
  // ─────────────────────────────────────────────────────────────────────────
  {
    dir: 'ae-1005007456795468',
    assetDir: 'ae-1005007456795468',
    name: 'Cercle',
    heading: 'Plafonnier LED rond Cercle, 20 ou 30 cm',
    category: 'Plafonniers',
    colorLabel: 'Finition',
    sizeLabel: 'Diamètre',
    defaultColor: 'noir',
    colors: {
      blanc: { label: 'Blanc', g: ['#F4F1EA', '#DAD5CB'], tile: '#EEEAE2', pitch: 'Le contour blanc se fond dans le plafond : seule la couronne lumineuse reste visible.' },
      noir: { label: 'Noir', g: ['#3A3735', '#1B1A18'], tile: '#2B2A27', pitch: 'Le contour noir dessine un cercle net sur un plafond clair.' },
      or: { label: 'Doré', g: ['#E2CFA4', '#B9A272'], tile: '#CBB489', pitch: 'Le contour doré réchauffe la couronne lumineuse sans ajouter de matière.' }
    },
    sizes: [
      size('m', 'Ø 20 cm', 'couloir, dégagement', 20, 'le plus discret', 'À 20 cm, le plafonnier convient à un couloir, une entrée ou un dégagement.', 'Couloir, entrée'),
      size('l', 'Ø 30 cm', 'chambre, bureau', 30, 'le plus large', 'À 30 cm, le plafonnier tient sa place dans une chambre, un bureau ou un petit salon.', 'Chambre, bureau')
    ],
    views: [
      ['06-003ce43e.jpg', 'Le plafonnier seul', 'Plafonnier LED rond vu de trois quarts, épaisseur visible'],
      ['02-181c0c6b.jpg', 'Dans le salon', 'Plafonnier LED rond installé au plafond d’un salon'],
      ['03-ee7672e1.jpg', 'Finition blanche', 'Plafonnier LED rond à contour blanc au plafond d’une chambre'],
      ['04-f16cb1de.jpg', 'Allumé', 'Plafonnier LED rond allumé, vu en contre-plongée'],
      ['05-460390e3.jpg', 'Dans la pièce', 'Plafonnier LED rond installé dans une pièce à grandes fenêtres'],
      ['07-dc979316.jpg', 'Blanc, 20 cm', 'Fiche fournisseur du modèle blanc de 20 cm : 20 × 4,5 cm'],
      ['08-70451143.jpg', 'Noir, 30 cm', 'Fiche fournisseur du modèle noir de 30 cm : 30 × 4,5 cm'],
    ],
    shortDesc: 'Un plafonnier LED circulaire de 4,5 cm d’épaisseur, en aluminium et acrylique, proposé en 20 et 30 cm et en trois finitions de contour.',
    bullets: [
      'Installation facile au plafond.',
      'Ø 20 ou 30 cm, 4,5 cm d’épaisseur.',
      'Blanc, noir ou doré : tout décor.',
      'Aucune télécommande, malgré le titre.',
    ],
    badges: ['20 ou 30 cm', 'Épaisseur 4,5 cm', '3 finitions', 'LED intégrée'],
    specs: [
      ['Type', 'Plafonnier à LED intégrée, monté en surface'],
      ['Matières', 'Aluminium et acrylique'],
      ['Diamètres proposés', '20 et 30 cm'],
      ['Épaisseur', '4,5 cm'],
      ['Puissance annoncée', '36 W sur les visuels fournisseur, pour les deux diamètres'],
      ['Températures annoncées', 'Blanc chaud, blanc froid, ou tricolore'],
      ['Télécommande', 'Aucune : toutes les variantes proposées sont notées « sans télécommande »'],
      ['Finitions', 'Blanc, noir, doré'],
      ['Tension indiquée', '90-260 V'],
      ['Surface annoncée', '5 à 10 m² sur les visuels fournisseur'],
      ['Origine indiquée', 'Chine'], ['Référence fournisseur', 'SLCL010']
    ],
    carton: [
      ['Plafonnier', '1, dans le diamètre et la finition choisis'],
      ['Source lumineuse', 'LED intégrée, non remplaçable'],
      ['Visserie de fixation', 'non communiquée par le fournisseur'],
      ['Notice', 'non communiquée par le fournisseur']
    ],
    pose: [
      ['1. Couper le courant', 'au disjoncteur'],
      ['2. Fixer la platine', 'au plafond'],
      ['3. Raccorder', 'phase, neutre, terre'],
      ['Raccordement électrique', 'électricien conseillé']
    ],
    details: [
      ['La couronne lumineuse', 'La lumière sort par un anneau périphérique, ce qui laisse le centre du plafonnier mat.'],
      ['Les 4,5 cm d’épaisseur', 'Le plafonnier reste plat au plafond, sans volume descendant : utile sous une hauteur limitée.'],
      ['Les deux diamètres', '20 et 30 cm, cotés sur les fiches produit du fournisseur.'],
      ['Les trois finitions', 'Le contour se choisit en blanc, noir ou doré. Le corps reste blanc dans les trois cas.'],
      ['La télécommande', 'Le titre du fournisseur mentionne une télécommande, mais aucune variante proposée n’en comporte. Nous n’en annonçons donc pas.'],
      ['La LED intégrée', 'Aucune ampoule à acheter, aucune à remplacer : la source fait partie du luminaire.']
    ],
    descriptionLines: [
      'Cercle est un plafonnier circulaire de 4,5 cm d’épaisseur, monté directement en surface. La lumière sort par une couronne périphérique, le contour restant net sur le plafond.',
      'Deux diamètres sont proposés (20 et 30 cm) et trois finitions de contour : blanc, noir et doré. Trois températures de lumière sont annoncées par le fournisseur : blanc chaud, blanc froid et une version tricolore.',
      'Le titre du fournisseur annonce une télécommande, mais toutes les variantes proposées sont notées « sans télécommande ». Nous retenons la variante, pas le titre.'
    ],
    faqs: [
      ['La télécommande est-elle fournie ?', 'Non. Toutes les variantes proposées par le fournisseur portent la mention « sans télécommande », même si son titre de fiche évoque une commande à distance.'],
      ['Quelle est la puissance réelle ?', 'Les visuels du fournisseur annoncent 36 W pour les deux diamètres. Cette valeur identique pour deux tailles différentes reste à confirmer auprès du fabricant.'],
      ['Faut-il acheter une ampoule ?', 'Non. La LED est intégrée au plafonnier et n’est pas remplaçable.'],
      ['Quelle épaisseur au plafond ?', '4,5 cm, d’après les fiches cotées du fournisseur.'],
      ['Peut-on faire varier l’intensité ?', 'Le tableau du fournisseur annonce un produit variable, mais aucune variante ne comporte de commande. Tant que ce point n’est pas tranché, nous n’annonçons aucune variation d’intensité.']
    ],
    benefits: [
      ['Le contour décide de la lecture', ''],
      ['Deux diamètres, une épaisseur', 'Les deux diamètres (20 et 30 cm) partagent la même épaisseur de 4,5 cm, cotée sur les fiches du fournisseur.'],
      ['Le titre du fournisseur n’est pas la fiche', 'Son titre annonce une télécommande qu’aucune variante ne contient. Nous publions la variante réelle, pas l’argument de vente.']
    ],
    guarantee: RETURN_GUARANTEE,
    scale: {
      kicker: 'Le bon diamètre',
      title: 'Voyez le diamètre réel',
      intro: 'Les deux diamètres sont dessinés à l’échelle. Le plan de référence mesure 160 cm de large.',
      reference: 'repère : plan de 160 cm'
    },
    bulbLine: 'Ampoule : aucune. La LED est intégrée au plafonnier.',
    installSteps: [
      'Coupez le courant au disjoncteur, puis déposez l’ancien luminaire.',
      'Fixez la platine au plafond avec une visserie adaptée au support.',
      'Raccordez phase, neutre et terre, clipsez le plafonnier, puis rétablissez le courant.'
    ],
    installNote: 'Le raccordement au plafond se fait en 230 V. Si vous n’êtes pas à l’aise, faites-le faire par un électricien.',
    emptyCartText: 'Choisissez une finition et un diamètre, puis ajoutez la pièce.',
    emptyCartButton: 'Voir les plafonniers',
    infosShipping: SHIPPING_DRAFT,
    infosWarranty: WARRANTY_LEGAL,
    unknowns: [
      'Puissance : 36 W annoncés pour les deux diamètres, ce qui reste à confirmer.',
      'Variation d’intensité : annoncée dans le tableau, absente des variantes.',
      'Télécommande : présente dans le titre du fournisseur, absente de toutes les variantes.',
      'Contradiction fournisseur : « ampoules incluses : oui » pour un luminaire à LED intégrée.',
      'Flux lumineux réel, indice de rendu des couleurs et durée de vie : non communiqués.',
      'Contenu exact du carton : non communiqué.',
      'Prix de vente TTC : à fixer.'
    ],
    blocking: []
  },
  // ─────────────────────────────────────────────────────────────────────────
  {
    dir: 'ae-1005010305622556',
    assetDir: 'ae-1005010305622556',
    name: 'Linéa',
    heading: 'Applique extérieure LED linéaire Linéa, 55 à 145 cm',
    category: 'Appliques murales',
    colorLabel: 'Température',
    sizeLabel: 'Longueur',
    defaultColor: 'chaud',
    colors: {
      chaud: { label: 'Blanc chaud', g: ['#F0D7A8', '#C9A467'], tile: '#E8C98E', pitch: 'Le blanc chaud garde une lumière ambrée le long du mur, dans l’esprit d’un éclairage de terrasse.' },
      naturel: { label: 'Lumière naturelle', g: ['#F2F1EC', '#CFCEC7'], tile: '#E8E7E1', pitch: 'La lumière naturelle donne un rendu plus neutre, plus proche de la lumière du jour.' }
    },
    sizes: [
      size('s', '55 cm', 'entrée, escalier', 55, 'la plus courte', 'À 55 cm, la barre reste discrète : une entrée, un palier, un escalier.', 'Entrée, palier'),
      size('m', '80 cm', 'façade, terrasse', 80, 'format courant', 'À 80 cm, la barre marque un mur de terrasse ou de garage sans le saturer.', 'Terrasse, garage'),
      size('l', '100 cm', 'mur large', 100, 'format long', 'À 100 cm, la barre devient un trait continu sur le mur.', 'Mur large'),
      size('xl', '120 cm', 'grande façade', 120, 'format très long', 'À 120 cm, la barre structure une façade entière. Vérifiez la surface disponible avant de choisir.', 'Grande façade'),
      size('xxl', '145 cm', 'façade entière', 145, 'la plus longue', 'À 145 cm, la barre dépasse la largeur d’une porte-fenêtre standard : c’est un choix d’architecture, pas d’appoint.', 'Façade entière')
    ],
    views: [
      ['01-79572773.jpg', 'Sur une terrasse', 'Applique linéaire noire allumée sur le mur d’une terrasse'],
      ['02-9041220a.jpg', 'Format 145 cm', 'Applique linéaire de 145 cm installée verticalement sur une façade'],
      ['03-03feb815.jpg', 'Les cinq longueurs', 'Schéma fournisseur des cinq longueurs : 55, 80, 100, 120 et 145 cm'],
      ['04-6c17126a.jpg', 'La section', 'Cotes fournisseur de la section : 3,7 cm de haut et 2,6 cm de profondeur'],
      ['05-6b0b8ab1.jpg', 'Dedans et dehors', 'Applique linéaire installée en extérieur puis dans une cage d’escalier'],
      ['06-f9e67b0f.jpg', 'Sous une pergola', 'Applique linéaire allumée près d’une pergola'],
      ['07-97176867.jpg', 'Le profil', 'Vue de profil du corps en aluminium, épaisseur 2,6 cm']
    ],
    shortDesc: 'Une barre lumineuse en aluminium pour l’extérieur, de section 3,7 × 2,6 cm, proposée en cinq longueurs de 55 à 145 cm. Indice de protection annoncé IP65.',
    bullets: [
      'Installation facile, à plat sur le mur.',
      '55, 80, 100, 120 ou 145 cm de long.',
      'Noir mat : dedans comme dehors.',
      'IP65 annoncé, pas encore vérifié.',
    ],
    badges: ['55 à 145 cm', 'Aluminium', 'IP65 annoncé', 'Section 3,7 cm'],
    specs: [
      ['Type', 'Applique murale linéaire à LED intégrée'],
      ['Matière du corps', 'Aluminium'],
      ['Longueurs proposées', '55, 80, 100, 120 et 145 cm'],
      ['Section', '3,7 cm de haut sur 2,6 cm de profondeur'],
      ['Températures proposées', 'Blanc chaud ou lumière naturelle'],
      ['Puissances annoncées', '12, 22, 32, 40 et 48 W, correspondance avec les longueurs non précisée'],
      ['Tension indiquée', '85-265 V'],
      ['Indice de protection annoncé', 'IP65'],
      ['Certifications indiquées', 'CE, RoHS'],
      ['Origine indiquée', 'Chine'], ['Référence fournisseur', 'BD-01']
    ],
    carton: [
      ['Applique linéaire', '1, dans la longueur et la teinte choisies'],
      ['Source lumineuse', 'LED intégrée, non remplaçable'],
      ['Visserie de fixation', 'non communiquée par le fournisseur'],
      ['Notice', 'non communiquée par le fournisseur']
    ],
    pose: [
      ['1. Couper le courant', 'au disjoncteur'],
      ['2. Fixer le profilé', 'sur un support plein'],
      ['3. Raccorder', 'phase, neutre, terre'],
      ['Pose extérieure', 'électricien conseillé']
    ],
    details: [
      ['La section fine', '3,7 cm de haut sur 2,6 cm de profondeur : la barre reste plaquée au mur, sans saillie marquée.'],
      ['Les cinq longueurs', 'De 55 à 145 cm, toutes cotées sur le schéma comparatif du fournisseur.'],
      ['La pose verticale ou horizontale', 'Les visuels du fournisseur montrent les deux orientations sur un même modèle.'],
      ['Les deux teintes', 'Blanc chaud ou lumière naturelle : la teinte se choisit à la commande, elle n’est pas commutable.'],
      ['L’usage extérieur', 'Le fournisseur annonce un indice IP65 et des certifications CE et RoHS, que nous présentons comme des annonces à vérifier.'],
      ['La puissance', 'Cinq puissances sont annoncées (12, 22, 32, 40 et 48 W), mais le fournisseur ne dit pas laquelle correspond à quelle longueur.']
    ],
    descriptionLines: [
      'Linéa est une barre lumineuse en aluminium destinée à l’extérieur. Sa section est fine : 3,7 cm de haut sur 2,6 cm de profondeur, ce qui la garde plaquée contre le mur.',
      'Cinq longueurs sont proposées : 55, 80, 100, 120 et 145 cm. Les visuels du fournisseur la montrent posée horizontalement sur une façade comme verticalement le long d’une porte.',
      'Le fournisseur annonce un indice IP65, une alimentation en 85-265 V et deux teintes de lumière. Les puissances annoncées vont de 12 à 48 W, sans correspondance publiée entre puissance et longueur.'
    ],
    faqs: [
      ['Peut-on la poser dehors ?', 'Le fournisseur annonce un indice IP65 ainsi que des certifications CE et RoHS. Nous reprenons ces annonces sans les avoir mesurées ; les documents de conformité seront demandés avant la mise en vente.'],
      ['Quelle puissance pour quelle longueur ?', 'Le fournisseur annonce cinq puissances (12, 22, 32, 40 et 48 W) sans préciser laquelle correspond à quelle longueur. Nous ne complétons pas cette information à sa place.'],
      ['Peut-on la poser à la verticale ?', 'Les visuels du fournisseur montrent la même barre posée horizontalement et verticalement.'],
      ['Faut-il une ampoule ?', 'Non. La LED est intégrée au profilé et n’est pas remplaçable.'],
      ['La teinte est-elle réglable ?', 'Non. Le blanc chaud et la lumière naturelle sont deux références distinctes, à choisir à la commande.']
    ],
    benefits: [
      ['La teinte se choisit une fois', ''],
      ['Cinq longueurs, une même section', 'Toutes les longueurs partagent la même section de 3,7 × 2,6 cm, cotée sur le visuel du fournisseur.'],
      ['Ce que le fournisseur ne dit pas', 'La correspondance entre puissance et longueur n’est pas publiée. Nous l’écrivons plutôt que d’inventer un tableau.']
    ],
    guarantee: RETURN_GUARANTEE,
    scale: {
      kicker: 'La bonne longueur',
      title: 'Voyez la longueur réelle',
      intro: 'Les cinq longueurs sont dessinées à l’échelle. Le plan de référence mesure 160 cm de large : la plus longue barre en couvre presque toute la largeur.',
      reference: 'repère : plan de 160 cm'
    },
    bulbLine: 'Ampoule : aucune. La LED est intégrée au profilé.',
    installSteps: [
      'Coupez le courant au disjoncteur avant toute intervention.',
      'Fixez le profilé sur un support plein, à l’horizontale ou à la verticale.',
      'Raccordez phase, neutre et terre en protégeant le raccordement de l’eau, puis rétablissez le courant.'
    ],
    installNote: 'Une pose en extérieur engage l’étanchéité du raccordement. Faites-la réaliser par un électricien si vous avez le moindre doute.',
    emptyCartText: 'Choisissez une teinte et une longueur, puis ajoutez la pièce.',
    emptyCartButton: 'Voir les appliques',
    infosShipping: SHIPPING_DRAFT,
    infosWarranty: WARRANTY_LEGAL,
    unknowns: [
      'Correspondance entre les puissances annoncées (12 à 48 W) et les cinq longueurs : non publiée.',
      'Indice IP65 et certifications CE/RoHS : annonces fournisseur, sans document joint.',
      'Poids par longueur : le tableau indique « 2 à 2,9 lb » sans préciser le modèle.',
      'Contradiction fournisseur : « résistant à l’humidité » dans le tableau, « IP65 » dans le titre et sur les visuels.',
      'Flux lumineux réel et température de couleur en kelvins : non communiqués.',
      'Prix de vente TTC : à fixer.'
    ],
    blocking: []
  },
  // ─────────────────────────────────────────────────────────────────────────
  {
    dir: 'ae-1005005192168697',
    assetDir: 'ae-1005005192168697',
    name: 'Nuage',
    heading: 'Abat-jour à déplier Nuage, trois formats',
    category: 'Abat-jour',
    colorLabel: 'Couleur',
    sizeLabel: 'Format',
    defaultColor: 'blanc',
    colors: {
      blanc: { label: 'Blanc', g: ['#FAF7F1', '#E2DDD4'], tile: '#F5F2EB', pitch: 'Le blanc est la seule finition proposée : ce sont les plis, pas la couleur, qui font le volume.' }
    },
    sizes: [
      size('m', '42 × 42 cm', '35 cm déplié', 42, 'le plus petit', 'Le plus petit format : une feuille de 42 × 42 cm, pour un diamètre annoncé de 35 cm une fois dépliée.', 'Diamètre déplié 35 cm'),
      size('l', '60 × 40 cm', '48 cm déplié', 60, 'format intermédiaire', 'Format intermédiaire : une feuille de 60 × 40 cm, pour un diamètre annoncé de 48 cm une fois dépliée.', 'Diamètre déplié 48 cm'),
      size('xl', '85 × 54 cm', '65 cm déplié', 85, 'le plus grand', 'Le plus grand format : une feuille de 85 × 54 cm, pour un diamètre annoncé de 65 cm une fois dépliée.', 'Diamètre déplié 65 cm')
    ],
    views: [
      ['01-180c3942.jpg', 'Dans le salon', 'Abat-jour nuage blanc suspendu au-dessus d’un canapé'],
      ['02-68b68102.jpg', 'Les dimensions', 'Schéma fournisseur des trois formats et des diamètres après dépliage'],
      ['03-ad54607f.jpg', 'Le dépliage', 'Les quatre étapes de mise en forme de l’abat-jour, du plat au volume'],
      ['04-3d701613.jpg', 'Abat-jour seul', 'Visuel fournisseur précisant qu’il s’agit d’un abat-jour seul, sans lampe'],
      ['05-c94ada02.png', 'Version colorée', 'Abat-jour nuage peint par l’acheteur, à titre d’exemple'],
      ['06-793559dd.jpg', 'Dans plusieurs pièces', 'Abat-jour nuage installé dans un salon, une chambre et une entrée']
    ],
    shortDesc: 'Un abat-jour livré à plat, à mettre en forme soi-même : les feuilles se déplient en un volume irrégulier. Trois formats, blanc, sans partie électrique.',
    bullets: [
      'Montage facile, en quatre étapes.',
      '42 × 42, 60 × 40 ou 85 × 54 cm.',
      'Blanc : s’accorde à tout décor.',
      'Papier ou plastique : non tranché.',
    ],
    badges: ['3 formats', 'Livré à plat', 'Blanc', 'Abat-jour seul'],
    specs: [
      ['Type', 'Abat-jour seul, livré à plat'],
      ['Formats de feuille', '42 × 42 cm, 60 × 40 cm, 85 × 54 cm'],
      ['Diamètres annoncés après dépliage', '35 cm, 48 cm, 65 cm'],
      ['Couleur', 'Blanc'],
      ['Matière', 'Annoncée « papier » sur les visuels et « plastique » dans le tableau du fournisseur'],
      ['Poids indiqué', '0,24 kg, sans précision de format'],
      ['Partie électrique', 'Aucune : l’abat-jour n’est pas un appareil électrique'],
      ['Origine indiquée', 'Chine'], ['Référence fournisseur', 'DIY Cloud Lamp']
    ],
    carton: [
      ['Feuilles de l’abat-jour', '1 jeu, à plat, dans le format choisi'],
      ['Câble et rosace', 'non inclus'],
      ['Douille', 'non incluse'],
      ['Ampoule', 'non incluse']
    ],
    pose: [
      ['1. Déplier', 'les feuilles, à plat'],
      ['2. Mettre en forme', 'en quatre étapes'],
      ['3. Suspendre', 'sur un kit existant'],
      ['Ampoule', 'source froide conseillée']
    ],
    details: [
      ['La mise en forme', 'L’abat-jour arrive à plat. Le fournisseur montre quatre étapes pour lui donner son volume : le résultat dépend de votre pliage.'],
      ['Les trois formats', 'Les feuilles mesurent 42 × 42, 60 × 40 ou 85 × 54 cm, pour des diamètres annoncés de 35, 48 et 65 cm une fois dépliées.'],
      ['Le volume irrégulier', 'Aucune pièce n’est identique : les plis se font à la main, la silhouette varie.'],
      ['La matière', 'Le fournisseur écrit « papier » sur ses visuels et « plastique » dans son tableau. Nous ne tranchons pas à sa place.'],
      ['Ce qui est dans le carton', 'Les feuilles seules. Le visuel du fournisseur le précise lui-même : abat-jour uniquement, sans lampe.'],
      ['La chaleur de l’ampoule', 'Avec une matière non confirmée, une source froide et de faible puissance est la seule à envisager tant que le point n’est pas tranché.']
    ],
    descriptionLines: [
      'Nuage est livré à plat : les feuilles se déplient et se mettent en forme à la main, en quatre étapes montrées par le fournisseur. Deux exemplaires ne se ressemblent pas exactement.',
      'Trois formats sont proposés : des feuilles de 42 × 42, 60 × 40 ou 85 × 54 cm, qui donnent des diamètres annoncés de 35, 48 et 65 cm une fois dépliées.',
      'Le colis ne contient que l’abat-jour : ni câble, ni rosace, ni douille, ni ampoule. La matière est annoncée de façon contradictoire par le fournisseur (« papier » sur les visuels, « plastique » dans le tableau), et ce point doit être tranché avant toute mise en vente.'
    ],
    faqs: [
      ['Est-ce une suspension complète ?', 'Non. Le colis contient uniquement l’abat-jour, livré à plat. Le visuel du fournisseur le précise lui-même.'],
      ['Faut-il le monter soi-même ?', 'Oui. Les feuilles arrivent à plat et se mettent en forme à la main, en quatre étapes.'],
      ['Quelles sont les dimensions ?', 'Les feuilles mesurent 42 × 42, 60 × 40 ou 85 × 54 cm selon le format. Une fois dépliées, le fournisseur annonce des diamètres de 35, 48 et 65 cm.'],
      ['En quelle matière est-il fait ?', 'Le fournisseur écrit « papier » sur ses visuels et « plastique » dans son tableau de caractéristiques. Nous publions cette contradiction telle quelle et n’affirmons ni l’une ni l’autre.'],
      ['Quelle ampoule utiliser ?', 'Tant que la matière n’est pas confirmée, aucune recommandation de puissance ne peut être donnée. Ce point est bloquant avant la mise en vente.']
    ],
    benefits: [
      ['Aucun exemplaire identique', ''],
      ['Trois formats, deux mesures chacun', 'Pour chaque format, la fiche donne la taille de la feuille à plat et le diamètre annoncé après dépliage.'],
      ['La contradiction est publiée', 'Papier ou plastique : le fournisseur dit les deux. Nous l’écrivons au lieu de choisir la version qui vend le mieux.']
    ],
    guarantee: RETURN_GUARANTEE,
    scale: {
      kicker: 'Le bon format',
      title: 'Voyez le format réel',
      intro: 'Les trois formats sont dessinés à l’échelle de leur feuille à plat. Le plan de référence mesure 160 cm de large.',
      reference: 'repère : plan de 160 cm'
    },
    bulbLine: 'Ampoule : non fournie. Aucune puissance ne peut être conseillée tant que la matière n’est pas confirmée.',
    installSteps: [
      'Dépliez les feuilles à plat, sur une surface propre.',
      'Mettez l’abat-jour en forme en suivant les quatre étapes du visuel fournisseur.',
      'Suspendez-le sur un kit de suspension existant, courant coupé pendant l’opération.'
    ],
    installNote: 'La matière n’est pas confirmée par le fournisseur. Tant qu’elle ne l’est pas, tenez l’abat-jour éloigné de toute source chaude.',
    emptyCartText: 'Choisissez un format, puis ajoutez la pièce.',
    emptyCartButton: 'Voir les abat-jour',
    infosShipping: SHIPPING_DRAFT,
    infosWarranty: WARRANTY_LEGAL,
    unknowns: [
      'Matière : « papier » sur les visuels, « plastique » dans le tableau du fournisseur.',
      'Comportement au chaud et compatibilité avec une ampoule donnée : non communiqués.',
      'Poids : 0,24 kg indiqués sans préciser à quel format cela correspond.',
      'Système d’accroche sur un kit de suspension : non décrit.',
      'Prix de vente TTC : à fixer.'
    ],
    blocking: [
      'Matière contradictoire (papier ou plastique) sur un abat-jour destiné à entourer une source lumineuse : point de sécurité à trancher avant publication.'
    ]
  },
  // ─────────────────────────────────────────────────────────────────────────
  // Épingle 55 — relevé du 14 septembre 2026 sur fr.aliexpress.com/item/1005007029906536.html
  // Cotes lues sur le schéma fournisseur (description/06-09.jpg), pas sur le tableau de specs
  // qui n'en donne aucune. Le déport mural n'est documenté nulle part : il n'est pas publié.
  {
    dir: 'ae-1005007029906536',
    assetDir: 'ae-1005007029906536',
    name: 'Épingle 55',
    heading: 'Applique murale double tube Épingle 55, 55 cm',
    category: 'Appliques murales',
    colorLabel: 'Orientation',
    sizeLabel: 'Format',
    defaultColor: 'droite',
    colors: {
      droite: { label: 'Version droite', g: ['#C9A56A', '#8A6B33'], tile: '#B8944F', pitch: 'La branche courte porte le tube haut à droite. C’est la version à poser à droite du lit, du miroir ou du téléviseur.' },
      gauche: { label: 'Version gauche', g: ['#C9A56A', '#8A6B33'], tile: '#A88445', pitch: 'Le miroir exact de la version droite. Les deux se posent en paire symétrique de part et d’autre d’un point fixe.' }
    },
    sizes: [
      size('m', '55 cm', 'format unique', 55, 'le seul format proposé', 'Le fournisseur ne propose qu’une taille : 55 cm de haut pour 10 cm de large vue de face. Le tube mesure 7 cm de haut et 3 cm de large.', 'Format unique')
    ],
    // Galerie Estrora : série générée en img2img à partir des photos fournisseur, recette
    // carrousel du cerveau TECHNIQUE. Décisions du 14/09 : finition dorée uniquement,
    // deux appliques en miroir sur chaque décor lifestyle.
    views: [
      ['../carrousels/epingle-55-v1/01-cover-fond-blanc.png', 'L’applique', 'L’applique dorée seule sur fond blanc, tige en épingle et deux tubes de verre dépoli visibles'],
      ['../carrousels/epingle-55-v1/02-passage-clair-50m2.png', 'Dans un passage', 'Deux appliques dorées en miroir de part et d’autre d’une porte, dans le passage clair d’un appartement de 50 m²'],
      ['../carrousels/epingle-55-v1/03-escalier-garde-corps-plein-paris.png', 'Dans un escalier', 'Deux appliques dorées encadrant un miroir ovale, au départ d’un escalier à marches pleines'],
      ['../carrousels/epingle-55-v1/04-tete-lit-vert-eau.png', 'En tête de lit', 'Deux appliques dorées symétriques au-dessus d’une tête de lit vert d’eau, lit fait et rideaux tirés'],
      ['../carrousels/epingle-55-v1/05-salon-pavillon-familial.png', 'Au salon', 'Deux appliques dorées encadrant un mur de cadres, dans le salon d’un pavillon familial'],
      ['../carrousels/epingle-55-v1/06-coin-repas-bleu-50m2.png', 'Au coin repas', 'Deux appliques dorées au-dessus d’un soubassement bleu, dans le coin repas d’un appartement de 50 m²'],
      ['../carrousels/epingle-55-v1/07-porte-verte-66m2.png', 'Autour d’une porte', 'Deux appliques dorées de part et d’autre d’une porte verte à moulures, dans un appartement de 66 m²'],
      ['../carrousels/epingle-55-v1/09-macro-finition.png', 'La finition', 'Gros plan de la bague en laiton brossé et du tube de verre dépoli'],
      ['../carrousels/epingle-55-v1/10-dimensions.png', 'Les cotes', 'Applique de face sur fond studio : 55 cm de haut, 34,5 cm de bras court, 10 cm de large, tube de 7 cm sur 3 cm']
    ],
    sections: [],
    shortDesc: 'Une applique murale en métal doré : une tige fine pliée en épingle, deux tubes de verre dépoli montés à deux hauteurs, qui éclairent vers le haut et vers le bas. Hauteur 55 cm. Deux orientations, gauche et droite, à poser en paire ou seule.',
    bullets: [
      'Deux G9, ampoules non fournies.',
      '55 cm de haut, 10 cm de large.',
      'Métal doré et verre dépoli.',
      'Version gauche ou droite, au choix.'
    ],
    badges: ['55 cm', 'Métal doré', 'Deux tubes', 'Gauche ou droite'],
    specs: [
      ['Type', 'Applique murale'],
      ['Matière du corps', 'Fer'],
      ['Finition', 'Métal plaqué doré'],
      ['Hauteur totale', '55 cm'],
      ['Bras court', '34,5 cm'],
      ['Largeur vue de face', '10 cm'],
      ['Tube', '7 cm de haut, 3 cm de large'],
      ['Nombre de sources', '2'],
      ['Culot', 'G9'],
      ['Ampoules', 'non fournies'],
      ['Sens de l’éclairage', 'vers le haut et vers le bas'],
      ['Tension indiquée', '90 à 260 V'],
      ['Orientations proposées', 'gauche et droite'],
      ['Résistance à l’eau', 'annoncée non résistante à l’eau'],
      ['Origine indiquée', 'Chine'],
      ['Référence fournisseur', 'TRAZOS']
    ],
    carton: [
      ['Applique murale', '1, dans l’orientation choisie'],
      ['Ampoules', 'non incluses, deux G9 à prévoir'],
      ['Visserie de fixation', 'non communiquée par le fournisseur'],
      ['Notice', 'non communiquée par le fournisseur']
    ],
    pose: [
      ['1. Couper le courant', 'au disjoncteur'],
      ['2. Fixer la platine', 'sur un support plein'],
      ['3. Raccorder', 'phase, neutre, terre'],
      ['4. Poser les ampoules', 'deux G9, non fournies']
    ],
    details: [
      ['La tige en épingle', 'Une tige fine part de la platine ronde, descend, et remonte en deux branches parallèles réunies par une courbe. C’est cette silhouette haute et étroite qui donne son nom à l’applique.'],
      ['Les deux tubes', 'Deux tubes de verre dépoli sont montés à deux hauteurs différentes, un sur chaque branche. L’un éclaire vers le haut, l’autre vers le bas.'],
      ['Gauche ou droite', 'La tige est asymétrique : les deux versions sont le miroir l’une de l’autre. Choisissez selon le côté du mur, ou prenez-en une de chaque pour une paire symétrique.'],
      ['Les ampoules', 'Deux ampoules à culot G9 sont nécessaires et ne sont pas fournies. Le fournisseur ne recommande aucune puissance.'],
      ['Les cotes', 'Elles sont lues sur le schéma coté du fournisseur : 55 cm de haut, 34,5 cm jusqu’au bas du tube supérieur, 10 cm de large vue de face.'],
      ['Le déport mural', 'Le fournisseur ne le communique pas. Nous ne publions pas de valeur que nous n’avons pas mesurée.']
    ],
    descriptionLines: [
      'Épingle 55 est une applique murale en fer plaqué doré. Une tige fine part d’une platine ronde et se replie en épingle ; deux tubes de verre dépoli y sont montés à deux hauteurs différentes, l’un éclairant vers le haut, l’autre vers le bas.',
      'L’ensemble mesure 55 cm de haut pour 10 cm de large vue de face. Chaque tube fait 7 cm de haut et 3 cm de large. Le bras court mesure 34,5 cm, du haut de la platine au bas du tube supérieur. Ces valeurs sont lues sur le schéma coté du fournisseur.',
      'Deux orientations sont proposées, gauche et droite, miroir l’une de l’autre. Deux ampoules à culot G9 sont nécessaires et ne sont pas fournies. Le fournisseur annonce une tension de 90 à 260 V et une applique non résistante à l’eau.'
    ],
    faqs: [
      ['Les ampoules sont-elles fournies ?', 'Non. Deux ampoules à culot G9 sont nécessaires et doivent être achetées séparément. Le fournisseur n’indique aucune puissance recommandée.'],
      ['Quelle différence entre la version gauche et la version droite ?', 'La tige est asymétrique : les deux versions sont le miroir l’une de l’autre. Le tube haut se trouve à gauche sur l’une, à droite sur l’autre. Le choix se fait à la commande.'],
      ['Peut-on l’installer dans une salle de bain ?', 'Non. Le fournisseur annonce lui-même une applique non résistante à l’eau, même s’il cite la salle de bain dans ses usages. Nous retenons la caractéristique technique, pas la liste d’usages.'],
      ['Quelles sont les dimensions ?', '55 cm de haut, 10 cm de large vue de face. Chaque tube mesure 7 cm de haut et 3 cm de large. Le déport depuis le mur n’est pas communiqué par le fournisseur.'],
      ['La lumière est-elle réglable ?', 'Non. Le fournisseur n’annonce aucune variation d’intensité ni aucun choix de température de lumière.']
    ],
    benefits: [
      ['Deux orientations, dites avant l’achat', 'Gauche et droite sont deux références distinctes, pas un réglage. C’est écrit avant le bouton, pas après la livraison.'],
      ['Des cotes relevées, pas estimées', '55 cm, 34,5 cm, 10 cm, 7 cm et 3 cm sont lues sur le schéma coté du fournisseur. Ce qu’il ne donne pas, nous ne l’écrivons pas.'],
      ['Ce qui manque est dit', 'Les ampoules ne sont pas fournies et le déport mural n’est pas communiqué. Les deux sont annoncés sur la fiche, pas découverts au déballage.']
    ],
    guarantee: RETURN_GUARANTEE,
    scale: {
      kicker: 'La bonne hauteur',
      title: 'Voyez la hauteur réelle',
      intro: 'L’applique est dessinée à l’échelle. Le plan de référence mesure 160 cm de large : comparez-le à votre mur avant de choisir.',
      reference: 'repère : plan de 160 cm'
    },
    bulbLine: 'Ampoule : deux G9, non fournies.',
    installSteps: [
      'Coupez le courant au disjoncteur, puis déposez l’ancien luminaire s’il y en a un.',
      'Fixez la platine ronde sur un support plein, à la hauteur choisie.',
      'Raccordez phase, neutre et terre, posez les deux ampoules G9, puis rétablissez le courant.'
    ],
    installNote: 'L’applique est annoncée non résistante à l’eau : elle ne se pose ni en extérieur, ni en volume de sécurité d’une salle de bain.',
    emptyCartText: 'Choisissez une orientation, puis ajoutez la pièce.',
    emptyCartButton: 'Voir les appliques',
    infosShipping: SHIPPING_DRAFT,
    infosWarranty: WARRANTY_LEGAL,
    unknowns: [
      'Puissance en watts, flux lumineux réel, poids et longueur de câble : non communiqués. Le « 249-2000 » du tableau fournisseur est une plage de formulaire, pas une valeur.',
      'Température de lumière : aucune option proposée, aucune valeur annoncée.',
      'Déport mural : absent de la fiche et des schémas. Le 10 cm est une largeur vue de face.',
      'Interrupteur tactile annoncé dans le tableau de caractéristiques mais visible sur aucune des 18 images.',
      'Certification indiquée « CCC, ce », sans numéro d’organisme ni document.',
      'Prix de vente TTC : à fixer.'
    ],
    blocking: [
      'Le fournisseur liste la salle de bain dans les usages tout en annonçant un produit non résistant à l’eau. La mention salle de bain ne doit jamais être reprise.',
      'Marquage CE non documenté : la conformité doit être obtenue avant toute mise en vente d’un luminaire raccordé au secteur.',
      'Interrupteur tactile non vérifiable sur les visuels : ne pas l’annoncer tant qu’il n’est pas confirmé.'
    ]
  },
];
