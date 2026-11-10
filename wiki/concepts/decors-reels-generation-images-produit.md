---
type: concept
title: Décors réels pour la génération d'images produit
created: 2026-09-14
updated: 2026-09-16
tags: [images, decors, generation, photo, luminaires, estrora]
aliases:
  - Décors réels
  - Bibliothèque de décors
  - Banque de décors
topics: []
knowledge_domain: technical
cerveaux: [TECHNIQUE, CREATION]
relations:
  - {type: permet, target: "carrousel produit img2img"}
  - {type: dépend_de, target: "gate HALAL"}
sources: ""
---

# Décors réels pour la génération d'images produit

> Base cumulative, demandée par Raji le **2026-09-14** : *« tous les décors que tu recherches, je veux qu'à chaque fois ça améliore la génération d'images pour les décors réels — garde-le dans le cerveau pour que ce soit la base la plus réelle possible, et améliore-toi »*.
>
> **Comment s'en servir :** on la lit **avant** chaque recherche de décors, et on l'enrichit **après** chaque passe. La recette d'exécution vit dans `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT)` ; cette page-ci porte ce qu'on a appris en le faisant.

## Les photos elles-mêmes sont gardées

Les photographies réelles servant de base sont conservées dans **`raw/decors-reels/`** — 96 photographies au 2026-09-14, `projection/` (73, principalement annonces meublées PAP) et `vitrine/` (23, AD, Houzz, ArchDaily). Ce sont des **sources**, donc immuables : on ne les republie pas, on en reprend l'architecture, les matières, la lumière et le cadrage. Inventaire et mode d'emploi : `raw/decors-reels/_index.md`.

Les regarder **avant** de lancer une recherche : une base déjà en banque épargne une passe entière, à condition de ne pas resservir un décor déjà publié.

## Le principe qui tient tout

**Le décor n'est jamais inventé : il est repris d'une photographie d'un lieu réellement construit et réellement photographié.** La génération y pose le produit. Ce qui interdit deux raccourcis :

1. **Ne jamais chercher le produit** sur Google Images. Ce qui remonte, ce sont les visuels des concurrents, eux-mêmes générés par IA. Générer d'après eux, c'est empiler de l'IA sur de l'IA : perspectives molles, matières plastiques, lumière sans source. On cherche **la pièce**.
2. **Ne jamais réutiliser** un décor déjà servi **dans toute la niche** — carrousel, section « Le rendu chez vous », bannière, collection. Une photo de base est brûlée dès le premier usage. Compte aussi comme répétition : le même logement vu d'une autre pièce, et le même motif décoratif répété d'un produit à l'autre.
   Contrôle obligatoire avant génération : `python3 _Scripts/decors_utilises.py <niche>` doit afficher **zéro photo réutilisée** ; `--exclure` sort la liste des décors déjà publiés, à coller dans le brief. Premier passage le 2026-09-14 : 10 photos réutilisées sur 58, motifs « noyer », « parisien » et « chambre » sur-représentés.

## Deux régimes, décidés par la surface

| Surface | Régime | Ce qu'on cherche |
|---|---|---|
| Bannière d'accueil, collection, visuel de marque | **Vitrine** | Haussmannien, villa contemporaine, matières nobles, lumière travaillée. Elle doit faire **rêver**. |
| Carrousel produit, image de fiche | **Projection** | T2/T3, maison de lotissement. Le client doit **se reconnaître**. |

Test : *cette image doit-elle faire rêver, ou faire se reconnaître ?*

## Sources qui ont fonctionné, par régime

Relevé sur les 17 passes recensées entre le 2026-09-07 et le 2026-09-14 (143 décors).

### Régime vitrine

| Source | Usages | Ce qu'elle donne |
|---|---:|---|
| **AD Magazine France** (`admagazine.fr`) | 80 | La plus productive. Appartements haussmanniens photographiés par des professionnels, lumière naturelle franche, matières lisibles. Les visites d'appartements parisiens de 40 à 60 m² donnent des cadrages serrés utilisables tels quels. |
| **Maison&Objet** (`maison-objet.com`) | 20 | Bon pour les tendances de matière et de palette, moins pour le cadrage — beaucoup de mises en scène de salon professionnel. |
| **Ideat**, **Architectural Digest**, **ArchDaily** | 23 | Utiles en extérieur et en architecture contemporaine. ArchDaily verse vite dans la maison d'architecte : à filtrer. |

### Régime projection

| Source | Usages | Ce qu'elle donne |
|---|---:|---|
| **PAP** (`pap.fr`, annonces immobilières meublées) | 12 | **La meilleure trouvaille de la série.** Ce sont des photographies de vrais logements loués : radiateurs, prises, plinthes, mobilier dépareillé, objets qui traînent. Aucune mise en scène. C'est exactement ce qu'aucune source de décoration ne peut fournir. |
| **Houzz** (`houzz.fr`) | 12 | Projets de particuliers. Qualité inégale, mais les rénovations d'appartements donnent le bon niveau. |
| **Airbnb** | 2 | Piste ouverte, peu exploitée : logements meublés ordinaires, photographiés proprement. |

### Retour de passe — Silex 30, sections rendu et installation (2026-09-14)

- **PAP Septfonds, maison T3 de 70 m² : bonne base.** La galerie donne une vraie pièce de vie compacte avec escalier peint, cuisine courante, poutres, canapé et petit mobilier ; l'escalier reste lisible sans devenir architectural ou spectaculaire.
- **PAP Melun, appartement meublé de 45,88 m² : bonne base.** Le couloir montre portes standard, interrupteurs, plinthes, sol stratifié, banc à chaussures et salle d'eau ouverte. C'est une base plus juste qu'un projet Houzz pour une section de projection.
- **PAP Angoulême, maison de 122 m² : décevant pour la requête.** L'annonce décrit explicitement un escalier intérieur en bois, mais aucune des seize photos de la galerie ne le montre ; ne pas confondre pertinence du texte d'annonce et utilité visuelle.
- **PAP Le Mans, colocation meublée : partiellement utile.** Les chambres et le séjour sont crédibles, mais les sept photos sont redondantes et ne donnent ni montée d'escalier ni vrai couloir de distribution.
- **Houzz « couloir » : trop décoré pour cette passe.** Le résultat rue de Maubeuge est construit et réel, mais le vert profond, les boiseries et la verrière le placent du côté vitrine ; PAP reste le meilleur gisement pour la projection médiane.

**À retenir :** pour la projection, chercher **des annonces immobilières meublées** plutôt que de la décoration. C'est le gisement le plus réaliste identifié à ce jour.

### Retour de passe — Liseuse 30, sections rendu et installation (2026-09-14)

- **PAP Concarneau, T2 meublé de 41 m² : source polyvalente et juste.** Une même galerie a fourni une chambre double sans mise en scène et un salon habité avec fauteuil dépareillé, radiateur, portes-fenêtres et table encombrée juste ce qu'il faut. Deux pièces différentes d'un même logement restent acceptables lorsqu'elles servent deux usages nettement distincts.
- **PAP Ablon-sur-Seine, chambre en colocation : excellente base petite chambre.** Lit métallique, bureau noir, chaise bois et couette froissée donnent immédiatement la bonne échelle sociale et spatiale. La photo est pauvre décorativement, ce qui est précisément sa force en projection.
- **PAP Sannois, T2 meublé : bonne entrée fonctionnelle.** Placards hauts, console étroite et passage direct vers le séjour donnent des repères de circulation qu'une image de décoration supprime souvent.
- **PAP Paris 16e, chambre de 9 m² : décevant pour une paire d'appliques.** La micro-surface est vraie mais la galerie montre surtout kitchenette et douche ; le mur du canapé-lit n'offre pas deux zones de pose crédibles.
- **PAP Roanne, studio de 13 m² : crédible mais trop serré.** Le mur du lit est encombré par le bureau rabattable et les rangements ; forcer deux produits aurait dénaturé la base.
- **PAP Noisy-le-Grand, T2 récent : réel mais trop neutre.** Le séjour presque vide et la chambre générique donnent moins de signaux de vie que les bases de Concarneau, Ablon et Sannois.

**À retenir :** une galerie PAP peut être minée pièce par pièce ; conserver le plan réel, puis choisir **un seul objet quotidien par image** suffit à préserver la projection. Pour une paire de liseuses, la surface libre du mur compte davantage que la taille annoncée du logement.

### Retour de passe — Anneau, sections rendu et installation (2026-09-14)

- **Le contrôle d'unicité précède obligatoirement la génération.** Quatre premières bases issues de Melun, Concarneau, Champigny-sur-Marne et Sannois avaient déjà été publiées pour Silex 30 ou Liseuse 30. Elles ont été rejetées avant livraison et remplacées ; une photographie conservée dans la banque n'est pas pour autant disponible si elle a déjà servi.
- **Quatre annonces PAP neuves ont fourni quatre logements distincts :** passage compact à Grenoble, chambre parentale à Dijon, salon de T3 à Rennes et entrée étroite à Lille. Les quatre photographies ont été versées dans `raw/decors-reels/projection/` avec le préfixe `anneau--`.
- **Ordinaire ne veut pas dire vide.** L'architecture et le mobilier abordable de l'annonce restent la base, mais la pièce est habillée avant la pose du produit : lit entièrement fait, salon avec coussins/plaid/tapis, entrée et couloir avec tapis/patère/manteau/panier.
- **Un seul objet oublié reste la limite.** Enveloppe, livre ou clés peuvent être légèrement de travers ; les autres éléments sont du rangement ou de l'habillage intentionnel. Cinq objets dispersés produisent une impression de négligence.
- **Le contrôle final est local et global.** `python3 _Scripts/decors_utilises.py luminaires` ne doit contenir aucune ligne de réutilisation impliquant la passe en cours. Le rapport a confirmé zéro collision pour `anneau-rendu-et-installation-v1` avant la génération.

**À retenir :** la séquence correcte est désormais banque locale → exclusions de toutes les passes publiées → recherche neuve → contrôle Python → génération. Ne jamais générer en considérant la banque comme un stock libre.

### Retour de passe — Palet, sections rendu et installation (2026-09-14)

- **Une suspension décorative a besoin d'un plan qui justifie sa position.** Pour le Palet, quatre bases PAP ont été retenues uniquement parce qu'elles montrent une table, un plan snack ou un bureau sous une zone de plafond exploitable ; une suspension au milieu d'un volume vide a été exclue.
- **Quatre annonces et quatre villes rendent la série réellement distincte :** salle à manger à La Garenne-Colombes, cuisine ouverte à Antibes, coin repas à Hennebont et chambre-bureau à Nanterre. Les quatre photos sont versées dans `raw/decors-reels/projection/` avec le préfixe `palet--`.
- **La pièce habillée se décrit par fonction.** Salle à manger : sets ou nappe, quelques pièces de vaisselle, bouquet simple. Cuisine : deux ou trois objets utiles, plan encore lisible. Chambre-bureau : lit entièrement fait avec couette retombante et 2 à 4 oreillers, bureau équipé sans écran lisible.
- **Le plan peut être ajusté, pas remplacé.** Un coin repas rectangulaire sous rampant à Rouen a été écarté parce qu'il aurait fallu inventer une table ronde et une verticalité de câble crédible ; une bonne base nécessite moins de reconstruction.
- **L'installation finale doit aussi être habitée.** Le résultat posé au-dessus d'une table reprend les mêmes règles de vaisselle et bouquet ; l'image de contrôle n'est pas un studio vide.

**À retenir :** pour une suspension, valider avant tout le triplet plafond plat + câble vertical + plan centré. Puis habiller le plan avec trois catégories maximum et garder un seul objet quotidien décentré.

### Retour de passe — Coupole, sections rendu et installation (2026-09-14)

- **Cette passe inaugure le gabarit d'installation « lampe à poser ».** Les trois gestes ne reprennent aucun code de luminaire câblé : lampe sortie du carton avec cordon lové, fiche engagée dans une prise française Type E, puis lampe allumée avec interrupteur de cordon visible. Tableau électrique, platine, raccordement, conducteur et outil sont explicitement interdits.
- **Quatre logements PAP neufs et distincts ont fourni les scènes de projection :** chambre à Chilly-Mazarin, entrée de petite maison à Viry-Jura près d'Oyonnax, studio-bureau à Nantes et salon compact à Nogent-sur-Marne. Les quatre bases sont versées dans `raw/decors-reels/projection/` avec le préfixe `coupole--`.
- **La prise devient un repère de produit.** Pour une lampe à poser, garder prise, plinthe, chemin du cordon et interrupteur en ligne rend l'usage immédiatement compréhensible sans texte ni main.
- **Le décor doit être habillé jusque dans la documentation d'installation.** Carton et câble seuls donnent une image de studio ; canapé avec coussins et plaid, tapis et un objet simple maintiennent la projection sans encombrer le geste.
- **Le verrou fournisseur doit être trié avant génération.** Les vues 01, 02, 04 et 06 montrent la Coupole à dôme nervuré ; les vues 03 et 05 montrent un autre abat-jour cylindrique et ont été écartées pour éviter une hybridation du produit.

**À retenir :** le gabarit des lampes à poser est désormais `déballer → poser et brancher → allumer`, avec exactement une lampe, aucune main, une prise française crédible et un interrupteur de cordon lisible. Ce gabarit sert de base aux passes Colonne 183, Bille, Halo et Fuseau.

### Retour de passe — Colonne 183, sections rendu et installation (2026-09-14)

- **Quatre logements PAP neufs et distincts ont fourni les scènes :** angle de canapé à Paris 13e, coin lecture à Bordeaux, petite pièce de télétravail à Villenave-d’Ornon et chambre à Villemomble. Les quatre bases sont versées dans `raw/decors-reels/projection/` avec le préfixe `colonne-183--`.
- **Un grand lampadaire se place à côté d’une assise.** Même dans une pièce bureau, la base longe le mur ou la chaise et ne coupe jamais la circulation ; le placer au centre transforme la scène en catalogue.
- **La preuve d’allumage doit tomber sur l’usage.** Pour la Colonne 183, la tête ovale est inclinée vers le bas et sa face LED reste visible ; le faisceau éclaire directement canapé, fauteuil, livre, bureau ou lit. Un halo sur le plafond ne prouve pas assez clairement que le lampadaire éclaire la zone de vie.
- **Le gabarit “lampe à poser” doit être transposé à la taille du produit.** Déballage = base, deux sections de tige, tête et cordon ; assemblage = lampadaire debout, éteint, fiche dans une prise française ; résultat = tête orientée et lumière dirigée vers l’assise. Aucun tableau électrique, platine, raccordement, outil, fil nu, main ou télécommande.
- **Le verrou fournisseur peut contenir le poison même quand la géométrie est juste.** Les vues 01/02/04/06 ont servi à verrouiller base, tige, col de cygne et tête, mais leurs personnes, main, télécommande et textes allemands ont été explicitement traités comme bruit interdit.

**À retenir :** pour un lampadaire de lecture orientable, montrer la face LED et le faisceau **vers le bas sur une surface utile** est plus démonstratif qu’un halo mural ou plafond ; cette direction doit être écrite dans chaque prompt et contrôlée visuellement avant livraison.

### Retour de passe — Bille, sections rendu et installation (2026-09-14)

- **Une veilleuse rechargeable demande son propre gabarit.** La séquence utile est `déballer → brancher le câble USB dans le port de l'embase → retirer le câble et allumer par le bouton tactile`. Le résultat final doit être explicitement sans câble : la prise n'est qu'une étape de charge, pas une alimentation permanente.
- **Quatre logements PAP neufs et distincts ont fourni les scènes de projection :** chambre adulte à Plaisir, chambre familiale transformée sobrement en chambre d'enfant à Serris, séjour avec étagère à Moisenay et chambre-bureau sombre à Nantes. Les quatre bases sont versées dans `raw/decors-reels/projection/` avec le préfixe `bille--`.
- **Un petit produit exige un cadrage plus proche que la pièce.** À 8,5 cm de diamètre, la Bille disparaît dans un plan de chambre entier. Les cadrages retenus se placent à hauteur de plateau et gardent seulement assez de lit, canapé, tapis ou fenêtre pour prouver le contexte.
- **La pièce reste habillée même lorsque le geste est technique.** Lit fait, deux à quatre oreillers, plaid et un livre suffisent ; carton, câble et chargeur ne remplacent jamais l'habillage du logement.
- **L'absence de main ne doit pas masquer le tactile.** Le dernier visuel montre clairement le bouton gris centré et le dôme allumé, sans doigt ni silhouette. Le geste est compris par la succession des trois images.
- **Le filigrane reste un contrôle image par image.** Le premier résultat final l'avait conservé sur la couette ; une retouche ciblée a reconstruit le motif du tissu sans modifier le produit, le cadrage ou la lumière.

**À retenir :** pour une petite veilleuse USB rechargeable, écrire séparément l'état du câble dans chaque image — lové au déballage, branché pendant la recharge, absent après charge — et cadrer à hauteur de plateau pour préserver la lisibilité mobile.

### Retour de passe — Épingle 55, carrousel v1 (2026-09-14)

- **Houzz France a fourni six bonnes bases initiales et une base de remplacement quand les indices ordinaires étaient vérifiables.** Les passages de 50 et 56 m², l'entrée de 66 m², le coin repas pliant, la chambre avec radiateur, le pavillon familial et l'escalier parisien à garde-corps plein conservaient prises, interrupteurs, portes standard, sols courants ou mobilier accessible. Les photographies sont versées dans `raw/decors-reels/projection/` avec le préfixe `epingle-55--` ; la source du duplex lyonnais rejeté y reste pour traçabilité.
- **Houzz reste plus préparé que PAP.** La source fonctionne ici parce que chaque photographie a passé le test du salaire médian et que les volumes trop grands ou trop architecturaux ont été écartés. Il faut relever surface, menuiseries, sol, chauffage et mobilier avant de retenir l'image ; le seul adjectif « rénové » ne suffit pas.
- **La recherche visuelle contient des rendus 3D parmi les photographies.** Le candidat `2b21b4c508878c8b_14-4358` paraissait plausible dans la grille, mais sa lumière et ses surfaces ont révélé un CGI. Il a été rejeté avant génération.
- **Une applique double asymétrique exige deux contrôles indépendants.** Il faut vérifier à la fois l'orientation verticale de la platine et la vraie symétrie gauche/droite des branches. Quatre premières scènes avaient deux produits au bon nombre mais répétaient le même côté ; une retouche ciblée de l'applique droite a corrigé la paire.
- **Deux orientations peuvent cohabiter si elles sont cohérentes par scène.** La couverture et cinq décors gardent la platine en bas ; deux décors montrent la platine en haut. Jamais une orientation différente entre les deux exemplaires d'une même photographie.

**À retenir :** pour une paire d'appliques asymétriques, écrire explicitement `gauche : court à gauche, long à droite` puis `droite : long à gauche, court à droite`, en plus de l'orientation verticale. Compter deux produits ne suffit pas à prouver l'effet miroir.

### Retour de passe — Épingle 55, sections rendu et installation (2026-09-14)

- **Trois annonces PAP neuves ont fourni trois usages immédiatement lisibles :** chambre de colocation à Conflans-Sainte-Honorine, entrée compacte à Asnières-sur-Seine et séjour de F2 à Provins. Les portes, interphone, convecteurs, carrelage, stratifié et mobilier courant ont donné l'échelle sans transformer les lieux en showroom.
- **Une photographie de chantier artisan a mieux répondu à la contrainte escalier que les annonces.** Le reportage Concept2C en Vendée montre marches pleines, contremarches blanches, rampe bois simple, mur plein, porte et interrupteurs. La source est versée avec les trois photos PAP dans `raw/decors-reels/projection/`, sous le préfixe `epingle-55--`.
- **Le texte d'une annonce ne garantit toujours pas sa galerie.** La maison PAP de Gagny annonçait un escalier à marches pleines, mais aucune des douze photographies ne le montrait. La qualification doit porter sur la photo finale, pas sur la description du bien.
- **Le miroir impose une symétrie plus visible que le lit ou la télévision.** Le rectangle central devient un axe dur : platines à même hauteur, même écart au cadre et branches réellement inversées. La paire réussie garde `gauche : court extérieur, long intérieur` et `droite : long intérieur, court extérieur`.
- **La séquence d'installation doit distinguer trois états sans main :** disjoncteur unique abaissé sur `0`, raccordement hors tension avec deux connecteurs entièrement isolés et aucun cuivre apparent, puis produit fermé avec deux G9 masquées derrière les tubes dépolis allumés.
- **Le verrou de finition doit être répété même avec plusieurs références.** La vue fournisseur mixte noir/doré n'est utile que pour la géométrie ; `doré uniquement` et `aucune pièce noire` restent écrits dans chaque prompt.

**À retenir :** pour une applique double asymétrique, verrouiller séparément géométrie, orientation miroir, état électrique et finition. Pour l'escalier, une photographie de rénovation ordinaire peut être plus sûre qu'une annonce lorsque la galerie ne montre pas réellement la volée.

### Retour de passe — Galet, quatre décors projection v2 (2026-09-14)

- **PAP reste le gisement le plus productif pour une série de projection.** Quatre annonces et quatre logements distincts ont fourni un coin repas meublé à La Rochelle, une pièce de vie à galerie de cadres au Perreux-sur-Marne, une pièce repas familiale à Montreuil et un mur TV de T2 à Chennevières-sur-Marne. Les bases retenues sont versées sous le préfixe `galet--`.
- **La géométrie du mur compte avant la pertinence de la pièce.** Une salle d'eau nantaise avec miroir rectangulaire semblait idéale pour une paire, mais son mur fuyait en perspective. Deux générations ont placé les appliques sur le plan latéral et ont été rejetées. Un grand mur frontal avec une galerie de cadres a donné une symétrie nette au premier passage.
- **Un axe fixe peut être une fenêtre, un miroir, un téléviseur ou une composition de cadres.** Il faut qu'il appartienne réellement au plan mural et qu'il permette deux marges égales ; le nom de la pièce ne suffit pas.
- **Une ligne de trois demande une largeur réellement disponible.** Le haut d'un miroir rectangulaire et le parement au-dessus d'un téléviseur ont fourni des lignes régulières sans inventer une architecture neuve.
- **Les galeries trop vides restent décevantes même quand le bâti est ordinaire.** La maison de lotissement de Combs-la-Ville montrait radiateurs, fenêtres PVC et parquet courant, mais aurait exigé de reconstruire l'ameublement. Plusieurs vues du Perreux étaient également trop vides ; seule la pièce au canapé et aux six cadres a été conservée.
- **QC produit concluant sur quatre sorties.** Les quatre fichiers sont carrés 1254 × 1254, uniques par hash, sans personnage, texte ni filigrane ; les comptes 3/2/2/3, les finitions uniques et les faces concentriques ont été contrôlés en taille originale.

**À retenir :** pour une série d'appliques rondes, qualifier d'abord le plan mural — largeur, frontalité et axe fixe — puis seulement l'usage de la pièce. Une bonne photo de salle d'eau peut être une mauvaise base produit si la perspective force une vue latérale.

### Retour de passe — Atelier 27, quatre remplacements multi-abat-jour v4 (2026-09-14)

- **La continuité d'une série existante peut imposer le régime vitrine.** Les quatre scènes ne refont pas le carrousel : elles remplacent uniquement les images à un seul abat-jour. La scène Bauhaus déjà validée a donc servi de verrou de lumière, de colorimétrie et de traitement, tandis que chaque photographie réelle conservait son architecture propre.
- **Un support long rend le multi-exemplaire crédible.** Une table rectangulaire sous plafond bois a reçu trois suspensions gris–bordeaux–kaki ; une galerie milanaise en laque orange deux bordeaux dans l'axe ; une cage d'escalier géorgienne trois blanc–gris–noir à hauteurs échelonnées ; un atelier d'artiste sous verrière deux kaki au-dessus d'un long plan. Les comptes `3/2/3/2` étaient lisibles au premier regard.
- **L'anti-doublon s'applique au motif, pas seulement à l'adresse.** Trois premières pistes parisiennes — salle à manger en sapelli, entrée aubergine et atelier de céramique — ont été rejetées avant génération parce que le motif parisien était déjà surreprésenté, même si les photographies n'avaient jamais été publiées.
- **AD fonctionne bien pour le régime vitrine lorsqu'une géométrie d'usage est déjà présente.** La longue table du New Forest, la galerie Casa Muñoz et la cage d'escalier à fenêtre cintrée ont demandé de remplacer un luminaire, pas de reconstruire la pièce. ArchDaily a fourni une verrière d'atelier avec axe frontal et plan de travail exploitable.
- **La perspective ne doit pas être confondue avec une variation produit.** Dans la galerie en enfilade, le second abat-jour paraît plus petit parce qu'il est plus loin ; son diamètre réel et sa hauteur de pose restent identiques. Le QC doit distinguer cohérence physique et taille projetée dans l'image.
- **La lumière doit rester traçable après compositing.** Les quatre finales montrent respectivement une baie panoramique, des appliques en verre, une fenêtre cintrée à vitrail et une verrière zénithale ; les ampoules E27 chaudes complètent ces sources sans créer d'éclairage ambiant sans origine.
- **Les quatre sorties ont passé le contrôle en taille originale.** Carrés 1254 × 1254, hashes uniques, géométrie Atelier 27 cohérente, aucun personnage, texte ni filigrane, et aucun îlot, comptoir, chambre ou table ronde. Les bases finales sont versées dans `raw/decors-reels/vitrine/` sous le préfixe `atelier-27--` ; la recherche et les prompts exacts vivent dans `Niches/luminaires/assets/carrousels/atelier-27-remplacements-v4/`.

**À retenir :** pour multiplier une suspension compacte sans faire showroom, partir d'un axe architectural ou mobilier déjà long — table, enfilade, vide d'escalier, plan de travail — puis écrire séparément le nombre, l'ordre des coloris, la hauteur et l'effet de perspective.

### Retour de passe — Atelier 27, cinq logements projection, kit réel et cotes v5 (2026-09-15)

- **Changer de régime change les sources.** Une annonce PAP meublée à Montpellier a fourni table dressée, balcon standard, interrupteur et mobilier courant. Quatre vues Houzz France ont passé le test projection grâce à leur petite cuisine, bureau familial ou table ordinaire, et non parce qu'elles étaient seulement « rénovées » : maison près de Lyon, 45 m² rue Meslay, pièce familiale de 22 m² à Paris et petite cuisine nantaise. Les cinq photos distinctes vivent dans `raw/decors-reels/projection/atelier-27-v5--*.jpg` ; URLs, tests au salaire médian et rejets sont documentés dans `Niches/luminaires/assets/carrousels/atelier-27-decors-v5/RECHERCHE-DECORS.md`.
- **Le mobilier long justifie la paire, mais la caméra doit s'en approcher.** Le premier bureau familial conservait deux postes et une fenêtre crédibles, pourtant les abat-jour occupaient trop peu de pixels. Une retouche de cadrage a agrandi le produit sans perdre le bureau, les livres, les prises et le radiateur. Pour la cloche actuelle Ø26 cm, garder l'exemplaire proche autour de 20 à 35 % de hauteur d'image et seulement des fragments de pièce.
- **La précision de Raji remplace l'alignement vertical du brief.** Les paires côte à côte et la ligne de trois sont suspendues à hauteurs volontairement différentes pour créer un rythme, tout en gardant les mêmes diamètres, géométries et entraxes sur le plan. Le premier Montpellier à même hauteur a été corrigé ; le bureau a aussi subi une retouche de taille dans le cadre.
- **Un seul coloris inventé annule une bonne scène.** Les v4 bordeaux retirés ont rappelé que « bordeaux dérivé du rose » n'est pas une variante fournisseur. Les cinq lifestyle v5 emploient des coloris de l'ancien catalogue Temu et restent inchangés parce que Raji les a validés ; le vrai listing AliExpress aspiré nomme Black, Blue, Green, Pink, White, Yellow et Grey, mais pas Kaki. Le mapping du Kaki de la scène 02 et le cordon noir visible dans les scènes restent à arbitrer avant qu'elles soient présentées comme vue exacte du kit expédié.
- **Le fournisseur réel change le contenu et les cotes.** AliExpress `1005005467227694` remplace Temu `601100366703821` : cloche industrielle Ø26 ×20 cm selon `variantes/02` à `08`, non la forme `Style B` 24 ×29 ni l'ancienne cloche Ø27 ×12,5. Le kit du variant commandé porte fil brun textile tressé de 100 cm, douille laiton E27 à bouton rotatif, rosace noire en fer et ampoule E27 incluse. `description/07` à `11` donne la matière et le détail des pièces. Deux vérifications restent avant publication : `galerie/04` du même fournisseur écrit Ø26,5 cm, en conflit avec les variantes à Ø26 cm retenues par Raji ; le listing général contient aussi un variant « No Bulb » et un champ « ampoules incluses : Non », donc le variant réellement expédié doit être confirmé.
- **La planche colis montre cinq composants sans emprunter l'ancienne fiche.** L'image 06 sur blanc ordonne rosace, abat-jour Blanc, ampoule éteinte à vis E27, cordon brun torsadé et douille laiton avec bouton ; six libellés exacts les nomment, titre compris. L'ancienne image `06-contenu-colis-e27.png`, qui disait « Non inclus », a été supprimée du dossier. L'image 07 montre l'ensemble installé, une cloche Vert sauge et exactement trois flèches à double pointe `100 cm`, `Ø 26 cm`, `20 cm`, sans cote de rosace. Les cinq décors, validés, ne sont pas régénérés.
- **Le QC d'image n'est pas une licence photographique ni une validation de variante.** Sept PNG 1254 × 1254 et sept hashes uniques ont passé la revue pleine taille (comptes lifestyle 2/3/2/2/2, pas de personnes/texte/filigranes, cinq composants et filetage E27 lisibles, cotes exactes sur 07). Les photos PAP/Houzz étant des bases publiques sans permission commerciale démontrée, la série reste brouillon non branché : il faut obtenir les droits ou refaire les scènes sur des bases autorisées, puis confirmer le coloris Kaki et le variant d'ampoule avant publication.

**À retenir :** pour Atelier 27 en projection, partir d'un plan domestique assez long et déjà habité, suspendre les voisins à niveaux décalés et rapprocher la caméra. Quand le fournisseur change, les anciennes scènes approuvées ne deviennent pas automatiquement une preuve des pièces, coloris et cotes du nouveau kit : refaire les planches factuelles depuis la vraie fiche et signaler les mappings restant à vérifier.

## Les indices de vraie vie, relevés sur les passes réussies

Ce que la photo de base doit montrer pour que le rendu ne sente pas le studio :

- **plinthes, interrupteurs, prises de courant, radiateur** — leur absence est le premier signe d'une image de magazine ;
- fenêtre standard **avec son encadrement**, voilage ou rideau courant, PVC accepté ;
- parquet stratifié, carrelage ordinaire, moquette courte — jamais de marbre au sol en régime projection ;
- mobilier de grande surface d'ameublement, **sans marque visible**, chaises parfois dépareillées ;
- **un objet du quotidien laissé en place** : télécommande de travers, torchon froissé, corbeille de fruits décentrée, chargeur, livre corné. Un seul suffit, et il doit avoir l'air oublié, pas posé ;
- pièce **meublée et habitée**, de taille normale — jamais un volume vide avec un fauteuil au centre.

## Habiller la pièce — le piège des annonces immobilières

Les annonces meublées sont le meilleur gisement du régime projection, et elles portent un défaut constant : **les logements y sont vides ou en état des lieux**. Matelas nu, table sans rien, étagères vides. Constaté le 2026-09-14 sur la chambre double de Liseuse 30, refusée par Raji : « un lit sans drap, ça fait sale ».

On garde le lieu — plinthes, prises, proportions, lumière — et on **habille** à la génération : chambre avec drap-housse tendu, couette retombant des deux côtés, 2 à 4 oreillers et plaid au pied ; salon avec coussins, plaid, tapis et un objet posé ; entrée avec tapis, patère portant un manteau et panier. Détail par pièce dans la recette du cerveau TECHNIQUE, section « Vraie vie ne veut pas dire logement vide ».

Dosage : **un** objet oublié fait vrai, cinq font négligé.

## Ce qui a été rejeté, et pourquoi

| Rejeté | Motif |
|---|---|
| Maison en acier corten, villa avec piscine, Mirror House (Linéa, 07/09) | Photos réelles, mais personne ne s'y projette. L'admiration n'achète pas. |
| Bar d'hôtel, table de restaurant dressée (Fuseau, 13/09) | Lieu public : le client n'y installe pas sa lampe. |
| Décors de Silex 30 recyclés sur Cercle (13/09) | Deux fiches montraient le même appartement. Le store se lit comme un montage. |
| Couloir d'immeuble ordinaire en bannière (13/09) | Bon en fiche produit, trop bas pour la vitrine d'accueil. |
| Chambre au matelas nu, sans draps ni oreillers (Liseuse 30, 14/09) | Lit non fait : la pièce se lit comme un logement à louer, le produit paraît abandonné. |
| Quatre bases Silex/Liseuse proposées pour la section Anneau (14/09) | Une base publiée est brûlée dans toute la niche, même pour un autre produit ou une autre surface. Remplacées avant génération. |
| Rendu Houzz `2b21b4c508878c8b_14-4358` (Épingle 55, 14/09) | CGI détecté : surfaces et lumière synthétiques, donc impropre comme photographie réelle de départ. |
| Appartement Houzz de 135 m² et cage d'escalier sculpturale (Épingle 55, 14/09) | Trop haut de gamme ou trop architectural pour le régime projection et le test du salaire médian. |
| Entrée sous combles Houzz vide (Épingle 55, 14/09) | Il aurait fallu reconstruire le plan au lieu d'habiller un lieu existant. |
| Slide 03, escalier gris du duplex lyonnais (Épingle 55, 14/09) | Rejet après génération : escalier suspendu à limon central, marches ouvertes, câbles et volume en double hauteur ; les appliques paraissaient inaccessibles. La source était trop architecturale malgré sa première qualification. Rendu archivé puis remplacé par un escalier parisien à marches pleines et garde-corps plein. |
| Maison PAP de Gagny, 190 m² (Épingle 55 sections, 14/09) | L'annonce mentionne un escalier à marches pleines, mais aucune des douze photos ne le montre : source textuellement pertinente, visuellement inutilisable. |
| Chambre sous combles PAP de Savigny-sur-Orge (Épingle 55 sections, 14/09) | Pièce réelle mais trop vide ; placer un lit double fait et deux appliques aurait reconstruit le plan au lieu d'adapter le logement. |
| Petite maison de Nanterre avec escalier hélicoïdal métallique (Épingle 55 sections, 14/09) | Escalier industriel et tournant, incompatible avec la montée droite ordinaire à marches pleines demandée. |
| Salle d'eau blanche PAP à Nantes (Galet v2, 14/09) | Pièce réelle et miroir rectangulaire, mais mur trop fuyant : deux générations ont produit une paire latérale non frontale. Source conservée pour tracer le rejet. |
| Montée d'escalier PAP à Montreuil (Galet v2, 14/09) | Escalier ordinaire, mais les seuls murs de pose exploitables étaient latéraux ; symétrie et faces frontales incompatibles avec le plan. |
| Maison de lotissement PAP à Combs-la-Ville (Galet v2, 14/09) | Indices sociaux justes mais pièces presque vides et textes incrustés ; trop de reconstruction nécessaire pour obtenir un décor habillé. |
| Coin repas vide PAP au Perreux-sur-Marne (Galet v2, 14/09) | Mur frontal utile, mais pièce trop nue ; remplacée par la vue du même logement déjà meublée autour du canapé et de six cadres. |

## Contraintes qui s'appliquent aux deux régimes

- Aucune personne, **aucune main**, aucun visage d'homme visible, aucune femme — gate HALAL.
- Aucun texte, logo, filigrane dans l'image. Les filigranes d'annonce (PAP) et les textes gravés des photos fournisseur se retirent au compositing.
- Le produit reste verrouillé sur les photos fournisseur : géométrie, finition, échelle.
- La lumière doit avoir **une source visible et cohérente**. Une pièce éclairée sans source signe un décor inventé par le moteur : on régénère en réattachant la photo.

## Trace obligatoire

Chaque passe écrit son `RECHERCHE-DECORS.md` dans le dossier du produit, avec **pour chaque décor** : l'URL de l'article, l'URL de la photo réelle, les indices de vraie vie relevés, l'objet quotidien conservé, l'adaptation demandée au moteur, et — en régime projection — la réponse à *« une famille française au salaire médian vit-elle ici ? »*.

Sans ces URLs, le décor ne compte pas.

## Passes déjà menées

| Produit | Décors | Régime |
|---|---:|---|
| anneau-v1 · atelier-27-v3 · bille-v1 · cercle-v1 · colonne-183-v1 · coupole-v1 · liseuse-30-v1 · palet-v1 · silex-30-v1 | 6 à 8 chacun | Projection, première manière (avant la règle du 13/09) |
| champignon-rouge-v1 | 8 | Projection revendiquée, rendu encore trop haut de gamme — à refaire |
| cone-noir-v1 | 8 | **Projection réussie** — annonces PAP, le repère de la série |
| silex-30-rendu-et-installation-v1 | 4 + 3 | **Projection réussie** — 4 logements PAP ordinaires + 3 gestes d'installation, deux nouvelles bases versées dans `raw/decors-reels/projection/` |
| liseuse-30-rendu-et-installation-v1 | 4 + 3 | **Projection réussie** — 4 scènes issues de 3 annonces PAP neuves + 3 gestes d'installation ; 4 bases versées dans `raw/decors-reels/projection/`, sans reprendre les 8 décors du carrousel Liseuse |
| anneau-rendu-et-installation-v1 | 4 + 3 | **Projection réussie** — 4 logements PAP neufs à Grenoble, Dijon, Rennes et Lille, habillés sans paraître négligés, puis 3 gestes d'installation |
| palet-rendu-et-installation-v1 | 4 + 3 | **Projection** — 4 logements PAP neufs et distincts à La Garenne-Colombes, Antibes, Hennebont et Nanterre ; suspension toujours placée au-dessus d'un plan, pièces habillées |
| coupole-rendu-et-installation-v1 | 4 + 3 | **Projection réussie** — 4 logements PAP neufs et distincts ; première installation de lampe à poser : déballage, prise française, allumage ; pièces habillées |
| colonne-183-rendu-et-installation-v1 | 4 + 3 | **Projection réussie** — 4 logements PAP neufs et distincts ; lampadaire sur prise, tête orientée vers le bas et faisceau visible sur l’usage ; pièces habillées |
| bille-rendu-et-installation-v1 | 4 + 3 | **Projection réussie** — 4 logements PAP neufs et distincts ; veilleuse rechargeable déballée, rechargée en USB puis allumée sans câble ; cadrages rapprochés, pièces habillées, aucune main |
| epingle-55-v1 | 7 | **Projection réussie** — 7 rénovations Houzz France distinctes, surfaces de 50 à 66 m² ou pavillon familial ; paire miroir dans chaque décor, avec deux orientations verticales documentées |
| epingle-55-rendu-et-installation-v1 | 4 + 3 | **Projection réussie** — 3 logements PAP neufs à Conflans-Sainte-Honorine, Asnières-sur-Seine et Provins + 1 escalier de rénovation ordinaire en Vendée ; paire miroir dorée dans chaque décor et 3 états d'installation sans main |
| applique-modulaire-decors-v2 | 4 | **Projection réussie** — 4 logements PAP distincts à La Rochelle, Le Perreux-sur-Marne, Montreuil et Chennevières-sur-Marne ; applique Galet verrouillée en séries 3/2/2/3, une finition par scène |
| atelier-27-remplacements-v4 | 4 | **Vitrine, continuité haut de gamme réussie** — 4 bases réelles neuves, comptes 3/2/3/2, mélange de coloris autorisé et sources lumineuses visibles ; aucun décor interdit |
| atelier-27-decors-v5 | 5 + 2 | **Projection, QC d'image réussi — brouillon sous réserve de droits/variants** — cinq logements PAP/Houzz validés et inchangés, nouvelle planche cinq composants + planche 100/26/20 fondées sur AliExpress ; pas de Shopify |
| atelier-27-decors-v7 | 5 | **Projection, en ligne sur la fiche depuis le 2026-09-27** (positions 2 à 6) — cinq logements Houzz neufs et distincts, comptes 3/2/2/3/2, six coloris couverts et cordon textile torsadé brun tenu sur chaque exemplaire ; retouches : un dessin de personnage et deux bouteilles façon vin remplacés en 01 ; bases sans droit commercial démontré |
| atelier-27-rendu-v1 | 4 | **Projection, en ligne dans « Le rendu, chez vous » depuis le 2026-09-27** — quatre autres logements Houzz, chambre symétrique puis comptes 2/2/3/2, produit rapproché, aucun extérieur et cordon textile torsadé brun tenu ; retouche : un buste blanc remplacé par un vase en 03 ; bases sans droit commercial démontré |
| linea-v1 | 7 | Extérieur, décors de villa — à refaire |
| accueil-bannieres-v1 | 2 + 3 | Vitrine (bannières) + projection (sections) |
| nebuleuse-32-decors-v2 | 6 | **Vitrine, QC technique réussi ; QC extérieur sous réserve 02** — six intérieurs éditoriaux réels et distincts comme bases, six familles d'ambiance ; quatre rendus repris pour supprimer toute vue dehors, 01 et 02 conservés sur instruction de Raji ; interprétations générées et non photographies documentaires des lieux |
| colonne-183-v2 | 4 + 2 + 1 macro | **QC visuel et technique réussi, sans Shopify** — quatre salons/coins fauteuil réels neufs, deux têtes vers le haut et deux vers le bas ; vues 01–02 reprises au plus près selon la position fournisseur inclinée ; planches 180°/350° et 2700–6500 K, macro de la tête retournée ; droits des photos éditoriales à vérifier avant exploitation commerciale |
| colonne-183-rendu-v2 | 4 | **Projection, brouillon local** — quatre logements Houzz distincts, rendu rapproché 70–90 % de hauteur, orientations haut/bas/bas/haut, aucune vue dehors ; droits de bases réelles non vérifiés, sans Shopify |
| colonne-183-rendu-v3 | 4 | **Projection soignée, en ligne sur la fiche depuis le 2026-09-27** (sélection de Raji : 01, 03, 04 ; 02 retouchée) — bases Houzz sans droit commercial démontré — quatre logements Houzz neufs à Lyon, Bordeaux, Toulouse et Nantes ; verrou produit fondé sur les images validées du carrousel plutôt que sur une description ; haut/bas/haut/bas ; aucun extérieur ; une reprise du bureau pour l’échelle et le luminaire concurrent |
| macaron-v1 | 10 + 6 packshots + 1 macro + 2 planches | **Projection, QC visuel et technique réussi — brouillon sous réserve de droits** — dix projets Houzz distincts, cinq scènes mono-coloris et cinq mélanges harmonisés parmi six variantes autorisées ; aucun extérieur, 19 carrés uniques, sans Shopify |
| macaron-rendu-et-installation-v1 | 4 + 3 | **Projection, QC visuel et technique réussi — brouillon local sous réserve de droits** — quatre projets Houzz neufs, comptes 3/2/2/3, anneau LED allumé et séquence plafond corrigée : connexions visibles avant fermeture puis rosace intacte fermée ; sans Shopify |

### Retour de passe — Nébuleuse 32, vitrine (15/09/2026)

- La photo de [Milan Moscova, AD](https://www.admagazine.fr/article/etro-renovation-appartement-milan) a donné une signature domestique nette (velours forêt, boiserie nervurée, stores étroits, marbre géométrique). La première génération, qui recevait aussi la couverture v1, est revenue au salon parisien beige : une image de produit déjà mise en scène peut contaminer la nouvelle base. Repartir de la photo du lieu et des vues fournisseur du luminaire.
- La [maison majorquine de François Champsaur, AD](https://www.admagazine.fr/article/maison-majorquine-architecture-organique-francois-champsaur) offrait de la chaux, du bois et du lin, mais sa blancheur éditoriale ne suffisait pas à la famille « argile » ; le rendu ajoute une chaleur sableuse. C'est une adaptation du décor, pas une preuve que la pièce photographiée possède ces couleurs.
- La [Villa Beau-Site, Frédéric](https://fredericmagazine.com/2024/01/julien-devergnies-villa-beau-site/) contient des objets et des proportions d'une vraie maison belge. Sa lanterne d'origine devait être supprimée pour garder une seule suspension ; le vitrail végétal du rendu est une interprétation du langage Art nouveau, non un relevé du vitrage source.
- La [maison LGM près de São Paulo, AD](https://www.admagazine.fr/article/bresil-retraite-moderne-campagne-tropicale) et le [chalet de Mammoth Lakes, AD](https://www.admagazine.fr/advisitesprivees/article/californie-chalet-contemporain-brut-chaleureux) ont fourni deux structures opposées — béton/bois/végétation et bois/pierre/baies froides. Les premiers rendus donnaient une suspension trop grande : la réduire par édition locale et revoir l'image à taille réelle. La neige générée pour la scène alpine était une extrapolation demandée, pas un fait établi par la photo de base ; elle a ensuite été retirée comme toute vue dehors. Une lampe de chevet générée a également été supprimée.
- La [salle à manger suédoise familiale, Canadian Living](https://www.canadianliving.com/home-and-garden/decor-and-renovation/article/a-traditional-dining-room-with-sweet-swedish-style) est une base moins définie, mais ses boiseries grises, chaises et objets de table suffisent pour diriger une scène gustavienne distincte. Son lustre source ne doit pas devenir un deuxième appareil dans l'image finale.
- En vitrine aussi, l'invariant « un seul luminaire visible » et l'échelle fournisseur se contrôlent **après** génération, pas seulement dans le prompt. Les six sources, URL de photo, adaptations, exclusions et corrections sont tracées dans `Niches/luminaires/assets/carrousels/nebuleuse-32-decors-v2/RECHERCHE-DECORS.md` et `PROMPTS.md` ; les fichiers source sont dans `raw/decors-reels/vitrine/`.
- Application de la nouvelle règle « jamais d'extérieur » : 03 porte vitrée → panneau Art nouveau opaque ; 04 façade jardin → murs intérieurs et plantes en pots ; 05 baie montagne → lambris et pierre ; 06 fenêtre de fond → rideau entièrement tiré. Les scènes gardent leurs palettes et une lumière du jour hors champ. 01 et 02 n'ont pas été retouchées sur instruction de Raji, mais le voilage de 02 laisse encore percevoir des silhouettes végétales : garder la ligne de QC strict ouverte tant que ce détail n'est pas arbitré. Une photographie de lieu réel avec vue ne justifie jamais de reproduire cette vue dans le rendu.

### Retour de passe — Colonne 183, tête basculée et blancs (2026-09-15)

- La [vue du loft romain vert menthe dans AD](https://www.admagazine.fr/article/rome-petit-loft-fonctionnel-minimaliste-totalement-ecologique) a fourni une étagère, un canapé et un plafond lisible. Une autre photo romaine, « Birch House », montrait surtout la cuisine rouge et un passage, puis une chambre ; elle a été écartée pour ce lampadaire faute d'assise exploitable.
- Le [séjour parisien Eden sur Houzz](https://www.houzz.fr/magazine/avant-apres-l-eden-parisien-d-un-quadragenaire-chanceux-stsetivw-vs~166961475) a fourni le bleu roi, la niche olive et les corniches. Le lampadaire blanc et le tableau ressemblant à une foule vue d'en haut ont dû disparaître ; la retouche finale a remplacé ce dernier par une peinture abstraite. Le [duplex parisien de Martin Massé](https://www.admagazine.fr/article/paris-appartement-artiste-verriere-duplex-intime-lumineux) a donné un fauteuil en bois et un grand rideau, plus propices à la position liseuse que sa vue de bibliothèque ou sa verrière ouverte sur les arbres.
- Le [salon montréalais de Luke Havekes](https://www.admagazine.fr/article/montreal-appartement-familial-ludique) a fourni une famille chromatique neuve, ocre/cuir/olive. Ses deux fenêtres panoramiques ont été occultées dans le rendu ; le tableau représentant une enfant et l'ancien lampadaire ont été retirés. La photo rapprochée du canapé avait perdu le plafond et l'échelle, donc la vue large était nécessaire.
- **Un halo au plafond ne prouve pas à lui seul la bascule.** Les premières générations 01 et 02 avaient créé un uplight apparent tout en laissant la surface blanche sous la tête, comme un downlight. Deux éditions ciblées ont retourné le disque sur sa charnière, dessus lumineux et dessous sombre, sans changer le bras ni l'architecture. Ces éditions ont ensuite été remplacées après le retour de Raji : elles montraient une tête presque horizontale et une lampe trop éloignée. Le QC de l'uplight contrôle simultanément la face visible, la silhouette fournisseur, le point d'émission et le halo.
- Les deux scènes liseuse ont gardé la face descendante et un faisceau lisible sur les livres, les fauteuils et le sol. La planche 05 présente trois positions sur un bras et le couple 180°/350° ; la 06 présente quatre halos ordonnés et la télécommande posée seule. Sept carrés 1254 px et sept hashes uniques ont passé le QC ; quatre sources ne figuraient pas dans l'inventaire brûlé. Sources, corrections et prompts sont documentés dans `Niches/luminaires/assets/carrousels/colonne-183-v2/`.

### Retour de correction — Colonne 183, ressemblance et macro (2026-09-15)

- La vue de gauche de `Niches/luminaires/refs/ae-1005009580354246/galerie/03.jpg` montre l'état retourné du **produit lui-même** : large face blanche ovale mince, fortement inclinée en diagonale, au bout d'un segment horizontal très court ; bras noir montant en S depuis le mât, qui porte une petite boule au sommet. `description/07.jpg` complète le contrôle du profil et de la charnière. Une consigne abstraite « face vers le plafond » avait produit une soucoupe horizontale différente. La prochaine génération doit référencer une **photo fournisseur du mode précis** avant de décrire l'effet lumineux.
- 01 et 02 ont été régénérées en gardant leurs photos de lieux réels, avec le lampadaire entier beaucoup plus proche dans le cadre. On reconnaît désormais le même mât, la boule, le bras et le disque incliné ; la lumière frappe le haut du mur et rebondit sur plafond/corniche. Une édition de 02 a retiré deux objets blancs de la niche, mais Raji a ensuite sélectionné explicitement la version d'avant édition, où ils restent décoratifs et non lumineux.
- Une septième image macro isole la tête retournée, la bordure noire, la charnière et le bras. Elle aide à lire la géométrie, mais reste une interprétation générée : si un détail d'assemblage non visible sur la fiche fournisseur devait servir de preuve technique, une photographie du produit réel serait nécessaire.

**À retenir :** pour une tête orientable, vérifier l'optique elle-même, pas seulement l'effet lumineux généré. Une photo de pièce avec plafond ou fauteuil exploitable compte davantage qu'un beau cadrage de cuisine ou un gros plan de canapé. Les sources AD/Houzz restent des références publiques sans droit commercial vérifié ; la série n'a pas été branchée à Shopify.

### Retour de passe — Colonne 183, sections « Le rendu chez vous » v2 (2026-09-15)

- **Pourquoi la géométrie a dérivé en v1 (inférence à partir du QC et des prompts v1) :** les quatre plans de pièces entières donnaient plus de poids au logement et à la fenêtre qu'aux quelques pixels du lampadaire, qui occupait environ un dixième de hauteur. Une description verbale du produit et des photos fournisseur différentes n'avaient pas imposé un même contour entre images ; le moteur a donc varié la longueur du col, la taille de la tête et parfois masqué la base. Il ne s'agit pas d'une caractéristique du vrai produit. Le remède ici est de joindre **à chaque demande** les deux vues frontales fournisseur et le schéma coté, puis de joindre le premier rendu comme verrou supplémentaire aux trois autres, sans en reprendre son décor.
- **La photo du lieu peut porter le défaut à supprimer.** Le salon du [50 m² Houzz](https://www.houzz.fr/magazine/avant-apres-un-50-m%C2%B2-optimise-facon-60-m%C2%B2-le-chic-en-plus-stsetivw-vs~114770415) montre canapé et parquet utilisables, mais aussi une fenêtre ouverte sur cour et plusieurs suspensions : le rendu ne retient que l'angle du canapé, ferme le rideau et supprime les luminaires concurrents. Le [coin fauteuil de Laura](https://www.houzz.fr/magazine/un-apres-midi-chez-la-creatrice-du-blog-laura-ou-pas-stsetivw-vs~69036729) contient un autre lampadaire/une télévision, retirés au profit d'un seul produit. **Photo réelle ne veut pas dire résultat déjà conforme.**
- **Les deux autres bases ont bien servi le cadrage fragmentaire.** Le [bureau escamotable Houzz](https://www.houzz.fr/magazine/9-manieres-d-amenager-un-bureau-malin-dans-un-appartement-xxs-stsetivw-vs~113840161) donne placards, chaise, prise et canapé de pièce de vie sans inventer un loft ; la [chambre de 45 m²](https://www.houzz.fr/magazine/avant-apres-relooking-d-un-deux-pieces-parisien-de-45-m%C2%B2-stsetivw-vs~63622106) donne placards lisses, porte et lit habillé. Les couvertures, tableau et suspension reconnaissables ne sont pas recopiés. Quatre photos neuves ont été versées à `raw/decors-reels/projection/` avec préfixe `colonne-183-v2--`.
- **Une tête orientée vers le bas ne suffit pas si la lumière s'arrête au mur.** Le premier rendu bureau dessinait un halo haut sur la cloison, non une lumière de travail. Une édition locale a incliné davantage le disque et éclairé le carnet/le plateau tout en préservant mât, col et base. Garder la question « où tombe le faisceau ? » dans le QC de chaque image, en plus du compte et de la silhouette.
- **Le mode uplight demande deux preuves simultanées.** Les premiers 01 et 04 éclairaient surtout le mur sans rendre assez lisible le plafond. Deux éditions ciblées, appuyées sur `galerie/03.jpg` où la tête fournisseur est très inclinée, ont gardé les mêmes pièces et le lampadaire entier, mais rendu la face lumineuse en diagonale et une bande de plafond avec son halo. Un mur chaud seul ne valide pas l'orientation vers le haut.
- **Sources rejetées :** PAP Reims a présenté une vérification de sécurité, donc sa chambre annoncée n'a pas été qualifiée visuellement ; le reportage Houzz Nantes 60 m² montrait d'abord plans et escaliers, non un bureau de pièce de vie exploitable. Le salon photographié en plan entier avec extérieur était inutilisable sans cadrage rapproché et occultation.
- **Limite juridique inchangée :** ces photos Houzz servent de références publiques mais aucun droit commercial n'est démontré. La série reste un brouillon local, non installé. L'image générée est une interprétation photoréaliste, pas une photo des appartements cités.

**À retenir :** pour un produit élancé, verrouiller le contour du fournisseur et sa grande taille **avant** d'habiller la pièce ; une fenêtre ou une ancienne lampe de la base réelle doit être neutralisée ; une orientation se juge aussi à la surface effectivement éclairée.

### Retour de passe — Colonne 183, « Le rendu chez vous » v3 (2026-09-27)

- **Le changement testé était le verrou sur les images validées du carrousel, pas une nouvelle description verbale.** Chaque demande a reçu la couverture, la macro de tête et la vue déjà validée correspondant à l’orientation ; après le premier salon réussi, ce rendu a été joint aux trois suivants comme repère de silhouette, sans reprendre son décor.
- **Ce verrou a suffi pour la forme du produit.** Les quatre images conservent le socle disque, le mât droit, la boule supérieure, le petit bras distinct en S, la charnière et la tête disque plate, avec une échelle cohérente. Le contraste haut/bas se lit aussi dans la surface réellement éclairée : plafond à Lyon et Toulouse, livre/fauteuil à Bordeaux, carnet/plateau à Nantes.
- **Le QC reste indispensable après génération.** Le premier bureau nantais réduisait le produit à environ 56 % de hauteur et gardait sur une étagère un objet noir ressemblant à une deuxième lampe. Une édition locale a recadré le même décor à environ 71 % et remplacé uniquement cet objet ; la forme de la Colonne n’avait pas besoin d’être réparée.
- Les quatre bases viennent de logements Houzz neufs et distincts à Lyon, Bordeaux, Toulouse et Nantes. Ouvertures et luminaires concurrents ont été neutralisés ; aucune vue extérieure, personne, télécommande, inscription ou logo ne subsiste. Les photographies de base restent sans droit commercial démontré. Raji a choisi lui-même 01, 03 et 04 dans le chat Codex et fait reprendre 02 (une forme noire lisible comme une figurine humaine, remplacée par un pot en grès) ; la série a été branchée sur la fiche le 2026-09-27.

**À retenir :** pour cette Colonne, la combinaison `couverture + macro + orientation validée + premier rendu approuvé` stabilise mieux le produit qu’une description seule. Elle n’élimine pas le besoin de contrôler ensuite l’échelle et les objets pouvant se lire comme un second luminaire.

### Retour de passe — Atelier 27, décors v7 et rendu v1 (2026-09-27)

- **Neuf photographies Houzz distinctes ont fourni neuf structures de logements quotidiens**, du studio de 20 m² à la cuisine familiale et au bureau sous escalier. Elles ont toutes été vérifiées contre l’inventaire brûlé avant téléchargement. Chaque sortie s’appuie sur une seule base réelle ; aucun autre angle du même logement n’a été recyclé. Les URLs d’article, de photo et le test du salaire médian sont tracés séparément dans les deux `RECHERCHE-DECORS.md`.
- **Le fil textile torsadé brun a tenu sur les neuf images et sur chaque exemplaire.** Le verrou efficace réunissait une planche temporaire des seules variantes de couleur nécessaires, `description/11.jpg` pour le cordon brun et la douille, `description/07.jpg` pour la rosace, puis le premier décor validé comme repère de suspension uniquement. La planche de contact était nécessaire pour rester sous la limite de cinq références tout en montrant plusieurs teintes exactes au moteur. Le premier pilote joignait aussi `atelier-27-decors-v5/08-hauteur-reglable.png` ; les suivants joignaient le pilote à sa place.
- **Dissocier couleur et câblage dans le prompt était indispensable.** Les rendus de coloris existants montraient un cordon noir erroné : ils n’ont servi qu’à la peinture de l’abat-jour. Le texte a répété sur chaque demande « cordon textile torsadé brun, deux brins, jamais noir ni lisse » et demandé une rosace complète lisible. Cela a stabilisé simultanément cordon, rosace noire, douille laiton à molette, couronne ajourée et ampoule à filament.
- **Trois reprises de QC ont été nécessaires.** Le comptoir 04 a perdu un éclairage sous meuble concurrent ; le coin repas rendu 02 a perdu un globe lumineux dans la pièce voisine ; le bureau rendu 04 a été rapproché deux fois pour rendre l’abat-jour sujet de l’image. Les corrections ont été locales et ont conservé logement, compte, couleurs et géométrie produit.
- **Résultat :** cinq images de carrousel et quatre images « Le rendu chez vous », toutes carrées 1254 px et de hashes uniques. Les six coloris vendus apparaissent au moins une fois ; la palette à trois teintes est lisible dans l’image 01 ; les suspensions sont décalées au-dessus des plans et symétriques de part et d’autre du lit. Aucun extérieur, personnage, main, texte, logo ou autre lampe allumée ne subsiste. Les photographies Houzz restent sans droit commercial démontré et la passe n’a pas touché Shopify.

**À retenir :** pour Atelier 27, joindre ensemble `couleur fournisseur + description/11 + description/07 + premier rendu validé` est plus robuste qu’une description verbale seule. Le rendu validé doit être expressément limité à la suspension afin que chaque nouveau logement reste gouverné par sa propre photo réelle.

### Retour de passe — Macaron, carrousel v1 (2026-09-16)

- **Dix projets Houzz différents ont suffi à construire dix scènes distinctes**, à condition de contrôler visuellement la photographie elle-même. Trois premiers candidats ont été écartés ou remplacés : un rendu 3D déguisé en photographie, un coin repas sans table ronde et un angle de cuisine trop proche d'une autre base. Les dix photographies retenues sont versées dans `raw/decors-reels/projection/` avec le préfixe `macaron--`.
- **Une source réelle reste une structure à corriger.** Les fenêtres ont été occultées ou rendues dépolies, l'écran réfléchissant du salon-console a été remplacé par un panneau mat, et les anciens luminaires ont été supprimés. La provenance réelle ne dispense jamais du contrôle « aucun extérieur, aucun reflet, aucune personne » sur le rendu.
- **La palette du lieu peut guider un mélange de variantes.** Après génération des premières scènes ton sur ton, Raji a autorisé explicitement plusieurs coloris dans une même photographie. Cinq images mélangent alors des modèles approuvés : marine partagé entre rose/anthracite, trio chaud bleu-orange/bleu-jaune/moutarde-rose, trio pastel autour d'une table ronde, et duo rose/menthe + moutarde/rose. Le mélange ne doit jamais introduire un septième coloris ni modifier la géométrie propre à chaque taille.
- **Le verrou de forme doit accompagner chaque couleur.** Une simple recoloration aurait transformé les petites versions cylindriques en bols. Les éditions ciblées ont donc rappelé simultanément la teinte et la coque haute : cylindre arrondi pour Moutarde et rose et Rose et marine ; bol pour les quatre autres variantes.
- **Les textes de dimensions demandent une passe dédiée.** La première planche avait ajouté les hauteurs une seconde fois à côté des flèches verticales. Une édition locale a effacé uniquement ces trois répétitions et conservé les quatre chaînes autorisées : `18 cm × 24 cm`, `22 cm × 22 cm`, `29 cm × 28 cm`, `Fil de 150 cm`.
- **Résultat :** 19 PNG de 1254 × 1254 px, 19 hashes uniques, dix logements distincts, aucun extérieur ni personne et aucun texte hors planche. Les sources et prompts sont tracés dans `Niches/luminaires/assets/carrousels/macaron-v1/`. Les photos Houzz n'ont pas de droit commercial démontré : la série reste un brouillon local et n'a pas été branchée à Shopify.
- **Correction fonctionnelle demandée par Raji :** le disque entre les deux coques est un anneau LED, pas un simple intercalaire décoratif. Les dix scènes allumées ont été reprises une par une : anneau continu blanc chaud visible sur chaque exemplaire, sans modifier les coloris, les formes, les comptes ni les pièces. Les neuf visuels où le produit est éteint conservent l'anneau sous forme de disque clair non lumineux. Pour les prochaines passes, l'état de l'anneau doit être lié explicitement à l'état du luminaire dans le verrou produit.

**À retenir :** un mélange de variantes fonctionne lorsqu'il reprend une couleur commune ou une palette déjà présente dans la pièce ; il faut verrouiller la géométrie en même temps que la couleur, puis contrôler séparément les textes techniques.

### Retour de passe — Macaron, sections rendu et installation v1 (2026-09-16)

- **Quatre bases Houzz neuves ont tenu le régime projection par leur cadrage utile :** la pièce de vie familiale de 22 m², le coin repas du 36 m² Jourdain et la salle à manger de 40 m² fournissent surface, portes, radiateur, stratifié et mobilier ordinaire. La cuisine vient d'un appartement de 150 m², mais seul son îlot équipé est retenu ; cette base ne passe le test du salaire médian qu'après recadrage serré.
- **Une même variante doit être verrouillée par forme et par couleur.** Moutarde et rose et Rose et marine gardent leur cylindre supérieur arrondi ; Bleu ciel et jaune et Anthracite et marine gardent un bol supérieur. Le disque intermédiaire est aussi traité comme l'anneau LED fonctionnel : clair et continu, allumé à 2700 K dans les sept rendus où le produit fonctionne.
- **Le cadrage initial a encore sous-dimensionné le produit.** Les quatre premières scènes plaçaient la suspension à environ 12–18 % de hauteur. Les versions finales sont des recadrages ciblés à environ 20–27 %, en conservant le logement, le compte, l'accord chromatique et les occultations. Pour une section mobile, écrire la proportion ne suffit pas : elle doit être contrôlée puis corrigée après génération.
- **Les vitrages sources ont été neutralisés sans abandonner les lieux réels.** La cuisine transforme fenêtres et porte en verre dépoli opaque ; Jourdain ferme un rideau crème sans transparence. Les deux autres cadrages ne présentent aucune ouverture. Aucun extérieur ou reflet extérieur ne subsiste.
- **Le raccordement plafond ne doit jamais être représenté par une fausse ouverture permanente.** Une première image montrait une rosace déjà montée avec une découpe de visualisation ; Raji l'a rejetée parce qu'elle faisait croire que le trou resterait visible. La séquence correcte est désormais : platine vissée + deux connecteurs fermés + rosace intacte abaissée, puis rosace fermée affleurante dans l'image finale. Les deux états se comprennent sans main ni texte.
- **Les sources et la limite juridique sont tracées** dans `Niches/luminaires/assets/sections/macaron-rendu-et-installation-v1/RECHERCHE-DECORS.md`. Les quatre photographies Houzz restent sans droit commercial démontré ; la passe reste locale et n'a pas été reliée à Shopify.

**À retenir :** pour une installation câblée, montrer les connexions dans l'état réellement accessible avant fermeture, puis le résultat fermé — ne jamais percer visuellement la rosace finale pour expliquer ce qui se trouve derrière.

## Boucle d'amélioration

À la fin de **chaque** génération d'images :

1. relire les rendus, décider ce qui a marché et ce qui a raté ;
2. ajouter ici les **sources nouvelles** qui ont donné de bonnes bases, et celles qui ont déçu ;
3. ajouter les **décors rejetés** avec leur motif, pour ne pas les reproposer ;
4. mettre à jour la ligne du produit dans le tableau des passes.

C'est cette page, pas la mémoire d'une session, qui fait que le store N+1 part plus juste que le N.
