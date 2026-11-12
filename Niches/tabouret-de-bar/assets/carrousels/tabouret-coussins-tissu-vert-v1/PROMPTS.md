# Prompts — carrousel tabouret à coussins, tissu vert, v1

Tout via Codex en ligne de commande : cover d'abord, puis les 8 slides en parallèle. Pièces jointes : cover + `variantes/01.jpg` (duo vert) ; slides de cuisine : + `02-ilot-matin.png` du carrousel lin (cuisine et angle trois-quarts arrière) ; slide 10 : + `galerie/03.jpg` (cotes), puis la planche de cotes du lin pour le style (10b) ; slide 11 : + `11-avis-client.png` du carrousel lin (même carte).

## 01

```text
Génère une image : la photo de couverture d'une fiche produit e-commerce, nouveau produit.

The attached photos are the REAL product (supplier photos): identical bar stools sold as a set of 2, deep green colour. Keep the product EXACTLY identical — shape, colour, proportions, cushions, metal parts. Do not redesign it.

NEW PHOTO (must not look like the attached ones):
- Two stools side by side, entirely visible from the top of the backrest to the bottom of the disc base, same scale, a small gap between them.
- Left stool: pure side profile facing right, so the backrest cushion, the black U-shaped backrest tube, the double-layer seat, the lever, the footrest ring and the column are readable.
- Right stool: three-quarter front view, turned slightly toward the left stool, so the lumbar pad of the backrest and the double-layer seat are visible.
- Camera at seat height, 50 mm lens, no distortion.
- Pure white seamless studio background (#FFFFFF), soft even light from the upper left, only a light natural contact shadow under each disc base. No floor line, no props, no décor.
- Real product photography, not a 3D render: true fabric texture, real seams and piping.
- Square 1:1 format, product filling about 85 % of the height, generous white margins.
- No text, no logo, no watermark, no brand name, no people.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: soft matte fabric (fine micro-suede look) in deep forest green, exactly the green of the supplier photos — not emerald, not olive, not teal, not black;
- backrest: a separate wide oval / bean-shaped puffy cushion, wider than tall (50 cm wide, 25 cm high), with a rectangular lumbar pad sewn in its centre and piped edges; NO armrests;
- the backrest is carried by a black metal tube that comes out from under the rear of the seat, rises in an inverted U and holds the back of the cushion (visible from the side and from behind);
- seat: a thick DOUBLE-LAYER cushion (two stacked puffy square pads with piped edges), 48 cm wide, 40 cm deep;
- base: one slim matte black gas-lift column, a short black height lever under the seat, a round black tubular footrest ring on a small bracket, a wide flat round matte black disc base (diameter 36 cm);
- seat height adjustable from 63 to 85 cm.
```

## 02

```text
Génère une image : slide 2 du carrousel, aucun texte sur l'image.
Reprends EXACTEMENT la troisième image jointe : même cuisine, même ANGLE de trois-quarts arrière, même cadrage, même lumière du matin, même petit-déjeuner servi (bols, mugs, carafe de jus d'orange, verres, pain sur une planche, coupe de fruits). Remplace SEULEMENT les 4 tabourets par 4 des nôtres, aux mêmes places : rangés DE DOS face à l'îlot, en ligne qui s'éloigne en diagonale. Grâce à l'angle, on voit leur forme : le dos du coussin de dossier ovale, l'arceau noir en U qui le tient, l'assise double épaisseur, la manette, le vérin noir, le repose-pieds et le socle disque noir. Le plus proche est grand et entier jusqu'au sol. Aucun tabouret n'est pivoté vers l'appareil.
- échelle : l'assise à environ 25 à 30 cm sous le plan, les dossiers ne traversent jamais le plan.
- couleur : tissu vert sapin profond EXACTEMENT comme la cover jointe (première image), métal noir mat : pas émeraude, pas olive, pas bleu-vert.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: soft matte fabric (fine micro-suede look) in deep forest green, exactly the green of the supplier photos — not emerald, not olive, not teal, not black;
- backrest: a separate wide oval / bean-shaped puffy cushion, wider than tall (50 cm wide, 25 cm high), with a rectangular lumbar pad sewn in its centre and piped edges; NO armrests;
- the backrest is carried by a black metal tube that comes out from under the rear of the seat, rises in an inverted U and holds the back of the cushion (visible from the side and from behind);
- seat: a thick DOUBLE-LAYER cushion (two stacked puffy square pads with piped edges), 48 cm wide, 40 cm deep;
- base: one slim matte black gas-lift column, a short black height lever under the seat, a round black tubular footrest ring on a small bracket, a wide flat round matte black disc base (diameter 36 cm);
- seat height adjustable from 63 to 85 cm.

```

## 03

```text
Génère une image : slide 3 du carrousel, infographie « hauteur ».
- scène : la MÊME cuisine que la troisième image jointe : îlot blanc avec un épais plan en chêne clair, façades blanches laquées, crédence anthracite, parquet chêne clair à bâtons rompus, suspensions noires, voilages blancs fermés. Le plan de l'îlot est presque vide.
- UN seul de nos tabourets, de PROFIL STRICT, contre l'îlot, l'assise à environ 25 à 30 cm sous le plan. Une fine double flèche verticale noire le long du vérin montre le réglage de hauteur.
- texte, exactement, en haut à gauche, sur une zone claire, deux lignes :
« Assise de 63 à 85 cm
pour un plan de 90 à 110 cm »
Aucun autre texte, aucune autre annotation.
- couleur : tissu vert sapin profond EXACTEMENT comme la cover jointe (première image), métal noir mat : pas émeraude, pas olive, pas bleu-vert.

TYPOGRAPHY: titles in a classic serif with sharp serifs (Gloock / Young Serif style), regular weight, each title line about 9 % of the image height; labels in a clean sans serif (DM Sans style), with a small dot on the part and a thin straight line to the word. Black #171717 on light areas, left aligned, at least 6 % margin, no frame, no banner, no shadow. Exact French spelling and accents, no other word.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: soft matte fabric (fine micro-suede look) in deep forest green, exactly the green of the supplier photos — not emerald, not olive, not teal, not black;
- backrest: a separate wide oval / bean-shaped puffy cushion, wider than tall (50 cm wide, 25 cm high), with a rectangular lumbar pad sewn in its centre and piped edges; NO armrests;
- the backrest is carried by a black metal tube that comes out from under the rear of the seat, rises in an inverted U and holds the back of the cushion (visible from the side and from behind);
- seat: a thick DOUBLE-LAYER cushion (two stacked puffy square pads with piped edges), 48 cm wide, 40 cm deep;
- base: one slim matte black gas-lift column, a short black height lever under the seat, a round black tubular footrest ring on a small bracket, a wide flat round matte black disc base (diameter 36 cm);
- seat height adjustable from 63 to 85 cm.

```

## 04

```text
Génère une image : slide 4 du carrousel, LA MATIÈRE, aucun texte sur l'image.
- cadrage : macro sur UN de nos tabourets : l'assise double épaisseur et le bas du coussin de dossier remplissent environ 60 % du cadre.
- une main d'homme (dos de la main, manche de pull bleu marine uni, aucun visage) appuie sur l'assise : le coussin s'enfonce sous les doigts et montre son moelleux ; on voit le grain doux du tissu, les passepoils et les deux couches du coussin.
- fond : la MÊME cuisine que la troisième image jointe : îlot blanc avec un épais plan en chêne clair, façades blanches laquées, crédence anthracite, parquet chêne clair à bâtons rompus, suspensions noires, voilages blancs fermés. très floue. Lumière du matin venue de la gauche, faible profondeur de champ.
- couleur : tissu vert sapin profond EXACTEMENT comme la cover jointe (première image), métal noir mat : pas émeraude, pas olive, pas bleu-vert.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: soft matte fabric (fine micro-suede look) in deep forest green, exactly the green of the supplier photos — not emerald, not olive, not teal, not black;
- backrest: a separate wide oval / bean-shaped puffy cushion, wider than tall (50 cm wide, 25 cm high), with a rectangular lumbar pad sewn in its centre and piped edges; NO armrests;
- the backrest is carried by a black metal tube that comes out from under the rear of the seat, rises in an inverted U and holds the back of the cushion (visible from the side and from behind);
- seat: a thick DOUBLE-LAYER cushion (two stacked puffy square pads with piped edges), 48 cm wide, 40 cm deep;
- base: one slim matte black gas-lift column, a short black height lever under the seat, a round black tubular footrest ring on a small bracket, a wide flat round matte black disc base (diameter 36 cm);
- seat height adjustable from 63 to 85 cm.

```

## 05

```text
Génère une image : slide 5 du carrousel, infographie « tenue ».
- cadrage : gros plan sur le BAS d'un de nos tabourets posé sur le parquet : le vérin noir mat, l'anneau repose-pieds noir et le large socle disque noir. On voit le bas de l'assise en tissu vert en haut du cadre.
- fond : la MÊME cuisine que la troisième image jointe : îlot blanc avec un épais plan en chêne clair, façades blanches laquées, crédence anthracite, parquet chêne clair à bâtons rompus, suspensions noires, voilages blancs fermés. floue.
- texte, exactement : titre en haut à gauche « Tient 136 kg » ; deux annotations avec un point et un trait fin : « Vérin à gaz » (vers le vérin), « Socle Ø 36 cm » (vers le socle).
- couleur : tissu vert sapin profond EXACTEMENT comme la cover jointe (première image), métal noir mat : pas émeraude, pas olive, pas bleu-vert.

TYPOGRAPHY: titles in a classic serif with sharp serifs (Gloock / Young Serif style), regular weight, each title line about 9 % of the image height; labels in a clean sans serif (DM Sans style), with a small dot on the part and a thin straight line to the word. Black #171717 on light areas, left aligned, at least 6 % margin, no frame, no banner, no shadow. Exact French spelling and accents, no other word.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: soft matte fabric (fine micro-suede look) in deep forest green, exactly the green of the supplier photos — not emerald, not olive, not teal, not black;
- backrest: a separate wide oval / bean-shaped puffy cushion, wider than tall (50 cm wide, 25 cm high), with a rectangular lumbar pad sewn in its centre and piped edges; NO armrests;
- the backrest is carried by a black metal tube that comes out from under the rear of the seat, rises in an inverted U and holds the back of the cushion (visible from the side and from behind);
- seat: a thick DOUBLE-LAYER cushion (two stacked puffy square pads with piped edges), 48 cm wide, 40 cm deep;
- base: one slim matte black gas-lift column, a short black height lever under the seat, a round black tubular footrest ring on a small bracket, a wide flat round matte black disc base (diameter 36 cm);
- seat height adjustable from 63 to 85 cm.

```

## 07

```text
Génère une image : slide 7 du carrousel, infographie « confort ».
UN de nos tabourets de trois-quarts face, entier du haut du dossier au socle, sur un parquet chêne clair devant un mur crème uni (#F2F1E7). Lumière du jour venue de la gauche, ombre de contact naturelle. Le tabouret occupe les deux tiers inférieurs de l'image.
Texte, exactement : titre en haut à gauche sur deux lignes « Pour manger
midi et soir » ; trois annotations avec un point et un trait fin : « Coussin lombaire » (vers le coussin rectangulaire au centre du dossier), « Assise double épaisseur » (vers le bord de l'assise), « Repose-pieds » (vers l'anneau noir).
couleur : tissu vert sapin profond EXACTEMENT comme la cover jointe (première image), métal noir mat : pas émeraude, pas olive, pas bleu-vert.

TYPOGRAPHY: titles in a classic serif with sharp serifs (Gloock / Young Serif style), regular weight, each title line about 9 % of the image height; labels in a clean sans serif (DM Sans style), with a small dot on the part and a thin straight line to the word. Black #171717 on light areas, left aligned, at least 6 % margin, no frame, no banner, no shadow. Exact French spelling and accents, no other word.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: soft matte fabric (fine micro-suede look) in deep forest green, exactly the green of the supplier photos — not emerald, not olive, not teal, not black;
- backrest: a separate wide oval / bean-shaped puffy cushion, wider than tall (50 cm wide, 25 cm high), with a rectangular lumbar pad sewn in its centre and piped edges; NO armrests;
- the backrest is carried by a black metal tube that comes out from under the rear of the seat, rises in an inverted U and holds the back of the cushion (visible from the side and from behind);
- seat: a thick DOUBLE-LAYER cushion (two stacked puffy square pads with piped edges), 48 cm wide, 40 cm deep;
- base: one slim matte black gas-lift column, a short black height lever under the seat, a round black tubular footrest ring on a small bracket, a wide flat round matte black disc base (diameter 36 cm);
- seat height adjustable from 63 to 85 cm.

```

## 09

```text
Génère une image : slide 9 du carrousel, infographie « dossier ».
- scène : la MÊME cuisine que la troisième image jointe : îlot blanc avec un épais plan en chêne clair, façades blanches laquées, crédence anthracite, parquet chêne clair à bâtons rompus, suspensions noires, voilages blancs fermés. légèrement floue.
- UN de nos tabourets de trois-quarts face, entier, près de l'îlot : on voit bien la largeur du coussin de dossier ovale. AUCUNE flèche de rotation, aucune main, aucune personne.
- une fine double flèche horizontale noire, juste au-dessus du dossier, va d'un bord à l'autre du coussin de dossier.
- texte, exactement : titre en haut à gauche « Le dos bien calé » ; une annotation avec un point et un trait fin vers la flèche du dossier : « Dossier large de 50 cm ». Aucun autre texte.
- couleur : tissu vert sapin profond EXACTEMENT comme la cover jointe (première image), métal noir mat : pas émeraude, pas olive, pas bleu-vert.

TYPOGRAPHY: titles in a classic serif with sharp serifs (Gloock / Young Serif style), regular weight, each title line about 9 % of the image height; labels in a clean sans serif (DM Sans style), with a small dot on the part and a thin straight line to the word. Black #171717 on light areas, left aligned, at least 6 % margin, no frame, no banner, no shadow. Exact French spelling and accents, no other word.

RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, no brand, no watermark, no stray text. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: soft matte fabric (fine micro-suede look) in deep forest green, exactly the green of the supplier photos — not emerald, not olive, not teal, not black;
- backrest: a separate wide oval / bean-shaped puffy cushion, wider than tall (50 cm wide, 25 cm high), with a rectangular lumbar pad sewn in its centre and piped edges; NO armrests;
- the backrest is carried by a black metal tube that comes out from under the rear of the seat, rises in an inverted U and holds the back of the cushion (visible from the side and from behind);
- seat: a thick DOUBLE-LAYER cushion (two stacked puffy square pads with piped edges), 48 cm wide, 40 cm deep;
- base: one slim matte black gas-lift column, a short black height lever under the seat, a round black tubular footrest ring on a small bracket, a wide flat round matte black disc base (diameter 36 cm);
- seat height adjustable from 63 to 85 cm.

```

## 10

```text
Génère une image : slide 10 du carrousel, planche de cotes.
Deux de nos tabourets sur un fond studio crème uni (#F2F1E7) : l'un vu de face, l'autre de profil strict, même échelle, entiers. Lignes de cote fines et chiffres en gros, lisibles sur un téléphone, UNIQUEMENT ces valeurs (elles viennent de la planche fournisseur jointe en dernier) :
- largeur du dossier : 50 cm (vue de face)
- largeur d'assise : 48 cm (vue de face)
- profondeur d'assise : 40 cm (vue de profil)
- hauteur du coussin de dossier : 25 cm (vue de profil)
- hauteur d'assise : 63 à 85 cm (verticale, du sol au-dessus de l'assise)
- socle : Ø 36 cm
Titre en haut à gauche : « Toutes les cotes ». Aucun autre chiffre, aucun autre mot.
couleur : tissu vert sapin profond EXACTEMENT comme la cover jointe (première image), métal noir mat : pas émeraude, pas olive, pas bleu-vert.

TYPOGRAPHY: titles in a classic serif with sharp serifs (Gloock / Young Serif style), regular weight, each title line about 9 % of the image height; labels in a clean sans serif (DM Sans style), with a small dot on the part and a thin straight line to the word. Black #171717 on light areas, left aligned, at least 6 % margin, no frame, no banner, no shadow. Exact French spelling and accents, no other word.

Carré 1:1. Aucun logo, aucun filigrane.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: soft matte fabric (fine micro-suede look) in deep forest green, exactly the green of the supplier photos — not emerald, not olive, not teal, not black;
- backrest: a separate wide oval / bean-shaped puffy cushion, wider than tall (50 cm wide, 25 cm high), with a rectangular lumbar pad sewn in its centre and piped edges; NO armrests;
- the backrest is carried by a black metal tube that comes out from under the rear of the seat, rises in an inverted U and holds the back of the cushion (visible from the side and from behind);
- seat: a thick DOUBLE-LAYER cushion (two stacked puffy square pads with piped edges), 48 cm wide, 40 cm deep;
- base: one slim matte black gas-lift column, a short black height lever under the seat, a round black tubular footrest ring on a small bracket, a wide flat round matte black disc base (diameter 36 cm);
- seat height adjustable from 63 to 85 cm.

```

## 10b

```text
Génère une image : refais la slide 10 (planche de cotes) EXACTEMENT dans le style de la quatrième image jointe (une autre planche de cotes validée) : seulement le titre « Toutes les cotes » et des NOMBRES avec « cm » au bout de lignes de cote fines. AUCUN libellé en mots (pas de « Largeur », « Hauteur », « Profondeur », « Socle »…), aucun autre mot.

Deux de nos tabourets sur un fond studio crème uni (#F2F1E7) : l'un vu de face, l'autre de profil strict, même échelle, entiers. Lignes de cote fines et chiffres en gros, lisibles sur un téléphone, UNIQUEMENT ces valeurs (elles viennent de la planche fournisseur jointe en dernier) :
- largeur du dossier : 50 cm (vue de face)
- largeur d'assise : 48 cm (vue de face)
- profondeur d'assise : 40 cm (vue de profil)
- hauteur du coussin de dossier : 25 cm (vue de profil)
- hauteur d'assise : 63 à 85 cm (verticale, du sol au-dessus de l'assise)
- socle : Ø 36 cm
Titre en haut à gauche : « Toutes les cotes ». Aucun autre chiffre, aucun autre mot.
couleur : tissu vert sapin profond EXACTEMENT comme la cover jointe (première image), métal noir mat : pas émeraude, pas olive, pas bleu-vert.

TYPOGRAPHY: titles in a classic serif with sharp serifs (Gloock / Young Serif style), regular weight, each title line about 9 % of the image height; labels in a clean sans serif (DM Sans style), with a small dot on the part and a thin straight line to the word. Black #171717 on light areas, left aligned, at least 6 % margin, no frame, no banner, no shadow. Exact French spelling and accents, no other word.

Carré 1:1. Aucun logo, aucun filigrane.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: soft matte fabric (fine micro-suede look) in deep forest green, exactly the green of the supplier photos — not emerald, not olive, not teal, not black;
- backrest: a separate wide oval / bean-shaped puffy cushion, wider than tall (50 cm wide, 25 cm high), with a rectangular lumbar pad sewn in its centre and piped edges; NO armrests;
- the backrest is carried by a black metal tube that comes out from under the rear of the seat, rises in an inverted U and holds the back of the cushion (visible from the side and from behind);
- seat: a thick DOUBLE-LAYER cushion (two stacked puffy square pads with piped edges), 48 cm wide, 40 cm deep;
- base: one slim matte black gas-lift column, a short black height lever under the seat, a round black tubular footrest ring on a small bracket, a wide flat round matte black disc base (diameter 36 cm);
- seat height adjustable from 63 to 85 cm.

```

## 11

```text
Génère une image : reprends EXACTEMENT la troisième image jointe (la cuisine, la carte d'avis au centre, un tabouret à gauche, un à droite). Ne change RIEN à la photo ni à la carte : même cadrage, même cuisine, même lumière, même carte crème, mêmes 5 étoiles jaune or, même citation mot pour mot, même trait, même nom « Chirine D. », même petite ligne grise « Avis sur le tabouret en velours marron ».
Remplace SEULEMENT les 2 tabourets en tissu gris clair par 2 des nôtres (première et deuxième images jointes), à la même place et à la même taille, chacun tourné d'environ 20° vers le centre, entiers du haut du dossier au socle. La carte ne touche ni ne cache aucun tabouret.
Texte de la carte, à reproduire exactement :
« Vraiment très doux et couleur identique aux photos. […] la qualité est là ! très satisfaite ! »
Chirine D.
Avis sur le tabouret en velours marron
Orthographe française exacte avec tous les accents. Aucun autre mot, aucun badge, aucune icône. Real photograph, slight grain. Square 1:1.

THE STOOL MUST BE EXACTLY THE ONE OF THE ATTACHED SUPPLIER PHOTOS — copy its shape, do not invent:
- upholstery: soft matte fabric (fine micro-suede look) in deep forest green, exactly the green of the supplier photos — not emerald, not olive, not teal, not black;
- backrest: a separate wide oval / bean-shaped puffy cushion, wider than tall (50 cm wide, 25 cm high), with a rectangular lumbar pad sewn in its centre and piped edges; NO armrests;
- the backrest is carried by a black metal tube that comes out from under the rear of the seat, rises in an inverted U and holds the back of the cushion (visible from the side and from behind);
- seat: a thick DOUBLE-LAYER cushion (two stacked puffy square pads with piped edges), 48 cm wide, 40 cm deep;
- base: one slim matte black gas-lift column, a short black height lever under the seat, a round black tubular footrest ring on a small bracket, a wide flat round matte black disc base (diameter 36 cm);
- seat height adjustable from 63 to 85 cm.
```

