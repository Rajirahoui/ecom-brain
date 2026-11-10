# Brief Codex — Colonne 183 : « Le rendu chez vous », v3

> Produit AliExpress `1005009580354246`. Fiche Shopify : `colonne-183-lampadaire-led-variation`.
> Remplace les 4 images de la section « Le rendu, chez vous » actuellement en ligne (celles de `Niches/luminaires/assets/sections/colonne-183-rendu-et-installation-v1/rendu-*.png`). La v2 locale (`colonne-183-rendu-v2/`) n'a jamais été publiée et n'est pas reprise.
> Les 3 images d'installation restent en place : on n'y touche pas.

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain` (niche luminaires, marque Estrora, marché France). Va jusqu'au bout sans poser de question : toutes les décisions sont dans ce fichier.

## POURQUOI ON REFAIT

Verdict de Raji du 2026-09-27 : **« le lampadaire n'est pas comme sur les photos du carrousel »**. Il veut le lampadaire **exactement comme dans le carrousel**, mis en avant comme dans le carrousel, dans de beaux décors proches de ceux du carrousel mais différents, pour que le client se projette.

Le défaut, constaté en comparant les images côte à côte :

- **v1 (en ligne)** : lampadaire minuscule dans des pièces entières, mât qui se courbe lui-même en crosse, **pas de boule au sommet**, petite tête.
- **v2 (brouillon)** : lampadaire plus grand, mais même défaut de forme — le mât se prolonge en col de cygne, **pas de boule**, tête en **coupelle creuse**.

La cause est écrite : le brief v2 décrivait le produit de travers (« le mât se courbe une seule fois, vers l'avant »). **Le mât ne se courbe pas.** Il monte droit jusqu'à une boule ; c'est un bras séparé qui part sur le côté.

## OBJECTIF

Produire **4 images carrées 1254 × 1254 px** dans `Niches/luminaires/assets/sections/colonne-183-rendu-v3/`, nommées :

```
rendu-01-<slug>.png
rendu-02-<slug>.png
rendu-03-<slug>.png
rendu-04-<slug>.png
```

Plus `alts.json`, `README.md`, `RECHERCHE-DECORS.md` et `PROMPTS.md` dans le même dossier.

## ÉTAPE 1 — LIRE AVANT TOUT

- **Le verrou produit, ce sont les images du carrousel en ligne** (Raji les a validées) :
  - `Niches/luminaires/assets/carrousels/colonne-183-v1/01-cover-fond-blanc.png` — silhouette complète et proportions ;
  - `Niches/luminaires/assets/carrousels/colonne-183-v2/07-macro-tete-retournee.png` — boule, bras en S, charnière, disque et son liseré noir ;
  - `Niches/luminaires/assets/carrousels/colonne-183-v2/02-paris-eden-tete-haut.png` — la position **tête en haut** ;
  - `Niches/luminaires/assets/carrousels/colonne-183-v2/03-paris-atelier-tete-bas.png` — la position **tête en bas**.
- Photos fournisseur pour recouper : `Niches/luminaires/refs/ae-1005009580354246/galerie/03.jpg` (vue de gauche, tête très inclinée) et `description/07.jpg` (profil, charnière, cotes).
- Les décors déjà pris, **tous interdits** : `Niches/luminaires/assets/carrousels/colonne-183-v1/RECHERCHE-DECORS.md`, `Niches/luminaires/assets/carrousels/colonne-183-v2/RECHERCHE-DECORS.md`, `Niches/luminaires/assets/sections/colonne-183-rendu-et-installation-v1/RECHERCHE-DECORS.md`, `Niches/luminaires/assets/sections/colonne-183-rendu-v2/RECHERCHE-DECORS.md`.
- `raw/decors-reels/` (`vitrine/` et `projection/`) — photos réelles déjà en banque.
- `wiki/concepts/decors-reels-generation-images-produit.md` — en particulier les trois retours de passe Colonne 183 du 2026-09-15.
- `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md` — **§ 13**.

## LE VERROU PRODUIT — le lampadaire du carrousel, rien d'autre

Joindre à **chaque** génération : `01-cover-fond-blanc.png` + `07-macro-tete-retournee.png` + l'image d'orientation (`02-paris-eden-tete-haut.png` pour une tête en haut, `03-paris-atelier-tete-bas.png` pour une tête en bas). Dans ces deux dernières, **on copie la lampe seule** — forme, taille par rapport aux meubles, orientation du disque — **jamais la pièce**, le mobilier, les couleurs ni le mur.

Dès que la première image est bonne, la joindre aussi aux trois suivantes, **pour la lampe seulement**.

La silhouette, de bas en haut :

1. **Embase** ronde, noire, plate et fine, posée franchement au sol (Ø 25 cm, 3,5 cm d'épaisseur). Le câble noir sort au ras du sol.
2. **Mât** noir mat, fin, parfaitement droit et vertical, même section du bas au haut.
3. **Une petite boule noire coiffe le sommet du mât.** Le mât s'arrête sur cette boule : il ne se courbe jamais.
4. **Un bras séparé**, tube noir fin, part **du flanc du mât, juste sous la boule**, monte en **un seul S** vers l'extérieur, puis finit par un court segment droit jusqu'à une **petite charnière**.
5. **La tête** est un **grand disque plat et rond** — il paraît ovale en perspective — environ **1,3 fois la largeur de l'embase**, très fin, cerclé d'un **liseré noir**, face diffusante **blanche opale**. Il est tenu par son bord, sur la charnière. Ce n'est ni une coupelle, ni un cône, ni un dôme, ni un anneau.
6. Tout est noir mat, sauf la face blanche du disque. Aucun chrome, aucun laiton, aucun bois.
7. **Un seul lampadaire par image**, posé au sol, jamais fixé au mur.

À 183 cm, la tête passe **loin au-dessus d'un dossier de canapé ou de fauteuil** et reste **sous la hauteur d'un linteau de porte**.

**Rejeter la génération si** : pas de boule au sommet · le mât se plie pour devenir le bras · bras droit, en double courbe ou trop long · tête petite, creuse, bombée, conique ou épaisse · embase carrée, épaisse ou cachée · lampe chromée, dorée ou blanche · deux lampadaires.

### Les deux positions, comme dans le carrousel

- **Tête en haut** (`02-paris-eden-tete-haut.png`) : disque incliné en diagonale, **face lumineuse tournée vers le plafond**. Halo chaud sur le haut du mur **et** sur le plafond, la pièce éclairée par rebond. Un mur chaud seul ne suffit pas : il faut voir une bande de plafond éclairée.
- **Tête en bas** (`03-paris-atelier-tete-bas.png`) : disque rabattu au-dessus de l'assise ou du plan de travail, **face lumineuse vers le bas**. Faisceau net **sur le livre, le siège, le plateau et le sol** ; le reste de la pièce plus sombre. La lumière doit tomber sur l'usage, pas s'arrêter sur le mur.

Le bras en S et la boule restent lisibles dans les deux positions : d'un coup d'œil, c'est la même lampe, retournée.

## LE CADRAGE — le mettre en avant comme dans le carrousel

- **Le lampadaire est le sujet.** Il est **entier dans le cadre** — embase comprise, disque compris — et occupe **60 à 80 % de la hauteur de l'image**.
- Il est au **premier plan ou au premier tiers**, vu de **trois quarts**, de sorte que **la boule, le bras en S et le disque se lisent ensemble**. Caméra à hauteur d'homme debout, légèrement plus bas, focale normale : pas de grand-angle qui déforme.
- La pièce se voit assez pour qu'on s'y projette : l'assise ou le lit, un pan de mur, et une bande de plafond pour les têtes en haut. On ne cherche pas à faire tenir toute la pièce.
- **Lampadaire allumé** sur les quatre images, et **source dominante** de la scène : fin de journée ou soirée, ambiance basse autour. Aucune autre lampe allumée dans le champ ; retirer les lampadaires, suspensions et appliques de la photo de départ s'ils rivalisent.
- Même traitement photographique que le carrousel : lumière chaude et douce, matières lisibles, netteté sur la tête et le bras.

## LES DÉCORS — beaux, proches du carrousel, jamais les mêmes

Décision de Raji du 2026-09-27, **pour cette section** : des **beaux décors, qui se rapprochent de ceux du carrousel**, mais **pas les mêmes**, **pour que le client se projette**.

Donc :

- **Le même niveau et la même atmosphère que le carrousel** : de vrais beaux logements habités, photographiés par des professionnels. Murs crème ou blanc chaud, moulures ou poutres, parquet en chêne ou en point de Hongrie, lin, bouclette, velours, bois chaud, rideaux, quelques livres, plantes en pot, lumière chaude du soir.
- **Mais ce doit rester un logement** où une famille aisée vit vraiment. **Refusés** : villa d'architecte, hôtel, showroom, loft géant, double hauteur, piscine, pièce vide de magazine.
- **Pas les mêmes lieux que le carrousel** : aucun des douze décors du carrousel (parisien noyer bouclette, seventies okoumé, campagne de Bièvres, Saint-Tropez zellige, art déco des Ternes, rive gauche minéral, Provence mid-century, art nouveau bleu nuit, loft romain menthe, Eden parisien bleu et olive, duplex parisien à rideau, salon montréalais ocre), ni les huit des rendus v1 et v2, ni rien de ce que sort `decors_utilises.py`. Pas non plus la même association de couleurs qu'une image du carrousel.
- **Varier les villes** : « parisien », « noyer », « chambre » et « bureau » sont déjà trop repris dans la niche. Chercher de préférence hors de Paris — Lyon, Bordeaux, Nantes, Lille, Marseille, Toulouse, Annecy, maison de famille en province — **quatre logements différents, quatre villes différentes**.

### Les quatre scènes

| # | Scène | Tête | Rôle |
|---|---|---|---|
| `01` | salon, à l'angle d'un canapé | **en haut** | image large de la section : la plus belle des quatre |
| `02` | coin lecture, fauteuil et livre ouvert | **en bas** | faisceau net sur l'assise et le livre |
| `03` | chambre, à côté d'un lit fait | **en haut** | ambiance douce du soir, halo au plafond |
| `04` | coin bureau ou bibliothèque dans une pièce de vie | **en bas** | faisceau sur le plan de travail |

**Chaque pièce est habillée.** Salon : coussins, plaid sur l'accoudoir, tapis, une tasse ou un livre. Coin lecture : livre ouvert, plaid, petite table. Chambre : lit fait, drap tendu, couette qui retombe des deux côtés, 2 à 4 oreillers, plaid en pied de lit, un livre sur le chevet. Bureau : carnet, stylo, tasse, une plante. Un objet oublié fait vrai, cinq font négligé.

> [!danger] Jamais d'extérieur — § 13 de la recette
> À coller dans chaque prompt :
> ```text
> Interior only. No window showing the outside, no glazed door, no balcony,
> no terrace, no garden, no street, no landscape, no sky. Any window in frame
> is fully covered — closed curtain, opaque sheer, interior shutter, lowered
> blind or frosted glass — and nothing is visible through it. Daylight may
> enter as an off-frame source only. No exterior reflected in any mirror.
> ```

## ÉTAPE 2 — RECHERCHE DÉCORS

NE CHERCHE JAMAIS LE PRODUIT SUR GOOGLE IMAGES. Les visuels des concurrents sont eux-mêmes générés par IA. Cherche **la pièce**, en français et en anglais : « salon appartement ancien Lyon », « coin lecture maison de famille », « chambre appartement bordelais pierre », « bibliothèque salon appartement Nantes »…

Sources : **AD Magazine France** (visites d'appartements et de maisons), **Côté Maison** (visites privées), **Elle Décoration**, **Marie Claire Maison**, **Houzz France** (projets de rénovation haut de gamme). Écarte tout résultat venant d'une fiche produit ou d'un site de luminaires.

Lance d'abord, obligatoirement :

```
python3 _Scripts/decors_utilises.py luminaires --exclure
```

Aucun décor listé ne revient, ni le même logement vu d'une autre pièce.

Pour chaque décor retenu : l'URL de l'article, l'URL de la photo réelle, et des relevés vérifiables — matériaux des murs, du sol et du mobilier, palette, source et heure de la lumière, où le lampadaire se pose. Écris-le dans `RECHERCHE-DECORS.md`, avec le test « un client français se dit-il : ça pourrait être chez moi ? ». **Sans URL de photo réelle, le décor ne compte pas.**

Télécharge chaque photo retenue dans `raw/decors-reels/vitrine/`, nommée `colonne-183-v3--<slug>.jpg`. On ne l'édite pas, on ne la republie pas.

À la génération, la photo réelle est la **base** : tu occupes la pièce, tu ne l'inventes pas. Architecture, matières et lumière restent celles de la photo de départ ; fenêtres occultées, lampes concurrentes retirées, pièce habillée.

## CONTRAINTES NON NÉGOCIABLES

- Silhouette identique au carrousel sur les quatre images, et identique **entre elles**.
- Aucune personne, **aucune main**, aucun visage, aucune femme, aucune silhouette.
- Aucun texte, logo, filigrane, prix, avis, chiffre ni cote sur l'image.
- Aucune télécommande visible.
- Aucun extérieur visible.
- Un seul lampadaire, et c'est la seule lampe allumée.

## QC PUIS LIVRAISON

```
sips -g pixelWidth -g pixelHeight Niches/luminaires/assets/sections/colonne-183-rendu-v3/*.png
md5 -q Niches/luminaires/assets/sections/colonne-183-rendu-v3/*.png | sort | uniq -d
python3 _Scripts/decors_utilises.py luminaires
```

Ouvre chaque image en taille réelle **à côté de `01-cover-fond-blanc.png`** :

- [ ] quatre PNG carrés 1254 × 1254, hashes uniques
- [ ] **boule au sommet du mât** sur les quatre
- [ ] **bras séparé en un seul S**, parti du flanc du mât sous la boule, charnière visible
- [ ] **grand disque plat** à liseré noir, face blanche — ni coupelle ni cône
- [ ] embase ronde plate au sol, câble au ras du sol
- [ ] lampadaire entier, **60 à 80 % de la hauteur**, vu de trois quarts
- [ ] tête en haut sur `01` et `03` avec **plafond éclairé** ; tête en bas sur `02` et `04` avec **faisceau sur l'usage**
- [ ] allumé sur les quatre, seule lampe allumée, source dominante
- [ ] quatre logements distincts dans quatre villes, aucun décor déjà pris, ambiance proche du carrousel
- [ ] pièces habillées, un objet du quotidien
- [ ] aucun extérieur visible
- [ ] aucune personne, main, texte, logo, télécommande

Une image qui rate un point est régénérée, pas justifiée.

Écris ensuite :

- `alts.json`, un texte alternatif par fichier, au format de `Niches/luminaires/assets/sections/colonne-183-rendu-v2/alts.json` (« Lampadaire Colonne 183 noir allumé… », position de la tête, pièce ; jamais le mot « fenêtre ») ;
- `README.md` (tableau des 4 fichiers, verrou appliqué, QC coché) ;
- `RECHERCHE-DECORS.md` et `PROMPTS.md` (prompts exacts et corrections) ;
- dans `wiki/concepts/decors-reels-generation-images-produit.md`, un « Retour de passe — Colonne 183, « Le rendu chez vous » v3 (2026-09-27) » et la ligne `colonne-183-rendu-v3` dans le tableau des passes. Note explicitement que **le verrou sur les images du carrousel** (et non plus sur une description verbale) est ce qui a été changé, et si ça a suffi.

**Ne touche pas à Shopify. Ne modifie aucun autre fichier.**
