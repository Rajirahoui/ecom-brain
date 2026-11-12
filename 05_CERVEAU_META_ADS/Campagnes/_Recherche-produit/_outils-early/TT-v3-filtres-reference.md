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
| Pays des visiteurs | `visitorCountryCodes` / `excludedVisitorCountryCodes` | (trafic : ne pas s'en servir) |
| Langue / devise | `languages` / `currencies` | `languages:['de']`, `currencies:['EUR']` |
| Applis Shopify | `shopifyApps` / `excludeShopifyApps` | identifiants : `GET /api/v1/explorer/technology-options/apps` |
| Pixels | `pixels` / `excludePixels` | identifiants : `GET /api/v1/explorer/technology-options/pixels` |
| Thème | `shopifyThemes` | identifiants : facette `shopifyThemes` ou `technology-options/themes` |
| Nombre d'annonceurs (pages FB) | `minAdvertisersCount` / `maxAdvertisersCount` | |
| Visites mensuelles | `minMonthlyVisits` / `maxMonthlyVisits` | ⛔ jamais (le user ne fait pas confiance au trafic TT) |
| Croissance du trafic | `trafficGrowthRules` | ⛔ jamais (même raison) |
| Préréglages (Pépites, Top Scaling…) | `shopPreset` | `weekly-gems`, `top-scaling`, `highest-weekly-ad-count` |
| Vue saisonnière Q4 / Black Friday | `seasonalOperation:'bf'`, `seasonFrom`, `seasonTo`, `snapshotDate` | ⚠️ c'est la photo de l'an dernier (2025) : ne pas la laisser active pour l'Early |

Tris (`sort.field`) : `relevance`, `activeAds`, `spend`, `newest`, `productsCount`, `growth30d`.

## Les 16 grandes niches v3 (identifiants du parent ; sous-niches dans le JSON)
Fashion 3 · Arts & Hobbies 25, 742 · Automotive 132 · Beauty & Care 239 · Books & Education 274 · Business & Industrial 284 · Electronics & Tech 397 · Food & Drink 528 · Toys & Games 587, 1226 · Gifts & Events 638 · Health & Supplements 646 · Home & Garden 774 · Pet Supplies 1031 · Sports & Outdoors 1141 · Travel & Luggage 1237 · Other (divers) · Baby & Parenting = `nicheSubs:['baby-parenting']`.
⚠️ Cocher une catégorie à l'écran envoie le parent ET toutes ses sous-niches : prendre la liste complète de la catégorie dans `tt-v3-niches.json`, pas seulement l'identifiant du parent.
