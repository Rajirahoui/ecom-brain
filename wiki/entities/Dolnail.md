---
type: entity
title: Dolnail
aliases: []
entity_kind: outil
topics: []
knowledge_domain: ecommerce
cerveaux: [INTENTION]
relations:
  - {type: permet, target: "[[Shopping Standard vs Performance Max]]"}
created: 2026-08-23
updated: 2026-08-23
tags: [ecom, entity, google-ads, pmax]
---

# Dolnail

## Ce que c'est

Outil d'analyse de comptes Google Ads/PMax (~90 €/mois) : il rend visible ce que la PMax cache — la répartition réelle du budget par produit et par réseau (Shopping vs Display), et étiquette les produits par performance pour re-segmenter les campagnes.

## Points importants

- Répond aux deux angles morts de la PMax : le phénomène « ~100 % du budget sur 20 produits sur 100 » et la fuite de budget vers le Display quand le CPC chute anormalement (source: [[wiki/sources/2026-08-20-ecom-boss-lives-redif-03-03-2025-live-expert-gg-ads-avec-maxime]] @01:06:26, @00:46:11) `asserted`.
- Les **étiquettes de performance** générées s'envoient au Merchant Center et permettent de séparer les campagnes par performance en un clic (même source @01:06:51) `asserted`.
- Alternative gratuite partielle : les scripts Google (rapport Excel de répartition PMax) — mentionnés dans la même source.
- Nom orthographié phonétiquement dans le transcript — à vérifier au moment de l'usage.

## Chiffres

- ~90 €/mois — tarif public cité (l'agence le revend 50 €) — 2025-03 — `asserted` — (source: [[wiki/sources/2026-08-20-ecom-boss-lives-redif-03-03-2025-live-expert-gg-ads-avec-maxime]] @01:06:26)

## Contradictions / points de vue

- Recommandé par une agence qui a un contrat de revente dessus — conflit d'intérêt direct, à évaluer contre les scripts gratuits d'abord.

## Sources

- [[wiki/sources/2026-08-20-ecom-boss-lives-redif-03-03-2025-live-expert-gg-ads-avec-maxime]] — fonction, tarif, cas d'usage.

## Concepts / entités liés

- [[Shopping Standard vs Performance Max]] — relation `permet` : l'outil rend la PMax pilotable.
- [[Flux produit]] — les étiquettes transitent par le Merchant Center.
