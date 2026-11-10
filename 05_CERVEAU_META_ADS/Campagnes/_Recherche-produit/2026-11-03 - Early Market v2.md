# Recherche produit — Early Market (méthode Qamar v2) — 2026-11-03

> Méthode : [[📖 PLAYBOOK Meta]] Étape 0.0, **Early Market uniquement** (décision utilisateur : débutant). Sourcing/marge = l'utilisateur (aucune niche écartée pour la marge). **1er shop = FRANCE** (décision utilisateur 2026-11-04) : seuls les produits GO en France comptent pour ce shop ; les autres restent notés « autre pays, plus tard ». Sourcing non vérifié dans cette recherche (il le sera à la suivante).
> Statut : **en cours**, mis à jour au fil de la recherche.

## 1. Collecte TrendTrack (API interne, onglet connecté)

- Endpoint : `POST /api/v1/explorer/websites/search` (nouvelle API, l'ancien `/api/shops/trending` n'existe plus). Filtres : `minActiveAds` 49 · `maxActiveAds` 500 · `maxMonthlyVisits` 20 000 · `createdAfter` 2026-08-06 (90 jours) · tri `activeAds` desc · pagination par `cursor`.
- **1 130 boutiques** collectées (24 pages). Le filtre « pays des visiteurs » est inutilisable sur des boutiques aussi jeunes (9 résultats aux US) → tri sur **le pays des pubs** (`adsCountryStats`).
- Tri automatique → 289 : pays des pubs hors des 7 pays de recherche et hors Europe de l'Ouest/nordique (298) · produits de labo (compléments, cosmétiques, ingérés, médical : 194) · > 10 produits (257) · mode (14) · ratio actives/inactives TrendTrack < 1/3 (58) · < 60 ads sans courbe montante (20).
- Tri manuel → ~30 : écartés produits numériques (e-books, jeux PDF, chansons personnalisées, tarot), bijoux/mode de marque, répulsifs à ultrasons (vus partout), licences (GTA, K-Pop), produits déjà lancés en France (aureliosa, lupavo, t-comfort, kneefitpro, vamostrap, myfulcra, withcalino…).
- Données brutes : scratchpad `early/tt-early-2026-11-03.json`.

## 2. Vérification bibliothèque Meta (recherche par domaine, tous pays)

| Boutique | Produit | Prix | Pubs (pays) | Âge | Actives | Inactives | Actives > 1 mois | Lecture |
|---|---|---|---|---|---|---|---|---|
| **lekverk.no** | Jouets éducatifs bois/magnétiques (plateau de formes, monde magnétique, tableau LED, robot codeur) | 449-649 NOK | NO | 62 j | **160** | 0 ⚠️ | **86** | meilleure ancienneté ; 0 inactive = revérifier |
| **trycalor.com** | OdorLock™ Bio Light (lampe anti-odeurs bio-enzymes + recharges) | 69,99 $ | US | 72 j | **190** | 0 ⚠️ | **87** | recharges = récurrence ; 0 inactive = revérifier |
| **blumiful.com** | Bouquet de tulipes lumineuses | 56 $ | GB/AU/CA | 83 j | 65 | 16 | **60** | ratio 4:1, cadeau Q4/St-Valentin |
| **kiddospark.co** | Kits lecture/écriture enfants, livre sonore | 30-60 $ | US/CA/GB | 74 j | **220** | 270 | 55 | ratio < 1 (testeur de créas) |
| **flysaucers.com** | Mini-drone soucoupe intérieur/extérieur | 34,95 $ | US/AU | 85 j | **280** | 0 ⚠️ | 37 | jouet Q4 ; 0 inactive = revérifier |
| **pressureaus.com** | Nettoyeur haute pression sans fil 48 V | 189,99 AUD | AU | 36 j | **360** | 0 ⚠️ | 17 | produit créé fin sept. |
| smartsnakegame.com | Jeu du serpent grandeur nature télécommandé | 49 $ | GB/US/AU | 61 j | 45 | 49 | 20 | < 60 actives |
| thepikseland.de (+ .cz) | Console rétro + vidéoprojecteur 4K | 59-80 € | DE/AT (+CZ) | 42 j | 78 (+42) | 19 | 13 | duplication DE→CZ |
| voltalit.com | Lampe de travail COB rechargeable | 88 $ | US/CA/AU | 83 j | 53 | 14 | 14 | < 60 actives |
| scuffrestorept.com | Rénovateur de rayures carrosserie | 39,99 € | PT | 34 j | **340** | 460 | 10 | ratio < 1 |
| heatwell.store (+ roguecoldwear) | Bonnet + cagoule + cache-cou 3-en-1 polaire | 49,99 $ | US | 34 j | **280** (+75) | 0 ⚠️ | 6 | hiver = saison FR ; 2 boutiques |
| tryworkproof.com (+ try-kessler, trynorthson) | Chaussettes de travail confort 12 h | 26,90 $ | US/GB/AU | 87 j | **510** | 55 | 0 | ratio 9:1 mais aucune pub > 1 mois ; 3 boutiques sur la niche |
| judgyjarco.store | JudgyJar™ (bocal à biscuits « qui juge ») | 49 $ | US/CA/AU | 64 j | **420** | 20 | 0 | ratio 21:1, aucune > 1 mois |
| kittycollective.co | Wingmate — oiseau volant interactif pour chat | 54,99 $ | US | 87 j | **340** | 59 | 0 | ratio 5,8:1 |
| eagleflip.com | Verres correcteurs adhésifs en silicone | 34 $ | US | 14 j | 120 | 0 | 0 | trop jeune |
| braddockworks.com | Pelle à neige électrique / balayeuse | 170-230 $ | US | 25 j | 580 | 0 | 0 | multi-produits, trop jeune |

Écartés après vérification : **davena.store** (TrendTrack 77 ads → **10 réelles**), **doera.se** (200 actives / **5 700 inactives**), hollowpine, thekokoon, getlazrtag, sealnook, kiddlio, sushisock (0 pub > 1 mois, à revoir dans 2-3 semaines).

## 3. Destination réelle des pubs (tri impressions)

- lekverk.no → tableau LED `lystavle-led-tegnetavle` (52 liens) + `magnetverden` (38) ; créateurs UGC.
- trycalor.com → `calor-blue-light-pet-odor-eliminator` (55) + advertorial `odorlock-seven-reasons` (18) + témoignage client (13).
- blumiful.com → `glowingtulip` (36) + **5 listicles** `tulip-light-lis-1…5`.
- flysaucers.com → mini-drone (38 + 26 version AU) + drone acrobatique (8).
- pressureaus.com → nettoyeur sans fil (90/90). heatwell.store → cagoule polaire (82) + listicle. tryworkproof.com → chaussettes 12 h (85), offre Black Friday 3+3.
- judgyjarco.store → JudgyJar (122) **+ 2e domaine getlunora.store (26)**. kittycollective.co → Wingmate (44) + advertorial. kiddospark.co → page « sound book » (59), angle retard de langage. thepikseland.de → console rétro (78/78). smartsnakegame.com → Smart Snake (44/44).

## 4. Marché France/Belgique (bibliothèque Meta, pays = FR, actives)

| Produit | Recherche FR | Concurrence | Verdict v2 |
|---|---|---|---|
| Tulipes lumineuses | « tulipes lumineuses » : 1 pub (jardindemamie) | quasi vide | **GO** |
| Mini-drone soucoupe | « drone soucoupe » : 1 (belleenfance) ; « mini drone » : 22, généralistes | pas de direct installé | **GO** |
| Tableau LED enfant | « ardoise lumineuse » : 9 → **lumizou.fr** (28 pubs, produit créé le **15/10**, 0 pub > 1 mois, 0 inactive) | 1 direct **récent** | **GO** (règle : 1-2 directs < 1 mois) |
| Oiseau volant pour chat | 0 | vide | GO (mais produit trop jeune, 0 pub > 1 mois) |
| JudgyJar / Smart Snake | 0 | vide | GO (preuve faible : 0 pub > 1 mois / < 60 actives) |
| Lampe anti-odeurs animaux | « lumière bleue odeurs animaux » : 72 → **cercleanimalier.com** « AirPure » 49,99 € + recharges bio-enzymes, **46 actives depuis le 19/09**, 11 inactives | 1 direct **installé ~1,5 mois** | **GO hors France** (DE, NL, IT, ES…) |
| Nettoyeur haute pression sans fil (pressureaus) | 04/11 : « nettoyeur haute pression sans fil » : 0 · « … portable » : 7 (Muc-Off) · « nettoyeur haute pression » : 250, surtout marques/enseignes (Kärcher, Cdiscount, Castorama, AgriEuro) + boutiques généralistes (doulia-store « AquaJet » : 1 500 actives / 5 600 inactives tous produits ; juliedeal ; fasviva) | pas de direct dédié, que des indirects/généralistes | GO selon la règle, **mais contre-saison** : AU = été, FR = hiver → à relancer au printemps |
| Cagoule polaire 3-en-1 | « cagoule polaire » : 26 (maisonceleste-paris, sueean, shapedful…) | occupé | FR occupé → autre pays possible (mais preuve faible : 6 pubs > 1 mois) |
| Chaussettes de travail | 39 (woolville, kneeplex, trynordvik…) | occupé | FR occupé → autre pays possible (mais 0 pub > 1 mois) |
| Livre sonore enfant | 20 (olenvya-house ×12, belleenfance) | occupé | FR occupé → autre pays possible (mais ratio < 1) |

## 5. Classement (score /10, notation Claude)

*Révisé le 2026-11-04 : un lancement hors France n'est plus une pénalité.*

1. **Lampe anti-odeurs pour animaux (+ recharges) — trycalor.com — 8,5/10.** Preuve la plus forte : **190 actives dont 87 > 1 mois**, recharges = achat récurrent. France prise par cercleanimalier → **lancer en DE / NL / IT / ES**. ⚠️ 0 inactive → revérifier.
1. ex aequo **Bouquet de tulipes lumineuses — blumiful.com — 8,5/10.** **60 des 65 pubs actives tournent depuis plus d'un mois**, ratio 4:1 (le seul du top avec des inactives, donc ratio confirmé), GB/AU/CA/US, funnel 5 listicles, FR quasi vide. Cadeau Noël + Saint-Valentin + fête des mères.
3. **Ardoise lumineuse LED (+ blocs magnétiques) — lekverk.no — 7,5/10.** 160 actives dont **86 > 1 mois**, Norvège seule ; en FR un seul direct récent (lumizou.fr, 15/10), le reste de l'Europe est libre. ⚠️ 0 inactive → revérifier.
4. ~~Mini-drone soucoupe — flysaucers.com — 7,5/10~~ → **6/10 après revérification du 04/11** : 280 → 210 actives et 37 → 21 actives > 1 mois en 24 h, **toujours 0 inactive** → le vendeur **supprime** ses pubs au lieu de les couper ; le vrai ratio est inconnu et ses plus anciennes pubs disparaissent. Signal affaibli, sorti du top.

*Contrôle du 04/11 : trycalor, blumiful et lekverk sont stables ou en hausse → classement 1-3 confirmé.*

**Pour le 1er shop en France (décision du 04/11)** : il reste **les tulipes (blumiful)** et **l'ardoise LED (lekverk)**. La lampe trycalor sort pour ce shop (cercleanimalier installé en FR depuis le 19/09, 26 pubs > 1 mois) → « autre pays, plus tard ».

Alternative : **Wingmate, oiseau volant pour chat (7/10)** — 340 actives / 59 inactives, FR vide, mais aucune pub > 1 mois : à revoir dans 2-3 semaines.

⏰ Calendrier Noël : warm-up compte 7 jours + boutique 2-3 jours → lancement vers le 12-15/11 ; livraison AliExpress 7-12 jours → les commandes de Noël s'arrêtent vers le 10/12. Les tulipes continuent après (Saint-Valentin).

## 6. À faire
- [x] **Revérifier le 04/11** les boutiques à 0 inactive (lekverk, flysaucers, trycalor, pressureaus, heatwell) — règle v2 (« ads supprimées ? ») → fait le 04/11 à 8h, voir ci-dessous

### Revérification du 04/11 (bibliothèque Meta, tous pays ; > 1 mois = lancées avant le 04/10)

| Boutique | 03/11 act / inact / > 1 mois | 04/11 act / inact / > 1 mois | Lecture |
|---|---|---|---|
| trycalor.com | 190 / 0 / 87 | 190 / 0 / **93** | ✅ stable, les pubs vieillissent sans être coupées |
| blumiful.com | 65 / 16 / 60 | 65 / 16 / **62** | ✅ stable |
| lekverk.no | 160 / 0 / 86 | 160 / 0 / 86 | ✅ identique |
| pressureaus.com | 360 / 0 / 17 | 370 / 0 / 19 | ✅ en hausse |
| heatwell.store | 280 / 0 / 6 | 290 / 0 / 10 | ✅ en hausse |
| **flysaucers.com** | 280 / 0 / 37 | **210 / 0 / 21** | ⚠️ −70 actives sans aucune inactive = **pubs supprimées** ; −16 anciennes alors que la fenêtre avance → il coupe ses plus vieilles pubs. Rétrogradé 6/10 |
| lumizou.fr (concurrent FR ardoise) | 28 / 0 / 0 | 28 / 0 / 0 | toujours aucune pub > 1 mois → reste un concurrent récent, GO FR maintenu pour l'ardoise |
| cercleanimalier.com (concurrent FR lampe) | 46 / 11 / – | 46 / 11 / **26** | 26 pubs > 1 mois : il rentabilise en France → lampe à lancer **hors FR** (confirmé) |

**Collecte TrendTrack du 04/11** (session toujours connectée) : 1 115 boutiques (mêmes filtres, J-90 = 06/08), **41 nouvelles** par rapport au 03/11 (0 déjà vue dans l'historique), 56 sorties du filtre. Tri automatique → 5, tri manuel → **0** : mousse épilatoire (tryilvana), formule betterave (veliana.se), mascara-sérum + genouillère (getnemuvia, ratio < 1), kit de documents numériques (kitdocumentipsicologici), site sans produit (goldenlivingdaily). Les chiffres TrendTrack des candidats n'ont pas été rafraîchis depuis la veille. Données : scratchpad `early/tt-early-2026-11-04.json`, `tt-new-2026-11-04.json`.
- [ ] Sourcing / marge : l'utilisateur
- [ ] Analyse de marché complète (Étape 0.1) sur le produit choisi

## 7. Liens produits

Bibliothèque Meta d'une boutique : `https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL&media_type=all&search_type=keyword_unordered&q=<domaine>`

| # | Produit | Page produit |
|---|---|---|
| 1 | Lampe anti-odeurs OdorLock | https://trycalor.com/products/calor-blue-light-pet-odor-eliminator · recharges : https://trycalor.com/products/odorlock%E2%84%A2-bio-enzyme-refill-pack |
| 1 | Bouquet de tulipes lumineuses | https://blumiful.com/products/glowingtulip |
| 3 | Ardoise lumineuse LED | https://lekverk.no/products/lystavle-led-tegnetavle-med-12-fargepenner · Magnetverden : https://lekverk.no/products/lekverk-magnetverden |
| – | Mini-drone soucoupe (rétrogradé le 04/11) | https://flysaucers.com/products/saucers-mini-indoor-outdoor-drone |
| – | Wingmate (oiseau volant pour chat) | https://kittycollective.co/products/wingmate |
| – | Nettoyeur haute pression sans fil | https://pressureaus.com/products/pressureaus-cordless-pressure-washer |
| – | Cagoule polaire / bonnet 3-en-1 | https://heatwell.store/products/tundra-fleece-hood-face-mask · https://heatwell.store/products/snowfall-fleece-beanie-face-mask |
| – | JudgyJar (bocal à biscuits) | https://judgyjarco.store/products/the-judgyjar%E2%84%A2-original |
| – | Chaussettes de travail 12 h | https://tryworkproof.com/products/workproof%E2%84%A2-12-hour-comfort-socks |
| – | Livre sonore enfant | https://kiddospark.co/products/soundbook |
| – | Smart Snake | https://smartsnakegame.com/products/smart-snake |
| – | Console rétro / vidéoprojecteur | https://thepikseland.de/products/pikseland-retro-konsole · https://thepikseland.de/products/projektor-smart |
| – | Lampe de travail COB | https://voltalit.com/products/flashlight |
| – | Rénovateur de rayures carrosserie | https://scuffrestorept.com/products/scuffrestore |
| – | Verres correcteurs adhésifs | https://eagleflip.com/products/eagleflip |
| – | Pelle à neige électrique | https://braddockworks.com/products/cordless-snow-shovel |
| FR | Concurrents français | https://lumizou.fr (ardoise) · https://cercleanimalier.com (lampe AirPure) |

### Revérification du 05/11 (08h16, Bibliothèque Meta, country=ALL)
- **lekverk.no** : **160 / 0 / 86** (actives / inactives / actives de plus d'1 mois), identique au 03/11 et au 04/11. Stable, aucune pub supprimée.
- **lumizou.fr** (concurrent FR de l'ardoise) : **28 / 0 / 0**, identique. Toujours aucune pub de plus d'1 mois.
- Rappel : l'ardoise LED est hors périmètre de la recherche Early actuelle (boutique norvégienne, produit Seasonal Q4). Détail dans le fichier du lot 2, section « Revérification du 05/11 ».
