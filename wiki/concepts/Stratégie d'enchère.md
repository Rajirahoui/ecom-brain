---
type: concept
title: Stratégie d'enchère
aliases: [Stratégie d'enchères, Bidding strategy, Enchère au CPC manuel, Maximiser les clics, ROAS cible, Target ROAS]
topics: [[[Acquisition payante]]]
cerveaux: [INTENTION, META]
knowledge_domain: ecommerce
relations:
  - {type: utilise, target: "[[CPC]]"}
created: 2026-08-08
updated: 2026-08-26
tags: [google-ads, google-shopping, achat-media, encheres]
---

# Stratégie d'enchère

## Définition synthétique

La stratégie d'enchère est le mode selon lequel une campagne décide combien payer pour chaque impression ou chaque clic, et ce qu'elle cherche à maximiser en échange. Elle se choisit à la création de la campagne et se change ensuite. Le vrai arbitrage n'est pas « quel mode est le meilleur » mais « de combien de données dispose le compte » : les modes automatiques ont besoin d'un historique de conversions pour fonctionner, les modes manuels n'en ont pas besoin mais exigent un pilotage humain produit par produit.

## Points importants

- Trois modes sont cités dans la source pour une campagne Shopping : **enchère au CPC manuel**, **maximiser les clics**, **ROAS cible** (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:40:52, @00:41:18, @00:41:45) `asserted`.
- **CPC manuel** — l'annonceur fixe lui-même l'enchère. Trop basse, la campagne ne dépense pas ; trop haute, elle ne peut pas être rentable. L'objectif énoncé est de payer le clic le moins cher possible tout en atteignant une dépense quotidienne minimale (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:40:52) `asserted`.
- **Maximiser les clics** — optimise le volume de trafic, pas la conversion. Le clic revient généralement moins cher, le taux de conversion est décrit comme moins bon, et l'enchère est **globale** : aucun réglage au niveau du produit (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:18) `asserted`. Usage cité : aller chercher du trafic, ponctuellement.
- **ROAS cible** — l'annonceur communique à Google un rendement visé et Google enchérit pour l'atteindre. Ne se lance pas à froid : il faut d'abord de la donnée (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:45) `asserted`.
- **Pourquoi le CPC manuel donne la main produit par produit** : l'enchère y est attachée à chaque référence du flux, alors que « maximiser les clics » applique une logique unique à toute la campagne. Sur un catalogue de cinquante références au prix, à la taille et à la concurrence différents, le CPC supportable diffère d'une référence à l'autre — seul le mode manuel permet d'en tenir compte (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:18, @00:41:45) `asserted`.
- **Règle de séquencement** : CPC manuel au lancement, ROAS cible seulement après accumulation de données — environ 50 ventes selon la source (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:18, @00:41:45) `asserted`. La condition préalable est un [[Suivi de conversion]] fiable : sans conversions remontées, aucun mode automatique n'a de matière.
- **Une enchère sous le marché ne diffuse pas** : à 40 centimes quand le marché est à 60, l'algorithme ne met pas l'annonce en avant. Remède : +10 à 15 centimes sur le CPC max (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-16-apres-le-lancement]] @00:00:46) `asserted`.

## Méthodes

- **Au lancement** : CPC manuel, enchère initiale posée à partir d'une estimation de marché (voir [[CPC]] § Méthodes), budget quotidien de départ défini, campagne laissée tourner le temps de collecter des données.
- **En cours de campagne** : ajuster l'enchère référence par référence — la baisser sur ce qui dépense sans convertir, la monter sur ce qui ne dépense pas faute d'être assez haut aux enchères (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:27) `asserted`. Les critères d'arbitrage sont dans [[Règle de coupe]].
- **Bascule vers l'automatique** : passer au ROAS cible une fois le volume de conversions atteint, en visant un rendement cohérent avec le ROAS break-even de la boutique et non avec une valeur générique (voir [[ROAS]]).

## Chiffres

> [!caution] Conflit d'intérêt
> L'auteur de la source vend un accompagnement e-commerce. Les seuils ci-dessous sont des recommandations commerciales, jamais des mesures publiées. À recalibrer sur ses propres marges.

- 20 €/jour — budget quotidien de départ recommandé en CPC manuel, marché FR — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:18)
- 0,10 € et 1,00 € — bornes citées comme fautives pour une enchère au clic : trop basse, pas de dépense ; trop haute, pas de rentabilité — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:40:52)
- environ 50 ventes — volume de conversions à partir duquel l'auteur autorise le passage en ROAS cible — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:18)
- ROAS cible 250 % — valeur donnée en exemple de consigne à Google — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:45)

## Contradictions / points de vue

- **[[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:18** : l'auteur affirme qu'en CPC manuel « ça s'optimise tout seul pour la conversion », par opposition à « maximiser les clics » qui ne serait pas optimisé pour la conversion. Formulation ambiguë et non étayée dans la vidéo : le CPC manuel est précisément le mode où l'annonceur, et non l'algorithme, fixe l'enchère. À ne pas reprendre telle quelle ; ce qui est vérifiable dans la source est la différence de granularité — enchère par produit contre enchère globale — `asserted`.

## Sources

- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:40:52 — description du CPC manuel et des bornes d'enchère.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:18 — maximiser les clics, granularité globale contre granularité produit, budget de départ, seuil de 50 ventes.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:45 — ROAS cible, condition de données, valeur d'exemple.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:27 — ajustement de l'enchère dans les deux sens en cours de campagne.

> Les horodatages absents de la liste de claims de la page source sont lus directement dans le transcript brut de la même vidéo. Ils portent le label `asserted` — affirmation de l'auteur, sans mesure publiée. Aucun label n'a été relevé.

## Concepts liés

- [[CPC]] — relation déclarée `utilise` : la stratégie d'enchère est le mécanisme qui fixe et pilote le coût par clic.
- [[Suivi de conversion]] — relation entrante déclarée `permet` : sans conversions remontées correctement, aucun mode automatique ne peut fonctionner.
- [[ROAS]] — voisinage opérationnel, aucune relation déclarée : le ROAS cible transforme la mesure de rendement en consigne d'enchère.
