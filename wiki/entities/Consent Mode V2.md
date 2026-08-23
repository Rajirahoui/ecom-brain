---
type: entity
title: Consent Mode V2
aliases: [CMv2, Google Consent Mode]
entity_kind: plateforme
topics: [[[Acquisition payante]]]
knowledge_domain: ecommerce
cerveaux: [INTENTION, TECHNIQUE]
relations:
  - {type: permet, target: "[[Suivi de conversion]]"}
created: 2026-08-23
updated: 2026-08-23
tags: [ecom, entity, tracking, rgpd]
---

# Consent Mode V2

## Ce que c'est

Le cadre de Google qui conditionne l'exploitation des données de conversion au consentement de l'internaute, obligatoire de fait en UE : quatre signaux transmis (`ad_storage`, `ad_user_data`, `ad_personalization`, `analytics_storage`) via un partenaire de gestion du consentement certifié. Sans lui, Google n'exploite pas l'entièreté de la donnée remontée — le tracking installé reste partiellement aveugle.

## Points importants

- Test de conformité : l'état **par défaut** doit être tout refusé, vert seulement après acceptation ; l'inverse = non conforme (source: [[wiki/sources/2026-08-16-ecom-boss-module-04-d-installer-google-consent-mode-v2-sur-shopify]] @00:01:28) `asserted`. Vérification à l'extension Consent Mode Inspector (InfoTrust), jamais sur la parole de l'app.
- Sur Shopify, la pose couvre **deux surfaces** : le thème (`theme.liquid`, code sous `<head>`) **et le checkout** (pixel personnalisé « événements clients ») — l'oubli du checkout fait échapper les conversions du paiement au consentement (même source @00:08:33-10:44) `asserted`.
- Retirer le bandeau natif Shopify après pose d'une app dédiée — sinon doublon (même source @00:07:12) `asserted`.
- **Arbitrage Raji 2026-08-23 (2026-08-22 pour la décision initiale)** : bouton Refuser visible obligatoire malgré la reco contraire de la source — CNIL, perte de taux d'acceptation assumée.

## Chiffres

—

## Contradictions / points de vue

- **[[wiki/sources/2026-08-16-ecom-boss-module-04-d-installer-google-consent-mode-v2-sur-shopify]] @00:03:48** : bandeau sans refus direct pour maximiser l'acceptation — **écartée** (arbitrage, voir ci-dessus).

## Sources

- [[wiki/sources/2026-08-16-ecom-boss-module-04-d-installer-google-consent-mode-v2-sur-shopify]] — procédure de pose complète sur Shopify.

## Concepts / entités liés

- [[Suivi de conversion]] — relation `permet` : sans CMv2, la donnée de conversion UE est tronquée.
- [[Consentic]] — l'app de pose retenue.
