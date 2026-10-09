---
type: synthese
title: Campagne 20 — vivier au panier 150-300 €
cerveau: NICHE
date: 2026-09-22
tags: [recherche-produit, campagne, panier-150-300]
statut: en-cours
verdict: surmatelas — GO conditionnel (teardown fait, Trends bloqué), reste du vivier à trier
---

# Campagne 20 — vivier au panier 150-300 €

> **Demande de Raji.** Chercher des produits vendables 150-300 €. Entrée par le panier, pas par une
> catégorie imaginée — conforme au protocole (spy TrendTrack d'abord).

## 0. Anti-doublon

Deux niches actives : Arbre à chat (`statut: seo`, en ligne) et Poêle inox (`statut: brief`). Aucune des
pistes ci-dessous n'y touche, sauf `atmakitchenware.fr` qui **corrobore** la thèse poêle inox déjà ouverte
(pack 3 poêles 215 €) — pas une niche nouvelle, un signal de plus sur celle qui existe déjà.

## 1. Le vivier

`POST /v1/shops/query`, `mainMarketCountries: ["FR"]`, `minBestSellerPrice: 150`, `maxBestSellerPrice: 300`,
`minProductsCount: 3-150`, `minMonthlyVisits: 4000` → **239 boutiques FR**, 50 premières triées par trafic
instruites (`_donnees/tt_c20_raw.json`). Coût : 204 crédits sur 6 878 restants (reset 15/09).

## 2. Exclusions immédiates, avant tout relevé de volume

| Boutique | Motif | Étage |
|---|---|---|
| my-ony.com (311 894 visites) | catégorie Adult | 1 — HALAL, veto sec |
| perifit.co + fr.perifit.co (211 000 + 52 653 visites, 330+326 ads Meta) | rééducation périnéale — la démonstration du produit est structurellement féminine | 1 — HALAL (aucune femme) |
| emy.fizimed.com (43 169 visites) | même famille (sonde périnéale) | 1 — HALAL |
| celesta-fr.fr (sèche-cheveux/lisseur, 227 ads Meta) | la créa de coiffure est structurellement féminine dans ce marché | 1 — HALAL, réserve haute |
| musso.eu, fr.sihoooffice.com, eu.havalab.com (chaises de bureau) | meuble — aucun arbitrage AliExpress mesuré sur 14 coefficients (c18-c19), voir [[erreurs-recherche-produit]] | filtre catégorie |
| smartwoodkids.fr (lit enfant bois) | meuble, même motif | filtre catégorie |
| levoit.fr, fr.amazfit.com, liseuses.vivlio.com | marque installée qui vend en direct, rien à répliquer en dropshipping | filtre catégorie |
| voldt.fr, mister-ev.com, rheidon.com | cluster recharge VE déjà instruit et tué en c19 (SD 39, au-dessus de la butée) | doublon de recherche |

## 3. Têtes instruites, tuées sur volume ou intention

Relevé Ubersuggest, France, `locId 2250`, ce jour :

| Tête | Volume FR | SD | Intention | Motif |
|---|---|---|---|---|
| chevalière homme (accentué) | 27 100 | 27 | **Informational** | V1bis — rejet immédiat quel que soit le volume |
| chevaliere homme (sans accent) | 27 100 | **57** | — | au-dessus de la butée 35 |
| bague chevalière | 1 000 | 38 | Transactional | sous le plancher 8 000 |
| montre aviateur | 2 400 | 28 | Transactional | sous le plancher |
| montre militaire homme | 1 000 | 14 | Transactional | sous le plancher |
| pouf gonflable | 1 600 | 19 | Transactional | sous le plancher |
| composteur electrique | 480 | 16 | Transactional | sous le plancher |

Bijouterie homme (kalos-france.com, bellum.fr — tous deux 89-100 % FR, ads actifs) et montres militaires
(montrespatrouilledefrance.fr, 100 % FR) avaient le meilleur profil boutique du vivier — elles meurent
toutes les deux sur le mot-clé, pas sur le concept.

## 4. La tête qui passe le premier tri, avec une réserve écrite

**`surmatelas`** — 33 100/mois, **Transactional**, grappe très large (160x200 à 14 800/mois SD 32,
mémoire de forme à 3 600-4 400, ≥ 40 variantes de dimension/matière au-dessus de 100/mois) : G1 en bande 3
sans discussion.

**SD nominal 38, trois points au-dessus de la butée écrite de 35.** Avant de trancher dessus, SERP ouverte
(`serp_analysis`, 2026-08 dernier crawl) :

| Position | Domaine | DA | Nature |
|---|---|---|---|
| 1 | mello-matelas.fr | **32** | spécialiste, 7 553 clics, « N°1 du Surmatelas » |
| 2 | ikea.com | 93 | généraliste |
| 3 | dodo.fr | 44 | marque literie établie |
| 5 | lacompagniedublanc.com | 42 | spécialiste literie |
| 8 | lematelas.fr | 37 | spécialiste literie |
| 15 | sampur.com | 32 | spécialiste, marque DTC |

**Lecture (règle G3 : l'indice trie, il ne verdicte pas — c'est qui occupe la page qui compte).** La 1ʳᵉ
place est tenue par un spécialiste à DA 32, pas par IKEA ni par une marketplace : c'est le même motif que
BOKU sur « wc japonais », pas celui de « sacoche homme ». Plusieurs indépendants classés entre 15 et 40
(G4 bande 2 assurée). **Ligne tenue en réserve plutôt que tuée** : le SD nominal dépasse la butée de 3
points pile là où la SERP montre une place prenable — c'est le type d'écart que Raji tranche, pas moi.

Ce qui va avec :
- **G8 (panier)** : déjà dans la bande demandée par construction (150-300 €), les concurrents relevés
  vendent 100-300 € selon la taille/matière.
- **G6 (stabilité)** : literie, pas de saisonnalité connue — à vérifier sur Trends avant d'aller plus loin.
- **Catalogue** : la niche porte au moins 15 références naturellement (tailles × fermeté × matière), pas
  un souci d'étage 5.
- **Concurrent déjà actif dans l'orbite du vivier** : `good-nyte.com` (surmatelas premium, 100 % FR,
  8 produits seulement — catalogue trop mince pour être le teardown de référence, mello-matelas.fr l'est).

**Non fait à ce stade** : G6 Trends, G7 coût du clic, teardown complet de mello-matelas.fr, coefficient
AliExpress. C'est la suite si la réserve est levée.

## 5. Pistes secondaires du vivier, pas encore instruites en mot-clé

Trafic FR fort + ads actifs + catégorie sans conflit HALAL/meuble, mais aucun relevé Ubersuggest fait
faute de temps ce tour :

| Boutique | Produit | Signal |
|---|---|---|
| bloon-paris.fr | siège gonflable design (pouf ballon) | 292 ads Meta actifs — le plus haut du vivier hors marques établies |
| gylbag.com | valise rigide haut de gamme | 74 meta + 31 google, FR 35 % seulement |
| clevo-climbing.com | matériel d'escalade (hangboard) | niche sport, aucun souci d'image |
| meeko.store | baskets techniques éco-conçues | FR 76 %, catalogue profond (74 réf) |

Aucun n'a été tué — juste pas encore mesuré. À reprendre si la piste surmatelas ne se confirme pas après
levée de la réserve.

## 6. Levée de réserve — fait, voir [[Teardown — surmatelas]]

Teardown mello-matelas.fr (46 réf, Trustpilot 5 141 avis 4,5/5), sourcing AliExpress et coefficient faits
le jour même. **Coefficient ×3,03** (médiane FR 199,45 € sur 10 offres réelles ÷ 65,83 € AliExpress,
livraison FR ~5 j) — au-dessus du seuil ×2,5 et du médian corpus ×2,23. Angle exploitable trouvé :
« Fabriqué en France » de mello-matelas n'est pas documenté (partenaires « en France et à l'étranger »,
aucun label), et personne ne couvre l'entrée de gamme mémoire de forme sous 189,90 €.

**Bloquant, pas un rejet** : G6 Trends non mesuré — `trends.google.com` en 429 sur tout le réseau de la
session (soft-ban déjà connu du vault), confirmé en curl et au navigateur, sans toucher `google.com`. Proxy
volume Ubersuggest en attendant : creux/pic 12 mois 22 200/40 500 (~55 normalisé, au-dessus du plancher 50)
— un indice favorable, pas la mesure qui fait foi.

**Verdict de cette étape : GO conditionnel.** Condition à lever avant l'étage 4 : Trends réel (5 ans + 12
mois) dès la fin du blocage IP, et le poids du colis AliExpress retenu (non affiché sur la fiche) contre le
filtre ≤ 15 kg.

**Pas encore fait** : G7 (CPC réel, annonceurs Shopping sur la tête), V6 (charge émotionnelle — probablement
non bloquant ici, la douleur de dos/qualité de sommeil est une catégorie de besoin déjà établie, mais les
traces ne sont pas écrites), fiche de marge complète étage 4, fournisseur testé étage 5.

Les 4 pistes secondaires du §5 (bloon-paris, gylbag, clevo-climbing, meeko) restent non instruites.
