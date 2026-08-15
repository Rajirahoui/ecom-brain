---
type: concept
title: Litiges et processeurs de paiement
aliases: [Blacklist Stripe, SAV quotidien, PayPal testing]
topics: [[[Conformité marchande]]]
knowledge_domain: ecommerce
cerveaux: [MERE, TECHNIQUE]
relations:
  - {type: complète, target: "[[Délai de livraison annoncé]]"}
created: 2026-07-20
updated: 2026-08-15
tags: [paiement, stripe, shopify, sav, risque]
---

# Litiges et processeurs de paiement

Un compte processeur blacklisté ne se rouvre pas — l'équivalent côté paiement du compte pub restreint. Source : [[wiki/sources/2026-07-20-qamar-boutique-module|module 4 Qamar]] (046 + coaching 050). Claims `cited`.

## La règle de survie

- **SAV quotidien obligatoire** : boîte mail lue et répondue au moins 1 fois/jour. Clients sans réponse → litiges bancaires → **blacklist définitive Stripe/Shopify Payments** (« ensuite vous ne pouvez plus rouvrir ») → obligation de passer par des agences. Au-delà de 100-200 ventes/jour : déléguer le SAV.
- **Annoncer les délais partout** (vrais, en fourchette : « 6 à 10 jours ouvrés ») : page de paiement, FAQ, footer, et email de confirmation de commande → réduit drastiquement les mails et litiges. Délais constatés : AliExpress ~12 j, agent 6-8 j. Recoupe le plancher de service du vault ([[Délai de livraison annoncé]] ≤ 30 j, respecté).
- Configuration avec les **vraies informations légales** (SIRET, numéro fiscal, KBIS) — validation 24-48 h.

## Processeurs

- **Shopify Payments + Stripe** (principal ; versements J+7 puis J+3 avec l'historique — gérer le fonds de roulement : ne pas surdépenser en pub avant les payouts ; c'est la contrainte cachée du scaling relevée en coaching 135).
- **PayPal : à retirer en testing** — des clients retrouvent le produit sur AliExpress et ouvrent des litiges même livrés ; le remettre en phase marque (contenu propre, packaging neutre). En Allemagne PayPal est incontournable MAIS réserves bloquées (ex. 4 kEUR gelés sur 10 kEUR encaissés) = frein trésorerie débutant — une raison de plus d'éviter l'Allemagne au début ([[Cross-market duplication]]).

## Packaging et origine

Via l'agent : possible de cacher les mentions « Chine », **mais « vous ne dites pas non plus que ça vient de France, il ne faut pas mentir »** (046, [12:59]) — cohérent avec la transparence dropshipping du gate.

## Sources

- [[wiki/sources/2026-07-20-qamar-boutique-module]] — règle de survie, processeurs, packaging.

## Concepts liés

- [[Délai de livraison annoncé]] — relation déclarée `complète` : la même exigence, côté gate.
- [[Rétractation 14 jours]] — l'autre obligation FR qui alimente les litiges si ignorée.
- [[Cross-market duplication]] — la friction PayPal comme moat.
