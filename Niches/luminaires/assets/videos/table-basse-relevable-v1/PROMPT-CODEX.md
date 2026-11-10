# Brief Codex — images clés de la vidéo table basse relevable, plan test

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain` (niche luminaires, marque Estrora, marché France). Va jusqu'au bout sans poser de question. Une génération par image, deux au plus si la première rate un point du contrôle.

## CE QU'ON LIVRE

Dossier : `Niches/luminaires/assets/videos/table-basse-relevable-v1/`

| Fichier | Contenu |
|---|---|
| `cle-A-fermee.png` | la table **fermée**, caméra en position A |
| `cle-B-levee.png` | la **même pièce, même instant**, la table **levée**, caméra en position B |

Carré **1254 × 1254 px**, photographie réaliste. Ce sont la première et la dernière image d'un plan vidéo de 5 secondes : la vidéo animera le plateau qui se lève pendant que la caméra tourne autour de la table. Les deux images doivent donc montrer **exactement la même pièce, les mêmes objets, la même lumière**. Seuls changent l'état de la table et la position de la caméra.

Écris aussi `PROMPTS.md` avec les prompts envoyés.

## À JOINDRE À CHAQUE GÉNÉRATION

- **Décor, la base** : `raw/decors-reels/projection/table-basse-video--salon-t2-bordeaux.jpg` (et la vue large `…-bordeaux-large.jpg` pour connaître le reste de la pièce). Lis `Niches/luminaires/assets/videos/table-basse-relevable-v1/RECHERCHE-DECORS.md`.
- **Verrou produit** : `Niches/luminaires/assets/carrousels/table-basse-relevable-v1/02-meme-salon-fermee.png` (la table fermée telle qu'on la montre) et `06-dimensions-levee.png` (la table levée ; ignore ses cotes et ses flèches), plus les photos fournisseur `Niches/luminaires/refs/temu-601105158617610/galerie/01.jpg` et `06.jpg`. **Ne reprends rien du salon du carrousel** : ni son canapé gris clair, ni ses rideaux, ni sa lampe, ni son tapis. Seule la table compte.

## LE PRODUIT — identique sur les deux images

- Plateau : panneau effet chêne clair légèrement grisé, grain fin, en deux parties reliées par de petites charnières dorées. 100 × 50 cm.
- Coffre : caisson noir mat, façade pleine, sans poignée ni tiroir, trois compartiments.
- Pieds : deux cadres en métal noir en U, un à chaque extrémité, légèrement en retrait.
- Fermée : 48,5 cm de haut, plateau à plat sur le coffre, bras invisibles.
- Levée : plateau soulevé à 61,5 cm et avancé vers le canapé sur deux bras de levage en métal noir à vérins, **non déplié** (un seul panneau de 100 × 50). Le coffre ouvert apparaît dessous, rangé : un plaid beige plié, deux télécommandes, deux magazines.
- Échelle : la moitié de la longueur du canapé.

## LE DÉCOR — le séjour de Bordeaux, le soir

Pars de la photo de base. Garde : le pan de mur jaune moutarde, le cadre du pont de pierre, l'applique au-dessus du canapé, le canapé gris anthracite sur socle bois clair et ses coussins (moutarde, gris clair, motif bleu et jaune), le parquet ancien en pin clair, la colonne grise arrondie, les branches sèches dans leur vase, le fauteuil patchwork coloré.

- **Retire** : la table de salle à manger et ses chaises au fond (mets à la place un mur nu ou une plante haute), l'affiche « BORDEAUX », les deux petites tables basses gigognes, le filigrane PAP.
- **Ajoute** : un tapis écru à poils ras, uni, plus grand que la table, posé sur le parquet devant le canapé. Notre table est posée dessus, face au canapé, à 40 cm de l'assise.
- **Le soir** : applique au-dessus du canapé et lampe de la commode allumées, 2700 K, lumière chaude et douce. Aucune fenêtre dans le champ, aucun dehors.
- Sur le plateau, les deux fois : **une tasse en céramique blanche et un livre fermé**, rien d'autre. Ils restent à la même place sur le plateau ; sur l'image B ils sont montés avec lui.

## LES DEUX POSITIONS DE CAMÉRA — c'est ce qui fera le mouvement

- **A (`cle-A-fermee.png`)** : caméra à **70 cm du sol**, trois-quarts face depuis l'**avant gauche** de la table, objectif équivalent **35 mm**. Au premier plan à gauche, **un bord flou du fauteuil patchwork** coupe le cadre (il donnera la profondeur quand la caméra passera devant). La table remplit 55 à 60 % de la largeur, entière, pieds compris. Le canapé et le mur moutarde derrière.
- **B (`cle-B-levee.png`)** : la caméra a **tourné d'environ 35° autour de la table vers la droite** et s'est rapprochée d'un pas. Elle regarde désormais la table **presque de face, légèrement depuis la droite**, toujours à 70 cm de haut. Le fauteuil est sorti du cadre à gauche. On voit le plateau levé, les deux bras noirs, le coffre ouvert et rangé, les deux pieds en U. La table remplit 60 à 65 % de la largeur. Le cadre du pont et l'applique restent visibles en haut.

La pièce doit rester cohérente entre A et B : mêmes murs, même canapé, mêmes coussins au même endroit, même lumière, mêmes ombres. Seul le point de vue a tourné.

## RÉALISME

Une vraie photo de catalogue prise dans un logement habité : grain du décor chêne, tricot du plaid, relief du tapis, lames du parquet, tissu du canapé. Ombres de contact justes sous la table. Interdit : rendu 3D, surfaces plastiques, couleurs saturées, flou artificiel, HDR.

## À COLLER DANS CHAQUE PROMPT

```text
Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. No exterior
reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

## CORRECTION RAJI (2026-10-19, 19h15) — L'IMAGE B EST REFAITE, ELLE PRIME SUR CE QUI PRÉCÈDE

Le premier test vidéo a été refusé pour deux raisons :
- **Le sol se déformait.** A et B avaient été générées séparément, et le parquet et le tapis n'avaient pas la même géométrie. La vidéo tordait le sol pour les raccorder.
- **Le plateau montait tout droit.** Sur le vrai produit, il monte **et avance vers le canapé**, vers la personne assise.

Refais **seulement** l'image B, sous le nom **`cle-B2-levee-vers-canape.png`**. Ne touche pas à `cle-A-fermee.png`.

### Méthode : une retouche de A, pas une nouvelle image
- Pars de `cle-A-fermee.png` et **retouche-la**. Même caméra, même cadrage, même recadrage carré, même fauteuil au premier plan, même parquet, même tapis, mêmes murs, même canapé, mêmes coussins, même lumière, au pixel près.
- **Seule la table change.** Ses pieds en U et son coffre restent exactement à la même place et à la même taille sur le tapis.

### Le mouvement vrai du plateau — copie-le sur la photo fournisseur
Joins `Niches/luminaires/refs/temu-601105158617610/galerie/02.jpg`. Le schéma du bas, deuxième étape, montre la bonne géométrie. Joins aussi `galerie/01.jpg` pour l'aspect des bras.

- Le plateau, **toujours replié en un seul panneau de 100 × 50 cm**, est soulevé à 61,5 cm du sol.
- Il est **déplacé vers le canapé** d'environ 15 à 20 cm : son bord arrière dépasse du coffre côté canapé, au-dessus du vide.
- Les deux bras de levage en métal noir sont visibles aux deux extrémités. Ils sont **inclinés vers le canapé**, comme des compas à demi ouverts.
- **Côté caméra, l'avant du coffre est découvert.** On voit dedans, rangés : un plaid beige plié, deux télécommandes, deux magazines.
- La tasse blanche et le livre vert sont toujours sur le plateau, à la même place relative. Ils ont monté et reculé avec lui.

### Contrôle de B2
1. Superpose mentalement A et B2 : tout ce qui n'est pas la table est identique, parquet et bord du tapis compris.
2. Le plateau est plus haut **et plus près du canapé** que sur A ; l'avant du coffre est ouvert côté caméra.
3. Bras noirs inclinés vers le canapé, un seul panneau, charnières dorées visibles.

Ajoute le prompt à `PROMPTS.md`.

## PLAN-SÉQUENCE (Raji, 2026-10-19, 19h30) — TROIS IMAGES, TABLE VIDE, ELLE PRIME SUR CE QUI PRÉCÈDE

Raji : « les objets sur la table sont bizarres, enlève-les ». La vidéo devient un seul plan de 10 secondes où la table enchaîne ses trois fonctions. Il faut trois images de la table **vide**, toutes des **retouches** de `cle-A-fermee.png` : même caméra, même pièce, même lumière au pixel près. Seule la table change.

| Fichier | À partir de | Contenu |
|---|---|---|
| `cle-A0-fermee-vide.png` | `cle-A-fermee.png` | la même image, **sans la tasse ni le livre** : plateau fermé, nu, propre |
| `cle-B3-levee-vide.png` | `cle-B2-levee-vers-canape.png` | la même image, **sans la tasse ni le livre** sur le plateau levé ; le coffre ouvert garde plaid, télécommandes et magazine |
| `cle-C-depliee-vide.png` | `cle-B3-levee-vide.png` | la table **levée et dépliée**, vide |

### La table dépliée — copie la géométrie des photos fournisseur
Joins `Niches/luminaires/refs/temu-601105158617610/galerie/01.jpg`, `06.jpg` et `08.jpg` (case « Dining Table » en bas à droite).
- Le plateau levé s'est **ouvert en deux panneaux** : le second panneau a basculé sur les charnières dorées et s'est posé à plat, **vers la caméra**.
- Ensemble, ils forment un grand plateau presque carré, d'environ 100 cm de large sur un peu moins de 100 cm de profondeur. Il est à 61,5 cm du sol.
- La ligne de jonction des deux panneaux traverse le plateau dans sa longueur, avec les petites charnières dorées dessus.
- Le grand plateau couvre tout le coffre, qu'on ne voit plus de dessus. Il dépasse un peu à l'avant, côté caméra, et à l'arrière, côté canapé. Les deux pieds en U et le caisson noir restent visibles dessous, **à la même place et à la même taille** que sur A.
- Plateau vide : rien dessus.

### Correction de C (19h30) — le panneau s'ouvre vers la caméra, pas vers le canapé
La première `cle-C-depliee-vide.png` est fausse : le second panneau s'est ouvert vers l'arrière et passe au-dessus de l'assise du canapé, et le coffre est resté ouvert et visible devant. Refais **seulement** C, en partant de `cle-B3-levee-vide.png` (une seule génération) :
- Le second panneau **bascule vers l'avant, vers la caméra**, sur les charnières dorées, et se pose à plat dans le prolongement du premier.
- Le grand plateau **recouvre entièrement l'ouverture du coffre** : on ne voit plus ni le plaid, ni les télécommandes, ni le magazine.
- Son bord avant dépasse de quelques centimètres la façade noire du caisson, côté caméra. Son bord arrière reste **devant** le canapé, à une main de l'assise, sans jamais passer au-dessus.
- Les bras de levage noirs se devinent sous le plateau, sur les côtés.

### Contrôle
1. Les trois images se superposent : parquet, tapis, murs, canapé, fauteuil identiques ; pieds et caisson au même endroit.
2. A0 et B3 n'ont plus aucun objet sur le plateau.
3. C : un grand plateau presque carré en deux panneaux, charnières dorées sur la jonction, vide.

Ajoute les prompts à `PROMPTS.md`.

## CONTRÔLE AVANT DE RENDRE LA MAIN

1. La table ressemble aux photos fournisseur : plateau chêne clair, coffre noir sans poignée, pieds en U noirs, charnières dorées.
2. A : fermée. B : levée, non dépliée, bras visibles, coffre ouvert et rangé.
3. A et B montrent la même pièce, mêmes objets, même lumière ; seul le point de vue a tourné d'environ 35°.
4. Aucune table de salle à manger, aucune fenêtre, aucun texte, aucun filigrane, aucun personnage.
5. D'où vient la lumière ? De l'applique et de la lampe de la commode, de rien d'autre.

Ne modifie aucun autre fichier du dépôt.
