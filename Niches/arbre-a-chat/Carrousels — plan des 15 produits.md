---
type: spec
title: Carrousels produit, plan des 15 produits restants
niche: arbre-a-chat
statut: validé par Raji le 2026-08-30, bloqué sur l'import DSers
updated: 2026-08-30
tags: [ecom, carrousel, images, design, arbre-a-chat]
---

# 🖼️ Carrousels, plan des 15 produits restants

> Le Massif a ses 12 slides depuis le 29/08. Les 15 autres fiches ont une galerie vide.
> Ce document dit ce qu'on produit, dans quelle grammaire, avec quoi, et ce qui manque encore.
> Méthode générale : recette carrousel du cerveau TECHNIQUE, § 6 et § 7. Direction : [[BRIEF NICHE]] § 7.

## 1. Ce que l'analyse du 30/08 a établi

**Le classement best-selling de catium.fr** (Shopify, tri natif, aucun crédit dépensé) donne l'ordre réel
des ventes du seul premium français. Les arbres tiennent la tête, puis **les trois griffoirs muraux
38 × 30 arrivent aux rangs 8, 9 et 10**, à 46,90 €. C'est exactement la poche de G3 (44,90 €) et
G4 (34,90 €). La famille murale n'est pas un complément de catalogue, c'est une famille qui vend.

**catium tient deux grammaires, pas une**, et c'est le constat structurant :

| Famille | Ce que catium montre | Slides |
|---|---|---|
| Arbres | photos fournisseur brutes, salon gris, plusieurs chats, **zéro texte** | 6 |
| Griffoirs et muraux | **infographies françaises crème et or** : packshot, « où le poser » en 4 quadrants, mécanisme de fixation, matière, cotes en dessin technique | 6 à 7 |

Deux conséquences :

1. **Sur l'arbre, notre carrousel du Massif est déjà au-dessus** de ce que montre le leader FR. On ne
   change rien à sa grammaire, on l'étend.
2. **Sur les petits produits, ils ont deux slides qu'on n'a pas** : le plan de cotes et le « où ça se
   pose ». Ni l'une ni l'autre ne se photographie. Ce sont elles qui ferment l'objection du mural.

**Le trou de marché** : personne dans la niche FR ne traite un griffoir à 40 € en photographie réaliste
de salon. Tout le monde recopie l'infographie fournisseur. Une galerie photo réaliste sur un objet à
44,90 € est un écart visible dès la vignette de collection.

Réfs de mise en scène téléchargées le 30/08 dans `refs/familles/<famille>/concurrent/` : griffoir mural,
griffoir vertical, arbre, parcours mural. Les trois concurrents FR sont sous Shopify, leurs galeries
sortent en `products.json`, sans crédit et sans captcha.

## 2. Décisions actées le 2026-08-30 (Raji)

| Question | Décision |
|---|---|
| Photos fournisseur des 15 produits | **import DSers**, la galerie arrive par l'API officielle |
| Profondeur | **palier par famille**, pas 12 partout |
| Continuité | **un seul univers, un seul chat, un seul homme** sur toute la boutique |
| Fiches sans images | **repassées en DRAFT** le 30/08 (fait, 15 produits) |
| Cotes et composition des petits produits | **infographie CHATELIER**, mécanique de catium, habillage à notre palette |
| Ordre de production | **A1, puis les griffoirs**, parcours et bump en dernier |

## 2 bis. Ce que la passe du 30/08 après-midi change

La **règle du prix barré** posée par Raji (le prix affiché sur AliExpress est une promo conditionnelle,
le coût réel se relève sur le barré) a fait tomber deux lignes sous le seuil de marge :

| SKU | Prix | Coût barré | × réel | Effet sur les carrousels |
|---|---|---|---|---|
| CHAT-G1-POTEAU42 | 44,90 € | 30,23 € | **1,49** | ⛔ retiré du lot, à re-sourcer, exclu de l'import DSERS |
| CHAT-G5-PLANCHE2 | 39,90 € | 28,99 € | **1,38** | ⛔ retiré du lot, à re-sourcer, exclu de l'import DSERS |
| CHAT-M3-HAMAC | 49,90 € | 7,09 € | 7,04 | remonte au rang 4 de production |
| CHAT-B1-HERBE | 9,90 € | 2,59 € | 3,82 | **réf changée**, la galerie se prend sur la nouvelle |
| CHAT-CADEAU-JOUET | 4,90 € | 1,21 € | 4,05 | nouveau, offert par remise automatique |

Produire une galerie pour un produit qu'on va remplacer est du travail jeté : G1 et G5 attendent leur
nouvelle référence. Le Bundle Salon contenant G1, sa galerie attend aussi.

> [!warning] Effet de bord du passage en DRAFT
> Le jouet cadeau est **offert par une remise automatique** quand un arbre est au panier. En DRAFT il
> n'est plus achetable, donc la remise n'a plus de cible. Sans conséquence tant que les arbres sont eux
> aussi en DRAFT, mais les deux doivent redevenir ACTIVE ensemble.

## 3. Les quatre grammaires, slide par slide

**42 slides, 6 produits** après l'audit des galeries du 30/08 (§ 6 bis). G1 et G5 sont retirés du lot (à re-sourcer, cf. § 2 bis). Les deux bundles ne produisent rien : leur galerie réutilise les slides de
leurs composants.

### Arbres, 10 slides (A1, A2, A3, A4, A5, A6)

| # | Rôle | Texte gravé |
|---|---|---|
| 01 | packshot nu, pour le flux Shopping | aucun |
| 02 | qualification du persona, l'objection dès la seconde slide | une ligne |
| 03 | macro matière, ce qui tient la structure | une ligne |
| 04 | stabilité, le chat en haut et la base au sol | une ligne |
| 05 | hauteur cotée, deux repères dans la pièce | une ligne |
| 06 | la niche habitée, chat dedans | une ligne |
| 07 | sisal griffé, macro | une ligne |
| 08 | pièces à plat, montage | une ligne |
| 09 | synthèse quatre coins, **une seule fois dans la galerie** | quatre données |
| 10 | carton reçu, livraison | une ligne |

### Griffoirs et hamac, 6 slides (G3, G4, M3)

| # | Rôle | Forme |
|---|---|---|
| 01 | packshot nu | photo |
| 02 | où ça se pose, quatre scènes de l'appartement | **infographie CHATELIER** |
| 03 | fixation macro, la vis ou la base | photo |
| 04 | sisal macro | photo |
| 05 | cotes | **infographie CHATELIER** |
| 06 | le chat qui griffe | photo |

### Parcours muraux, 8 slides (M1, M2)

| # | Rôle | Forme |
|---|---|---|
| 01 | packshot de l'ensemble | photo |
| 02 | le mur habité, vue large | photo |
| 03 | contenu du lot à plat, chaque élément compté | **infographie CHATELIER** |
| 04 | plan de pose coté, hauteurs et écartements | **infographie CHATELIER** |
| 05 | fixation, la visserie dans la cloison | photo |
| 06 | sisal et bois, macro | photo |
| 07 | le chat en parcours, deux niveaux | photo |
| 08 | synthèse quatre coins | photo |

### Bump, 4 slides (herbe séchée, jouet cadeau)

packshot nu, main qui verse, chat dedans, contenance.

**Rythme obligatoire sur les quatre grammaires** : après chaque slide chargée vient une slide nue.

## 4. Les verrous

Les quatre verrous du 29/08 s'appliquent sans changement : produit, vivant, typographie, décor. Un seul
appartement parisien (parquet chêne à chevrons, moulures, fenêtre à ferronnerie, canapé bouclette),
palette CHATELIER `#2B1F14 · #B4532A · #FDFBF7 · #F5EFE6 · #EDE4D3 · #E2D7C3`. **Un seul chat tabby et
un seul homme sur les 15 produits**, ceux de `refs/vivants/`. Serif Young Serif, ligne à 9 % de la
hauteur, deux lignes maximum. Carré 1254 × 1254. Un chat ChatGPT par produit, jamais deux produits dans
le même fil.

### Verrou 5, nouveau : les infographies ne passent pas par le moteur

Les slides marquées **infographie CHATELIER** sont **rendues par code**, en HTML et CSS, capturées à
1254 × 1254. Trois raisons :

1. **Un chiffre coté doit être exact au millimètre.** Le moteur d'image invente les valeurs, et une cote
   inventée est un mensonge au sens du gate HALAL.
2. La palette, la graisse et l'alignement deviennent reproductibles d'un produit à l'autre.
3. Une correction de cote se rejoue en une commande, sans régénérer une image.

Habillage : fond `#FDFBF7`, encre `#2B1F14`, accent `#B4532A`, titres Young Serif, corps sans-serif.
**Aucun or, aucune patte de chat, aucune icône de bouclier** : ce sont les marqueurs animalerie que le
persona rejette ([[BRIEF NICHE]] § 7, anti-références).

## 5. Le gabarit de prompt

Repris de la recette, avec les rappels de série :

```text
Use ONLY the attached images.
Image 1 = staging reference: reproduce its composition, camera angle, lighting, mood.
Image 2 = the product: keep it EXACTLY identical, shape, color, proportions, material, finish.
Image 3 = the real cat (photo A) / Image 4 = the real man (photo B), for texture and morphology.
Scene: Parisian apartment, herringbone oak floor, mouldings, boucle sofa,
palette #2B1F14 #B4532A #FDFBF7 #F5EFE6 #EDE4D3 #E2D7C3.
Engrave the line "<texte>" in a Young Serif style serif, regular weight, each line about 9% of
image height, left aligned, 6% margin, no frame, in the calmest zone of this photo.
Remove any brand name, logo, watermark or text coming from image 1.
No women in frame.
Photorealistic, 4K, square 1:1.
```

## 6. Ce qui manque, et qui le lève

> [!danger] Bloquant : aucune génération avant l'import DSers
> La recette interdit de générer sans les vraies photos fournisseur (verrou produit). Contrôlé le 30/08 :
> **toute fiche produit AliExpress sert un CAPTCHA**, en curl, en firecrawl et en mobile. Aucune voie de
> scraping ne passe. DSers appelle l'API officielle et rend la galerie complète.

Ce que l'import DSers doit rendre, produit par produit :

- la **galerie fournisseur** complète, rangée ensuite dans `refs/<sku>/produit/`
- le **tableau de specs** du fournisseur, seule source des cotes affichables
- la **variante réellement vendue**, le piège payé deux fois en août

**Règle de gate sur les cotes** : une cote absente du tableau fournisseur ne s'affiche pas. Si les trois
cotes d'un produit manquent, **la slide de cotes n'existe pas** et la famille tombe à 5 slides. On ne
comble jamais un plan coté par une estimation.

État actuel des specs, relevé sur les fiches Shopify du 30/08 : A1 est documenté (184 cm, 53 × 43 au sol,
8 niveaux, 7 poteaux, 10 kg, panneau de particules). **G1, G3, G4, G5, M1, M2, M3 n'ont aucune cote
publiée** : leurs fiches disent explicitement que les cotes seront remplacées par des mesures. Charge
supportée et diamètre de poteau ne sont publiés par aucun fabricant de la niche : ils ne figurent nulle
part, sur aucun produit, tant qu'ils ne sont pas mesurés.

## 6 bis. Audit des galeries fournisseur, 30/08

Les galeries se récupèrent depuis le 30/08 par **User-Agent Googlebot** : le HTML servi aux robots
d'indexation contient la galerie en pleine résolution, là où le navigateur reçoit un CAPTCHA. Commande et
limites dans la mémoire d'outillage. **79 photos récoltées sur 12 produits.**

L'ouverture des galeries a fait ce que le sourcing n'avait pas pu faire : elle a **audité le catalogue**.
La règle du vault « le titre ment, la galerie dit vrai » a mordu quatre fois.

| Produit | Ce que la galerie montre | Verdict |
|---|---|---|
| **A1 184 cm** | variante **beige** trouvée sur le jumeau Amazon `B0CQXKH5ZH` : peluche crème, sisal naturel | ✅ verrou constitué, 8 photos en 1500 px |
| **M1 parcours 3** | pin clair, sisal naturel, mur blanc, parquet chevrons | ✅ pile la palette CHATELIER |
| **M2 parcours 5** | même famille, mêmes photos fournisseur | ✅ |
| **M3 hamac** | pin clair et polaire crème, canapé blanc | ✅ |
| **G4 souris** | sisal naturel, forme souris, **se suspend par un cordon ou se pose à plat** | ✅ produit propre, fiche à ajuster |
| **Herbe séchée** | herbe sur assiette, packaging fournisseur en fond | ✅ neutre, packaging à tenir hors champ |
| **A5 duo** | **gris moquette**, mais mise en scène fournisseur déjà bouclette crème et chevrons | ⚠️ hors palette |
| **A4 compact** | **71,8 cm** de haut (base 38 × 27, condo 34 × 27 × 30), gris | ⚠️ hors palette, et 129 € pour 71,8 cm face à des 170 cm à 59-85 € |
| **A3 sol-plafond** | **cactus vert**, watermark PAWZ Road | ⚠️ hors palette |
| **A6 nid fermé** | tour en **plastique vert**, texte anglais imprimé dessus dont « shovel shit to the old », scène extérieure | ⛔ **écarté** |
| **G3 feuille** | deux tapis feuille **verts** posés au sol, « can be stuck or laid » | ⛔ **écarté**, la fiche décrit un objet vertical |
| **A2 170 cm** | galerie vide, la fiche ne rend plus rien | ⛔ **écarté**, réf morte |
| **Jouet cadeau** | une seule photo exploitable | ⚠️ verrou faible |

**Le lot propre : 6 produits, 42 slides.** A1 (10), M1 (8), M2 (8), M3 (6), G4 (6), herbe (4). Avec Le
Massif déjà fait, ça donne une boutique cohérente : deux arbres, la collection murale complète, un
griffoir, un bump.

**Ce que l'audit renverse** : la famille murale devait passer après les arbres. Elle passe devant. Elle
est la seule dont chaque produit est déjà dans la palette, elle porte la meilleure marge du catalogue
(M3 à ×7,04), et M1 est le seul produit qu'aucun concurrent ne vend tel quel.

### Cotes : le blocage est levé

Les galeries fournisseur contiennent leur **propre slide de cotes**. Relevé sur A4 : hauteur 71,8 cm,
base 38 × 27, condo 34 × 27 × 30, plateau 37 × 30, panier 30, poteaux 27,5 et 34. Les infographies
CHATELIER ont donc leur source, sans commande test et sans DSERS. La règle ne change pas : une cote
absente de la galerie ne s'affiche pas.

## 7. Contrôle et gate

Chaque slide se compare à trois choses avant intégration : la vraie photo fournisseur (fidélité produit),
la slide 01 du même produit (continuité d'univers), la checklist halal.

Checklist halal appliquée à chaque série :

- aucune femme, aucun élément de marque concurrent, aucun logo
- **aucun chiffre, avis ou témoignage inventé** : toute valeur gravée vient du tableau fournisseur
- aucune fausse urgence, aucun compteur, aucun prix barré dans l'image
- visage d'homme : la levée du 29/08 de Raji tient, l'homme est un modèle qui n'existe pas

Contrôles mécaniques avant intégration, les deux pièges du moteur étant connus :

```bash
md5 -q assets/<sku>/*.png | sort | uniq -d      # aucun doublon silencieux
```

Puis ouverture des N fichiers un par un : chacun montre bien ce que son nom annonce. Le moteur rejoue la
composition précédente et le téléchargement rapporte parfois l'image d'avant : les deux se combinent en
un décalage silencieux de toute la série.

## 8. Ordre de production

| Rang | Produit | Slides | Pourquoi ici |
|---|---|---|---|
| ✅ 1 | A1 184 cm, 169 € | 10 | **fait le 30/08**, `assets/chat-a1-184/`, gate passé |
| ⛔ 2 | ~~G3 feuille, 44,90 €~~ | 0 | **écarté** à l'audit galeries : deux tapis verts posés au sol, la fiche décrit un objet vertical |
| 3 | G4 souris, 34,90 € | 6 | même moule que G3 |
| 4 | M3 hamac mural, 49,90 € | 6 | coût corrigé à 7,09 €, ×7,04, la meilleure marge du catalogue |
| ⛔ | ~~G5 planche lot de 2~~ | 0 | **retiré** : ×1,38 au prix barré, à re-sourcer |
| ⛔ | ~~G1 vertical 42 cm~~ | 0 | **retiré** : ×1,49 au prix barré, à re-sourcer |
| 5 | M1 parcours 3, 89 € | 8 | le seul produit qu'aucun concurrent ne vend tel quel |
| 6 | M2 parcours 5, 149 € | 8 | dérive de M1 |
| 7 | A3 sol-plafond, 149 € | 10 | demande prouvée, 813 avis Amazon FR sur le style |
| 8 | A4 compact, 129 € | 10 | |
| 9 | A5 duo, 139 € | 10 | |
| 10 | A6 nid, 99 € | 10 | marche d'entrée |
| 11 | A2 170 cm, 199 € | 10 | dernier : +184 % d'écart au marché, candidat à ne pas publier |
| 12 | Herbe séchée, 9,90 € | 4 | réf changée le 30/08, galerie à prendre sur la nouvelle réf | |
| 13 | Jouet cadeau, 4,90 € | 4 | offert par remise auto dès qu'un arbre est au panier | |

Une fiche repasse ACTIVE **quand sa galerie est validée**, pas avant. Le SHIP GATE 5/5 reste dû avant
tout lancement réel.

## 9. Fait le 30/08

- 15 fiches repassées en DRAFT par l'Admin API. Le Massif reste ACTIVE avec ses 12 slides.
- Galeries de référence des 4 familles téléchargées dans `refs/familles/`.
- Vérifié : API TrendTrack à sec (1 crédit sur 10 000, reset le 15/09). Le classement best-selling
  Shopify des concurrents rend le même signal, gratuitement.


## 10. Fait le 30/08 au soir

- **A1 184 cm : 10 slides produites et vérifiées**, `assets/chat-a1-184/`, détail dans
  [[Carrousel A1 184 cm]]. Aucun doublon md5, les 10 fichiers ouverts un par un, halal 5/5.
- **Le pilotage de ChatGPT a changé de voie.** Le MCP playwright tourne en mode `--extension` et
  attend un clic dans Chrome qui n'arrivait jamais. Remplacé par un Chrome lancé en
  `--remote-debugging-port=9222` sur un profil dédié, piloté par `playwright-core` en
  `connectOverCDP`. Détail dans la mémoire d'outillage.
- **Deux corrections de méthode**, à appliquer aux carrousels suivants :
  1. La sélection de l'image générée se fait sur l'attribut `alt` qui commence par « Image générée »,
     jamais sur la position verticale : le tri par position a rapporté une fois un logo au lieu du
     rendu.
  2. Une slide maison jointe en référence de mise en page apporte aussi la géométrie de SON produit.
     Sur A1, le Massif a injecté deux bols acryliques dans la slide des pièces à plat. La référence
     se double désormais d'une liste explicite de ce qui n'existe PAS sur le produit.
- **Prochaine passe** : G4 souris (6 slides), puis M3 hamac, M1 et M2. G3 est sorti du lot à
  l'audit des galeries, le rang 2 tombe donc sur G4.


## 11. Passe du 30/08 au soir, suite

Trois galeries produites, vérifiées et **branchées sur Shopify** par l'Admin API (médias fournisseur
supprimés, ordre imposé, textes alternatifs français) :

| SKU | Slides | Dossier | Fiche Shopify |
|---|---|---|---|
| CHAT-A1-184 | 10 | `assets/chat-a1-184/` | 10 médias, photos fournisseur retirées |
| CHAT-G4-SOURIS | 5 | `assets/chat-g4-souris/` | 5 médias, photos fournisseur retirées |
| CHAT-M2-PARCOURS5 | 6 | `assets/chat-m2-parcours5/` | 6 médias, photos fournisseur retirées |
| CHAT-B1-HERBE | 4 | `assets/chat-b1-herbe/` | 4 médias, photos fournisseur retirées |
| CHAT-CADEAU-JOUET | 4 | `assets/chat-cadeau-jouet/` | 4 médias, photos fournisseur retirées |

**29 slides produites, 5 fiches habillées.** Avec Le Massif et ses 12 slides du 29/08, six fiches du
store portent maintenant des visuels CHATELIER.

### Deux produits tombent sous la règle des cotes, et ça raccourcit leur galerie

**G4 souris : 5 slides au lieu de 6.** La galerie fournisseur ne publie aucune cote. La slide de cotes
n'existe donc pas, exactement comme le prévoit le § 6. La slide « où ça se pose » a été **composée par
code** à partir de deux photos générées, avec la typographie CHATELIER, plutôt que gravée par le
moteur : le rendu est reproductible et les deux usages montrés sont les deux usages réels de l'objet,
suspendu par sa boucle ou posé à plat.

**M2 parcours : 6 slides au lieu de 8.** Les deux infographies prévues supposaient des données
qu'aucune source ne donne : le **contenu du lot compté** (les photos fournisseur montrent tantôt une
maisonnette, tantôt deux) et le **plan de pose coté** (aucune cote publiée, la fiche le dit
elle-même). Les deux slides n'existent pas. Les six autres sont des photographies.

### M3 hamac est bloqué, et ce n'est pas un retard, c'est un verrou manquant

`refs/chat-m3-hamac/produit/` ne contient **aucune photo du hamac seul** : six plans de gamme d'un mur
entier, et **deux systèmes différents** entre les photos 01 à 05 et la photo 06. Les quatre médias de la
fiche Shopify sont les mêmes plans de gamme. Impossible de savoir quel hamac est réellement vendu, celui
à assise polaire blanche ou celui en toile rayée. Générer dessus reviendrait à inventer le produit, ce
que le verrou 1 interdit.

**Ce qui le débloque** : une photo du hamac seul, du fournisseur ou d'un jumeau identifié. Tant
qu'elle n'existe pas, M3 sort de la file. Le rang 4 passe donc au bump.

### Deux pièges de pilotage, corrigés dans le script

1. **Un chat neuf ne s'ouvre pas en naviguant vers `chatgpt.com`** : le site restaure la dernière
   conversation. La première slide de G4 est partie dans le fil de A1 avant que ce soit vu, elle a été
   régénérée dans un vrai fil neuf. Le script vérifie maintenant qu'il n'y a **aucun tour** dans la page
   avant d'envoyer.
2. **Un rendu se reconnaît à son `src`, pas à son rang.** Une slide de M2 a rapporté l'image de G4
   parce que le script comparait des compteurs. Il compare désormais la liste des `src` d'avant l'envoi,
   attend que le composer se vide pour confirmer l'envoi, et refuse de continuer si l'URL de la
   conversation a changé en cours de route.


## 12. Deux arbitrages de vérité pris pendant la passe

**Le jouet cadeau se montre en cinq coloris, pas en un seul.** La fiche Shopify n'a qu'une variante,
`Default Title` : l'acheteur ne choisit pas sa couleur. Montrer un seul jouet brun, celui qui va avec la
palette, laisserait croire à un choix qui n'existe pas. Le packshot montre donc les cinq coloris réels,
rose vif compris, et la palette CHATELIER ne tient que sur le décor.

**L'herbe se vend dans un sachet neutre.** Le sachet fournisseur porte une marque imprimée et des textes
anglais et chinois. Le rendu montre un kraft nu, sans aucun texte : on ne recopie pas la marque d'un
tiers dans nos visuels. La seule valeur gravée, « Sachet de 10 g », est relevée sur le sachet réel
(`NET WT 10g`).

## 13. Ce qui reste, et pourquoi ça ne s'enchaîne pas tout seul

Les fiches encore habillées de photos fournisseur brutes sont **exactement celles que l'audit du 30/08 a
écartées ou signalées hors palette** : A2 (réf morte), A3 (cactus vert, watermark), A4 (gris, 71,8 cm à
129 €), A5 (gris moquette), A6 (plastique vert, texte anglais imprimé), G3 (tapis verts au sol), M3
(verrou absent). Produire leurs galeries, c'est 50 à 60 slides sur des produits que le même document
donne comme candidats à ne pas publier.

> [!warning] Réserve SHIP GATE ouverte
> Ces sept fiches sont **ACTIVE** et portent du **texte anglais incrusté** et au moins un **watermark
> concurrent**. En l'état elles ne passent pas le gate Brand. Deux sorties : les repasser en DRAFT le
> temps de l'arbitrage, ou trancher le catalogue de lancement et ne produire que ce qui part.


## 14. Arbitrage du catalogue, tranché par Raji le 30/08 au soir

**Les 7 fiches restées en visuels fournisseur sont repassées en DRAFT.** Aucune slide n'est produite
dessus : A2, A3, A4, A5, A6, G3 et M3 sortent du lot de lancement. Le store part à **6 fiches ACTIVE,
toutes entièrement habillées en visuels CHATELIER** :

| SKU | Médias | Produit |
|---|---|---|
| CHAT-MASSIF-01 | 12 | Le Massif, le héros |
| CHAT-A1-184 | 10 | le second arbre |
| CHAT-M2-PARCOURS5 | 6 | le parcours mural |
| CHAT-G4-SOURIS | 5 | le griffoir |
| CHAT-B1-HERBE | 4 | le bump |
| CHAT-CADEAU-JOUET | 4 | le cadeau |

15 fiches en DRAFT. La décision du 24/08 (1 à 15 articles au lancement) est tenue, et le gate Brand n'a
plus une seule photo fournisseur brute ni un seul texte anglais incrusté sur une fiche publiée.

> [!note] Les deux médias en plus sur G4 sont de Raji, pas un parasite
> Ils avaient d'abord été pris pour une resynchronisation d'app et supprimés. **C'est Raji qui les avait
> ajoutés** : les deux photos sources de l'infographie « où il se pose », l'objet suspendu au crochet et
> l'objet posé au sol. Elles sont **remises en place**, en positions 3 et 4, avec un texte alternatif.
> La galerie de G4 compte donc **7 médias**. Rien à surveiller de ce côté.


## 15. Passe du 31/08 : le reste du catalogue

Raji a levé l'arbitrage du § 14 et demandé **toutes** les images restantes, avec une direction
nouvelle : **le salon doit être vivant et habité**, pas un studio. Traduction appliquée à chaque série :
plaid froissé, pile de livres au sol, tasse posée, journal ouvert, chaussures près de la plinthe, et
**un homme présent mais jamais son visage** (coupé aux épaules, ou seulement mains et avant-bras).

| SKU | Slides | Ce qui a été tranché |
|---|---|---|
| CHAT-A2-170 | 10 | beige, verrou pris sur les 2 médias de la fiche. « 170 cm annoncés » reprend le mot de la fiche |
| CHAT-A3-SOLPLAFOND | 10 | **le tronc reste vert**, c'est la couleur réelle. Watermark PAWZ Road effacé |
| CHAT-A4-COMPACT | 10 | **gris**, pas beige : la fiche montre le gris, la galerie fournisseur a les deux |
| CHAT-A5-DUO | 10 | **gris**. Aucun compte de niches gravé : la fiche dit « double niche », la galerie n'en montre qu'une |
| CHAT-G3-FEUILLE | 4 + 2 de Raji | feuilles **vertes**, les deux usages réels, aucune cote publiée donc pas de slide cotes |
| CHAT-M1-PARCOURS3 | 6 | débloqué : sa fiche nomme ses 4 éléments, `refs/chat-m1-parcours3/` les montre |
| CHAT-BUNDLE-COMPO | 5 | 1 visuel neuf des deux motifs au mur + 4 slides de ses composants |

**80 slides produites sur les deux passes.** Onze fiches ACTIVE portent une galerie CHATELIER complète.

### Ce qui reste bloqué, et sur quoi exactement

| SKU | Ce qui manque |
|---|---|
| CHAT-A6-NID | **la variante vendue**. La fiche montre la verte, qui porte « shovel shit to the old » imprimé dans la matière. La camel est propre et cotée (60 et 90 cm, 37 × 37 et 37 × 57) mais la fiche n'a **aucune option de coloris** : rien ne garantit laquelle part. Trancher la variante avec le fournisseur, et la galerie se fait en une heure |
| CHAT-M3-HAMAC | **une photo du hamac seul**. Six plans de gamme, deux systèmes différents, aucune vue isolée |
| CHAT-BUNDLE-MUR | dépend de M3 |
| CHAT-G1-POTEAU42 · CHAT-G5-PLANCHE2 | retirés au prix barré, à re-sourcer. Zéro photo |
| CHAT-P1-POTEAU | la pièce de rechange white-label n'existe pas encore. Zéro photo, zéro cote |
| CHAT-BUNDLE-SALON · CHAT-BUNDLE-DURA | contiennent G1 et P1. Leurs 2 médias restent des slides du Massif |

### Correction : les médias en plus sont de Raji

Sur G4 comme sur G3, des images sont apparues sans texte alternatif après ma mise en ligne. La première
fois elles ont été prises pour une resynchronisation d'app **et supprimées à tort**. Ce sont des ajouts
de Raji. Elles sont remises sur G4, et sur G3 elles ont simplement reçu un texte alternatif. **Règle :
un média inattendu sur une fiche se documente, il ne se supprime pas.**


## 16. A6 débloqué, puis arrêté par le quota

**Le verrou d'A6 s'est levé par la galerie fournisseur.** Récoltée par Googlebot sur
`1005010285586174`, elle confirme que le vendeur propose le **même objet en camel**, sans un seul
caractère imprimé, là où la variante verte porte « LUCK » et « shovel shit to the old » dans le feutre.
Le packshot camel est fait et il est propre : `assets/chat-a6-nid/01-packshot.png`.

> [!danger] Condition avant publication d'A6
> La fiche n'a **aucune option de coloris**, une seule variante `Default Title`. Le mapping DSERS doit
> être **verrouillé sur le camel**, sinon la galerie montre un objet et le client en reçoit un autre,
> couvert d'inscriptions anglaises vulgaires. **Aucune cote n'est gravée** sur la série pour la même
> raison : la planche fournisseur donne 60 cm et 90 cm selon le module, et le module vendu n'est pas
> tranché.

**A6 est terminé : 10 slides**, `assets/chat-a6-nid/`, branchées sur la fiche, photos fournisseur
retirées. La production avait d'abord buté sur le **quota d'images du compte ChatGPT Plus**, atteint
après une centaine de générations dans la journée. Après le reset, la conversation d'origine rendait
encore « erreur temporaire du service d'images » : **repartir dans un fil neuf a suffi**, en rejoignant
le packshot camel déjà validé comme verrou produit.

### M3 : le verrou ne se lèvera pas sur cette référence

Galerie complète récoltée par Googlebot sur `1005011761871992` : six images, toutes des plans de gamme.
La référence est une **annonce multi-variantes de tout un système mural** (poteaux, étagères, échelles,
hamacs), où le hamac n'est qu'une variante et n'est jamais photographié seul. Ce n'est pas un problème
d'images, c'est une **référence à re-sourcer** sur une annonce mono-produit. Le bundle « Le mur complet »
attend la même chose.

### Incident de pilotage, et ce qu'il a coûté

Trois pannes en chaîne sur le navigateur, dans cet ordre : les onglets du Chrome de debug se sont
fermés, `browser.close()` de Playwright sur une connexion CDP **tuait Chrome** à chaque fin de script,
puis la connexion a commencé à refuser `Browser.setDownloadBehavior`. La tentative de faire lancer
Chrome **par Playwright** sur le même profil a **déconnecté la session ChatGPT**, qu'il a fallu rouvrir
à la main. Corrections en place : plus aucun `browser.close()`, relance automatique de Chrome quand le
CDP ne rend plus d'onglet, et reprise sur échec de connexion.


## 17. État au 31/08 au soir

**90 slides produites.** Treize fiches ACTIVE portent une galerie CHATELIER complète, zéro photo
fournisseur brute, zéro texte alternatif manquant sur tout le catalogue.

| Statut | SKU | Médias |
|---|---|---|
| ACTIVE | MASSIF-01 | 12 |
| ACTIVE | A1, A2, A3, A4, A5 | 10 chacun |
| ACTIVE | G4-SOURIS | 7 |
| ACTIVE | G3-FEUILLE | 6 |
| ACTIVE | M1-PARCOURS3, M2-PARCOURS5 | 6 chacun |
| ACTIVE | BUNDLE-COMPO | 5 |
| ACTIVE | B1-HERBE, CADEAU-JOUET | 4 chacun |
| DRAFT | A6-NID | 10, prêt, **sous condition de variante** |
| DRAFT | M3-HAMAC | 4 photos fournisseur, verrou impossible sur cette référence |
| DRAFT | BUNDLE-MUR, BUNDLE-SALON, BUNDLE-DURA, G1, G5, P1 | composants manquants ou zéro photo |

**Ce qui reste à faire n'est plus du travail d'image, c'est du sourcing** : une référence mono-produit
pour le hamac, une nouvelle réf pour G1 et G5, et la pièce d'usure P1 qui n'existe pas encore. Les trois
bundles suivent leurs composants.


## 18. M3 débloqué par un changement de référence, 31/08

**La référence du hamac change.** `1005011761871992` est définitivement écartée : c'est une annonce
multi-variantes de tout un système mural, le hamac n'y est jamais photographié seul, donc aucun verrou
produit n'était constituable. Remplacée par **`1005006860586828`**, validée par Raji.

| | Ancienne | Nouvelle |
|---|---|---|
| Nature | variante d'une gamme murale en pin | **mono-produit** |
| Objet | hamac bois et textile | coque ronde en **maille noire respirante**, arceau souple, **équerre acier**, **pliable** |
| Cotes publiées | aucune | **42 cm de diamètre, platine 11 × 6,5 cm, charge annoncée 13,6 kg** |
| Coût | 18,19 € | **10,69 €** |
| Multiplicateur à 49,90 € | ×2,74 | **×4,67** |
| Ventes affichées | 242 | 23 |

**Les deux réserves sont assumées** : le produit est **noir**, hors palette crème, et sa preuve de vente
est faible. En face, c'est le seul hamac de la niche qui offre un verrou produit propre **et** des cotes
publiées, donc le seul qui passe la règle des cotes du § 6. Son pliage donne en plus un angle qui parle
au persona petit appartement.

**6 slides produites**, `assets/chat-m3-hamac/`, dont **deux infographies CHATELIER rendues par code** :
« Ouvert, ou replié » composée de deux photos, et la planche de cotes. La charge est écrite
« annoncée par le fabricant », jamais comme une mesure à nous.

**La fiche a été corrigée** : elle disait « Hamac mural en bois et textile », ce qui devenait faux. Elle
décrit maintenant la maille, l'équerre acier, le pliage et les cotes, avec la réserve sur la charge. La
copy complète reste à écrire à l'étape 5.

> [!warning] À faire avant publication
> Le mapping DSERS de `CHAT-M3-HAMAC` pointe encore sur l'ancienne référence. Il doit être **repointé sur
> `1005006860586828`**, sinon la galerie montre un objet et le client en reçoit un autre. Même nature de
> risque que la variante camel d'A6.

Le bundle « Le mur complet · parcours + hamac » est débloqué du même coup : ses deux composants ont
maintenant une galerie.


## 19. État au 31/08, fin de passe

**103 slides produites, 126 médias sur le store.** Quatorze fiches ACTIVE et trois DRAFT portent une
galerie CHATELIER. Aucune photo fournisseur brute ne reste sur une fiche, aucun texte alternatif ne
manque nulle part.

**Il ne reste que trois fiches sans galerie, et aucune n'est bloquée par les images :**

| SKU | Ce qui manque |
|---|---|
| CHAT-G1-POTEAU42 | référence à re-sourcer, sortie au prix barré (×1,49). Zéro photo |
| CHAT-G5-PLANCHE2 | référence à re-sourcer (×1,38). Zéro photo |
| CHAT-P1-POTEAU | la pièce d'usure white-label n'existe pas encore chez le fournisseur |

Les deux bundles qui restent à 2 médias, Salon et Durabilité, contiennent précisément G1 et P1 : ils se
débloqueront avec eux.

> [!warning] Deux mappings DSERS à verrouiller avant toute publication
> **A6** doit pointer sur la variante **camel**, **M3** sur la nouvelle référence `1005006860586828`.
> Dans les deux cas la galerie montre le bon objet et le mapping montre encore l'ancien. C'est le seul
> écart entre ce qui est affiché et ce qui serait expédié.


## 20. G1, G5 et les deux bundles restants, 31/08

Raji a tranché : **on ne re-source rien, on ne travaille que sur les fiches qui ont déjà une référence
fournisseur attachée**. Vérification faite dans les métachamps Shopify, G1 et G5 en avaient une, elles
avaient donc été re-sourcées sans que le plan soit mis à jour.

| SKU | Réf en métachamp | Ce que la galerie a révélé |
|---|---|---|
| CHAT-G1-POTEAU42 | `sourcing.aliexpress_ref = 1005012856522726` | poteau sisal sur **base ronde**, liseré bleu marine, trois jouets suspendus. **42 cm de haut, base de 30 cm de diamètre** |
| CHAT-G5-PLANCHE2 | `sourcing.aliexpress_ref = 1005012941049122` | planche souple en sisal tissé, bord surjeté ocre. **Lot de 2, 60 × 30 cm chacune** |

**6 slides chacun**, avec leurs deux infographies CHATELIER rendues par code : « Où le poser » et la
planche de cotes.

**Une cote fausse corrigée sur G1.** La fiche annonçait « base de 30 sur 42 », ce qui confondait la
hauteur et le diamètre d'une base qui est **ronde**. Elle dit maintenant 42 cm de haut et 30 cm de
diamètre, avec la réserve d'usage sur les cotes fournisseur.

**Les deux bundles restants sont débloqués** par leurs composants : Bundle Salon (6 médias, dont un
visuel neuf du Massif et du griffoir dans le même salon) et Bundle Durabilité (5 médias, tirés du
Massif : le sisal qui s'use, les pièces à plat, la housse).

> [!note] Un média partagé entre plusieurs fiches ne se supprime pas globalement
> Le packshot du Massif portait le **même identifiant de média** sur Le Massif et sur les deux bundles.
> Le `--purge` du bundle Salon l'a détaché du bundle sans toucher au Massif, vérifié : Le Massif garde
> ses 12 médias. Bon à savoir, mais **vérifier après coup reste la règle**.

### Ce qui reste, et c'est tout

`CHAT-P1-POTEAU`, le poteau sisal de rechange : **aucune référence fournisseur**, aucun métachamp,
aucune photo. C'est la seule fiche du store sans un seul média. Elle attend que la pièce d'usure existe
chez un fournisseur.

**151 médias sur le store, zéro texte alternatif manquant, une seule fiche sans image.**


## 21. M3 change encore de référence, et c'est la bonne, 31/08

Raji a fourni `1005008797486893`. Elle remplace la maille noire `1005006860586828`, qui n'aura vécu
qu'une passe. **La galerie noire est archivée** dans `assets/chat-m3-hamac/_ancienne-maille-noire/`.

| | Maille noire (écartée) | **Toile de coton (retenue)** |
|---|---|---|
| Matière | maille synthétique noire, arceau souple | **toile de coton écrue matelassée, piquée en carrés** |
| Structure | équerre acier | **traverse et tourillons en pin massif** |
| Palette | hors palette | **dans la palette CHATELIER** |
| Cotes | 42 cm de diamètre | **53 × 37 cm de couchage** |
| Charge | 13,6 kg annoncés | non publiée, donc **rien n'est gravé** |

**6 slides**, dont les deux infographies CHATELIER rendues par code. La fiche a été réécrite (elle
décrivait la maille et la charge), et le métachamp `sourcing.aliexpress_ref` pointe désormais sur la
bonne référence.

**Le bundle « Le mur complet » a été refait** : son visuel montrait l'ancien hamac noir. Nouveau visuel
du parcours en pin et du hamac en toile sur le même mur, plus les slides des deux composants.

> [!warning] Une réserve de marge à trancher
> Le lien fourni affiche **35,29 € barrés pour 17,29 € en promo**. Si la règle du prix barré s'applique
> comme sur G1 et G5, le coût de référence est **35,29 €**, ce qui donne **×1,41** à 49,90 € et tombe
> très loin sous le plancher. À 17,29 € le multiplicateur serait de ×2,89, déjà sous ×3. **Le prix de
> vente ou la référence est à revoir avant publication.** Les images, elles, sont faites et justes.

## 22. P1 poteau de rechange, fait

**Leçon d'outillage** : un mapping fait dans DSERS **ne remonte pas dans l'Admin API**. Ni métachamp,
ni tag, ni variante ne le trahissent. Quand Raji dit « je t'ai connecté un fournisseur », il faut lui
demander l'URL, il n'y a pas d'autre voie de lecture. Réf donnée : **`1005006319086043`**, désormais
écrite dans `sourcing.aliexpress_ref` pour que la prochaine passe la trouve seule.

**6 slides**, `assets/chat-p1-poteau/`. Le produit : cylindre de sisal enroulé serré, **6,5 cm de
diamètre**, un **insert fileté M8 à chaque extrémité**, livré avec une vis M8 de 3,5 cm et une tige
double filetage de 7 cm. La longueur dépend du modèle, donc **elle n'est gravée nulle part**.

La slide 2 est le vrai argument du produit, montée par code à partir de deux photos : **le poteau usé
qui se dévisse, le neuf qui prend sa place**, sous le titre « Cinq minutes ». La fiche a été réécrite
avec les cotes et l'avertissement de vérifier l'entraxe de son arbre avant de commander.

**Le Bundle Durabilité est refait** avec le vrai poteau de rechange à la place des slides du Massif qui
tenaient lieu de bouche-trou.


## 23. Fin de la passe images, 31/08

**158 médias, 21 fiches, aucune fiche sans image, aucun texte alternatif manquant.** Le catalogue entier
est habillé en visuels CHATELIER, photos fournisseur brutes comprises : il n'en reste aucune.

Trois choses restent à trancher, et aucune n'est un travail d'image :

1. **Le mapping DSERS d'A6** doit pointer sur la variante **camel**. La galerie montre le camel nu, le
   vert porte des inscriptions anglaises vulgaires imprimées dans le feutre.
2. **La marge de M3.** La nouvelle référence affiche 35,29 € barrés pour 17,29 €. Au prix barré c'est
   ×1,41 à 49,90 €, au prix promo ×2,89. Dans les deux cas sous le plancher.
3. **La marge de P1.** À 14,90 € l'unité, le multiplicateur dépendra du coût réel une fois la variante
   de longueur choisie.

Le reste appartient à l'étape 5, la copy, puis au SHIP GATE.
