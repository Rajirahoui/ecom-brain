---
type: ressource
title: Skills — carte d'intégration (skills & MCP par étape du pipeline)
updated: 2026-07-07
tags: [ecom, skills, mcp, pipeline, integration]
---

# 🧰 Skills — carte d'intégration

> LA carte qui branche l'usine sur l'écosystème réel de Claude Code : quel skill/MCP à quelle étape, invoqué comment, produit quoi.
> Pipeline de référence : [[📖 PLAYBOOK]]. Schéma général : [[CLAUDE.md]]. Résultat par niche : `Niches/<niche>/`.

---

## 1. Comment invoquer

| Type | Invocation | Exemple |
|---|---|---|
| **Skill** | outil `Skill` avec le **nom exact** (préfixe plugin inclus) | `marketing-skills:copywriting` · `claude-seo:seo-ecommerce` · `keyword-research` (standalone, sans préfixe) |
| **MCP Shopify** | outils directs, appelés tels quels | `create-product` · `switch-shop` · `run-analytics-query` |
| **MCP Figma / nanobanana** | outils directs | `generate_design` · `gemini_generate_image` |

Règles :

1. **Le cerveau ORCHESTRE, le skill EXÉCUTE sa spécialité.** Le cerveau (`_Brains/`) fournit le contexte (les champs du [[_Templates/BRIEF NICHE (template)]]), choisit le skill, valide l'output contre le BRIEF et le GATE HALAL. Le skill fait le travail spécialisé.
2. **Ne jamais réécrire à la main ce qu'un skill fait mieux.** Écrire soi-même une séquence email alors que `marketing-skills:email-sequence` existe = erreur de méthode.
3. **Nom exact ou rien.** Un nom de skill inventé échoue. Cette carte est la liste blanche ; en cas de doute, chercher ici, pas deviner.
4. Tout output d'un skill passe le filtre [[_Ressources/Conformité HALAL (e-commerce)]] avant d'entrer dans un livrable (les skills marketing génériques proposent volontiers fausse urgence / faux avis → on coupe).
5. MCP Shopify : `switch-shop` puis `get-shop-info` **avant toute écriture** — multi-stores oblige.

---

## 2. Table maîtresse — pipeline 0→10

| Étape | Pilote | Skills (noms exacts) | MCP | Output attendu |
|---|---|---|---|---|
| **0 anti-doublon** | [[🗂️ DASHBOARD]] | — (lecture DASHBOARD + wiki) | `search_products` (si doute sur un store existant) | Niche confirmée nouvelle, ou stop |
| **1 intake niche** | [[📖 PLAYBOOK]] | mode INTELLIGENCE `query` sur [[wiki/index]] · `deep-research` (scan marché si niche inconnue) | — | `Niches/<niche>/` créé, BRIEF vide copié, acquis wiki chargés |
| **2 persona → BRIEF** | [[_Brains/persona]] | `marketing-skills:customer-research` · `marketing-skills:marketing-psychology` · `marketing-skills:competitor-profiling` · `deep-research` · `keyword-research` · `serp-analysis` | — | [[_Templates/BRIEF NICHE (template)]] rempli (sauf offre) + teardowns → [[_Templates/Teardown concurrent (template)]] |
| **3 offre** | [[_Brains/offres]] | `marketing-skills:pricing-strategy` · `marketing-skills:marketing-psychology` · `marketing-skills:lead-magnets` · `marketing-skills:referral-program` | (`create-discount` exécuté à l'étape 6) | Section `offre` du BRIEF : prix, stack, garantie, urgence RÉELLE, variantes A/B |
| **4 blueprint design** | [[_Brains/design]] | `ui-ux-pro-max:ui-ux-pro-max` · `marketing-skills:page-cro` · `marketing-skills:form-cro` · `marketing-skills:popup-cro` · `marketing-skills:site-architecture` | Figma `generate_design` (maquettes) · `get_screenshot` · `create_new_file` | [[_Templates/Blueprint store (template)]] rempli + [[_Ressources/Design tokens (système)]] instanciés |
| **5 copy** | [[_Brains/copy]] | `marketing-skills:copywriting` · `marketing-skills:copy-editing` · `humanizer:humanizer` · `seo-content-writer` · `marketing-skills:product-marketing-context` · `marketing-skills:email-sequence` | — | `Niches/<niche>/Copy.md` : hero, produits ([[_Templates/Page produit (template)]]), FAQ, légal, emails |
| **6 build Shopify** | [[_Ressources/Recette build Shopify (MCP)]] | `shopify-plugin:shopify-liquid` (thème) · `shopify-plugin:shopify-custom-data` (metafields) · `playwright-cli` (vérif visuelle) | `get-new-store-previews` (→ **Raji signe**) · `switch-shop` · `get-shop-info` · `create-product` (DRAFT) · `update-product` · `create-collection` · `add-to-collection` · `set-inventory` · `create-discount` · `graphql_mutation` / `graphql_query` / `graphql_schema` · `search_docs_chunks` · `validate_graphql_codeblocks` · nanobanana `gemini_generate_image` / `gemini_edit_image` / `set_aspect_ratio` (images, règles halal) | Store complet en DRAFT, mot de passe activé, rien de live |
| **7 passe SEO** | § 4 ci-dessous | `meta-tags-optimizer` · `on-page-seo-auditor` · `claude-seo:seo-schema` · `schema-markup-generator` · `claude-seo:seo-ecommerce` · `claude-seo:seo-technical` · `keyword-research` · `marketing-skills:ai-seo` | `update-product` · `graphql_mutation` (metafields SEO, pages) | Checklist SEO du SHIP GATE pré-validée |
| **8 SHIP GATE** | [[_Ressources/SHIP GATE (checklist)]] | § 5 ci-dessous : `playwright-cli` · `claude-seo:seo-visual` · `marketing-skills:page-cro` · `claude-seo:seo-page` · `claude-seo:seo-technical` | `bulk-update-product-status` (DRAFT→ACTIVE **après GO Raji**) | Verdict 5 gates + screenshots → **GO de Raji = seul déclencheur du live** |
| **9 lancement** | [[_Brains/marketing]] | `marketing-skills:launch-strategy` · `marketing-skills:paid-ads` · `marketing-skills:ad-creative` · `marketing-skills:social-content` · `marketing-skills:email-sequence` · `marketing-skills:analytics-tracking` · `marketing-skills:ab-test-setup` · `marketing-skills:image` · `marketing-skills:video` | nanobanana (visuels ads, règles halal) · `create-discount` (promo lancement réelle) | [[_Templates/Plan lancement (template)]] rempli : plan 30 j + créas + plan de mesure |
| **10 feedback loop** | mode INTELLIGENCE | `performance-reporter` · `rank-tracker` · `alert-manager` · `dataviz` (visualiser les exports) | `run-analytics-query` · `list-orders` · `list-customers` | Export → `raw/` → ingest wiki : offre gagnante, copy qui vend, patterns CRO |

---

## 3. Détail par cerveau

### [[_Brains/persona]] (étape 2 — produit le BRIEF)

| Skill | Quand / produit → atterrit dans |
|---|---|
| `marketing-skills:customer-research` | Dès l'ouverture de la niche. Produit : méthode + questions de mining (avis, Reddit, TikTok) → sections **Persona** (douleurs, désirs, vocabulaire exact, objections) du BRIEF. |
| `marketing-skills:marketing-psychology` | Après le mining, pour interpréter. Produit : biais/leviers applicables à CE persona → **Awareness & sophistication** + **Angle** du BRIEF. |
| `marketing-skills:competitor-profiling` | Une fois 3-5 concurrents identifiés. Produit : profil angle/prix/faiblesse par concurrent → table **Concurrents** du BRIEF + un [[_Templates/Teardown concurrent (template)]] par concurrent sérieux. |
| `deep-research` | Niche inconnue du wiki, ou claim à vérifier. Produit : rapport sourcé (marché, vocabulaire réel) → BRIEF + à ingérer dans le wiki après (section **Sources** du BRIEF). |
| `keyword-research` | En fin de brief. Produit : mots-clés + volume + intention → table **SEO** du BRIEF. |
| `serp-analysis` | Sur les 3-5 mots-clés principaux. Produit : qui gagne et avec quel format → affine **Sophistication** + table **SEO**. |

### [[_Brains/offres]] (étape 3)

| Skill | Quand / produit → atterrit dans |
|---|---|
| `marketing-skills:pricing-strategy` | Avec le prix psychologique du BRIEF en entrée. Produit : prix, ancrage, structure → `offre.prix`, `prix_barre_justifie` (seulement si VRAI). |
| `marketing-skills:marketing-psychology` | Pour la construction du stack. Produit : ordre de présentation valeur/garantie → `offre.stack_valeur`, `offre.garantie`. |
| `marketing-skills:lead-magnets` | Si la niche supporte une capture email avant achat. Produit : aimant (guide, quiz) → `offre.bundle` ou plan lancement. |
| `marketing-skills:referral-program` | Post-lancement seulement (il faut des clients). Produit : mécanique de parrainage → plan étape 9/10. |
| Filtre systématique | Toute urgence proposée par un skill passe le test `urgence_reelle` du BRIEF — compteur bidon = coupé (GATE HALAL). |

### [[_Brains/design]] (étape 4)

| Skill / MCP | Quand / produit → atterrit dans |
|---|---|
| `ui-ux-pro-max:ui-ux-pro-max` | En premier, avec `direction_art` du BRIEF en entrée. Produit : style, palette, typo, layout → [[_Ressources/Design tokens (système)]] instanciés + Blueprint. |
| `marketing-skills:page-cro` | Sur le wireframe page produit. Produit : ordre des sections, above-the-fold → Blueprint (sections justifiées par `persona.objections` + `angle`). |
| `marketing-skills:form-cro` | Formulaires (newsletter, contact). Produit : champs minimaux → Blueprint. |
| `marketing-skills:popup-cro` | Si popup prévu (exit intent, capture). Produit : déclencheur + design — jamais de fausse urgence (HALAL). |
| `marketing-skills:site-architecture` | Structure collections/pages/menus. Produit : arborescence → Blueprint + prépare le maillage SEO (étape 7). |
| Figma `generate_design` / `get_screenshot` / `create_new_file` | Maquette avant build quand la page est complexe. Produit : mockup visuel à valider → `Niches/<niche>/assets/`. |

### [[_Brains/copy]] (étape 5)

| Skill | Quand / produit → atterrit dans |
|---|---|
| `marketing-skills:product-marketing-context` | En premier : charge le contexte produit/marché depuis le BRIEF. Produit : base commune pour tous les skills copy suivants. |
| `marketing-skills:copywriting` | Corps du travail. Produit : hero (calibré sur `awareness`), titres/descriptions produits, sections → `Copy.md`, mappé au Blueprint, dans le `vocabulaire` du BRIEF. |
| `seo-content-writer` | Pages collections + contenu long. Produit : textes optimisés sur les mots-clés du BRIEF → `Copy.md` + étape 7. |
| `marketing-skills:copy-editing` | Passe de relecture sur tout. Produit : copy resserrée, claire → `Copy.md` final. |
| `humanizer:humanizer` | Dernière passe obligatoire. Produit : zéro odeur IA dans le texte publié. |
| `marketing-skills:email-sequence` | Emails transactionnels + bienvenue. Produit : séquence → `Copy.md` § emails (transparence délai ≤ 30 j incluse). |

### [[_Brains/marketing]] (étape 9)

| Skill | Quand / produit → atterrit dans |
|---|---|
| `marketing-skills:launch-strategy` | En premier. Produit : plan 30 j séquencé sur `persona.ou_il_traine` → [[_Templates/Plan lancement (template)]]. |
| `marketing-skills:analytics-tracking` | AVANT le premier euro d'ads. Produit : plan de mesure (événements, UTM) → Plan lancement § tracking. |
| `marketing-skills:paid-ads` | Si budget ads. Produit : structure campagnes + audiences → Plan lancement (lancement effectif = manuel, cf § 7). |
| `marketing-skills:ad-creative` | Après paid-ads. Produit : scripts/hooks créas depuis `angle` + `angles secondaires` → Plan lancement + assets. |
| `marketing-skills:social-content` | Canal organique. Produit : calendrier posts dans le vocabulaire du persona → Plan lancement. |
| `marketing-skills:ab-test-setup` | Dès qu'il y a du trafic. Produit : plan de tests (une variable à la fois, `variantes_ab` du BRIEF d'abord). |
| `marketing-skills:image` / `marketing-skills:video` | Production des créas. Règles halal images appliquées (zéro visage d'homme, aucune femme). |
| `marketing-skills:cold-email` / `marketing-skills:co-marketing` / `marketing-skills:community-marketing` | Optionnels selon la niche (B2B-ish, partenariats, communauté existante). Produit : volets additionnels du Plan lancement. |

---

## 4. Étape 7 — passe SEO détaillée

Ordre d'exécution (chaque bloc écrit via `update-product` / `graphql_mutation`) :

1. **On-page** : `meta-tags-optimizer` (titles + meta descriptions uniques, mots-clés du BRIEF, variantes CTR) puis `on-page-seo-auditor` (audit Hn, alt text, placement mots-clés — corriger tout ce qui sort en priorité haute).
2. **Schema** : `claude-seo:seo-schema` (détection + validation) + `schema-markup-generator` (génération JSON-LD Product / Organization / BreadcrumbList / FAQ). Jamais d'`aggregateRating` sans avis réels (HALAL).
3. **E-commerce** : `claude-seo:seo-ecommerce` — schema produit complet, visibilité Google Shopping, gaps marketplace.
4. **Technique** : `claude-seo:seo-technical` — sitemap, robots.txt, canonicals, index, vitesse. Alimente directement le gate Perf.
5. **Contenu long terme** (post-live, trafic gratuit) : `keyword-research` (cluster autour de la niche) → `content-gap-analysis` (ce que les concurrents couvrent et pas nous) → `claude-blog:blog-write` (articles FR répondant aux requêtes longue traîne du BRIEF) → `geo-content-optimizer` (citations dans ChatGPT/Perplexity/AI Overviews — le SEO de 2026 inclut les moteurs IA).
6. **Suivi** (étape 10) : `rank-tracker` (positions sur les mots-clés du BRIEF) · `performance-reporter` (dashboard périodique) · `alert-manager` (alerte chute de position/trafic).

Complément : `marketing-skills:ai-seo` (stratégie citations IA au niveau store) · `internal-linking-optimizer` (maillage produits ↔ collections ↔ blog, une fois le contenu publié).

---

## 5. SHIP GATE outillé (étape 8)

Ordre strict [[_Ressources/SHIP GATE (checklist)]] : **HALAL → Brand → CRO → SEO → Perf.**

| Gate | Outillage | Preuve produite |
|---|---|---|
| ☪️ HALAL | Manuel (checklist [[_Ressources/Conformité HALAL (e-commerce)]]) — aucun skill ne décide ici | Checklist cochée item par item ; un rate = NO-GO immédiat |
| 🎨 Brand | `playwright-cli` : screenshots de chaque page (mobile + desktop) · `claude-seo:seo-visual` : revue visuelle | Screenshots présentés à Raji + écarts vs Design tokens / direction_art |
| 💰 CRO | `marketing-skills:page-cro` en **mode review** (auditer la page construite, pas en produire une nouvelle) · `playwright-cli` : commande test de bout en bout (panier → checkout, sans payer) | Liste objections du BRIEF vs réponses présentes + preuve que le checkout passe |
| 🔍 SEO | `claude-seo:seo-page` (page produit + home, analyse profonde) ou `claude-seo:seo-audit` (store entier si > ~10 pages) | Score + items bloquants corrigés (recoupe la pré-validation étape 7) |
| ⚡ Perf | `claude-seo:seo-technical` (CWV, poids pages) + test mobile réel via `playwright-cli` (viewport mobile) | LCP mesuré (< 2,5 s), poids page produit, console propre |

Verdict 5/5 GO → présenter à Raji. **GO de Raji = seul déclencheur** de `bulk-update-product-status` (DRAFT→ACTIVE) + retrait du mot de passe.

---

## 6. Skills à NE PAS utiliser ici

| Skill | Pourquoi hors périmètre |
|---|---|
| `marketing-skills:paywall-upgrade-cro` · `marketing-skills:onboarding-cro` · `marketing-skills:churn-prevention` | Pensés SaaS/abonnement. Pertinents **uniquement** si un store passe en modèle abonnement (box mensuelle) — pas avant. |
| `marketing-skills:revops` · `marketing-skills:sales-enablement` | B2B avec équipe commerciale. Un store D2C n'a ni pipeline sales ni SDR. |
| `marketing-skills:directory-submissions` | Ponctuel et faible levier pour un store produit ; à considérer une fois, jamais en routine. |
| `marketing-skills:free-tool-strategy` · `marketing-skills:programmatic-seo` | Gros investissements à ROI lointain — pas dans la passe standard du pipeline ; décision explicite de Raji si un store le justifie. |

En cas d'hésitation entre deux skills proches (`marketing-skills:seo-audit` vs `claude-seo:seo-audit`) : la suite `claude-seo` est la référence pour l'étape 7 et le gate SEO ; les skills marketing SEO servent la stratégie amont.

---

## 7. Manques connus (honnêteté)

| Manque | Réalité | Palliatif |
|---|---|---|
| **Régies pub** (Meta Ads, TikTok Ads, Google Ads) | Aucun MCP. Impossible de lancer une campagne automatiquement. | `marketing-skills:paid-ads` + `marketing-skills:ad-creative` produisent plans + créas prêts à uploader ; **lancement manuel par Raji** (API régies = extension future). |
| **Création du store** | Le lien `get-new-store-previews` doit être **signé par Raji** — incompressible. | Préparer 2-3 previews, Raji choisit et signe, la suite est full-auto. |
| **Paiements** (Shopify Payments, PayPal) | Configuration = identité + coordonnées bancaires → **manuel Raji**. | Bloquer un créneau à l'étape 6 ; le SHIP GATE CRO vérifie que le checkout passe réellement. |
| **Apps Shopify tierces** (reviews, upsell) | Pas d'installation d'app via MCP. | Faire sans (sections natives + metafields via `graphql_mutation`) ou installation manuelle Raji si indispensable. |
| **Domaine custom + emails pro** | Achat/DNS = manuel. | Le store fonctionne en `.myshopify.com` pour le gate ; domaine avant lancement ads. |

Tout manque découvert en cours de build → l'ajouter ici (cette page est vivante) + noter dans [[🗂️ DASHBOARD]].
