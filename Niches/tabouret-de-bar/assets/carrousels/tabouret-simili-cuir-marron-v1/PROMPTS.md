# Prompts — carrousel tabouret simili cuir pivotant marron (4 pieds), v1

Cover (01) : app ChatGPT de bureau, onglet Chat, pièces jointes `refs/temu-601102599222829/galerie/09.jpg` et `03.jpg`, puis saturation du simili baissée (facteur 0,89, `desat.py`). Slides 2 à 11 : Codex en ligne de commande (`_Scripts/codex_image_cli.sh`, binaire `%LOCALAPPDATA%/OpenAI/Codex/bin/f71a721e0e6193a9/codex.exe`), quatre à la fois. Pièces jointes : cover + `09.jpg` ; slides 3, 5, 9 et 11 : + `02-ilot-matin.png` pour la cuisine ; slide 10 : + `03.jpg` (cotes) ; slide 11 : + la slide 11 du carrousel velours, pour le style de la carte.

## 01

```text
Génère une image : la photo de couverture d'une fiche produit e-commerce, nouveau produit.

The attached photos are the REAL product (supplier photos): identical bar stools sold as a set of 2. Keep the product EXACTLY identical — shape, colour, proportions, stitching, buttons, materials. Do not redesign it.

NEW PHOTO (must not look like the attached ones):
- Two stools side by side, entirely visible from the top of the backrest to the floor pads, same scale, a small gap between them.
- Left stool: pure side profile facing right, so the curve of the backrest, the thick seat cushion, the swivel plate, the four legs and the footrest ring are readable.
- Right stool: three-quarter front view, turned slightly toward the left stool, so the button tufting inside the backrest and the seat are visible.
- Camera at seat height, 50 mm lens, no distortion.
- Pure white seamless studio background (#FFFFFF), soft even light from the upper left, only a light natural contact shadow under the legs. No floor line, no props, no décor.
- Real product photography, not a 3D render: true faux leather texture, real seams, slight natural irregularities of upholstery.
- Square 1:1 format, product filling about 85 % of the height, generous white margins.
- No text, no logo, no watermark, no brand name, no people.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: matte faux leather (PU) in warm cognac / caramel brown, with a subtle vintage grain (slightly lighter mottling), exactly the colour of the supplier photos — not orange, not red, not dark chocolate;
- backrest: one wide panel, slightly curved to hug the back, nearly straight top edge with rounded corners, its sides tapering slightly down toward the seat; NO armrests;
- the inside of the backrest is button-tufted: covered buttons in four staggered rows (4, 3, 4, 3) linked by diagonal stitched creases forming diamonds; the outside of the backrest is smooth, with a piped edge;
- seat: a thick square cushion (9 cm) with slightly rounded front corners, smooth, with a stitched welt along its edges, no buttons on the seat;
- frame: a black square swivel plate under the seat, then FOUR square-section matte black steel legs, slightly splayed, one round black tubular footrest ring fixed inside the four legs at about one third of their height, small black floor pads; NO central column, NO gas lift, NO lever;
- proportions: seat height 66.5 cm, total height 98 cm, seat 46 cm wide, backrest 43 cm wide, footprint 41 x 41 cm.
```

## 02

```text
Génère une image : slide 2 du carrousel de ce produit, aucun texte sur l'image. Le but : METTRE LES TABOURETS EN VALEUR, dans une vraie cuisine. Complètement différente de la cover.

- angle : prise depuis le BOUT de l'îlot, en trois-quarts, appareil à hauteur de hanche, assez proche. Les tabourets forment une ligne qui s'éloigne en diagonale le long de l'îlot.
- tabourets : EXACTEMENT 4 de nos tabourets, bien espacés, aucun ne chevauche le suivant. Chacun est légèrement pivoté vers l'appareil (environ 30°), comme pour inviter à s'asseoir : on voit le dos lisse du dossier, le côté, l'assise épaisse et l'intérieur capitonné du premier. Le premier tabouret est grand dans le cadre, entier du haut du dossier jusqu'aux patins posés sur le parquet. Les tabourets remplissent environ 65 % de l'image ; peu de plafond.
- échelle juste : l'assise à environ 25 à 30 cm sous le plan de l'îlot, les dossiers ne traversent jamais le plan.
- plan de l'îlot : presque vide. Seulement un vase en céramique blanc uni avec quelques branches vertes et deux livres empilés. AUCUNE nourriture, AUCUNE boisson, aucune vaisselle.
- cuisine : façades blanches laquées sans poignées, crédence anthracite, plan d'îlot en stratifié chêne clair, parquet chêne clair, suspensions noires.
- lumière du matin venue de la gauche, ombres longues des tabourets sur le parquet, balance des blancs neutre.
- couleur : simili cuir cognac EXACTEMENT comme la cover jointe, même au soleil : pas orange vif, pas rouge, pas chocolat.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: matte faux leather (PU) in warm cognac / caramel brown, with a subtle vintage grain (slightly lighter mottling), exactly the colour of the supplier photos — not orange, not red, not dark chocolate;
- backrest: one wide panel, slightly curved to hug the back, nearly straight top edge with rounded corners, its sides tapering slightly down toward the seat; NO armrests;
- the inside of the backrest is button-tufted: covered buttons in four staggered rows (4, 3, 4, 3) linked by diagonal stitched creases forming diamonds; the outside of the backrest is smooth, with a piped edge;
- seat: a thick square cushion (9 cm) with slightly rounded front corners, smooth, with a stitched welt along its edges, no buttons on the seat;
- frame: a black square swivel plate under the seat, then FOUR square-section matte black steel legs, slightly splayed, one round black tubular footrest ring fixed inside the four legs at about one third of their height, small black floor pads; NO central column, NO gas lift, NO lever;
- proportions: seat height 66.5 cm, total height 98 cm, seat 46 cm wide, backrest 43 cm wide, footprint 41 x 41 cm.

```

## 03

```text
Génère une image : slide 3 du carrousel, infographie « hauteur ».
- scène : la MÊME cuisine que la photo d'îlot jointe (troisième image) : îlot blanc avec un épais plan en chêne clair, façades blanches laquées, crédence anthracite, parquet chêne clair à bâtons rompus, suspensions noires, voilages blancs fermés.
- UN seul de nos tabourets, de PROFIL STRICT, contre l'îlot, l'assise à environ 25 à 30 cm sous le plan, le dossier ne traverse pas le plan. Le plan de l'îlot est presque vide.
- une fine double flèche verticale noire, à côté du tabouret, va du parquet jusqu'au-dessus de l'assise.
- texte, exactement, en haut à gauche, sur une zone claire, deux lignes :
« Assise à 66,5 cm
pour un îlot de 90 à 95 cm »
Aucun autre texte, aucune autre annotation.
- couleur : simili cuir cognac EXACTEMENT comme la cover jointe (première image) : pas orange vif, pas rouge, pas chocolat.

TYPOGRAPHY: titles in a classic serif with sharp serifs (Gloock / Young Serif style), regular weight, each title line about 9 % of the image height; labels in a clean sans serif (DM Sans style), with a small dot on the part and a thin straight line to the word. Black #171717 on light areas, left aligned, at least 6 % margin, no frame, no banner, no shadow. Exact French spelling and accents, no other word.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: matte faux leather (PU) in warm cognac / caramel brown, with a subtle vintage grain (slightly lighter mottling), exactly the colour of the supplier photos — not orange, not red, not dark chocolate;
- backrest: one wide panel, slightly curved to hug the back, nearly straight top edge with rounded corners, its sides tapering slightly down toward the seat; NO armrests;
- the inside of the backrest is button-tufted: covered buttons in four staggered rows (4, 3, 4, 3) linked by diagonal stitched creases forming diamonds; the outside of the backrest is smooth, with a piped edge;
- seat: a thick square cushion (9 cm) with slightly rounded front corners, smooth, with a stitched welt along its edges, no buttons on the seat;
- frame: a black square swivel plate under the seat, then FOUR square-section matte black steel legs, slightly splayed, one round black tubular footrest ring fixed inside the four legs at about one third of their height, small black floor pads; NO central column, NO gas lift, NO lever;
- proportions: seat height 66.5 cm, total height 98 cm, seat 46 cm wide, backrest 43 cm wide, footprint 41 x 41 cm.

```

## 04

```text
Génère une image : slide 4 du carrousel, LA MATIÈRE, aucun texte sur l'image.
- cadrage : macro sur UN de nos tabourets : l'intérieur du dossier capitonné (boutons et plis en losanges) et l'avant de l'assise remplissent environ 60 % du cadre.
- action : quelques gouttes de café viennent d'être renversées sur l'assise. Une main d'homme (dos de la main, manche de pull bleu marine uni, aucun visage) les essuie d'un geste avec une éponge humide blanche : là où l'éponge est passée, le simili cuir est net et propre ; il reste une ou deux gouttes devant l'éponge.
- matière bien visible : grain du simili cuir, coutures, reflets doux.
- fond : la cuisine : façades blanches laquées sans poignées, crédence anthracite, plan d'îlot en stratifié chêne clair, parquet chêne clair, suspensions noires. très floue. Lumière du matin venue de la gauche, faible profondeur de champ.
- couleur : simili cuir cognac EXACTEMENT comme la cover jointe (première image) : pas orange vif, pas rouge, pas chocolat.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: matte faux leather (PU) in warm cognac / caramel brown, with a subtle vintage grain (slightly lighter mottling), exactly the colour of the supplier photos — not orange, not red, not dark chocolate;
- backrest: one wide panel, slightly curved to hug the back, nearly straight top edge with rounded corners, its sides tapering slightly down toward the seat; NO armrests;
- the inside of the backrest is button-tufted: covered buttons in four staggered rows (4, 3, 4, 3) linked by diagonal stitched creases forming diamonds; the outside of the backrest is smooth, with a piped edge;
- seat: a thick square cushion (9 cm) with slightly rounded front corners, smooth, with a stitched welt along its edges, no buttons on the seat;
- frame: a black square swivel plate under the seat, then FOUR square-section matte black steel legs, slightly splayed, one round black tubular footrest ring fixed inside the four legs at about one third of their height, small black floor pads; NO central column, NO gas lift, NO lever;
- proportions: seat height 66.5 cm, total height 98 cm, seat 46 cm wide, backrest 43 cm wide, footprint 41 x 41 cm.

```

## 05

```text
Génère une image : slide 5 du carrousel, infographie « tenue ».
- cadrage : gros plan sur le BAS d'un de nos tabourets posé sur le parquet : la platine pivotante sous l'assise, les quatre pieds carrés en acier noir mat, l'anneau repose-pieds et les petits patins noirs sous les pieds. On voit le bas de l'assise en simili cuir en haut du cadre.
- fond : la MÊME cuisine que la photo d'îlot jointe (troisième image) : îlot blanc avec un épais plan en chêne clair, façades blanches laquées, crédence anthracite, parquet chêne clair à bâtons rompus, suspensions noires, voilages blancs fermés. floue.
- texte, exactement : titre en haut à gauche « Tient 150 kg » ; deux annotations avec un point et un trait fin : « Pieds en acier » (vers un pied), « Patins de protection » (vers un patin sous un pied).
- couleur : simili cuir cognac EXACTEMENT comme la cover jointe (première image) : pas orange vif, pas rouge, pas chocolat.

TYPOGRAPHY: titles in a classic serif with sharp serifs (Gloock / Young Serif style), regular weight, each title line about 9 % of the image height; labels in a clean sans serif (DM Sans style), with a small dot on the part and a thin straight line to the word. Black #171717 on light areas, left aligned, at least 6 % margin, no frame, no banner, no shadow. Exact French spelling and accents, no other word.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: matte faux leather (PU) in warm cognac / caramel brown, with a subtle vintage grain (slightly lighter mottling), exactly the colour of the supplier photos — not orange, not red, not dark chocolate;
- backrest: one wide panel, slightly curved to hug the back, nearly straight top edge with rounded corners, its sides tapering slightly down toward the seat; NO armrests;
- the inside of the backrest is button-tufted: covered buttons in four staggered rows (4, 3, 4, 3) linked by diagonal stitched creases forming diamonds; the outside of the backrest is smooth, with a piped edge;
- seat: a thick square cushion (9 cm) with slightly rounded front corners, smooth, with a stitched welt along its edges, no buttons on the seat;
- frame: a black square swivel plate under the seat, then FOUR square-section matte black steel legs, slightly splayed, one round black tubular footrest ring fixed inside the four legs at about one third of their height, small black floor pads; NO central column, NO gas lift, NO lever;
- proportions: seat height 66.5 cm, total height 98 cm, seat 46 cm wide, backrest 43 cm wide, footprint 41 x 41 cm.

```

## 07

```text
Génère une image : slide 7 du carrousel, infographie « confort ».
UN de nos tabourets de trois-quarts face, entier du haut du dossier aux patins, sur un parquet chêne clair devant un mur crème uni (#F2F1E7). Lumière du jour venue de la gauche, ombre de contact naturelle. Le tabouret occupe les deux tiers inférieurs de l'image.
Texte, exactement : titre en haut à gauche sur deux lignes « Pour manger
midi et soir » ; trois annotations avec un point et un trait fin : « Dossier capitonné » (vers les boutons du dossier), « Assise épaisse de 9 cm » (vers le bord de l'assise), « Repose-pieds » (vers l'anneau noir).
couleur : simili cuir cognac EXACTEMENT comme la cover jointe (première image) : pas orange vif, pas rouge, pas chocolat.

TYPOGRAPHY: titles in a classic serif with sharp serifs (Gloock / Young Serif style), regular weight, each title line about 9 % of the image height; labels in a clean sans serif (DM Sans style), with a small dot on the part and a thin straight line to the word. Black #171717 on light areas, left aligned, at least 6 % margin, no frame, no banner, no shadow. Exact French spelling and accents, no other word.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: matte faux leather (PU) in warm cognac / caramel brown, with a subtle vintage grain (slightly lighter mottling), exactly the colour of the supplier photos — not orange, not red, not dark chocolate;
- backrest: one wide panel, slightly curved to hug the back, nearly straight top edge with rounded corners, its sides tapering slightly down toward the seat; NO armrests;
- the inside of the backrest is button-tufted: covered buttons in four staggered rows (4, 3, 4, 3) linked by diagonal stitched creases forming diamonds; the outside of the backrest is smooth, with a piped edge;
- seat: a thick square cushion (9 cm) with slightly rounded front corners, smooth, with a stitched welt along its edges, no buttons on the seat;
- frame: a black square swivel plate under the seat, then FOUR square-section matte black steel legs, slightly splayed, one round black tubular footrest ring fixed inside the four legs at about one third of their height, small black floor pads; NO central column, NO gas lift, NO lever;
- proportions: seat height 66.5 cm, total height 98 cm, seat 46 cm wide, backrest 43 cm wide, footprint 41 x 41 cm.

```

## 09

```text
Génère une image : slide 9 du carrousel, infographie « pivot ».
- scène : la MÊME cuisine que la photo d'îlot jointe (troisième image) : îlot blanc avec un épais plan en chêne clair, façades blanches laquées, crédence anthracite, parquet chêne clair à bâtons rompus, suspensions noires, voilages blancs fermés. légèrement floue.
- UN de nos tabourets de trois-quarts, entier. Une fine flèche circulaire noire dessinée autour de l'assise montre la rotation. Une main d'homme (main et poignet seulement, manche de pull bleu marine uni) posée sur le haut du dossier fait tourner l'assise. Les quatre pieds restent bien posés sur le parquet.
- texte, exactement : titre en haut à gauche « Pivote à 360° » ; une annotation avec un point et un trait fin vers un pied : « Pieds fixes au sol ».
- couleur : simili cuir cognac EXACTEMENT comme la cover jointe (première image) : pas orange vif, pas rouge, pas chocolat.

TYPOGRAPHY: titles in a classic serif with sharp serifs (Gloock / Young Serif style), regular weight, each title line about 9 % of the image height; labels in a clean sans serif (DM Sans style), with a small dot on the part and a thin straight line to the word. Black #171717 on light areas, left aligned, at least 6 % margin, no frame, no banner, no shadow. Exact French spelling and accents, no other word.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: matte faux leather (PU) in warm cognac / caramel brown, with a subtle vintage grain (slightly lighter mottling), exactly the colour of the supplier photos — not orange, not red, not dark chocolate;
- backrest: one wide panel, slightly curved to hug the back, nearly straight top edge with rounded corners, its sides tapering slightly down toward the seat; NO armrests;
- the inside of the backrest is button-tufted: covered buttons in four staggered rows (4, 3, 4, 3) linked by diagonal stitched creases forming diamonds; the outside of the backrest is smooth, with a piped edge;
- seat: a thick square cushion (9 cm) with slightly rounded front corners, smooth, with a stitched welt along its edges, no buttons on the seat;
- frame: a black square swivel plate under the seat, then FOUR square-section matte black steel legs, slightly splayed, one round black tubular footrest ring fixed inside the four legs at about one third of their height, small black floor pads; NO central column, NO gas lift, NO lever;
- proportions: seat height 66.5 cm, total height 98 cm, seat 46 cm wide, backrest 43 cm wide, footprint 41 x 41 cm.

```

## 10

```text
Génère une image : slide 10 du carrousel, planche de cotes.
Deux de nos tabourets sur un fond studio crème uni (#F2F1E7) : l'un vu de face, l'autre de profil strict, même échelle, entiers. Lignes de cote fines et chiffres en gros, lisibles sur un téléphone, UNIQUEMENT ces valeurs (elles viennent de la planche fournisseur jointe en dernier) :
- largeur du dossier : 43 cm (vue de face, en haut du dossier)
- largeur d'assise : 46 cm (vue de face)
- profondeur d'assise : 39,5 cm (vue de profil)
- hauteur d'assise : 66,5 cm (verticale, du sol au-dessus de l'assise, vue de profil)
- hauteur totale : 98 cm (verticale, du sol au haut du dossier, vue de face)
- emprise au sol : 41 cm (horizontale, entre l'extérieur des pieds au sol, vue de face)
Titre en haut à gauche : « Toutes les cotes ». Aucun autre chiffre, aucun autre mot.
couleur : simili cuir cognac EXACTEMENT comme la cover jointe (première image) : pas orange vif, pas rouge, pas chocolat.

TYPOGRAPHY: titles in a classic serif with sharp serifs (Gloock / Young Serif style), regular weight, each title line about 9 % of the image height; labels in a clean sans serif (DM Sans style), with a small dot on the part and a thin straight line to the word. Black #171717 on light areas, left aligned, at least 6 % margin, no frame, no banner, no shadow. Exact French spelling and accents, no other word.

Carré 1:1. Aucun logo, aucun filigrane.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: matte faux leather (PU) in warm cognac / caramel brown, with a subtle vintage grain (slightly lighter mottling), exactly the colour of the supplier photos — not orange, not red, not dark chocolate;
- backrest: one wide panel, slightly curved to hug the back, nearly straight top edge with rounded corners, its sides tapering slightly down toward the seat; NO armrests;
- the inside of the backrest is button-tufted: covered buttons in four staggered rows (4, 3, 4, 3) linked by diagonal stitched creases forming diamonds; the outside of the backrest is smooth, with a piped edge;
- seat: a thick square cushion (9 cm) with slightly rounded front corners, smooth, with a stitched welt along its edges, no buttons on the seat;
- frame: a black square swivel plate under the seat, then FOUR square-section matte black steel legs, slightly splayed, one round black tubular footrest ring fixed inside the four legs at about one third of their height, small black floor pads; NO central column, NO gas lift, NO lever;
- proportions: seat height 66.5 cm, total height 98 cm, seat 46 cm wide, backrest 43 cm wide, footprint 41 x 41 cm.

```

## 11

```text
Génère une image : slide 11, la DERNIÈRE du carrousel : un avis client.
- scène : la MÊME cuisine que la photo d'îlot jointe (troisième image) : îlot blanc avec un épais plan en chêne clair, façades blanches laquées, crédence anthracite, parquet chêne clair à bâtons rompus, suspensions noires, voilages blancs fermés. EXACTEMENT 2 de nos tabourets, un à GAUCHE (de 3 % à 28 % de la largeur) et un à DROITE (de 72 % à 97 %), symétriques, entiers du haut du dossier aux patins, chacun tourné d'environ 20° vers le centre. Appareil face à l'îlot, à hauteur d'assise. Le centre de l'image est calme : seulement la façade de l'îlot et le parquet.
- au CENTRE, entre les deux tabourets, sans toucher ni cacher aucun tabouret : une carte d'avis client EXACTEMENT dans le style de la carte de l'exemple joint (quatrième image) — même carte crème (#F7F5EE) verticale aux coins légèrement arrondis, ombre douce, mêmes 5 étoiles pleines jaune or (#F5B301), même serif classique centré (style Gloock) noir #171717, même petit trait fin, même nom en sans-serif gras (style DM Sans). De l'exemple, ne reprends QUE le style de la carte : la scène et les tabourets sont les nôtres.
- contenu de la carte, de haut en bas, textes EXACTS, rien d'autre :
1. cinq étoiles jaune or ;
2. la citation, mot pour mot, sans rien corriger ni ajouter : « super beau confortable matière »
3. un petit trait fin ;
4. le nom : Nathalie V.
- lumière de jour douce et neutre venue de la gauche.
- couleur : simili cuir cognac EXACTEMENT comme la cover jointe (première image) : pas orange vif, pas rouge, pas chocolat.

Orthographe française exacte. Aucun autre mot, aucun badge « vérifié », aucune icône, aucun logo. Real photograph, slight grain. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: matte faux leather (PU) in warm cognac / caramel brown, with a subtle vintage grain (slightly lighter mottling), exactly the colour of the supplier photos — not orange, not red, not dark chocolate;
- backrest: one wide panel, slightly curved to hug the back, nearly straight top edge with rounded corners, its sides tapering slightly down toward the seat; NO armrests;
- the inside of the backrest is button-tufted: covered buttons in four staggered rows (4, 3, 4, 3) linked by diagonal stitched creases forming diamonds; the outside of the backrest is smooth, with a piped edge;
- seat: a thick square cushion (9 cm) with slightly rounded front corners, smooth, with a stitched welt along its edges, no buttons on the seat;
- frame: a black square swivel plate under the seat, then FOUR square-section matte black steel legs, slightly splayed, one round black tubular footrest ring fixed inside the four legs at about one third of their height, small black floor pads; NO central column, NO gas lift, NO lever;
- proportions: seat height 66.5 cm, total height 98 cm, seat 46 cm wide, backrest 43 cm wide, footprint 41 x 41 cm.

```


## 02b — retenue (tabourets de dos, face à l'îlot)

Pièces jointes : cover, `09.jpg`, l'ancienne slide 2 (pour la cuisine), et la slide 2 du carrousel velours (pour la composition seulement). Raji : les tabourets doivent être « complètement retournés, comme sur le carrousel original ». La version en trois-quarts est archivée : `archive/02-ilot-matin--trois-quarts-refusee.png`.

```text
Génère une image : slide 2 du carrousel, aucun texte sur l'image.

COMPOSITION : reprends EXACTEMENT la composition de la photo d'exemple (quatrième image jointe, une autre cuisine avec d'autres tabourets) :
- vue large de la cuisine depuis le salon, appareil à hauteur de hanche, de face par rapport à la longueur de l'îlot ;
- EXACTEMENT 4 de nos tabourets alignés le long de l'îlot, COMPLÈTEMENT TOURNÉS VERS L'ÎLOT : on les voit entièrement DE DOS, assise rangée face au plan, comme prêts pour le petit-déjeuner. On voit le dos lisse des dossiers avec leur passepoil, les quatre pieds en acier noir, l'anneau repose-pieds et les patins sur le parquet. Aucun tabouret n'est pivoté vers l'appareil, on ne voit pas les boutons de l'intérieur du dossier ;
- tabourets bien espacés, aucun ne chevauche le suivant, le premier à droite un peu plus grand dans le cadre ;
- petit-déjeuner servi sur le plan : bols blancs, mugs blancs, une carafe de jus d'orange, des verres, du pain tranché sur une planche en bois, une coupe de fruits ;
- lumière du matin venue de la gauche, ombres longues des tabourets sur le parquet.
De l'exemple, ne reprends QUE la composition : la cuisine et les tabourets ne sont pas les siens.

CUISINE : la MÊME cuisine que la troisième image jointe : îlot blanc avec un épais plan en chêne clair, façades blanches laquées sans poignées, crédence anthracite, parquet chêne clair à bâtons rompus, suspensions noires, voilages blancs fermés.

ÉCHELLE : l'assise à environ 25 à 30 cm sous le plan de l'îlot, les dossiers ne traversent jamais le plan.

COULEUR : simili cuir cognac EXACTEMENT comme la cover jointe (première image) : pas orange vif, pas rouge, pas chocolat.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: matte faux leather (PU) in warm cognac / caramel brown, with a subtle vintage grain (slightly lighter mottling), exactly the colour of the supplier photos — not orange, not red, not dark chocolate;
- backrest: one wide panel, slightly curved to hug the back, nearly straight top edge with rounded corners, its sides tapering slightly down toward the seat; NO armrests;
- the inside of the backrest is button-tufted: covered buttons in four staggered rows (4, 3, 4, 3) linked by diagonal stitched creases forming diamonds; the outside of the backrest is smooth, with a piped edge;
- seat: a thick square cushion (9 cm) with slightly rounded front corners, smooth, with a stitched welt along its edges, no buttons on the seat;
- frame: a black square swivel plate under the seat, then FOUR square-section matte black steel legs, slightly splayed, one round black tubular footrest ring fixed inside the four legs at about one third of their height, small black floor pads; NO central column, NO gas lift, NO lever;
- proportions: seat height 66.5 cm, total height 98 cm, seat 46 cm wide, backrest 43 cm wide, footprint 41 x 41 cm.
```

## 09b — retenue (« Le dos bien calé »), remplace « Pivote à 360° »

Raji a fait retirer la slide pivot (« ne plus jamais faire ça »). Archive : `archive/09-pivote-360--retiree-sur-demande-de-raji.png`.

```text
Génère une image : slide 9 du carrousel, infographie « dossier ».
- scène : la MÊME cuisine que la photo d'îlot jointe (troisième image) : îlot blanc avec un épais plan en chêne clair, façades blanches laquées, crédence anthracite, parquet chêne clair à bâtons rompus, suspensions noires, voilages blancs fermés. légèrement floue.
- UN de nos tabourets de trois-quarts arrière, entier, près de l'îlot : on voit bien la hauteur et la courbe du dossier capitonné qui épouse le dos. AUCUNE flèche de rotation, aucune main, aucune personne.
- une fine double flèche verticale noire, le long du dossier, va du dessus de l'assise jusqu'au haut du dossier.
- texte, exactement : titre en haut à gauche « Le dos bien calé » ; une annotation avec un point et un trait fin vers la flèche du dossier : « Dossier de 32,5 cm ». Aucun autre texte.
- couleur : simili cuir cognac EXACTEMENT comme la cover jointe (première image) : pas orange vif, pas rouge, pas chocolat.

TYPOGRAPHY: titles in a classic serif with sharp serifs (Gloock / Young Serif style), regular weight, each title line about 9 % of the image height; labels in a clean sans serif (DM Sans style), with a small dot on the part and a thin straight line to the word. Black #171717 on light areas, left aligned, at least 6 % margin, no frame, no banner, no shadow. Exact French spelling and accents, no other word.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: matte faux leather (PU) in warm cognac / caramel brown, with a subtle vintage grain (slightly lighter mottling), exactly the colour of the supplier photos — not orange, not red, not dark chocolate;
- backrest: one wide panel, slightly curved to hug the back, nearly straight top edge with rounded corners, its sides tapering slightly down toward the seat; NO armrests;
- the inside of the backrest is button-tufted: covered buttons in four staggered rows (4, 3, 4, 3) linked by diagonal stitched creases forming diamonds; the outside of the backrest is smooth, with a piped edge;
- seat: a thick square cushion (9 cm) with slightly rounded front corners, smooth, with a stitched welt along its edges, no buttons on the seat;
- frame: a black square swivel plate under the seat, then FOUR square-section matte black steel legs, slightly splayed, one round black tubular footrest ring fixed inside the four legs at about one third of their height, small black floor pads; NO central column, NO gas lift, NO lever;
- proportions: seat height 66.5 cm, total height 98 cm, seat 46 cm wide, backrest 43 cm wide, footprint 41 x 41 cm.

```

## 11b — retenue (même avis que le premier carrousel)

Pièces jointes : l'ancienne slide 11 (scène) et la slide 11 du carrousel velours (carte). Archive de la version Nathalie V. : `archive/11-avis-client--nathalie-v-remplacee.png`.

```text
Génère une image : reprends EXACTEMENT la première image jointe (la cuisine avec nos 2 tabourets en simili cuir cognac, un à gauche, un à droite, et la carte d'avis au centre). Ne change RIEN à la photo : même cadrage, même cuisine, mêmes tabourets, même lumière, même carte crème aux coins arrondis, même ombre, mêmes 5 étoiles jaune or, même police serif centrée, même trait fin, même nom en sans-serif gras. La carte d'avis doit être identique à celle de la deuxième image jointe (même style, même texte).

Change seulement le CONTENU de la carte, de haut en bas, textes EXACTS, rien d'autre :
1. cinq étoiles pleines jaune or ;
2. la citation, mot pour mot :
« Vraiment très doux et couleur identique aux photos. […] la qualité est là ! très satisfaite ! »
3. un petit trait fin ;
4. en sans-serif gras : Chirine D.
5. dessous, en petit, gris : Avis sur le tabouret en velours marron

La citation est plus longue : agrandis la carte en hauteur, toujours centrée entre les deux tabourets, sans toucher ni cacher aucun tabouret. Orthographe française exacte avec tous les accents (très, qualité, là, satisfaite, velours). Aucun autre mot, aucun badge, aucune icône. Carré 1:1.
```

## 02 — retenue (de dos, angle trois-quarts arrière)

Raji : de dos, mais avec un angle qui laisse voir les tabourets, comme sur l'original. Pièces jointes : cover, photo fournisseur, ancienne slide 2 (cuisine), slide 2 du velours (angle seulement). La vue de face plate est archivée.

```text
Génère une image : slide 2 du carrousel, aucun texte sur l'image.

- CUISINE et PETIT-DÉJEUNER : exactement ceux de la troisième image jointe (îlot blanc avec un épais plan en chêne clair, façades blanches laquées, crédence anthracite, parquet chêne clair à bâtons rompus, suspensions noires, voilages blancs fermés ; sur le plan : bols, mugs, carafe de jus d'orange, verres, pain sur une planche, coupe de fruits).
- ANGLE : celui de la quatrième image jointe (un exemple : autre cuisine, autres tabourets, n'en reprends QUE l'angle et la composition). Vue de TROIS-QUARTS, appareil placé en diagonale par rapport à l'îlot, environ 35 à 40° de son axe, à hauteur de hanche, derrière les tabourets. Ce n'est PAS une vue de face plate.
- TABOURETS : EXACTEMENT 4 des nôtres, rangés DE DOS, face à l'îlot, comme prêts pour le petit-déjeuner, en une ligne qui s'éloigne en diagonale le long de l'îlot. Grâce à l'angle, on voit bien leur forme : l'arrière lisse du dossier avec son passepoil, le côté du dossier qui descend vers l'assise, l'épaisseur du coussin, la platine pivotante, les quatre pieds carrés en acier noir, l'anneau repose-pieds et les patins. Le plus proche est grand dans le cadre et entier jusqu'au sol, les suivants diminuent avec la perspective, aucun ne chevauche le suivant. Aucun tabouret n'est pivoté vers l'appareil.
- échelle : l'assise à environ 25 à 30 cm sous le plan, les dossiers ne traversent jamais le plan.
- lumière du matin venue de la gauche, ombres longues des tabourets sur le parquet.
- couleur : simili cuir cognac EXACTEMENT comme la cover jointe (première image) : pas orange vif, pas rouge, pas chocolat.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: matte faux leather (PU) in warm cognac / caramel brown, with a subtle vintage grain (slightly lighter mottling), exactly the colour of the supplier photos — not orange, not red, not dark chocolate;
- backrest: one wide panel, slightly curved to hug the back, nearly straight top edge with rounded corners, its sides tapering slightly down toward the seat; NO armrests;
- the inside of the backrest is button-tufted: covered buttons in four staggered rows (4, 3, 4, 3) linked by diagonal stitched creases forming diamonds; the outside of the backrest is smooth, with a piped edge;
- seat: a thick square cushion (9 cm) with slightly rounded front corners, smooth, with a stitched welt along its edges, no buttons on the seat;
- frame: a black square swivel plate under the seat, then FOUR square-section matte black steel legs, slightly splayed, one round black tubular footrest ring fixed inside the four legs at about one third of their height, small black floor pads; NO central column, NO gas lift, NO lever;
- proportions: seat height 66.5 cm, total height 98 cm, seat 46 cm wide, backrest 43 cm wide, footprint 41 x 41 cm.
```
