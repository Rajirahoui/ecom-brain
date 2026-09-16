# Brief Codex — Colonne 183 : la tête bascule, et la couleur se règle

> Produit AliExpress `1005009580354246`, aspiré dans `Niches/luminaires/refs/ae-1005009580354246/`.
> Fiche Estrora : « Colonne 183 — Lampadaire LED à variation, 183 cm », handle `colonne-183-lampadaire-led-variation`, **ACTIVE**, 10 visuels.
> Série existante : `Niches/luminaires/assets/carrousels/colonne-183-v1/`. **On n'y touche pas.** Ces 6 images viennent en plus.

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain` (niche luminaires, marque Estrora, marché France).

## LE PROBLÈME À CORRIGER

Constat de Raji du 2026-09-15 : **dans les 8 décors en ligne, la tête est toujours rabattue vers le bas.** Le produit sait faire l'inverse — éclairer le plafond — et la fiche le dit, mais aucune image ne le montre. On perd l'argument principal du produit.

## OBJECTIF

Produire **6 images carrées 1254 × 1254 px** dans `Niches/luminaires/assets/carrousels/colonne-183-v2/` :

| # | Rôle | Fichier |
|---|---|---|
| `01` | lifestyle, tête **vers le haut**, lumière indirecte au plafond | `01-<slug>-tete-haut.png` |
| `02` | lifestyle, tête **vers le haut**, autre décor | `02-<slug>-tete-haut.png` |
| `03` | lifestyle, tête **vers le bas**, liseuse au-dessus d'un fauteuil | `03-<slug>-tete-bas.png` |
| `04` | lifestyle, tête **vers le bas**, autre décor | `04-<slug>-tete-bas.png` |
| `05` | **démonstration de la bascule 180° et de la rotation 350°** | `05-bascule-180-rotation-350.png` |
| `06` | **températures de couleur à la télécommande** | `06-temperatures-telecommande.png` |

## LE PRODUIT — verrous

Référence : `refs/ae-1005009580354246/galerie/` et `description/`.

- Mât **noir**, fin, droit ; **base ronde noire** posée au sol, plate.
- **Tête plate ovale** au bout d'un bras court coudé, pas un abat-jour, pas un cône.
- Cotes sourcées : **hauteur 183 cm**, **base Ø 25 cm**, **épaisseur de base 3,5 cm** (`description/07`).
- Le mât est un **lampadaire posé au sol** : jamais fixé au mur, jamais suspendu.
- **Un seul exemplaire par scène.**
- L'échelle se lit sur le mobilier : à 183 cm, la tête arrive **au-dessus d'un dossier de canapé**, à hauteur d'épaule d'un adulte debout.

### Ce que le fournisseur garantit, et rien de plus

| Fonction | Valeur | Source |
|---|---|---|
| Bascule de la tête | **180°**, vers le haut et vers le bas | `galerie/04`, `description/01`, `description/07` |
| Rotation | **350°** | mêmes images |
| Températures | **2700 K · 4000 K · 5500 K · 6500 K** | `galerie/06`, `description/06` |
| Variation | **5 % · 25 % · 50 % · 75 % · 100 %** | mêmes images |
| Télécommande | portée **15 m** | `description/04` |

**Interdit** : toute autre valeur, toute durée de vie, tout lumen ou watt affiché sur une image, toute minuterie — ce sont des points que la fiche signale comme non documentés.

## LES QUATRE LIFESTYLE — 01 à 04

**Deux tête en haut, deux tête en bas.** C'est le cœur de la demande.

- **Tête vers le haut** : la tête est basculée à l'horizontale ou légèrement au-delà, **face lumineuse tournée vers le plafond**. On doit voir **le halo large sur le plafond** et la pièce éclairée par ce rebond — lumière douce, sans ombre dure. Placer le lampadaire près d'un mur ou dans un angle pour que le rebond se lise.
- **Tête vers le bas** : la tête est rabattue au-dessus d'un fauteuil, d'un bout de canapé ou d'une table d'appoint, **cône de lumière net sur le siège et le sol**, le reste de la pièce plus sombre. C'est la position liseuse.

Le bras coudé doit rester **lisible dans les deux cas** : on doit comprendre d'un coup d'œil que c'est la même lampe, retournée.

### Décors

Quatre familles neuves. Les huit de la série v1 sont **interdites** : parisien noyer, seventies okoumé, campagne de Bièvres, Saint-Tropez zellige, art déco des Ternes, rive gauche minéral, Provence mid-century, art nouveau bleu nuit.

Niveau de gamme : **le même que la v1** — intérieurs soignés, matières nobles, photographie d'architecture. Le décor n'est jamais inventé : il part d'une photographie d'un lieu réellement construit.

> [!danger] Jamais d'extérieur — § 13 de la recette
> Aucune fenêtre ouverte sur un dehors, aucune baie vitrée sur un paysage, aucun balcon, jardin, rue, ciel, ni reflet d'extérieur dans un miroir. Une fenêtre dans le cadre est occultée — rideau tiré, voilage opaque, volet, store, verre dépoli — et rien ne se distingue derrière.

Sources : **AD Magazine France**, **Houzz France**, **ArchDaily**, **Ideat**. Cherche la pièce, jamais le produit.

Lance obligatoirement :

```
python3 _Scripts/decors_utilises.py luminaires --exclure
```

Aucun décor déjà brûlé dans la niche ne revient. Télécharge chaque photo retenue dans `raw/decors-reels/vitrine/`, nommée `colonne-183-v2--<slug>.jpg`.

**Aucun texte sur ces quatre images.**

## IMAGE 05 — LA BASCULE 180° ET LA ROTATION 350°

Une planche technique, pas une scène.

- **fond studio ivoire ou blanc pur**, aucune pièce, aucun meuble, aucun extérieur ;
- **le haut du lampadaire seulement** — bras coudé et tête, le mât coupé en bas du cadre ; on n'a pas besoin des 183 cm ici ;
- **trois positions de la tête superposées sur le même bras** : tournée vers le haut, à plat, tournée vers le bas. La position centrale en plein, les deux extrêmes en teinte plus claire, comme un schéma de mouvement ;
- **un arc de cercle fléché** qui relie les trois positions, coté `180°` ;
- **une seconde vignette**, en bas à droite, cadre séparé : la tête vue de dessus avec un **arc fléché horizontal** coté `350°` ;
- **deux libellés courts**, serif à empattements francs, brun d'encre : `Bascule 180°, du plafond au sol` et `Rotation 350°` ;
- rien d'autre : aucun logo, aucune marque, aucune autre cote.

## IMAGE 06 — LES TEMPÉRATURES À LA TÉLÉCOMMANDE

- **fond studio ivoire ou blanc pur**, aucune pièce, aucun extérieur ;
- **quatre fois la même tête**, en ligne ou en grille de deux par deux, chacune allumée dans une température différente ; le halo projeté sous chaque tête porte visiblement la teinte ;
- sous chaque tête, sa valeur, dans cet ordre du chaud au froid : `2700 K` · `4000 K` · `5500 K` · `6500 K` ;
- **la télécommande noire du fournisseur** posée au premier plan, reconnaissable — voir `galerie/02` et `description/04` ; elle est **tenue par personne**, posée seule ;
- **un libellé** en haut, serif à empattements francs, brun d'encre : `Quatre blancs, à la télécommande` ;
- rien d'autre : aucun pourcentage, aucun watt, aucun lumen, aucune portée, aucun logo.

Le dégradé doit se lire **du jaune chaud au blanc bleuté**, franchement, sinon la slide ne sert à rien.

## CONTRAINTES NON NÉGOCIABLES

- Un seul lampadaire par scène lifestyle ; mât noir, base ronde noire, tête plate ovale.
- Échelle 183 cm crédible par rapport au mobilier.
- Aucune personne, aucun visage d'homme, aucune femme, aucune main — y compris sur la télécommande.
- Aucun extérieur visible, sur aucune des six images.
- Aucune valeur affichée hors de la table ci-dessus.
- Texte autorisé **uniquement** sur `05` et `06`.

## QC PUIS LIVRAISON

```
sips -g pixelWidth -g pixelHeight Niches/luminaires/assets/carrousels/colonne-183-v2/*.png
md5 -q Niches/luminaires/assets/carrousels/colonne-183-v2/*.png | sort | uniq -d
```

- [ ] six PNG carrés 1254 × 1254, hashes uniques
- [ ] `01` et `02` : tête vers le haut, halo visible **au plafond**
- [ ] `03` et `04` : tête vers le bas, cône net sur le siège
- [ ] le bras coudé est lisible sur les quatre
- [ ] `05` : trois positions, arc coté `180°`, vignette `350°`, les deux libellés exacts
- [ ] `06` : quatre teintes nettement différentes, `2700 K` `4000 K` `5500 K` `6500 K`, télécommande posée seule
- [ ] quatre décors neufs, aucun des huit de la v1, aucun déjà brûlé dans la niche
- [ ] aucun extérieur visible
- [ ] aucune personne, main, logo, filigrane
- [ ] aucun watt, lumen, pourcentage ou durée de vie affiché

Écris `README.md`, `RECHERCHE-DECORS.md` et `PROMPTS.md` dans le dossier, puis enrichis `wiki/concepts/decors-reels-generation-images-produit.md` d'un retour de passe daté.

**Ne touche pas à Shopify.**
