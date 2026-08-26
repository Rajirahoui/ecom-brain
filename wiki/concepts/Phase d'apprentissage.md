---
type: concept
title: Phase d'apprentissage
aliases: [Fenêtre d'observation, Période d'apprentissage, Learning phase]
topics: [[[Acquisition payante]]]
cerveaux: [INTENTION, META]
knowledge_domain: ecommerce
relations:
  - {type: permet, target: "[[Règle de coupe]]"}
created: 2026-08-11
updated: 2026-08-26
tags: [google-ads, achat-media, donnees, lancement]
---

# Phase d'apprentissage

## Définition synthétique

La phase d'apprentissage est la fenêtre initiale d'une campagne pendant laquelle on **ne touche à rien** et où l'objectif déclaré n'est pas la rentabilité mais l'accumulation de données au moindre coût. Elle existe parce qu'aucune décision d'arbitrage — couper, baisser l'enchère, isoler — n'a de sens sur trois clics : il faut d'abord un volume interprétable. C'est la moitié amont de la [[Règle de coupe]], dont la moitié aval est le critère chiffré.

## Points importants

- **Durée indicative : 15 à 20 jours**, le temps d'accumuler des données avant toute optimisation (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:43:17) `asserted`.
- **L'objectif est explicitement la donnée, pas le profit.** Un [[ROAS]] sous le break-even est accepté pendant cette fenêtre — c'est le prix de l'information (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:43:17) `asserted`.
- **Elle conditionne le passage à l'enchère automatique.** Le ROAS cible ne s'active qu'une fois environ 50 ventes accumulées ; avant ça, l'enchère reste au CPC manuel — voir [[Stratégie d'enchère]] (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:18) `asserted`.
- **Elle conditionne aussi le choix du type de campagne.** C'est l'absence d'historique qui disqualifie Performance Max au lancement — voir [[Shopping Standard vs Performance Max]].
- **Une seule intervention reste légitime pendant la fenêtre** : ajuster l'enchère pour obtenir une dépense exploitable. Une enchère trop basse ne produit aucune donnée, donc prolonge la phase au lieu de la terminer.

> [!caution] Ce que la source ne chiffre pas
> Accepter une perte pendant 15 à 20 jours suppose une trésorerie capable de l'absorber. La vidéo ne chiffre jamais cette capacité et ne pose aucun plancher de budget en dessous duquel la fenêtre ne produit rien d'exploitable. Les deux manques sont à combler avant d'appliquer la règle.
- **Ne jamais couper pendant l'apprentissage** : l'algorithme y teste délibérément des CPC bas, moyens et hauts, les résultats y sont erratiques par construction. Couper avant la fin fausse les données et fait passer à côté de campagnes viables (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-17-21-analyser-scaler-deleguer]] @00:01:29) `asserted`.

## Chiffres

> [!caution] Conflit d'intérêt
> L'auteur vend un accompagnement e-commerce. Les durées et seuils ci-dessous sont des recommandations commerciales, jamais des mesures publiées.

- 15 à 20 jours — durée d'observation avant toute optimisation — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:43:17)
- environ 50 ventes — volume de données au-delà duquel le passage au ROAS cible est autorisé — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:18)
- 20 €/jour — budget quotidien de départ cité, marché FR, chiffre 2025 — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:18)

## Sources

- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:43:17 — durée de la fenêtre et objectif déclaré de collecte.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:18 — budget de départ, CPC manuel, et seuil de 50 ventes avant ROAS cible.

## Concepts liés

- [[Règle de coupe]] — relation déclarée `permet` : sans fenêtre d'observation, le critère chiffré s'applique sur des données trop maigres pour trancher.
- [[ROAS]] — voisinage : la mesure qu'on accepte de voir sous le break-even pendant la phase.
- [[Stratégie d'enchère]] — voisinage : la sortie de phase est ce qui autorise l'enchère automatique.
- [[Shopping Standard vs Performance Max]] — voisinage : l'absence d'historique est l'argument du choix de campagne au lancement.
