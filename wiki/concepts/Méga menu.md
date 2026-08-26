---
type: concept
title: Méga menu
aliases: [Mega menu, Menu principal, Collection mère et fille, Collection mère, Collection fille, Navigation principale]
topics: [[[Acquisition payante]]]
cerveaux: [TECHNIQUE, INTENTION]
knowledge_domain: ecommerce
relations:
  - {type: dépend_de, target: "[[Mot-clé de collection]]"}
  - {type: permet, target: "[[Maillage interne]]"}
created: 2026-08-14
updated: 2026-08-26
tags: [seo, architecture, shopify, navigation, technique]
---

# Méga menu

## Définition synthétique

La navigation principale d'une boutique, structurée en **collections mères et filles**. Ce n'est pas un élément de confort : c'est le principal dispositif de [[Maillage interne]] du site, et le point de passage obligé entre la recherche de mots-clés et le build.

Un site sans méga menu n'est pas une boutique — même en mono-produit, il en faut un, ne serait-ce que pour porter les pages de confiance (contact, qui sommes-nous).

## Points importants

- **L'effet de groupe est la vraie raison d'être.** Regrouper les collections par axe (par âge, par épaisseur, par saison) fait que les pages d'un même axe se renforcent mutuellement, chacune pointant vers ses sœurs. C'est le regroupement qui produit la puissance, pas la liste.
- **L'ordre est une transmission de force.** La première position transmet le plus de jus. Règle SEO : d'abord la collection au plus fort volume. Règle e-commerce : d'abord la plus rentable. Pour un site neuf sans données de vente, appliquer la règle SEO, puis basculer sur la rentabilité une fois les best-sellers connus.
- **Choisir la collection mère : la logique prime sur le volume.** Il est acceptable qu'une fille pèse plus que sa mère (« gigoteuse bébé fille » > « gigoteuse bébé »). Ce qui ne l'est pas, c'est d'inverser la hiérarchie logique.
- **Solution de repli** quand aucune collection ne peut servir de mère : des entrées de regroupement sans volume propre (« par saison », « par âge »). Moins bon en SEO, et la source l'admet comme un choix de facilité.
- **Les collections filles se rangent par volume décroissant.**
- **L'ordre des collections distribue la puissance** : la première reçoit le plus de jus. Arbitrage donné — **volume au lancement, rentabilité une fois les best-sellers connus** (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-seo-17-preparer-son-mega-menu]] @00:04:12) `asserted`.
- **Structurer par axes** (par âge, par épaisseur…) : les pages d'un même axe se renforcent entre elles (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-seo-17-preparer-son-mega-menu]] @00:03:08) `asserted`.
- **Les mots-clés à faible volume ne deviennent pas des collections** mais des fiches produits (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-seo-17-preparer-son-mega-menu]] @00:01:02) `asserted`.

## Méthodes

1. Concevoir le menu dans un outil d'organigramme (MindMaster cité), pas en carte mentale — le rendu doit ressembler à la structure Shopify.
2. Faire figurer les volumes de chaque mot-clé, **issus d'une seule source** : ne pas mélanger SEMrush et Ubersuggest, sous peine de ratios faussés.
3. Identifier les mères (fort volume, et sous lesquelles les autres se rangent), puis les filles.
4. Dans Shopify : Contenu → Menus → Menu principal. **Créer les collections avant de les lier.** L'imbrication se fait en déplaçant l'élément vers la droite.
5. N'employer un LLM qu'en dernier recours : il produit le même découpage pour tout le monde (« tri par fonction », « tri par… »).

## Contradictions / points de vue

- **Défaut connu du thème Dawn, et son coût.** Cliquer sur une collection mère n'ouvre pas la collection, ça déroule seulement le sous-menu. Le contournement consiste à mettre `#` sur la mère et à créer une fille « Tout » pointant vers la vraie collection — mais **l'ancre porte alors le mot « Tout » au lieu du mot-clé**, ce qui dégrade le signal SEO. La source recommande elle-même de corriger le thème en Liquid plutôt que de contourner (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-17-17-mega-menu-obligatoire]] @00:15:42 et @00:16:03) `asserted`. Voir `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Code_Theme_Liquid`.

## Sources

- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-17-17-mega-menu-obligatoire]] @00:02:44 — l'effet de groupe.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-17-17-mega-menu-obligatoire]] @00:04:12 — l'ordre comme transmission de jus, et l'arbitrage SEO/rentabilité.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-17-17-mega-menu-obligatoire]] @00:10:24 — la logique prime sur le volume dans le choix de la mère.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-17-17-mega-menu-obligatoire]] @00:15:42 — le défaut Dawn et son contournement.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-12-12-confirmer-notre-niche]] @00:01:35 — le méga menu comme test de viabilité d'une niche.

## Concepts liés

- [[Mot-clé de collection]] — relation déclarée `dépend_de` : sans collections disponibles, pas de menu constructible.
- [[Maillage interne]] — relation déclarée `permet` : le menu est le premier réseau de liens internes du site.
- [[Cannibalisation]] — voisinage : deux entrées de menu visant le même mot-clé se nuisent.
