---
type: concept
title: Shopping Standard vs Performance Max
aliases: [PMax, Performance Max, Shopping Standard, Choix de type de campagne]
topics: [[[Acquisition payante]]]
cerveaux: [INTENTION, META]
knowledge_domain: ecommerce
relations:
  - {type: dépend_de, target: "[[Phase d'apprentissage]]"}
created: 2026-08-11
updated: 2026-08-26
tags: [google-ads, google-shopping, campagne, lancement]
---

# Shopping Standard vs Performance Max

## Définition synthétique

Deux types de campagne Google pour vendre un catalogue. **Shopping Standard** diffuse sur l'inventaire Shopping et laisse l'annonceur voir et arbitrer produit par produit. **Performance Max** confie à Google la diffusion sur tous ses inventaires à la fois (Shopping, Search, YouTube, Display, Gmail, Discover) et optimise en boîte noire à partir des signaux de conversion du compte. Le choix n'est pas une question de puissance mais de **matière première** : PMax a besoin d'un historique pour avoir quelque chose à optimiser.

## Points importants

- **Démarrer en Shopping Standard tant qu'on n'a pas de données.** PMax est décrit comme puissant mais inadapté à un compte sans historique (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:40:22) `asserted`.
- **Le critère de bascule est un stock de données, pas une durée.** C'est la même contrainte que celle qui gouverne le passage au ROAS cible — voir [[Phase d'apprentissage]] et [[Stratégie d'enchère]].
- **Standard rend l'arbitrage possible, PMax le retire.** Couper un produit, baisser son enchère, isoler un gagnant — tout ce que décrivent [[Règle de coupe]] et [[Isolement produit gagnant]] suppose de voir la performance référence par référence. Une campagne en boîte noire prive de ces gestes.
- **Le prérequis commun aux deux : un suivi de conversion fiable.** PMax n'optimise que sur le signal qu'il reçoit ; un pixel désynchronisé le fait optimiser sur du vide — voir [[Suivi de conversion]].

> [!caution] Portée de la recommandation
> La source pose ce choix comme une règle de démarrage sans le chiffrer et sans comparer les deux types sur un même compte. Aucun seuil de bascule (volume de conversions, durée, dépense) n'est donné. À traiter comme un ordre de marche, pas comme un résultat mesuré.
- **Seuil d'ouverture de Performance Max** : quand le **taux d'impression sur le réseau de recherche atteint 80 à 95 %**, c'est-à-dire quand il n'y a plus de part de marché à prendre en Search et Shopping (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-11-15-les-quatre-campagnes]] @00:00:28) `asserted`.
- **Répartition de budget** : 80 % Shopping, 20 % Search (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-11-15-les-quatre-campagnes]] @00:00:17) `asserted`.

## Méthodes

1. **Lancer en Shopping Standard**, enchère au CPC manuel, le temps de la [[Phase d'apprentissage]].
2. **Vérifier le suivi de conversion avant tout**, sinon aucune donnée accumulée n'a de valeur.
3. **Faire les arbitrages produit par produit** pendant la phase Standard : c'est la seule fenêtre où ils sont possibles.
4. **N'envisager PMax qu'une fois l'historique constitué**, et fixer d'avance ce qu'on cherche à y gagner — sinon on échange de la visibilité contre de la portée sans savoir ce qu'on mesure.

## Sources

- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:40:22 — démarrer en Shopping Standard, PMax inadapté à un compte sans historique.

## Concepts liés

- [[Phase d'apprentissage]] — relation déclarée `dépend_de` : c'est l'absence d'historique qui disqualifie PMax au lancement.
- [[Google Shopping]] — voisinage : l'inventaire commun aux deux types de campagne.
- [[Stratégie d'enchère]] — voisinage : même logique de bascule manuelle → automatique une fois les données accumulées.
- [[Règle de coupe]] · [[Isolement produit gagnant]] — voisinage : les gestes d'arbitrage que seule la campagne Standard rend possibles.
- [[Suivi de conversion]] — voisinage : le signal sans lequel l'automatisation optimise à l'aveugle.
