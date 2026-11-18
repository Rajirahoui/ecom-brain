---
type: concept
title: Coût de test d'un produit
aliases: [Budget de test, Enveloppe par produit, CPC divisé par taux de conversion]
topics: [[[Acquisition payante]]]
cerveaux: [NICHE, INTENTION]
knowledge_domain: ecommerce
relations:
  - {type: utilise, target: "[[CPC]]"}
  - {type: utilise, target: "[[Taux de conversion]]"}
  - {type: permet, target: "[[Catalogue produit]]"}
created: 2026-08-26
updated: 2026-08-27
tags: [ecom, concept, budget, google-ads]
---

# Coût de test d'un produit

## Définition synthétique

Ce qu'il faut dépenser pour savoir si un produit vend, avant d'avoir vendu quoi que ce soit. La formule est directe :

> **coût de test = CPC moyen ÷ taux de conversion retenu**

Elle convertit deux métriques déjà relevées à l'intake (le CPC de la niche, une hypothèse de conversion) en **enveloppe minimale par produit**, donc en nombre de produits réellement testables avec un budget donné.

## Points importants

- **Un taux de conversion de 1 % signifie 100 clics avant une vente.** À 0,59 € de CPC, c'est 59 € pour tester un produit convenablement.
- **Le budget commande le nombre de produits, pas le catalogue.** Avec 400 €, on ne teste pas vingt produits à 59 € pièce.
- **Le taux de conversion retenu est une hypothèse, pas une mesure**, tant qu'aucun store n'est live. Il doit être écrit explicitement dans le calcul.
- **Le délai compte autant que le montant** : rien ne s'analyse avant 7 à 10 jours de diffusion, ce qui donne l'ordre de grandeur du budget quotidien.
- ⭐⭐ **L'équation de validation Google Ads : `CPC × multiplicateur de conversion < marge moyenne`.** Multiplicateur = 100 ÷ taux de conv (0,5 % = ×200, 1 % = ×100, 1,5 % = ×75). Si le coût d'un client dépasse la marge, on ne lance pas Google Ads sur ce produit. Le CPC vient du Keyword Planner en trois niveaux : validé au CPC bas = insuffisant, au CPC moyen = lançable, au CPC haut = excellent. Taux à retenir sans historique : 0,5 % (pessimiste), jamais l'optimiste. Exemple : 0,35 € × 200 = 70 € > 65 € de marge, refusé ; à 1 %, 0,35 € × 100 = 35 € < 65 €, testable. (source: [[raw/transcripts/2026-08-14-la-meute-13-13-google-ads-04-4-prerequis-avant-de-te-lancer]] @00:10:31) (source: [[raw/transcripts/2026-08-14-la-meute-13-13-google-ads-05-5-recherche-de-niche]] @00:08:01) `asserted`
- **Marge moyenne sans historique de ventes** : panier estimé = (8 × prix du produit principal + 2 × 2 × prix) ÷ 10, puis la marge sur ce panier. Exemple : produit à 40 € avec 20 € de marge. (source: [[raw/transcripts/2026-08-14-la-meute-13-13-google-ads-04-4-prerequis-avant-de-te-lancer]] @00:16:04) `asserted`
- **Un taux de conv faussé par le blog** : le trafic informationnel le fait baisser ; le calculer seulement sur les clics des mots-clés transactionnels (Search Console). (source: [[raw/transcripts/2026-08-14-la-meute-13-13-google-ads-05-5-recherche-de-niche]] @00:10:49) `asserted`
- **Un budget trop serré ne se traduit pas d'abord par des pertes mais par une non-diffusion** : un CPC max sous l'enchère du marché et la campagne ne sort pas.
- ⭐ **L'affiliation déplace le risque avant d'avoir la donnée.** On démarre une collaboration en commission pure et on ne passe au fixe qu'une fois qu'on sait qui rapporte combien — payer en fixe sans historique, « c'est jouer au casino ». Même logique que le coût de test : on n'engage un montant sûr qu'en face d'un rendement mesuré. (source: [[wiki/sources/2026-08-27-la-meute-app-marketing-influence-strategie-et-criteres]] @00:01:19) — `asserted`

## Méthodes

1. Relever le **CPC** de la niche — sur Google Keyword Planner, en moyenne du mot-clé le moins cher et du plus cher, jamais sur un outil tiers.
2. Poser le **taux de conversion de référence** (1 % ou 0,5 %) et l'écrire.
3. Diviser : `CPC ÷ taux` = coût de test unitaire.
4. Diviser le budget disponible par ce coût = **nombre de produits testables**.
5. Étaler sur 7 à 10 jours minimum par produit.

## Chiffres

- CPC 0,59 € ÷ CVR 1 % = **59 € pour tester un produit** — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-05-combien-de-produits-mettre]] @00:01:40)
- Budget 400 € face à vingt produits à 59 € = impossible — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-05-combien-de-produits-mettre]] @00:02:03)
- Pas d'analyse avant 7 à 10 jours de diffusion — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-17-21-analyser-scaler-deleguer]] @00:00:00)
- Reciblage : **45 ventes sur un mois pour 12 € de coût d'acquisition** — boutique de l'auteur, un seul mois, **non auditable** — 2026-03 — `asserted` — (source: [[wiki/sources/2026-08-27-la-meute-app-retargeting-augmenter-son-ca]] @00:09:35)

## Contradictions / points de vue

- **Aucune contradiction relevée.** La formule est cohérente avec les autres seuils du corpus : le plancher de prix de 40 € y est dérivé d'un CPA de 20 €, la marge x3-x4 « finance la pub » — trois façons de dire que le coût d'acquisition commande la structure de prix.

## Sources

- [[wiki/sources/2026-08-26-la-meute-app-google-ads-05-combien-de-produits-mettre]] @00:01:21 — la formule et son déroulé.
- [[wiki/sources/2026-08-26-la-meute-app-google-ads-16-apres-le-lancement]] @00:00:46 — le CPC max sous l'enchère du marché empêche la diffusion.
- [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-ads-05-amazon-jungle-scout]] @00:03:38 — le plancher de prix dérivé du CPA.
- [[wiki/sources/2026-08-27-la-meute-app-retargeting-augmenter-son-ca]] @00:09:35 — un CAC de reciblage à 12 €, non auditable.
- [[wiki/sources/2026-08-27-la-meute-app-marketing-influence-strategie-et-criteres]] @00:01:19 — commission d'abord, fixe une fois la donnée acquise.

## Concepts liés

- [[CPC]] — `utilise` : la première moitié de la formule.
- [[Taux de conversion]] — `utilise` : la seconde moitié.
- [[Catalogue produit]] — `permet` : combien de produits entrent en campagne.
- [[Règle du funnel divisé par deux]] — voisinage : ce qu'on vérifie une fois le test lancé.
- [[Scaling Google Ads]] — voisinage : ce qui se passe quand un test réussit.
- [[Micro-influenceur]] — `complète` : l'affiliation comme forme de test à risque déplacé.
