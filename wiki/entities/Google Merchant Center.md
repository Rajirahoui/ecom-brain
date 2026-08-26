---
type: entity
title: Google Merchant Center
aliases: [Merchant Center, GMC, Google Merchant Center Next, centre marchand Google]
entity_kind: plateforme
topics: [[[Acquisition payante]], [[Conformité marchande]]]
cerveaux: [INTENTION, TECHNIQUE]
knowledge_domain: ecommerce
relations: []
created: 2026-08-08
updated: 2026-08-26
tags: [merchant-center, flux-produit, conformite-plateforme, approbation-produit]
---

# Google Merchant Center

## Ce que c'est

Le Merchant Center est l'entrepôt produit de Google, distinct de la régie [[Google Ads]]. Les produits d'une boutique y sont déposés, vérifiés et approuvés ; c'est seulement une fois approuvés qu'ils peuvent être diffusés en annonces sur [[Google Shopping]]. C'est aussi l'endroit où l'on déclare l'identité de l'entreprise, la propriété du site, les zones et délais de livraison et la politique de retour — déclarations qui doivent correspondre au contenu réel de la boutique. Pour une boutique Shopify FR, c'est le point de passage obligé entre le catalogue et la publicité produit.

## Points importants

- **Un étage avant la publicité, pas une option.** Le Merchant Center est décrit comme « un entrepôt » où l'on envoie les produits ; une fois approuvés, et seulement alors, ils deviennent diffusables sur Google Ads (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:17:29) `asserted`. La conséquence de planning est directe : l'approbation est un jalon à anticiper, pas une formalité de dernière minute.
- **Cinq étapes de configuration** avant de pouvoir diffuser (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:18:32) `asserted` : informations d'entreprise, revendication de la boutique en ligne, zones et délais de livraison, conditions de retour, envoi des produits.
- **Revendication du site.** Le parcours passe par « utiliser votre plateforme e-commerce », option [[Shopify]] : le Merchant Center fournit une balise HTML à coller dans le thème, juste avant la fermeture de `</head>` du fichier de mise en page, puis on valide côté Merchant Center. L'objet est simplement de prouver que la boutique appartient bien au compte (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:19:04, @00:19:37, @00:20:13, @00:20:50) `asserted`.
- **Zones et délais de livraison : le point de rigueur maximale.** On déclare les pays servis, une date limite de commande avec fuseau horaire, un temps de traitement et un délai d'acheminement, dont le Merchant Center calcule le total (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:20:50, @00:21:21, @00:21:54) `asserted`. Les frais de port déclarés doivent eux aussi refléter ce qui est appliqué sur le site (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:23:07) `asserted`.
- **La forme du délai est imposée, pas seulement sa valeur.** Le site doit afficher le délai décomposé exactement comme il est déclaré — « traitement 2-4 j » + « acheminement 7-10 j » = « 9-14 j ouvrés » — et non un total seul ni une approximation du type « environ 15 jours en moyenne ». Un écart expose au blocage du compte, un contrôle pouvant être automatisé comme humain (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:22:31) `asserted`. **C'est le Merchant Center qui impose la forme du [[Délai de livraison annoncé]]** : le champ n'accepte pas une fourchette vague, donc la page livraison de la boutique doit être rédigée pour lui correspondre au mot près. La source signale par ailleurs un durcissement récent sur ce point (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:21:54) `asserted`.
- **Conditions de retour.** On déclare l'URL de la politique de retour, le pays, l'acceptation ou non des retours (produits défectueux et non défectueux) et des échanges ; la consigne est de déclarer ce qui est réellement pratiqué, et de reproduire à l'identique ces conditions dans la politique publiée sur le site (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:23:07, @00:24:09) `asserted`. Le plancher légal français des 14 jours s'applique par-dessus, voir [[Rétractation 14 jours]] (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:23:39) `cited`.
- **Envoi des produits.** Plutôt que d'ajouter les produits à la main dans l'interface, la source recommande d'alimenter le Merchant Center par un [[Flux produit]] poussé depuis Shopify via une application tierce — voir [[Simprosys]] (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:24:09) `asserted`.
- **Association à la régie après approbation.** La liaison Merchant Center → [[Google Ads]] se fait depuis les paramètres du Merchant Center (services Google, ajouter un service, Google Ads) ; la source recommande d'attendre que les produits soient approuvés avant d'associer, pour ne pas propager un problème de compte marchand vers le compte publicitaire (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:32:50, @00:33:17) `asserted`.
- **Rubrique « avis »** : remonte les avis produits collectés dans l'annonce Shopping — levier décrit comme « game changer » et sous-exploité (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-12-ab-test-shopping]] @00:04:58) `asserted`.
- **Un produit bloqué au Merchant Center est la cause n°2 d'une campagne qui ne diffuse pas** (source: [[wiki/sources/2026-08-26-la-meute-app-google-ads-16-apres-le-lancement]] @00:01:27) `asserted`.

## Ligne licite / ligne interdite

Les champs déclaratifs du Merchant Center portent tous sur des promesses faites au client : ils sont exactement l'endroit où un mensonge commercial devient structurel.

- **Licite** : déclarer le délai réellement tenu, décomposé, et le reproduire tel quel sur la page livraison et les fiches produit ; déclarer la politique de retour réellement appliquée, au minimum 14 jours pour une vente en France ; déclarer les frais de port réellement facturés ; déclarer l'état réel du produit.
- **Interdit** : annoncer un délai plus court que celui que l'on tient pour paraître compétitif, afficher un total flou qui masque un acheminement long, promettre un retour que l'on refusera ensuite. Le délai annoncé doit rester inférieur ou égal à 30 jours **et** être tenable — la contrainte religieuse et la contrainte de plateforme convergent ici, ce qui rend la conformité doublement motivée.
- Conséquence pratique : la page livraison de la boutique se rédige **après** avoir figé la déclaration Merchant Center, jamais l'inverse.

## Chiffres

- Environ 3 heures — délai d'approbation moyen des produits observé par l'auteur — janvier 2025 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:32:20).
- Jusqu'à 48-72 heures — délai d'approbation au premier envoi — janvier 2025 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:32:20). À traiter comme un ordre de grandeur d'expérience personnelle, pas comme un engagement de service : la valeur à retenir pour un rétroplanning est la borne haute.
- 2 à 4 jours de traitement + 7 à 10 jours d'acheminement = 9 à 14 jours ouvrés — valeurs de la démonstration à l'écran, exemple de saisie et non recommandation — janvier 2025 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:21:54, @00:22:31).
- 14 jours minimum de retour pour une vente en France — plancher légal du droit de la consommation UE, état cité dans une vidéo du 2025-01-16 — `cited` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:23:39). Voir [[Rétractation 14 jours]].

> [!warning] Conflit d'intérêt de la source
> L'auteur vend un accompagnement e-commerce et propose en cours de vidéo une « checklist » en échange d'un commentaire. Ses seuils chiffrés, y compris les délais d'approbation ci-dessus, sont des observations personnelles à visée commerciale, jamais des mesures publiées par Google.

## Sources

- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:17:29 → @00:24:09, @00:32:20, @00:32:50, @00:33:17 — création du compte, revendication du site, livraison, retours, envoi du flux, délai d'approbation et association à la régie, démontrés à l'écran.
- Les horodatages qui ne figurent pas parmi les claims indexées de la page source proviennent de la partie démonstration du transcript ; ils sont labellisés `asserted` par défaut — propos de l'auteur commentant son écran, aucune mesure produite.

## Concepts / entités liés

- [[Google Shopping]] — la surface que le Merchant Center alimente ; sans produits approuvés ici, rien n'y est diffusable.
- [[Google Ads]] — la régie à associer une fois les produits approuvés.
- [[Flux produit]] — le format d'alimentation attendu par cet entrepôt.
- [[Shopify]] — la source des données produit et le site à revendiquer par balise.
- [[Simprosys]] — l'application qui pousse et met à jour le flux vers cet entrepôt.
- [[Délai de livraison annoncé]] — dont le Merchant Center impose la forme exacte et décomposée.
- [[Rétractation 14 jours]] — plancher légal à respecter dans la politique de retour déclarée.
