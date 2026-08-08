---
type: entity
title: Google Ads
aliases: [AdWords, Google AdWords, GAds, régie Google]
entity_kind: plateforme
topics: [[[Acquisition payante]]]
cerveaux: [INTENTION, META]
knowledge_domain: ecommerce
relations: []
created: 2026-08-08
updated: 2026-08-08
tags: [google-ads, regie-publicitaire, acquisition-payante, sea]
---

# Google Ads

## Ce que c'est

Google Ads est la régie publicitaire de Google : l'interface unique où l'on crée, finance et pilote les campagnes diffusées sur les surfaces du groupe. Pour une boutique Shopify FR, c'est le point d'entrée du média payant sur intention — on n'achète pas de l'attention interrompue, on achète des clics adossés à une requête déjà formulée par l'internaute. Le catalogue produit ne vit pas ici : il vit dans [[Google Merchant Center]], que la régie consomme pour diffuser sur [[Google Shopping]].

## Points importants

- **Quatre surfaces publicitaires**, chacune avec un usage distinct (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:02:26) `asserted` :
  - *réseau de recherche* — annonces textuelles positionnées sur des mots-clés, affichées sous les annonces produit ;
  - *Shopping* — annonces images avec titre et prix, voir [[Google Shopping]] ;
  - *Display* — diffusion sur les sites partenaires, présentée comme surtout utile au reciblage ;
  - *YouTube* — publicité vidéo, présentée comme surtout utile à la notoriété.
- **Modèle d'enchère au clic.** L'annonceur paie à chaque clic reçu ([[CPC]]) ; le prix du clic est fixé par une enchère face aux autres annonceurs positionnés sur le même produit, et monte quand beaucoup d'annonceurs se disputent peu de demande (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:02:03) `asserted`. Le mode d'enchère choisi au lancement relève de la [[Stratégie d'enchère]].
- **Logique d'acquisition inversée par rapport au social payant** : le prospect vient chercher le produit au lieu d'être interrompu, ce dont la source déduit des taux de conversion supérieurs sans donner de mesure (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:01:02) `asserted`. Développé dans [[Demande existante vs interruption]].
- **Ergonomie utile au démarrage** (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:10:10, @00:15:31, @00:16:04, @00:17:02) `asserted` :
  - *Vue d'ensemble* — clics, impressions, CPC moyen, coût, sur la période choisie ;
  - *Campagnes* — là où l'on crée et pilote ; *Insights et rapports* — enchères et part de marché face aux concurrents ;
  - *Termes de recherche* — sur quels mots-clés Google s'est réellement positionné, en Shopping comme en Search ;
  - *Bibliothèque partagée* — listes d'exclusion de mots-clés et de marques (exemple donné : exclure « voiture » pour ne pas être servi sur « aspirateur voiture »), gestion des audiences pour le reciblage ;
  - *Facturation* — activité, documents, modes de paiement, promotions ;
  - *Admin — accès et sécurité* — c'est là que se lie le compte [[Google Merchant Center]] ou le compte YouTube.
- **Liaison de comptes selon la surface** : Search et Display se pilotent depuis Google Ads seul ; Shopping exige un compte [[Google Merchant Center]] lié ; YouTube exige un compte YouTube lié (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:17:02, @00:17:29) `asserted`.
- **Fiabiliser le compte dès la création — point opérationnel prioritaire.** Faire la validation de l'annonceur (Google vérifie que l'entreprise est réelle), renseigner des informations d'entreprise exactes, enregistrer plusieurs moyens de paiement, et préférer une carte bancaire physique à une carte virtuelle. Le motif est explicite : un compte bloqué se débloque, mais l'opération est longue et coûte du temps (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:10:10, @00:16:35, @00:17:02) `asserted`. Autrement dit, l'heure passée à la création évite un blocage difficile à lever plus tard.
- **Méfiance envers les recommandations automatiques.** L'onglet recommandations de Google est présenté comme à ne pas suivre par défaut : éventuellement exploitable une fois que le compte dispose de données, jamais comme guide au lancement (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:10:44) `asserted`.
- **Le suivi des ventes n'est pas acquis à l'ouverture** : il faut créer une action de conversion avant de lancer, sous peine de piloter à l'aveugle. Voir [[Suivi de conversion]].

## Ligne licite / ligne interdite

Le format d'annonce n'oblige à rien, mais il invite à des raccourcis interdits par le gate HALAL. La source montre à l'écran des annonces concurrentes du type « 200 € de réduction aujourd'hui » (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:03:51) `asserted` — c'est un exemple observé, pas une recommandation.

- **Licite** : annoncer une réduction réellement appliquée au panier, une garantie réellement honorée, un stock réellement limité. Se différencier par l'offre et le branding, pas par la surenchère de promesse.
- **Interdit** : compte à rebours ou mention « aujourd'hui seulement » recyclée en permanence, prix barré fictif, réduction affichée qui n'existe pas au paiement, chiffres de résultats ou avis inventés dans le texte de l'annonce.
- **Créas Display et YouTube** : aucun visage d'homme visible, aucune femme à l'image. Cette contrainte se traite au moment de produire la créa, pas au moment de la diffuser.

## Chiffres

- 400 € offerts pour 400 € dépensés — crédit publicitaire à l'ouverture d'un compte, marché France, chiffre cité en janvier 2025 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:07:33). Le montant et le seuil de dépense varient selon le pays et selon la période : à revérifier dans l'offre en cours avant de compter dessus, jamais à budgéter comme acquis. Une offre bien plus élevée apparaît par ailleurs à l'écran pendant la démonstration, ce qui confirme la variabilité (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:08:03) `asserted`.

> [!warning] Conflit d'intérêt de la source
> L'auteur de la vidéo vend un accompagnement e-commerce. Ses seuils chiffrés sont des recommandations commerciales, jamais des mesures publiées, et doivent être recalibrés sur ses propres données. Le crédit d'ouverture ci-dessus est une offre Google et non un seuil de l'auteur, mais il reste daté et localisé.

## Sources

- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:01:02, @00:02:03, @00:02:26, @00:03:51, @00:07:33, @00:08:03, @00:10:10, @00:10:44, @00:15:31, @00:16:04, @00:16:35, @00:17:02, @00:17:29 — présentation de la régie, des quatre surfaces, du modèle d'enchère, de l'interface, de la fiabilisation du compte et de la liaison Merchant Center.
- Les horodatages qui ne figurent pas parmi les claims indexées de la page source proviennent de la partie démonstration du transcript ; ils sont labellisés `asserted` par défaut — propos de l'auteur commentant son écran, aucune mesure produite.

## Concepts / entités liés

- [[Google Merchant Center]] — entrepôt produit à lier au compte ; sans lui, aucune diffusion Shopping.
- [[Google Shopping]] — surface de diffusion principale visée par cette page.
- [[CPC]] — unité d'achat de la régie.
- [[Stratégie d'enchère]] — le réglage qui décide comment le CPC est fixé.
- [[Suivi de conversion]] — à poser dans le compte avant tout lancement.
- [[Demande existante vs interruption]] — le principe d'acquisition qui distingue cette régie du social payant.
