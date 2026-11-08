---
type: entity
title: Google Search Console
aliases: [GSC, Search Console, Google Webmaster Tools, URL Inspection]
entity_kind: plateforme
topics: [[[Acquisition payante]]]
knowledge_domain: ecommerce
cerveaux: [INTENTION, TECHNIQUE]
relations:
  - {type: permet, target: "[[Indexation]]"}
  - {type: permet, target: "[[Position moyenne]]"}
created: 2026-11-08
updated: 2026-11-08
tags: [ecom, entity, seo, outil]
---

# Google Search Console

> Plateforme. Pas une idée.

## Ce que c'est

L'outil gratuit de Google qui montre à un propriétaire de site comment Google voit ses pages : couverture d'indexation avec le motif d'exclusion, performance (requêtes, impressions, clics, position), Core Web Vitals, sitemaps, données structurées, et l'inspection d'URL avec demande d'indexation. Elle a aussi une API (Search Analytics, URL Inspection) et c'est la seule donnée de terrain que le vault accepte pour contredire un volume d'outil tiers.

## Points importants

- La demande d'indexation manuelle est « l'action la plus sous-exploitée » : 10 demandes par jour, à poser le jour même de chaque publication, délai annoncé de 24 à 72 h au lieu de 2 à 6 semaines. `asserted` (source: [[wiki/sources/2026-11-08-jotaroo-seo-gros-resultats-sans-backlinks|Jotaroo, sans backlinks]] § Étape 5)
- Mesure vault : quota observé à environ 10 par jour et par propriété (11 acceptées le 2026-10-29 puis « Quota dépassé »), partagé avec les demandes manuelles ; outillage `_Scripts/gsc_indexer.py`. Délai mesuré sur 8 collections Calinuage : 5 indexées en 1 à 3 jours, 3 encore en attente après 3 jours (2026-11-08).
- Le rapport d'inspection affiché dans l'interface peut montrer un verdict périmé (crawl d'octobre) quand l'API du jour voit la page indexée : lire l'API avant de conclure (constat du 2026-11-08 sur `/collections/peluche-singe`).
- Une impression n'est comptée que si la page de résultats a été chargée : à la position 70, un mot-clé à 90 500 recherches rend une trentaine d'impressions par mois (mesure Chateliers, 2026-11-08).
- Lecture au niveau requête : les requêtes rares sont anonymisées et leurs clics disparaissent de la dimension requête ; les totaux fiables se lisent au niveau page.

## Chiffres

- 10 demandes d'indexation par jour, 2026-07 — `asserted` — (source: [[wiki/sources/2026-11-08-jotaroo-seo-gros-resultats-sans-backlinks|Jotaroo, sans backlinks]] § Étape 5)
- 24 à 72 h de délai annoncé après demande, 2026-07 — `asserted` — (source: [[wiki/sources/2026-11-08-jotaroo-seo-gros-resultats-sans-backlinks|Jotaroo, sans backlinks]] § Étape 5)

## Contradictions / points de vue

- **[[wiki/sources/2026-11-08-jotaroo-seo-gros-resultats-sans-backlinks|Jotaroo]]** : 24 à 72 h.
- **Mesure vault (2026-11-05 au 08)** : 1 à 3 jours pour 5 collections sur 8, plus de 3 jours pour les 3 autres. L'ordre de grandeur tient, la garantie non.

## Sources

- [[wiki/sources/2026-11-08-jotaroo-seo-gros-resultats-sans-backlinks|Jotaroo, gros résultats en SEO sans backlinks (2026)]] § Étape 5 — indexation manuelle quotidienne.
- [[wiki/sources/2026-08-27-la-meute-app-seo-on-site-24-36-search-console-et-serp|La Meute, SEO On-Site 24-36]] — lecture de la position moyenne et diagnostic d'une baisse.

## Concepts / entités liés

- [[Indexation]] — l'outil qui la demande et la constate (`permet`).
- [[Position moyenne]] — la métrique la plus mal lue de l'outil (`permet`).
- [[Cadence de publication]] — la demande du jour même accompagne chaque publication.
