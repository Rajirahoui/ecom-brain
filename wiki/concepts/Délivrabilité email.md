---
type: concept
title: Délivrabilité email
aliases: [Réputation de domaine, Bounces, Deliverability]
topics: []
knowledge_domain: ecommerce
cerveaux: [META]
relations:
  - {type: dépend_de, target: "[[Flows email]]"}
created: 2026-08-23
updated: 2026-08-23
tags: [ecom, concept, email]
---

# Délivrabilité email

## Définition synthétique

La capacité des emails à atteindre la boîte de réception — un capital de réputation par domaine d'envoi, lent à construire, rapide à détruire, quasi irrécupérable une fois effondré. Elle conditionne tout le rendement des [[Flows email]].

## Points importants

- Domaine neuf = réputation neutre, délivrabilité proche de 100 % **tant qu'on monte en puissance progressivement** — pas 5 flows × 5 emails d'un coup, pas 1 500 envois jour 1 sur une base froide (source: [[wiki/sources/2026-08-20-ecom-boss-lives-redif-10-02-2025-e-mailing-klaviyo-avec-rayan]] @00:33:00, @00:35:36) `asserted`.
- **Segmentation sans pitié** : virer les non-ouvreurs après 3-4 emails — continuer à leur écrire fait classer tout le domaine en spam (même source @00:36:27) `asserted`.
- **Bouton de désinscription obligatoire** en bas de chaque email — son absence fait flaguer direct (même source @00:36:53) `asserted` (et c'est une obligation légale).
- Hygiène du contenu : éviter les mots spam, les émojis en rafale, la remise répétée dix fois ; soft bounce → hard bounce → shadow ban progressif des providers (même source @00:33:28) `asserted`.
- Domaines d'envoi dédiés (`service.shop.fr`) : chaque sous-domaine porte sa propre réputation — le domaine racine reste protégé (même source @00:39:24) `asserted`.
- Cas d'école : séquence de 15 emails héritée de 2021 → délivrabilité tombée à 45-50 % → **changement de domaine obligatoire**, ~6 mois de réparation sinon (même source @00:24:25) `asserted`.
- Contrôle : rapports de délivrabilité Klaviyo (par provider, soft/hard bounces) ; se tester soi-même en navigation privée sur ses propres pop-ups.

## Méthodes

1. Chauffer tout domaine neuf : 2-3 semaines de montée progressive.
2. Segments engagés/non engagés dès le départ ; purge régulière.
3. Surveiller les bounces par provider ; au premier décrochage, réduire le volume avant de réparer.

## Chiffres

- 45-50 % — délivrabilité d'un domaine effondré (un email sur deux perdu) — 2024 — `asserted` — (source: [[wiki/sources/2026-08-20-ecom-boss-lives-redif-10-02-2025-e-mailing-klaviyo-avec-rayan]] @00:24:51)

## Contradictions / points de vue

- La double validation d'inscription (double opt-in) n'est **pas** recommandée par défaut par la source — réservée à la réparation d'un domaine en difficulté. Position de praticien ; le droit peut l'exiger selon le marché.

## Sources

- [[wiki/sources/2026-08-20-ecom-boss-lives-redif-10-02-2025-e-mailing-klaviyo-avec-rayan]] — l'ensemble des règles et le cas d'effondrement.

## Concepts liés

- [[Flows email]] — relation `dépend_de` inversée : les flows ne rendent que si la délivrabilité tient.
- [[Klaviyo]] — porte les rapports de contrôle.
