# TrendTrack v3 — table « filtre de l'écran → paramètre API » (relevée le 12/11/2026)

Source : enregistrement HAR fait par Raji le 12/11 vers 22h30 (clics dans l'explorateur Boutiques) + code public de l'appli (`/v3-assets/app-*.js`). Sert à rejouer par l'API toutes les combinaisons de filtres des coachs.

## Appel
`POST /api/v1/explorer/websites/search` depuis l'onglet app.trendtrack.io (cookies de la page), en-tête `x-trendtrack-workspace-slug: w-hamais-workspace-q1g5X66`.
Corps : `{workspaceId:'2e2c00c6-4ff6-4c01-8e59-5c2a0b6c495c', filters:{…}, sort:{field, direction}, limit:48, cursor}`. Total exact dans `total.value`.
Compteurs par valeur (pays, thèmes, applis, tranches) : `POST /api/v1/explorer/websites/facets` avec le même `filters` + `facetNames:['countryCodes'|'visitorCountryCodes'|'shopifyThemes'|'shopifyApps'|'activeAdsRanges'|'productRanges']`, `includeTotal:true`.

## Filtres de l'onglet Boutiques
| Filtre à l'écran | Paramètre API | Exemple |
|---|---|---|
| Niche (catégorie ou sous-niche) | `niches` = liste d'identifiants EN TEXTE | `niches:['1031','1032',…]` (table complète : `tt-v3-niches.json`) |
| Niche « Bébé & parentalité » | `nicheSubs` | `nicheSubs:['baby-parenting']` (pas d'identifiants) |
| Ads actives (min / max) | `minActiveAds` / `maxActiveAds` | `minActiveAds:60` |
| Croissance des ads | `activeAdsGrowthRules` | `{logic:'and', rules:[{direction:'increase'|'decrease', comparator:'atLeast', percent:20, window:7|30|90}]}` |
| Nombre de produits | `minProductsCount` / `maxProductsCount` | `minProductsCount:1, maxProductsCount:10` (⚠️ `minProducts` est ignoré) |
| Prix du best-seller | `minBestSellerPrice` / `maxBestSellerPrice` | tranches de l'écran : ≤ 30, 30-100, 100-200 |
| Date de création de la boutique | `createdAfter` / `createdBefore` (ISO) | `createdAfter:'2026-08-14T00:00:00.000Z'` |
| Pays de la boutique (origine) | `countryCodes` / `excludeCountryCodes` | `countryCodes:['US','GB','CA','AU']` |
| Pays des visiteurs | `visitorCountryCodes` / `excludedVisitorCountryCodes` | méthode 013 : US, GB, CA, AU, DE, FR, NL — **PAYS PAR PAYS, une requête par pays, jamais les 7 ensemble** (Raji, 13/11). Ce filtre ne garde que les boutiques dont TT mesure le trafic : ne jamais l'utiliser seul |
| Langue / devise | `languages` / `currencies` | `languages:['de']`, `currencies:['EUR']` |
| Applis Shopify | `shopifyApps` / `excludeShopifyApps` | identifiants : `GET /api/v1/explorer/technology-options/apps?search=<nom>` (ex. AutoDS `c620a83c-a1a3-4cbe-af25-947f20114a5e`, DSers `a9bea59d-af36-47b8-804e-2bd7fb2c8734`, CJ `0dd8cad8-5f2f-4b52-b151-deefd295f5e2`) ; peu détectées sur les boutiques récentes |
| Pixels | `pixels` / `excludePixels` | identifiants : `GET /api/v1/explorer/technology-options/pixels` |
| Thème | `shopifyThemes` | identifiants : facette `shopifyThemes` ou `technology-options/themes` |
| Nombre d'annonceurs (pages FB) | `minAdvertisersCount` / `maxAdvertisersCount` | |
| Visites mensuelles | `minMonthlyVisits` / `maxMonthlyVisits` | ✅ **depuis le 13/11 (ordre du user)** : `maxMonthlyVisits: 20000` en départ Early (méthode 013), mais on ne s'y fie pas — une boutique à 0 visite se regarde quand même ; jamais `minMonthlyVisits` |
| Croissance du trafic | `trafficGrowthRules` | ⛔ jamais (même raison) |
| Préréglages (Pépites, Top Scaling…) | `shopPreset` | `weekly-gems`, `top-scaling`, `highest-weekly-ad-count` |
| Vue saisonnière Q4 / Black Friday | `seasonalOperation:'bf'`, `seasonFrom`, `seasonTo`, `snapshotDate` | ⚠️ c'est la photo de l'an dernier (2025) : ne pas la laisser active pour l'Early |

Tris (`sort.field`) : `relevance`, `activeAds`, `spend`, `newest`, `productsCount`, `growth30d`.

## Les 16 grandes niches v3 (identifiants du parent ; sous-niches dans le JSON)
Fashion 3 · Arts & Hobbies 25, 742 · Automotive 132 · Beauty & Care 239 · Books & Education 274 · Business & Industrial 284 · Electronics & Tech 397 · Food & Drink 528 · Toys & Games 587, 1226 · Gifts & Events 638 · Health & Supplements 646 · Home & Garden 774 · Pet Supplies 1031 · Sports & Outdoors 1141 · Travel & Luggage 1237 · Other (divers) · Baby & Parenting = `nicheSubs:['baby-parenting']`.
⚠️ Cocher une catégorie à l'écran envoie le parent ET toutes ses sous-niches : prendre la liste complète de la catégorie dans `tt-v3-niches.json`, pas seulement l'identifiant du parent.

## Relevé par clics de Claude — 12/11/2026 22h45, vue « Aujourd'hui » (pas BFCM 2025)
Méthode : `page.route('**/api/v1/explorer/**')` + `postDataBuffer()` (le simple écouteur `request` voit des corps vides). Chaque filtre cliqué seul, page rechargée entre deux. Capture de l'écran des filtres : `tt-v3-filtres-ecran.png`.
L'adresse de la page reprend les filtres (ex. `?activeAds=50-&languages=de&niches=1031,…&tab=shops`) : on peut aussi ouvrir une combinaison à la main avec un lien.

| Filtre (bouton) | Choix cliqué | Corps API envoyé | Paramètre d'URL |
|---|---|---|---|
| Ads actives | 50+ | `minActiveAds:50` | `activeAds=50-` |
| Ads actives → « Moyenne » | 50+ | `minActiveAds:50, adsTimePeriod:'last7d'` | `shopAdsTimePeriod=7` |
| Annonceurs | 2 → 10 | `minAdvertisersCount:2, maxAdvertisersCount:10` | `advertisersCount=2-10` |
| Annonceurs → « Actives » | 2 → 10 | `+ advertisersCountMode:'active'` (aussi `inactive`) | `advertisersCountMode=active` |
| Date de création | 90 derniers jours | `createdAfter:'2026-08-15T00:00:00.000Z', createdBefore:'2026-11-12T23:59:59.999Z'` | `createdAfterPreset=last90Days` |
| Langue | Allemand | `languages:['de']` | `languages=de` |
| Croissance (Ads) | +20 % · 1 mois | `activeAdsGrowthRules:{logic:'and', rules:[{direction:'increase', comparator:'atLeast', percent:20, window:30}]}` | `activeAdsGrowthRules=and;increase:atLeast:20:30` |
| App Shopify | Kaching Bundles | `shopifyApps:['ad92f2cc-527e-4230-a3f9-87c30a6557eb']` | |
| Pixels | TikTok Pixel | `pixels:['fb3d434c-8fb6-5687-ab39-82c588bdbefa']` | |
| Origine | France | `countryCodes:['FR']` | `countries=FR` |
| Niche | Articles pour animaux | `niches:['1031','1032','1033','1035','1036','1038','1039','1040','1041','1042','1043','1044','1046','1047']` | `niches=1031,…` |
| Niche | Bébé et parentalité | `nicheSubs:['baby-parenting']` | `niche_subs=baby-parenting` |
| Devise | Euro | `currencies:['EUR']` | |
| Forfait Shopify | hors Plus | `shopifyPlan:'non-plus'` (aussi Plus, Headless) | |
| Look up | Jamais | `lookedUp:'no'` | |
| Réseaux sociaux | TikTok | `socialNetworks:['tiktok']` | |
| Thème Shopify | Shrine Pro | `shopifyThemes:['1ff41295-9a9b-4f7d-ab21-e2041b60a24e']` | |
| Trustpilot | 4 étoiles et plus | `minTrustpilotRating:4` | |
| Unités vendues | 100 → 1 k | `minUnitsSold:100, maxUnitsSold:1000` | |
| CA estimé | 3 k$ → 30 k$ | `minMonthlySales:3000, maxMonthlySales:30000` | |
| Produits (relevé HAR du user) | 10 → 50 / prix 30-100 $ | `minProductsCount`, `maxProductsCount`, `minBestSellerPrice`, `maxBestSellerPrice` | |

Vues prêtes à l'emploi (bandeau du haut) = `shopPreset` dans le corps, hors `filters` : Pépites de la semaine `weekly-gems` · Plus fortes croissances `top-scaling` · Leaders du marché et DTC `market-leader` · Pics publicitaires `highest-weekly-ad-count` · Pics de trafic `highest-monthly-traffic` · Market + Traffic = `mainVisitorCountryCodes` + `maxMonthlyVisits` + tri `monthlyVisits` (trafic : ne pas utiliser).

Tri (`sort.field`, direction `desc`) : Pertinence `relevance` · Pubs actives `activeAds` · Trafic `monthlyVisits` · Croissance du trafic 30 j `growth30d` · CA / unités `estSales` · Dépense / portée totale `spend` · Dépense / portée 14 j `reach14d` · Nombre de produits `productsCount` · Nombre de pages Meta `advertiserCount` · Date de création `newest`.

## Onglet Produits (`POST /api/v1/explorer/products/search`) — relevé par clics du 12/11 23h
Tri : `sort:{key:'active-ads'|'relevance'|'best-selling'|'newest'|'est-sales'|'ad-pressure'|'spend'|'spend-14d', direction:'desc'}` (⚠️ `key`, pas `field`) ; pagination `pagination.nextCursor` + `hasMore` ; chaque produit porte `shop` (domaine, `createdAt`, `productsCount`), `weeks` (pubs actives par semaine), `publishedAt`, `activeAds`, `totalAds`.
`priceUsd:{max:30}` (Prix) · `estSales:{min,max}` (CA estimé) · `unitsSold:{min,max}` · `sellingCountries:{basis:'adCount', include:['US','GB','CA','AU']}` (Pays de vente, base « pubs actives » ; autre base = dépense et portée) · `published:{from:'AAAA-MM-JJ', to}` (Date de lancement du produit) · `subscription:'one-time'` · `rankRange:{max:50}` (rang best-seller) · `reviews:{rating:{min:5}}` · `adSpend:{max:100}` · `activeAds:{max:20}` · `reach:{max:100000}` · `partnership:true` · `adShare:{max:5}` · `spendShare:{max:5}`. Non relevé : Ads lancées.
Autres onglets (Ads, Annonceurs, E-mails, Landing pages) : liste des filtres vue, paramètres non relevés (inutiles pour la méthode des coachs).
