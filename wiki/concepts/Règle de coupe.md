---
type: concept
title: Règle de coupe
aliases: [Règle de coupure, Critère de coupe, Couper un produit, Kill rule, Cut rule]
topics: [[[Acquisition payante]]]
cerveaux: [INTENTION, META]
knowledge_domain: ecommerce
relations:
  - {type: utilise, target: "[[ROAS]]"}
created: 2026-08-08
updated: 2026-08-23
tags: [google-ads, achat-media, arbitrage-budget]
---

# Règle de coupe

## Définition synthétique

La règle de coupe est le critère décidé à l'avance qui tranche, référence par référence, entre trois issues : couper le produit, baisser son enchère, ou le laisser tourner. Elle existe pour retirer l'arbitrage à l'humeur du moment — sans seuil écrit, on coupe trop tôt un produit qui n'avait pas de données, ou on laisse saigner un produit qui n'en aura jamais. Une règle de coupe se compose toujours de deux morceaux : une période d'observation pendant laquelle on ne touche à rien, puis un critère chiffré appliqué aux données accumulées.

## Points importants

- **Période d'observation d'abord.** La source recommande de laisser tourner 15 à 20 jours avant toute optimisation, le temps d'accumuler des données ; l'objectif déclaré de cette phase est de collecter de la donnée au moindre coût, pas d'être rentable (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:43:17) `asserted`.
- **Trois issues, pas deux.** Couper n'est pas la seule option : sur un produit qui dépense trop cher pour ce qu'il rapporte, l'auteur recommande d'abord de baisser le CPC et de prolonger l'observation (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:47:12) `asserted`.
- **Critère chiffré de coupe** : un produit ayant dépensé environ 1,5 fois son prix de vente sans aucune vente — ou avec un ROAS catastrophique et une perte trop lourde — se coupe (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:00) `asserted`.
- **Le prix de vente déplace le seuil.** Plus un produit est cher, plus il coûte normalement de dépense publicitaire avant de produire une vente : un article à prix élevé tolère une dépense supérieure avant verdict (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:00) `asserted`.
- **Grille synthétique de l'auteur** : au break-even ou légèrement en perte, on laisse tourner ; trop en perte, on coupe ; rentable, on passe au scaling par [[Isolement produit gagnant]] (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:48:09) `asserted`.
- **Ce sont des repères de formateur.** Le 1,5×, les 15-20 jours et les paliers de dépense sont des recommandations commerciales d'un vendeur d'accompagnement, pas des mesures publiées. Le seul seuil qui fasse autorité pour une boutique donnée est celui recalculé sur ses propres marges et son propre ROAS break-even (voir [[ROAS]]).

> [!warning] Ligne licite / ligne interdite (gate HALAL)
> - **Licite** : sauver un produit en baissant l'enchère, en corrigeant son titre et sa description de flux, ses images, son prix réel ou son offre.
> - **Interdit** : sauver un produit non rentable par un prix barré fictif, une promotion qui n'en est pas une, un compteur de stock ou de temps inventé, ou des avis fabriqués. Un produit qui ne tient que par un mensonge se coupe, il ne se rattrape pas.

## Méthodes

1. **Ne rien toucher pendant la fenêtre d'observation** (15 à 20 jours selon la source), sauf réglage d'enchère destiné à obtenir une dépense exploitable — trop basse, aucune donnée n'arrive.
2. **Trier les produits par nombre de clics** pour ne juger que ceux ayant du volume ; les colonnes utiles sont clics, coût, impressions, CTR, CPC moyen, conversions, taux de conversion, valeur de conversion et valeur de conversion sur coût (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:43:46, @00:45:39) `asserted`.
3. **Appliquer le critère** : dépense rapportée au prix de vente, présence ou absence de vente, ROAS observé contre ROAS break-even.
4. **Choisir l'issue** : couper (exclure le produit de la campagne), baisser l'enchère et prolonger, ou laisser tourner.
5. **Recalibrer le seuil sur sa propre marge** avant de le réutiliser : à marge faible, la tolérance de dépense est plus courte que celle citée dans la source.

## Chiffres

> [!caution] Conflit d'intérêt
> L'auteur de la source vend un accompagnement e-commerce. Tous les seuils ci-dessous sont des recommandations commerciales, jamais des mesures publiées. À recalibrer sur ses propres marges avant tout usage.

- 15 à 20 jours — durée d'observation avant optimisation — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:43:17)
- environ 1,5 × le prix de vente — dépense publicitaire sans vente au-delà de laquelle le produit se coupe — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:00)
- 70 € de dépense pour un produit vendu 30 €, zéro vente — exemple de coupe immédiate, soit plus de deux fois le prix de vente — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:48:34, @00:49:00)
- 70 € de dépense pour un produit vendu 200 € — exemple inverse : on attend encore, la dépense reste normale au regard du prix — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:00)
- 71 € de dépense, 125 clics, ROAS 0,63 (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:46:40), taux de conversion 1,2 % (@00:47:12) — produit réel affiché à l'écran, décision retenue : baisser le CPC de 0,50 € à 0,40 € (@00:47:12) et prolonger jusqu'à 100-110 € de dépense (@00:48:09) — vidéo publiée 2025-01-16 — `asserted`
- 50 € de dépense pour un produit vendu 30 €, sans vente — cas où l'auteur laisse encore sa chance au produit en baissant le CPC — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:27)

## Contradictions / points de vue

- **[[wiki/sources/2026-08-16-ecom-boss-module-05-d-quand-couper-sa-campagne-google-ads]] @00:00:00-00:01:19** : seconde source, règle en trois parties — fenêtre de **5 jours** sans rien toucher, seuil de data de **100-150 clics** avant tout jugement (taux de conversion Google typique 0,5-3 %), kill switch à **2× la marge nette** dépensée sans vente — `asserted`. Contredit la première source sur la fenêtre (5 j vs 15-20 j) et sur l'unité du seuil (marge nette vs prix de vente).
- **Arbitrage Raji 2026-08-23 — règle des trois verrous retenue pour le vault** : les trois conditions ci-dessus doivent être **toutes** remplies avant de couper, et elles se protègent entre elles (une marge de 10 € donne un kill switch de 20 € ≈ 60 clics : le verrou des 100 clics n'est pas ouvert, on ne coupe pas encore). L'unité marge nette est retenue parce qu'elle mesure la perte réelle — 2× la marge dépensée sans vente signifie qu'une vente immédiate ne rattraperait même pas la ligne. Les trois issues de la première source (couper / baisser l'enchère et prolonger / laisser tourner) sont **conservées** : le kill switch tranche la coupe, pas les deux autres sorties. Le 1,5× prix de vente devient repère historique. Décision promue dans `01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Pilotage_Encheres_et_Coupe.md`.
- **[[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:00** : seuil énoncé — environ 1,5 fois le prix de vente dépensé sans vente, on coupe — `asserted`.
- **[[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:27** : exemple donné trente secondes plus tard — 50 € dépensés sur un produit vendu 30 €, soit environ 1,7 fois le prix de vente, et l'auteur ne coupe pas mais baisse le CPC. Le seuil est donc appliqué comme un ordre de grandeur souple, pas comme une règle. À retenir : la valeur exacte n'a pas de portée, seul le principe « dépense rapportée au prix de vente » en a — les deux énoncés sont `asserted`.
- Aucune mesure indépendante ne vient appuyer ces seuils dans la source. Ils restent `asserted` et proviennent d'un vendeur de formation.

## Sources

- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:43:17 — fenêtre d'observation de 15 à 20 jours, objectif de collecte de données.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:43:46 et @00:45:39 — colonnes à activer dans l'interface et tri par clics avant analyse.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:47:12 — arbitrage en direct sur un produit à ROAS 0,63 : baisse de CPC plutôt que coupe.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:48:09 — grille break-even / trop en perte / rentable.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:00 — critère de 1,5 × le prix de vente et effet du prix du produit sur le seuil.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:27 — application souple du seuil et récapitulatif des ajustements d'enchère.

> Les horodatages absents de la liste de claims de la page source sont lus directement dans le transcript brut de la même vidéo. Ils portent le label `asserted` — affirmation de l'auteur, sans mesure publiée. Aucun label n'a été relevé.

## Concepts liés

- [[ROAS]] — relation déclarée `utilise` : le ROAS observé, comparé au ROAS break-even, est la mesure sur laquelle la décision se prend.
- [[Isolement produit gagnant]] — voisinage opérationnel, aucune relation déclarée : c'est la quatrième issue, réservée aux produits que la règle de coupe a validés comme rentables.
- [[CPC]] — voisinage opérationnel, aucune relation déclarée : baisser l'enchère est l'issue intermédiaire entre laisser tourner et couper.
