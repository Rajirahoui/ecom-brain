---
type: recherche
title: Recherche produit 2026-09-25 : campagne 21, vivier utilitaire à forte intention Google
cerveau: NICHE
date: 2026-09-25
updated: 2026-09-25
tags: [recherche-produit, campagne, utilitaire, rejet, plancher-detail]
verdict: 24 têtes instruites, 24 rejets, aucune niche retenue
---

# 🔍 Campagne 21 : vivier utilitaire à forte intention Google

> [!danger] Verdict de campagne : **24 têtes instruites, 24 rejets**
> Une seule tête a passé volume, intention, difficulté, SERP, grappe et CPC : `poste a souder`. Elle est morte au sourcing, sur le test du plancher de détail. Tout le chiffre daté est dans `Recherche.xlsx`, 24 lignes × 27 colonnes, zéro case vide.

## 0. Cadre de la campagne

**Demande de Raji, 2026-09-25** : une nouvelle recherche produit, sans obligation de charge émotionnelle. « Pas besoin d'avoir un produit à forte émotion. »

**Décision de portée, tranchée par Raji le même jour** : le veto **V6 (charge émotionnelle non établie)** est **suspendu pour cette campagne seulement**. La grille de `Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention` reste écrite telle quelle. La colonne CHARGE /3 continue d'être relevée pour information, elle ne tue plus. Tous les autres vetos tiennent : V1 volume, V2 SERP, V3 promotion restreinte, V4 délai, V5 contribution, V7 saisonnalité, plus le gate HALAL.

**Axe du vivier, choisi par Raji** : utilitaire à forte intention Google, panier 150 à 600 €. La logique est directe : sans désir, ce sont le volume, l'intention transactionnelle et le coefficient qui portent seuls la niche.

## 1. Anti-doublon

Deux niches actives, aucune touchée : Arbre à chat (`statut: seo`, en ligne) et Poêle inox (`statut: brief`).

Une liste de **160 niches déjà instruites** sur les vingt campagnes précédentes a été extraite avant tout relevé, dans `_donnees/killlist_niches_deja_testees.txt`. Elle a écarté d'emblée du vivier : le meuble et le siège de bureau (musso.eu, welaxhome.fr, meublescosy.com, smartwoodkids.fr), la recharge de véhicule électrique (voldt.fr, mister-ev.com, rheidon.com, morec-ev.com), le bureau assis-debout (aum-world.com), le siège ballon (bloon-paris.fr, piste non mesurée de la campagne 20), la valise de diagnostic auto (fr.obdprice.eu) et le tapis de marche.

## 2. Le vivier

`POST /v1/shops/query` sur l'API TrendTrack, deux requêtes, **400 crédits sur 6 674 restants** (période du 15/09 au 15/10).

| Requête | Catégories (ids de `/v1/facets/categories`) | Résultat |
|---|---|---|
| Q1 mobilité, sport, outdoor | 231, 232, 230, 133, 140, 135, 138, 1177, 1186, 1185, 1182, 1199, 755, 754, 756, 1153 | 103 boutiques, 50 instruites |
| Q2 pro, technique, maison technique | 342, 343, 358, 360, 361, 429, 434, 378, 356, 297, 422, 414, 420, 402, 326, 747, 759, 362, 363, 332 | 114 boutiques, 50 instruites |

Filtres communs : `mainMarketCountries: ["FR"]`, `minBestSellerPrice: 150`, `maxBestSellerPrice: 600`, `minProductsCount: 8` à `400`, `minMonthlyVisits: 3000`, tri par trafic. Données brutes dans `_donnees/`.

**Lecture du champ Google, jamais du champ Meta** (erreur n° 11 du corpus, arbre à chat, 24/08) : le compteur Google est `googleAds.liveAds` et `googleAds.topCountries[].ads`, jamais `advertising.activeAds` qui est Meta.

Les cinq plus forts signaux Google du vivier, tous instruits ou écartés pour doublon :

| Boutique | Google live (dont FR) | Sort |
|---|---|---|
| woodlandmills.eu | 482 (114 FR) | écartée : scierie mobile à 2 900 à 3 400 €, hors bande et hors drop |
| kordodesign.com | 101 (170 FR) | instruite, morte sur le volume (`garde corps aluminium` 2 400) |
| procolored.eu | 92 (21 FR) | instruite, morte sur le volume (`imprimante dtf` 3 600) |
| voldt.fr | 82 (191 FR) | doublon, recharge VE tuée en campagne 19 |
| gperformance.eu | 68 (27 FR) | instruite, morte sur le volume (`volant simracing` 1 600) |

## 3. Gate à l'intake, posé avant tout relevé

Règle du 21/08 : le gate images se pose à l'intake, pas après l'instruction.

- **HALAL, veto sec** : aucune des niches retenues n'a d'imagerie native féminine. L'axe utilitaire est structurellement propre de ce côté, c'est son seul avantage franc sur l'axe émotionnel. Les hommes réels, visage compris, sont autorisés depuis l'amendement du 29/08.
- **Poids et gabarit** : filtre en tête d'entonnoir, ≤ 15 kg et format Colissimo.
- **Test « pourquoi personne ne la voit »** : appliqué, et c'est lui qui a produit le résultat de la campagne. Voir § 6.

## 4. Les trois têtes qui ont passé le plancher de volume

Relevé Ubersuggest, France, `locId 2250`, ce jour, **mots-clés sans accent** (règle du vault : `arbre a chat` 90 500 contre `arbre à chat` 18 100).

| Tête | Volume | SD | Intention | CPC | Creux/pic 12 mois |
|---|---|---|---|---|---|
| `four a pizza` | **60 500** | **13** | Transactional | 0,53 € | 40 500 / 90 500, soit 45 |
| `compresseur d air` | **33 100** | 26 | Commercial | 0,39 € | 33 100 / 40 500, soit **82** |
| `panneau solaire plug and play` | **22 200** | 34 | Transactional | 1,58 € | 14 800 / 33 100, soit 45 |
| `poste a souder` | **18 100** | 25 | Transactional | 0,39 € | 14 800 / 22 200, soit **67** |

Vingt autres têtes sont mortes sous le plancher de 15 000 ou au-dessus de la butée de difficulté de 35. Le détail ligne par ligne est dans `Recherche.xlsx`, avec la colonne tueuse nommée pour chacune.

## 5. Ce qui a tué chacune des quatre

### `poste a souder` : la seule à aller jusqu'au sourcing

Elle passe tout le haut de la grille, et il faut le dire clairement parce que c'est rare dans le corpus.

**SERP relevée aujourd'hui, `newData: true`** :

| Position | Domaine | DA | Clics | Nature |
|---|---|---|---|---|
| 2 | soudure.pro | 31 | 7 014 | spécialiste indépendant |
| 4 | laboutiquedusoudeur.com | 27 | 1 592 | spécialiste, Shopify |
| 5 | materiel-soudure.fr | **18** | 1 428 | spécialiste |
| 6 | expondo.fr | 40 | 410 | généraliste pro |
| 8 | leroymerlin.fr | 82 | **223** | GSB, reléguée |

Trois spécialistes indépendants aux positions 2, 4 et 5, dont un à DA 18, et Leroy Merlin huitième à 223 clics. C'est le motif BOKU sur `wc japonais`, pas le motif `sacoche homme`. **G4 en bande 2 à 3.**

**Grappe** : trois silos, tous les nœuds au-dessus de 1 000. Procédés (`poste a souder mig` 4 400 SD 10, `tig` 3 600 SD 20, `fil fourré` 2 400 + 1 900, `semi auto` 1 300 SD 12, `mma` 590, `multi procédé` 320, `inverter` 720). EPI (`cagoule` 2 400 + 1 900 + 1 300, `masque` 1 900 + 1 600 + 1 600, `casque` 1 600 + 1 300, `gants` 880, `veste` 480, `tablier` 480). Accessoires (`table de soudure` 3 600 SD 11 à 1,44 € de CPC, `chariot` 480 + 480, `baguettes`, `aimants`, `pinces`). **G5 en bande 3**, et un catalogue de 15 références ne pose aucune difficulté.

**CPC à 0,39 €** sur un panier de 150 à 400 €. **G7 en bande 3.**

**Ce qui la tue, et c'est net** : le test du plancher de détail, inscrit dans `Sourcing_et_Fournisseurs/Epreuve_Economique_Amont` § 5. Comparer le prix AliExpress à l'unité à la plus basse offre française neuve du même type ; si AliExpress est au-dessus, la catégorie est fermée.

| Segment | Unité AliExpress (tri par ventes, 25/09) | Plancher FR neuf (Amazon FR, 25/09) | Coefficient |
|---|---|---|---|
| MMA inverter | 90,39 € (MMA 280, plus de 1 000 vendus) ; 84,39 € ; le moins cher crédible 68,39 € | **45,99 €** (mini 140A) puis 59,99 € (FEIFANKE ARC140, HAXIAOER 140A, Decapower LITEARC-120), 61,00 €, 79,00 € (VECTOR WELDING 160A) | **×0,54** |
| MIG sans gaz | 99,39 € (MIG MMA 2 en 1, plus de 600 vendus) ; le moins cher crédible 66,99 € | **39,98 €** (MIG 140A) puis 46,99 €, 58,89 €, 69,99 €, 76,49 €, 86,99 € (DEKOPRO 135A) | **×0,40** |

Le plancher français est **sous notre prix d'achat à l'unité**. Motif identique au déshumidificateur de la campagne 2, où le même appareil était à 79,99 € chez Darty et à 135 € l'unité sur AliExpress.

Et la cause structurelle est lisible à l'œil : **douze marques chinoises vendent en direct sur Amazon FR au prix conteneur** : HITBOX, VECTOR WELDING, FEIFANKE, HZXVOGEN, DEKOPRO, ARCCAPTAIN, HAXIAOER, DECAPOWER, YESWELDER, ANDELI, STAMOS, SOARFLY, plus STAHLWERK et IPOTOOLS qui sont les versions européanisées du même objet.

**Deuxième mur, indépendant du premier** : les 140 postes à souder du catalogue de laboutiquedusoudeur.com (lu par `/products.json`, gratuit) sont **intégralement de marque**. GYS, fabricant français, TELWIN, LINCOLN, CASTOLIN, STAYER, EASYWELD, SAF, AIR LIQUIDE, SCHNEIDER, DRAKKAR, WUITHOM. **Zéro no-name sur 140 références.** La bande 150 à 400 € est occupée par GYSMI 130P à 222 €, TELWIN FORCE 145 à 201 €, LINCOLN BESTER S171 à 232,20 €. Le test du 15/08 sur SKU identique chez trois revendeurs n'a pas été refait, il n'était plus utile : la catégorie est morte un étage plus bas.

### `four a pizza` : deux géants vendent eux-mêmes la bande

60 500 pour une SD de 13, le meilleur couple de la campagne. Tué sur qui tient la page : **sharkninja.fr (Ninja) en 1 avec 17 947 clics**, Boulanger DA 80 en 4, **Ooni DA 60 en 5**, Darty DA 88 en 8. Ooni et Ninja occupent en direct la bande 150 à 500 €, motif Songmics et FlexiSpot déjà payé par le corpus. Les seuls nichés, lerepaireduchef DA 25, vulcano-france DA 13, ziipa DA 18, sont sous la ligne de flottaison. Le creux/pic de 45 est en plus sous le plancher de 50.

### `compresseur d air` : la SERP appartient aux grandes surfaces de bricolage

**La courbe la plus plate de toute la campagne** : 33 100 sur onze mois sur treize, 40 500 deux fois, aucun creux. C'est le seul profil de stabilité qui n'aurait pas eu besoin de Trends pour être noté.

SERP du jour : **leroymerlin.fr en 1 avec 7 883 clics**, castorama.fr en 4, puis bricocash.fr, tecnomat.fr, screwfix.fr, manomano.fr. Six enseignes de bricolage dans le top 15. Les deux seuls indépendants sont bpac.fr DA 31, spécialiste B2B de cuves de 100 à 200 L donc hors bande de panier, et airpress.fr DA 18, qui **est** la marque Airpress. Aucun spécialiste Shopify niché : motif `sacoche homme`. Gabarit de 25 à 80 kg par dessus, hors Colissimo, motif servante d'atelier. Deux colonnes sous le seuil valent mort et non réserve, règle du 21/08.

### `panneau solaire plug and play` : la meilleure SERP, le pire gabarit

SERP la plus ouverte des quatre : solarchoc DA 31 en 1, materfrance DA 25 en 3, upwatt DA 28 en 4, beemenergy DA 42 en 5, monkitsolaire DA 39, sunology DA 38. Que des spécialistes indépendants, Leroy Merlin relégué en 18 avec 11 clics. SD 34, juste sous la butée. Tuée par le gabarit : un panneau de 1,7 m ne passe pas en Colissimo, et c'est le port qui a tué le bureau assis-debout à 45 € et le poulailler à 32 €.

## 6. Ce que la campagne démontre : les ciseaux de l'axe utilitaire

C'est le résultat de la campagne, plus que n'importe quelle ligne du classeur.

**Sur l'axe utilitaire français, le volume et la sourçabilité sont inversement corrélés.**

- Les têtes **au-dessus de 15 000** sont toutes des catégories **importées en conteneur** par la distribution française ou par les marques chinoises en direct : poste à souder, compresseur, coffre de toit, groupe électrogène, échafaudage, attelage. Le plancher de détail les ferme, ou les grandes surfaces tiennent la SERP.
- Les têtes qui sont de **vraies niches sourçables**, vendues par des spécialistes indépendants à une vraie marge, sont **toutes sous le plancher** : toilettes sèches à séparation 9 900, aménagement de van 8 100, traceur GPS véhicule 12 100, antivol vélo 12 100, garde-corps aluminium 2 400, chariot de golf électrique 1 900, volant simracing 1 600, billot de cuisine 1 300, boîtier CarPlay 320.

Réponse au test « pourquoi personne ne la voit » : **tout le monde la voit**. L'utilitaire à fort volume est le terrain le plus disputé du commerce français, parce qu'il n'y a rien à expliquer et donc rien à s'approprier. C'est exactement ce que V6 protégeait sans le dire : la charge émotionnelle n'est pas un critère de désirabilité, c'est un **critère de défendabilité**. Là où il n'y a pas d'histoire à raconter, il ne reste que le prix, et le prix appartient à celui qui importe au conteneur.

Corollaire pour la suite : une niche sans émotion n'est pas interdite, mais elle doit alors gagner **autrement** que par le prix. Deux portes restent ouvertes et n'ont pas été explorées ici : la **compatibilité** (un produit qui n'a de sens que pour un modèle précis, à la manière des accessoires Tesla, mais sur un parc plus large) et la **récurrence** (le consommable qui fait revenir). Les deux échappent au conteneur parce que le conteneur ne sait pas servir un catalogue de références.

## 7. Ce qui n'a pas pu être mesuré

- **Google Trends, G6** : inaccessible. `trends.google.fr` rend **429 dans un Chrome neuf à profil vierge**, titre de page `Error 429 (Too Many Requests)`. Vérifié au curl et au navigateur. Contrôle négatif tiré dans le même souffle : `www.google.com` répond **200**. Le blocage est donc propre à Trends et lié à l'IP, et il dure depuis le 22/09 au moins, campagne 20. **Aucun chiffre Trends n'est écrit dans le classeur** : la colonne porte la mention du 429. Le proxy utilisé à sa place est la série Ubersuggest sur treize mois, nommée comme telle, jamais présentée comme un relevé Trends.
- **Poids réels des fiches AliExpress** : la PDP est en reCAPTCHA, connu du vault. La page de recherche donne le prix, pas le poids. Un **contrôle banal** a été tiré avant toute conclusion sur le sourcing, `tournevis`, qui a rendu 29 fiches : la catégorie n'était pas bloquée, les zéros éventuels auraient été des vrais zéros.
- **Délai fournisseur réel**, V4 : non relevé, il tombe derrière le mur économique qui se referme avant lui.
- **Type de campagne Google par annonceur** (Search, Shopping, YouTube, brandé contre conquesting) : les compteurs ont été relevés, la lecture des créas n'a pas été faite. Sans effet sur les verdicts, tous acquis en amont.

## 8. Outillage

- Vivier : API TrendTrack, `/v1/usage` et `/v1/facets/categories` gratuits en ouverture, deux `shops/query` à 200 crédits chacun.
- Volumes, intention, difficulté, SERP : MCP Ubersuggest, `locId 2250`, sans accent.
- Catalogue et prix du spécialiste : `laboutiquedusoudeur.com/products.json?limit=250`, cinq pages, 1 250 produits, zéro crédit. Les trois autres domaines de la SERP ne sont pas sous Shopify et rendent 404 ou 301 sur cette route.
- Plancher de détail, Trends, AliExpress : Chrome **visible** à profil neuf, piloté en CDP par le websocket stdlib de `_Scripts/cdp_headless.py`. Les sondes sont restées dans le scratchpad de session et ne sont pas versionnées : du code qui entre dans `_Scripts/` passe par les tests, et ces trois sondes n'étaient que des instruments de mesure. Ce qui mérite d'être gardé de leur écriture est consigné en mémoire.

## 9. Suite

Aucune niche à ouvrir. Le vivier de la campagne 20 garde deux pistes jamais mesurées, gylbag.com pour la valise rigide et meeko.store pour la basket éco-conçue, et la réserve `surmatelas` reste posée avec son coefficient de ×3,03 et son G6 bloqué par le même 429.

Voir `00_Cerveau NICHE` pour le hub, `Sourcing_et_Fournisseurs/Epreuve_Economique_Amont` pour le test du plancher, `Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention` pour la grille et la note de suspension de V6.
