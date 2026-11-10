---
type: entity
title: TrendTrack
created: 2026-07-19
updated: 2026-11-03
tags: [outil, recherche-produit, spy-tool]
sources: [[2026-07-19-qamar-intro-module]], [[05_CERVEAU_META_ADS/wiki/sources/2026-07-19-qamar-recherche-produit-module|2026-07-19-qamar-recherche-produit-module]], [[2026-11-03-qamar-v2-recherche-produit]]
---

# TrendTrack

Outil no 1 de la methode de recherche produit Qamar (« le meilleur tool du marche », videos 002, 012, coachings 019-022). Fondateur cite : Vincent. Code partenaire : QAMAR20 (-20 %, orthographe a verifier) ; achat groupe autorise par le fondateur ; ~29-49 EUR/mois (cited, 2026).

<!-- v2:2026-11-03-qamar-v2-recherche-produit -->
> [!important] Formation Qamar **v2** (2026-11) — fait foi
> TrendTrack devient **l'outil unique** de la recherche produit v2 (les 4 méthodes passent par lui) :
> - Plan **Pro** recommandé (89 €) — seul plan avec la recherche Ads, les recherches et le Brand Tracker non bridés, l'API et une **MCP pour Claude** ; code **QAMAR20** = -20 % pendant 3 mois [010 00:37-01:40].
> - **V3** sortie vers le 15 septembre 2026 [014 03:13] : Explorer **Shops** (Visitor's Country, Shop creation date, Monthly traffic, Ads active, tri Ads / récentes) et **Ads** (Ad creation, Last Seen, Days Running, Technologies, mot-clé dans l'ad copy, tri Reach) ; page boutique avec ratio actives/total (à vérifier), onglet Meta > Pages, best-sellers ; recherches prédéfinies (Top Scaling, nouveaux shops) ; Brand Tracker.
> - **Extension** : trafic, pays, ads actives (lien Library), **date de création du produit**, shops similaires, apps, thème, réseaux [011]. SimilarWeb n'est plus utile que hors Shopify [011 03:19].
> - Trafic à multiplier par **10** (x5 s'il est élevé) [014 06:30] — remplace la sous-estimation « x2-4 » notée en v1.
> Source : [[2026-11-03-qamar-v2-recherche-produit]]. Le contenu v1 ci-dessous est conservé ; ce qui contredit cet encadré est **remplacé par la v2**.


## Extension gratuite

Date de creation du site ET de la page produit · trafic mensuel + repartition par pays (illimite sur Shopify vs 15 sites/semaine pour [[similarweb]]) · nb d'ads actives avec lien direct Ads Library · apps installees (Gorgias, Triple Whale = marque en scaling, Klaviyo).

## Filtres « Trending Shops » (methode principale)

Trafic 10 k-300 k/mois · >= 50 ads actives en moyenne sur 7 jours (assouplir a 40, puis 20-30 si trop peu de resultats) · max 8 produits ([[boutique-monoproduit-deguisee]]) · boutique < 6 mois (varier 3 mois-1 an) · pays US/UK/CA/AU/FR/DE. Lire la courbe de trafic : croissance recente partie de rien = un « part de zero » en train de scaler. Prendre le best-seller no 1 du shop.

## Filtres « Trending Ads » (UE uniquement — transparence DSA)

Pub creee il y a 1-3 mois · technologie Shopify · spend estime 500-2 000 EUR/jour · boutique < 6 mois-1 an · ne pas toucher au filtre CPM. Q4 : + mots-cles sur « Ad copy » ([[produits-saisonniers-q4]]).

## Limites connues

- Trafic sous-estime x2-x4 et decale d'environ 1 mois → petit trafic affiche + beaucoup d'ads actives = pepite en avance (coachings 019/022).
- Red flag enseigne : boutique a 50 k visites avec 0 ad active = pubs coupees (compte bloque ou non rentable) — ne pas copier.

## Source du trafic : SimilarWeb revendu (constat 2026-07-21)

Constat de session (asserted, verifie sur vitivie.com) : le trafic TrendTrack est **identique au chiffre [[similarweb]]** (34 768 visites des deux cotes) — TrendTrack revend les donnees SimilarWeb. Consequences : (1) donner le trafic TrendTrack aux coachs = donner le chiffre SimilarWeb qu'ils exigent ; (2) la claim « sous-estime x2-x4 » des coachings s'applique en fait a la source SimilarWeb elle-meme — claim conservee ci-dessus, conflit lie et non tranche. Shops trop petits/recents : trafic 0 dans les deux outils (sous les seuils des panels), cf la regle du decollage dans [[preuve-concurrent-part-de-zero]].

## API interne (recette 2026-07-21)

Les filtres Trending Shops sont interrogeables directement en POST `/api/shops/trending` (workspaceId + searchParams : minTraffic, maxProducts, minAds, market, minDate…) → domain, traffic_historic, fb_ad_number, best_sellers, geography, revenue. Recette complete : `_Ressources/Recette - Verification concurrent (ads reelles + trafic).md`.
