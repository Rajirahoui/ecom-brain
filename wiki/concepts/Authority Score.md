---
type: concept
title: Authority Score
aliases: [AS, Score d'autorité, Autorité de domaine, Domain Authority, DA, Rang de domaine]
topics: [[[Acquisition payante]]]
cerveaux: [INTENTION, NICHE]
knowledge_domain: ecommerce
relations:
  - {type: dépend_de, target: "[[Backlink]]"}
  - {type: dépend_de, target: "[[Semrush]]"}
  - {type: complète, target: "[[Critère anti-vanité]]"}
created: 2026-08-14
updated: 2026-08-27
tags: [seo, autorite, concurrence, semrush]
---

# Authority Score

## Définition synthétique

Score de 0 à 100 mesurant la confiance accordée à un domaine, principalement alimenté par son profil de liens entrants. Plus il est élevé, mieux le site se positionne à contenu égal.

**Précision importante que la source omet** : l'Authority Score est une métrique **propriétaire de [[Semrush]]**, pas un score attribué par Google. Google n'expose aucun score d'autorité public. C'est un proxy utile, pas une donnée officielle.

## Points importants

- **Seuil opératoire : au-dessus de 10, un concurrent devient difficile à battre.** Au-dessus de 40, la source considère la niche fermée à moins d'un an et demi d'efforts.
- **Il ne se lit jamais seul.** Un AS élevé avec peu de trafic dit autre chose qu'un AS élevé avec beaucoup — voir [[Ratio backlinks-trafic]].
- **Trois leviers de construction** cités : les [[Backlink|backlinks]], la publicité Google Ads (qui « booste le SEO » selon la source — affirmation à vérifier, Google déclare l'inverse), et les publications sur les réseaux sociaux.
- **Un site expert de sa niche est favorisé** face à un généraliste sur un mot-clé de niche, ce qui compense un AS plus faible.
- **La donnée peut être fausse.** Un site à 4 000 de trafic affiché avec 0 backlink et AS 0 a été jugé « buggy » par la source elle-même, à raison.
- ⭐⭐ **« Les métriques des outils ne sont pas des indicateurs. »** Aucun outil ne mesure la puissance réelle d'un lien — chacun calcule la sienne. Un score élevé n'est pas une preuve de qualité, et il **fait monter le prix** sur le marché des liens. « La qualité d'un backlink, c'est un tout, ce n'est pas un chiffre qu'on trouverait dans un outil. » (source: [[wiki/sources/2026-08-27-la-meute-app-netlinking-03-11-qualite-et-ancres]] @00:01:39) — `asserted`

## Chiffres

- > 10 — seuil au-delà duquel un concurrent devient difficile à battre — 2025-10 — `asserted` — (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-04-4-les-7-criteres-a-respecter-1-2]] @00:15:15)
- 44 — AS d'un concurrent jugé imbattable à moins d'un an et demi — 2025-10-19 — `asserted` — (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-13-13-analyse-de-la-concurrence]] @00:13:31)
- 11 — AS d'un concurrent jugé prenable — 2025-10-19 — `asserted` — (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-13-13-analyse-de-la-concurrence]] @00:15:37)
- Score propriétaire : Ubersuggest, SEMrush et Ahrefs donnent des autorités « complètement différentes » sur le même site — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-seo-08-presentation-des-outils]] @00:11:27)

## Contradictions / points de vue

- **La source attribue le score à Google, ce qui est inexact.** « L'Authority Score, c'est un score que Google attribue à des sites internet » (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-01-1-vos-premiers-pas-dans-le-seo]] @00:12:53) `asserted`. C'est une métrique Semrush. La confusion est sans conséquence pratique — le score reste un bon proxy — mais elle importe pour savoir qu'un autre outil donnera un autre chiffre sur le même site.
- **« Google Ads booste le SEO »** (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-01-1-vos-premiers-pas-dans-le-seo]] @00:13:40) `asserted` — affirmation contraire à la position publique de Google, qui déclare le payant sans effet sur l'organique. Conservée telle quelle, à vérifier avant d'en faire un argument d'arbitrage budgétaire.

## Sources

- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-01-1-vos-premiers-pas-dans-le-seo]] @00:12:53 — définition et leviers de construction.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-04-4-les-7-criteres-a-respecter-1-2]] @00:15:15 — le seuil de 10 dans la grille de lecture concurrent.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-13-13-analyse-de-la-concurrence]] @00:13:31 — le cas à 44, verdict d'abandon.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-11-11-methode-de-recherche-5]] @00:09:42 — la donnée d'outil peut être fausse.
- [[wiki/sources/2026-08-27-la-meute-app-netlinking-03-11-qualite-et-ancres]] @00:01:39 — le score d'outil comme métrique vendue au prix fort.

## Concepts liés

- [[Backlink]] — relation déclarée `dépend_de` : c'est la matière première du score.
- [[Semrush]] — relation déclarée `dépend_de` : métrique propriétaire de cet outil.
- [[Ratio backlinks-trafic]] — voisinage : le score seul ne suffit pas à décider.
- [[Domaine référent]] — voisinage : la diversité des sources pèse plus que le volume.
- [[Critère anti-vanité]] — `complète` : même refus, formulé comme règle de mesure.
