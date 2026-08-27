---
type: concept
title: Budget de crawl
aliases: [Crawl budget, Budget d'exploration]
topics: [[[Acquisition payante]]]
cerveaux: [INTENTION, TECHNIQUE]
knowledge_domain: ecommerce
relations:
  - {type: dépend_de, target: "[[Cannibalisation]]"}
  - {type: permet, target: "[[Indexation]]"}
created: 2026-08-26
updated: 2026-08-27
tags: [ecom, concept, seo, technique]
---

# Budget de crawl

## Définition synthétique

Le temps que le robot d'exploration consacre à un site par passage. Il est limité : chaque page inutile qu'on lui fait analyser est prise sur les pages qui comptent.

C'est le coût **technique** de la cannibalisation, en plus de ses coûts de position et d'autorité.

## Points importants

- **Deux pages qui visent la même intention consomment deux fois le budget pour un seul résultat.**
- **L'image utile est celle d'un minuteur** : le robot a un temps donné pour analyser le site.
- **La conséquence est indirecte mais réelle** : moins de passages sur les pages qui doivent classer, indexation plus lente des nouvelles.
- ⭐ **Crawl, indexation et position sont trois choses distinctes** — le crawl est le passage du robot, l'indexation l'entrée en bibliothèque, la position le rang. Une demande d'indexation ne demande que la deuxième. Détail dans [[Indexation]]. (source: [[wiki/sources/2026-08-27-la-meute-app-blogs-02-22-redaction-et-capture]] @00:00:56) — `asserted`

## Chiffres

- Aucun chiffre donné par la source — la notion est présentée qualitativement.

## Contradictions / points de vue

- **Vulgarisation à ne pas prendre au pied de la lettre** : le budget de crawl documenté par Google dépend de la santé du serveur et de la demande d'exploration, il n'est pas un minuteur fixe. La conséquence pratique (ne pas dupliquer les pages) reste juste.

### Exploration ≠ indexation (2026-08-27)

⭐⭐ **Une page interdite au crawl peut quand même être indexée** si un lien pointe vers elle. Pour la garder hors de l'index, les trois conditions se cumulent : `noindex` **et** aucun lien entrant **et** interdiction dans le `robots.txt`.

**Le robots.txt sert d'abord à interdire** — filtres, panier, recherche interne, admin — et c'est ainsi qu'il rentabilise le budget : le temps que le robot ne passe pas sur des pages inutiles, il le passe ailleurs. Sur Shopify il est généré automatiquement.

⚠️ **Ne jamais y lister un fichier sensible** : il est public, et l'y écrire revient à le signaler.

**`llms.txt` n'est pas pris en compte par Google** au moment du relevé — seul le `robots.txt` compte de ce côté (source: [[wiki/sources/2026-08-27-la-meute-app-seo-on-site-01-21-fondations-on-page]] @00:01:41, @00:04:41) `asserted`.

## Sources

- [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-seo-16-cannibalisation]] @00:02:00 — troisième effet de la cannibalisation.
- [[wiki/sources/2026-08-27-la-meute-app-blogs-02-22-redaction-et-capture]] @00:00:56 — la distinction crawl / indexation / position.

## Concepts liés

- [[Cannibalisation]] — `dépend_de` : c'est elle qui gaspille le budget.
- [[Maillage interne]] — voisinage : ce qui oriente le robot vers les bonnes pages.
- [[Indexation]] — `permet` : le crawl est la condition, l'indexation le résultat qui n'est jamais garanti.
