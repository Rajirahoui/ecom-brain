---
type: entity
title: Consentic
aliases: [Consentik]
entity_kind: outil
topics: [[[Acquisition payante]]]
knowledge_domain: ecommerce
cerveaux: [INTENTION, TECHNIQUE]
relations:
  - {type: permet, target: "[[Consent Mode V2]]"}
created: 2026-08-23
updated: 2026-08-23
tags: [ecom, entity, tracking, shopify-app]
---

# Consentic

## Ce que c'est

Application Shopify de bandeau cookie certifiée Google Consent Mode V2 — retenue par le corpus EcomBoss comme la seule qui l'offre **en version gratuite** (état de la connaissance de la source, 2026-08).

## Points importants

- Le plan gratuit suffit pour la certification CMv2 (source: [[wiki/sources/2026-08-16-ecom-boss-module-04-d-installer-google-consent-mode-v2-sur-shopify]] @00:02:25, @00:05:49) `asserted`.
- Pose en deux surfaces : code manuel dans `theme.liquid` + pixel personnalisé pour le checkout (codes fournis par l'app) — voir [[Consent Mode V2]] pour la procédure et le test.
- Réglage bandeau : flottant, centré, assez grand pour forcer l'interaction (même source @00:03:19) `asserted`. **Bouton Refuser visible** (arbitrage Raji, contre la reco de la source).
- Le bandeau natif Shopify se supprime après installation — doublon sinon.

## Chiffres

- 0 € — coût du plan suffisant pour le CMv2 — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-16-ecom-boss-module-04-d-installer-google-consent-mode-v2-sur-shopify]] @00:02:25).

## Contradictions / points de vue

- « Seule app gratuite » = connaissance d'un formateur à une date donnée, pas un état du marché vérifié — à revérifier au moment du build.

## Sources

- [[wiki/sources/2026-08-16-ecom-boss-module-04-d-installer-google-consent-mode-v2-sur-shopify]] — installation et paramétrage complets.

## Concepts / entités liés

- [[Consent Mode V2]] — relation `permet` : l'app implémente le cadre.
- [[Shopify]] — la plateforme hôte.
