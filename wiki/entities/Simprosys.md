---
type: entity
title: Simprosys
aliases: [Simprosys Google Shopping Feed, Simprosys Infomedia, Sprice, syprosis]
entity_kind: outil
topics: []
cerveaux: [TECHNIQUE, INTENTION]
knowledge_domain: ecommerce
relations: []
created: 2026-08-08
updated: 2026-08-26
tags: [simprosys, flux-produit, suivi-conversion, application-shopify]
---

# Simprosys

## Ce que c'est

Simprosys est une application Shopify qui synchronise le catalogue d'une boutique vers [[Google Merchant Center]] et pose le pixel de conversion Google. Elle s'installe depuis l'admin Shopify, se connecte au compte Google du marchand, puis sert de couche de réglage entre les fiches produit et le [[Flux produit]] attendu par Google. C'est l'outil retenu dans la source pour éviter d'ajouter les produits à la main dans le Merchant Center.

> **Nom déformé dans le transcript.** La transcription automatique de la vidéo écrit « Sprice » puis « syprosis ». Il s'agit du même outil, Simprosys, cité à l'oral. Ces graphies sont conservées en alias pour qu'une recherche dans le vault n'aboutisse pas dans le vide.

## Points importants

- **Ce qu'elle règle en un endroit** (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:24:43 → @00:32:20) `asserted` :
  - connexion au compte Google et sélection du compte Merchant Center cible, puis choix d'une intégration avancée pour accéder au détail des réglages ;
  - périmètre : quels produits partent au flux ;
  - **titre et description** : titre/description par défaut de la fiche, ou titre/description SEO — le réglage central, voir [[Shopify]] et [[Flux produit]] ;
  - **variantes** : n'envoyer que la première variante, ou toutes comme autant de produits distincts. Arbitrage donné : toutes les variantes quand la couleur est le critère d'achat (une requête « plante rouge » ne doit pas renvoyer la verte), première variante seulement quand les déclinaisons sont secondaires (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:28:24, @00:28:55, @00:29:19) `asserted` ;
  - politique d'inventaire suivant le stock Shopify, images additionnelles, description enrichie ;
  - **catégorie Google** du produit, tranche d'âge, genre, et état du produit — à renseigner « neuf » sauf si le produit ne l'est réellement pas (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:29:48, @00:30:21) `asserted` ;
  - **identifiants produit** : GTIN (le code-barres unique) en premier choix, « custom product » en repli quand le GTIN n'existe pas (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:30:53, @00:31:20) `asserted` ;
  - prix TTC, prix promotionnel remonté à la place du prix par défaut, tags UTM pour le suivi, format d'identifiant, devise et pays cible, adresse de notification, puis synchronisation (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:31:47, @00:32:20) `asserted`.
- **Elle pose aussi le suivi de conversion.** Un onglet dédié permet de raccorder le compte [[Google Ads]] et d'installer le pixel automatiquement, en quelques clics. Le motif avancé : un suivi posé à la main doit être tenu à jour et se désynchronise, avec à la clé des conversions non attribuées — problématique pour une stratégie qui repose sur l'accumulation de données (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:34:14, @00:34:46, @00:35:16) `asserted`. Voir [[Suivi de conversion]].
- **État après synchronisation** : les produits partent en attente d'approbation côté Merchant Center, et l'application remonte les erreurs bloquantes — l'exemple montré à l'écran est un produit sans prix configuré (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:32:20) `asserted`.
- **Statut de cette recommandation.** La source recommande Simprosys sans comparaison, sans test publié et sans critère de choix explicite ; elle cite Nabu comme alternative pour le seul suivi de conversion (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:34:14, @00:34:46) `asserted`. Cette page est donc **un pointeur, pas une évaluation** : elle enregistre ce que l'outil règle, pas qu'il soit le meilleur. Toute décision d'adoption demande une comparaison à mener séparément.
- **Sa présence sur une boutique prouve le canal** : Simprosys sert à envoyer le flux produit au Merchant Center, donc une boutique qui l'installe fait du Google Shopping. Filtre TrendTrack conseillé : Simprosys + Google & YouTube (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-07-recherche-de-niche]] @00:00:44) `asserted`.

## Ligne licite / ligne interdite

Plusieurs champs de l'application déclarent des faits sur le produit. Ce sont des déclarations, donc des engagements.

- **Licite** : cocher le prix promotionnel uniquement lorsqu'une promotion réelle est active sur la boutique ; déclarer « neuf » un produit neuf ; déclarer le GTIN réel quand il existe ; « custom product » quand aucun identifiant n'est disponible.
- **Interdit** : activer l'affichage d'un prix promotionnel adossé à un prix de référence jamais pratiqué — c'est un prix barré fictif ; déclarer un état ou une catégorie faux pour capter une requête ; laisser passer un titre SEO qui décrit autre chose que le produit expédié.
- Nuance à ne pas mal lire : la source indique que le repli « custom product » « passe » sans difficulté (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:31:20) `asserted`. Cela décrit la tolérance de la plateforme, pas une autorisation à déclarer faux quand l'identifiant réel est disponible.

## Chiffres

- 5 à 10 €/mois — ordre de grandeur du coût mensuel évoqué pour ce type d'application de flux et de tracking — janvier 2025 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:34:46). Chiffre cité de mémoire à l'oral, sans grille tarifaire à l'écran ni précision de palier : à vérifier sur la fiche de l'application avant de le budgéter.

## Sources

- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:24:09 → @00:32:20, @00:34:14, @00:34:46, @00:35:16 — installation, réglages du flux champ par champ, synchronisation et pose du suivi de conversion, démontrés à l'écran.
- Les horodatages qui ne figurent pas parmi les claims indexées de la page source proviennent de la partie démonstration du transcript ; ils sont labellisés `asserted` par défaut — propos de l'auteur commentant son écran, aucune mesure produite.

## Concepts / entités liés

- [[Flux produit]] — l'artefact que cette application construit et met à jour.
- [[Google Merchant Center]] — destination du flux poussé.
- [[Shopify]] — plateforme hôte de l'application et source des données produit.
- [[Suivi de conversion]] — second usage de l'outil, indépendant du flux.
- [[Google Ads]] — compte à raccorder pour l'installation du pixel.
