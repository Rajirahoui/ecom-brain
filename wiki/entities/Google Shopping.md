---
type: entity
title: Google Shopping
aliases: [réseau Shopping, annonces Shopping, Shopping ads, PLA, Product Listing Ads]
entity_kind: plateforme
topics: [[[Acquisition payante]]]
cerveaux: [INTENTION]
knowledge_domain: ecommerce
relations:
  - {type: depend_de, target: "[[Google Merchant Center]]"}
created: 2026-08-08
updated: 2026-08-08
tags: [google-shopping, annonces-produit, sea, campagne-shopping]
---

# Google Shopping

## Ce que c'est

Google Shopping est la surface d'annonces produit de [[Google Ads]] : au lieu d'un bloc de texte, l'internaute voit une vignette avec image, titre et prix, servie en réponse à une requête. Pour une boutique Shopify FR, c'est la surface par défaut du média payant sur intention, parce qu'elle diffuse le catalogue lui-même plutôt qu'un message écrit sur le catalogue. Elle ne se pilote pas comme le réseau de recherche : elle dépend d'un catalogue approuvé dans [[Google Merchant Center]] et se nourrit du [[Flux produit]].

## Points importants

- **Une annonce = une fiche produit visible.** L'annonce Shopping affiche directement l'image, le titre et le prix, là où le réseau de recherche n'expose que du texte (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:04:44) `asserted`.
- **Pourquoi la source la juge plus convertissante** : l'internaute voit le produit et le prix *avant* de cliquer, donc il arrive sur la boutique en sachant à quoi s'attendre — l'annonce filtre les clics non qualifiés en amont (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:04:44) `asserted`. **Aucune mesure n'est fournie** : ni taux de conversion comparé, ni échantillon, ni période. C'est un raisonnement de mécanisme, pas une donnée.
- **Le pilotage change de nature.** Sur Shopping, l'annonceur ne choisit pas ses mots-clés : Google se nourrit des informations du flux — titre et description en premier lieu — pour décider sur quelles requêtes servir le produit. On ne se positionne pas, on se rend compréhensible (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:26:18, @00:05:13) `asserted`. Conséquence : le levier d'optimisation principal n'est pas l'enchère sur mot-clé mais la qualité du [[Flux produit]] — et le contrôle a posteriori se fait via l'onglet termes de recherche et les listes d'exclusion de [[Google Ads]].
- **Ce qui fait la performance d'une vignette** selon la source : image de qualité, prix cohérent, titre et description travaillés. Une description qui décrit autre chose que le produit vendu — l'exemple donné oppose un robot aspirateur et un aspirateur à main — dégrade la capacité de Google à servir le produit (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:05:44) `asserted`.
- **Sélection produit inversée par rapport au social payant.** Shopping ne diffuse que ce que les gens cherchent déjà : un produit à effet de surprise dont le mot-clé n'a aucun volume n'y trouve pas de demande à capter (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:06:11) `asserted`. Voir [[Volume de recherche]] et [[Effet wow]].
- **Deux types de campagne, dans cet ordre.** À la création de campagne, on choisit entre *Shopping Standard* et *Performance Max*. La règle de séquencement énoncée est claire : commencer en Shopping Standard, et ne passer à Performance Max qu'une fois qu'on dispose de données — PMax est décrit comme puissant mais inadapté à un compte sans historique (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:40:22) `asserted`. Le même principe gouverne le passage du CPC manuel au ROAS cible, voir [[Stratégie d'enchère]].
- **Dépendance dure au catalogue.** Aucune diffusion Shopping n'est possible sans compte [[Google Merchant Center]] lié et sans produits approuvés dans celui-ci (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:17:29, @00:32:50) `asserted`.

## Ligne licite / ligne interdite

La vignette Shopping est une promesse compacte : une image, un titre, un prix. Chacun des trois peut mentir.

- **Licite** : une image du produit réellement expédié, un titre qui décrit ce que l'on vend, le prix réellement payé au paiement, une réduction affichée qui correspond à une baisse réelle depuis un prix réellement pratiqué.
- **Interdit** : image d'un produit plus haut de gamme que celui livré, prix d'appel qui remonte au panier, prix barré fictif servant à fabriquer une remise, titre gonflé par des mots-clés que le produit ne mérite pas.
- **Images produit** : aucun visage d'homme visible, aucune femme à l'image. La contrainte se traite à la production des visuels, avant l'envoi du flux — une image non conforme envoyée au Merchant Center est déjà diffusée.

## Contradictions / points de vue

> Aucune source contradictoire dans le wiki à ce jour. Le point de vue ci-dessous est donc mono-source et non arbitré.

- **[[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:04:44** `asserted` : Shopping convertirait mieux que le réseau de recherche parce que l'internaute voit l'image, le titre et le prix avant de cliquer. Position d'un annonceur qui déclare consacrer 80 % de sa pratique à cette stratégie — boutique nichée diffusée en Shopping — et ne recourir au réseau de recherche que sur du mono-produit tendanciel (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:39:25) `asserted` — à confronter à une seconde source avant d'en faire une règle.

## Sources

- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:04:44, @00:05:13, @00:05:44, @00:06:11, @00:26:18, @00:39:25, @00:40:22 — fonctionnement de la surface, pilotage par le flux, sélection produit et choix du type de campagne.
- Les horodatages qui ne figurent pas parmi les claims indexées de la page source proviennent de la partie démonstration du transcript ; ils sont labellisés `asserted` par défaut — propos de l'auteur commentant son écran, aucune mesure produite.

## Concepts / entités liés

- [[Google Merchant Center]] — dépendance dure : pas de catalogue approuvé, pas de diffusion (relation déclarée en frontmatter).
- [[Flux produit]] — ce qui alimente la surface et lui tient lieu de ciblage.
- [[Google Ads]] — la régie depuis laquelle la campagne se crée et se pilote.
- [[Volume de recherche]] — condition d'existence d'une demande à capter sur cette surface.
- [[Effet wow]] — logique de sélection produit opposée, inopérante ici.
- [[Stratégie d'enchère]] — le réglage d'enchère de la campagne Shopping Standard.
