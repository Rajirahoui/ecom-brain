---
type: concept
title: Flux produit
aliases: [Flux produits, Flux de données produit, Feed produit, Product feed, Data feed, Feed Merchant Center]
topics: []
cerveaux: [INTENTION, TECHNIQUE]
knowledge_domain: ecommerce
relations:
  - {type: permet, target: "[[Google Shopping]]"}
created: 2026-08-08
updated: 2026-08-08
tags: [merchant-center, google-shopping, donnees-produit]
---

# Flux produit

## Définition synthétique

Le flux produit est le fichier de données que la boutique envoie à Google : une ligne par produit, avec son titre, sa description, son image, son prix, sa disponibilité et une série de champs normalisés. C'est la seule représentation du catalogue que Google connaisse — le robot ne lit pas la boutique, il lit le flux. Sur une boutique Shopify FR, il est produit et synchronisé par une application dédiée, et c'est lui qui détermine pour quelles requêtes les produits s'affichent. Un flux mal renseigné ne se rattrape ni par le budget ni par l'enchère.

## Points importants

- **Sur Shopping, l'annonceur ne choisit pas ses mots-clés.** Contrairement au réseau de recherche où l'on se positionne explicitement, sur Shopping c'est Google qui se nourrit des informations du site, et notamment du titre et de la description du flux — `asserted` (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:26:18).
- **Le titre doit décrire, pas nommer.** Si le nom commercial est opaque (« Plantina XV2 »), Google aura du mal à comprendre le produit vendu ; il faut basculer sur un libellé explicite (« plante verte sur pied »). Un titre déjà explicite peut être laissé par défaut — `asserted` (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:26:18).
- **Le titre et la description SEO de Shopify servent de couche de traduction.** Ils permettent d'envoyer à Google un libellé beaucoup plus précis, construit sur les termes réellement tapés, sans rien changer à la page produit visible par le client — donc sans dégrader la fiche ni le branding — `asserted` (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:27:22).
- **Cohérence titre / description / produit.** Pour convertir sur Shopping il faut des images de qualité, un prix cohérent et un titre et une description travaillés, parce que c'est de cela que Google se nourrit ; décrire un aspirateur à main sur la fiche d'un robot aspirateur rend la mise en avant plus difficile — `asserted` (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:05:44).
- **Variantes : envoyées séparément ou non.** Deux réglages possibles — première variante seulement (un produit dans le flux, les autres coloris découverts sur la page) ou toutes les variantes (chaque variante devient un produit distinct dans Merchant Center). Recommandation : toutes les variantes quand la caractéristique est elle-même la requête (quelqu'un qui tape « plante rouge » n'a aucun intérêt pour la verte) ; première variante seulement quand la déclinaison compte peu — `asserted` (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:28:55).
- **Champs structurants à renseigner** : catégorie produit Google (choisie dans l'arborescence officielle), tranche d'âge et genre quand ils s'appliquent, état du produit — toujours « neuf » sauf si ce n'est réellement pas le cas —, identifiant produit, prix incluant la TVA, prix promotionnel remonté à la place du prix par défaut quand une promotion est active, devise et pays ciblé — `asserted` (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:31:20).
- **Identifiant : GTIN d'abord, « produit personnalisé » en dernier recours.** Le GTIN est le code-barres unique du produit ; à défaut, l'option « custom product » est utilisée, alors qu'elle signifie que le produit est fait main ou personnalisé — ce qui n'est pas le cas en dropshipping. L'auteur la présente comme un contournement qui passe — `asserted` (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:31:20). **Position du projet, hors source :** déclarer « produit personnalisé » un produit qui ne l'est pas est une déclaration fausse ; on récupère le GTIN auprès du fournisseur, et « custom product » n'est utilisé que lorsqu'il est vrai.
- **Rôle de l'application de synchronisation.** Le flux n'est pas généré à la main : une application connecte Shopify à Merchant Center, applique ces réglages une fois pour toutes et republie le catalogue à chaque changement. La démonstration de la source utilise [[Simprosys]] — `asserted` (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:28:55).

## Méthodes

- Construire le titre du flux à partir des termes validés en amont (voir [[Volume de recherche]]) : identifier le libellé le plus recherché qui décrit réellement le produit, puis construire le titre autour de lui — `asserted` (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:27:22).
- Utiliser systématiquement les champs SEO de Shopify plutôt que le titre visible, pour ne pas sacrifier la lisibilité client à la lisibilité machine.
- Régler les variantes en fonction de la requête, pas du confort d'administration : la question est « le client tape-t-il la couleur ? », pas « combien de lignes cela fait-il ? ».
- Ligne licite / ligne interdite (contrainte projet, hors source) — le flux est le point où une boutique peut mentir à grande échelle, sur chaque ligne du catalogue à la fois :
  - **Licite** : titre qui décrit le produit réellement expédié, prix du flux = prix payé au paiement, prix promotionnel correspondant à une promotion réelle et datée, état « neuf » quand le produit est neuf, délai déclaré identique à celui affiché sur le site et tenable en 30 jours ou moins (voir [[Délai de livraison annoncé]]).
  - **Interdit** : titre bourré de termes recherchés qui ne correspondent pas au produit, prix d'appel non tenu, prix barré fictif remonté comme prix de référence, état ou origine faussés, GTIN d'un autre produit, délai déclaré plus court que le délai réel.
- Contrôler le flux après chaque synchronisation : les erreurs bloquantes (prix manquant, champ absent) empêchent l'approbation et donc la diffusion.

## Chiffres

- ≈ 70 — caractères disponibles pour le titre SEO utilisé comme titre du flux — vidéo de janvier 2025, interface Shopify FR — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:27:22).

## Sources

- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:05:44, @00:26:18, @00:27:22, @00:28:55, @00:31:20 — explique que Google lit le flux à la place des mots-clés, détaille l'usage du titre SEO Shopify, le réglage des variantes et les champs structurants de la synchronisation.

## Concepts liés

- [[Google Shopping]] — le flux est ce qui rend la diffusion Shopping possible ; relation `permet` déclarée en frontmatter depuis cette page.
- [[Google Merchant Center]] — destination du flux et autorité d'approbation (cité dans cette page, aucune relation déclarée).
- [[Shopify]] — source des données et des champs SEO utilisés (cité dans cette page, aucune relation déclarée).
- [[Simprosys]] — application de synchronisation utilisée dans la démonstration (citée dans cette page, aucune relation déclarée).
- [[Volume de recherche]] — fournit les termes à partir desquels le titre du flux est construit (cité dans cette page, aucune relation déclarée).
- [[Délai de livraison annoncé]] — champ du flux qui doit correspondre à l'affichage du site (cité dans cette page, aucune relation déclarée).
