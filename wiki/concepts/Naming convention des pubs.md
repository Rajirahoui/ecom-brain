---
type: concept
title: Naming convention des pubs
aliases: [Nommage des pubs, Naming convention, Convention de nommage, Nom de pub Meta, Nommage des créas, Nom de fichier créa, Naming]
topics: [[[Acquisition payante]]]
knowledge_domain: ecommerce
cerveaux: [META]
relations:
  - {type: permet, target: "[[AB test]]"}
created: 2026-11-08
updated: 2026-11-08
tags: [ecom, concept, meta-ads, nommage, testing]
---

# Naming convention des pubs

> Connaissance précise et durable. Une seule note par idée, enrichie au fil des sources. Alias : voir frontmatter.

## Définition synthétique

Une seule façon de nommer campagnes, ensembles, pubs et fichiers, telle qu'en lisant un nom on sait ce qui est testé, pour qui, à quel stage du funnel et sous quelle forme, sans ouvrir la pub ; et telle que le gestionnaire de publicités se lit par filtre « le nom contient ». Le nom du fichier livré est le nom de la pub dans la régie.

## Points importants

- Nom de pub en 7 morceaux, toujours dans cet ordre : Lot (B + 4 chiffres, un lot = une idée testée) _ N° de pub (2 chiffres) _ SousAngle _ Avatar _ Stage (TOFU, MOFU, BOFU) _ Format (Static, UGC, Native, Motion, IA) _ Concept (Headline, Testimonial, Podcast, TierList, StreetInterview…). Exemple : `B0124_01_BackPain_OfficeWorkers_MOFU_Static_Headline`. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 08-NAMING)
- Vidéo à plusieurs hooks : suffixe _H1, _H2, _H3 ; chaque hook est une pub séparée. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 08-NAMING)
- Campagne : Pays_Budget_Marque_Produit_Rôle_Date, avec Budget = ABO ou CBO et Rôle = Testing ou Scaling ; ensemble = le lot et ce qu'il teste. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 08-NAMING § 3 étages)
- Fichier livré = nom de pub + taille (_1x1, _4x5, _9x16) + _v2 en cas de correction ; rangé par étage TOFU / MOFU / BOFU. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 08-NAMING, ziad § 11)
- Quatre règles d'écriture : tiret bas entre les morceaux, ni espace ni accent ; codes écrits exactement comme dans la liste, majuscules comprises ; ordre immuable ; un mot absent de la liste n'existe pas, on l'ajoute d'abord. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 08-NAMING § règles)
- Une pub gagnante garde exactement son nom en passant en Scaling ; on ne renomme jamais une pub. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 08-NAMING)
- La liste des codes (angles, sous-angles, avatars, concepts par format) vit dans un fichier par marque, avec une phrase de définition par code. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 08-NAMING § ta liste)
- **Arbitrage de Raji du 2026-11-08** : cette convention remplace celle du cerveau 05 (`<niche>_<angle>_<typeDeHook>_<format>_v<n>` dans `05_CERVEAU_META_ADS/Creatives_et_Briefs/Briefs_UGC_et_Editeurs.md`). Promotion à faire dans le cerveau ; fiche `docs/superpowers/reconciliation/2026-11-08-05-META.md`.

## Méthodes

Avant chaque lot : « nouveau lot B0125, sous-angle X, avatar Y, stage MOFU ». Lecture des résultats : filtrer le gestionnaire sur `_BackPain_`, `_TOFU_` ou `_UGC_` pour comparer angles, avatars, stages et formats entre eux.

## Sources

- [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 08-NAMING, hamid § 5, ziad § 11 : la convention et son application aux fichiers.

## Concepts liés

- [[AB test]] : le nom rend chaque variable de test lisible dans la régie.
- [[Stages of awareness]] : le morceau Stage reprend les trois étages du funnel que le cerveau 05 adosse à l'awareness.
- [[Static design]] et [[Hook body CTA]] : les concepts nommés dans le 7e morceau.
