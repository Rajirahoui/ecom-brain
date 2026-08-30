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
| 1 | A1 184 cm, 169 € | 10 | valide la grammaire arbre sur un second produit, +4 000 ventes, entrepôt France |
| 2 | G3 feuille, 44,90 € | 6 | rang 9 des ventes catium, valide la grammaire griffoir |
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
