# Trending Shops Q4 — liste qualifiée par les filtres de la méthode

> 2026-08-24. **TrendTrack uniquement**, onglet **Shops** (pas Ads).

## 🔑 La recette : les filtres passent par l'URL

Les champs du panneau de filtres résistent à l'automatisation (React contrôlé), **mais les query params fonctionnent** :

```
https://app.trendtrack.io/fr/workspace/<WORKSPACE>/shops
  ?maxProducts=8          → boutique monoproduit déguisée
  &minTraffic=10000       → plancher
  &maxTraffic=300000      → écarte les grosses marques
  &minAds=20              → assoupli depuis 50 (coaching 022)
  &minDate=2026-02-24     → fenêtre time-to-market : 6 mois
  &maxDate=2026-06-24     → fenêtre time-to-market : 2 mois
```

Vérifié à l'écran : « 10k - 300k » · « Min: 20 » · « Max: 8 » · « 24 févr. 2026 - 24 juin 2026 ».

⚠️ **Changer de vue (« Tous les shops », « Top Scaling »…) efface les filtres** — il faut recharger l'URL après.

## Résultat : 29 boutiques qualifiées

Toutes respectent **simultanément** : ≤ 8 produits · 10 k-300 k visites/mois · ≥ 20 ads actives · **créées entre février et juin 2026 (fenêtre 2-6 mois)**.

| # | Boutique | Domaine | Trafic/mois | Ads actives |
|---|---|---|---|---|
| 1 | PestPro | pestpro.store | 188 K | 137 |
| 2 | Mondo Robotics | mondorobotics.com | 144 K | 213 |
| 3 | Ma boutique | trustsentinel.co.uk | 140 K | 57 |
| 4 | Heektor | heektor.pl | 117 K | 306 |
| 5 | Taller Lorca | tallerlorca.com | 117 K | 140 |
| 6 | MEMOMIND | memo-mind.com | 114 K | 42 |
| 7 | Panther | panthertechnology.com | 106 K | **1 K** |
| 8 | Heycare | heycare.in | 104 K | 34 |
| 9 | FEM+ | tryfemplus.co | 86 K | 231 |
| 10 | Sakuraé | sakurae.us | 84 K | 32 |
| 11 | FinchHolm | finchholm.com | 82 K | 67 |
| 12 | Pilloway | pilloway.com.au | 78 K | **693** |
| 13 | Gelly | gellyboutique.com | 76 K | 219 |
| 14 | Amua | shopamua.com | 68 K | 177 |
| 15 | SleepEase | trysleepease.co | 60 K | **830** |
| 16 | TiltaGo | tiltago.com | 59 K | 314 |
| 17 | mayaverra | mayaverra.com | 52 K | **925** |
| 18 | AmalNur | amalnur.com | 51 K | 127 |
| 19 | Maggie's Tanks | maggies-tanks.com | 51 K | **1 K** |
| 20 | **1StHour** | 1sthour.com | 51 K | 471 |
| 21 | Tove Lo | tove-lo.com | 49 K | 30 |
| 22 | Men Found | menfound.com | 47 K | 76 |
| 23 | GentlemanCap | gentlemancap.com | 47 K | 67 |
| 24 | ShapePower | shapepower-store.com | 46 K | 159 |
| 25 | **BRYN** 🇳🇴 | bryngrill.no | 45 K | **1 K** |
| 26 | Strykr | strykr.store | 43 K | 137 |
| 27 | BoltHero | getbolthero.com | 43 K | 97 |
| 28 | Silen | silencompany.com | 42 K | 21 |
| 29 | Cat Years | catyears.com | 38 K | 48 |

**Contrôle de cohérence** : **1StHour** et **BRYN grill** figuraient déjà dans la recherche du 24-25 juillet ([[2026-07-25 - Candidats valides Ads Library]]) — l'outil et les filtres se recoupent.

## Différence avec la liste par mots-clés

| | Trending Ads (mots-clés) | Trending Shops (filtres) |
|---|---|---|
| Candidats | ~140 | **29** |
| Mass-testeurs (250 produits) | nombreux | **0 par construction** |
| Grosses marques (Prada, Dyson…) | nombreuses | **0 par construction** |
| Fenêtre 2-6 mois | non vérifiée | **garantie** |
| Angle Q4 | garanti par le mot-clé | **à trier à l'œil** |

## Prochaine étape

Tri Q4 produit par produit (vidéo 017 : *« est-ce un jouet ? un cadeau ? ça se vend en hiver ? »*) — la fiche shop de TrendTrack affiche les best-sellers.

⚠️ La vue liste compacte n'affiche pas les produits : il faut ouvrir chaque fiche, ou repasser sur la vue tableau **après** avoir rechargé l'URL filtrée.
