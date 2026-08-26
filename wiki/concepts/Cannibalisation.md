---
type: concept
title: Cannibalisation
aliases: [Cannibalisation de mots-clés, Cannibalisation des pages, Keyword cannibalization, Duplicate content]
topics: [[[Acquisition payante]]]
cerveaux: [TECHNIQUE, INTENTION]
knowledge_domain: ecommerce
relations:
  - {type: dépend_de, target: "[[Mot-clé de collection]]"}
created: 2026-08-14
updated: 2026-08-26
tags: [seo, architecture, mots-cles, technique]
---

# Cannibalisation

## Définition synthétique

Deux pages d'un même site visant le même mot-clé, ou deux mots-clés quasi identiques. Google ne sait pas laquelle mettre en avant, se partage entre les deux, et les deux perdent des positions.

C'est une contrainte **d'architecture**, à poser au blueprint : elle se corrige mal une fois le site construit, parce qu'elle oblige à supprimer ou fusionner des pages déjà indexées.

## Points importants

- **Règle de base : une page = un mot-clé principal**, qui est le H1, entouré de mots-clés secondaires.
- **Les quasi-doublons cannibalisent aussi.** Un accent en plus, un pluriel, une variante orthographique : ce ne sont pas deux mots-clés, c'est un seul avec des graphies. Ils deviennent secondaires sur une même page.
- **Le mot-clé principal du site est réservé.** Il porte le nom de domaine et sature la page d'accueil ; en faire aussi une collection cannibalise mécaniquement.
- **Les variantes à fort volume ne se jettent pas** : elles deviennent mots-clés secondaires de la page d'accueil, qui est la page à plus fort trafic.
- **Troisième coût, technique** : deux pages identiques consomment le [[Budget de crawl]] pour un seul résultat (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-seo-16-cannibalisation]] @00:02:00) `asserted`.
- **Le cas type est lexical** : « pochette ordinateur » et « housse ordinateur » — deux vocabulaires du même persona, même SERP (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-seo-16-cannibalisation]] @00:00:37) `asserted`.

## Méthodes

1. Avant le build, lister un mot-clé principal unique par page prévue.
2. Regrouper les variantes orthographiques comme secondaires sur la page qui porte la forme canonique.
3. Vérifier qu'aucune collection ne vise le mot-clé du nom de domaine.
4. En cas de doute entre une ou deux pages sur des mots-clés voisins, vérifier si les SERP des deux requêtes retournent les mêmes sites — si oui, une seule page.
5. Ne jamais changer une URL déjà indexée pour corriger : ça crée une 404, que Google pénalise.
- Test outillé : `1or2pages.com` compare les SERP de deux requêtes — verdict « une seule page » à **6 résultats communs sur 10** (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-seo-16-cannibalisation]] @00:05:07) `asserted` ; ~8/10 cité ailleurs dans le corpus, c'est l'outil qui tranche.

## Sources

- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-15-15-recherche-de-mots-cles]] @00:17:55 — énoncé de la règle et du duplicate content.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-15-15-recherche-de-mots-cles]] @00:00:46 — une page, un mot-clé principal, qui est le H1.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-12-12-confirmer-notre-niche]] @00:04:28 — le cas du mot-clé principal réservé à la page d'accueil.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-15-15-recherche-de-mots-cles]] @00:22:50 — l'interdiction de changer une URL indexée.

## Concepts liés

- [[Mot-clé de collection]] — relation déclarée `dépend_de` : c'est au tri des collections que le risque se crée.
- [[Longue traîne]] — voisinage : un découpage trop fin des fiches produit peut cannibaliser aussi.
- [[Maillage interne]] — voisinage : deux pages concurrentes se volent aussi le jus interne.
