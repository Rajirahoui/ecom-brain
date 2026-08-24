---
type: source
title: "A guide to Google Search ranking systems — Google Search Central"
created: 2026-08-24
updated: 2026-08-24
tags: [seo, ranking, google, emd, serp, source-primaire]
sources: "https://developers.google.com/search/docs/appearance/ranking-systems-guide"
auteur: Google
publie: "page vivante — consultée le 2026-08-24"
conflit_interet: "aucun au sens commercial. Biais à garder en tête : Google nomme des systèmes sans jamais donner leur poids ni leur interaction. La liste dit ce qui existe, pas ce qui pèse."
---

# Guide des systèmes de classement de Google Search

## Résumé

L'inventaire officiel des systèmes que Google dit utiliser pour classer. Il vaut surtout comme **garde-fou** : il permet de distinguer un système que Google nomme d'une invention de formateur.

Deux enseignements de structure, plus utiles que la liste elle-même :

1. **La page sépare les systèmes actifs des systèmes retirés.** Plusieurs noms encore employés partout dans le milieu SEO sont classés « retirés » — non pas supprimés, mais **absorbés dans le cœur du classement**.
2. **Aucun poids n'est donné.** La page dit ce qui existe, jamais ce qui pèse ni comment les systèmes interagissent.

## Claims

- **[§ Exact match domain system]** `cited` — Les mots du nom de domaine comptent parmi de nombreux facteurs de pertinence, **mais le système « exact match domain » existe pour éviter de trop créditer** un contenu hébergé sous un domaine conçu pour correspondre exactement à une requête. → concepts: [[Exact match domain]]
- **[§ Site diversity system]** `cited` — Google n'affiche en général **pas plus de deux résultats du même site** dans le haut de page, pour qu'aucun site ne domine tout le top. Des exceptions existent quand le système juge la pertinence particulièrement forte. → concepts: [[SERP]]
- **[§ Retired systems]** `cited` — **Le système Helpful Content, annoncé en 2022, est devenu partie du cœur du classement en mars 2024.** Panda y a été intégré en 2015, Penguin en 2016, Hummingbird date de 2013. Conséquence : il n'y a plus de « mise à jour Helpful Content » séparée à attendre ou à diagnostiquer — ces effets passent désormais par les core updates. → concepts: [[E-E-A-T]]
- **[§ Reviews system]** `cited` — Le système d'avis vise à récompenser les évaluations de qualité : analyse pertinente, recherche originale, **écrites par des experts ou des passionnés qui connaissent le sujet**. → concepts: [[E-E-A-T]], [[Avis importés et conformité]]
- **[§ Link analysis / PageRank]** `cited` — PageRank est nommé comme l'un des systèmes de cœur, en service depuis le lancement de Google, parmi plusieurs systèmes qui interprètent les liens entre pages. → concepts: [[Backlink]]
- **[§ Systèmes actifs]** `cited` — Inventaire des autres systèmes nommés : BERT, déduplication, fraîcheur (« query deserves freshness »), neural matching, contenu original, rétrogradation par retraits, passage ranking, RankBrain, information fiable, diversité de site, détection de spam (SpamBrain). **MUM est nommé mais explicitement décrit comme non utilisé pour le classement général** — seulement pour des applications ciblées. → concepts: [[SERP]]

## ⚠️ Contradiction — EMD, et elle vise une décision irréversible

Notre concept [[Exact match domain]] pose qu'un EMD « capte les recherches commerciales et navigationnelles portant sur le terme générique, puisque le nom du site *est* la requête ». Source : formation La Meute, label `asserted`.

**La source primaire dit que ce crédit est précisément ce que Google amortit.** Le système EMD est décrit comme existant pour ne pas trop créditer les domaines conçus pour matcher une requête.

Une seconde trace, indépendante et de fiabilité moindre, va dans le même sens : l'analyse de la fuite API 2024 mentionne des pénalités visant les domaines correspondant exactement à des requêtes non brandées (`asserted`, ingéré séparément).

**Les deux claims sont conservées, aucune n'est rétrogradée.** Ce que la confrontation établit :

- L'écart est réel et il porte sur le **bénéfice**, pas sur l'existence du signal. Google confirme que les mots du domaine comptent ; il dit borner le cas particulier de l'EMD.
- Le dispositif vise les domaines **conçus pour correspondre à une requête**. Un EMD brandé — la variante que notre propre page appelle déjà « le compromis courant » — y est nettement moins exposé qu'un EMD pur.
- **L'enjeu est immédiat** : chez nous le nom de domaine est une décision d'intake, irréversible par construction.

**Non tranché ici.** Un cas `contredit` remonte à Raji. Ma recommandation, qui ne vaut pas décision : privilégier l'EMD brandé ou le branding pur, et cesser de compter sur la captation générique comme argument en faveur du domaine exact.

## Hook opérationnel

`knowledge_domain: ecommerce`

- **Cerveau NICHE + TECHNIQUE + CRÉATION** — la contradiction EMD les concerne tous les trois, puisque le nommage se décide à l'intake et engage le branding. À porter au prochain nommage, pas après.
- **Cerveau INTENTION** — la règle des deux résultats par site cadre la lecture de SERP et le teardown concurrent : un domaine qui occupe visuellement le haut de page ne peut le faire qu'à deux entrées.
- **Cerveau MÈRE** — l'absorption du Helpful Content dans le cœur en mars 2024 périme toute doctrine qui attendrait une mise à jour dédiée.

## Limite de cette source

Page **vivante**, sans version ni date affichée. Elle **nomme sans pondérer** : aucun poids, aucune interaction entre systèmes, aucune indication de ce qui domine. Quiconque en tire un classement de facteurs par importance l'a ajouté lui-même. À revérifier avant tout usage engageant.

Capture brute : `raw/web/2026-08-24-google-ranking-systems-guide.md`
