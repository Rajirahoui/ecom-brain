---
type: livrable
title: Le poteau de rechange se vend en cinq longueurs
niche: arbre-a-chat
statut: en ligne le 2026-09-27, quatre fibres
updated: 2026-09-27
tags: [ecom, fiche, prix, variantes, arbre-a-chat]
---

# 📏 Les cinq longueurs du poteau de rechange

> Le trou relevé au tableau de sourcing le 2026-09-12 est bouché : les quatre fiches de fibre annonçaient
> un poteau sans jamais dire sa longueur. Elles en vendent cinq depuis le 27/09.
> Plan suivi : `Plan — longueurs du poteau de rechange (2026-09-27)`.

## Ce qui est en ligne

| | Valeur |
|---|---|
| Longueurs | 10, 20, 30, 40 et 50 cm, toutes en Ø 6,5 cm |
| Options par fiche | `Formule` (unité, lot de 2, lot de 4) puis `Longueur` |
| Variantes | 15 par fibre, 60 au total |
| Prix | de 19,90 € (10 cm à l'unité) à 179,90 € (50 cm par quatre) |
| Coefficient | entre ×2,25 et ×3,36 sur les quinze lignes |
| Schéma coté | un par fibre, bande « Les longueurs » |

## La grille

| Longueur | Coût unité | À l'unité | Lot de 2 | Lot de 4 |
|---|---|---|---|---|
| 10 cm | 6 € | 19,90 € | 32,90 € | 54,90 € |
| 20 cm | 8 € | 26,90 € | 44,90 € | 74,90 € |
| 30 cm | 9 € | 29,90 € | 49,90 € | 82,90 € |
| 40 cm | 10 € | 32,90 € | 54,90 € | 89,90 € |
| 50 cm | 20 € | 64,90 € | 106,90 € | 179,90 € |

Coûts donnés par Raji le 27/09, arrondis. Les ratios de lot de l'ancienne grille sont conservés, lot de
deux à ×1,65 de l'unité et lot de quatre à ×2,76.

## Le schéma : le moteur fait la photo, le code fait les chiffres

Quatre images, une par fibre. La photo des cinq poteaux est générée en img2img, avec **deux** références
jointes : le visuel fournisseur déposé par Raji pour la composition, et la photo de la fibre concernée
pour la corde. Le moteur ne reçoit aucun texte à écrire, et les cinq cotes plus le diamètre sont gravés
ensuite **par code**. Une cote inventée serait un mensonge au sens du gate HALAL, et le moteur en invente.

## La promesse retirée, et pourquoi

Les quatre fiches disaient « prévu pour Le Massif ». Tant qu'une seule longueur existait, la phrase ne
coûtait rien. Avec cinq longueurs en vente et **aucune mesure de celle montée sur Le Massif**, elle
laisserait l'acheteur choisir au hasard. Elle est remplacée partout par la mesure : longueur d'un plateau
à l'autre, diamètre, et un contact avant l'achat en cas de doute.

La compatibilité **mécanique** reste affirmée, elle est établie : Ø 6,5 cm et insert fileté M8 aux deux
extrémités.

## Le bundle du Massif

Le palier « durable » embarque un poteau. Il vise désormais le **30 cm**, la longueur médiane, par
décision de Raji en attendant la mesure. Conséquence de prix : le palier passe de 291,40 à **308,40 €**,
le poteau du bundle valant 49,90 € au lieu de 32,90 €.

## Trois pannes silencieuses corrigées

Aucune ne se voyait, et les trois auraient menti en production.

1. **Le thème appariait la variante par son titre** (« Lot de 2 »). Avec une seconde option, le titre
   devient « Lot de 2 / 30 cm » et l'appariement ne trouvait plus rien : le bundle du Massif aurait perdu
   son poteau sans la moindre erreur. `ch-formules.liquid` vise maintenant `option1`, plus `option2`
   quand une longueur est déclarée.
2. **`paliers.py` retombait sur la première variante** quand la variante demandée n'existait pas, donc
   sur la moins chère. Le palier aurait affiché un prix que le panier ne pratique pas. La retombée est
   devenue une erreur.
3. **Trois harnais lisaient `variants(first:5)`** : ils voyaient cinq variantes sur quinze et concluaient
   sur du vide. Relevés à trente.

Et une quatrième, côté outillage : **l'attachement d'image à ChatGPT échouait en silence**. Le prompt
partait sans ses références, ChatGPT répondait en les réclamant, et le script prenait cette réponse pour
une génération lente. Le compteur de pièces jointes contenait un saut de ligne dans une chaîne
JavaScript, ce qui le faisait rendre zéro sans erreur. Signalé par Raji, corrigé dans
`_Scripts/chatgpt_img2img.py` : l'attachement essaie chaque champ de fichiers et exige une vignette.

## Contrôles passés

- `python3 test_longueurs_poteau.py` : quinze lignes par fibre, chaque prix au moins au double de son
  coût, prix croissant avec la longueur, coût d'un lot égal à son multiple, SKU uniques portant la
  longueur, longueur du bundle existante.
- Sur l'API : 60 variantes, 60 coûts, aucune sans coût.
- Sur la page en ligne : les quinze combinaisons au sélecteur, la bande « Les longueurs » avec son
  schéma, la FAQ « Quelle longueur je prends ? », et zéro occurrence de « prévu pour Le Massif ».
- Sur la fiche du Massif : les douze combinaisons du bundle résolues, toutes sur le 30 cm.

## Chaque fiche ne montre plus que sa propre fibre

Relevé par Raji le 27/09 : sur une fiche de couleur, quatre visuels montraient encore la corde écrue.
Deux étaient dans la galerie (le dévissage du poteau usé, la macro de l'insert), deux étaient des images
de bande (l'usure sur l'arbre, l'insert face à son logement). Ils avaient été téléversés sous un nom
coloré, mais le fichier venait du dossier écru : le nom mentait, l'image aussi.

Les douze déclinaisons manquantes ont été produites, trois fibres fois quatre visuels, chacune en img2img
avec deux références, le visuel écru pour la composition et la photo de la fibre pour la corde. Le
contrôle porte maintenant sur les fichiers servis par la page réelle : douze visuels par fiche, tous au
nom de leur fibre, aucun emprunt à une autre.

Le schéma des cinq longueurs entre aussi dans la galerie, en plus de sa bande, sur les quatre fiches.

**Le brun et le jute se ressemblent réellement.** Ce n'est pas une dérive du moteur : les deux photos
fournisseur sont déjà proches, et chaque rendu suit la sienne. Les packshots en ligne le montraient déjà.

## Ce qui reste

- **Le mapping DSERS des soixante variantes** est à faire à la main, fournisseur par longueur.
- **La longueur du Massif** reste à mesurer sur la commande test. Le jour où elle est connue :
  `paliers.LONGUEUR_BUNDLE`, la copy de compatibilité et cette note.
- Les quatre fiches sont **ACTIVE**, ces changements sont donc déjà servis aux visiteurs.
