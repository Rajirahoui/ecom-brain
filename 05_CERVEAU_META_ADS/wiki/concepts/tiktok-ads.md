---
type: concept
title: TikTok Ads — le canal de test a bas cout
created: 2026-07-20
updated: 2026-07-20
tags: [tiktok, canaux-adjacents, testing, creas]
sources: [[05_CERVEAU_META_ADS/wiki/sources/2026-07-20-qamar-canaux-adjacents|2026-07-20-qamar-canaux-adjacents]]
---

# TikTok Ads

Source : module 5 TikTok de la formation Qamar (7 lecons, ~1 h ; formateur different de celui de Meta). ⚠️ Transcriptions Whisper tres degradees sur les videos pratiques (109, 110, 113) : noms d'outils deformes et chiffres incoherents — les valeurs ci-dessous sont celles jugees fiables. Claims cited sauf mention.

## Quand l'activer

**En phase de test produit, pas en scaling.** L'argument central est le cout : CPM plus bas que Meta, donc « super puissant pour tester rapidement les produits a bas cout ». Meta reste le canal « beaucoup plus stable ».

**Le bon produit TikTok** coche 3 cases : il se vend deja actuellement · il provoque une **reaction emotionnelle immediate** (effet wow) · il resout un probleme reel. Plus 3 filtres : **demontrable en 15-30 secondes** (sinon trop educatif), pas lourd ni fragile (SAV), et **beaucoup de contenu deja cree autour** — c'est la matiere premiere de la recherche.

Persona : **18-40 ans** (contre 18-65 sur Meta), audience impulsive qui **ne cherche pas, elle decouvre**.

## Recherche produit — ce qui differe vraiment de Meta

La recherche Meta part des **bibliotheques publicitaires** ; la recherche TikTok part de **l'algorithme du feed et des commentaires**.

**Etape que la methode Meta ne formalise pas** : avant tout test, lire TOUS les commentaires des videos qui ont buzze sur le produit et lister les questions recurrentes (prix, taille, ou l'acheter) et les objections. « Les clients s'expriment directement dans les commentaires » = une base d'objections gratuite pour l'angle et la page produit ([[objections-et-preuves]]). Sources complementaires : avis Amazon, YouTube, Reddit.

**Methode organique (recommandee)** : creer un compte TikTok **dedie uniquement a la recherche**, le chauffer avec #TikTokMadeMeBuyIt, n'interagir qu'avec des videos de produits (like, clic profil, clic site) et zapper tout le reste. **Signal d'achat = la repetition** : un produit qui revient avec plusieurs videos differentes et des commentaires « ou est-ce que je peux l'acheter ». Puis **validation croisee** sur la Meta Ads Library et un spy tool.

**Methode spy tool** : PiPiAds (~100 EUR/mois en direct, ~29 EUR via SpyBox). Filtres : plateforme TikTok · e-com Shopify · pays US/UK/CA/AU/FR · creation 7 derniers jours (ajustable a 15) · tri par impressions.

⚠️ **Piege de lecture propre a TikTok** : un compte peut afficher 900 k impressions en 2-3 jours, voire 6 M en 10 jours, **sans etre un concurrent e-commerce** — beaucoup de createurs achetent du reach (objectif impressions), moins cher que d'aller chercher des acheteurs. **Un gros volume d'impressions n'est donc PAS une preuve de vente sur TikTok**, contrairement a l'inference qu'on fait sur Meta ([[preuve-concurrent-part-de-zero]]). Verification : regarder si le compte fait surtout de l'organique.

Selection : shortlist de **10 produits** → passer chacun aux 5 questions → n'en tester **qu'un seul**.

## Lancement — reglages

| Niveau | Reglage |
|---|---|
| Objectif | Sales → Website |
| Type | **Manuel** (optimisation de budget campagne desactivee = equivalent ABO) |
| Evenement | Complete Payment (bloque tant que le pixel est neuf) |
| Placement | Automatique |
| Age / genre | 18-55, les deux genres en testing |
| **Interets** | **AUCUN — 100 % broad**, « laisser l'algorithme TikTok agir » |
| Budget | **20 EUR/jour par ad group** ; etude de cas : 3 ad groups × 20 EUR sur **3 marches differents** en parallele |
| Programmation | lendemain 00:00, fuseau France |
| Format | In-Feed Ad ; URL = page produit ; CTA « Order Now » |

**Reglage anti-espionnage specifique** : **decocher l'exposition de la pub dans le TikTok Creative Center**, sinon les concurrents la voient (pas d'equivalent sur Meta, ou l'Ads Library est publique et non desactivable).

Setup : app TikTok for Shopify → pixel regle au maximum → verifier l'ID dans Tools > Events > Data Source. TikTok preleve ~10 EUR en verification, rembourses.

## KPI et rythme

Colonnes : Cout → Impressions → Clics → CPM → CPC → CTR → **Add to Cart** → Conversions → CPA → ROAS. L'**ajout au panier par crea** est la metrique de decision mise en avant.

Analyse **a 24 h**. Le module ne fournit **aucun arbre kill/keep/scale chiffre, aucun ROAS breakeven, aucune methode de scaling** — il faudra transposer la grille Meta ([[arbre-decision-testing]], [[roas-breakeven]]). Seul seuil deductible de l'etude de cas : **ROAS ~1,76 traite comme breakeven**.

## La difference strategique no 1 : le debit creatif

Sur Meta le levier est la **variete d'angles** ; sur TikTok c'est le **debit de renouvellement**. Dans l'etude de cas (7 jours, ~3 000 EUR de CA), la chute intervient a **J5 par fatigue creative**, pas par mauvais produit — un renouvellement de crea a J6 restaure immediatement la rentabilite. **Consequence : avoir une reserve de creas prete AVANT de lancer.**

Autres differences : crea **native** (« ta publicite, c'est ton contenu »), verticale, <= 30 s, **3 secondes** pour capter · CPM plus bas mais moins stable · reach organique encore puissant · l'algo apprend tres vite meme avec peu de data et priorise ce qui retient l'attention.

## ☪️ GATE HALAL — le canal le plus contraint

1. **La musique.** Elle n'est jamais evoquee dans les 7 lecons, mais la doctrine « crea native indiscernable du contenu organique » implique en pratique les sons tendance, qui saturent le feed. Notre gate l'interdit → **la crea TikTok doit etre reconstruite sans musique** (voix off, sound design, bruit ambiant, texte rythme — cf [[voix-off-sans-musique]]). Contrainte lourde : elle attaque le mecanisme meme de la plateforme.
2. **Spark Ads / collabs createurs** : le formateur parle d'« influenceurs ou influenceuses » → toute crea Spark reprenant une video de creatrice viole le gate. **Format a ecarter par defaut.**
3. **Identite publicitaire avec « le nom d'une personne » et sa photo** : creer un porte-parole fictif = mensonge sur l'identite de l'annonceur. **A refuser** — utiliser le nom et le logo reels de la boutique.
4. **« Se faire passer pour des marques »** : un branding soigne est licite ; pretendre a une anteriorite, une fabrication ou une origine fausses ne l'est pas ([[dropshipping-halal]]).
5. **Compte de recherche par scroll du feed** : exposition massive a des contenus illicites et a des images de femmes. Alternative conforme : privilegier le spy tool filtre et la recherche par mots-cles produit plutot que le scroll.
