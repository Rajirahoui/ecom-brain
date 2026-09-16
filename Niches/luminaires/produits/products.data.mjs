// Contenu des fiches produit Estrora.
// Règle : chaque valeur écrite ici est lisible sur la fiche fournisseur ou sur une de ses
// photos. Ce qui n'est pas lisible reste « non communiqué » et part dans `unknowns`.
// Aucun avis, aucun volume de vente, aucun prix barré, aucun délai non vérifié.

import { size, SHIPPING_DRAFT, WARRANTY_LEGAL, RETURN_GUARANTEE } from './products.shared.mjs';
import { ALIEXPRESS } from './products.aliexpress.mjs';

const TEMU = [
  // ─────────────────────────────────────────────────────────────────────────
  {
    dir: 'temu-601100366703821',
    assetDir: 'temu-601100366703821',
    name: 'Atelier 27',
    heading: 'Abat-jour en métal Atelier 27, Ø 27 cm, compatible E27',
    category: 'Abat-jour',
    colorLabel: 'Couleur',
    sizeLabel: 'Diamètre',
    defaultColor: 'vert',
    colors: {
      jaune: { label: 'Jaune', g: ['#E9C72B', '#C69D17'], tile: '#E0BC24', pitch: 'Un jaune franc, à utiliser comme point d’accent dans une pièce neutre.' },
      gris: { label: 'Gris', g: ['#C9C6BF', '#9B9994'], tile: '#B4B2AD', pitch: 'Un gris sobre qui se fond dans un plafond clair.' },
      rose: { label: 'Rose', g: ['#E98E9B', '#C96F7B'], tile: '#D9828E', pitch: 'Un rose doux qui réchauffe une palette de tons neutres.' },
      kaki: { label: 'Kaki', g: ['#A29B72', '#79724F'], tile: '#8D865F', pitch: 'Un kaki sourd, proche des teintes naturelles du bois et du lin.' },
      noir_blanc: { label: 'Noir et blanc', g: ['#292724', '#EAE7E1'], tile: 'linear-gradient(135deg,#292724 0 50%,#EAE7E1 50%)', pitch: 'Un extérieur noir et un intérieur clair : le contraste se voit quand la lampe est allumée.' },
      noir: { label: 'Tout noir', g: ['#393735', '#171615'], tile: '#242321', pitch: 'Un noir intégral, la finition la plus graphique de la série.' },
      blanc: { label: 'Blanc', g: ['#F4F1EA', '#D9D5CC'], tile: '#EEEAE2', pitch: 'Un blanc discret qui laisse la lumière prendre toute la place.' },
      bleu: { label: 'Bleu', g: ['#91C2CD', '#6398A5'], tile: '#79ADB8', pitch: 'Un bleu doux, dans l’esprit des cuisines rétro.' },
      vert: { label: 'Vert', g: ['#7BA17B', '#507552'], tile: '#648A66', pitch: 'Un vert feutré, la teinte la plus proche des lampes d’atelier d’origine.' }
    },
    sizes: [size('m', 'Ø 27 cm', 'format unique', 27, 'seul format proposé',
      'Le diamètre vérifié est de 27 cm : un format compact, à comparer à la largeur du meuble ou de l’îlot qu’il doit surplomber.', 'Format unique')],
    views: [
      ['../carrousels/atelier-27-v3/01-cover-fond-blanc.png', 'Le produit', 'Abat-jour Atelier 27 vert monté sur un kit de suspension E27 ; câble, douille et ampoule non inclus'],
      ['../carrousels/atelier-27-v3/02-bauhaus-parisien-jaune-gris-bleu.png', 'Cuisine Bauhaus', 'Abat-jours Atelier 27 jaune, gris et bleu au-dessus d’un îlot de cuisine'],
      ['../carrousels/atelier-27-v3/03-seventies-inox-rose.png', 'Salle à manger seventies', 'Abat-jour Atelier 27 rose au-dessus d’une table ronde en inox'],
      ['../carrousels/atelier-27-v3/04-maison-campagne-kaki.png', 'Maison de campagne', 'Abat-jour Atelier 27 kaki au-dessus d’une table de salle à manger en bois'],
      ['../carrousels/atelier-27-v3/05-cabane-atlantique-bleu-blanc-kaki.png', 'Cabane atlantique', 'Abat-jours Atelier 27 bleu, blanc et kaki au-dessus d’un îlot face à l’océan'],
      ['../carrousels/atelier-27-v3/06-chalet-retro-noir.png', 'Chalet rétro', 'Abat-jour Atelier 27 noir au-dessus d’une table de chalet'],
      ['../carrousels/atelier-27-v3/07-bistrot-fifties-vert-rose-jaune.png', 'Bistrot fifties', 'Abat-jours Atelier 27 vert, rose et jaune au-dessus d’un îlot de bistrot'],
      ['../carrousels/atelier-27-v3/08-neo-folklore-noir-blanc.png', 'Entrée néo-folklore', 'Abat-jour Atelier 27 noir et blanc dans un couloir d’entrée'],
      ['../carrousels/atelier-27-v3/09-dimensions.png', 'Les dimensions', 'Diamètre de l’abat-jour Atelier 27 : 27 cm']
    ],
    shortDesc: 'Un abat-jour en métal de 27 cm de diamètre, aux lignes d’atelier, décliné en neuf coloris. Il se monte sur un kit de suspension E27 qui n’est pas fourni.',
    bullets: [
      'Installation facile sur douille E27.',
      'Dôme en métal, Ø 27 cm.',
      'Neuf couleurs : s’accorde à tout décor.',
      'Abat-jour seul : ni câble ni ampoule.',
    ],
    badges: ['Ø 27 cm', 'Métal', 'Compatible E27', '9 coloris'],
    specs: [
      ['Type', 'Abat-jour seul'], ['Matière', 'Métal'], ['Diamètre', '27 cm'],
      ['Hauteur', 'Non communiquée par le fournisseur'],
      ['Compatibilité annoncée', 'Douille à vis E27'],
      ['Partie électrique', 'Aucune : l’abat-jour n’est pas un appareil électrique'],
      ['Coloris', 'Jaune, gris, rose, kaki, noir et blanc, tout noir, blanc, bleu, vert'],
      ['Origine indiquée', 'Guangdong, Chine'], ['Référence fournisseur', 'GU1620576']
    ],
    carton: [
      ['Abat-jour en métal', '1, dans le coloris choisi'], ['Câble et rosace', 'non inclus'],
      ['Douille', 'non incluse'], ['Ampoule', 'non incluse'], ['Visserie', 'non incluse']
    ],
    pose: [
      ['1. Choisir le kit', 'suspension à douille E27'],
      ['2. Couper le courant', 'au disjoncteur'],
      ['3. Monter l’abat-jour', 'sur la bague du kit'],
      ['Raccordement électrique', 'personne qualifiée conseillée']
    ],
    details: [
      ['Le dôme en métal', 'Une forme évasée de 27 cm de diamètre, qui reprend les codes du luminaire d’atelier.'],
      ['Les trois ouvertures', 'Elles allègent visuellement le sommet et laissent passer un peu de lumière vers le plafond.'],
      ['L’ouverture de fixation', 'Le fournisseur annonce une compatibilité avec une douille à vis E27 ; le schéma est dans la galerie.'],
      ['Les neuf coloris', 'Du blanc au noir, avec des teintes jaune, rose, bleu, vert, gris et kaki.'],
      ['Ce qui est dans le carton', 'L’abat-jour, et rien d’autre. Les accessoires visibles sur les photos servent à la mise en scène.'],
      ['L’entretien', 'Un chiffon doux et sec suffit. Pas de produit abrasif sur la peinture.']
    ],
    descriptionLines: [
      'Atelier 27 associe un dôme en métal évasé, un bord légèrement relevé et trois ouvertures hautes, dans un diamètre de 27 cm.',
      'La lumière obtenue dépend de l’ampoule et du kit de suspension choisis. La forme, ouverte vers le bas, peut laisser l’ampoule visible selon l’angle de vue.',
      'Le fournisseur annonce une compatibilité avec une douille E27. Le câble, la rosace, la douille et l’ampoule sont à acheter séparément.'
    ],
    faqs: [
      ['La suspension complète est-elle incluse ?', 'Non. Le colis contient uniquement l’abat-jour en métal. Le câble, la rosace, la douille et l’ampoule visibles sur certaines photos servent à la mise en scène.'],
      ['Quelle douille faut-il prévoir ?', 'Le fournisseur annonce une compatibilité avec une douille à vis E27. Vérifiez le système de bague de votre kit avant l’achat.'],
      ['L’ampoule est-elle fournie ?', 'Non. Choisissez une ampoule E27 dont la puissance respecte les limites indiquées par le fabricant de votre kit de suspension.'],
      ['Quelles sont les dimensions exactes ?', 'Le diamètre annoncé est de 27 cm. La hauteur n’est pas communiquée de façon lisible par le fournisseur : nous ne l’inventons pas.'],
      ['Quels coloris sont proposés ?', 'Jaune, gris, rose, kaki, noir et blanc, tout noir, blanc, bleu et vert.']
    ],
    benefits: [
      ['La teinte choisie change la pièce', ''],
      ['Un seul diamètre, annoncé clairement', 'Un seul format existe : 27 cm. Nous préférons l’écrire plutôt que de laisser croire à une gamme de tailles.'],
      ['Ce qui n’est pas inclus est écrit', 'Le câble, la rosace, la douille et l’ampoule ne sont pas fournis. C’est dit ici, pas en petits caractères après la commande.']
    ],
    guarantee: RETURN_GUARANTEE,
    scale: {
      kicker: 'Le bon diamètre',
      title: 'Voyez le format réel',
      intro: 'Le diamètre annoncé est de 27 cm. Le plan dessiné mesure 160 cm de large : il sert de repère pour comparer l’abat-jour à votre meuble.',
      reference: 'repère : plan de 160 cm'
    },
    bulbLine: 'Ampoule : non fournie. Prévoyez une ampoule à culot E27.',
    installSteps: [
      'Coupez le courant au disjoncteur avant toute intervention.',
      'Montez l’abat-jour sur un kit de suspension à douille E27, en suivant la notice de ce kit.',
      'Rétablissez le courant, puis vérifiez la tenue de l’abat-jour sur sa bague.'
    ],
    installNote: 'Le raccordement au plafond se fait en 230 V. Si vous n’êtes pas à l’aise, faites-le faire par un électricien.',
    emptyCartText: 'Choisissez un coloris, puis ajoutez la pièce.',
    emptyCartButton: 'Voir les abat-jour',
    infosShipping: SHIPPING_DRAFT,
    infosWarranty: WARRANTY_LEGAL,
    unknowns: [
      'Hauteur de l’abat-jour : non lisible sur la fiche fournisseur.',
      'Diamètre exact de l’ouverture de fixation : non communiqué.',
      'Poids et épaisseur du métal : non communiqués.',
      'Prix de vente TTC : à fixer.',
      'Délai client réel depuis la Belgique : à confirmer avant publication.'
    ],
    blocking: []
  },
  // ─────────────────────────────────────────────────────────────────────────
  {
    dir: 'temu-601103756215229',
    assetDir: 'temu-601103756215229',
    name: 'Nébuleuse 32',
    heading: 'Abat-jour sculptural blanc Nébuleuse 32, 32 × 19,5 cm',
    category: 'Abat-jour',
    colorLabel: 'Couleur',
    sizeLabel: 'Format',
    defaultColor: 'blanc',
    colors: {
      blanc: { label: 'Blanc', g: ['#F8F5EE', '#DED9D0'], tile: '#F2EFE8', pitch: 'Une finition blanche uniforme : ce sont les couches superposées, pas la couleur, qui font le relief.' }
    },
    sizes: [size('m', '32 × 19,5 cm', 'format unique', 32, 'seul format proposé',
      'Le format vérifié est de 32 cm de large sur 19,5 cm de haut. Comparez ces mesures à l’emplacement prévu avant de choisir votre kit de suspension.', 'Format unique')],
    views: [
      ['01-92ab3427.png', 'Dans la chambre', 'Abat-jour blanc Nébuleuse 32 suspendu dans une chambre'],
      ['02-f8900c40.png', 'Allumé', 'Abat-jour Nébuleuse 32 allumé dans un salon'],
      ['03-0792c074.png', 'Les dimensions', 'Schéma fournisseur : 32 cm de large et 19,5 cm de haut'],
      ['04-8fbd02dc.png', 'Vue d’ensemble', 'Abat-jour Nébuleuse 32 blanc vu en entier'],
      ['05-3bfbb8dc.png', 'De profil', 'Vue de profil de l’abat-jour blanc Nébuleuse 32'],
      ['06-bf517f1b.png', 'Coin salon', 'Abat-jour Nébuleuse 32 au-dessus d’une table de salon'],
      ['07-dc4b6f12.png', 'Dans la cuisine', 'Abat-jour Nébuleuse 32 mis en scène dans une cuisine'],
      ['08-d054bf84.png', 'Intérieur clair', 'Abat-jour Nébuleuse 32 suspendu dans un intérieur clair']
    ],
    shortDesc: 'Des couches blanches superposées dessinent une silhouette sculpturale. Format vérifié : 32 cm de large sur 19,5 cm de haut. Abat-jour seul, sans partie électrique.',
    bullets: [
      'Installation facile sur kit existant.',
      '32 cm de large, 19,5 cm de haut.',
      'Blanc : s’accorde à tout décor.',
      'Douille compatible non communiquée.',
    ],
    badges: ['32 × 19,5 cm', 'Plastique', 'Blanc', 'Abat-jour seul'],
    specs: [
      ['Type', 'Abat-jour seul'], ['Matière', 'Plastique'], ['Couleur', 'Blanc'],
      ['Largeur', '32 cm'], ['Hauteur', '19,5 cm'],
      ['Douille compatible', 'Non précisée par le fournisseur'],
      ['Partie électrique', 'Aucune : l’abat-jour n’est pas un appareil électrique'],
      ['Origine indiquée', 'Guangdong, Chine'], ['Référence fournisseur', 'PW7948276']
    ],
    carton: [
      ['Abat-jour blanc', '1'], ['Câble et rosace', 'non inclus'],
      ['Douille', 'non incluse'], ['Ampoule', 'non incluse'], ['Visserie', 'non incluse']
    ],
    pose: [
      ['1. Vérifier l’ouverture', 'avant d’acheter le kit'],
      ['2. Couper le courant', 'au disjoncteur'],
      ['3. Monter l’abat-jour', 'sur le kit de suspension'],
      ['Entretien', 'chiffon doux et sec, sans solvant']
    ],
    details: [
      ['Les couches courbes', 'Elles se superposent et forment une silhouette irrégulière, différente selon l’angle.'],
      ['Le format', '32 cm de large sur 19,5 cm de haut : les cotes figurent sur le schéma fournisseur, dans la galerie.'],
      ['La finition blanche', 'Elle garde le volume visuellement léger et s’accorde aux tons naturels comme aux couleurs vives.'],
      ['La matière', 'Le fournisseur indique une fabrication en plastique. Aucune autre précision n’est donnée.'],
      ['Ce qui est dans le carton', 'L’abat-jour seul. Le câble, la rosace, la douille et l’ampoule ne sont pas fournis.'],
      ['La compatibilité', 'Le type de douille et le diamètre de l’ouverture ne sont pas précisés : ils doivent être vérifiés avant la mise en vente.']
    ],
    descriptionLines: [
      'Nébuleuse 32 se compose de couches blanches qui se croisent autour de la source lumineuse et donnent à l’abat-jour l’allure d’un petit objet sculptural.',
      'Ses dimensions vérifiées sont de 32 cm de large sur 19,5 cm de haut. Le rendu lumineux dépend de l’ampoule, de sa température de couleur et du kit de suspension retenus.',
      'Le fournisseur ne précise ni le type de douille ni le diamètre de l’ouverture de fixation. Cette compatibilité doit être confirmée avant toute publication.'
    ],
    faqs: [
      ['S’agit-il d’une suspension complète ?', 'Non. Le colis contient uniquement l’abat-jour blanc. Le câble, la rosace, la douille et l’ampoule visibles sur les mises en scène ne sont pas inclus.'],
      ['Quelles sont ses dimensions ?', 'L’abat-jour mesure 32 cm de large et 19,5 cm de haut.'],
      ['Quelle douille faut-il utiliser ?', 'Le fournisseur ne le précise pas. La compatibilité doit être vérifiée à partir de l’ouverture de fixation : nous ne l’annonçons pas tant qu’elle n’est pas confirmée.'],
      ['L’ampoule est-elle fournie ?', 'Non. L’ampoule et toute la partie électrique sont à acheter séparément.'],
      ['La lumière sera-t-elle douce ?', 'Les couches blanches diffusent la lumière, mais le résultat dépend de l’ampoule choisie. Aucune mesure photométrique n’est annoncée par le fournisseur.']
    ],
    benefits: [
      ['Un relief qui se voit éteint', ''],
      ['Un seul format, mesuré', 'Un seul format existe : 32 × 19,5 cm, relevé sur le schéma du fournisseur. Aucune autre dimension n’est annoncée.'],
      ['Ce qui reste inconnu est écrit', 'Le type de douille n’est pas précisé par le fournisseur. Nous l’écrivons ici au lieu de supposer un culot E27.']
    ],
    guarantee: RETURN_GUARANTEE,
    scale: {
      kicker: 'Le bon format',
      title: 'Voyez le format réel',
      intro: 'Le format vérifié est de 32 cm de large sur 19,5 cm de haut. Le plan dessiné mesure 160 cm : il sert de repère de comparaison.',
      reference: 'repère : plan de 160 cm'
    },
    bulbLine: 'Ampoule : non fournie. Le type de douille compatible n’est pas communiqué par le fournisseur.',
    installSteps: [
      'Vérifiez la forme et le diamètre de l’ouverture avant de choisir votre kit de suspension.',
      'Coupez le courant au disjoncteur avant toute intervention.',
      'Montez l’abat-jour sur le kit, puis rétablissez le courant.'
    ],
    installNote: 'Le raccordement au plafond se fait en 230 V. Si vous n’êtes pas à l’aise, faites-le faire par un électricien.',
    emptyCartText: 'Choisissez le format, puis ajoutez la pièce.',
    emptyCartButton: 'Voir les abat-jour',
    infosShipping: SHIPPING_DRAFT,
    infosWarranty: WARRANTY_LEGAL,
    unknowns: [
      'Type de douille compatible : non précisé par le fournisseur.',
      'Diamètre de l’ouverture de fixation : non communiqué.',
      'Poids : non communiqué.',
      'Prix de vente TTC : à fixer.'
    ],
    blocking: [
      'Délai fournisseur annoncé de 23 à 42 jours ouvrés vers la Belgique : au-dessus du plafond interne de 30 jours. Produit non publiable en l’état.'
    ]
  }
];

export const PRODUCTS = [...TEMU, ...ALIEXPRESS];
