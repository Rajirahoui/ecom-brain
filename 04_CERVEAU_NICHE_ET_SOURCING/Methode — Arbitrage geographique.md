# Méthode — Arbitrage géographique (US/UK → FR)

> Actée par Raji le 2026-08-21. S'ajoute au protocole de recherche produit comme **source de vivier n° 2**, à côté du spy FR. Première application : `Recherches/2026-08-21 — Campagne 9 (arbitrage géographique US-UK → FR)/`.

## Le principe

Trouver des boutiques qui **chiffrent déjà** sur un marché anglo (US, UK — extensible DE/AU/CA) avec la **France quasi absente** (< 10 % du trafic/de la pub), et répliquer l'offre en France à 100 %. La preuve qu'elles chiffrent : **grosses visites mensuelles + beaucoup d'ads actives** (une boutique n'entretient pas des centaines de créas qui perdent de l'argent).

## La recette (TrendTrack UI — l'API ne sert qu'en dépannage)

1. **Vivier** : `shops?tab=top-scaling&market=US%3Dmain` (puis `GB%3Dmain`) `&minTraffic=30000-50000&minAds=50-100&adsTimePeriod=last7d&minProducts=3&maxProducts=100&minBestSellerPrice=40&maxBestSellerPrice=400` — le filtre prix cadre le middle ticket, le filtre produits écarte marketplaces et mono-tests.
2. **Preuve** : colonne Meta Ads de la liste + `adstransparency.google.com/?region=<pays>&domain=<domaine>` pour le compteur Google.
3. **Filtre gate immédiat** — ce que le top-scaling anglo ramène en masse et qui meurt d'office : skincare/cosmétique (CPNP), ingérables/compléments, mode/lingerie femme (images), pseudoscience et faux héritage de marque (constaté : « fréquences qui détruisent les parasites » à 411 ads, « depuis 1964 » inventé à 672 ads). **≈ 60 % du vivier meurt ici.**
4. **Présence FR — les deux vrais critères (précisés par Raji le 21/08)** :
   - **Part FR < 10 % du trafic** — c'est LE critère, pas l'existence d'un site localisé. Un `/fr` actif avec 0 % de trafic FR (cas ironway, mesuré) = la porte est grande ouverte, pas fermée. Se mesure sur la fiche TrendTrack (bloc « Pays visiteurs » de l'UI, ou `topCountries` par l'API — 4 crédits/boutique).
   - **SERP FR non saturée de concurrents spécialistes** — même test que la grille FR : qui tient la page de la tête française ? Zéro spécialiste = ✔✔ · un spécialiste isolé = ✔ · plusieurs spécialistes installés = ⚠ différenciation obligatoire ou passer.
5. **Puis la grille FR standard, sans exception** : volume/intention/CPC Ubersuggest, SERP (spécialiste dans le top 3 ?), plancher détail, sourcing aux critères formation, € nets/commande à panier 100-300. L'arbitrage géographique fournit des candidates — il ne dispense d'aucun gate.
6. **Règle du mot-clé unique (posée par Raji le 21/08)** : pour l'entrée **Google Ads**, il faut **UN SEUL mot-clé FR volumineux** (repère : « wc japonais 12K » — ordre de grandeur 10-15 000+) sur lequel se positionner. **La grappe ne sert qu'après** : collections et SEO. Une niche étrangère validée dont la tête FR traduite reste petite (cas Bullymake : 18 100 US → 2 900 FR) n'est **pas** une niche Google Ads FR — c'est un dossier Meta, ou une niche à revisiter quand le marché FR aura grossi. Conséquence de filtre : dans le vivier géo, exiger d'abord **beaucoup d'ads GOOGLE chez eux** (preuve que la recherche convertit), puis vérifier que la tête FR traduite porte seule le volume.

## Ce que la première passe a appris

- Les scalers anglo d'interruption **valident les conclusions Meta de la grille FR** (harnais, oreiller cervical, coussin gel, tire-lait) — quand une niche FR est conclue « bonne niche, mauvais canal », son jumeau anglo qui explose en ads en est la contre-épreuve.
- La réplication FR d'un scaler d'interruption est un dossier **cerveau 05 (Meta)**, pas un store Google — le classer tout de suite dans le bon canal évite de refaire l'analyse.
- Le modèle « marque premium à capital » (valises NOBL, 2 045 ads) se repère mais ne se réplique pas en drop — le noter comme lecture de marché, pas comme candidate.
