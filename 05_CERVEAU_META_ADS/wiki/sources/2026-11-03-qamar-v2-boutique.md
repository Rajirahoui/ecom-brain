---
type: source
title: Qamar Ecom v2 — Module 4 Création de la boutique (9 vidéos) + Créative IA 051
created: 2026-11-03
updated: 2026-11-03
tags: [meta-ads, formation, qamar-ecom, v2, boutique, shopify, ia]
sources: [[2026-11-03-qamar-v2-boutique]]
---

# Qamar Ecom v2 — Module 4 Création de la boutique

**Fait foi sur la v1** ([[05_CERVEAU_META_ADS/wiki/sources/2026-07-20-qamar-boutique-module|2026-07-20-qamar-boutique-module]]). Transcriptions : `raw/formation-qamar-ecom-v2/033` à `041` (~2 h 30). Formateur du module : **Malcom** (« Malkol » [041 11:18], probablement l'invité IA du coaching 138 — non confirmé) ; l'intro 033 (Ismail) reprend presque mot pour mot la v1. Produit fil rouge : **Soreva**, stick anti-acné / cicatrices à 24,99-29,99 € ; concurrent copié : « Plune ». La recette exécutable est la checklist : [[05_CERVEAU_META_ADS/_Ressources/Checklist - Création boutique testing]]. Confiance : `cited`.

**Vidéo 051 (Créative IA, « 1 - Créa statiques »)** : **doublon exact** de la v1 067 (« Créa stratiques », même durée 08:34, mêmes exemples) — rien de nouveau, déjà couvert par [[creatives-ia]] et [[creas-statiques]].

Coquilles : « XField » = Higgsfield · « Nemlix » = Namelix · « Z-O-H-2-O » = Zoho · « RapiBundle / Rappi / RAPID » = Rapi Bundle · « coat » = quote (devis) · « Sous-titrage Société Radio-Canada » = hallucination de la transcription.

## Ce qui change en une phrase
La boutique ne se monte plus sur le thème Dawn modifié de la formation avec des blocs fournis, mais sur **Horizon natif** en **faisant reproduire par l'IA chaque section et chaque bloc de la page du concurrent** (captures → code Liquid), avec des **visuels du concurrent régénérés** par IA (reference sheet + Google Flow). Nouveaux outils : Alibaba Lens, FireShot, TrendTrack Magic Tools, ParcelPanel, Rapi Bundle, Zoho.

## Changements vs v1
| Sujet | v1 | v2 (fait foi) |
|---|---|---|
| Méthode | structure type de la formation, calquer le funnel | **reproduire section par section** la page du concurrent avec un LLM (« site en 1 h ») |
| Thème | Dawn modifié (import zip, sections fournies) | **Horizon** natif ; blocs « Liquid personnalisé » et fichiers `sections/*.liquid` générés |
| Contenu concurrent | « éviter au maximum » (DMCA) | 033 le dit encore, mais 035/037 font **télécharger toutes ses images et les régénérer** (contradiction interne) |
| Images | AliSave, détourage, fond gris + ombre, JPEG < 500 Ko | reference sheet + **Google Flow** (Nano Banana Pro, 1:1), même ordre que le concurrent |
| Logo / palette | Looka + icône ; 5 teintes, jamais de rouge | logo LLM nom seul Montserrat ; **couleurs du concurrent** |
| Prix | x3 mini, plancher 25-30 € (≥ 29 € conseillé) | **x3,5 mini sur le coût usine (Alibaba Lens), plancher 24,99 €** [035 13:53-14:35] |
| Prix barré | ≈ -40 %, plafond -40/-50 % | réduction « cohérente » (34,99 → 24,99) |
| Forfait Shopify | ~32 €/mois | offre partenaire 1 €/mois × 3 mois, Basic |
| Email | hello@/contact@ | Gmail au nom de la marque ou **Zoho** |
| Bundle | Moon Bundle (QAMAR30), 2 paliers, % de remise, toujours au-dessus de l'ATC | **Rapi Bundle** (QAMAR20), **3 paliers copiés**, prix fixes finissant par 5/9, pas d'abonnement en testing |
| Avis | Stamped ou Judge.me, CSV rempli à la main | **Judge.me seul**, CSV rempli par **ChatGPT** à partir de captures de plusieurs fournisseurs ; demande d'avis à 20 j ; toujours **aucune mention d'origine** |
| Suivi de commande | absent | **ParcelPanel** « impératif » (mode Dropshipping off), lien dans le menu |
| Checkout | logo + bouton | + **image de réassurance** Canva |
| Panier | tiroir | tiroir + icônes paiement, **pas d'upsell en testing** |
| Blog / FAQ | 3 articles ChatGPT ; FAQ à la main 8-10 questions | **2 articles HTML sourcés** (SEO + réassurance) ; FAQ générée en HTML |
| Cookies | non traité | **bandeau à supprimer** (annoncé) ⚖️ |
| Sourcing | AliExpress (≥ 4,8, 50-100 ventes) → DSers (gratuit) → agent (ERP, avance ~500 €) | AliExpress **Choice** → DSers (**essai 14 j**) → agent dès 10 commandes/jour, devis WhatsApp, **COGS = produit + fret poids/volume**, **taxe UE 3 €** |
| Pages légales, paiements, livraison | phases 5-6 | **vidéo de paramétrage annoncée, pas encore publiée** → v1 conservée en attendant |

## Concepts nouveaux (résumés ici)
- **Bloc Liquid vs section Liquid** : le bloc (« Liquid personnalisé ») vit dans la colonne produit et n'est pas exporté avec le thème ; la section est un fichier du thème (`{% schema %}` + `presets` obligatoires), réutilisable d'une boutique à l'autre [036 18:19-19:06].
- **Double source concurrent + fournisseur** : donner les deux pages à l'IA pour détecter les promesses mensongères du concurrent et ne pas les reprendre (réduit aussi les retours) [036 03:34-06:52]. Point conforme et utile.
- **Bundle = panier moyen + marge** : le fret se mutualise (coût ~3 € l'unité, ~3,50-4 € les deux) ; types d'offres : BOGO, B2G2, quantity break (30/50/65 €), cadeau, e-book offert ; « pas d'offre gagnante en soi » [039 01:24-04:33].
- **Taxe UE de 3 €** par petit colis à intégrer au COGS [041 02:53] (`asserted` : droit de douane forfaitaire sur les petits colis, à vérifier).

## Contradictions internes v2 (conservées)
- « Éviter au maximum le contenu des concurrents » [033] vs « télécharger toutes les photos du concurrent » [035 07:22] et page « vraiment identique » [037 00:13].
- Agent « à partir de 10 commandes/jour » [041 00:55] vs « d'autres dès 0 » (module 1, [017 12:38]).

## Alertes conformité (factuelles)
- **Bandeau cookies supprimé** avec un Pixel Meta : illégal dans l'UE (consentement préalable, ePrivacy, art. 82 LIL, sanctions CNIL) et contraire aux conditions Meta Business Tools. **Alerte majeure** — non retenu dans la checklist.
- **Avis** : avis de plusieurs fournisseurs + Amazon, réécrits par IA, emails inventés, présentés comme ceux de la boutique ; avis du concurrent « régénérés avec des hommes » [037 01:39] = témoignages fabriqués. Faux avis (C. conso L121-4) + obligation d'information sur la vérification (L111-7-2). Version conforme : [[avis-importes-et-conformite]].
- **Prix barrés jamais pratiqués** (34,99 « prix auquel on aurait pu le vendre » [036 01:32] ; 57 € et 89,99 € du bundle) : illégal (L112-1-1, prix le plus bas des 30 derniers jours).
- **Visuels du concurrent régénérés** et **packaging à notre logo** alors que le produit livré est générique : œuvre dérivée (DMCA, parasitisme) et image non conforme au produit (pratique trompeuse).
- **Cosmétique « traitement acné / remodelage des cicatrices »** + articles de blog « médicaux » générés : allégations thérapeutiques interdites pour un cosmétique (Règl. 1223/2009, 655/2013), politique santé Meta ; vérifier chaque source citée par l'IA.
- **Image de checkout** et « livraison rapide » : seulement des faits vrais (délai DSers affiché 6-13 j).
- **Garantie copiée (60 j)** : à honorer, en plus de la rétractation 14 j et de la garantie légale de conformité 2 ans.
- Point positif : contre-vérification par la page fournisseur, refus de la section « vu dans les magazines » (« généralement c'est faux »).

## Pages liées
[[05_CERVEAU_META_ADS/_Ressources/Checklist - Création boutique testing]] · [[avis-importes-et-conformite]] · [[sourcing-aliexpress-1688]] · [[valeur-percue-marge-x3]] · [[offre-rarete-urgence-trust]] · [[contenu-original-meta]] · [[litiges-processeurs-de-paiement]] · [[trendtrack]]
