---
type: source
title: Qamar Ecom v2 — Module 6 Testing Meta Ads (10 vidéos refaites)
created: 2026-11-03
updated: 2026-11-03
tags: [meta-ads, formation, qamar-ecom, v2, testing, cbo, kpi, roas]
sources: [[2026-11-03-qamar-v2-testing]]
---

# Qamar Ecom v2 — Module 6 Testing Meta Ads

**Fait foi sur la v1** ([[2026-07-20-qamar-testing-module]]) pour tout ce qu'il traite. Transcriptions : `raw/formation-qamar-ecom-v2/056` à `065` (~2 h 10). Les coachings et analyses de testing v1 (084-089, 147-153) **ne sont pas dans la v2** à ce jour (sections Live vides) : leurs enseignements restent consultables mais sont **remplacés** dès qu'ils contredisent ce module. Confiance : `cited`.

Coquilles : « COSCAP / BigCap » = Cost Cap / Bid Cap · « c'est Buo » = CBO · « ROS » = ROAS · « coût par agé » = coût par ajout au panier · « prix l'under » = pre-lander · « Camar KPI » = Qamar KPI · « Cloud » = Claude.

## Ce qui change en une phrase
**Une seule CBO de testing à 100 €/j** (8 ad sets broad × 3 variantes = 24 pubs), qui sert aussi à itérer et à **scaler sur place** ; décisions indexées sur le **panier moyen** (juger à ≥ 30 € ou 1× panier moyen, laisser un ad set qui vend jusqu'à 2× panier moyen) ; warm-up de compte sur **7 jours** avec 2FA et 2e admin ; calculateur de ROAS break-even dans la web app.

## Compte et warm-up (057, 058)
- **7 jours** : J1-J3 chauffe d'un **ancien profil FB** (5-10 min/jour) · J4 setup complet · J4-J6 campagne d'interaction · **J7 première campagne Ventes** ; coût ~15 € [057 04:01-05:43].
- Setup J4 : business.facebook.com (portefeuille business) · **2FA « Administrateurs uniquement »** (clé d'accès + Google Authenticator) · compte pub « [Boutique] Ad Account », **fuseau = lieu de vie, devise = celle de l'entreprise** · moyen de paiement · **2e admin** (proche qui n'utilise jamais le BM) · page créée **depuis le profil** (nom de la boutique, bio longue rédigée avec Claude, URL du site, email SAV, logo, couverture, **2 posts/jour ≥ 3 jours**) · pixel « [Boutique] Pixel » affecté en accès total · app Shopify « Facebook & Instagram », **partage de données Maximum** [057 07:13-22:58]. 1 compte pub = 1 boutique ; jusqu'à 3 comptes pub par BM au départ.
- **Campagne d'interaction** : manuelle, 5 €/j (budget de campagne), « visites du profil / de la page », International (sans Singapour ni Taïwan), image de paysage + citation positive ; une fois approuvée, dupliquer par vagues de 4-5 jusqu'à **20-25 pubs approuvées dans 1 ad set** ; 3 jours puis couper. Seule campagne non-Ventes de la méthode [058].
- Absents de la v2 (v1 et [[05_CERVEAU_META_ADS/_Ressources/SETUP - Compte & Accès]] font foi) : vérification du domaine, événement test pixel/CAPI, placements (Advantage+ par défaut), Belgique/Suisse.

## Structure et lancement (059, 060)
- **1 CBO, objectif Ventes, 100 €/j** (compte plafonné : saisir 100 €, Meta bride à 50 €) · **8 ad sets broad** (jusqu'à 10), aucun intérêt (« depuis Andromeda ») · **1 créa en 3 variantes par ad set** (vidéo : hook 0-3 s ou 3-10 s ; image : fond, titre ou promesse) → **8 créas de base minimum, 24 pubs** · vidéos et images dans la même CBO, mais chaque ad set d'un seul type [059 05:20-08:13] [060 18:11].
- « Les publicités font le 80-20 » ; Bid Cap / Cost Cap testés, secondaires [059 00:46-00:55].
- **Tout dans la même campagne** : nouvelles créas = nouveaux ad sets broad ; test de landing page = ad set reprenant les créas validées vers la nouvelle LP avec une **moyenne quotidienne minimale de 50 €/j** (« CBO mix ABO ») ; montée de budget dans la même CBO [059 09:18-13:00]. ABO = forcer un test précis.
- Lancement : campagne `CBO – Testing – [Produit]` · ad set `B001 – Vidéo – Tuto` (B = batch), Maximiser les conversions, événement **Achat** (même grisé), attribution standard, **démarrage le lendemain 00:00**, pays = **France** (jamais ville/région), langue vide, nom de l'entreprise renseigné · pub : page FB sans Instagram, format **Original**, **toutes les améliorations créatives désactivées**, refuser les « tests de statique », **texte et titre du concurrent traduits** (« si ça fonctionne, il faut laisser comme ça »), CTA « En savoir plus » vers un advertorial / « Acheter » sinon · pubs `1.1 / 1.2 / 1.3` (2 duplications avec hooks différents), puis ad set dupliqué 7× [060]. **24-48 h** avant toute décision [060 27:05].

## ROAS break-even et KPI (061, 062, 064)
- **Calculateur de la web app** : prix, COGS (produit + livraison), TVA, abonnement Shopify (Basic 36 €/mois), passerelle, frais → rentabilité, marge, multiplicateur, **ROAS BE** et **CPA max** ; marge de sûreté **optionnelle** +2-3 $ ; un BE enregistré par produit [061]. **CPA max = prix − coûts** ; ROAS BE = prix ÷ CPA max (59 $, COGS 14 → CPA max 43, BE ~1,3) [061 03:50] [064 10:54].
- Grille du BE : **1,3 top · 1,4-1,5 ça va · 1,5-1,6 un peu élevé · vers 2 élevé** ; exception : un concurrent qui scale avec un BE de 1,77 (sans no-ship) [061 02:55-03:28]. Prix de vente visé ×4, ×5 ou plus.
- Préréglage de colonnes **« Qamar KPI »** : Diffusion · Nom de l'ad set · Budget · CPM · CTR (lien) · Hook rate 3 s (lectures 3 s ÷ impressions) · CPC (lien) · Coût/ATC · Coût/paiement initié · Coût/achat · ROAS des achats · Valeur de conversion · Montant dépensé · Achats [062].
- **Benchmark** — règle n°1 : **ROAS > BE = on gagne de l'argent, le reste est indicatif** (« CPC à 5 €, on s'en fiche ») [064 00:41-01:16] :

| KPI | France | UK | US |
|---|---|---|---|
| CPM | **< 20 €** (30-40 possible) | < 30 € (40) | < 80 € (150 vu rentable) |
| Hook rate 3 s | > 25 % | > 25 % | > 25 % |
| CTR lien | > 1,8 % (< 1,2 → refaire la créa) | idem | idem |
| CPC lien | **< 0,80 €** cible ; < 1 € = pas de coupe ; > 1 € cher ; 2-3 € inquiétant | < 1,3 € (1,5) | < 2,5 $ (< 2 top) |
| Coût/ATC | ≤ panier moyen ÷ 3 | idem | idem |
| CPA | ≤ CPA max | idem | idem |
| ROAS | > BE | > BE | > BE |

Le **CPM sert à détecter une pénalité** (créa spammy, hors format, clients insatisfaits, score de page), jamais à couper : « si vous n'êtes pas rentable, ce n'est pas à cause de vos CPM » [064 01:48]. Taux de conversion US cités : 4-9 %.

## Lecture et décisions (063, 065)
- **Quand** : ≥ **100 € dépensés sur la CBO** (1 jour à 100 €/j, 2 jours à 50 €/j). On ne juge que les ad sets ayant dépensé **≥ 30 € ou ≥ 1× panier moyen** (49 € → 30 € ; 80-99 € → 45-60 €) ; ceux qui ne dépensent pas, on n'y touche pas ; si la dépense est lente, lire sur **3 derniers jours** [063 01:32-02:40] [065 00:57-01:45].
- **Traction** = une vente, ou pas mal d'ATC, ou un **CPC bas** [063 02:48].
- **Branche ≥ 1 vente** : laisser jusqu'à **2× panier moyen** dépensés, puis : rentable depuis le début → **monter la CBO** · rentable seulement le dernier jour → +1 jour · ventes non rentables → couper · 0 vente → couper. Avant de couper un ad set : **« dernière chance »** — couper les pubs à forte dépense et mauvais ROAS, garder 1 jour celles qui sont rentables [065 02:13-07:02].
- **Branche 0 vente** : coût/ATC bon → +1 jour en cherchant la cause (bug, confiance), puis couper si toujours rien · pas d'ATC et **CPC mauvais → couper (dès 24 h si catastrophique)** · CPC bon → +1 jour (aux US, les ventes peuvent mettre 5 jours à une semaine) [065 11:00-14:06].
- **Scaling** : ad set rentable sur 3 jours → **CBO +20 %, +40 %, parfois +100 %** (72 → 200 €) ; ne pas couper les ad sets peu servis, Meta y viendra [065 07:12-09:38].
- **Fuites du funnel** (063) : mauvais CPC → refaire les pubs (comparer au concurrent, revoir le persona) · mauvais coût/ATC → pub, landing ou offre (valeur perçue, cadeaux légers, belles images, trust) · ATC sans ventes → **chercher un bug d'abord** (livraison, bundle non appliqué), puis confiance, puis **pre-lander** (listicle/advertorial) · tout bien fait mais rien → concurrence sur le même pays : changer de marché ou d'angle ([[concurrence-par-marche]]).

## Changements vs v1
| Sujet | v1 | v2 (fait foi) |
|---|---|---|
| Structure | compte sans limite : ABO 4×20 € + CBO 50 € (130 €/j) ; limité : 1 CBO 50 € | **1 CBO 100 €/j**, 8 ad sets × 3 variantes |
| CBO en testing | « interdite » (085) puis tolérée | structure de testing par défaut |
| Pubs par ad set | 2 (jamais 3+) | **3** |
| Créas au lancement | 4 vidéos + images (10-15 créas post-Andromeda) | **8 créas de base minimum (24 pubs)** |
| Campagnes | 1 testing + 1 scaling maximum | **une seule campagne** : itérations, test de LP, montée de budget |
| Moment de décision | 24 h et ≥ 20 €/ad set (≥ 50 € CBO) | **≥ 100 € sur la CBO** |
| Seuil de coupe | 20 € par pub/ad set, cut à 30-35 €, plafond 40-50 € | **≥ 30 € ou 1× panier moyen** pour juger (059 dit 50 € ou 1× panier moyen) |
| Passage au scaling | 7-8 ventes rentables par ad set → CBO scaling 200 €/j | **plus de 7-8 ventes** ; rentable sur 3 jours → monter la CBO de testing (+20/40/100 %) |
| CBO zombie | sortir les créas peu servies dans une 2e campagne | ne pas les couper, patienter |
| Traction | 1 vente ou ≥ 8 % d'ATC ; CPC bas ≠ traction | vente, ou ATC, ou **CPC bas** |
| BE | fichier, marge de sûreté 7 %, cible ≤ 1,3-1,4 | calculateur, marge optionnelle +2-3 $, grille 1,3 → 2, CPA max |
| CPM FR | < 10 € puis « 20 € normal » | **< 20 €** ; UK < 30 € ; US < 80 € |
| CPC FR | < 0,70 € | < 0,80 € (cible) / < 1 € (ne pas couper) |
| Colonnes | « KPI 2026 » avec coût/infos de paiement | « Qamar KPI », colonne infos de paiement retirée du tuto |
| Warm-up | 2-4 jours, 2 jours entre BM/compte/page, vidéo sans rapport | **7 jours**, setup en 1 jour, paysage + citation, 20-25 pubs approuvées, 2FA + 2e admin |
| Page FB | générique, sans email ni URL (084) | nom de la boutique, URL, email SAV, bio maximale |
| Plan B blocage | compte d'agence **loué** (Fundry, 5 % + 250 €) | « **acheter** des BM / comptes publicitaires validés » ⚖️ |
| Améliorations créatives | musique désactivée | **tout désactiver** + refuser les tests de statique |

Silences de la v2 (v1 conservée comme historique, non reprise) : « ROAS cible = BE + 1 », plafond de perte 500-600 €/produit, tracking qui perd 10-20 % des ventes, ne jamais éditer une pub qui tourne, budget < 35 € = ne pas tester.

## Contradictions internes v2 (conservées)
- Seuil pour juger un ad set : « 50 € ou 1× panier moyen » [059 08:47] vs « 30 € ou 1× panier moyen » [063 01:48] [065 01:25]. Lecture retenue : **30-50 € ou 1× panier moyen**, au plus haut des deux pour couper.
- CPC FR « bon » : < 0,80 € [064 08:00] vs < 1 € [063 03:26] [065 12:04] → < 0,80 € = cible, < 1 € = seuil de non-coupe.
- Deux déclencheurs de montée de CBO : « rentable depuis le début » après 1-2 jours [065 04:43] et « rentable sur 3 jours » [065 07:12].
- « Tout dans la même campagne » [059 13:00] mais une « campagne de scaling » est encore évoquée [057 03:00].

## Alertes conformité (factuelles)
- **Acheter des BM / comptes publicitaires** [058 08:53] : interdit par les standards Meta (achat, vente, échange de comptes ou de rôles). Seul le compte d'agence officiel loué est conforme ([[compte-agence-meta]]).
- **Compte FB d'un proche** pour ouvrir le BM [057 04:13] et 2e admin « pour diviser le risque » : un compte par personne sous sa vraie identité ; un 2e admin est une bonne pratique, mais contrôler soi-même le compte d'un tiers = partage de compte / contournement de sanctions.
- **Campagne d'interaction leurre** (contenu sans rapport, duplications pour fabriquer un historique « 100 % approuvé ») : zone grise au regard de la règle Meta sur le contournement des systèmes.
- **Ad copy, titre et style d'image du concurrent repris tels quels** [060 12:00-24:13] et **native ad à faux témoignage** (« J'ai servi 8 ans… ») : droit d'auteur, parasitisme, pratique trompeuse (C. conso L121-2) ; hooks anxiogènes (guerre, pénurie) et imagerie militaire : risque de refus ou de classement « sujet social ».
- **« 14 jours satisfait ou remboursé » comme argument** [063 11:15] : c'est le droit de rétractation légal (C. conso L221-18) ; le présenter comme un avantage de l'offre = pratique trompeuse réputée (L121-4 10°). Proposer une vraie extension (ex. 30 jours) si l'on veut un argument.
- **BE sans TVA** (exemple US) : en France, saisir la TVA (20 %) et intégrer au COGS la taxe UE de 3 € par petit colis, sinon BE et CPA max sont surestimés.
- Angle santé (« mal au dos ») : les règles Meta interdisent de supposer l'état de santé du lecteur ; formuler de façon générale.

## Pages liées
[[structure-testing-abo-cbo]] · [[arbre-decision-testing]] · [[arbre-decision-scaling]] · [[roas-breakeven]] · [[kpi-meta-seuils]] · [[compte-pub-restreint]] · [[compte-agence-meta]] · [[concurrence-par-marche]] · [[advertorial]]
