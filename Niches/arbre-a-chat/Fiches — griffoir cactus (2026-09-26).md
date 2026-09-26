---
type: livrable
title: Fiches produit, griffoir cactus 83 cm (deux coloris de base)
niche: arbre-a-chat
statut: deux fiches écrites en DRAFT le 2026-09-26, prix 89,90 €
updated: 2026-09-26
tags: [ecom, fiche, seo, arbre-a-chat]
---

# 🌵 Griffoir cactus 83 cm, deux fiches

> Une fiche brute d'import DSERS est devenue **deux fiches distinctes**, une par coloris de base, reliées
> par le sélecteur de couleur du thème. Plan suivi : `Plan — deux fiches cactus (2026-09-26)`.
> Scripts : `build-theme/fiches_cactus.py`, `build-theme/carrousel_cactus.py`, `build-theme/bandes_cactus.py`.

## Les deux fiches

| | Base verte | Base jute |
|---|---|---|
| Handle | `griffoir-cactus-chat-83-cm-base-verte` | `griffoir-cactus-chat-83-cm-base-jute` |
| Titre | Griffoir cactus pour chat, 83 cm, base verte | Griffoir cactus pour chat, 83 cm, base jute |
| SKU | `CHAT-G6-CACTUS-VERT` | `CHAT-G6-CACTUS-JUTE` |
| Angle | il se fond dans le coin plantes | la base prend la teinte du parquet |
| Pastille | Base verte `#7B9A4B` | Base jute `#C89B63` |
| Images | 6, base verte uniquement | 6, base jute uniquement |
| Prix | 89,90 € | 89,90 € |
| Statut | DRAFT | DRAFT |

**Pourquoi deux fiches et pas deux variantes.** Une variante ne donne ni URL, ni titre, ni balise, ni
images propres : elle ne se référence pas. Deux fiches se positionnent chacune sur leur requête, et le
thème les relie par `fiche.couleurs`, comme les quatre poteaux de rechange. Les deux copies sont écrites
séparément, sinon elles se cannibalisent : titre, H1, balise, description, bandes et FAQ diffèrent.

## Ce que chaque fiche affiche, et d'où ça vient

| Donnée | Valeur | Source |
|---|---|---|
| Troncs | 83, 58 et 33 cm | visuel de dimensions du fabricant |
| Base | ronde, 40 cm de diamètre | idem |
| Poids | 3,5 kg | annonce fabricant, pas une pesée |
| Matière | corde de sisal teintée verte, têtes et base en peluche | fiche fournisseur |

Rien d'autre ne s'affiche. La charge supportée, le diamètre des troncs et le délai de livraison ne sont
publiés nulle part, donc ils n'apparaissent sur aucune bande. **Aucun avis** : aucun n'a été relevé sur
cette référence, donc `fiche.note`, `fiche.avis_n` et `fiche.avis` restent absents.

## Le prix, et ce qu'il demande

Prix fixé par Raji le 26/09 : **89,90 €**, pour un coût d'achat DSERS de 39,30 €.

Relevé Amazon FR du même jour sur la forme cactus : PawHut 26,22 €, PAWZ Road 40,99 €, Mora Pets
39,99 €, Amazon Basics 40,99 €. PAWZ Road, qui fabrique notre référence, vend sa propre gamme cactus
jusqu'à 89,99 € (arbre cactus sol-plafond). **Notre prix est donc au sommet de la fourchette du marché
pour un objet dont le jumeau exact est à 40,99 €.** La fiche ne compare aucun prix et ne promet rien
qu'elle ne tienne : c'est le service, la photo et l'écrit qui doivent porter l'écart. Si le taux de
conversion ne suit pas, c'est le prix qu'il faudra revoir, pas la copy.

## Contrôles passés

Les tests de copy tournent sans réseau et sans pytest (`python3 test_fiches_cactus.py`) :

- zéro tiret cadratin, zéro astérisque, aucune chaîne de `interdits.py` ;
- les deux fiches diffèrent sur handle, titre, H1, balises, description et SKU ;
- cinq bandes par fiche, dans l'ordre `colonnes`, `texte_image`, `image_texte`, `faq`, `signature` ;
- aucune image de bande d'un coloris ne se retrouve sur l'autre fiche ;
- aucune cote hors de celles publiées par le fabricant.

Contrôlé en plus sur l'API après écriture : prix 89,90 €, coût 39,30 € conservé, six médias en 1254 par
fiche, aucun média de l'autre coloris, croisement pointant deux fiches distinctes.

## La bande des cotes montre le produit, pas un schéma

Décision de Raji du 26/09, après rendu : à droite de la bande « Les cotes », l'image est **le packshot
de la fiche**, celui du bon coloris, sans aucun texte, sur le fond crème de la marque. Les chiffres
restent à gauche, dans le tableau de la bande, où ils sont sélectionnables et exacts.

L'infographie des cotes n'est pas supprimée : elle reste dans la galerie, en sixième position, où elle
sert encore. Ce qui disparaît, c'est la redondance entre le tableau et l'image de la même bande.

Le fond reste `#FDFBF7` et non blanc pur : le bloc lui-même est crème, une image sur blanc franc y
découperait un rectangle visible.

## Ce qui reste

- **Les pastilles de couleur ne rendent pas tant que les fiches sont en DRAFT** : le thème masque une
  couleur indisponible. Le rendu se vérifie au passage en ACTIVE, desktop et mobile.
- **Aucune collection** ne contient encore ces deux fiches.
- **Le SHIP GATE 5/5** reste dû avant toute mise en ligne.
