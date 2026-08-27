---
type: entity
title: Fullstack (thème Shopify)
aliases: [Thème Fullstack, Fullstack theme]
topics: []
knowledge_domain: ecommerce
cerveaux: [TECHNIQUE]
relations:
  - {type: utilise, target: "[[Shopify]]"}
created: 2026-08-27
updated: 2026-08-27
tags: [shopify, theme, build, outil]
---

# Fullstack (thème Shopify)

## Définition synthétique

Thème Shopify **alternatif** — vendu hors du Theme Store, ce que la plateforme tolère — distribué à La Meute dans le cadre d'un partenariat annoncé. Sa thèse : rassembler nativement les fonctionnalités qui exigeraient sinon une vingtaine d'applications.

## Points importants

- **Trois familles de thèmes** : gratuits (vides mais neutres), payants du Theme Store (vides aussi, orientés par typologie de produit), et **alternatifs** comme celui-ci.
- ⭐ **Le raisonnement économique sous-jacent est vérifiable indépendamment** : la bibliothèque de thèmes Shopify est faite pour fonctionner avec la bibliothèque d'applications, une boutique installe **20 à 30 applications en moyenne**, et chacune est un coût fixe mensuel. Un thème qui les remplace attaque ce modèle — c'est pourquoi il ne peut pas être vendu sur la place de marché.
- **Règle d'inclusion annoncée** : « si 80 % de nos utilisateurs peuvent avoir besoin d'une feature, on la met dans le thème ».
- **Argument de performance** : une fonctionnalité non utilisée **n'est pas chargée**, donc sans poids pour Google.
- **S'appuie sur les blocs imbriqués** de Shopify (blocs dans des blocs), ce qui rend la mise en page libre.

## Contradictions / points de vue

- ⚠️ **Toutes les claims de performance viennent du vendeur.** « Centaines d'A/B tests », « marques générant plusieurs millions », « positionné n°1 en France par son nombre d'avis » : `asserted` par une partie qui vend, dans une leçon qu'elle anime. **Non reprises comme mesures.** Ce qui reste utilisable est le raisonnement sur le modèle économique de Shopify, vérifiable ailleurs.
- 🔓 **Question ouverte pour le vault** : le chantier « socle thème maison » (mémoire projet du 2026-08-26) est en pause, **bloqué sur le nom du thème payant que Raji possède**. Si c'est celui-ci, le chantier se débloque et la décision « fork Horizon » mérite d'être rejouée — un thème alternatif riche couvre une partie de ce que le socle maison devait construire. Sinon, il reste un **candidat de teardown**. Question posée le 27/08, non résolue.

## Sources

- [[wiki/sources/2026-08-27-la-meute-app-creer-sa-boutique-01-09-fondations-et-contenu]] @00:01:56 — le modèle économique de Shopify et les trois familles de thèmes.
- [[wiki/sources/2026-08-27-la-meute-app-creer-sa-boutique-01-09-fondations-et-contenu]] @00:03:46 — la thèse du thème alternatif et la règle des 80 %.

## Concepts liés

- [[Shopify]] — `utilise` : le thème est la couche de présentation de la plateforme.
