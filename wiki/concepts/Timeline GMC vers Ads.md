---
type: concept
title: Timeline GMC vers Ads
aliases: [Timeline anti-ban, Séquencement GMC Google Ads, Timeline Shopping]
topics: [[[Conformité marchande]]]
knowledge_domain: ecommerce
cerveaux: [INTENTION]
relations:
  - {type: complète, target: "[[Suspension GMC]]"}
created: 2026-08-23
updated: 2026-08-23
tags: [ecom, concept, gmc, google-ads]
---

# Timeline GMC vers Ads

## Définition synthétique

Le séquencement daté entre l'approbation des produits au Merchant Center et le lancement des campagnes : **l'ordre et les délais d'attente entre les étapes sont eux-mêmes un facteur de suspension**. Un compte Ads créé trop tôt, ou lié trop vite, déclenche des bans « qui peuvent s'éviter ».

## Points importants

- Règle cardinale : **ne jamais créer le compte Google Ads tant que les produits ne sont pas approuvés** dans le GMC (source: [[wiki/sources/2026-08-20-ecom-boss-module-04-d-timeline-pour-passer-en-shopping]] @00:01:44) `asserted`. Plus strict que notre inversion 7↔8 du 2026-08-15, qui ne portait que sur la liaison.
- La violer **volontairement** est la méthode Forcing — secours documenté dans [[Suspension GMC]], jamais défaut.

## Méthodes

1. Flux soumis (Simprosys) → validation produits **24-72 h**.
2. Produits approuvés → attendre **48 h** → créer le compte Google Ads.
3. Compte créé et lié → attendre **24 h** → lancer les campagnes (source: [[wiki/sources/2026-08-20-ecom-boss-module-04-d-timeline-pour-passer-en-shopping]] @00:02:10-03:05) `asserted`.
4. En amont de tout : [[Incubation pré-GMC]] (~14 j) et check-up d'incohérences.

## Chiffres

- 24-72 h — validation des produits par Google — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-20-ecom-boss-module-04-d-timeline-pour-passer-en-shopping]] @00:02:10) — cohérent avec le 48-72 h premier envoi déjà relevé sur [[Google Merchant Center]].
- 48 h puis 24 h — attentes post-approbation puis post-création — 2026-08 — `asserted` — (même source @00:02:39).

## Contradictions / points de vue

- Aucune contradiction interne au corpus. Promue au cerveau le 2026-08-22 (`Merchant_Center_et_Flux_Produit.md` § 2).

## Sources

- [[wiki/sources/2026-08-20-ecom-boss-module-04-d-timeline-pour-passer-en-shopping]] — la séquence complète.

## Concepts liés

- [[Suspension GMC]] — relation `complète` : la timeline évite ce que la trame de levée répare.
- [[Incubation pré-GMC]] — l'étape zéro de la même séquence.
- [[Simprosys]] — l'app de soumission du flux citée.
