# Tri d'une passe de la chasse aux sites de niche — règles

Raji cherche des **boutiques de niche** qui font de la publicité Google Shopping en France : un site dont les produits tiennent en un mot (miroirs, horloges murales, poufs, mocassins, chaussons, dalles de garage, sacs à langer, rétroviseurs de caravane). Plusieurs modèles d'une même chose, chez un petit vendeur. Ce tri vient AVANT le contrôle des campagnes : il retire seulement ce qui n'est clairement pas une boutique de niche. Le catalogue et les campagnes trancheront le reste plus tard.

**Règle de doute : dans le doute, GARDE.** Un site gardé à tort coûte un contrôle ; un site écarté à tort est perdu pour Raji. Raji veut beaucoup plus de sites par passe (2026-11-01).

## Le site vend un produit (Raji, 2026-11-01)

Le site doit vendre un produit, un objet. Écarte l'alimentaire (aliments, boissons, compléments alimentaires) et tout site qui ne vend pas d'objet (voir « Écarte »). La règle « seulement des sites de drop » du 2026-10-31 est **retirée** : Raji estime qu'elle écartait de bons sites. Se gardent donc désormais, du moment qu'ils vendent en ligne des produits d'une seule famille :
- les fournisseurs pour professionnels, l'industrie ou le chantier (étiquettes, aimants de levage, bâches de camion, mobilier de bureau, matériel de restauration) ;
- les fabricants et les artisans qui vendent leurs objets en ligne, sur mesure ou fabriqués en France compris ;
- les revendeurs de marques d'une seule famille (stylos, cheminées, filaments, cordages, appareils photo) ;
- les pièces détachées vendues par référence de modèle ;
- la matière vendue au mètre ou en rouleaux (tissu, feutrine, toile de paillage).

## Format des lignes

- `domaine | N produits : titre · titre · …` : noms des pages produit lus dans le plan du site (12 au plus, coupés à 60 caractères). **Juge sur ces produits**, jamais sur le seul nom de domaine.
- `domaine | sans plan : <titre>` : plan du site illisible ; il ne reste que le titre de la page d'accueil. Juge sur ce titre.
- `domaine | sans plan : bloque` : site protégé. Garde-le.
- `domaine | sans plan : non lu` : plan pas lu, Shopify freinait. Garde-le : son catalogue sera lu au jugement.
- `domaine | sans plan : mort` : le domaine ne répond plus (DNS). Juge-le comme un « sans-plan » : écarte-le seulement si son nom montre nettement un service, un commerce local, une enseigne ou une marque connue.
- `domaine | sans plan : sans-plan` : ni plan du site ni titre d'accueil. Juge-le comme `mort`, sur son nom.
- Un « sans plan » dont le nom montre nettement un aliment (biltong, kombucha, rooibos, kéfir en marque de boisson) ou un motif HALAL s'écarte aussi : l'alimentaire et le gate valent sur le nom seul. Une extension de domaine (.cafe, .bar, .wine) ne suffit pas à montrer un aliment.

## Ne fait jamais écarter un site

- Le pays, la langue ou l'extension du domaine (Québec, Allemagne, .br, .jp, site en anglais) : Raji veut tous ceux qui ont des campagnes en France.
- Le fait d'être fabricant, artisan, fournisseur pour professionnels ou revendeur de marques, du moment que le site vend ses produits en ligne (Raji, 2026-11-01).

## Garde

- Une boutique d'un seul type de produit, étrangère comprise.
- Un site « sans plan » dont le titre évoque une boutique d'un seul type de produit.
- Une boutique mixte homme et femme quand il y a des produits pour homme (mocassins, chaussons, kimonos de JJB, manteaux).
- Un spécialiste d'un seul sport ou d'un seul loisir (badminton, boxe thaï, hockey, snowboard, modélisme naval).
- Une boutique de friandises pour chien, même avec un article au porc.
- Les articles musulmans : siwak, nigelle, bakhoor, sarouel, gandoura, qamis, layette.
- Les boutiques en ligne de globes, pneus, autoradios, couettes, mosaïque, extincteurs, onduleurs, et en général de toute famille de produits étroite.

## Écarte

- **Services et commerces locaux** : restaurants (fréquents : un mot comme « mandoline » ou « pichet » ramène des restaurants), traiteurs, hôtels, gîtes, laveries, avocats, dentistes, médecins, écoles, cours, clubs, écoles de sport, serruriers, entreprises de dépannage, installateurs et artisans qui vendent une pose dans leur région, entretien d'extincteurs, location, immobilier, concessionnaires auto, magasins physiques d'une seule ville.
- **Pas une boutique** : logiciel, SaaS, application, blog, média, magazine, forum, wiki, annuaire, site d'entreprise industrielle sans boutique (semi-conducteurs, chimie lourde), site vide ou de démonstration (« hello world », lorem ipsum), domaine parqué ou à vendre, site d'articles sans produit (contenu SEO, articles en indonésien, etc.).
- **Alimentaire** : aliments, boissons, compléments alimentaires, épiceries.
- **Généralistes** : plusieurs familles de produits sans lien (meubles + déco + cuisine ; fournitures de bureau ; cadeaux ; grand magasin ; place de marché ; enseigne ou grande chaîne comme Amazon, Leroy Merlin, Decathlon, Cdiscount, Manomano ; généraliste de la pêche ; généraliste de la glisse qui mêle plusieurs sports).
- **Marques connues** : grandes marques grand public (maisons de mode, Duplicolor, Selle SMP, Selle San Marco, snowboards Rome, Ride, Jones ou Capita, Li-Ning, 123pneus, Nashi Argan, Guerlain, Izipizi).
- **Gate HALAL (veto)** :
  - mode femme, bijoux femme, chaussures femme, lingerie, maroquinerie femme ;
  - cosmétiques : savons, huile d'argan et huiles cosmétiques, soins de la peau, soins des cheveux, parfums, maquillage ;
  - alcool (vin, bière, spiritueux, cidre, kits de vinification), porc, bonbons à la gélatine ;
  - jeux d'argent, CBD et cannabis, produits pour adultes ;
  - objets religieux d'autres cultes (statues de Bouddha, objets hindous ou chrétiens, poudre de Holi, décorations de Noël et d'Halloween), astrologie, numérologie, lithothérapie, tarot, voyance ;
  - contrefaçons, IPTV ;
  - tout produit qui ne se montre pas sans femme.

## Exemples des passes précédentes

Depuis le 2026-11-01, la règle des sites de drop est retirée. Seuls restent les écarts pour service, alimentaire, généraliste, marque connue, grand e-commerçant et gate HALAL. Les chocolatiers (passe 6) et le sirop d'érable (passe 8) s'écartent comme alimentaire ; les étiquettes, big bags et caillebotis (passe 9) se gardent.

- Écartés : restaurant « Mandoline Grill Haus » ; infineon.com (semi-conducteurs) ; installateurs de stores au Québec ; leurredelapeche.fr (généraliste de la pêche) ; savonches.com (fausses doudounes Canada Goose) ; dalletek.co (IPTV) ; sugargang.com (bonbons) ; boutiques de savon et d'argan ; boutiques de vin.
- Gardés : boutiques de mocassins, de chaussons, de sabots ; boutique de dalles de garage ; boutique de bulbes à fleurs ; boutique de sacs à langer ; boutiques d'autoradios GPS ; boutique de kimonos de JJB ; boutique de siwak.
- Passe 6, écartés : poseurs de sols en résine, d'escaliers ou de carports avec des pages par ville ; réseau de la marque Jacuzzi et ses concessionnaires ; Aquarelle (livraison de fleurs) ; kamadojoe.com (marque connue) ; boutiques de tricot brésiliennes (mode femme) ; chocolats-yannickalleno.com (marque de grand chef).
- Passe 6, gardés : fabricants de jacuzzis d'un seul produit ; catalogues d'enseignes néon.
- Règle des artisans : écarte quand les titres situent l'activité dans des villes ou une région, ou montrent surtout un service (pose, installation, entretien, réalisations par commune) ; garde quand ils montrent des modèles ou un catalogue.
- Passe 6, jugement final, gardés : boutiques de tissus au mètre et de mercerie ; un seul loisir (modélisme naval, kits de broderie, broderie diamant, laine et crochet).
- Passe 6, jugement final, écartés : les grandes surfaces d'un univers entier, avec des milliers de produits et de grandes marques (pièce moto, nautisme, plongée, modélisme toutes échelles, salle de bain et plomberie) ; les grands e-commerçants européens, même sur une seule niche (Benuta pour le tapis, stoffe.de pour le tissu).
- Passe 7, écartés : décorations et costumes de Noël (objets d'une fête chrétienne) ; protoxyde d'azote vendu pour un usage récréatif ; grandes surfaces d'un seul sport ou loisir avec plusieurs milliers de produits de toutes marques (golf, airsoft, skate, déguisement) ; marques connues (VICE et L.A.B. Golf, Gibbon pour la slackline, Morey pour le bodyboard, DPA pour les micros).
- Passe 7, gardés : boutiques d'un seul sport ou loisir autour de 1 000 produits ou moins ; boutiques de déguisements dont l'échantillon ne montre que des costumes femme (les titres sont souvent pris dans l'ordre alphabétique) ; pages qui vendent une seule offre, en mono-produit ; fabricant d'un seul produit, même médical.
- Passe 8, écartés : disques et cartes préchargés de jeux (HyperSpin, RetroPie), comme l'IPTV ; médailles de baptême (objet chrétien) ; hijabs (mode femme) ; loueurs de gonflables, de jukebox et de bornes d'arcade ; logiciels de prise de rendez-vous ; grande surface de l'apiculture (4 225 produits) ; épiceries du Québec où l'alcool pèse lourd ; domaines expirés repris par des sites de jeux d'argent.
- Passe 8, gardés : boutiques de handpans, de défibrillateurs, de fil à tricoter, de timbres.
- Passe 9, écartés : grands e-commerçants européens, même sur un seul produit (lyophilisés vendus dans sept pays) ; marques connues (Forge de Laguiole, monbento, Stressless) ; listes et cartes de jeux préchargés ; produits faits pour tromper un test de dépistage ; danse classique femme ; cosmétiques pour homme ; sites de campagne politique.
- Passe 9, gardés : plateaux et pieds de table ; boutique de sacs mixte homme et femme.
- Passe 9, jugement final, écartés : imprimeurs de publicité qui mêlent plusieurs familles (banderoles, drapeaux, roll-up, stands, comptoirs) ; magasin hi-fi d'une région ; matériaux de jardin livrés dans une seule région ; grande surface de la sublimation (plus de 10 000 produits) ; filiale d'un groupe industriel mondial (Palram).
- Passe 9, jugement final, gardés : télécommandes de remplacement, même avec des dizaines de milliers de références ; étiquettes, big bags, foutas, caillebotis, voiles d'ombrage.
- Passe 10, écartés : kéfir, kombucha, biltong et rooibos vendus comme aliments ou boissons ; marques connues (Kokopelli, Becquet).
- Passe 10, gardés : matériel de fermentation (bocaux, kefirmakers) et machines à biltong ; quilling ; canevas ; rouets.
- Passe 10, jugement final, gardés : boutiques de salopettes mixtes tenues par une société estonienne et une LTD.
- Passe 11, écartés : e-commerçants présents dans plus de cinq pays européens (Trendcarpet, Medhoodie) ; domaines qui imitent une marque (BlenderBottle) ; vêtements aux logos de marques ou aux personnages sous licence ; sweats ésotériques.
- Passe 11, gardés : boutiques de produits personnalisés d'une seule famille (t-shirts, sweats, rubans, caleçons photo), comme les deux choix de Raji porteclepersonnalise.com et mon-totebag.com ; boutiques de CarPlay sans marque.
- Passe 12, écartés : animaux vivants (pas des objets) ; décoration d'Halloween ; figurines de personnages féminins d'anime ; grandes surfaces de la fête (plus de 4 000 produits).
- Passe 12, gardés : bâches ; squishies et kendamas ; articles du Ramadan.
- Passe 13, écartés : réparation par envoi (calculateurs d'airbag) ; magnétothérapie vendue pour guérir ; columbariums (crémation) ; charbon et accessoires pour chicha ou cannabis ; grands e-commerçants présents dans 10 à 19 pays (posterstore, europosters, compass24) ; marques connues (Yoder, Bradley, Nontron, Tubadzin).
- Passe 13, gardés : fournisseurs pour professionnels, fabricants, revendeurs de marques et pièces détachées, sous la règle du 2026-11-01 ; magasins de jouets de moins de 1 000 produits ; petites boutiques présentes dans plusieurs pays (olibetta, environ 150 produits par site).
- Passe 14, écartés : accessoires dédiés à l'alcool (verres à whisky ou à vin, casiers à vin) ; magnétothérapie ; constructeurs de maisons et cuisinistes qui vendent une pose ou un showroom ; chaînes de puériculture et grandes surfaces de plus de 5 000 produits ; marques connues (New Balance, Flaconi en parfumerie).
- Passe 14, gardés : nourriture pour animaux (comme les friandises pour chien) ; boîtes à bijoux ; boutiques de canapés ; boutiques présentes dans cinq pays au plus.
- Passe 15, écartés : produits illicites en France (kits de débridage, suppression FAP ou EGR, détecteurs de radar) ; encres de tatouage et maquillage permanent ; urnes funéraires ; loueurs (chapiteaux, matériel de réception) et réseaux d'installateurs par département ; restaurants « smokehouse » ; grandes surfaces de plus de 5 000 produits.
- Passe 15, gardés : pièces détachées par référence, même nombreuses (barres de toit par modèle) ; emballages, gobelets, étiquettes ; boutiques de bois de chauffage dont les titres ne montrent que des produits.
- Passe 17, écartés : même vendeur sur plus de cinq pays (knifestock, proswimwear, topregal, hockerty : tous leurs domaines) ; magasins de jouets de toutes marques au-delà d'environ 3 000 produits ; fleuristes qui livrent des bouquets ; growshops (armoires de culture, engrais BioBizz) ; supports à jambon ; bols tibétains gravés Om vendus avec de l'encens ; bonbonnières de communion et matériel d'église ; cartes cadeaux et patrons de couture en PDF (pas un objet) ; comparateurs d'affiliation ; paillettes cosmétiques.
- Passe 17, gardés : boutiques d'une seule famille avec des noms ou écussons sous licence (nichoirs, chaussons de club) ; fabricants et fournisseurs dont la ville apparaît dans les titres de pages, quand les pages montrent des produits ; bougies dont une partie sert au baptême (la partie se laisse de côté) ; revendeurs de baskets en édition limitée vendues au-dessus du prix neuf.
- Rappel de la passe 17 : une ligne « sans plan : sans-plan » ou « sans plan : mort » ne s'écarte jamais parce que le site est mort ; elle se juge sur le nom (lignes 22 à 24).
- Passe 18, écartés : torréfacteurs qui vendent surtout leur café (alimentaire), carafes à décanter (accessoire d'alcool), broches à fleurs et camées (bijoux femme), divinités sur des tentures (Bouddha, Ganesh), objets publicitaires pour les entreprises, catalogues identiques sur plus de cinq pays (porte-clés gravés, Steamery, Skull Shaver).
- Passe 18, gardés : meubles de cuisine en kit déclinés par taille (une famille, même au-delà de 5 000 produits) ; pages « hello world » dont le nom montre une boutique d'un produit.
- Passe 19, écartés : théâtres, aires de jeux et loueurs (playhouse, structures gonflables, paddle par ville) ; poupées sexuelles et contenus adultes ; cartouches de protoxyde d'azote parfumées ou en bonbonnes ; aliments pour bétail d'un groupe industriel ; marques de surf connues du grand public (Lost, Rusty) ; logos de marques auto sur des accessoires.
- Passe 19, gardés : boutiques d'un seul loisir de 1 000 produits ou moins (pêche) ; un même catalogue sur cinq pays au plus ; spécialiste d'une famille étroite au-delà de 5 000 produits (puzzles) ; domaines qui associent une marque et un produit (revendeurs possibles).
- Passe 20, écartés : bougies où dominent des corps de femme ou des bouteilles d'alcool de marque ; symboles païens (runes, Mjolnir) ; domaines qui clonent une marque connue (AeroPress) ; producteurs de micro-pousses fraîches (alimentaire) ; brodeurs à façon pour les entreprises.
- Passe 20, gardés : fabricant présent dans cinq pays, le .eu ne comptant pas comme un pays (déshydrateurs Benchfoods) ; magasin d'une ville qui vend une famille étroite en ligne (machines à coudre) ; tissus de patchwork, même au-delà de 4 000 produits.
- Passe 21, écartés : copies de marques de compléments alimentaires ; réseaux de magasins (« trouver un magasin ») ; poseurs d'attelages, de pare-brise ou de stores dont le nom porte une ville ou une région ; salons de « foot spa » ; bains de pieds « détox » ; noms de marques auto sur des horloges ou des porte-plaques ; motifs Disney ou DC en impression à la demande.
- Passe 21, gardés : même vendeur sur cinq pays au plus (bouchons d'oreilles earplugs.*, horloges coucou cuckoopalace.*) ; coffres de toit déclinés par véhicule au-delà de 5 000 produits.
- Passe 22, écartés : laveurs de vitres et de moquettes, rénovateurs de baignoires, installateurs de chauffe-eau, de panneaux solaires ou d'adoucisseurs ; concessionnaires et loueurs de voiturettes de golf ; pistes de karting ; alambics et matériel de distillation d'alcool ; domaines parqués ; grande surface de l'éclairage au-delà de 15 000 produits.
- Passe 22, gardés : ampoules d'une famille étroite même à 8 000 produits ; marques de robinetterie connues des seuls professionnels ; magasins d'une ville qui vendent en ligne (tondeuses).
- Passe 23, écartés : dépanneurs et poseurs de portes de garage, volets roulants, climatisation, monte-escaliers et chatières dont les titres montrent des villes, des devis ou des réparations ; salons itinérants de spas (« Hot Tub Expo ») ; fabricants mondiaux et marques connues de monte-escaliers (TK Elevator, Acorn) ; chopes en étain et quaichs (accessoires d'alcool) ; boutiques de cadeaux gravés de toutes sortes ; domaines repris par des casinos.
- Passe 23, gardés : blogs ou guides d'un seul produit sans ville (robots de piscine, monte-escaliers) ; titres « produit + région » sans service affiché, quand la ligne montre des modèles ; même vendeur sur exactement cinq pays (solarpowersupply.*) ; nom ambigu dans le doute (amuletaska).
- Passe 24, écartés : magasins d'hydroponie toutes marques, armoires de culture et engrais pour le cannabis (« big bud », « bud doublin ») comme les growshops ; vendeurs de paillis ou de terre livrés dans une seule région ; poseurs de filets anti-oiseaux, de moustiquaires et de voiles d'ombrage dont les titres montrent des villes ou des chantiers ; même vendeur sur plus de cinq pays (flyscreenmaxx.* avec fliegengittermaxx.de, bluntumbrellas.*) ; domaines repris par un catalogue sans rapport.
- Passe 24, gardés : boutiques d'hydroponie pour la salade sans signe de cannabis ; boutiques de lampes de culture seules ; magasins d'une ville sans preuve qu'ils ne vendent pas en ligne (poêles, mobilier de jardin) ; quincaillerie de porte d'une seule famille même au-delà de 15 000 produits ; même catalogue de pièces de poêles à pellets sur quatre pays.
- Passe 25, écartés : dépanneurs et poseurs de volets roulants, de portes de garage et d'alarmes dont le nom porte une ville ou un département ; blogs d'avis d'affiliation ; aquarium public ; domaine repris par un blog sans rapport.
- Passe 25, gardés : pages d'exemple ou « hello world » dont le nom montre un produit (volet-roulant-solaire, abri-de-jardin-pas-cher) ; magasin d'une ville qui vend des pièces en ligne (vélo électrique à Marseille) ; fournisseurs d'échelles et d'échafaudages.
- Passe 26, écartés : mots pris dans d'autres mots ou noms de lieux (« palmes » dans des noms d'hôtels et d'assurances, « biwak » dans Biwako, le lac japonais, « appat » dans zappatos ou rappatoys) ; dépanneurs et poseurs de chauffe-eau, d'iPhone ou de ponts élévateurs ; sociétés de vidange de fosses (« siphoning ») ; outils et services de reprogrammation de calculateurs (débridage) ; caves à vin (accessoire d'alcool) ; même vendeur sur plus de cinq pays (rappatoys.*, quinze pays) ; sandales pour femme (zappatos.*, gate HALAL).
- Passe 26, gardés : boutiques d'un produit dont la ville ou la région n'apparaît que dans le nom quand la ligne montre des modèles (lits escamotables en Gironde) ; magasins d'outdoor ou de bushcraft ; revendeurs d'iPhone reconditionnés ; fournisseurs pour professionnels (presses à balles, siphons de dosage, évacuation des toits).
- Passe 27, écartés : concessionnaires, fabricants, salons, loueurs, racheteurs et assureurs de camping-cars ; grandes surfaces d'accessoires pour camping-car (7 000 à 12 000 produits, tout l'univers) ; vidangeurs de fosses et de cuves à fioul ; clés de jeux vidéo et sociétés d'informatique (« digicode ») ; coiffeuses à domicile ; faux site de déstockage au nom d'une enseigne.
- Passe 27, gardés : boutiques de coiffeuses (le meuble) ; fabricants et boutiques de micro-stations d'épuration et de fosses septiques ; magasins d'accastillage dont la ligne ne montre qu'un titre.
- Passe 28, écartés : marbriers et poseurs dont le nom porte une région.
- Passe 28, gardés : boutiques de puzzles 3D, de pêche, de lance-pierres, d'abris pour chevaux et de serres en verre.
- Passe 29, écartés : loueurs et prestataires de monte-meubles ; réparateurs de stores ; magasin d'instruments de musique de toutes sortes.
- Passe 29, gardés : boutiques de gazon synthétique, de sacs à langer, de linge de maison campagne et de boîtes à musique personnalisées.
- Passe 30, écartés : mot court pris dans d'autres mots (« cibi » dans bistrots, Ibiza, sociétés de conseil) ; épiceries italiennes et sans gluten (alimentaire) ; applicateurs de résine au sol (service).
- Passe 30, gardés : boutiques de broderie diamant (diamond painting), de crochet, de métiers à tisser, de résine époxy, de drones FPV, de vélos électriques, de lave-mains, de ciels de lit et de cadeaux personnalisés.
- Passe 31, écartés : couvreurs (service) ; gardés : rocking-chairs, saunas et bassins.
- Passe 32, écartés : guides d'isolation (service) ; gardés : outil de perçage de tôle.
