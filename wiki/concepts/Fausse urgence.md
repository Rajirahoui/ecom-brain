---
type: concept
title: Fausse urgence
aliases: [Fausse rareté, Compteur à rebours, Countdown, Prix barré fictif, Prix de référence fictif, Compare at price, FOMO artificiel, Promotion permanente]
topics: [[[Conformité marchande]]]
cerveaux: [MERE, CREATION, TECHNIQUE]
knowledge_domain: ecommerce
relations:
  - {type: contredit, target: "[[Taux de conversion]]"}
created: 2026-08-14
updated: 2026-08-27
tags: [conformite, halal, gate, cro, refuse]
---

# Fausse urgence

## Définition synthétique

Tout dispositif qui presse l'acheteur en lui présentant comme limité ce qui ne l'est pas : compteur à rebours qui se réinitialise, stock affiché mensonger, promotion « exceptionnelle » permanente, prix barré qui n'a jamais été pratiqué.

> [!danger] Veto absolu — `00_CERVEAU_MERE/04_Conformité HALAL`
> « Zéro fausse urgence ni fausse rareté (compteurs bidons, stocks mensongers = mensonge = interdit). » Ce n'est pas une préférence de conversion, c'est une condition de publication.

## Points importants

- **Le test le plus simple est la permanence.** Une remise est un événement ; si elle est toujours en cours sous des prétextes qui changent, le prix barré n'est pas un prix de référence mais le prix réel maquillé.
- **Le dispositif s'écrit physiquement en code.** Compteur en `setInterval`, `{% assign stock = 7 %}`, `compare_at_price` fictif : voir `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Code_Theme_Liquid` § 4, qui donne à chaque interdit sa forme concrète en Liquid et sa contre-mesure licite.
- **L'urgence réelle reste permise.** Un stock qui s'épuise vraiment, une offre qui se termine vraiment, un délai qui court vraiment : le gate interdit le mensonge, pas la contrainte.
- **En France, la fausse promotion coûte aussi des ventes.** Les acheteurs français associent promotion systématique et arnaque — argument commercial qui converge avec le motif religieux.

## Contradictions / points de vue

- **Le site de référence du module en fait usage, ce que le mot à mot ne dit jamais.** `sac-cabine.com`, tenu en exemple sur les 17 leçons du module Recherche de niche, affiche un **compteur à rebours** « VENTE PRÉ-BLACK FRIDAY JUSQU'À -50 % » (02 j : 10 h : 44 m : 16 s) et des **prix barrés systématiques** (106,97 € barré 178,97 €) (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-17-17-mega-menu-obligatoire]] couche visuelle) `asserted`. Sur une autre leçon, à une autre date, le même site affiche « OFFRE D'AUTOMNE — JUSQU'À -40 % » (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-12-12-confirmer-notre-niche]] couche visuelle) `asserted`.
  - **Deux dates, deux prétextes, une remise toujours en cours.** Une capture isolée ne prouverait pas qu'un compteur se réinitialise ; deux captures espacées établissent que la promotion est l'état permanent du site, donc que le prix barré est fictif.
  - **Conséquence pour le vault** : on reprend de ce corpus sa méthode — grille de validation, architecture de mots-clés, doctrine de méga menu — **jamais ses dispositifs de conversion**.
- **La même source déconseille pourtant la promotion agressive en France**, sur la foi d'un fil Reddit où les acheteurs l'assimilent à une arnaque (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-08-8-methode-de-recherche-2]] @00:11:43) `asserted`. Le conseil est bon ; la pratique du site ne le suit pas.
- **Précédent dans le wiki** : le guide RayEcom recommandait déjà FOMO systématique et prix barré en statique, refusés à l'ingestion du 2026-08-12 (voir [[wiki/sources/2026-08-12-guide-rayecom-free-debutant]]). Deux sources indépendantes, même recommandation, même refus.
- ⭐ **Argument technique qui double l'argument de licéité** : une promotion permanente est **neutralisée par Google** — prix barré en place toute l'année, « Google le comprend » et ne l'affiche pas en Shopping ; la promo non justifiée est pénalisée (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-12-ab-test-shopping]] @00:02:54) `asserted`. Le prix barré permanent n'est donc pas seulement interdit par le gate, il est inopérant.
- ⚠️ **Le module Retargeting propose la mécanique, et pose lui-même sa réserve** : « bonus limité, réduction temporaire, deadline — ça déclenche la décision. **Bien sûr, toujours sans mentir.** » Le gate est plus précis que cette réserve : l'urgence n'est licite que **datée, réelle et tenue**. Une réduction temporaire qui se renouvelle est une promotion permanente — interdite, et par ailleurs neutralisée par Google (décision du 2026-08-27). Utilisable : le format de créa. Jamais : un compte à rebours fabriqué. (source: [[wiki/sources/2026-08-27-la-meute-app-retargeting-augmenter-son-ca]] @00:08:22) — `asserted`

## Sources

- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-17-17-mega-menu-obligatoire]] — couche visuelle : compteur à rebours et prix barrés sur le site de référence.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-12-12-confirmer-notre-niche]] — couche visuelle : même site, autre date, autre prétexte de remise.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-08-8-methode-de-recherche-2]] @00:11:43 — la promotion agressive perçue comme arnaque en France.
- [[wiki/sources/2026-08-12-guide-rayecom-free-debutant]] — précédent de refus sur les mêmes dispositifs.
- [[wiki/sources/2026-08-27-la-meute-app-retargeting-augmenter-son-ca]] @00:08:22 — la mécanique proposée et sa réserve d'origine.

## Concepts liés

- [[Preuve invérifiable]] — voisinage : même famille de refus, le mensonge au client.
- [[PBN]] — voisinage : autre dispositif relevant du même veto d'axe 1.
- [[Taux de conversion]] — relation déclarée `contredit` : le dispositif augmente la conversion à court terme, ce qui est précisément ce qui le rend tentant.
- [[Angle marketing]] — voisinage : la limite posée à la transposition d'une structure concurrente.
