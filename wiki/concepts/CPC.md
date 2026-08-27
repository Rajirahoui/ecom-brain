---
type: concept
title: CPC
aliases: [Coût par clic, Cost Per Click, CPC moyen, CPC max]
topics: [[[Acquisition payante]]]
cerveaux: [INTENTION, META]
knowledge_domain: ecommerce
relations: []
created: 2026-08-08
updated: 2026-08-27
tags: [google-ads, achat-media, metrique]
---

# CPC

## Définition synthétique

Le CPC est le prix payé pour un clic sur une annonce. Ce n'est pas un tarif affiché : c'est le résultat d'une enchère où l'annonceur fixe un plafond (CPC max) et constate ensuite un montant moyen réellement facturé (CPC moyen). Pour une boutique Shopify FR, le CPC est le prix d'entrée du trafic : il détermine combien coûte de faire venir 100 visiteurs, et donc à partir de quel taux de conversion et de quelle marge la campagne tient debout.

## Points importants

- Sur Google, l'annonceur paie au clic, pas à l'affichage : chaque visiteur amené a un coût unitaire connu à l'avance en ordre de grandeur (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:01:32) `asserted`.
- Le CPC se forme par enchère entre annonceurs positionnés sur le même produit. Beaucoup d'annonceurs face à peu de demande fait monter le CPC ; la logique inverse le fait descendre (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:02:03) `asserted`.
- La vidéo ne décrit que cette pression concurrentielle. La composante qualité/pertinence de l'annonce, qui intervient elle aussi dans le système d'enchères de Google, n'y est pas abordée — mention générale, hors source, sans chiffre.
- En enchère au CPC manuel, le plafond se règle produit par produit ; en « maximiser les clics », il est global et échappe à l'annonceur (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:18) `asserted`. Détail des modes : [[Stratégie d'enchère]].
- Le CPC est un levier bidirectionnel : on le baisse quand un produit dépense sans rentabilité, on le monte quand il ne dépense pas parce que l'enchère est trop basse (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:27) `asserted`.
- Quand aucun réglage de CPC ne rapproche le produit de la rentabilité, la décision bascule vers la coupe (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:57) `asserted`. Critère chiffré : [[Règle de coupe]].

> [!warning] Ligne licite / ligne interdite (gate HALAL)
> - **Licite** : améliorer le rapport CPC / conversion par un meilleur titre de flux, une meilleure image, un prix réellement compétitif, une offre vraie.
> - **Interdit** : gonfler le taux de clic ou le taux de conversion par un prix barré fictif, une réduction qui n'a jamais existé, une fausse urgence ou un faux avis. Un CPC rentabilisé par un mensonge reste un mensonge.
- **Le CPC se relève sur Google Keyword Planner, jamais sur SEMrush** — « ce n'est pas la data exacte » — en moyenne du mot-clé le moins cher et du plus cher (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-ads-02-classer-ses-niches]] @00:00:49) `asserted`.
- **Un CPC max sous l'enchère du marché empêche la diffusion** : c'est la cause n°1 d'une campagne sans impressions ni clics ; remède, +10 à 15 centimes (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-16-apres-le-lancement]] @00:00:46) `asserted`.
- ⭐ **Le CPM d'une campagne de reciblage est faible** parce que l'audience est étroite et déjà qualifiée — c'est ce qui rend l'opération rentable là où l'acquisition froide ne le serait pas. Le clic Google payé une première fois se re-travaille bien moins cher. (source: [[wiki/sources/2026-08-27-la-meute-app-retargeting-augmenter-son-ca]] @00:04:31) — `asserted`

## Méthodes

- **Estimer le CPC avant de lancer** : consulter l'outil de planification des mots-clés de Google et un outil tiers de type SEMrush pour lire le CPC moyen du marché sur le mot-clé visé. L'auteur précise que ce chiffre est une estimation moyenne, pas la réalité du compte (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:42:47) `asserted`.
- **Relier CPC, taux de conversion, panier et marge** avant d'engager le budget. La chaîne se lit dans cet ordre : nombre de clics × CPC = dépense média ; nombre de clics × taux de conversion = ventes ; ventes × prix de vente = chiffre d'affaires ; chiffre d'affaires − dépense média − coût produit = marge. Le calcul complet mené dans la vidéo figure ci-dessous.
- **Régler l'enchère produit par produit** plutôt qu'en global dès qu'un catalogue contient des références de prix et de concurrence différents : l'exemple donné est un catalogue de cinquante plantes dont certaines sont plus grandes et plus disputées que d'autres (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:45) `asserted`. Le même raisonnement est repris plus loin sur l'écart entre un produit vendu 30 € et un produit vendu 200 € (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:00) `asserted` — voir [[Règle de coupe]].

## Chiffres

> [!caution] Conflit d'intérêt
> L'auteur de la source vend un accompagnement e-commerce. Tous les seuils chiffrés ci-dessous sont des recommandations commerciales illustratives, jamais des mesures publiées. À recalibrer sur ses propres marges avant tout usage.

- 0,20 à 0,30 € — CPC, ordre de grandeur donné en exemple pour une boutique FR — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:01:32)
- 30 € — dépense média pour 100 clics à 0,30 € — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:01:32)
- 2 % — taux de conversion retenu dans l'exemple, soit 2 ventes pour 100 clics — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:01:32)
- 60 € — chiffre d'affaires de l'exemple (2 ventes × produit à 30 €) — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:01:32)
- 40 € — dépense totale de l'exemple, coût produit inclus, pour 60 € de chiffre d'affaires, soit 20 € de marge — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:01:32, @00:02:03)
- 0,10 € et 1,00 € — bornes citées comme fautives : trop bas, la campagne ne dépense pas ; trop haut, elle n'est jamais rentable — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:40:52)
- 20 €/jour — budget quotidien de départ recommandé, marché FR — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:18)
- 0,50 € → 0,40 € — ajustement de CPC max opéré en direct sur un produit qui dépensait sans convertir — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:47:12)
- Plafond de travail : **0,70 €**, 1 € jugé trop cher pour un débutant — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-ads-04-trendtrack-adlibrary]] @00:08:24)
- SEMrush ajouterait environ **2 centimes** au CPC réel — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-ads-04-trendtrack-adlibrary]] @00:08:24)

## Sources

- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:01:32 — définit le CPC et déroule le calcul clics → conversions → chiffre d'affaires.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:02:03 — boucle le calcul sur la marge et explique la formation du CPC par l'enchère.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:18 — CPC manuel au lancement, main produit par produit, budget de départ.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:42:47 — estimation du CPC avant lancement par les outils de planification de mots-clés.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:27 — les deux sens d'ajustement du CPC.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:57 — bascule vers la coupe quand le CPC ne suffit plus.

> Les horodatages absents de la liste de claims de la page source sont lus directement dans le transcript brut de la même vidéo. Ils portent le label `asserted` — affirmation de l'auteur, sans mesure publiée. Aucun label n'a été relevé.
- [[wiki/sources/2026-08-27-la-meute-app-retargeting-augmenter-son-ca]] @00:04:31 — pourquoi le CPM de reciblage est bas.

## Concepts liés

- [[Stratégie d'enchère]] — relation entrante déclarée `utilise` : le choix du mode d'enchère est ce qui décide si le CPC est piloté à la main, produit par produit, ou délégué à Google.
- [[Règle de coupe]] — voisinage opérationnel, aucune relation déclarée : baisser le CPC est l'alternative à la coupe tant que le produit reste proche de l'équilibre.
- [[ROAS]] — voisinage opérationnel, aucune relation déclarée : le CPC est le coût d'entrée, le ROAS le rendement de sortie ; l'un ne se juge jamais sans l'autre.
- [[Retargeting]] — voisinage : le canal où le coût de contact s'effondre.
