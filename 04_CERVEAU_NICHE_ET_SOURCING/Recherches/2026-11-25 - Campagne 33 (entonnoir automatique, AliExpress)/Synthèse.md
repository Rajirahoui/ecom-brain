---
type: synthese
canal: google
marche: FR
campagne: 33
date: 2026-11-25
---

# Campagne 33 : entonnoir automatique, sourcing AliExpress

> Ouverte le 2026-11-25 : Raji garde le sourcing AliExpress et les règles. Plan : `Plan.md` · classeur : `Recherche.xlsx` (6 lignes, 0 case vide) · données : `_donnees/` · hub : [[04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE]]

## Verdict en une ligne

**Aucune niche retenue.** Les deux entrées (les mots de catégorie dans Ubersuggest, les meilleures ventes AliExpress à 30 € et plus) ne sortent que des têtes occupées ou déjà mortes.

## 1. Entrée par Ubersuggest (7 mots de catégorie)

Sept mots (bébé, cuisine, salle de bain, mini, bureau, rangement, automatique), filtrés par script : 6 têtes jamais mesurées à 15 000 recherches ou plus et SD 35 ou moins.

| Tête | Volume, SD | Ce qui tue |
|---|---|---|
| mini frigo | 40 500, SD 24, Q3 179,99 € | une dizaine de dropshippers multi-catégories au Shopping (Create, dagoroocase, Solurexa, Fafras, Uodteam…) |
| colonne de salle de bain | 33 100, SD 19 | Castorama et Leroy Merlin tiennent le bloc ; meuble |
| mini four | 22 200, SD 25 | Q3 108 € sur des marques et enseignes |
| mini congélateur | 18 100, SD 23 | dropshippers (Solurexa, Mksptzao, Ronliana…) |
| îlot central | 49 500, SD 27 | Q3 900 €, intention Navigational |
| bureau gaming | 49 500, SD 23 | intention Navigational |

Le reste des sorties : marques, services, recherches locales, ou têtes déjà mortes.

## 2. Entrée par AliExpress (meilleures ventes à 30 € et plus)

Six recherches (maison, cuisine, salle de bain, voiture, chambre, bureau). Les produits qui se vendent le plus à ce prix sont tous déjà passés en usine : robot laveur de vitres, ventilateur de plafond à lumière, kit bidet non électrique (en veille depuis c10), bureau électrique (Devoko, livré depuis l'Europe à 99-130 €, mort en c3 et c30), rangements sous évier et kits de débosselage (panier bas).

## 3. Ce que les campagnes 31 à 33 apprennent

Sur 123 têtes du quotidien, aucune ne passe les quatre conditions avec un sourcing AliExpress. Deux murs reviennent :

- **Le modèle AliExpress est déjà vendu en France, moins cher** : sur Cdiscount, Amazon et chez Garvee (table à langer, chariot de courses, portant).
- **Les dropshippers multi-catégories occupent le Shopping** sur tout objet AliExpress à 100 € et plus : Solurexa, dagoroocase, Mksptzao, Uodteam, qokeycase, Fafras (mini lave-vaisselle, mini frigo, mini congélateur, mini machine à laver).

Ce qui reste ouvert avec peu de concurrents fait moins de 10 000 recherches (écran portable, bras d'écran, composteur), ou se fabrique en Europe (table à langer en bois).

## 4. Limites

- `match_keywords` trié par volume fait remonter d'abord les marques et les services : le filtre automatique n'a gardé que 6 têtes sur 7 × 50.
- Le seuil « au plus 3 spécialistes » n'est pas validé par Raji : il tue la dashcam (6) et le banc de musculation (une quinzaine).
- Quota : 7 rapports Ubersuggest (41 sur 100 dans la journée) · Shopping 5 requêtes · AliExpress 6 recherches.
