---
type: entity
title: Klaviyo
aliases: [Clavio]
entity_kind: outil
topics: []
knowledge_domain: ecommerce
cerveaux: [META]
relations:
  - {type: permet, target: "[[Flows email]]"}
created: 2026-08-23
updated: 2026-08-23
tags: [ecom, entity, email, retention]
---

# Klaviyo

## Ce que c'est

La plateforme d'email/SMS marketing de référence de l'écosystème Shopify : flows automatisés, campagnes, segmentation CRM (actifs/inactifs, prospects chauds, historique d'achat) et rapports de délivrabilité. « Le tech stack que tout le monde a » avec Shopify, selon les intervenants du corpus.

## Points importants

- Combine email + SMS + automatisations + data client dans un seul outil — c'est la segmentation qui fait sa valeur : cibler les prospects qui ont ajouté au panier sans acheter, les clients inactifs à 60/90/150 j (source: [[wiki/sources/2026-08-20-ecom-boss-lives-redif-10-02-2025-e-mailing-klaviyo-avec-rayan]] @00:07:27) `asserted`.
- Rapports de délivrabilité par provider (soft/hard bounces) — l'instrument de contrôle de [[Délivrabilité email]] (même source @00:40:42) `asserted`.
- Pièges relevés : pop-up native Shopify mal synchronisée avec le welcome flow (prospects partis en spam) ; exclusions de flows à vérifier (un acheteur ne doit jamais recevoir le welcome).
- L'architecture recommandée dessus : voir [[Flows email]].

## Chiffres

—

## Contradictions / points de vue

- Aucune.

## Sources

- [[wiki/sources/2026-08-20-ecom-boss-lives-redif-10-02-2025-e-mailing-klaviyo-avec-rayan]] — stratégie complète sur l'outil.

## Concepts / entités liés

- [[Flows email]] — relation `permet`.
- [[Délivrabilité email]] — les rapports de contrôle.
- [[Shopify]] — la plateforme hôte.
