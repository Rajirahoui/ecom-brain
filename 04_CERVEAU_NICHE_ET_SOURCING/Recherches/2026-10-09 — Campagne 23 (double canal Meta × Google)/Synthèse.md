---
campagne: 23
date: 2026-10-09
methode: double canal Meta × Google
statut: passe 1 faite, instruction en attente
credits_trendtrack: ~1 600 (25 563 → ~23 950)
---

# Campagne 23 : double canal Meta × Google

Lié : [[00_Cerveau NICHE]]

## Méthode (validée par Raji le 2026-10-09)

Google Ads prioritaire, mais le vivier vient des boutiques qui gagnent sur Meta. Un gagnant Meta ne passe que s'il achète AUSSI Google en France, en générique, depuis longtemps. Tri anti-plancher : compatibilité et récurrence en priorité.

1. **Filet** : `POST /v1/shops/query` avec `mainMarketCountries:["FR"]`, `minActiveAds:20` (Meta, last30d), `pixelIds:[Google Ads Pixel 39a7e7bf-e2eb-59e4-8794-340080ea3d69]`, visites 15 000-400 000, 1-80 produits, catégories 774, 742, 397, 1141, 132, 1031, 284, 1226, 646. **208 boutiques**, 4 crédits par résultat. Le pixel Google Ads comme filtre est nouveau : il élimine d'office les boutiques Meta pures.
2. **Test Google** : `POST /v1/google-ads/query` `{search:[domaine], status:"active", audienceCountries:{include:["FR"]}, sortBy:"longestRunning"}`, 1 crédit par annonce. Lire la répartition Search/Shopping et la **durée médiane**. ⚠ `search` n'est pas exact : filtrer les lignes sur `advertiser.domain`, le `pagination.total` est faux quand le nom est générique (maison-orbaal 14 961, dexter-et-mango 103 401).
3. **Catalogue** : `/products.json` public, gratuit.
4. **Tête FR** : Ubersuggest locId 2250, sans accents.

Pas de Playwright ce jour (extension absente du Chrome) : l'API publique remplace les routes internes gratuites, pour ~1 crédit par annonce.

## Profils Google mesurés (France, annonces actives)

| Boutique | Marché | Annonces FR | Médiane | Lecture |
|---|---|---|---|---|
| cellsius-shop.com | coussin orthopédique, couette fraîche | 1 285 | 689 j | Search 43/49, modèle prouvé |
| finoptim.eu | insert cheminée | 40 | 1 066 j | niche déjà tuée (kill-list) |
| dexter-et-mango.fr | soins et compléments chien | ~31 | 982 j | compléments, hors drop |
| puppy-safe.fr | collier anti-aboiement, GPS sans abonnement | 41 | 826 j | **piste** |
| lepetitdormeur.fr | coussin de voyage enfant | 12 | 693 j | petit compteur |
| santepied.com | soin des pieds | 10 | 640 j | podologie, cosmétique |
| tomsgates.com | chatière bois (NL) | 13 | 596 j | **piste**, porte compatibilité |
| tchao-tchao.com | aménagement coffre van | 23 | 549 j | sur-mesure, interdit en drop |
| mychillow.fr | oreiller soie | 27 | 473 j | oreiller déjà tué |
| pureva.com | filtre robinet | 15 | 401 j | rejeté c6 (Brita) |
| mrfluffyfriend.fr | panier chien | 62 | 320 j | lit chien tué (9 900) |
| lunex, miroclean, betteromevia, ucly | divers | 8-30 | 0-4 j | Meta pur, churn Google |

## Têtes mesurées (Ubersuggest FR)

| Tête | Volume | SD | Intention | Verdict |
|---|---|---|---|---|
| `collier anti aboiement` | 22 200 stable (18 100-27 100) | 32 | Transactional | ✔ volume · G8 à construire |
| `chatiere` | 18 100 (12 100-22 200) | 67 | non renvoyée | ✔ volume · SD haute |
| `nettoyeur vapeur` | 74 000 | 37 | Transactional | plancher Kärcher/Lidl à relever |
| `collier gps chien` | 6 600 | 14 | Transactional | ✖ sous 15 000 (satellite) |
| `coussin coccyx` | 3 600 | 14 | Transactional | ✖ sous 15 000 |
| `coussin orthopedique` | 260 | 15 | Transactional | ✖ |
| `couette rafraichissante` | 140 | 20 | Transactional | ✖ saisonnier |

**Leçon** : cellsius tient 1 285 annonces sur 689 j sans aucune tête au-dessus de 3 600. Un gros compteur Google peut vivre d'une grappe de petites requêtes : il prouve que le canal paie, pas qu'une tête unique existe. La règle du mot-clé unique (protocole § 2 ter) le tue côté Ads.

## Reste à instruire

1. **Collier anti-aboiement** : plancher Amazon FR, panier réalisable ≥ 100 € (pack anti-aboiement + dressage + GPS ?), Trends, SERP top 3, AliExpress.
2. **Chatière** : intention, qui tient la SERP (SD 67), part chatière électronique (SureFlap fixe le prix ?), tomsgates en arbitrage NL vers FR.
3. **Nettoyeur vapeur** : plancher en premier, probablement mort.

---

## Passe 2 : méthode Meta de la formation Qamar (demande de Raji, 2026-10-09)

Leçons brutes relues : 010, 011, 012 (en entier), 013, 014, 015, 017, 139, 150 (passages). En Q4, la leçon 017 prime : Trending Ads par mot-clé de texte d'annonce, lancement fin octobre ou début novembre, jamais après mi-novembre [017 00:56].

| Passe | Réglage formation | Réglage API | Résultat |
|---|---|---|---|
| A Trending Shops [012 07:02] | 10-300 K visites, ≥ 50 ads moy. 7 j, ≤ 8 produits, création < 6 mois-1 an, origine US/CA/AU/UK/FR/DE | identique | 211 boutiques |
| B Trending Ads [012 15:13] | pub 1-3 mois, Shopify, spend 500-2 000 €/j, UK/DE/FR, boutique < 1 an | spend **cumulé ≥ 10 000 €** (l'API refuse le spend par jour), page FB < 1 an | 148 pubs |
| C Sous les radars [150 03:21] | < 10 K visites, > 80-100 ads, 3 derniers mois | identique, ≤ 15 produits | 333 boutiques |
| D Q4 [017 08:50] | 6 mois, Shopify, boutique 50 ads moy. 7 j, mot-clé Ad copy un à un | montessori, toy, gift, presents, winter, cold, kids, pubs EU | 7 × 50 pubs |

Tri : exclusions fermes (cosmétique, compléments, ingérés, mode femme, bijoux à visuel féminin), gate halal, red flags formation (trafic PH/PK/IN, ads coupées, preuve > 6 mois, produit culturellement local).

### Niches Meta qui passent la preuve « partie de zéro »

| Niche | Preuve | Décollage | Ads (8 sem.) | Pays | Prix | Tête Google FR |
|---|---|---|---|---|---|---|
| Anti-ronflement / apnée | trysleepease.co | mai 2026 | 785 → 674 | US 94 | 299 $ + patchs 49 $ | `anti ronflement` 6 600 ✖ |
| Couette 2-en-1 housse intégrée (Q4 cocooning) | cozily-shop.com + pleene.com | juil.-août 2026 | 290 → 541 | GB 70 | 79,99 £ | 140 ✖ |
| Montessori (Q4 jouet) | storekyloe, ukkienest, kinderschat, montessoriparadise (sous radars) | juil.-août 2026 | 68 → 527 | GB, NL, US | 20-50 € | `jouet montessori` 2 400 ✖ |
| Microscope enfant (Q4 cadeau) | kideo.ch | mai 2026 | 131 → 303 | FR 30 ⚠ déjà en France | à relever | non mesurable ✖ |
| Conservation sous vide | getfreshreserve.co.uk (sous radars) | sept. 2026 | 241 → 308 | GB | 33-75 £ | `boite sous vide` 1 600 ✖ |
| Collier apaisant chien | trybiopaw.com | août 2026 | 24 → 144 | US 91 | 30 $ | à mesurer |

### Écartées, avec la règle

- tiltago (planche de jeu motorisée 613 $) : électronique propriétaire, pas de drop.
- tinycraft (kits mécaniques bois 130-245 €) : `puzzle 3d bois adulte` déjà dans la kill-list.
- truesafety (détecteur CO) : produit culturellement local, cas du détecteur de gaz cité en formation.
- calmicollar (PH/PK), exploreressentials (IN 71 %) : red flag trafic.
- curosleep, northpeakgear, secretsmagicshow : ads coupées à 0.
- trysaphire (pipi au lit), monremi, hydrouk, primedrum : boutiques de 2023-2025, preuve périmée.

### Constat

Toutes les niches Meta prouvées tombent sous 15 000 sur leur tête Google : c'est la règle de la formation (« un concurrent Meta n'est pas un concurrent Google ») et le protocole § 2 ter. Pour passer sur Google, il faut la manœuvre « Meta → tête Google » : le marché prouvé sur Meta, la tête éduquée cherchée à côté.

## Passe 3 : marchés Meta → bibliothèque Google Ads FR (TrendTrack)

`POST /v1/google-ads/query` par catégorie Google (`categoryIds`), `audienceCountries FR`, Shopping + Search actives, `minDaysRunning 90`, tri reach. Catégories : 680 sommeil, 777 chambre, 1231 jouets éducatifs, 1233 jouets extérieur, 828 petit électroménager, 818 rangement, 1041 chiens, 1035 soins animaux.

- **Chambre, rangement, jouets, cuisine, animaux** : la SERP payante appartient aux enseignes et aux marques (vente-unique, camif, IKEA, joueclub, oxybul, zooplus, animalis, delonghi, klarstein). Pas de place niche.
- **Sommeil** : seule catégorie tenue par des spécialistes, tous en Shopping sur plus de 800 j : slome.fr (501 annonces, médiane 1 158 j), morphee.co, monoreilleretmoi, myluminette, reveiletvous.com, dryly.com, noctea.

| Tête sommeil | Volume FR | Profil | Verdict |
|---|---|---|---|
| `bouchon oreille` | 18 100 plat | Transactional | ✖ G8 : panier 5-35 €, pas d'offre à 100 € |
| `simulateur d aube` | 3 600 (pic 12 100 en déc.) | Commercial | ✖ volume, saisonnier |
| `luminotherapie` | 3 600 (pic 9 900 en nov.) | non renvoyé | ✖ |
| `reveil lumiere` | 1 600 | non renvoyé | ✖ |
| `lampe luminotherapie` | 1 300 | non renvoyé | ✖ |

**Bilan campagne 23** : la manœuvre Meta → Google ne trouve aucune tête ≥ 15 000 vendable à ≥ 100 € dans les marchés prouvés sur Meta ce mois-ci. Les deux seules têtes Google encore ouvertes viennent de la passe 1 : `collier anti aboiement` 22 200 et `chatiere` 18 100.

## Passe 4 : balayage Google FR de 70 sous-catégories × Meta (demande de Raji « cherche d'autres niches sur TrendTrack »)

`google-ads/query` par catégorie, FR, Shopping + Search actives, **≥ 180 j de diffusion**, 25 annonces par catégorie (~1 750 crédits). 775 annonceurs, dont 652 hors enseignes, dont **247 qui tournent aussi sur Meta** (≥ 30 pubs hors Google). Liste brute : `_donnees/google_fr_balayage/`.

| Marché | Double canal (Meta / Google, médiane) | Tête FR | Verdict |
|---|---|---|---|
| **Défroisseur vapeur** | steam-one.com (41 / 21, 414 j) ; nettoyeur vapeur prouvé Meta par monflotty | `defroisseur vapeur` **49 500** (27 100-90 500), SD 63 | ✔ volume · panier ≥ 100 € seulement sur pied · plancher Rowenta/Philips/Amazon à relever |
| Cache climatiseur / PAC | decoclim.fr (123 / 122, 869 j) | `cache climatiseur exterieur` 8 100 (pic été 12 100) | ✖ volume |
| Pressothérapie | pulsio.eu (512 / 72, 339 j) | `pressotherapie` 5 400 | ✖ volume |
| Triangle Pikler / Montessori escalade | goodevas.fr (440 / 33, 409 j) | `triangle de pikler` 1 300, Informational | ✖ |
| Couette lavable | zelesta.fr (124 / 30, 568 j) + cozily/pleene sur Meta | `couette lavable` 170 | ✖ |

Autres doubles canaux vus et non retenus : marques (burga, ruggable, aarke, devialet, tefal, newbalance), enseignes, kill-list (pistolet de massage, chaise de bureau, télescope, caméra de chasse, étendoir), compléments et alimentaire animal (caats, justrussel, edgardcooper).

## Passe 5 : animaux (chat, chien) et cosmétique (demande de Raji)

Passes Meta de la formation restreintes aux catégories 1031 (animaux) et 239 (beauté) : A (5-300 K visites, ≥ 50 ads, ≤ 30 produits, < 1 an) et C (sous les radars). Animaux 39 + 19 boutiques, beauté 200 + 181. Google FR ≥ 180 j sur 14 sous-catégories animaux et beauté.

**Cadrage appliqué** : la formation écarte la cosmétique (« tout ce qui s'applique sur la peau, j'évite » [015 39:14]) et le gate halal exclut toute femme sur les visuels ; la beauté a donc été lue côté homme et appareils. Le chat recoupe Chateliers (arbre à chat) : un produit chat se lit d'abord comme extension de ce store.

| Marché | Preuve Meta (partie de zéro 2026) | Google FR | Tête FR | Verdict |
|---|---|---|---|---|
| **Harnais chien (anti-traction)** | plattypaws.com (FR, 145 ads), canelio.fr (FR, sous radars), katlyma.com (IT, 243), shophaleandhound (US) | enseignes (zooplus, animalis) + nichés puppy-safe, jokidog | `harnais chien` **27 100 plat**, SD 24 · `harnais anti traction chien` 8 100 | ✔ volume · G8 : harnais 35-50 €, panier ≥ 100 € à construire |
| Griffoir chat | lien Chateliers | — | `griffoir chat` 14 800 | ✖ juste sous 15 000 · extension Chateliers possible |
| Jouet chat interactif (oiseau volant) | kittycollective.co (sous radars, 216 ads) | — | 1 600 | ✖ |
| Casque laser anti-chute | apexfollix.com (ES/MX, 599-799 €) | nichés capillaires minuscules | `casque laser cheveux` 170 | ✖ |
| Haltères réglables | magic.fit (US, 599 $) | — | 480 | ✖ |

Écartés : compléments et friandises (happywags, pupdose, pawsylabs, doggysupps, mellow-paws, trypups), pierre anti-aboiement (onypets : promesse non vraie, gate), soins visage et corps féminins (95 % de la passe beauté), shampoing antipelliculaire kapil-hair (formule cosmétique, exclusion formation).

**Synthèse chien** : deux têtes Google ≥ 15 000 dans le même univers : `harnais chien` 27 100 et `collier anti aboiement` 22 200 (passe 1, puppy-safe 826 j). Une marque « promenade et éducation du chien » peut porter les deux, et le pack harnais + laisse + collier est la voie vers un panier ≥ 100 €.

## Passe 6 : autres univers + arbitrage US/UK/DE (demande de Raji « chercher encore »)

Passe A de la formation par univers (5-300 K visites, ≥ 50 ads moy. 7 j, ≤ 30 produits, < 1 an) : bébé 8, auto 19, maison 112, sport-loisirs 50, électronique 46 boutiques. Arbitrage : marché principal US/GB/DE, FR exclu des marchés, pixel Google Ads, 20-300 K visites, ≥ 50 ads : 1 089 boutiques (80 lues).

| Marché | Preuve | Tête FR | Verdict |
|---|---|---|---|
| **Litière automatique (chat)** | petpivot.com (US, 262 K visites, 471 ads Meta, pixel Google, AutoScooper 50-400 $) | `litiere automatique` **22 200** (18 100-27 100), Transactional, SD 27 · `litiere autonettoyante` 8 100 | ✔ volume · ✔ panier natif 150-500 € · à relever : poids et volume colis, marques usine en direct (PETKIT, Catlink), plancher Amazon FR · recoupe Chateliers (extension ou store propre à trancher) |
| Planche à découper (anti-microplastiques) | doughdissolve.com (US, 90 ads, bundle 179 $) ; exemple de la leçon 012 [13:30] | `planche a decouper` **18 100** (pic 33 100 en déc.) · `planche a decouper titane` 590 | ✔ volume · G8 : planche 30-60 €, panier ≥ 100 € à construire · plancher IKEA |
| Range-bûches | birdiesgardenproducts.com (US) | 5 400 | ✖ |
| Piège à moustique | trybravion.com | 12 100, Informational, saisonnier été | ✖ |
| Anti-étouffement | lifevac.net | 480 | ✖ |

Écartés : littlelifely (matelas bébé 699 $, lourd), sedgeia (sexuel), velt-ro (gaine femme), renovia/absorbmore/marleybones (compléments), kaeltebringer.de (pose de clim, service), getlockd (OBD, marché AU).

## Passe 7 : arbitrage US/UK/DE, pages 80-480 (224 boutiques hors mode, beauté, alimentaire)

Le pool confirme le marché **chat équipé** côté US : petpivot.com (litière AutoScooper), catgenie.com (litière autolavante, 74 K visites), houndsy.com (distributeur de croquettes), zeromouse.com (chatière à IA anti-proie), whisko.co (accessoires litière).

| Tête FR | Volume | Verdict |
|---|---|---|
| `litiere automatique` | 22 200 | ✔ tête unique Ads (passe 6) |
| `distributeur croquettes chat` | 9 900 stable, Commercial | grappe (collection) |
| `chatiere electronique` | 5 400 stable | grappe (collection) |
| `litiere autonettoyante` | 8 100 | grappe (variante de tête) |
| `ethylotest electronique` | 4 400 | ✖ |
| `oreiller de voyage` | 2 900 | ✖ |
| `mangeoire oiseau camera` | 880 (pic 2 900 en déc.) | ✖ |

**Concept qui en sort : « le chat équipé »**. Une tête Ads unique (`litiere automatique` 22 200) et une grappe pour les collections et le SEO (distributeur 9 900, chatière électronique 5 400, autonettoyante 8 100), soit la forme exacte de la règle du mot-clé unique (protocole § 2 ter). Panier natif 100-500 €. Recoupe Chateliers : extension ou store propre à trancher.

## Passe 8 : fin du pool d'arbitrage (pages 480-1 089, 307 boutiques hors mode, beauté, alimentaire, jeux, art)

Familles récurrentes : chat (boxiecat, shopcatbox, stimulicat, cuddlesmeow, kneadcats), sommeil (zquiet, snorelessnow, ostrichpillow, plutopillow), chien en voiture (ruffliners, trypawpystuff), eau (thewatermachine, wisewell), compléments (la moitié du pool, exclus).

| Tête FR | Volume | Verdict |
|---|---|---|
| `projecteur ciel etoile` (Q4, leçon 017) | 3 600 (pic 5 400) | ✖ |
| `projecteur galaxie` | 1 300 | ✖ |
| `thermometre cuisine` | 4 400 | ✖ |
| `bac a litiere` | 2 400, Informational | ✖ |
| `protection coffre chien` | 880 | ✖ |

**Rendement décroissant** : sur ~1 300 boutiques lues dans les passes 6 à 8, une seule tête nouvelle ≥ 15 000 avec un panier natif ≥ 100 € (`litiere automatique`). Le pool d'arbitrage avec pixel Google est épuisé.

## Passe 9 : suivi des ventes TrendTrack (unités vendues sur 30 j)

Raji (10/10) : « j'ai l'impression que tu passes par Ubersuggest et pas par TrendTrack ». Mise au point : la découverte des passes 1-8 vient entièrement de TrendTrack ; Ubersuggest ne sert qu'au volume de la tête FR (étape 2 du protocole), que TrendTrack ne donne pas. Le suivi des ventes n'avait pas encore servi : `shops/query` avec `minUnitsSold` et `sortBy:"unitsSold"` (champ `sales.unitsSold`, `sales.estMonthlySales` en USD). FR main : 482 boutiques ≥ 200 unités ; US/GB/DE sans FR : 3 165 boutiques ≥ 500 unités.

| Marché | Vendeur (unités / 30 j) | Tête FR | Lecture |
|---|---|---|---|
| **Harnais anti-traction chien** | dogshood.com **78 522** (2,1 M$) ; mongrosmatou.com (FR, harnais chat) 5 034 | `harnais chien` 27 100 | ✔ confirmé par les ventes |
| Couette 2-en-1 / rafraîchissante | lunex-officiel.com (FR) 8 600 (677 K$) | 140 | demande créée par Meta, pas de recherche |
| Filtre de douche | ecovia-france.com (FR) **33 287** (842 K$) | `filtre de douche` 590 | idem : vend en masse sans recherche Google |
| Feuilles de lessive (récurrence) | earthbreeze 166 050, purepathshop 153 395 | 1 300 | idem |
| Tournevis électrique / précision | toolsons.com 60 150 (263-477 $) | 9 900 | ✖ volume |
| Réglette LED à détecteur | lumic.fr (FR) 3 350 | 20 | ✖ |

**Ce que les ventes apprennent** : les plus gros vendeurs FR du moment (filtre de douche 33 K unités, couette 2-en-1, drainant) vivent d'une demande que Meta crée et que personne ne tape dans Google. Pour un lancement Google, l'intersection « ça se vend » × « ça se cherche » reste étroite : harnais chien, litière automatique.

## Passe 10 : ventes chat et bébé (Raji, 10/10 : pas de chien ; bébé, chat ; on vise les femmes)

Cadre posé par Raji : univers chien écarté, préférence bébé et chat, acheteuse = femme. Le gate images reste : visuels produit, bébé ou chat, aucune femme à l'image. Suivi des ventes TrendTrack, chat (1040, 1031) et bébé (996, 997, 1002, 1226), FR main ≥ 100 unités et US/GB/DE sans FR ≥ 500 unités.

| Marché | Vendeurs (unités / 30 j) | Tête FR | Verdict |
|---|---|---|---|
| Jouet d'éveil chat | stimulicat.com 37 200 (Instinct Basket 79,95 $) ; cattasaurus.com 7 200 (tunnels 109-178 $) | `jouet pour chat` 14 800 (pic 27 100 en déc.) · `tunnel chat` 1 900 | limite 15 000 · panier 80 € · collection du chat équipé |
| Store occultant chambre bébé | sleepoutcurtains.com 5 700 (179-379 $), haloblinds.com 3 000 | `store occultant` 12 100 Navigational, pic été · `rideau occultant bebe` 110 | ✖ |
| Veilleuse oiseau | theglowbird.com 30 000 | — | ✖ kill-list (veilleuse bébé) |
| Jouets sensoriels, peluches, biberon anti-colique | blumibaby 25 700, thesnugglepals 4 200, babybliss 6 100 | non mesuré, panier 40-90 € | ✖ G8 |
| Mobilier Montessori, berceau, poussette | piccalio, snuz, guavafamily | — | ✖ lourd ou cododo tué |

**L'univers chat se confirme comme le seul qui tienne les quatre conditions** (préférence de Raji, cible femme, recherche FR, panier ≥ 100 €) : tête Ads `litiere automatique` 22 200 ; collections `jouet pour chat` 14 800, `griffoir chat` 14 800, `distributeur croquettes chat` 9 900, `litiere autonettoyante` 8 100, `chatiere electronique` 5 400. Le bébé ne sort aucune tête ≥ 15 000 vendable à 100 €.

## Passe 11 : ventes maison à cible féminine (cuisine, rangement, bain, linge, ménage, déco, luminaire)

Suivi des ventes sur 12 sous-catégories maison : FR main ≥ 150 unités (144 boutiques), US/GB/DE sans FR ≥ 1 000 unités (572).

| Marché | Vendeur (unités / 30 j) | Tête FR | Verdict |
|---|---|---|---|
| Fleurs artificielles en soie | bloominggood.fr (FR, 334 ads, bouquets 149-179 €) | `fleurs artificielles` 14 800 · `bouquet fleurs artificielles` 1 000 | ✖ même motif que `plante artificielle` (kill-list) : sous 15 000 et plancher Action/Gifi |
| Appliques murales sans fil | pridola.co 20 900 | 4 400 | ✖ |
| Plaid polaire / poncho | thefleececompany.com 175 400 | `plaid polaire` 2 900, pic nov. 9 900 | ✖ |
| Éplucheur en coffret | mon-epluche-legumes.fr (FR) 1 700 | 1 300 | ✖ |
| Oreiller cervical | callixe, doreveluxury | — | ✖ kill-list (oreiller ergonomique) |

**Bilan après 11 passes, dans le cadre de Raji (pas de chien, bébé ou chat, acheteuse femme, aucune femme à l'image)** : un seul univers tient volume FR ≥ 15 000 + panier ≥ 100 € + preuve de ventes : **le chat équipé** (`litiere automatique` 22 200).

## Passe 12 : intérieur, jardinage, animalerie hors chien (Raji, 10/10)

Suivi des ventes TrendTrack, FR main ≥ 100 unités et US/GB/DE sans FR ≥ 1 000 unités : jardin (833-841) 16 + 76, intérieur (789-803) 50 + 176, animaux hors chien (1039-1047) 17 + 83 boutiques.

| Marché | Preuve TrendTrack | Tête FR | Verdict |
|---|---|---|---|
| **Pouf (salon, enfant)** | bloon-paris.fr (FR) : 446 ads Meta **et** 12 annonces Google FR actives, médiane **848 j** (Search 9, Shopping 3) | `pouf` **49 500** Transactional, SD 22 (pic nov. 74 000) · `pouf poire` 12 100 Informational · `pouf geant` 2 900 · `pouf enfant` 0 (trou de données) | ⚠ SERP tenue par les enseignes (Atmosphera 2e, IKEA 4e, Sklum, BUT, Sweeek, La Redoute, Miliboo), aucun spécialiste au top 3 (erreur 10) ; plancher IKEA repose-pied ; meuble = coefficient (mémoire meuble). Probablement mort, à confirmer au plancher |
| Canapé de jeu enfant | myfunzy.fr (FR, 773 ads Meta, 549-949 €) ; 0 annonce Google FR | `canape enfant` / `canape pour enfant` 0 (trou de données) | Meta pur |
| Boîte aux lettres design | adoorn.com 16 000 unités | `boite aux lettres` 90 500 **Navigational** (La Poste) · `boite aux lettres design` 720 | ✖ intention |
| Oya (arrosage) | pepinplantcare.com (FR, 131 ads Meta, 9 Google FR) | `oya` 27 100 **Informational** · `oya arrosage` 1 000 | ✖ intention |
| Potager surélevé | cedarplanters.com 11 500 (1 695-2 245 $) | 3 600, pic printemps | ✖ volume, lourd |
| Pierre flexible murale | walleu.com | 140 | ✖ |
| Chat (soin griffes, apaisant) | pounceco, felinefriends, kitastic, therapetmd | non mesuré, panier 15-60 € | ✖ G8 |

**Note de méthode** : quand Ubersuggest rend 0 sur une requête plausible (`canape enfant`, `pouf enfant`), c'est un trou de données, pas une absence. Le contrôle TrendTrack (le vendeur achète-t-il Google FR, et depuis combien de temps ?) tranche à sa place.

## Passe 13 : nouveaux annonceurs Google FR (annonces publiées depuis le 01/06, ≥ 30 j, maison, jardin, chat)

20 catégories, dédoublonnage contre les 3 401 domaines déjà vus dans la campagne : 233 annonceurs neufs, presque tous marques, enseignes, sur-mesure ou mobilier. Seuls marchés neufs contrôlés : `paillasson` 27 100 **Informational**, panier 10-40 € (tapisdentree.fr) ✖ ; accessoires chat 16-31 € (mondechat.com) ✖ G8 ; tapis de bain diatomite (moon-stone.co) ✖ kill-list tapis de bain. Repéré pour Chateliers, pas comme niche : feli-nature.com, arbres à chat en bois, 30 annonces Google FR.

## Passe 14 : Q4 « cadeaux pour elle » (leçon 017, Ad copy un mot à la fois)

Mots : gift for her, gift for mom, gift for mum, cosy, idée cadeau, cocooning (+ cadeau pour elle, cadeau maman, cadeau femme : 0 ou erreur). 44 annonceurs jamais vus ; mode, lingerie, bijoux sur femme écartés (gate, kill-list).

| Marché | Preuve | Tête FR | Verdict |
|---|---|---|---|
| Book nook (scène miniature entre les livres) | diy-booknookkit.com (pub FR, 76 j) | `book nook` 90 500, creux été 33 100, pic déc. 246 000 | ✖ même double motif que `puzzle 3d bois adulte` (kill-list) : profil V7 (creux = 13 % du pic) et Robotime/Rolife usine en direct |
| Diamond painting (ornements de Noël) | comfybear.co.uk (557 ads) | 49 500 **Informational** | ✖ intention, panier, famille de `peinture par numéros` (kill-list) |
| Ceinture chauffante règles | brittrove.com, mellorelief.com | 1 300 | ✖ |
| Branche lumineuse | belle-surprise.com (FR) | 390 | ✖ |
