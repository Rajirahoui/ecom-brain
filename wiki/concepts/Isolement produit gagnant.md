---
type: concept
title: Isolement produit gagnant
aliases: [Isolement, Campagne d'isolement, Isoler un winner, Winner isolation, Isolement de produit]
topics: [[[Acquisition payante]]]
cerveaux: [INTENTION, META]
knowledge_domain: ecommerce
relations:
  - {type: depend_de, target: "[[ROAS]]"}
created: 2026-08-08
updated: 2026-08-08
tags: [google-ads, google-shopping, scaling, achat-media]
---

# Isolement produit gagnant

## Définition synthétique

L'isolement consiste à sortir un produit devenu rentable de la campagne d'origine pour le placer seul dans une campagne dédiée, avant de tenter de monter son budget. Tant qu'un gagnant partage une campagne avec des dizaines de références moyennes, son budget et son enchère lui sont disputés et ses résultats sont noyés dans une moyenne. L'isoler lui donne son propre budget, sa propre enchère et une lecture propre de ses chiffres — c'est la condition d'un scaling qu'on peut piloter au lieu de subir.

## Points importants

- L'isolement est la quatrième issue de l'arbitrage produit, après couper, baisser l'enchère et laisser tourner : elle est réservée aux produits qui s'en sortent bien (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:57) `asserted`. Les trois autres issues sont dans [[Règle de coupe]].
- **Pourquoi isoler** : dans une campagne dédiée, le budget quotidien et l'enchère servent un seul produit. La campagne mère ne dilue plus la dépense entre un gagnant et les références qui ne convertissent pas, et le pilotage se fait sur des chiffres non mélangés.
- **Conditions d'entrée citées** : ROAS au-dessus du ROAS break-even, au moins 3 à 4 conversions et au moins 100 clics — la double exigence de volume sert à écarter les faux gagnants, un ROAS calculé sur une conversion ne prouvant rien (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:50:25) `asserted`.
- **Deux mises en œuvre citées** : créer la nouvelle campagne puis exclure d'un bloc tous les produits et n'en réactiver que les gagnants via leur ID Shopify ; ou passer par des custom labels dans le flux produit, méthode décrite comme plus complexe mais qui donne une segmentation propre du catalogue (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:50:25, @00:50:54, @00:51:22) `asserted`.
- **L'isolement n'est pas le scaling** : il prépare le terrain. Une fois le produit isolé, il devient optimisable puis scalable ; la source renvoie explicitement la phase de scaling à une autre vidéo et n'en donne pas la méthode (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:51:22) `asserted`.
- Les seuils d'entrée sont des repères de formateur, pas des mesures. Le seul seuil qui fasse foi pour une boutique donnée est son propre ROAS break-even (voir [[ROAS]]).

> [!warning] Ligne licite / ligne interdite (gate HALAL)
> - **Licite** : monter le budget d'un produit qui convertit vraiment, améliorer sa page, ses images, son offre réelle, sa preuve authentique, et tenir le délai de livraison annoncé lorsque le volume augmente.
> - **Interdit** : accompagner la montée en volume de faux avis fraîchement ajoutés, d'un compteur de stock ou de temps inventé, d'un prix barré fictif, ou d'un délai annoncé qu'un volume plus élevé rendrait intenable. Un produit qu'on scale doit rester tenable en logistique comme en vérité.

## Méthodes

1. **Attendre les conditions d'entrée** : ROAS au-dessus du break-even, volume de clics et de conversions suffisant pour que le résultat ne soit pas un artefact.
2. **Créer une campagne Shopping neuve** sur le même schéma que la campagne mère : enchère au CPC manuel, budget quotidien propre (voir [[Stratégie d'enchère]]).
3. **Restreindre la campagne au ou aux gagnants**, par exclusion massive puis réactivation par ID Shopify, ou par custom label dans le [[Flux produit]].
4. **Exclure ces mêmes produits de la campagne mère** pour éviter que les deux campagnes ne se concurrencent sur les mêmes requêtes.
5. **Optimiser dans la campagne isolée** : enchère et budget se règlent désormais sans compromis avec le reste du catalogue.

## Chiffres

> [!caution] Conflit d'intérêt
> L'auteur de la source vend un accompagnement e-commerce. Les seuils ci-dessous sont des recommandations commerciales, jamais des mesures publiées. À recalibrer sur ses propres marges.

- au moins 3 à 4 conversions — condition d'entrée en isolement — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:50:25)
- au moins 100 clics — condition d'entrée en isolement, pour confirmer qu'il s'agit d'un vrai gagnant — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:50:25)
- ROAS supérieur au ROAS break-even — condition d'entrée ; exemples de valeurs citées comme au-dessus du seuil : 1,5 et 2 — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:57, @00:50:25)
- 50 à 150 € de dépense cumulée — fourchette citée pour les produits qui « s'en sortent bien » et deviennent candidats à l'isolement — vidéo publiée 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:57)

## Sources

- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:49:57 — l'isolement comme quatrième issue, profil de dépense et de ROAS des candidats.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:50:25 — conditions d'entrée chiffrées et exclusion des autres produits.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:50:54 — alternative des custom labels dans le flux.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:51:22 — mise en œuvre par ID produit et renvoi de la phase de scaling hors de cette vidéo.

> Les horodatages absents de la liste de claims de la page source sont lus directement dans le transcript brut de la même vidéo. Ils portent le label `asserted` — affirmation de l'auteur, sans mesure publiée. Aucun label n'a été relevé.

## Concepts liés

- [[ROAS]] — relation déclarée `depend_de` : sans ROAS supérieur au break-even, il n'y a pas de gagnant à isoler.
- [[Règle de coupe]] — voisinage opérationnel, aucune relation déclarée : même arbitrage, issue opposée.
- [[Flux produit]] — voisinage opérationnel, aucune relation déclarée : les custom labels qui servent à segmenter les gagnants se posent dans le flux.
- [[Stratégie d'enchère]] — voisinage opérationnel, aucune relation déclarée : la campagne isolée se relance avec son propre mode d'enchère et son propre budget.
