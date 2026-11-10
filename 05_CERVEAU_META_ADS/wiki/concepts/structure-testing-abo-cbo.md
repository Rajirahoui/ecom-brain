---
type: concept
title: Structure de testing ABO / CBO
created: 2026-07-20
updated: 2026-11-03
tags: [meta-ads, testing, abo-cbo, structure]
sources: [[2026-07-20-qamar-testing-module]], [[2026-11-03-qamar-v2-testing]]
---

# Structure de testing ABO / CBO

Source : module 6 Qamar (074-075). Claims cited.

<!-- v2:2026-11-03-qamar-v2-testing -->
> [!important] Formation Qamar **v2** (2026-11) — fait foi
> Structure v2 **unique** : **1 CBO objectif Ventes à 100 €/j** (compte plafonné : saisir 100 €, Meta bride à 50 €) · **8 ad sets broad** (jusqu'à 10), 0 intérêt · **1 créa en 3 variantes par ad set** (hook 0-3 s ou 3-10 s ; image : fond/titre/promesse) → 8 créas de base minimum, **24 pubs** · vidéos et images dans la même CBO, chaque ad set d'un seul type [059 05:20-08:13]. La structure « ABO 4×20 € + CBO 50 € » et la règle « 2 pubs max par ad set » sont **remplacées**.
> - **Tout dans la même campagne** : nouvelles créas = nouveaux ad sets ; test de LP = ad set des créas validées avec **moyenne quotidienne minimale 50 €/j** (« CBO mix ABO », ex-semi-ABO) ; montée de budget sur place [059 09:18-13:00]. ABO = forcer un test précis.
> - Naming : `CBO – Testing – [Produit]` / `B001 – Vidéo – Tuto` / pubs `1.1, 1.2, 1.3` ; démarrage le lendemain 00:00 ; pays = France ; format Original ; toutes les améliorations créatives désactivées [060].
> Source : [[2026-11-03-qamar-v2-testing]]. Le contenu v1 ci-dessous est conservé ; ce qui contredit cet encadré est **remplacé par la v2**.


## ABO vs CBO

- **ABO** (Ad Set Budget Optimization) : budget fixe par ad set → chaque crea est reellement testee. Ideal pour **trouver les creas gagnantes**. Plus cher (10 pubs × 20 EUR = 200 EUR).
- **CBO** (Campaign Budget Optimization) : budget global distribue par Meta → economise du budget mais certaines creas ne sont jamais testees. Ideal pour **scaler** ([[arbre-decision-scaling]]) ou tester un **gros volume de statiques**.

## Les 2 structures de lancement

**Option 1 — compte sans limite (130 EUR/jour)** : 2 campagnes.
- ABO videos 80 EUR/j : 4 ad sets Broad × 20 EUR ; 2 pubs/ad set = meme video, 2 hooks differents (seules les 3 premieres secondes changent) → 4 videos + 4 variantes de hook.
- CBO images 50 EUR/j : 10 ad sets Broad, 1 image differente par ad set.

**Option 2 — compte limite (40-50 EUR/jour)** : 1 seule CBO mixte 50 EUR/j, 8 ad sets Broad = 5 images + 3 ad sets × 2 videos.

## Granularite interne de l'ABO (coachings 085/086 — regle absente des lecons)

- **1 video = 1 ad set.** Dans un ad set : **2 pubs maximum (3 a la limite) = la MEME video avec 2 hooks differents** (seules les 3 premieres secondes changent).
- **2 acteurs differents = 2 videos differentes = 2 ad sets** (pas 2 pubs dans le meme ad set). Une « pub differente » = script + plans + acteur changent ; changer seulement le hook/CTA = variante de la meme video, elle reste dans le meme ad set.
- **Ne jamais dupliquer une pub si le hook ne change pas** : ca divise le budget pour rien.
- **Jamais de mix video + image dans un meme ad set.**
- Meta n'equilibre PAS a l'interieur de l'ad set : sur 20 EUR, il met ~3-4 EUR sur la variante faible et le reste sur l'autre — c'est normal. En revanche, des ad sets a **quelques centimes apres 48 h** = signature d'une CBO deguisee, pas d'une ABO → verifier le niveau du budget.

## ⭐ Deux structures distinctes : VIDEO et STATIQUE (coaching 150)

La structure « 4 ad sets × 2 hooks, 2 creas max par ad set » est la structure **VIDEO**. En full statique, elle est differente :

| | Video | Statique |
|---|---|---|
| Structure | 4 ad sets × 2 ads (2 hooks) | **~10 statiques dans UNE CBO** |
| Budget | 20 EUR/ad set | **60 EUR/jour par CBO** |
| Budget par crea | ~20 EUR | ~5-6 EUR |

**C'est le mix de formats du concurrent qui decide** : s'il a **70 % (voire 95 %) de statiques** dans sa bibliotheque, on lance **full statique, sans ABO video**, pour aller vite.

⚠️ **Une seule crea dans une CBO n'est plus du testing, c'est du scaling deguise.** Meta est force de depenser tout le budget sur l'unique crea → **le CPM explose** (55 EUR observe). Seuil de bascule constate : 50 EUR/jour sur une seule crea. « Ce n'est pas un testing, c'est un scaling, parce que Meta n'a qu'une crea pour depenser 50 euros » [1:08:17].

## ⭐ Le test de funnel a variable unique : 2 CBO clones (coaching 150)

Protocole de diagnostic, pas simple lecture de colonnes : **memes creas, meme budget, deux CBO** — l'une pointe vers la **page produit**, l'autre vers l'**advertorial**.

- Si les **CPC sont identiques** sur les deux → la crea est **hors de cause**, c'est prouve.
- L'ecart de **cout par ajout au panier** isole alors la responsabilite de la **page**.

Regle de routage qui en decoule : **une statique porte moins d'information qu'une video** → elle doit atterrir sur un **advertorial/listicle** ; une video peut aller **directement en page produit**. C'est exactement le routage qu'appliquait le concurrent analyse, et qui avait ete manque a l'analyse initiale.

💸 A noter pour le GATE BUDGET : ce protocole coute **60 EUR × 2 = 120 EUR/jour**.

## ⭐ La contrainte qui explique tout : 2 creas MAXIMUM par ad set (live 144)

C'est le budget qui impose la structure. A **20 EUR/jour par ad set**, si l'on laisse Meta repartir ces 20 EUR sur 4 ou 5 creas, **aucune n'accumule assez de depense pour etre analysable**.

« Deux creas maximum dans un ad set, parce qu'on vient depenser 20 EUR — si on met la possibilite a Facebook de depenser ces 20 EUR sur 4 ou 5 creas, on n'aura pas assez depense pour analyser » [36:42].

Repartition typique et acceptable : une crea prend ~14 EUR, l'autre ~3 EUR — c'est deja suffisant pour trancher.

**Et le choix ABO/CBO depend du COMPTE, pas du produit** : certains BM performent mieux en ABO, d'autres en CBO. Ce n'est donc pas une regle fixe mais une **preference par defaut a valider sur son propre compte**. Le formateur ajoute que ce choix n'est pas le 20 % de Pareto — le vrai levier reste **la qualite des creas et du site**.

## ⭐ Precision structurelle : « 4 creas » = 4 ad sets × 2 ads (live 143)

Correction importante — les 4 creas du lancement ne sont **pas** dans un seul ad set :

> **4 videos distinctes → 4 ad sets → 2 ads par ad set = la meme video avec 2 hooks differents.**

Soit **8 objets « ad » affiches dans le gestionnaire, pour 4 videos reelles**. Le 2e hook est un **A/B test de hook pur** : tout le reste de la video est identique.

« Toujours 2 ads par ad set, et tu A/B test 2 hooks. Au total il te faut au minimum 4 videos, donc ca va te faire 4 ad sets » [50:25].

**Jamais 5-6 ads dans un ad set a 20 EUR/jour** — le budget se diluerait.

Corollaire sur les hooks : le hook **n'est pas transferable d'un produit a l'autre** (il depend du niveau de conscience du probleme), mais il **est transferable entre 2 ads du meme produit** — c'est precisement la variable qu'on teste.

## Volume reel de creas (coaching 085)

Le « 4 × 20 EUR » est un **plancher, pas une cible** : minimum 4 videos differentes, **cible reelle 10**. Budget testing 80-100 EUR/jour minimum, **200 EUR/jour optimal** ; la structure de 086 depense 100-150 EUR/jour.

Justification chiffree : **sur 10 ads lancees, 3-4 prennent en testing ; sur ces 4, ~2 seulement supportent le scaling.** Avec 4 creas on joue statistiquement 1 a 1,5 gagnante. « Meta Ads, c'est un jeu de volume » (085, [1:07:32]).

## Position la plus recente (coaching 088, juillet 2026) — le choix ABO/CBO est SECONDAIRE

« Que tu fasses une ABO ou une CBO, si tu as des creas winneuses, elles vont etre winneuses. » Le critere de decision devient le **plafond de depense du compte**, pas le format de crea :

- Compte plafonne (<= 50 EUR/jour) → **CBO directe**.
- Plafond leve → **ABO**, pour forcer Meta a depenser sur chaque crea produite.

Interdit permanent en revanche (coaching 087) : **ne JAMAIS scaler en ABO** — les ad sets se cannibalisent et « tu forces Meta a depenser partout, au bout d'un moment il n'y arrive pas » [32:08]. ABO pour tester, CBO pour scaler.

## Evolution de la doctrine CBO (contradiction datee, conservee)

- **Novembre 2025 (085)** : « je ne recommande pas du tout les CBO en testing » — la CBO concentre le budget sur un seul ad set et en « zappe » d'autres qui auraient marche.
- **Fevrier 2026 (086)** : « une ABO avec vos videos et **une CBO avec les statiques** » — la repartition par format devient la regle.
- Mode degrade (compte plafonne) : **uniquement une CBO a 50 EUR**.

## Reglages de lancement

- Objectif **Vente/Achat** toujours (jamais trafic/interaction/leads — un CPC ultra-bas sans vente = mauvais objectif).
- Audience **Broad total** : 0 interet, tous ages, tous genres — « l'algorithme suffit ». (Contradiction conservee : les interets restent efficaces en scaling/extension d'audience, [[arbre-decision-scaling]].)
- Evenement de conversion = **Achat** (Purchase) meme si grise.
- Placements **Advantage+** (automatiques), ne pas toucher en testing.
- Pays FR (+BE+CH). **Demarrage programme le lendemain a 00:00** (Meta a besoin de la journee complete).
- Format **Original** (pas le carre recommande, sinon sous-titres coupes) ; musique desactivee sur les images IA ; ad copy inspiree du concurrent ([[meta-ads-library-recherche]]) ; CTA Acheter.
- Naming : `ABO – FR – [Produit] – Testing`, ad sets `FR – Broad – Pub1`, pubs `Pub1.1`/`Pub1.2`.

« Les recommandations Facebook, ecoutez-les pas : leur but c'est de vous faire depenser le plus possible » (075). Prerequis compte : [[compte-pub-restreint]] ou [[compte-agence-meta]].
