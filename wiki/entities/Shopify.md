---
type: entity
title: Shopify
aliases: [boutique Shopify, Shopify Admin, admin Shopify, Shopify Inc., back-office Shopify]
entity_kind: plateforme
topics: []
cerveaux: [TECHNIQUE]
knowledge_domain: ecommerce
relations: []
created: 2026-08-08
updated: 2026-08-08
tags: [shopify, flux-produit, integration-google, theme-liquid]
---

# Shopify

## Ce que c'est

Shopify est le socle boutique du projet : c'est là que vivent les fiches produit, les politiques de la boutique et le thème. Cette page ne décrit pas la plateforme en général — elle décrit son **articulation avec Google** : ce que Shopify doit fournir pour que [[Google Merchant Center]] approuve le catalogue et que [[Google Shopping]] le diffuse. Trois surfaces de contact seulement : les champs SEO des fiches produit, le thème (revendication du site), et les applications installées (synchronisation du flux et suivi de conversion).

## Points importants

- **Les champs SEO d'une fiche alimentent le flux sans toucher la page visible.** Chaque produit Shopify dispose, en bas de fiche, d'une section « référencement des moteurs de recherche » où l'on modifie le méta-titre et la méta-description. Ces deux champs peuvent être envoyés à Google à la place du titre et de la description affichés, ce qui permet d'être explicite pour l'algorithme sans dégrader la page vue par le client (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:26:44, @00:27:22) `asserted`.
  - Cas d'usage donné : un nom commercial opaque — « Plantina XV2 » — reste sur la page produit pour le branding, tandis que le titre SEO dit « plante verte sur pied », terme réellement tapé par les clients (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:26:18) `asserted`.
  - À l'inverse, si le titre affiché est déjà explicite, le titre par défaut suffit et il n'y a rien à faire (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:25:45) `asserted`.
  - Le choix entre titre par défaut et titre SEO se règle dans l'application de synchronisation, pas dans Shopify — voir [[Simprosys]] et [[Flux produit]].
- **La revendication du site passe par une balise dans le thème.** Le Merchant Center génère une balise HTML à coller dans *Boutique en ligne → Thèmes → thème actuel → Modifier le code → dossier Mise en page → theme.liquid*, juste avant la fermeture de `</head>`, puis on enregistre et on valide côté Merchant Center (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:19:04, @00:19:37, @00:20:13) `asserted`. L'opération ne fait que prouver à Google que la boutique appartient bien au compte marchand (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:20:50) `asserted`.
- **Les applications de synchronisation et de suivi s'installent côté Shopify.** Plutôt que d'ajouter les produits à la main dans le Merchant Center, la source installe une application Shopify qui pousse le catalogue et pose le pixel : [[Simprosys]] pour le flux et le tracking, Nabu cité comme alternative pour le seul tracking (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:24:09, @00:34:14, @00:34:46) `asserted`. Voir [[Suivi de conversion]].
- **Les pages de politiques de la boutique sont contraintes par Google.** Les délais de livraison et les conditions de retour publiés sur Shopify — page livraison, politiques, et jusqu'aux pages produit — doivent reproduire mot pour mot ce qui est déclaré au Merchant Center, sous peine de blocage du compte (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:22:31, @00:24:09) `asserted`. Voir [[Délai de livraison annoncé]] et [[Rétractation 14 jours]]. En pratique : figer la déclaration Merchant Center d'abord, rédiger les pages Shopify ensuite.
- **Le stock et les variantes de Shopify se propagent.** La politique d'inventaire et le découpage en variantes de la fiche déterminent ce qui part au catalogue Google et comment ; le réglage se fait dans l'application de synchronisation (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:28:24, @00:29:19) `asserted`.

## Ligne licite / ligne interdite

Le découplage entre champ SEO et page visible est un levier honnête tant qu'il sert la compréhension, et un mensonge dès qu'il sert la captation.

- **Licite** : écrire dans le titre SEO les mots que le client tape réellement pour désigner **ce produit-là** — « plante verte sur pied » pour une plante verte sur pied. Le champ traduit, il ne travestit pas.
- **Interdit** : bourrer le titre SEO de termes d'un produit que l'on ne vend pas, d'une marque que l'on n'est pas, ou d'une qualité que le produit n'a pas, pour capter une requête plus rentable. Interdit également de publier sur les pages Shopify un délai plus court que celui réellement tenu, ou une politique de retour que l'on n'appliquera pas.
- Test simple : si le client qui a tapé la requête reçoit exactement ce qu'il croyait acheter, le titre SEO est licite.

## Chiffres

- Environ 70 caractères — longueur du méta-titre évoquée pendant la démonstration comme espace disponible pour un titre produit précis — janvier 2025 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:27:22). Ordre de grandeur commenté à l'écran, pas une limite documentée par la plateforme.

## Sources

- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:19:04, @00:19:37, @00:20:13, @00:20:50, @00:22:31, @00:24:09, @00:25:45, @00:26:18, @00:26:44, @00:27:22, @00:28:24, @00:34:46 — revendication du site par balise de thème, champs SEO d'une fiche produit, installation des applications de flux et de tracking.
- Les horodatages qui ne figurent pas parmi les claims indexées de la page source proviennent de la partie démonstration du transcript ; ils sont labellisés `asserted` par défaut — propos de l'auteur commentant son écran, aucune mesure produite.

## Concepts / entités liés

- [[Google Merchant Center]] — consomme les données Shopify et impose la forme des pages de politiques ; site revendiqué par balise de thème.
- [[Flux produit]] — construit à partir des champs de la fiche Shopify.
- [[Simprosys]] — application installée depuis Shopify qui pousse ce flux.
- [[Suivi de conversion]] — pixel posé depuis une application Shopify plutôt qu'à la main.
- [[Google Shopping]] — destination finale des données produit.
- [[Délai de livraison annoncé]] — publié sur les pages Shopify, contraint par le Merchant Center.
- [[Rétractation 14 jours]] — à refléter dans la politique de retour de la boutique.
