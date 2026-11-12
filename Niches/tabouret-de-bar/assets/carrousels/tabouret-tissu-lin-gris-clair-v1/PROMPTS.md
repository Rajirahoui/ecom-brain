# Prompts — carrousel tabouret tissu effet lin gris clair, v1

Tout via Codex en ligne de commande (`_Scripts/codex_image_cli.sh`) : cover d'abord, puis les 8 autres slides en parallèle. Pièces jointes : cover + `variantes/03.jpg` (duo gris clair) ; slides de cuisine : + `02-ilot-matin.png` du carrousel simili (même cuisine, même composition) ; slide 10 : + `galerie/04.jpg` (cotes) ; slide 11 : + `11-avis-client.png` du carrousel simili (même carte).

## 01

```text
Génère une image : la photo de couverture d'une fiche produit e-commerce, nouveau produit.

The attached photos are the REAL product (supplier photos): identical bar stools sold as a set of 2, light grey colour. Keep the product EXACTLY identical — shape, colour, proportions, stitching, chrome parts. Do not redesign it.

NEW PHOTO (must not look like the attached ones):
- Two stools side by side, entirely visible from the top of the backrest to the bottom of the chrome disc base, same scale, a small gap between them.
- Left stool: pure side profile facing right, so the L-shaped shell, the lever, the footrest ring and the column are readable.
- Right stool: three-quarter front view, turned slightly toward the left stool, so the square quilted pads of the backrest and the seat are visible.
- Camera at seat height, 50 mm lens, no distortion.
- Pure white seamless studio background (#FFFFFF), soft even light from the upper left, only a light natural contact shadow under each disc base. No floor line, no props, no décor.
- Real product photography, not a 3D render: true woven fabric texture, real seams, clean chrome reflections.
- Square 1:1 format, product filling about 85 % of the height, generous white margins.
- No text, no logo, no watermark, no brand name, no people.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: light grey linen-look woven fabric with a fine visible weave, exactly the cool light grey of the supplier photos — not beige, not blue, not dark grey;
- one-piece L-shaped shell, NO armrests: a rectangular backrest with softly rounded corners, slightly curved, whose lower sides flare down into the seat;
- channel-stitched soft square pads: 3 columns x 2 rows of square pads on the inside of the backrest, 3 columns x 3 rows on the seat; the back of the backrest is plain fabric;
- base: one slim polished CHROME gas-lift column, a short black height lever under the seat on the right side, a round polished CHROME tubular footrest ring set slightly forward of the column on a small bracket, a wide polished CHROME disc base (diameter 39 cm) with a thin black rubber ring underneath;
- proportions: seat 44 cm wide and 37 cm deep, backrest 32 cm above the seat, seat height adjustable from 62 to 84 cm.
```

## 02

```text
Génère une image : slide 2 du carrousel, aucun texte sur l'image.
Reprends EXACTEMENT la troisième image jointe : même cuisine, même cadrage, même lumière du matin, même petit-déjeuner servi sur l'îlot (bols, mugs, carafe de jus d'orange, verres, pain sur une planche, coupe de fruits). Remplace SEULEMENT les 4 tabourets par 4 des nôtres, à la même place : COMPLÈTEMENT DE DOS, rangés face à l'îlot, comme prêts pour le petit-déjeuner. On voit le dos uni des dossiers en tissu gris clair, la manette, les vérins chromés, les repose-pieds chromés et les socles disques chromés posés sur le parquet. Aucun tabouret n'est pivoté vers l'appareil.
- échelle : l'assise à environ 25 à 30 cm sous le plan de l'îlot, les dossiers ne traversent jamais le plan.
- couleur : tissu gris clair EXACTEMENT comme la cover jointe (première image), chromes brillants : pas beige, pas bleuté.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: light grey linen-look woven fabric with a fine visible weave, exactly the cool light grey of the supplier photos — not beige, not blue, not dark grey;
- one-piece L-shaped shell, NO armrests: a rectangular backrest with softly rounded corners, slightly curved, whose lower sides flare down into the seat;
- channel-stitched soft square pads: 3 columns x 2 rows of square pads on the inside of the backrest, 3 columns x 3 rows on the seat; the back of the backrest is plain fabric;
- base: one slim polished CHROME gas-lift column, a short black height lever under the seat on the right side, a round polished CHROME tubular footrest ring set slightly forward of the column on a small bracket, a wide polished CHROME disc base (diameter 39 cm) with a thin black rubber ring underneath;
- proportions: seat 44 cm wide and 37 cm deep, backrest 32 cm above the seat, seat height adjustable from 62 to 84 cm.

```

## 03

```text
Génère une image : slide 3 du carrousel, infographie « hauteur ».
- scène : la MÊME cuisine que la troisième image jointe : îlot blanc avec un épais plan en chêne clair, façades blanches laquées, crédence anthracite, parquet chêne clair à bâtons rompus, suspensions noires, voilages blancs fermés. Le plan de l'îlot est presque vide.
- UN seul de nos tabourets, de PROFIL STRICT, contre l'îlot, l'assise à environ 25 à 30 cm sous le plan. Une fine double flèche verticale noire le long du vérin chromé montre le réglage de hauteur.
- texte, exactement, en haut à gauche, sur une zone claire, deux lignes :
« Assise de 62 à 84 cm
pour un plan de 90 à 110 cm »
Aucun autre texte, aucune autre annotation.
- couleur : tissu gris clair EXACTEMENT comme la cover jointe (première image), chromes brillants : pas beige, pas bleuté.

TYPOGRAPHY: titles in a classic serif with sharp serifs (Gloock / Young Serif style), regular weight, each title line about 9 % of the image height; labels in a clean sans serif (DM Sans style), with a small dot on the part and a thin straight line to the word. Black #171717 on light areas, left aligned, at least 6 % margin, no frame, no banner, no shadow. Exact French spelling and accents, no other word.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: light grey linen-look woven fabric with a fine visible weave, exactly the cool light grey of the supplier photos — not beige, not blue, not dark grey;
- one-piece L-shaped shell, NO armrests: a rectangular backrest with softly rounded corners, slightly curved, whose lower sides flare down into the seat;
- channel-stitched soft square pads: 3 columns x 2 rows of square pads on the inside of the backrest, 3 columns x 3 rows on the seat; the back of the backrest is plain fabric;
- base: one slim polished CHROME gas-lift column, a short black height lever under the seat on the right side, a round polished CHROME tubular footrest ring set slightly forward of the column on a small bracket, a wide polished CHROME disc base (diameter 39 cm) with a thin black rubber ring underneath;
- proportions: seat 44 cm wide and 37 cm deep, backrest 32 cm above the seat, seat height adjustable from 62 to 84 cm.

```

## 04

```text
Génère une image : slide 4 du carrousel, LA MATIÈRE, aucun texte sur l'image.
- cadrage : macro sur UN de nos tabourets : les carrés matelassés de l'intérieur du dossier et l'avant de l'assise remplissent environ 60 % du cadre.
- une main d'homme (dos de la main, manche de pull bleu marine uni, aucun visage) frôle le tissu du dossier : on voit nettement la trame du tissu effet lin, les fines coutures entre les carrés, le moelleux des carrés qui s'enfoncent légèrement sous les doigts.
- fond : la MÊME cuisine que la troisième image jointe : îlot blanc avec un épais plan en chêne clair, façades blanches laquées, crédence anthracite, parquet chêne clair à bâtons rompus, suspensions noires, voilages blancs fermés. très floue. Lumière du matin venue de la gauche, faible profondeur de champ.
- couleur : tissu gris clair EXACTEMENT comme la cover jointe (première image), chromes brillants : pas beige, pas bleuté.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: light grey linen-look woven fabric with a fine visible weave, exactly the cool light grey of the supplier photos — not beige, not blue, not dark grey;
- one-piece L-shaped shell, NO armrests: a rectangular backrest with softly rounded corners, slightly curved, whose lower sides flare down into the seat;
- channel-stitched soft square pads: 3 columns x 2 rows of square pads on the inside of the backrest, 3 columns x 3 rows on the seat; the back of the backrest is plain fabric;
- base: one slim polished CHROME gas-lift column, a short black height lever under the seat on the right side, a round polished CHROME tubular footrest ring set slightly forward of the column on a small bracket, a wide polished CHROME disc base (diameter 39 cm) with a thin black rubber ring underneath;
- proportions: seat 44 cm wide and 37 cm deep, backrest 32 cm above the seat, seat height adjustable from 62 to 84 cm.

```

## 05

```text
Génère une image : slide 5 du carrousel, infographie « tenue ».
- cadrage : gros plan sur le BAS d'un de nos tabourets posé sur le parquet : le vérin chromé, l'anneau repose-pieds chromé et le large socle disque chromé. On voit le bas de l'assise en tissu gris clair en haut du cadre.
- fond : la MÊME cuisine que la troisième image jointe : îlot blanc avec un épais plan en chêne clair, façades blanches laquées, crédence anthracite, parquet chêne clair à bâtons rompus, suspensions noires, voilages blancs fermés. floue.
- texte, exactement : titre en haut à gauche « Tient 150 kg » ; deux annotations avec un point et un trait fin : « Vérin à gaz » (vers le vérin), « Socle Ø 39 cm » (vers le socle).
- couleur : tissu gris clair EXACTEMENT comme la cover jointe (première image), chromes brillants : pas beige, pas bleuté.

TYPOGRAPHY: titles in a classic serif with sharp serifs (Gloock / Young Serif style), regular weight, each title line about 9 % of the image height; labels in a clean sans serif (DM Sans style), with a small dot on the part and a thin straight line to the word. Black #171717 on light areas, left aligned, at least 6 % margin, no frame, no banner, no shadow. Exact French spelling and accents, no other word.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: light grey linen-look woven fabric with a fine visible weave, exactly the cool light grey of the supplier photos — not beige, not blue, not dark grey;
- one-piece L-shaped shell, NO armrests: a rectangular backrest with softly rounded corners, slightly curved, whose lower sides flare down into the seat;
- channel-stitched soft square pads: 3 columns x 2 rows of square pads on the inside of the backrest, 3 columns x 3 rows on the seat; the back of the backrest is plain fabric;
- base: one slim polished CHROME gas-lift column, a short black height lever under the seat on the right side, a round polished CHROME tubular footrest ring set slightly forward of the column on a small bracket, a wide polished CHROME disc base (diameter 39 cm) with a thin black rubber ring underneath;
- proportions: seat 44 cm wide and 37 cm deep, backrest 32 cm above the seat, seat height adjustable from 62 to 84 cm.

```

## 07

```text
Génère une image : slide 7 du carrousel, infographie « confort ».
UN de nos tabourets de trois-quarts face, entier du haut du dossier au socle, sur un parquet chêne clair devant un mur crème uni (#F2F1E7). Lumière du jour venue de la gauche, ombre de contact naturelle. Le tabouret occupe les deux tiers inférieurs de l'image.
Texte, exactement : titre en haut à gauche sur deux lignes « Pour manger
midi et soir » ; trois annotations avec un point et un trait fin : « Dossier matelassé » (vers les carrés du dossier), « Manette de hauteur » (vers la manette sous l'assise), « Repose-pieds » (vers l'anneau chromé).
couleur : tissu gris clair EXACTEMENT comme la cover jointe (première image), chromes brillants : pas beige, pas bleuté.

TYPOGRAPHY: titles in a classic serif with sharp serifs (Gloock / Young Serif style), regular weight, each title line about 9 % of the image height; labels in a clean sans serif (DM Sans style), with a small dot on the part and a thin straight line to the word. Black #171717 on light areas, left aligned, at least 6 % margin, no frame, no banner, no shadow. Exact French spelling and accents, no other word.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: light grey linen-look woven fabric with a fine visible weave, exactly the cool light grey of the supplier photos — not beige, not blue, not dark grey;
- one-piece L-shaped shell, NO armrests: a rectangular backrest with softly rounded corners, slightly curved, whose lower sides flare down into the seat;
- channel-stitched soft square pads: 3 columns x 2 rows of square pads on the inside of the backrest, 3 columns x 3 rows on the seat; the back of the backrest is plain fabric;
- base: one slim polished CHROME gas-lift column, a short black height lever under the seat on the right side, a round polished CHROME tubular footrest ring set slightly forward of the column on a small bracket, a wide polished CHROME disc base (diameter 39 cm) with a thin black rubber ring underneath;
- proportions: seat 44 cm wide and 37 cm deep, backrest 32 cm above the seat, seat height adjustable from 62 to 84 cm.

```

## 09

```text
Génère une image : slide 9 du carrousel, infographie « dossier ».
- scène : la MÊME cuisine que la troisième image jointe : îlot blanc avec un épais plan en chêne clair, façades blanches laquées, crédence anthracite, parquet chêne clair à bâtons rompus, suspensions noires, voilages blancs fermés. légèrement floue.
- UN de nos tabourets de trois-quarts arrière, entier, près de l'îlot : on voit bien la hauteur et la courbe du dossier. AUCUNE flèche de rotation, aucune main, aucune personne.
- une fine double flèche verticale noire, le long du dossier, va du dessus de l'assise jusqu'au haut du dossier.
- texte, exactement : titre en haut à gauche « Le dos bien calé » ; une annotation avec un point et un trait fin vers la flèche du dossier : « Dossier de 32 cm ». Aucun autre texte.
- couleur : tissu gris clair EXACTEMENT comme la cover jointe (première image), chromes brillants : pas beige, pas bleuté.

TYPOGRAPHY: titles in a classic serif with sharp serifs (Gloock / Young Serif style), regular weight, each title line about 9 % of the image height; labels in a clean sans serif (DM Sans style), with a small dot on the part and a thin straight line to the word. Black #171717 on light areas, left aligned, at least 6 % margin, no frame, no banner, no shadow. Exact French spelling and accents, no other word.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: light grey linen-look woven fabric with a fine visible weave, exactly the cool light grey of the supplier photos — not beige, not blue, not dark grey;
- one-piece L-shaped shell, NO armrests: a rectangular backrest with softly rounded corners, slightly curved, whose lower sides flare down into the seat;
- channel-stitched soft square pads: 3 columns x 2 rows of square pads on the inside of the backrest, 3 columns x 3 rows on the seat; the back of the backrest is plain fabric;
- base: one slim polished CHROME gas-lift column, a short black height lever under the seat on the right side, a round polished CHROME tubular footrest ring set slightly forward of the column on a small bracket, a wide polished CHROME disc base (diameter 39 cm) with a thin black rubber ring underneath;
- proportions: seat 44 cm wide and 37 cm deep, backrest 32 cm above the seat, seat height adjustable from 62 to 84 cm.

```

## 10

```text
Génère une image : slide 10 du carrousel, planche de cotes.
Deux de nos tabourets sur un fond studio crème uni (#F2F1E7) : l'un vu de face, l'autre de profil strict, même échelle, entiers. Lignes de cote fines et chiffres en gros, lisibles sur un téléphone, UNIQUEMENT ces valeurs (elles viennent de la planche fournisseur jointe en dernier) :
- largeur d'assise : 44 cm (vue de face)
- profondeur d'assise : 37 cm (vue de profil)
- hauteur du dossier au-dessus de l'assise : 32 cm (vue de profil)
- hauteur d'assise : 62 à 84 cm (verticale, du sol au-dessus de l'assise)
- hauteur totale : 93 à 114 cm (verticale, du sol au haut du dossier, vue de face)
- socle : Ø 39 cm
Titre en haut à gauche : « Toutes les cotes ». Aucun autre chiffre, aucun autre mot.
couleur : tissu gris clair EXACTEMENT comme la cover jointe (première image), chromes brillants : pas beige, pas bleuté.

TYPOGRAPHY: titles in a classic serif with sharp serifs (Gloock / Young Serif style), regular weight, each title line about 9 % of the image height; labels in a clean sans serif (DM Sans style), with a small dot on the part and a thin straight line to the word. Black #171717 on light areas, left aligned, at least 6 % margin, no frame, no banner, no shadow. Exact French spelling and accents, no other word.

Carré 1:1. Aucun logo, aucun filigrane.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: light grey linen-look woven fabric with a fine visible weave, exactly the cool light grey of the supplier photos — not beige, not blue, not dark grey;
- one-piece L-shaped shell, NO armrests: a rectangular backrest with softly rounded corners, slightly curved, whose lower sides flare down into the seat;
- channel-stitched soft square pads: 3 columns x 2 rows of square pads on the inside of the backrest, 3 columns x 3 rows on the seat; the back of the backrest is plain fabric;
- base: one slim polished CHROME gas-lift column, a short black height lever under the seat on the right side, a round polished CHROME tubular footrest ring set slightly forward of the column on a small bracket, a wide polished CHROME disc base (diameter 39 cm) with a thin black rubber ring underneath;
- proportions: seat 44 cm wide and 37 cm deep, backrest 32 cm above the seat, seat height adjustable from 62 to 84 cm.

```

## 11

```text
Génère une image : reprends EXACTEMENT la troisième image jointe (la cuisine, la carte d'avis au centre, un tabouret à gauche, un à droite). Ne change RIEN à la photo ni à la carte : même cadrage, même cuisine, même lumière, même carte crème, mêmes 5 étoiles jaune or, même citation mot pour mot, même trait, même nom « Chirine D. », même petite ligne grise « Avis sur le tabouret en velours marron ».
Remplace SEULEMENT les 2 tabourets en simili cuir par 2 des nôtres (première et deuxième images jointes), à la même place et à la même taille, chacun tourné d'environ 20° vers le centre, entiers du haut du dossier au socle. La carte ne touche ni ne cache aucun tabouret.
Texte de la carte, à reproduire exactement :
« Vraiment très doux et couleur identique aux photos. […] la qualité est là ! très satisfaite ! »
Chirine D.
Avis sur le tabouret en velours marron
Orthographe française exacte avec tous les accents. Aucun autre mot, aucun badge, aucune icône. Real photograph, slight grain. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: light grey linen-look woven fabric with a fine visible weave, exactly the cool light grey of the supplier photos — not beige, not blue, not dark grey;
- one-piece L-shaped shell, NO armrests: a rectangular backrest with softly rounded corners, slightly curved, whose lower sides flare down into the seat;
- channel-stitched soft square pads: 3 columns x 2 rows of square pads on the inside of the backrest, 3 columns x 3 rows on the seat; the back of the backrest is plain fabric;
- base: one slim polished CHROME gas-lift column, a short black height lever under the seat on the right side, a round polished CHROME tubular footrest ring set slightly forward of the column on a small bracket, a wide polished CHROME disc base (diameter 39 cm) with a thin black rubber ring underneath;
- proportions: seat 44 cm wide and 37 cm deep, backrest 32 cm above the seat, seat height adjustable from 62 to 84 cm.
```


## 02 — retenue (de dos, angle trois-quarts arrière)

Raji : de dos, mais avec un angle qui laisse voir les tabourets, comme sur l'original. Pièces jointes : cover, photo fournisseur, ancienne slide 2 (cuisine), slide 2 du velours (angle seulement). La vue de face plate est archivée.

```text
Génère une image : slide 2 du carrousel, aucun texte sur l'image.

- CUISINE et PETIT-DÉJEUNER : exactement ceux de la troisième image jointe (îlot blanc avec un épais plan en chêne clair, façades blanches laquées, crédence anthracite, parquet chêne clair à bâtons rompus, suspensions noires, voilages blancs fermés ; sur le plan : bols, mugs, carafe de jus d'orange, verres, pain sur une planche, coupe de fruits).
- ANGLE : celui de la quatrième image jointe (un exemple : autre cuisine, autres tabourets, n'en reprends QUE l'angle et la composition). Vue de TROIS-QUARTS, appareil placé en diagonale par rapport à l'îlot, environ 35 à 40° de son axe, à hauteur de hanche, derrière les tabourets. Ce n'est PAS une vue de face plate.
- TABOURETS : EXACTEMENT 4 des nôtres, rangés DE DOS, face à l'îlot, comme prêts pour le petit-déjeuner, en une ligne qui s'éloigne en diagonale le long de l'îlot. Grâce à l'angle, on voit bien leur forme : l'arrière uni du dossier en tissu, le côté du dossier qui descend vers l'assise, l'épaisseur de l'assise, la manette, le vérin chromé, le repose-pieds chromé et le socle disque chromé. Le plus proche est grand dans le cadre et entier jusqu'au sol, les suivants diminuent avec la perspective, aucun ne chevauche le suivant. Aucun tabouret n'est pivoté vers l'appareil.
- échelle : l'assise à environ 25 à 30 cm sous le plan, les dossiers ne traversent jamais le plan.
- lumière du matin venue de la gauche, ombres longues des tabourets sur le parquet.
- couleur : tissu gris clair EXACTEMENT comme la cover jointe (première image), chromes brillants : pas beige, pas bleuté.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: light grey linen-look woven fabric with a fine visible weave, exactly the cool light grey of the supplier photos — not beige, not blue, not dark grey;
- one-piece L-shaped shell, NO armrests: a rectangular backrest with softly rounded corners, slightly curved, whose lower sides flare down into the seat;
- channel-stitched soft square pads: 3 columns x 2 rows of square pads on the inside of the backrest, 3 columns x 3 rows on the seat; the back of the backrest is plain fabric;
- base: one slim polished CHROME gas-lift column, a short black height lever under the seat on the right side, a round polished CHROME tubular footrest ring set slightly forward of the column on a small bracket, a wide polished CHROME disc base (diameter 39 cm) with a thin black rubber ring underneath;
- proportions: seat 44 cm wide and 37 cm deep, backrest 32 cm above the seat, seat height adjustable from 62 to 84 cm.
```
