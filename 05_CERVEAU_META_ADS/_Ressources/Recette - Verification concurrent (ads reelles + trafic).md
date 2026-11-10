# Recette — Vérification concurrent : ads réelles + trafic

> Recette exécutable (session 2026-07-21, éprouvée sur 116 boutiques). Contexte navigateur : serveur MCP `playwright-meta` (profil `pw-meta-profile`, connecté à Facebook, Google et TrendTrack). Concepts liés : [[preuve-concurrent-part-de-zero]], [[meta-ads-library-recherche]], [[trendtrack]].

## 1. Compter les ads d'un produit précis (bibliothèque Meta)

Depuis un onglet `facebook.com` (same-origin obligatoire), une seule fenêtre nommée réutilisée (36 onglets sans nom = crash) :

```js
async function probe(q, extra) {
  const url = 'https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL'
    + '&media_type=all&search_type=keyword_unordered&q=' + encodeURIComponent(q) + (extra || '');
  W = window.open(url, 'probeWin');           // fenêtre nommée réutilisable
  // poll W.document.body.innerText jusqu'à « X résultats »
}
// Nombre d'ads actives sur LE produit :   probe('vitivie.com/products/tracker-gps')
// Dont plus d'un mois (ancienneté) :      probe('…', '&start_date[min]&start_date[max]=2026-06-21')
```

- **Toujours chercher l'URL de la page produit**, pas le domaine : le domaine compte les ads de la page entière, l'URL compte celles qui vendent CE produit (cas Vitivie : domaine 180+, antivol 0, tracker 180).
- Si la recherche par URL renvoie 0 alors que la page a des ads : ouvrir la page d'ads de l'annonceur et décoder les liens sortants `l.facebook.com/l.php?u=…` des cartes pour lire la destination réelle (cas RideCom).
- Dates de lancement : lire les mentions « Début de diffusion le … » dans `body.innerText`.
- Rate limit : espacer les rafales, Meta bloque les pages annonceurs après ~30 requêtes rapprochées.

## 2. Trafic SimilarWeb (exigence des coachs)

L'extension SimilarWeb installée dans le profil expose ses données par message interne. Depuis l'onglet `chrome-extension://hoklmmgfnpapgjgcpechhaamimifchmp/panel/panel.html` :

```js
chrome.runtime.sendMessage({action: 'fetchData', domain: 'vitivie.com'}, cb)
// cb → {data: {Engagments: {Visits}, EstimatedMonthlyVisits (12 mois), TopCountryShares, IsSmall}}
```

- `EstimatedMonthlyVisits` donne la courbe 12 mois → appliquer la règle du décollage ([[preuve-concurrent-part-de-zero]]).
- `IsSmall: true` / visites nulles = site sous les seuils des panels (pas forcément mort : croiser avec les ads actives).
- NB : TrendTrack affiche exactement ces chiffres (données SimilarWeb revendues) — l'un ou l'autre convient.

## 3. Collecte de masse TrendTrack (API interne)

Depuis un onglet `app.trendtrack.io` connecté :

```js
fetch('/api/shops/trending', {method: 'POST', headers: {'content-type': 'application/json'},
  body: JSON.stringify({workspaceId: 'f27e9698-df13-4da0-a9aa-1e46ff9449fc',
    searchParams: {minTraffic: 10000, maxTraffic: 300000, maxProducts: 8, minAds: 40,
      market: {US: 'main'}, minDate: '2026-01-01', page: 1}})})
// → rows[] : domain, created, traffic_number, traffic_historic, fb_ad_number,
//   mean_ads_7d, best_sellers, geography, revenue, eu_reach_by_country
```

Varier les grilles de filtres (marchés, seuils d'ads, fenêtres de création) puis pré-trier en Python (exclusions ingérés/cosmétiques/brandés/>150 €) avant la vérification Meta une à une.

## 4. Édition du Google Sheets livrable

- Sélection de cellule : Name Box `#t-name-box` → fill + Enter.
- Texte avec accents : `navigator.clipboard.writeText(...)` puis Ctrl+V puis Enter.
- ⚠️ Si un collage « bave » (contenus mélangés) : sélectionner la cellule, **Delete**, puis frapper les chiffres directement au clavier (press_key) — ne pas réessayer le collage en boucle.
- Vérification fiable des valeurs stockées (pas de capture d'écran) : `fetch('https://docs.google.com/spreadsheets/d/<ID>/gviz/tq?tqx=out:csv&gid=<GID>&range=B5:J7')` depuis l'onglet Sheets.
- Ré-upload d'un xlsx dans Drive : le cache de conversion peut servir l'ancienne version → corbeille + **nouveau nom de fichier**.
