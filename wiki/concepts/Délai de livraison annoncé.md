---
type: concept
title: Délai de livraison annoncé
aliases: [Délai de livraison affiché, Délai d'expédition annoncé, Délai de traitement et d'acheminement, Delivery time, Shipping time, Handling time, Transit time]
topics: [[[Conformité marchande]]]
cerveaux: [MERE, TECHNIQUE, NICHE]
knowledge_domain: ecommerce
relations: []
  - {type: complète, target: "[[Bai Salam]]"}
created: 2026-08-08
updated: 2026-11-08
tags: [livraison, merchant-center, conformite, halal]
---

# Délai de livraison annoncé

## Définition synthétique

Durée que la boutique affiche publiquement entre la validation de la commande et la remise du colis au client, exprimée en deux segments distincts — le temps de traitement (préparation, remise au transporteur) et le délai d'acheminement (transport) — dont la somme forme le délai total. Sur une boutique Shopify FR, ce n'est pas un argument commercial ajustable mais une donnée déclarative : la même valeur est lue par le client, par le droit de la consommation et par le Google Merchant Center. Toute divergence entre ces trois lectures se paie, la plus brutale étant le blocage du compte publicitaire.

## Points importants

- **Trois exigences indépendantes portent sur le même chiffre.** (1) La plateforme : le Merchant Center veut le délai déclaré et le délai affiché identiques et décomposés. (2) Le projet : le gate HALAL veut un délai vrai, tenable et plafonné. (3) Le droit conso FR/EU : l'information sur les délais fait partie de l'information précontractuelle due à l'acheteur. Les trois pointent vers la même écriture, ce qui rend l'arbitrage inutile.
- **Décomposition obligatoire, pas seulement exactitude.** Annoncer « nos temps d'expédition moyens sont d'environ 15 jours ouvrés », ou publier le total seul sans détailler traitement et acheminement, expose au blocage du compte : le contrôle (robot puis humain) compare la formulation du site à la déclaration. Il faut mettre exactement la même chose, dans la politique de livraison **et** sur les pages produit — `asserted` (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:22:31).
- **Le Merchant Center est décrit comme strict sur ce point précis**, avec saisie manuelle des délais lors de la configuration (pays, date limite de commande, fuseau horaire, temps de traitement, délai d'acheminement) — `asserted` (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:21:21) — et durci récemment selon l'auteur — `asserted` (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:21:54).
- **La règle d'identité déborde le délai.** Elle vaut aussi pour les frais de port : ce qui est déclaré (devise, livraison gratuite le cas échéant) doit être ce qui figure sur le site — `asserted` (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:23:07).
- **Convergence rare, à noter comme telle.** L'exigence commerciale (garder son compte Google) et l'exigence morale (ne pas mentir au client sur ce qu'il va recevoir et quand) demandent ici la même chose, au mot près. Le cas habituel est l'inverse : la contrainte de conversion pousse à raccourcir l'annonce. Cette page est donc le point du système où la conformité ne coûte rien — elle rapporte.
- **Conséquence amont : le délai annonçable se décide au sourcing, pas à la rédaction de la fiche produit.** On ne peut afficher que le délai réel constaté chez le fournisseur ; si ce délai n'est pas mesuré ou n'est pas tenable, le produit n'est pas publiable, quel que soit le reste. C'est une contrainte de sélection produit (cerveau NICHE), pas une contrainte de copy.
- **Rappel de conflit d'intérêt** : les valeurs ci-dessous sont un exemple de saisie filmé à l'écran par un auteur qui vend un accompagnement e-commerce. Ce sont des ordres de grandeur d'illustration, jamais une exigence chiffrée publiée par Google ni une mesure. Les seuls chiffres légitimes sur un store sont ceux mesurés sur son propre fournisseur.
- ⚠️ **Nouvel An chinois** : chaque partenaire — usine, agent, transitaire — a **son propre calendrier de congés**, à relever un par un et en amont. Sur cette période, un délai standard devient intenable : soit le délai affiché change **avant**, soit on cesse de vendre les références concernées (source: [[wiki/sources/2026-08-26-la-meute-app-sourcing-13-17-nouvel-an-chinois]] @00:01:30) `asserted`.
- ⭐ **Le délai ne suffit pas : il faut dire aussi que le stock n'est pas là.** Une mention de transparence de type Salam existe, prête à adapter — « les produits proposés ne sont pas nécessairement disponibles en stock dans l'immédiat, mais nous nous engageons à les fournir et à les livrer dans les délais prévus ». Elle ne porte ni le pays d'expédition ni le délai décomposé : à combiner, pas à recopier. Cf. [[Bai Salam]]. (source: [[wiki/sources/2026-08-27-la-meute-app-fiqh-ethique-et-transparence-salam]] @00:10:48) — `asserted`
- Côté conversion : une fourchette courte et réelle (« 5 à 6 jours » plutôt que « 2 à 6 jours ») affichée près du bouton ; « expédié sous 24 h » seulement si c'est vrai. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § yassine § grille psycho)


## Méthodes

1. **Mesurer avant d'annoncer.** Relever le délai réel du fournisseur (traitement + acheminement) sur des commandes réelles, avant de valider le produit. Sans mesure, pas d'annonce.
2. **Décomposer, puis sommer.** Écrire les deux segments séparément et n'afficher le total qu'accompagné de son détail.
3. **Recopier à l'identique aux trois endroits** : page « Politique de livraison », bloc livraison des pages produit, déclaration Merchant Center. Même formulation, mêmes jours d'ouverture, mêmes bornes.
4. **Re-vérifier à chaque changement** de fournisseur, de transporteur ou de période haute (fêtes, nouvel an chinois) : une déclaration devenue fausse est une déclaration fausse.
5. **Vérifier la tenabilité, pas seulement l'exactitude.** Un délai exact mais systématiquement dépassé viole autant le gate que le délai inventé.

## Chiffres

- 2 à 4 — jours ouvrés (lundi-samedi), temps de traitement — exemple de saisie, vidéo du 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:22:31)
- 7 à 10 — jours (lundi-vendredi), délai d'acheminement — exemple de saisie, vidéo du 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:22:31)
- 9 à 14 — jours ouvrés, délai total affiché résultant des deux précédents — exemple de saisie, vidéo du 2025-01-16 — `asserted` — (source: [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:22:31)
- 30 — jours, plafond du délai annonçable — règle du projet en vigueur au 2026-08-08 (gate HALAL) — **pas une claim de la source**, aucune valeur de ce type n'est donnée dans la vidéo

## Ligne licite / ligne interdite (gate HALAL)

- **Licite** : afficher le délai réel constaté, décomposé, avec ses jours d'ouverture ; indiquer une heure limite de commande si elle correspond à une vraie coupure logistique ; dire que le produit est expédié sur commande quand c'est le cas ; annoncer une fourchette large plutôt qu'une valeur flatteuse.
- **Interdite** : raccourcir le délai affiché pour convertir ; publier « expédié sous 24 h » quand le fournisseur met une semaine ; masquer la nature sur-commande ou dropshipping ; afficher un compte à rebours d'expédition qui ne correspond à aucune coupure réelle ; annoncer un délai supérieur à 30 jours ou un délai qu'on sait ne pas pouvoir tenir.

### Ce que l'implantation logistique permet d'annoncer (2026-08-27)

Le délai annonçable n'est pas une donnée du produit mais du **montage logistique** (cf. [[3PL]]) :

| Montage | Délai client | Traitement |
|---|---|---|
| 3PL en Chine | **3 à 5 j** au mieux, **plafond 10 j** conseillé, traitement compris | 24 h, du lundi au samedi |
| 3PL en France | 1 à 3 j, parfois le lendemain en express | selon prestataire |

Les deux passent très largement sous le plafond de 30 jours du gate. **La règle ne bouge pas pour autant** : `00_CERVEAU_MERE/01_Constantes_Operateur` § 3 impose un délai **constaté sur commande test**, jamais un délai annoncé par un prestataire — un 3PL neuf se mesure avant d'être affiché.

**La période qui met tout cela en défaut est connue d'avance** : le [[Nouvel An chinois]], avec un calendrier propre à chaque partenaire.

## Contradictions / points de vue

Aucune contradiction dans les sources disponibles. Une convergence, en revanche, qui mérite d'être enregistrée :

- **[[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:22:31** (`asserted`) : contrainte de plateforme — le délai doit être exact et décomposé sous peine de blocage du compte Merchant Center.
- **Règle du projet, gate HALAL** (non issue de la source) : contrainte morale — le délai doit être vrai, tenable, ≤ 30 jours, la nature sur-commande transparente.
- **Droit de la consommation FR/EU** (non chiffré par la source) : contrainte légale — l'information sur les délais de livraison est due avant la commande.

Trois autorités sans rapport entre elles imposent la même écriture. Là où le reste du système arbitre entre conversion et conformité, ici l'arbitrage n'existe pas.
- **Où s'affiche la mention de stock : non tranché par la source.** Elle dit « informer le client » sans choisir entre page produit, page livraison, checkout ou CGV. Le gate impose déjà page livraison + page produit pour le délai ; l'alignement se décide au build. (source: [[wiki/sources/2026-08-27-la-meute-app-fiqh-ethique-et-transparence-salam]] @00:08:01)

## Sources

- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:21:21 — configuration des délais dans le Merchant Center (saisie manuelle, pays, date limite de commande, traitement, acheminement).
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:21:54 — saisie à l'écran des deux segments et de leur total, et rappel que la plateforme est devenue plus stricte sur ce point.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:22:31 — claim indexée de la page source : identité et décomposition exigées entre site et déclaration, sous peine de blocage.
- [[wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites]] @00:23:07 — extension de la même règle d'identité aux frais de port et à la mention de livraison gratuite.

> Les horodatages @00:21:21, @00:21:54 et @00:23:07 ne sont pas indexés comme claims autonomes dans la page source : ils encadrent la claim @00:22:31 et en portent donc le label, `asserted`. Aucun label n'a été relevé.
- [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-17-21-logistique-et-transport]] @00:01:14 — les délais par implantation, et le plafond de 10 jours.
- [[wiki/sources/2026-08-27-la-meute-app-fiqh-ethique-et-transparence-salam]] @00:10:48 — la formulation de transparence Salam et son appui institutionnel.
- [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § yassine § grille psycho : la fourchette courte et réelle comme ancrage de livraison.


## Concepts liés

- [[Google Merchant Center]] — la plateforme qui exige l'identité et la décomposition ; c'est à son étape de configuration que le délai se déclare.
- [[Rétractation 14 jours]] — l'autre exigence de conformité déclarée au même endroit du Merchant Center, avec la même règle d'identité site ↔ déclaration.
- [[Shopify]] — support des pages où le délai est publié (politique de livraison, bloc livraison des pages produit).
- [[Bai Salam]] — `complète` : la mention dit que le stock n'est pas là, le délai décomposé dit quand il arrive.
