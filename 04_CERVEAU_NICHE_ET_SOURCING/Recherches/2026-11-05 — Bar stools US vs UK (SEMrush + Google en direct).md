---
type: recherche
date: 2026-11-05
niche: tabouret de bar (bar stools)
marche: US, UK
sources: SEMrush compte 2 (Chrome 9232) pour les volumes ; Google en direct (VPN du pays) pour la SERP
tags: [recherche, seo, tabouret-de-bar, us, uk]
---

# Bar stools : US et UK

Demande de Raji, le 2026-11-05 au soir : voir si les tabourets de bar sont une bonne niche au UK ou aux US. La niche existe déjà en France (méga menu « tabouret de bar »). Hub : [[00_Cerveau NICHE]].

Les volumes et le KD viennent de SEMrush. La concurrence se lit uniquement sur Google en direct, consigne de Raji : « c'est les résultats de la SERP qui comptent ». La SERP que SEMrush garde en mémoire était périmée au UK (wallis, pricespy et ebay sur « bar stools »). Elle n'est pas utilisée.

Ce document donne une lecture des chiffres. Le choix de la niche revient à Raji.

## Mot-clé principal

| | US | UK |
|---|---|---|
| « bar stools » | 90 500 / mois, KD 50 | 40 500 / mois, KD 28 |
| Niche totale (requête large) | ~2 008 000 | ~946 500 |
| « counter stools » | 746 270 de total | 60 050 de total |
| « breakfast bar stools » | 9 720 de total (terme anglais, peu utilisé aux US) | 12 100, KD 28 (65 240 de total) |

## Variantes qui passent la méthode 5.7

Filtres : volume du mot de 1 001 à 10 000, KD ≤ 29 et niche totale ≥ 30 000. On retient la forme la plus cherchée de chaque famille.

**US**

| Variante | Volume | KD | Niche totale |
|---|---|---|---|
| wooden bar stools | 5 400 | 28 | 88 510 |
| leather bar stools | 5 400 | 20 | 69 100 |
| counter stools with backs | 5 400 | 26 | 55 060 |
| outdoor bar stools | 8 100 | 21 | 49 340 |
| black bar stools | 5 400 | 18 | 48 300 |
| modern bar stools | 5 400 | 26 | 43 190 |
| adjustable bar stools | 5 400 | 17 | 34 800 |

Juste sous les 30 000 : bar stools set of 3 (8 100, KD 22, 29 280), backless bar stools (6 600, KD 16, 27 890), backless counter stools (8 100, KD 16, 26 990). Au-dessus de 10 000 avec un KD bas : swivel bar stools (12 100, KD 18, 150 440 de total) et bar stools set of 4 (12 100, KD 20).

**UK**

| Variante | Volume | KD | Niche totale |
|---|---|---|---|
| bar stools with backs | 9 900 | 18 | 65 190 |
| kitchen bar stools | 8 100 | 17 | 52 490 |
| black bar stools | 3 600 | 18 | 35 790 |
| wooden bar stools | 4 400 | 16 | 34 760 |

## SERP Google en direct

**UK** (google.co.uk, VPN GB, 8 requêtes, 2026-11-05 vers 22:00). Les boutiques spécialisées en tabourets de bar occupent la page :

- atlanticshopping.co.uk : 7 requêtes sur 8 ;
- simplybarstools.co.uk : 6 sur 8 ;
- barstools.co.uk et lakeland-furniture.co.uk : 5 sur 8 chacun ;
- cultfurniture.com : 4 sur 8 ;
- grandes enseignes : dunelm et next (5 sur 8 chacun), ikea et amazon.co.uk (3 sur 8 chacun).

Amazon n'est dans le top 3 que sur « rattan bar stools ». Les spécialistes les plus anciens ont beaucoup de liens : barstools.co.uk a environ 1 970 domaines référents et simplybarstools.co.uk environ 2 090 (chiffres SEMrush, page d'accueil).

**US** (google.com, VPN US, 11 requêtes, 2026-11-05 vers 23:20). Les grandes enseignes se mélangent aux boutiques de niche :

- amazon.com : 8 requêtes sur 11 (n° 1 sur « black bar stools », n° 3 sur « outdoor bar stools ») ;
- costco.com : 6 sur 11 ; lowes.com : 5 sur 11 ; homedepot.com : 4 sur 11 ;
- nathanjames.com (boutique de niche) : 6 sur 11, souvent n° 1 ou 2 ;
- barstoolcomforts.com : 4 sur 11.

Sur « bar stools », l'ordre est le suivant : ashleyfurniture, nathanjames, luluandgeorgia, costco, ikea, amazon, cb2, barstoolcomforts, lowes. Les variantes laissent plus de place aux petites boutiques : chitaliving, affordableseating, zurifurniture, shopharbour, dutchcraftfurniture, simpli-home, 2modern et denvermodern.

## Données

Scripts et données brutes : `_donnees-bar-stools-us-uk-2026-11-05/`.

- `out.json` : sortie SEMrush, avec Keyword Magic sur « bar stool » et « counter stool » (300 lignes par graine), le résumé des niches et les totaux des variantes.
- `live_uk.json` et `live_us.json` : SERP Google en direct.
- `bs.mjs` : extraction SEMrush.
- `live.mjs` : lecture de Google en direct.
- `an.py` : lecture des résultats.
