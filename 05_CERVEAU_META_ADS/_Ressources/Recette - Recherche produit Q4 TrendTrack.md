# Recette — Recherche produit Q4 avec TrendTrack

> Établie le 2026-08-24. Applique la vidéo **017 « Méthode spéciale Q4 »** + les assouplissements du **coaching 022**.
> Corrige l'erreur de la première tentative : chercher par mot-clé **sans** poser les filtres boutique donne 90 % de déchet (grosses marques + mass-testeurs à 250 produits).

## Le principe

**Trending Ads** pour le mot-clé Q4 (seul endroit où on peut chercher dans le texte de la pub)
**+ les filtres de l'onglet Shop** pour éliminer marques et mass-testeurs
**= la méthode complète.**

## ⚠️ Les champs de filtres ne se pilotent pas — passer par l'URL

Les inputs du panneau sont des composants React contrôlés : la frappe automatisée ne valide pas.
**Mais les query params fonctionnent**, et l'interface affiche bien les filtres appliqués.

### L'URL type

```
https://app.trendtrack.io/fr/workspace/<WORKSPACE>/ads
  ?search=<MOT-CLÉ>
  &searchType=ad_copy        ← « Contenu Ad » = l'Ad copy de la vidéo 017
  &sort=impressions          ← tri « Le plus de reach / dépenses EU »
  &maxProducts=8             ← boutique monoproduit déguisée
  &maxTraffic=300000         ← écarte les grosses marques
  &minDate=2025-08-24        ← création de la boutique : borne ancienne
  &maxDate=2026-06-24        ← borne récente (fenêtre time-to-market)
```

Vérifier à l'écran que les pastilles s'affichent : « Max: 8 », « 10k - 300k », « 24 févr. 2026 - 24 juin 2026 ».

### ⚠️ Deux pièges

1. **Changer de vue** (« Tous les shops », « Top Scaling »…) **efface les filtres** → recharger l'URL après.
2. **`minTraffic` est contre-productif** : la vidéo 017 rappelle que le trafic TrendTrack arrive **avec 1 mois de retard**. Une boutique qui vient de décoller affiche un trafic nul — la filtrer, c'est éliminer exactement les pépites qu'on cherche. **Ne poser que `maxTraffic`.**

## Réglage de la fenêtre de dates

| Objectif | minDate | maxDate |
|---|---|---|
| Fenêtre stricte 2-6 mois | J−6 mois | J−2 mois |
| Fenêtre élargie (recommandée) | **J−12 mois** | J−2 mois |

La fenêtre stricte rend souvent 0-2 résultats. Le coaching 022 dit d'**alléger** dans ce cas — c'est prévu par la méthode, pas un contournement.

## Ce que ça change concrètement

| | Sans filtres boutique | **Avec** |
|---|---|---|
| Résultats par mot-clé | 6-9 | **1-3** |
| Dont exploitables | 2-3 | **quasiment tous** |
| Grosses marques (Prada, Dyson, Omaze) | nombreuses | **0** |
| Mass-testeurs 250 produits | nombreux | **0** |

**Il faut donc passer beaucoup de mots-clés** — c'est cohérent avec la vidéo 017 qui prévoit **3-4 jours** pour bâtir la grosse liste, pas deux heures.

## Mots-clés

**Productifs** : `stocking stuffer` · `perfect gift` · `gift idea` · `montessori` · `craft kit` · `paint by numbers` · `diamond painting` · `night light` · `screen time` · `cozy` · `wooden puzzle` · `keychain` · `cadeau` · `family game` · **`advent calendar`** · **`winter`**

### 🚨 Il n'y a pas de « mots-clés stériles » — seulement des recherches sans filtres

Erreur commise le 2026-08-24 : j'avais dressé une liste de mots-clés « à ne pas repasser » (*winter, advent calendar, xmas, toy, heated, Noël, secret santa, gift for him, kitchen gadget, hot chocolate*) après les avoir testés **sans les filtres boutique**. Ils ne rendaient que des grosses marques.

**Les mêmes mots-clés, avec les filtres, donnent d'excellents résultats :**

| Mot-clé | Sans filtres | **Avec filtres** |
|---|---|---|
| `advent calendar` | 100 % marques beauté (Lookfantastic, Liberty, Zalando, Charlotte Tilbury) | **kavano.de** (calendrier mini-livres, 34 j) · **thecoffeechapter.eu** (café, 40 j) · **swiffr.com** (cristaux, 9 j) |
| `winter` | Prada, Sainsbury's, Novartis, DFS | **shopssofty.com** (collants polaire, 51 j) · **thermowear.co.uk** (gants, 45 j) |

**Règle** : un mot-clé ne se juge JAMAIS sans les filtres boutique. Le tri par dépenses fait remonter ceux qui dépensent le plus — c'est-à-dire les marques. Les filtres les retirent et le gisement drop apparaît.

**À repasser avec filtres** (déclarés stériles à tort) : `toy` · `heated` · `Noël` · `xmas` · `secret santa` · `gift for him` · `kitchen gadget` · `hot chocolate` · `present`
(seul `puzzle` reste douteux : 775 055 résultats de jeux mobiles — préférer `wooden puzzle` / `jigsaw`)

## Premiers résultats de la méthode corrigée (2026-08-24)

| Shop | Produit | Ancienneté | Note |
|---|---|---|---|
| **motocush.co.uk** | MotoWrap | **4 j**, 86 pubs | ⭐ « Stop guessing what to get him for Christmas » — cadeau homme + moto |
| **shopfunzie.com** | Funzie Hand Speed Challenge | 22 j | ⭐ « Tired of kids glued to screens? » — jeu enfant, anti-écran |
| brightread.store | — | 8 j | « A Stocking Stuffer They'll Actually Love! » |
| rosabelleshop.com | Revolution LED Mask | 39 j | beauté |
| trykivora.co | Kivora Signature Lipstick | 22 j, 317 pubs | beauté |
| **finchholm.com** | **Pikko — appareil photo rétro** | — | ⭐ repéré par le user dans la liste Trending Shops |

Lié : [[produits-saisonniers-q4]] · [[trendtrack]] · [[boutique-monoproduit-deguisee]] · [[preuve-concurrent-part-de-zero]]
