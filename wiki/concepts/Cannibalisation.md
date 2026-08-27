---
type: concept
title: Cannibalisation
aliases: [Cannibalisation de mots-clés, Cannibalisation des pages, Keyword cannibalization, Duplicate content]
topics: [[[Acquisition payante]]]
cerveaux: [TECHNIQUE, INTENTION]
knowledge_domain: ecommerce
relations:
  - {type: dépend_de, target: "[[Mot-clé de collection]]"}
  - {type: dépend_de, target: "[[Intention de recherche]]"}
created: 2026-08-14
updated: 2026-08-27
tags: [seo, architecture, mots-cles, technique]
---

# Cannibalisation

## Définition synthétique

Deux pages d'un même site qui visent **la même intention de recherche**. Google ne sait pas laquelle mettre en avant, alterne entre les deux, et les deux perdent des positions.

> [!check] Correction du 2026-08-27 — le critère est l'intention, pas le mot-clé
> La définition d'origine faisait du **mot-clé commun** le critère de cannibalisation. C'est incomplet dans les deux sens. **Deux mots-clés différents cannibalisent** s'ils portent la même intention — « cage de transport pour chien » et « caisse de transport pour chien » sont deux vocabulaires pour le même achat. Et **deux pages sur le même sujet ne cannibalisent pas** si leurs intentions diffèrent — une collection « cookie pépites chocolat » et un article « meilleurs cookies pépites chocolat » ont chacune leur place. La règle exacte : *le problème vient du rôle trop proche des pages, pas du mot-clé partagé.*

C'est une contrainte **d'architecture**, à poser au blueprint : elle se corrige mal une fois le site construit, parce qu'elle oblige à supprimer ou fusionner des pages déjà indexées.

## Points importants

- **Règle de base : une page = un mot-clé principal**, qui est le H1, entouré de mots-clés secondaires.
- **Les quasi-doublons cannibalisent aussi.** Un accent en plus, un pluriel, une variante orthographique : ce ne sont pas deux mots-clés, c'est un seul avec des graphies. Ils deviennent secondaires sur une même page.
- **Le mot-clé principal du site est réservé.** Il porte le nom de domaine et sature la page d'accueil ; en faire aussi une collection cannibalise mécaniquement.
- **Les variantes à fort volume ne se jettent pas** : elles deviennent mots-clés secondaires de la page d'accueil, qui est la page à plus fort trafic.
- **Troisième coût, technique** : deux pages identiques consomment le [[Budget de crawl]] pour un seul résultat (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-seo-16-cannibalisation]] @00:02:00) `asserted`.
- **Le cas type est lexical** : « pochette ordinateur » et « housse ordinateur » — deux vocabulaires du même persona, même SERP (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-seo-16-cannibalisation]] @00:00:37) `asserted`.
- ⭐⭐ **Le motif mécanique, énoncé clairement** : **Google ne place qu'une seule URL d'un même site sur un mot-clé** (exception faite des requêtes les plus faibles, sur lesquelles il ne faut pas compter). La conséquence n'est donc pas de perdre une place parmi plusieurs — c'est que **la bonne page n'est pas devant**, et que la visibilité alterne sans arbitrage stable (source: [[wiki/sources/2026-08-27-la-meute-app-seo-on-site-01-21-fondations-on-page]] @00:01:07) `asserted`.
- ⭐ **Deux pages peuvent viser le même sujet sans se cannibaliser** si leurs intentions sont réellement distinctes — collection contre comparatif, transactionnel contre informationnel (source: [[wiki/sources/2026-08-27-la-meute-app-seo-on-site-01-21-fondations-on-page]] @00:03:03) `asserted`.
- **Une SERP mixte complique l'arbitrage** : quand les résultats mélangent collections et articles, c'est au marchand de trancher selon son catalogue — s'il ne vend pas le produit, il fait l'article (source: [[wiki/sources/2026-08-27-la-meute-app-seo-on-site-01-21-fondations-on-page]] @00:03:49) `asserted`.
- **Les slugs trop proches y participent** : Google utilise un **crawl prédictif** qui se base sur la construction des URL pour anticiper leur contenu. Deux slugs quasi identiques brouillent ce signal (source: [[wiki/sources/2026-08-27-la-meute-app-seo-on-site-01-21-fondations-on-page]] @00:03:23) `asserted`.
- **Le blog sert à capter les requêtes que les pages produit et collection ne peuvent pas viser** sans se cannibaliser entre elles. C'est sa justification structurelle, indépendamment du volume. (source: [[wiki/sources/2026-08-27-la-meute-app-blogs-02-22-redaction-et-capture]]) — `asserted`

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
- [[wiki/sources/2026-08-27-la-meute-app-blogs-02-22-redaction-et-capture]] — le blog comme exutoire des requêtes non commerciales.

## Concepts liés

- [[Mot-clé de collection]] — relation déclarée `dépend_de` : c'est au tri des collections que le risque se crée.
- [[Longue traîne]] — voisinage : un découpage trop fin des fiches produit peut cannibaliser aussi.
- [[Maillage interne]] — voisinage : deux pages concurrentes se volent aussi le jus interne.
