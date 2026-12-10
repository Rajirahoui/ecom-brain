---
type: playbook
title: PLAYBOOK — Pipeline usine (niche → store live)
updated: 2026-07-07
tags: [ecom, playbook]
---

# 📖 PLAYBOOK — Pipeline usine : niche → store Shopify live

> La méthode. Une niche = une passe complète. Chaque étape nomme son cerveau, ses skills, son livrable et son critère de sortie.
> Reprise de session : « où en sommes-nous » → [[🗂️ DASHBOARD]], reprendre à l'étape marquée.

---

## Vue d'ensemble

```
étape                    livrable                      cerveau propriétaire
────────────────────────────────────────────────────────────────────────────
0 anti-doublon          → niche pas déjà en usine      [04 NICHE]
1 intake + validation   → GO/NO-GO + Niches/<niche>/   [04 NICHE]  grille par canal : Meta ≠ Google
1b teardown concurrents → patterns marché + brief carousels [03 TECHNIQUE] Teardown concurrents (recette)
2a marque               → BRIEF § 0 (une marque/niche) [02 CRÉATION] marque
2b persona (RACINE)     → BRIEF § 1-3, 5-8 rempli      [02 CRÉATION] persona
3 offre                 → section offre du BRIEF       [02 CRÉATION] offres
4 blueprint design      → Blueprint store              [03 TECHNIQUE] design
5 copy                  → tous les textes              [02 CRÉATION] copy
6 build Shopify (MCP)   → store DRAFT complet          [03 TECHNIQUE] Recette build Shopify (MCP)
7 passe SEO + GEO + GMC → on-page, schema, flux approuvé [01 INTENTION]
8 SHIP GATE             → GO / NO-GO                   [00 MÈRE] Brand → CRO → SEO → Perf
9 lancement             → plan acquisition actif       [05 META] payant · [01 INTENTION] organique/Google
10 feedback loop        → data réelle → wiki           [mode INTELLIGENCE]
```

Règle full-auto : Claude exécute tout. Une seule étape manuelle incompressible : **signer le lien de création du store** (étape 6.1). Validation Raji avant live (étape 8) — même logique que le mode brouillon Vinted.

---

## Étape 0 — Anti-doublon

- Lire [[🗂️ DASHBOARD]] : la niche (ou une voisine) est-elle déjà en usine, live, ou abandonnée ?
- Abandonnée = lire la raison. On n'y retourne pas sans nouvelle donnée.
- **Sortie :** niche confirmée nouvelle → étape 1. Sinon → stop, reporter.

## Étape 1 — Intake niche

- Créer `Niches/<niche>/` + y copier [[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)]] vide.
- Noter la ligne dans le DASHBOARD (statut : `brief`).
- Interroger le wiki : « qu'est-ce qu'on sait déjà sur cette niche / ce persona / ces concurrents ? » (`query`). Tout acquis antérieur = avance gratuite.
- **Sortie :** dossier niche créé, connaissances existantes chargées.

## Étape 1b — Teardown concurrents (FR + international)

- Recette complète : `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Teardown concurrents (recette)` — une passe, cinq blocs : 10 concurrents FR (5 SERP + 5 TrendTrack), funnel A→Z (home → fiche → panier → checkout, bundles, upsells), créas pub (Meta Ad Library + Google Ads Transparency, carousels slide par slide), benchmark international US/UK/DE/IT/ES (VPN, top 3/pays, test des 10 % de trafic FR), agrégation ≥6/10 = standard marché.
- **Sortie :** `Niches/<niche>/teardown/` (`Patterns marché.md`, `Brief carousels.md`, screenshots) + notes wiki. Consommée par l'offre (étape 3), le blueprint (étape 4) et les ads (étape 9).

## Étape 2 — Marque + Persona → BRIEF NICHE (la racine)

### 2a — Marque (avant le persona, jamais après)

- Cerveau : `02_CERVEAU_CREATION_ET_CONVERSION/marque`. **Une niche = une marque = un store.**
- Remplir le **BRIEF § 0** : nom + domaine (vérifier disponibilité et antériorité INPI/EUIPO), mission étroite, valeurs (5 max — les 3 premières descendent du gate et se recopient), positionnement + anti-positionnement, voix, promesse.
- Ce qui **ne** se décide pas ici parce que c'est vrai de tous les stores — entité juridique, refus non négociables, planchers de service : `00_CERVEAU_MERE/01_Constantes_Operateur`.
- **Sortie :** BRIEF § 0 complet. Critère : le positionnement échoue au test de substitution (remplacer le nom par celui d'un concurrent → la phrase devient fausse).

### 2b — Persona (la racine d'artefact)

- Cerveau : `02_CERVEAU_CREATION_ET_CONVERSION/persona`. C'est l'étape la plus importante du pipeline — tout le reste consomme son output.
- Skills : `marketing-skills:customer-research` · `marketing-skills:marketing-psychology` · `deep-research` (marché + vocabulaire réel) · `marketing-skills:competitor-profiling` · `keyword-research` (langage de recherche).
- Remplir le BRIEF **§ 1-3 et § 5-8** : persona, awareness/sophistication, angle, preuve, seo, direction_art. Le § 4 (offre) est l'étape 3.
- La voix arrêtée en 2a se **dérive du persona** : les mots signature sortent du vocabulaire relevé sur le terrain, ils ne s'inventent pas. Si le persona contredit la voix, on revient au § 0 — c'est la seule boucle arrière tolérée.
- **Sortie :** `Niches/<niche>/BRIEF NICHE.md` rempli. Critère : un inconnu pourrait écrire une pub crédible pour ce persona en lisant le BRIEF seul.

## Étape 3 — Offre

- Cerveau : `02_CERVEAU_CREATION_ET_CONVERSION/offres`. Consomme le BRIEF (douleurs, prix psychologique, objections).
- Skills : `marketing-skills:pricing-strategy` · `marketing-skills:marketing-psychology` · `marketing-skills:lead-magnets`.
- Produit : prix, stack de valeur, bundle, garantie, mécanisme d'urgence **réel** (jamais de faux compteur).
- **Sortie :** section `offre` du BRIEF remplie + variantes A/B notées.

## Étape 4 — Blueprint design

- Cerveau : `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design`. Consomme le BRIEF (direction_art, preuve, persona).
- Skills : `ui-ux-pro-max` (style, palette, typo, layout) · `marketing-skills:page-cro` · `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Design tokens`.
- Produit : `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Blueprint store (template)` rempli — pages, ordre des sections, tokens, wireframe descriptif.
- **Sortie :** `Niches/<niche>/Blueprint store.md`. Critère : chaque section justifiée par un champ du BRIEF.

## Étape 5 — Copy

- Cerveau : `02_CERVEAU_CREATION_ET_CONVERSION/copy`. Consomme le BRIEF (vocabulaire, angle, objections) + le blueprint (quels textes où).
- Skills : `marketing-skills:copywriting` · `marketing-skills:copy-editing` · `humanizer` (zéro odeur IA) · `seo-content-writer`.
- Produit : hero, titres + descriptions produits, FAQ, pages légales/rassurance, emails transactionnels.
- **Sortie :** `Niches/<niche>/Copy.md` — chaque bloc mappé à une section du blueprint.

## Étape 6 — Build Shopify (MCP)

- Recette pas-à-pas : `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP)`.
- 6.1 **Étape manuelle unique** : `get-new-store-previews` → Raji choisit + signe → store réel.
- 6.2 `switch-shop` + `get-shop-info` (vérifier le bon store AVANT d'écrire).
- 6.3 Produits en `DRAFT` (create-product), collections, images, menus/pages via `graphql_mutation`, thème selon blueprint, discount de lancement (`create-discount`).
- Images produit : `nanobanana` (gemini_generate_image / gemini_edit_image) — produit fidèle.
- **Sortie :** store complet en brouillon (mot de passe activé), rien de live.

## Étape 7 — Passe SEO + Merchant Center

### 7a — SEO / GEO

- Skills : `claude-seo:seo-ecommerce` (schema produit, shopping) · `claude-seo:seo-schema` · `meta-tags-optimizer` · `keyword-research` (validation) · `marketing-skills:ai-seo` (citations IA) · `claude-seo:seo-technical`.
- Titres/meta/alt/schema JSON-LD sur chaque page. Maillage collections ↔ produits.
- IA de Google (Aperçus IA, Mode IA) : checklist de `01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Regles_Google_IA_Recherche` § 6. Pour Google, GEO = SEO : pas de `llms.txt` ni de balisage « spécial IA » à prévoir.
- **Sortie :** checklist SEO du SHIP GATE pré-validée.

### 7b — Merchant Center (si canal Google)

- Méthode complète : `01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Merchant_Center_et_Flux_Produit`.
- **GMC n'est pas une étape d'ads, c'est une condition d'existence** : pages légales → compte vérifié → domaine revendiqué → flux synchronisé → produits approuvés. Chaque flèche est bloquante, et une suspension se lève en semaines.
- Le piège dropshipping : **délai décomposé** (traitement + acheminement), identique au mot près entre la page Livraison, le paramétrage GMC et le champ `shipping` du flux. Le délai vient d'une **commande test reçue**, jamais du fournisseur.
- Activer les **fiches gratuites** — le seul trafic Google qui ne coûte rien.
- **Sortie :** produits approuvés, zéro refus non traité, liaison GMC ↔ Google Ads active.

## Étape 8 — SHIP GATE (GO / NO-GO)

- Dérouler `00_CERVEAU_MERE/05_SHIP GATE` dans l'ordre : **Brand → CRO → SEO → Perf**.
- Présenter le résultat à Raji : screenshots + checklist + ce qui rate.
- **GO de Raji = seul déclencheur du live** (produits → `ACTIVE`, mot de passe retiré).
- **Sortie :** store live, DASHBOARD → `live`.

## Étape 9 — Lancement

- Cerveau : `05_CERVEAU_META_ADS/00_Cerveau META`. Consomme le BRIEF (canaux où le persona traîne, angle).
- Skills : `marketing-skills:launch-strategy` · `paid-ads` · `ad-creative` · `social-content` · `email-sequence` · `analytics-tracking` (plan de mesure AVANT le premier euro d'ads) · `ab-test-setup`.
- **Sortie :** plan 30 jours + créas + tracking en place.

## Étape 10 — Feedback loop (l'usine apprend)

- J+7 / J+30 : `run-analytics-query` (sessions, conversion, AOV, top produits).
- Ce qui a marché/raté → `raw/` (export) → ingest wiki : offre gagnante, copy qui vend, pattern CRO, teardown de sa propre niche.
- MAJ DASHBOARD + [[📜 Journal sessions]].
- **Sortie :** le store N+1 part plus intelligent que le store N.

---

## Statuts DASHBOARD

`brief` → `offre` → `design` → `copy` → `build` → `seo` → `gate` → `live` → `feedback` · (`abandonnée` + raison)

## Règles transverses (rappel)

- 🚦 `00_CERVEAU_MERE/05_SHIP GATE` — intégré au build, pas seulement vérifié à la fin.
- 🔁 Anti-doublon — étape 0 obligatoire.
- 🧠 Le BRIEF NICHE est la seule source persona — un cerveau qui improvise un persona a tort par définition.
