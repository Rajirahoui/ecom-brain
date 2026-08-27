---
type: concept
title: Indexation
aliases: [Page indexée, Demande d'indexation, Index Google, Crawl vs indexation vs position, Désindexé]
topics: [[[Acquisition payante]]]
knowledge_domain: ecommerce
cerveaux: [INTENTION, TECHNIQUE]
relations:
  - {type: dépend_de, target: "[[Budget de crawl]]"}
  - {type: complète, target: "[[Backlink]]"}
created: 2026-08-27
updated: 2026-08-27
tags: [ecom, concept, seo, indexation, search-console, backlink]
---

# Indexation

## Définition synthétique

L'inscription d'une page dans la bibliothèque de Google. C'est l'étage intermédiaire entre le **crawl** (le passage du robot) et la **position** (le rang dans les résultats) — trois choses distinctes qu'on confond en une.

Une page non indexée n'existe pas : elle ne classe pas, et un lien qu'elle porte ne transmet rien.

## Points importants

- ⭐ **Ne pas confondre les trois.** Le crawl est le passage du robot ; l'indexation est l'entrée en bibliothèque ; la position est le rang. **La demande d'indexation ne demande que l'entrée en bibliothèque** — elle ne promet aucun classement.
- ⭐ **Demander l'indexation manuellement en Search Console à chaque publication** — l'action déclenche une nouvelle analyse, ou une première.
- ⭐⭐ **Un lien porté par une page non indexée ne vaut rien**, « peu importe sa position ». C'est l'un des trois critères d'acceptabilité d'un [[Backlink]], et il se vérifie — il ne se suppose pas.
- **Deux sources indépendantes du même corpus en ont besoin** pour des raisons opposées : publier (blogs) et juger le profil d'un concurrent (netlinking). C'est ce qui en fait un concept et non un détail.

## Méthodes

- **À la publication** : Search Console → inspection de l'URL → demande d'indexation.
- **Chez un concurrent** : vérifier que la page porteuse d'un lien est bien dans l'index avant de compter ce lien. Un profil gonflé de pages désindexées est plus faible qu'il n'en a l'air.

## Sources

- [[wiki/sources/2026-08-27-la-meute-app-blogs-02-22-redaction-et-capture]] @00:00:56 — `asserted` — la distinction crawl / indexation / position.
- [[wiki/sources/2026-08-27-la-meute-app-blogs-02-22-redaction-et-capture]] @00:02:15 — `asserted` — la demande manuelle à chaque publication.
- [[wiki/sources/2026-08-27-la-meute-app-netlinking-03-11-qualite-et-ancres]] @00:00:39 — `asserted` — la page qui porte un lien doit être indexée.

## Concepts liés

- [[Budget de crawl]] — `dépend_de` : sans passage du robot, pas d'indexation. L'inverse n'est pas vrai — être crawlé ne garantit pas d'être indexé.
- [[Backlink]] — `complète` : troisième des trois critères d'acceptabilité.
- [[Position moyenne]] — voisinage : l'étage d'après, qui ne se demande pas.
