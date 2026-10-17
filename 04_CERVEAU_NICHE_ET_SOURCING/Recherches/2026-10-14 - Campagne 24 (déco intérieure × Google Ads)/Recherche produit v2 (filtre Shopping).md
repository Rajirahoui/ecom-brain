# Recherche produit v2 : déco intérieure, avec le filtre Google Shopping

> Demande de Raji du 2026-10-15 : « refais-moi une recherche de produit », après sa correction sur le panier (voir l'avertissement en tête de `Synthèse.md`).
> Ordre suivi : spy TrendTrack (boutiques déco FR à pixel Google, 200 lues, filtrées sur un best-seller ≥ 120 €) · tête FR Ubersuggest (≥ 15 000, pas Informational, SD ≤ 35) · **médiane Google Shopping de la tête ≥ 150 €** (onglet `udm=28`, 13 têtes relevées) · SERP · preuve Google Ads · coefficient et marge nette (CPC réel de la tête, 1,5 % de conversion, 3 % de frais).
> Données : `_donnees/google_shopping_prix_2026-10-15.json` et `_b.json`, `boutiques_fr_deco_pixel_google_p4.json`, `gads_designix.fr.json`.

## Résultat : deux niches passent tous les étages

| | **1. Papier peint panoramique sur mesure** | **2. Lustre salon** |
|---|---|---|
| Tête | `papier peint panoramique` 49 500, SD 33 | `lustre salon` 33 100, SD 31 (intention « Navigational », non éliminatoire) |
| CPC | 0,98 € | **0,37 €** |
| Saison (série Ubersuggest) | 33 100 / 60 500, plate | 18 100 / 40 500, creux d'été |
| **Médiane Shopping** | **45 €/m²** (Q1 35, Q3 135), soit ~360 € le mur de 8 m² | **150 €** (Q1 64,99, Q3 393,95) |
| SERP | 1 muralconcept (Shopify, aut. 26) · 2 isidoreleroy (aut. 29) · Tollens · photowall 8e | 1 BUT (8 159 clics) · **2 designix.fr (Shopify, aut. 18)** · 3 lustria (aut. 30) · Conforama, luminaire.fr, Leroy Merlin 7e |
| Preuve Google Ads FR | muralconcept 86 annonces, 776 j ; isidoreleroy 32, 354 j ; photowall 48, 215 j | lumeo 86, 268 j ; lustria 13 ; designix 19 (dont 11 Shopping) mais 5 j de médiane : il vient de lancer |
| Prix des nichés | muralconcept médiane 558 € le mur | designix « lustre salon » médiane **409,90 €** (89,90 à 1 149,90) |
| Sourcing | Beibehang sur mesure 8,59-9,19 €/m² | lustres AliExpress 32,79 à 76,39 € (papillon, QIYIMEI, boule de verre, fer forgé) |
| Marge nette | 53 % à 48 €/m² ; seuil 45 % tenu jusqu'à 42 €/m² | 46,6 % à 199 € (QIYIMEI 57,99 €) · 49,0 % à 249 € (boule de verre 73,69 €) · 57,9 % à 179 € (papillon 32,79 €) |
| Conformité | aucune contrainte électrique | **CE + opérateur UE (GPSR) bloquants** |
| Rang | **n°1** : panier, marge, preuve la plus longue, aucun risque électrique | **n°2** : SERP la plus ouverte (un Shopify à autorité 18 en n°2), CPC le plus bas |

Le lustre salon remplace le plafonnier comme porte du luminaire : même catalogue AliExpress, mais une requête dont l'acheteur voit 150 € de médiane au lieu de 45 €.

## Morts au filtre Shopping ou avant

| Tête | Volume | Médiane Shopping | Motif |
|---|---|---|---|
| `suspension luminaire` | 49 500 | 99,99 € | marge 38,5 % nets à 199 € (CPC 0,57 €), et au moins 7 Shopify de drop dans le bloc Shopping |
| `plafonnier` | 40 500 | 44,99 € | G8 |
| `applique murale` | 60 500 | 49,90 € | G8 |
| `lampe de bureau` | 27 100 | 34,90 € | G8 |
| `lampadaire` | 49 500 | 99,90 € | G8 + SERP aux enseignes |
| `tete de lit` | 110 000 | non relevée | SERP : Amazon 19 494 clics, Leroy Merlin, Conforama, Darty |
| `tapis berbere` | 12 100 | **299,99 €** (Q3 629) | V1 : le meilleur panier du crible, mais tête sous 15 000 ; à garder pour Meta ou SEO |
| `fauteuil suspendu` | 12 100 | 155,23 € | V1 + pic d'été |
| `miroir led` | 12 100 | non relevée | V1 |
| `babyfoot` | 40 500 | non relevée | SD 41, 60-80 kg |
| `claustra` | 33 100 | non relevée | Informational |
| `reproduction tableau` | 1 900 | non relevée | V1 + Informational ; galeriemontblanc (111 410 visites, Van Gogh peint main à 439 €) vit de Meta |
| `lustre cristal`, `lustre moderne`, `lustre led` | 1 900 à 2 900 | | grappe du lustre, pas des têtes |

## Ce qui reste à relever

1. **Papier peint** : plancher 4murs et Leroy Merlin au m² ; délai Beibehang ; échantillon ; visuels propres (jamais le catalogue du fournisseur).
2. **Lustre salon** : déclaration CE + opérateur UE chez trois vendeurs ; délai et poids sur cinq fiches ; lire les créas Google de lumeo (générique ou brandé) ; Google Trends quand l'IP le permet (creux d'été à confirmer au-dessus de 50).

## Crédits

TrendTrack : 1 page boutiques (200) + designix (19 + 4). Solde 95 au 15/10, reset ce soir 19 h 46. Ubersuggest : 14 rapports. Google Shopping : 2 sessions (9 + 4 requêtes), aucun captcha.
