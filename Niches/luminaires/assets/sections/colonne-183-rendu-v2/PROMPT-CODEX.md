# Brief Codex — Colonne 183 : « Le rendu chez vous », v2

> Produit AliExpress `1005009580354246`. Fiche Shopify : `colonne-183-lampadaire-led-variation`.
> Remplace les 4 images de rendu de `Niches/luminaires/assets/sections/colonne-183-rendu-et-installation-v1/`. Les 3 images d'installation de cette série **restent en place**, on n'y touche pas.

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain` (niche luminaires, marque Estrora, marché France).

## POURQUOI ON REFAIT

Verdict de Raji du 2026-09-15 sur la v1 : **« tu as trop déformé le produit et tu ne l'as pas assez valorisé »**. Les quatre images sont des plans de pièce entière où le lampadaire fait 10 % de la hauteur, perdu contre une fenêtre ; sa géométrie change d'une image à l'autre — bras plus ou moins long, tête plus ou moins grande, base qui disparaît.

Trois défauts à corriger, dans cet ordre :

1. **La géométrie dérive.** Elle doit être identique d'une image à l'autre et identique aux photos fournisseur.
2. **Le produit est trop petit et trop loin.** Il doit devenir le sujet.
3. **Toutes les images montrent une fenêtre sur l'extérieur.** Interdit depuis le 2026-09-15.

## OBJECTIF

Produire **4 images carrées 1254 × 1254 px** dans `Niches/luminaires/assets/sections/colonne-183-rendu-v2/`, nommées :

```
rendu-01-<slug>.png
rendu-02-<slug>.png
rendu-03-<slug>.png
rendu-04-<slug>.png
```

Plus un `alts.json` au format de la v1.

## ÉTAPE 1 — LIRE AVANT TOUT

- `Niches/luminaires/refs/ae-1005009580354246/galerie/` et `description/` — **le verrou produit**
- `Niches/luminaires/assets/sections/colonne-183-rendu-et-installation-v1/` — ce qu'on remplace, et son `RECHERCHE-DECORS.md` : ses 4 logements sont **brûlés**
- `Niches/luminaires/assets/carrousels/colonne-183-v1/RECHERCHE-DECORS.md` — les 8 décors du carrousel, **interdits**
- `Niches/luminaires/assets/carrousels/colonne-183-v2/` — les 4 décors du carrousel neuf, **interdits aussi**
- `raw/decors-reels/projection/` — photos réelles déjà qualifiées
- `wiki/concepts/decors-reels-generation-images-produit.md`
- `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT).md` — **§ 13**

## LE VERROU DE GÉOMÉTRIE — le point qui a raté

Référence à joindre à **chaque** génération : une vue frontale nette du fournisseur (`galerie/01`, `galerie/02`) plus le schéma coté `description/07`.

La silhouette, invariable :

- **base ronde noire**, plate et fine, posée au sol : **Ø 25 cm, 3,5 cm d'épaisseur** ;
- **mât noir droit**, section constante, **183 cm** du sol au sommet ;
- en haut, un **col de cygne** : le mât se courbe une seule fois, vers l'avant, en un S serré — jamais deux courbes, jamais un bras droit, jamais une potence ;
- au bout, une **tête plate ovale**, fine, comme un galet aplati, montée sur une rotule visible ;
- **noir mat intégral**, aucune pièce chromée, aucun laiton, aucun bois.

Repères d'échelle à vérifier sur chaque rendu : à 183 cm, le sommet du mât passe **loin au-dessus d'un dossier de canapé** (≈ 80 cm) et arrive **juste en dessous d'un linteau de porte** (≈ 200 cm). La base est franchement posée au sol, elle ne flotte jamais.

Rejeter la génération si : la tête est ronde au lieu d'ovale, le col de cygne devient un bras droit ou une double courbe, la base est carrée ou épaisse, le mât s'épaissit vers le bas, ou le lampadaire fait visiblement moins de 1,50 m ou plus de 2,20 m.

## VALORISER — le cadrage

- **Le produit est le sujet, la pièce est le contexte.** Caméra à **1,5 à 2,5 m du lampadaire**.
- **Le lampadaire occupe 70 à 90 % de la hauteur de l'image**, du sol à la tête. Il est **entier dans le cadre** : base comprise, tête comprise.
- Il est posé **au premier plan ou au premier tiers**, pas au fond de la pièce.
- Le décor entre **par fragments** : un angle de canapé, un coin de bureau, un bout de tête de lit, un pan de mur. On ne cherche jamais à faire tenir la pièce entière.
- Mise au point **sur la tête et le col de cygne** ; le fond peut partir en profondeur de champ courte.
- **Le lampadaire est allumé** dans les quatre images, halo visible et cohérent — c'est ce qui le valorise.
- La lumière du lampadaire doit être **la source dominante de la scène**. Une pièce en plein jour écrase le produit : viser la fin de journée ou le soir, lumière d'ambiance basse autour.

## LES QUATRE SCÈNES

Régime **PROJECTION** — logement français ordinaire, en plus soigné : T2, T3, maison de lotissement. Plinthes, interrupteurs, prises, parquet stratifié ou carrelage courant, mobilier de grande surface sans marque, **un** objet du quotidien laissé en place. Test : « une famille au salaire médian vit-elle ici ? »

Quatre logements différents, et deux positions de tête — c'est l'argument du produit :

| # | Scène | Tête |
|---|---|---|
| `01` | angle de canapé, salon de T3 | **vers le haut**, halo large sur le plafond, la pièce éclairée par rebond |
| `02` | coin lecture, fauteuil et petite table | **vers le bas**, cône net sur l'assise et le livre |
| `03` | coin bureau dans une pièce de vie | **vers le bas**, faisceau sur le plan de travail |
| `04` | chambre, à côté d'un lit fait | **vers le haut**, lumière douce, ambiance du soir |

**La pièce doit être habillée.** Salon : coussins, plaid sur l'accoudoir, tapis, une tasse. Coin lecture : livre ouvert, plaid. Bureau : carnet, tasse, plante. Chambre : lit fait, drap tendu, couette qui retombe des deux côtés, 2 à 4 oreillers. Un objet oublié fait vrai, cinq font négligé.

**Un seul lampadaire par image.**

> [!danger] Jamais d'extérieur — § 13 de la recette
> Aucune fenêtre ouverte sur un dehors, aucune baie vitrée, aucun balcon, jardin, rue, ciel, ni reflet d'extérieur dans un miroir. Une fenêtre dans le cadre est **occultée** — rideau tiré, voilage opaque, volet intérieur, store baissé, verre dépoli — et rien ne se distingue derrière. Les quatre images de la v1 péchaient toutes par là.

## RECHERCHE DÉCORS

NE CHERCHE JAMAIS LE PRODUIT SUR GOOGLE IMAGES. Cherche **la pièce**. Sources : **PAP** (`pap.fr`, annonces meublées), **Houzz France**, **Airbnb**, Côté Maison.

Lance obligatoirement :

```
python3 _Scripts/decors_utilises.py luminaires --exclure
```

Aucun décor déjà brûlé ne revient, ni le même logement vu d'un autre angle. Télécharge chaque photo retenue dans `raw/decors-reels/projection/`, nommée `colonne-183-v2--<slug>.jpg`.

## CONTRAINTES NON NÉGOCIABLES

- Géométrie identique aux photos fournisseur sur les quatre images, et identique **entre elles**.
- Cotes sourcées : 183 cm, base Ø 25 cm, tige 3,5 cm. Aucune valeur affichée sur l'image, aucune valeur inventée.
- Aucune personne, **aucune main**, aucun visage d'homme, aucune femme, aucune télécommande.
- Aucun texte, logo, filigrane, prix, avis. Cinq photos fournisseur portent du texte allemand gravé — n'en reprendre aucun.
- Aucun extérieur visible.

## QC PUIS LIVRAISON

```
sips -g pixelWidth -g pixelHeight Niches/luminaires/assets/sections/colonne-183-rendu-v2/*.png
md5 -q Niches/luminaires/assets/sections/colonne-183-rendu-v2/*.png | sort | uniq -d
python3 _Scripts/decors_utilises.py luminaires
```

Ouvre chaque fichier en taille réelle :

- [ ] quatre PNG carrés 1254 × 1254, hashes uniques
- [ ] **même silhouette sur les quatre** : base ronde plate, mât droit, col de cygne simple, tête plate ovale
- [ ] lampadaire entier dans le cadre, **70 à 90 % de la hauteur**
- [ ] allumé sur les quatre, lumière dominante de la scène
- [ ] tête en haut sur `01` et `04`, en bas sur `02` et `03`
- [ ] quatre logements distincts, aucun décor déjà brûlé
- [ ] pièces habillées, un objet du quotidien
- [ ] aucun extérieur visible
- [ ] aucune personne, main, texte, logo, télécommande

Écris `README.md`, `RECHERCHE-DECORS.md`, `PROMPTS.md` et `alts.json`, puis enrichis `wiki/concepts/decors-reels-generation-images-produit.md` d'un retour de passe daté — note explicitement ce qui a fait dériver la géométrie sur la v1.

**Ne touche pas à Shopify.**
