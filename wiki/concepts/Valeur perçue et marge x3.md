---
type: concept
title: Valeur perçue et marge x3
aliases: [Marge x3-x4, Économie du testing, Valeur perçue]
topics: [[[Acquisition payante]]]
knowledge_domain: ecommerce
cerveaux: [NICHE, CREATION]
relations:
  - {type: complète, target: "[[Panier moyen]]"}
  - {type: complète, target: "[[ROAS]]"}
created: 2026-07-19
updated: 2026-11-08
tags: [recherche-produit, marge, pricing, meta-ads]
---

# Valeur perçue et marge x3

Le critère économique de la grille produit côté interruption. Source : [[wiki/sources/2026-07-19-qamar-recherche-produit-module|module 1 Qamar]] (vidéos 010, 018-022, live 142). Claims `cited` sauf mention.

## La règle

**x3-x4 minimum sur le prix TOTAL fournisseur (produit + livraison)**, estimé via une commande test AliExpress vers le pays cible (sans payer). « La publicité ça coûte assez cher : sans x3-x4, pas de rentabilité ni de scaling » (010, [03:24]).

- x2,5 : acceptable si la livraison payante du concurrent ramène à x3, ou sur produit cher.
- x2,7 : « chaud ». x2 : « pas ouf ». x1,5 : refus.
- Valeur unitaire trop faible → packs/bundles (ex. chiffon 1 EUR + 4 EUR livraison → packs de 3 à 19/24/29 EUR).
- Stratégie d'entrée contre une marque chère : même produit en pack agressif (couteaux 245 EUR → pack de 3 à 50-75 EUR).
- Pack La Meute : chaque palier de pack vaut au moins 3,5 fois le coût fournisseur converti dans la devise de vente, tout en restant proche des prix concurrents ; le multiple se vérifie palier par palier avant de présenter la grille. Complément à l'intérieur de la fourchette x3-x4. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § yassine § offres, REGLES-MAISON § 7)


## Fourchette de prix de vente (débutant, canal Meta)

- Plancher : ~24-29 EUR livraison incluse (en dessous, la pub ne se rembourse pas ; 16 EUR jugé trop bas pour Meta Ads).
- Plafond : 100-150 EUR selon les sessions (divergence documentée) ; au-delà = sortie de l'achat impulsif, le client compare sur Google.

> ⚠️ Cette fourchette est calibrée pour l'achat impulsif Meta. Notre grille Google impose l'inverse : **panier ≥ 100 EUR, cible 100-300 €** (décision Raji 2026-08-15, `Criteres_Volumes_et_Intention` V8). Le plafond de l'un est le plancher de l'autre — ce n'est pas une contradiction, c'est la signature des deux canaux ([[Recherche produit Meta vs Google]]).

## Économie du break-even (coaching 022)

Budget pub max par vente au break-even = prix de vente - coût produit :
- Vente 50 EUR / achat 10 EUR → jusqu'à 40 EUR de pub par vente.
- Vente 100 EUR / achat 20 EUR → jusqu'à 80 EUR.
- Tester un produit ~150 EUR demande ≥ 100 EUR de budget par vente potentielle.

Repère CPM : ~10 EUR en France, ~30 USD aux USA (cited, 2026 — à actualiser avec nos propres campagnes).

## ⭐ Le prix est plafonné par le CONCURRENT, pas par ton coût (live 142)

La marge x3-x4 est un **plancher de viabilité**, **pas un générateur de prix**. Si le concurrent vend à 39 EUR et que ton sourcing t'oblige à vendre 69 EUR pour tenir ta marge, c'est un no-go — « le market fit, eux, il est à 49 » [35:24]. Ordre de vérification correct : (1) à quel prix le concurrent vend-il ? → (2) puis-je sourcer assez bas pour tenir x3-x4 **à ce prix-là** ? Si non, produit écarté.

Même logique que le relevé de prix concurrents 3b.0 de la grille Google : dans les deux canaux, le prix se lit sur le marché, jamais sur ses coûts.

## Red flag marge

Si la marge du concurrent est impossible (vend 55 EUR un produit à 40-45 EUR sur AliExpress / 20 EUR sur 1688) → arnaque no-ship probable, pas une preuve.

## Nuances des coachings Analyse (029-031)

- Calcul TOUJOURS sur le prix AliExpress livraison incluse vers le pays cible — jamais sur Alibaba (prix usine en gros, réservé au white label).
- x2,5 acceptable si panier moyen > 50 EUR ; x2 toléré uniquement sur ticket élevé.
- Levier offre avant de retester les créas : passer de 29,99 EUR à 34,90 EUR + cadeau + livraison 4,90 = 39 EUR total — de break-even à rentable avec les mêmes pubs (030).

## Sources

- [[wiki/sources/2026-07-19-qamar-recherche-produit-module]] — la règle, la fourchette, le break-even.
- [[wiki/sources/2026-07-20-qamar-coachings-groupes]] — le prix plafonné par le concurrent (live 142).
- [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § yassine § offres, REGLES-MAISON § 7 : le plancher 3,5× par palier de pack.


## Concepts liés

- [[Panier moyen]] — relation déclarée `complète` : même critère vu du canal Google, avec un plancher opposé.
- [[ROAS]] — la marge décide du ROAS break-even, donc de toutes les décisions média.
- [[Sourcing AliExpress et 1688]] — où se mesure le coût total fournisseur.
