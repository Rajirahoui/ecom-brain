---
type: releve
title: Relevé prix canapés trois places FR
niche: arbre-a-chat
releve_le: 2026-09-01
source: ikea.fr
tags: [ecom, sourcing, copy, arbre-a-chat]
---

# Relevé prix canapés trois places, France

> [!info] À quoi il sert
> Il chiffre l'angle « coût évité » du 5e bullet des fiches produit. Aucun montant de canapé n'entre dans une fiche sans venir d'ici. Sans relevé à jour, le bullet perd sa moitié droite et retombe sur le seul 14,90 € du poteau, qui est notre prix à nous.

## Ce qui a été relevé le 2026-09-01

Page catégorie « Canapés 3 places » de **ikea.com/fr/fr**, 22 références affichées avec un prix.

| mesure | valeur |
|---|---|
| minimum | **249 €** |
| premier quartile | 344 € |
| **médiane** | **499 €** |
| troisième quartile | 689 € |
| maximum | **1 149 €** |
| moyenne | 548 € |

Série complète, en euros : 249, 249, 299, 327, 329, 349, 399, 399, 399, 399, 499, 499, 499, 549, 599, 649, 669, 749, 799, 849, 1 149, 1 149.

Une housse à 99,95 € apparaissait dans la liste, elle est écartée du calcul, ce n'est pas un canapé.

## Ce que le relevé autorise à écrire, et ce qu'il interdit

**Autorisé**, à condition de citer l'enseigne et la date :
- « à partir de 249 € », « 499 € en valeur médiane », « jusqu'à 1 149 € »
- « le canapé trois places le moins cher d'IKEA coûte 249 € »

**Interdit :**
- parler d'un « prix moyen du canapé en France ». Le relevé porte sur **une** enseigne, pas sur le marché.
- reprendre les fourchettes de blogs (300 à 5 000 €, 800 à 3 000 €) : aucune n'est une source primaire.
- poser le montant à côté du prix produit. Un « économisez 1 099 € » collé au prix se lit comme une réduction et tombe sous l'encadrement Omnibus. Le montant reste dans la liste des bénéfices, formulé en coût évité.

## Pourquoi IKEA, et pourquoi c'est un choix conservateur

IKEA tient le bas du marché français. Un chiffre relevé chez elle **sous-estime** ce que paie réellement le persona du BRIEF, qui achète plus haut de gamme. L'argument est donc plus solide que le chiffre ne le dit, jamais l'inverse. Conforama, BUT, Maisons du Monde et Alinéa ont été tentés le même jour : leurs pages de catégorie rendent leur liste en JavaScript et ne livrent aucun prix au scrape. Habitat n'a rendu qu'une ligne.

## À redater

Un relevé de prix vieillit. Le refaire avant toute reprise du bullet, et au moins à chaque passe SEO. Commande utilisée :

```bash
firecrawl scrape "https://www.ikea.com/fr/fr/cat/canapes-3-places-10663/" --format markdown
```
