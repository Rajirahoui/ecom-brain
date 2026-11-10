---
type: audit
title: Audit Merchant Center — estrora.com, 2026-09-16
updated: 2026-09-16
tags: [ecom, merchant-center, google, conformite]
---

# Audit Merchant Center — estrora.com

Relevé le 2026-09-16 sur les 18 fiches, les 9 pages légales, la page d'accueil et les collections, plus les réglages de boutique lus par l'API Admin. Méthode : crawl des 35 URL publiques, extraction de toute phrase portant une promesse, confrontation aux politiques réelles, aux réglages de livraison et aux données produit.

## Ce qui est sain, et qui l'est vraiment

Vérifié phrase par phrase sur 224 formulations à promesse :

- **aucune fausse urgence** : pas un compteur, pas un « plus que X en stock », pas une date limite inventée ;
- **aucun avis inventé** : pas d'`aggregateRating` dans le balisage, pas d'étoiles, pas de « 4,8/5 basé sur N avis » ;
- **dropshipping annoncé en clair** : « fabriqués par des ateliers partenaires hors Union européenne et expédiés sur commande » ;
- **délais décomposés** : préparation 1-2 j, acheminement 1-7 j, total 2-9 j ouvrés ;
- **cotes sourcées** : chaque fiche distingue ce qui est mesuré de ce qui est déclaratif du fabricant, et écrit les deux ;
- **livraison offerte FR/BE** conforme au profil de livraison réel (zone FR+BE, tarif 0 €, sans seuil) ;
- **retours 14 j, frais à notre charge** conformes à la politique publiée ;
- **garantie** annoncée comme légale de conformité, sans garantie commerciale inventée ;
- **prix TTC** (`taxesIncluded: true`), devise EUR, marché FR/BE.

C'est un socle rare. Les problèmes ci-dessous sont des écarts ponctuels, pas une fiche malhonnête.

## Bloquants — risque de suspension pour Misrepresentation

### 1. La boutique est publique, sans filet

`GET https://estrora.com/products/...` sans cookie de prévisualisation répond **200** avec la vraie fiche. Aucun `noindex`, `sitemap.xml` servi. Tout ce qui suit est donc déjà visible de Google, et chaque correction compte à partir de maintenant.

### 2. Titres qui annoncent un choix qui n'existe pas

| Produit | Ce qui est annoncé | Ce qui est vendu |
|---|---|---|
| `atelier-27-abat-jour-metal` | titre SEO : « Abat-jour en métal Ø 27 cm, **neuf coloris** » | 6 coloris |
| `palet-suspension-disque-led` | titre : « Suspension disque LED, **Ø 30 ou 40 cm** » | 1 variante, aucun choix de diamètre |
| `anneau-plafonnier-led-trois-diametres` | titre : « **trois diamètres** », SEO : « **Ø 40 à 60 cm** » | 1 variante, aucun choix |
| `epingle-55-...` | description : version droite / version gauche | option supprimée le 2026-09-16 |

Google compare le titre du flux, le titre de la page et ce que l'acheteur peut réellement acheter. Un client qui clique « Ø 40 cm » et ne trouve aucun sélecteur, c'est exactement le motif *Misrepresentation*. Le `handle` d'Anneau porte la mention en plus : `anneau-plafonnier-led-trois-diametres`.

### 3. Images montrant des coloris retirés du catalogue

Atelier 27 vend 6 coloris depuis le 2026-09-16. Montrent encore du gris, du kaki, du noir ou du bordeaux :

- l'**image principale** (`01-cover-fond-blanc`, trois abat-jour dont un gris) ;
- `02-bauhaus-parisien-jaune-gris-bleu` ;
- `02-repas-maison-lyon-jaune-gris-kaki-x3` ;
- `03-escalier-georgien-blanc-gris-noir-x3` ;
- `01-salle-manger-new-forest-gris-bordeaux-kaki-x3` — le bordeaux n'a **jamais** été au catalogue.

### 4. Six moyens de paiement affichés — à vérifier d'urgence

Le bandeau sous le bouton d'achat affiche Visa, Mastercard, PayPal, Apple Pay, Shop Pay, Google Pay. La liste est **écrite en dur** dans le réglage `paie_types` de la section fiche ; un commentaire du thème, daté du 2026-09-09, note que `shop.enabled_payment_types` ne renvoyait alors **que PayPal**.

Annoncer des moyens de paiement que le paiement n'accepte pas est une misrepresentation caractérisée. À trancher dans Paramètres → Paiements : soit les moyens sont réellement actifs, soit la liste doit tomber à ce qui est encaissable.

## Refus d'articles au niveau du flux

### 5. Aucun code-barres — 44 variantes sur 44

Aucune variante ne porte de `barcode`. Sans GTIN, Google refuse les articles sauf si le flux déclare explicitement qu'il n'y en a pas. Dans le canal Google de Shopify : renseigner **Marque = Estrora**, **MPN = le SKU** (`EST-ATE-01`…) et **`identifier_exists` = non**. Les luminaires sont sourcés sans marque fabricant : c'est le cas prévu par la règle, à condition de le déclarer.

### 6. Image principale montrant plusieurs exemplaires

`atelier-27` (3 abat-jour) et `macaron` (4 suspensions) vendent **une** pièce. L'image principale doit montrer l'article vendu, seul. Les 16 autres fiches sont conformes.

### 7. Stock suivi sur une seule fiche

`epingle-55` est la seule variante avec `tracked: true`, quantité 100, politique `DENY`. Les 43 autres sont non suivies, donc toujours vendables. Quand ce compteur atteindra zéro, la fiche passera en rupture et l'article sera désactivé dans le flux, sans que rien n'ait changé côté fournisseur. Soit on suit le stock partout, soit nulle part.

## Formulations à reprendre

### 8. « Expédition sous 2 jours »

Présent dans le bandeau de réassurance de **19 pages**. La politique dit « 1 à 2 jours **ouvrés** », et le total annoncé est de 2 à 9 jours ouvrés. Commandé un vendredi, « sous 2 jours » est faux de deux jours. Écrire **« Expédition sous 1 à 2 jours ouvrés »** — même promesse, exacte, et alignée sur la politique que Google lit à côté.

### 9. Mentions légales sans numéro d'entreprise

Recherche dans les mentions légales : `TVA`, `BCE`, `SIRET`, `RCS`, `immatriculation` — **aucun**. Sont présents : l'exploitant (Reda Tahraoui), l'adresse (Rue des Eburons, 4000 Liège), le courriel, l'hébergeur.

Pour une entreprise belge, le **numéro BCE** est obligatoire sur le site. Google exige de son côté une identification d'entreprise vérifiable. Ajouter le numéro BCE, et le numéro de TVA s'il y en a un.

### 10. Pas de page « À propos »

Les 9 pages sont toutes légales ou utilitaires. Google demande de quoi identifier le vendeur au-delà du strict minimum. Une page qui dit qui vend, depuis où, et comment joindre, renforce le dossier — et sert aussi la confiance à l'achat.

## Ordre de traitement

1. Vérifier les moyens de paiement réellement actifs, corriger la liste affichée (§4).
2. Corriger les quatre titres et descriptions qui annoncent un choix inexistant (§2).
3. Reprendre l'image principale d'Atelier 27 et de Macaron, et les 4 décors montrant des coloris retirés (§3, §6).
4. Ajouter le numéro BCE aux mentions légales (§9).
5. Paramétrer `identifier_exists`, marque et MPN dans le canal Google (§5).
6. Corriger « Expédition sous 2 jours » (§8).
7. Trancher le suivi de stock (§7), écrire la page « À propos » (§10).
