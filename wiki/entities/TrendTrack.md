---
type: entity
title: TrendTrack
aliases: [Trendtrack, TraintTrack, Brand Tracker, Trending Shops]
topics: [[[Acquisition payante]]]
cerveaux: [NICHE, META]
knowledge_domain: ecommerce
relations:
  - {type: permet, target: "[[Validation de niche]]"}
created: 2026-08-14
updated: 2026-09-10
tags: [outil, veille, concurrence, ecommerce]
---

# TrendTrack

## Définition synthétique

Outil de veille sur les boutiques Shopify : trafic estimé, publicités actives, best-sellers, thème, date de lancement, applications installées, marchés servis. Existe aussi en extension navigateur gratuite.

Sert dans ce corpus à une méthode de recherche de niche : partir des boutiques dont on sait qu'elles font de l'argent, puis vérifier que le produit est aussi recherché sur Google.

## Points importants

- **Base annoncée à l'écran : 1 245 404 boutiques.**
- **Filtre de trafic : c'est un plafond, pas un plancher.** La puce lit `Max: 300k`. Le raisonnement : au-delà de 500 K-1 M de visites, il y a nécessairement un marché installé sur Google donc des concurrents SEO ; en dessous, on trouve un marché sans concurrence encore constituée.
- **Filtres disponibles** : Trafic, Pubs Actives, Niche (au sens marché), Date de création, Produits, Origine shop, Pays visiteurs.
- **Filtre par application comme proxy de rentabilité** : filtrer sur la présence de Triple Whale, outil de calcul de marge et de ROAS, sélectionne les boutiques qui pilotent leurs chiffres.
- **Brand Tracker** : suivi dans le temps d'un concurrent — nouvelles publicités, offres, modifications de site.
- **Les ad copies récupérées sont des [[Angle marketing|angles]] pré-testés**, chacun ayant survécu à des A/B tests financés par le concurrent.
- **TrendTrack expose un MCP officiel**, connecteur documenté sur leur site et dans l'application — méthode en deux prompts, une amorce puis le brief avec les filtres (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-seo-12-methode-trendtrack]] @00:00:00) `asserted`.
- **Filtres de départ** : trafic mensuel 30 000 à 300 000 visites, plus un filtre de niche (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-ads-04-trendtrack-adlibrary]] @00:00:00) `asserted`.
- **Entrée par le voisinage quand le mot-clé français ne remonte rien** (base majoritairement anglophone) : partir d'un concurrent connu via l'extension gratuite, puis « shops similaires » (source: [[wiki/sources/2026-08-26-la-meute-app-veille-concurrentielle-04-recherche-via-trendtrack]] @00:00:28) `asserted`.
- **Fonction Google Ads** : affiche les créas Google d'une boutique et la répartition Search/Shopping (source: [[wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-ads-04-trendtrack-adlibrary]] @00:14:43) `asserted`.
- **Le statut des campagnes Google affiché par TrendTrack est faux — constat de session 2026-09-10, `asserted`.** L'outil a marqué comme inactives des campagnes Shopping qui tournaient encore chez l'annonceur. Conséquence : ni le statut « actif / inactif », ni le compteur d'annonces Google de TrendTrack ne valent preuve. TrendTrack sert à **découvrir** des annonceurs ; la preuve qu'une campagne tourne ou non se prend sur `adstransparency.google.com` (annonce visible, date de première et de dernière diffusion) et sur l'onglet Shopping de la SERP relevé en navigation privée. Ne jamais conclure « ce concurrent a coupé ses pubs » sur TrendTrack seul.

## Méthode Qamar (canal Meta — fusion du 2026-08-15)

L'outil n° 1 de la méthode de recherche produit Qamar (« le meilleur tool du marché », vidéos 002/012, coachings 019-022). Fondateur cité : Vincent. ~29-49 EUR/mois (`cited`, 2026). ⚠️ Recommandé par affiliation dans les DEUX formations (QAMAR20 côté Qamar, -20 % côté La Meute) — le choix de l'outil n'est argumenté techniquement dans aucune des deux.

- **Extension gratuite** : date de création du site ET de la page produit · trafic mensuel + répartition par pays (illimité sur Shopify vs 15 sites/semaine pour [[SimilarWeb]]) · nb d'ads actives avec lien direct [[Meta Ads Library]] · apps installées (Gorgias, Triple Whale = marque en scaling, Klaviyo).
- **Filtres « Trending Shops »** (méthode principale) : trafic 10 k-300 k/mois · ≥ 50 ads actives en moyenne sur 7 jours (assouplir à 40, puis 20-30) · max 8 produits ([[Boutique monoproduit déguisée]]) · boutique < 6 mois (varier 3 mois-1 an) · pays US/UK/CA/AU/FR/DE. Lire la courbe de trafic : croissance récente partie de rien = un « part de zéro » en train de scaler ([[Preuve concurrent parti de zéro]]). Prendre le best-seller n° 1 du shop.
- **Filtres « Trending Ads »** (UE uniquement — transparence DSA) : pub créée il y a 1-3 mois · Shopify · spend estimé 500-2 000 EUR/jour · boutique < 6 mois-1 an. Q4 : + mots-clés sur « Ad copy » ([[Produits saisonniers Q4]]).
- **Limites** : trafic sous-estimé x2-x4 et décalé d'environ 1 mois → petit trafic affiché + beaucoup d'ads actives = pépite en avance ([[Early market]]). Red flag enseigné : boutique à 50 k visites avec 0 ad active = pubs coupées, ne pas copier.
- **Source du trafic = SimilarWeb revendu** (constat de session 2026-07-21, `asserted`, vérifié sur vitivie.com : 34 768 visites des deux côtés). Conséquence : la claim « sous-estime x2-x4 » s'applique en fait à la source SimilarWeb elle-même — conflit lié, non tranché.
- **API interne** (recette 2026-07-21) : les filtres Trending Shops s'interrogent en POST `/api/shops/trending` (workspaceId + searchParams : minTraffic, maxProducts, minAds, market, minDate…) → domain, traffic_historic, fb_ad_number, best_sellers, geography, revenue. L'outil est aussi pilotable par URL (filtres en paramètres, requêtes rejouables).

## Contradictions / points de vue

- **Conflit d'intérêt structurel.** La méthode entière repose sur cet outil, et la leçon s'ouvre sur un code promo d'affiliation à -20 % (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-11-11-methode-de-recherche-5]] @00:01:03) `asserted`. Le choix de TrendTrack plutôt qu'un concurrent n'est jamais argumenté sur des critères techniques.
- **Le résumé du module le rétrograde.** Présenté comme « la meilleure méthode » en leçon 11, il redevient une méthode « plus classique » dans la synthèse finale, derrière Reddit et les réseaux sociaux (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-16-16-resume]] @00:03:23) `asserted`. Le classement final est plus honnête que la leçon qui le vendait.
- **Le statut « pubs actives » ne se vérifie pas de l'extérieur.** L'outil affiche un état de campagne qu'il n'a pas mesuré en direct : constat du 2026-09-10, des campagnes Shopping actives données pour inactives. Le red flag enseigné « 50 k visites avec 0 ad active = pubs coupées » repose donc sur un champ non fiable — il demande confirmation à `adstransparency.google.com` avant d'écarter un concurrent ou une niche.
- **Postulat non mesuré** : « une boutique qui cartonne sur Facebook Ads génère dans 95 % des cas une demande sur Google » (source: [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-11-11-methode-de-recherche-5]] @00:00:15) `asserted` — en tension avec [[Effet wow]] et [[Demande existante vs interruption]] : un produit qui marche par interruption n'a pas nécessairement de volume de recherche.

## Sources

- [[wiki/sources/2026-07-19-qamar-recherche-produit-module]] — méthode n° 1 Qamar : filtres exacts, limites de trafic.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-11-11-methode-de-recherche-5]] @00:03:12 — les filtres et leurs seuils.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-11-11-methode-de-recherche-5]] @00:05:30 — le Brand Tracker.
- [[wiki/sources/2026-08-14-la-meute-05-5-recherche-de-niche-06-6-les-outils]] @00:16:36 — l'extension navigateur et ce qu'elle affiche.

## Concepts liés

- [[Validation de niche]] — relation déclarée `permet` : produit des candidats, que Google valide ensuite.
- [[Angle marketing]] — voisinage : les ad copies comme réservoir d'angles.
- [[Demande existante vs interruption]] — voisinage : le postulat de la méthode y est en tension.
