---
type: concept
title: Incubation pré-GMC
aliases: [Incubation SEO, Phase d'attente pré-Merchant Center]
topics: [[[Conformité marchande]]]
knowledge_domain: ecommerce
cerveaux: [INTENTION]
relations:
  - {type: complète, target: "[[Timeline GMC vers Ads]]"}
created: 2026-08-23
updated: 2026-08-23
tags: [ecom, concept, gmc, seo]
---

# Incubation pré-GMC

## Définition synthétique

Période d'attente (~14 jours) entre la publication d'un site et sa connexion au Merchant Center : on laisse la Search Console remonter des requêtes et l'index absorber des pages avant d'exposer le site au crawl de conformité. Un site de la veille, sans existence organique, part avec un signal de fraude.

## Points importants

- Attendre que des **requêtes apparaissent en Search Console** et que des pages soient indexées — même à des positions 48-71, c'est le signal qui compte, pas le rang (source: [[wiki/sources/2026-08-16-ecom-boss-module-04-le-check-up-final-avant-de-lancer-le-gmc]] @00:00:00-00:51) `asserted`.
- L'auteur viole sa propre règle dans la démonstration pour tenir son calendrier de tournage — et le dit (« attendez plus que moi »). Le délai exact n'a aucune mesure indépendante.
- La dernière passe de l'incubation est le **check-up d'incohérences par IA** : sitemap produits donné à un modèle qui visite chaque URL — matières contradictoires, références de marque/artiste, livraison gratuite fantôme, horaires divergents, pays des politiques ≠ pays configurés (même source @00:01:17-09:10) `asserted`.

## Méthodes

1. Publier le site complet (pages légales incluses), soumettre le sitemap.
2. Attendre ~14 j en surveillant Search Console (requêtes + pages indexées).
3. Check-up IA du sitemap ; corriger chaque incohérence, masquer les produits à risque des canaux de vente.
4. Enchaîner sur [[Timeline GMC vers Ads]].

## Chiffres

- ~14 jours — durée d'incubation recommandée — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-16-ecom-boss-module-04-le-check-up-final-avant-de-lancer-le-gmc]] @00:00:00).

## Contradictions / points de vue

- Aucune contradiction dans le corpus. Promue au cerveau le 2026-08-22 (`Merchant_Center_et_Flux_Produit.md` § 2).

## Sources

- [[wiki/sources/2026-08-16-ecom-boss-module-04-le-check-up-final-avant-de-lancer-le-gmc]] — la règle, sa violation assumée, et le check-up.

## Concepts liés

- [[Timeline GMC vers Ads]] — relation `complète` : l'incubation est l'étape zéro de la séquence.
- [[SEO canal de capitalisation]] — l'existence organique précède l'achat de trafic.
- [[Suspension GMC]] — ce que l'incubation et le check-up évitent.
