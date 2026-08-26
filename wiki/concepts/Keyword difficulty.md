---
type: concept
title: Keyword difficulty
aliases: [KD, Difficulté du mot-clé, Difficulté SEO, Keyword Difficulty Score]
topics: [[[Acquisition payante]]]
cerveaux: [INTENTION, NICHE]
knowledge_domain: ecommerce
relations:
  - {type: dépend_de, target: "[[SERP]]"}
  - {type: permet, target: "[[Validation de niche]]"}
created: 2026-08-14
updated: 2026-08-26
tags: [seo, mots-cles, validation, concurrence]
---

# Keyword difficulty

## Définition synthétique

Score de 0 à 100 estimant l'effort nécessaire pour se positionner sur un mot-clé. C'est un critère d'entrée dans la grille de validation — et un indicateur que la source qui l'enseigne déclare elle-même non fiable.

Sa fonction réelle est le **filtrage de masse** : ramener plusieurs millions de mots-clés à quelques centaines. Le verdict au cas par cas revient à la [[SERP]].

## Points importants

- **Plafond opérationnel : 30 %**, 35 % en absolu pour un débutant. Idéalement 25-30.
- **Ne jamais s'y fier à 100 %.** Un KD annoncé « Easy » à 15 % peut recouvrir une page 1 saturée, et un KD à 40 % se révéler accessible. Il faut ouvrir Google.
- **Le score varie d'un outil à l'autre** comme les volumes : 20 % sur Ubersuggest contre un chiffre différent sur SEMrush pour le même mot-clé.
- **Un marché affiche un KD prohibitif par construction** — 91 % sur « voyage ». C'est le signe qu'on regarde un marché et pas une niche.

## Méthodes

1. Filtrer d'emblée sur **KD 0-29** au filtrage de masse, avec l'intention et le volume.
2. Ouvrir la SERP des candidats survivants et compter les concurrents nichés réels.
3. Recalibrer mentalement : sur les exemples du corpus, un KD affiché à 15 % correspondait à ~40 % constaté sur la SERP.

## Chiffres

- ≤ 30 % (35 % maximum absolu) — plafond recommandé pour un débutant — 2025-10 — `asserted` — (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-04-4-les-7-criteres-a-respecter-1-2]] @00:08:37)
- 0 à 29 % — valeur du filtre au filtrage de masse, lue à l'écran — 2025-10-18 — `asserted` — (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-07-7-methode-de-recherche-1]] @00:02:43)
- 91 % — KD du mot « voyage », marché non rankable — 2025-10-18 — `asserted` — (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-07-7-methode-de-recherche-1]] @00:02:19)
- 23 % — KD moyen des 274 mots-clés survivants après filtrage complet — 2025-10-18 — `asserted` — (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-07-7-methode-de-recherche-1]] @00:03:50)
- **0 à 27 %** en filtre de prospection sur un site neuf (méthodes Amazon et Marché) — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-seo-10-methode-amazon]] @00:02:10)
- **0 à 35** en filtre de dégrossissage côté Ads — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-ads-06-semrush-keyword-planner]] @00:01:36)

## Contradictions / points de vue

- **La source pose le KD en critère et le déclare non fiable dans la même leçon.** « Moi ce que je vous recommande c'est d'avoir au maximum 30 % » (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-04-4-les-7-criteres-a-respecter-1-2]] @00:08:37) `asserted`, puis « il ne faut jamais se fier au résultat de SEMrush à 100 %, il faut toujours regarder dans la SERP » (@00:09:21) `asserted`.
  - **Lecture cohérente, que le module ne formule jamais** : le KD sert au filtrage de masse, la SERP tranche au cas par cas. Les deux claims sont conservées.
- **L'auteur qualifie son propre indicateur de piège** : il se calcule sur les sites actuellement classés, à partir d'une SERP pas forcément à jour — « ça ne veut strictement rien dire » pris seul (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-seo-08-presentation-des-outils]] @00:03:43) `asserted`. Converge avec la décision du vault du 2026-08-15 : l'indice dégrossit, la SERP tranche.

## Sources

- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-04-4-les-7-criteres-a-respecter-1-2]] @00:08:37 — le seuil, et @00:09:21 — sa mise en garde.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-07-7-methode-de-recherche-1]] @00:02:43 — usage en filtrage de masse.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-15-15-recherche-de-mots-cles]] @00:12:01 — rappel du seuil dans la synthèse mots-clés.

## Concepts liés

- [[SERP]] — relation déclarée `dépend_de` : c'est elle qui valide ou invalide le score.
- [[Validation de niche]] — relation déclarée `permet` : le KD est un des sept critères d'entrée.
- [[Volume de recherche]] — voisinage : les deux se filtrent ensemble, et souffrent du même écart entre outils.
