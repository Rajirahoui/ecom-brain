---
type: source
title: "La Meute (app) — Recherche de Niche Ads 2 : Classer ses niches"
created: 2026-08-26
updated: 2026-08-26
tags: [recherche-de-niche, la-meute, google-ads, cpc, intention-de-recherche, saisonnalite]
sources: "[[raw/transcripts/2026-08-26-la-meute-app-04-recherche-de-niche-ads-02-classer-ses-niches]]"
auteur: Amine (La Meute)
publie: 2026-08-12
duree: 00:04:04
conflit_interet: "formateur vendant l'accès à sa communauté ; le fichier de classement est distribué avec la formation"
---

# La Meute (app) — Recherche de Niche Ads 2 : Classer ses niches

## Résumé

Démonstration à l'écran du **classeur de classement des niches** distribué avec le module : une ligne par niche trouvée, à remplir pour chacune, « si vous trouvez 100 niches vous le faites 100 fois ». Leçon courte et purement opératoire.

Elle recoupe presque colonne pour colonne le classeur produit par `_Scripts/build_recherche.py` côté vault, et apporte deux gestes de relevé que la grille du vault ne portait pas.

## Claims

- **[00:00:20]** `asserted` — **Colonnes du classeur** : mot-clé principal · volume du mot-clé principal · volume total de la niche (nommé TAM) · CPC · intention de recherche · tendance et saisonnalité · un concurrent récemment lancé qui chiffre sur Google Ads · marge moyenne et nombre de produits · sourcing (fournisseurs trouvables, agent nécessaire ou non). → concepts: [[Validation de niche]], [[Volume de recherche]]
- **[00:00:49]** `asserted` — **Le CPC se relève sur Google Keyword Planner, jamais sur SEMrush** : « ce n'est pas la data exacte » chez ce dernier. Méthode : noter le mot-clé le moins cher et le plus cher que donne le Planner, puis en faire la moyenne. → concepts: [[CPC]], [[Semrush]]
- **[00:01:11]** `asserted` — **L'intention de recherche ne se lit pas dans l'outil, elle se tranche sur la SERP.** SEMrush étiquette une même requête tantôt transactionnelle tantôt informationnelle ; le verdict se prend en ouvrant Google — des sites e-commerce ou Amazon en résultats valent transactionnel. Le contre-exemple donné est sa propre niche, étiquetée « navigationnelle », étiquette qui ne dit rien. → concepts: [[Intention de recherche]], [[SERP]]
- **[00:02:19]** `asserted` — **Lecture de tendance en trois fenêtres** : cinq dernières années, première année, dernière année. Objectif : distinguer une niche qui se vend toute l'année avec des pics (recommandée) d'une niche mono-saison (déconseillée). Exemple : le sac cabine vend toute l'année avec des pics aux vacances, l'été et les deux derniers mois. → concepts: [[Saisonnalité]], [[Google Trends]]
- **[00:02:56]** `asserted` — Colonne concurrent : y noter **un concurrent lancé récemment qui chiffre sur Google Ads**, pas un leader installé. C'est la preuve que le canal est encore ouvert à un entrant. → concepts: [[Veille concurrentielle]]
- **[00:03:19]** `asserted` — Rappel du plancher de marge : **x3 à x4 minimum**, colonne à remplir avec le nombre de produits disponibles dans la niche. → concepts: [[Critères produit winner]]

## Contradictions repérées

- **Aucune contradiction ; deux compléments pour le vault.** Le classeur de campagne existant (`_Scripts/build_recherche.py`) couvre déjà volume, difficulté, panier et sourcing. Les deux gestes à ajouter sont le **relevé CPC sur Keyword Planner en moyenne bas/haut** — le vault relève aujourd'hui le CPC via Ubersuggest, dont l'écart avec les données Google est du même ordre que celui déjà mesuré sur les volumes — et la colonne **concurrent récent qui chiffre**, absente de la grille.
- **Divergence d'outil à assumer** — la source construit tout son relevé sur SEMrush (payant) et Keyword Planner ; le vault a câblé Ubersuggest en MCP et compare son plancher à cette mesure. Un CPC ou un volume relevé chez SEMrush ne se compare pas aux seuils du vault sans conversion, comme déjà consigné dans `04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention`.
