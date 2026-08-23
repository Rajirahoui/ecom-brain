---
type: concept
title: Frais de port
aliases: [Shipping price, Frais de livraison affichés]
topics: []
knowledge_domain: ecommerce
cerveaux: [CREATION, TECHNIQUE]
relations:
  - {type: complète, target: "[[Délai de livraison annoncé]]"}
created: 2026-08-23
updated: 2026-08-23
tags: [ecom, concept, pricing, cro]
---

# Frais de port

## Définition synthétique

Variable de pricing à part entière, pas une ligne technique : leur montant, leur seuil de gratuité et leur formulation sur la page se testent — et le corpus porte un seuil mesuré sur des dizaines de milliers de checkouts.

## Points importants

- **Sweet spot mesuré : 4,99 €** — à 5,99 € la conversion décroche ; l'arbitrage se fait en comparant la perte de conversion au gain par commande (« des centaines de milliers d'euros de marge nette par an » sur du volume) (source: [[wiki/sources/2026-08-20-ecom-boss-lives-redif-26-01-25-live-cro-avec-louis]] @00:16:22-16:49) `asserted`.
- Alternative : incorporer le port dans le prix produit et afficher la **livraison gratuite** — à tester selon où le funnel perd (même source @00:17:19) `asserted`.
- Formulation qui convertit : transporteur nommé + réassurance — « Colissimo 3-5 jours, colis suivi et assuré » bat « 3-5 jours » (même source @00:12:18) `asserted`. L'assurance annoncée doit être réelle.
- Seuil de gratuité (« offerte dès 49 € ») : cohérence absolue politique ↔ template ↔ checkout — l'incohérence est un déclencheur de [[Suspension GMC]] vécu (source: [[wiki/sources/2026-08-16-ecom-boss-module-04-le-check-up-final-avant-de-lancer-le-gmc]] @00:04:24) `asserted`.

## Méthodes

1. Démarrer au sweet spot (4,99 € ou gratuité incorporée) ; A/B tester dès que le volume le permet (app AB Convert/ShipScout).
2. Nommer le transporteur partout où le délai s'affiche.
3. Vérifier la cohérence du seuil de gratuité sur les trois surfaces avant tout passage GMC.

## Chiffres

- 4,99 € — sweet spot de frais de port (5,99 € = décrochage) — 2025-01 — `asserted` — (source: [[wiki/sources/2026-08-20-ecom-boss-lives-redif-26-01-25-live-cro-avec-louis]] @00:16:49)

## Contradictions / points de vue

- Le sweet spot vient d'un contexte mass-market NL/scale-up — à recalibrer en high ticket (le port pèse moins face à un panier de 150 €+).

## Sources

- [[wiki/sources/2026-08-20-ecom-boss-lives-redif-26-01-25-live-cro-avec-louis]] — le test, le seuil, la formulation.
- [[wiki/sources/2026-08-16-ecom-boss-module-04-le-check-up-final-avant-de-lancer-le-gmc]] — le risque GMC de l'incohérence.

## Concepts liés

- [[Délai de livraison annoncé]] — relation `complète` : le prix et le délai forment ensemble la promesse de livraison.
- [[AB test]] — l'outil qui calibre le montant.
