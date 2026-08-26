---
type: concept
title: ROAS
aliases: [Retour sur dépense publicitaire, Return On Ad Spend, ROAS break-even, Valeur de conversion sur coût]
topics: [[[Acquisition payante]]]
cerveaux: [INTENTION, META, NICHE]
knowledge_domain: ecommerce
relations: []
created: 2026-08-08
updated: 2026-08-26
tags: [google-ads, rentabilite, metrique, break-even]
---

# ROAS

## Définition synthétique

Le ROAS est le rapport entre le chiffre d'affaires attribué à une campagne et ce que cette campagne a coûté en média : ROAS = valeur de conversion / dépense publicitaire. Dans l'interface Google Ads, il se lit dans la colonne « valeur de conv. / coût ». C'est un rendement média brut, pas une marge : il ignore le coût d'achat des produits, les frais de transaction, la livraison et les remboursements. Pour une boutique Shopify FR, il ne sert à décider quoi que ce soit qu'une fois comparé au seuil propre à la boutique, le ROAS break-even.

## Points importants

- Le ROAS est la mesure de sortie du média payant : la colonne « valeur de conversion sur coût » de Google Ads, à surveiller avec le nombre de conversions et le taux de conversion (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:44:43) `asserted`.
- **Un ROAS de 1 n'est pas l'équilibre.** À ROAS 1, la campagne a rendu autant qu'elle a coûté en publicité, donc rien n'a été perdu *hors coût produit* — mais le coût produit, lui, est bien sorti de la caisse. La perte réelle est du montant du coût produit (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:46:07) `asserted`.
- Le ROAS ne se compare jamais à 1 mais au ROAS break-even de la boutique, qui dépend de sa marge : deux boutiques peuvent afficher le même ROAS, l'une gagner de l'argent et l'autre en perdre.
- Le ROAS conditionne les décisions d'arbitrage : au-dessus du break-even, le produit devient candidat à l'isolement puis au scaling ; très en dessous et sans perspective, il se coupe (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:57) `asserted`.
- Un ROAS légèrement insuffisant mais stable n'est pas forcément coupé : l'auteur laisse tourner un produit à ROAS 1 pour continuer à accumuler de la donnée, en assumant une perte contenue (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:46:40) `asserted`.
- Le ROAS sert aussi de cible d'enchère une fois le compte alimenté en données — voir [[Stratégie d'enchère]] (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:18) `asserted`.

> [!warning] Ligne licite / ligne interdite (gate HALAL)
> - **Licite** : faire monter le ROAS par une meilleure offre réelle, un meilleur prix, une page produit plus claire, un délai de livraison vrai et tenable, une preuve authentique.
> - **Interdit** : faire monter le ROAS par de faux avis, une fausse rareté, un compteur de stock inventé ou un prix barré fictif. Un ROAS acheté au prix d'un mensonge est un chiffre nul aux yeux du gate.
- **La rentabilité prime sur le ROAS** : « on est là pour faire de la rentabilité, c'est ça la métrique primordiale » — un ROAS de 2 peut valoir mieux qu'un ROAS de 4 selon la structure de coûts (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-01-03-fondamentaux]] @00:01:29) `asserted`.
- **Condition de scaling** : n'augmenter le budget que si le ROAS dépasse le **ROAS break-even** (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-17-21-analyser-scaler-deleguer]] @00:00:26) `asserted`.

## Méthodes

### Calculer le ROAS break-even AVANT de lancer

Le ROAS break-even est le ROAS auquel la campagne ne fait ni gagner ni perdre d'argent, une fois retranchés le coût produit et les frais. Il se calcule à partir de la marge de la boutique, donc **avant** la première dépense : sans lui, aucun chiffre affiché dans Google Ads n'est interprétable, puisqu'on ignore à partir de quel niveau le produit devient rentable. Formule générale, hors source et sans chiffre : ROAS break-even = 1 / taux de marge brute (marge brute rapportée au prix de vente TTC encaissé). Plus la marge est faible, plus le seuil est haut.

L'auteur insiste sur l'importance de ce calcul et renvoie à un tableur qu'il distribue lui-même (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:44:43) `asserted`.

### Le calcul Qamar du break-even (canal Meta — fusion du 2026-08-15)

Même seuil, formalisé côté interruption (module 6 Qamar, vidéo 077 ; source : [[wiki/sources/2026-07-20-qamar-coachings-groupes]] et raw 077) :

1. Coût total unitaire = prix produit + livraison (ex. 3 + 4 = 7 EUR).
2. Prix de vente = coût x3-4, arrondi en ,99/,90 ([[Valeur perçue et marge x3]]).
3. Ajouter une **marge de sûreté de 7 %** (frais Shopify/Stripe/apps).
4. → ROAS BE = **1,43** dans l'exemple : 100 EUR de pub doivent rapporter 143 EUR de CA.

Règles associées (`cited`) : viser un ROAS BE **≤ 1,3-1,4** — cela impose un produit à forte valeur perçue ; « le ROAS prime sur tous les autres KPI : vous pouvez avoir une KPI considérée comme mauvaise et être en très bonne rentabilité » (077, [01:32]) ; les seuils de scaling s'expriment en **multiples du BE** (1,5× BE → +20 % de budget ; 2× BE → +40-50 %) ; la marge compte plus que le CA — Facebook sous-trace les ventes, vérifier la rentabilité réelle en caisse, pas dans le reporting. Convergence totale avec la règle Yass Fox ci-dessus : deux corpus, deux canaux, le même pivot.

### Lire un ROAS observé

- Comparer au break-even, jamais à 1.
- Croiser avec le nombre de conversions : un ROAS calculé sur une conversion ou deux ne dit presque rien.
- Tenir compte de l'attribution fractionnaire : Google répartit une conversion entre plusieurs produits quand le visiteur clique sur une annonce puis achète autre chose, ce qui produit des nombres de ventes à virgule (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:46:07) `asserted`.

## Chiffres

> [!caution] Conflit d'intérêt
> L'auteur de la source vend un accompagnement e-commerce. Les seuils ci-dessous sont des recommandations commerciales illustratives, jamais des mesures publiées. À recalibrer sur ses propres marges.

- 93 € de valeur de conversion pour 89 € de dépense — produit réel affiché à l'écran, ROAS décrit comme 1 par l'auteur — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:46:07)
- 20 € — coût produit pris en exemple sur ce même produit, soit la perte réelle malgré un ROAS de 1 — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:46:07)
- ROAS 0,63 — deuxième produit affiché : 44 € de chiffre d'affaires pour 71 € de dépense, 125 clics, un peu plus d'une conversion — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:46:40)
- taux de conversion 1,2 % — même produit, valeur lue à l'écran une réplique plus loin — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:47:12)
- ROAS 1,5 et 2 — exemples de ROAS cités comme situés au-dessus du break-even, donc candidats à l'isolement — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:57)
- ROAS cible 250 % (soit 2,5) — valeur donnée en exemple de consigne à Google en enchère au ROAS cible — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:45)
- environ 50 ventes — volume de données au-delà duquel l'auteur autorise le passage au ROAS cible — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:18)

## Contradictions / points de vue

- **[[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:45** : un ROAS cible générique (250 %) est proposé comme consigne d'enchère, sans référence à la structure de coûts de la boutique — `asserted`.
- **[[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:44:43 et @00:46:07** : la même source affirme par ailleurs que le seuil pertinent est le ROAS break-even, propre à chaque boutique et à sa marge. Les deux énoncés coexistent dans la vidéo ; le second prime, une cible chiffrée universelle n'ayant pas de sens si la marge n'est pas connue — les deux énoncés sont `asserted`.
- **[[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:43:17 et @00:47:43** : point de vue assumé de l'auteur — en phase d'apprentissage, un ROAS sous le break-even est accepté, l'objectif déclaré étant la collecte de données au moindre coût et non la rentabilité immédiate. Ce parti pris suppose une trésorerie capable d'absorber la perte initiale ; la vidéo ne chiffre pas cette capacité — `asserted`.

## Sources

- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:41:18 — le ROAS comme cible d'enchère après accumulation de données.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:44:43 — où lire le ROAS dans l'interface, et nécessité de calculer le break-even.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:46:07 — démonstration chiffrée qu'un ROAS de 1 est une perte égale au coût produit.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:46:40 — arbitrage sur un produit à ROAS 1 puis lecture d'un produit à ROAS 0,63.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:57 — le ROAS au-dessus du break-even comme porte d'entrée de l'isolement.

> Les horodatages absents de la liste de claims de la page source sont lus directement dans le transcript brut de la même vidéo. Ils portent le label `asserted` — affirmation de l'auteur, sans mesure publiée. Aucun label n'a été relevé.

## Concepts liés

- [[Règle de coupe]] — relation entrante déclarée `utilise` : la décision de couper, baisser l'enchère ou laisser tourner se prend en lisant le ROAS contre le break-even.
- [[Isolement produit gagnant]] — relation entrante déclarée `depend_de` : un produit ne sort en campagne dédiée qu'au-dessus du ROAS break-even.
- [[CPC]] — voisinage opérationnel, aucune relation déclarée : le CPC est le coût d'entrée dont dépend mécaniquement le ROAS de sortie.
