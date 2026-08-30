---
type: tache
title: DSERS, feuille de mapping des 15 produits ACTIVE
niche: arbre-a-chat
statut: à saisir dans DSERS (aucune API, saisie manuelle)
updated: 2026-08-30
tags: [ecom, dsers, sourcing, arbre-a-chat]
---

# 🔗 DSERS, feuille de mapping

> Les 15 produits sont ACTIVE et publiés sur `vzfbgt-k0`. Il manque le lien vers le fournisseur :
> sans lui, une commande client ne se transmet pas à AliExpress.
> **Le mapping ne s'automatise pas** : il vit dans DSERS, pas dans Shopify, et l'app n'expose aucune API
> à cet usage. La saisie ci-dessous se fait une fois, à la main, dans DSERS.

## La procédure, produit par produit

1. DSERS, menu **Import List**, coller l'URL AliExpress de la ligne.
2. Onglet **Mapping**, choisir le mode :
   - **Basic Mapping** pour les 13 produits à une seule référence ;
   - **Basic Mapping partout** depuis le 30/08 : les 2 parcours muraux sont devenus des ensembles tout faits, une seule référence chacun. Plus aucun Bundle à saisir.
3. Relier au produit Shopify par son **SKU** (colonne de gauche ci-dessous), pas par son titre.
4. Vérifier la **variante** commandée : sur AliExpress le prix change avec la taille, et le prix de la ligne est celui de la variante d'entrée.
5. Régler la synchronisation de stock sur **ne pas mettre le produit hors ligne automatiquement** tant que la boutique n'a pas de commande réelle.

## Les 15 lignes

| SKU Shopify | Produit | Prix de vente | Coût relevé | Référence AliExpress |
|---|---|---|---|---|
| `CHAT-MASSIF-01` | Le Massif | 249,00 € | 87,69 € | [1005008832320186](https://fr.aliexpress.com/item/1005008832320186.html) |
| `CHAT-A1-184` | Arbre 184 cm, 7 poteaux | 169,00 € | 55,39 € | [1005009660693142](https://fr.aliexpress.com/item/1005009660693142.html) |
| `CHAT-A2-170` | Arbre 170 cm | 199,00 € | 65,39 € | [1005008998367322](https://fr.aliexpress.com/item/1005008998367322.html) |
| `CHAT-A3-SOLPLAFOND` | Sol au plafond, 5 niveaux | 149,00 € | 49,69 € | [1005010173549875](https://fr.aliexpress.com/item/1005010173549875.html) |
| `CHAT-A4-COMPACT` | Arbre compact | 129,00 € | 40,19 € | [1005006864981420](https://fr.aliexpress.com/item/1005006864981420.html) |
| `CHAT-A5-DUO` | Double niche | 139,00 € | 45,19 € | [1005008824677113](https://fr.aliexpress.com/item/1005008824677113.html) |
| `CHAT-A6-NID` | Nid fermé, entrée de gamme | 99,00 € | 31,99 € | [1005010285586174](https://fr.aliexpress.com/item/1005010285586174.html) |
| `CHAT-G1-POTEAU42` | Griffoir vertical 42 cm | 44,90 € | 15,45 € | [1005012856522726](https://fr.aliexpress.com/item/1005012856522726.html) |
| `CHAT-G3-FEUILLE` | Griffoir mural feuille | 44,90 € | 16,19 € | [1005013045782601](https://fr.aliexpress.com/item/1005013045782601.html) |
| `CHAT-G4-SOURIS` | Griffoir mural souris | 34,90 € | 11,19 € | [1005010535976447](https://fr.aliexpress.com/item/1005010535976447.html) |
| `CHAT-G5-PLANCHE2` | Planche murale, lot de 2 | 39,90 € | 12,79 € | [1005012941049122](https://fr.aliexpress.com/item/1005012941049122.html) |
| `CHAT-M1-PARCOURS3` | Parcours mural bois, pont et cachette | 119,00 € | 34,34 € | [1005013004868734](https://fr.aliexpress.com/item/1005013004868734.html) (Pologne) |
| `CHAT-M2-PARCOURS5` | Parcours mural en pin massif | 149,00 € | 33,47 € | [1005012961240617](https://fr.aliexpress.com/item/1005012961240617.html) (France) |
| `CHAT-M3-HAMAC` | Hamac mural | 49,90 € | 18,19 € | [1005011761871992](https://fr.aliexpress.com/item/1005011761871992.html) |
| `CHAT-B1-HERBE` | Herbe à chat séchée | 9,90 € | 3,09 € | [1005007306677428](https://fr.aliexpress.com/item/1005007306677428.html) |

La référence est aussi attachée à chaque fiche Shopify dans le métachamp `sourcing.aliexpress_ref`, donc elle se retrouve depuis l'admin sans revenir ici.

## Ce que le mapping ne règle pas, et qui reste ouvert

- **Aucune des 14 nouvelles fiches n'a d'image.** Elles sont en vente avec une galerie vide. C'est le point le plus visible pour un visiteur.
- **Le gabarit de fiche dessiné ne s'applique qu'à `le-massif`.** Les 14 autres rendent avec le gabarit Horizon par défaut.
- **Les 2 bundles restent en DRAFT** et leurs prix sont à refaire : depuis le passage du Massif à 249 €, le Bundle Salon à 299 € coûte plus cher que ses composants achetés séparément (293,90 €).
- **Le délai de livraison n'est toujours pas constaté**, donc aucune fiche ne l'annonce. Il se lèvera à la première commande réelle.
