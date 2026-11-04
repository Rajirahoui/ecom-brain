---
type: ressource
title: Skills — carte d'intégration (skills & MCP par étape du pipeline)
updated: 2026-08-14
tags: [ecom, skills, mcp, pipeline, integration]
---

# 🧰 Skills — carte d'intégration

> LA carte qui branche l'usine sur l'écosystème réel de Claude Code : quel skill/MCP à quelle étape, invoqué comment, produit quoi.
> Pipeline de référence : [[📖 PLAYBOOK]]. Schéma général : [[CLAUDE.md]]. Résultat par niche : `Niches/<niche>/`.

> **Hub outillage** : [[_Systeme/00_Outillage]].

---

## 0. Skills de méthode — ils passent AVANT l'étape

> [!danger] Deux familles qui ne se mélangent pas
> Les skills des §1-7 ci-dessous sont des **exécutants** : ils font un travail spécialisé *dans* une étape du pipeline. Les skills ci-dessous sont des **méthodes** : ils décident *comment* on va travailler, et s'invoquent **avant** d'ouvrir le moindre fichier de production. Un exécutant appelé sans sa méthode produit vite quelque chose de faux.

| Skill | Se déclenche quand | Ce qu'il impose |
|---|---|---|
| `superpowers:brainstorming` | on construit ou refond ce qui n'existe pas : niche, offre, blueprint, script, structure du vault | classe la demande (spike / bounded / architectural), puis **design présenté et approuvé par Raji avant toute écriture**. Le gate d'approbation ne se saute jamais, même sur du « simple ». |
| `superpowers:systematic-debugging` | « ça marche pas », résultat inattendu, échec silencieux, chiffre qui surprend | hypothèse formulée puis testée avant tout correctif. Interdit le patch au jugé — celui qui a coûté 5 h de machine le 2026-08-14 (`setsid` inexistant sur macOS). |
| `superpowers:writing-plans` → `superpowers:executing-plans` | design approuvé, exécution en ≥ 3 étapes | plan écrit et cochable → reprise possible après coupure de session |
| `superpowers:verification-before-completion` | avant de dire « c'est fait » — et systématiquement à l'étape 8 | preuve d'exécution, pas une déclaration |
| `superpowers:test-driven-development` | écrire/modifier du code dans `_Scripts/` | test rouge d'abord. Ces scripts touchent des données non reproductibles (tokens à 24 h, transcriptions de 45 h). |
| `superpowers:requesting-code-review` · `/code-review` | un livrable de code est prêt | revue structurée avant commit |
| `superpowers:using-superpowers` | à l'ouverture de session | rappelle que le check des skills précède **toute** réponse, y compris une question de clarification |

Quand quoi : `00_CERVEAU_MERE/00_Orchestrateur` § 2 (table de pré-vol) — c'est la source de vérité du *déclenchement*. Cette page-ci dit *pourquoi* et *ce que le skill impose*.

**Autres skills de méthode disponibles, non routés** (aucune ligne de route à ce jour — les invoquer sur demande explicite de Raji) : `superpowers:subagent-driven-development` · `superpowers:dispatching-parallel-agents` · `superpowers:using-git-worktrees` · `superpowers:finishing-a-development-branch` · `superpowers:writing-skills` · `codebase-design` · `writing-for-agents`.

---

## 1. Comment invoquer

| Type | Invocation | Exemple |
|---|---|---|
| **Skill** | outil `Skill` avec le **nom exact** (préfixe plugin inclus) | `marketing-skills:copywriting` · `claude-seo:seo-ecommerce` · `keyword-research` (standalone, sans préfixe) |
| **MCP Shopify** | outils directs, appelés tels quels | `create-product` · `switch-shop` · `run-analytics-query` |
| **MCP Figma / nanobanana** | outils directs | `generate_design` · `gemini_generate_image` |
| **MCP Ubersuggest** | outils `mcp__ubersuggest__*` (données SEO live) | `mcp__ubersuggest__keyword_overview` · `mcp__ubersuggest__serp_analysis` · `mcp__ubersuggest__backlinks` — détail : §2bis |
| **MCP design (composants UI)** | `mcp__21st__*` (21st.dev) · `shadcn` (sert le registry `@kokonutui` déclaré dans `components.json` racine) · `reactbits` (135+ composants animés reactbits.dev) | `mcp__21st__search` · shadcn `search_items` / `get_item` sur `@kokonutui` · reactbits `search-components` / `get-component` — règle 7 ci-dessous |

Règles :

1. **Le cerveau ORCHESTRE, le skill EXÉCUTE sa spécialité.** Le cerveau (le dossier du cerveau) fournit le contexte (les champs du [[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)]]), choisit le skill, valide l'output contre le BRIEF et le GATE HALAL. Le skill fait le travail spécialisé.
2. **Ne jamais réécrire à la main ce qu'un skill fait mieux.** Écrire soi-même une séquence email alors que `marketing-skills:email-sequence` existe = erreur de méthode.
3. **Nom exact ou rien.** Un nom de skill inventé échoue. Cette carte est la liste blanche ; en cas de doute, chercher ici, pas deviner.
4. Tout output d'un skill passe le filtre `00_CERVEAU_MERE/04_Conformité HALAL` avant d'entrer dans un livrable (les skills marketing génériques proposent volontiers fausse urgence / faux avis → on coupe).
5. MCP Shopify : `switch-shop` puis `get-shop-info` **avant toute écriture** — multi-stores oblige.
6. MCP Ubersuggest : **toujours `locId: 2250` + `language: "fr"`** pour des données France (sans locId = « Global » + difficulté SEO bridée). Compte `raji.rahoui@icloud.com`, **tier0** (gratuit — volumes limités par jour ; certains champs premium peuvent revenir `null`).
7. MCP design (21st · KokonutUI via shadcn · reactbits) + **anime.js** : sources de **patterns et de code de référence**, pas d'installation directe — un thème Shopify est en Liquid, pas en React. On récupère le composant (structure, tokens, timings d'animation), on le **transpose en section/snippet Liquid + CSS/JS vanilla**. anime.js est la seule brique embarquable telle quelle : `<script src="https://cdn.jsdelivr.net/npm/animejs@4/lib/anime.iife.min.js">` dans le thème (v4, ~`anime.animate()`). Filtre HALAL sur tout visuel repris (règle 4).

---

## 2. Table maîtresse — pipeline 0→10

| Étape | Pilote | Skills (noms exacts) | MCP | Output attendu |
|---|---|---|---|---|
| **0 anti-doublon** | [[🗂️ DASHBOARD]] | — (lecture DASHBOARD + wiki) | `search_products` (si doute sur un store existant) | Niche confirmée nouvelle, ou stop |
| **1 intake niche** | [[📖 PLAYBOOK]] | mode INTELLIGENCE `query` sur [[wiki/index]] · `deep-research` (scan marché si niche inconnue) | — | `Niches/<niche>/` créé, BRIEF vide copié, acquis wiki chargés |
| **2 persona → BRIEF** | `02_CERVEAU_CREATION_ET_CONVERSION/persona` | `marketing-skills:customer-research` · `marketing-skills:marketing-psychology` · `marketing-skills:competitor-profiling` · `deep-research` · `keyword-research` · `serp-analysis` · `distilly` (verbatims minés → profil structuré, § 2ter) | Ubersuggest : `keyword_overview` · `keyword_suggestions` · `serp_analysis` · `competitors` · `domain_keywords` (chiffres FR réels — §2bis) | [[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)]] rempli (sauf offre) + teardowns → `04_CERVEAU_NICHE_ET_SOURCING/Teardown concurrent (template)` |
| **3 offre** | `02_CERVEAU_CREATION_ET_CONVERSION/offres` | `marketing-skills:pricing-strategy` · `marketing-skills:marketing-psychology` · `marketing-skills:lead-magnets` · `marketing-skills:referral-program` | (`create-discount` exécuté à l'étape 6) | Section `offre` du BRIEF : prix, stack, garantie, urgence RÉELLE, variantes A/B |
| **4 blueprint design** | `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design` | `ui-ux-pro-max:ui-ux-pro-max` · `marketing-skills:page-cro` · `marketing-skills:form-cro` · `marketing-skills:popup-cro` · `marketing-skills:site-architecture` | Figma `generate_design` (maquettes) · `get_screenshot` · `create_new_file` · design : `mcp__21st__search` · shadcn (`@kokonutui`) · reactbits · anime.js (règle 7 §1) | `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Blueprint store (template)` rempli + `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Design tokens` instanciés |
| **5 copy** | `02_CERVEAU_CREATION_ET_CONVERSION/copy` | `marketing-skills:copywriting` · `marketing-skills:marketing-psychology` (partagé) · `marketing-skills:copy-editing` · `humanizer:humanizer` · `seo-content-writer` · `marketing-skills:product-marketing-context` · `marketing-skills:email-sequence` | — | `Niches/<niche>/Copy.md` : hero, produits (`02_CERVEAU_CREATION_ET_CONVERSION/Copywriting_Usine/Page produit (template)`), FAQ, légal, emails |
| **6 build Shopify** | `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP)` · code thème : `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Code_Theme_Liquid` | `shopify-liquid-themes` (écrire sections/blocks/snippets) · `liquid-theme-a11y` (composants interactifs, WCAG 2.2) · `shopify-plugin:shopify-liquid` (référence objets/filtres/tags) · `shopify-plugin:shopify-custom-data` (metafields) · `playwright-cli` (vérif visuelle) | `get-new-store-previews` (→ **Raji signe**) · `switch-shop` · `get-shop-info` · `create-product` (DRAFT) · `update-product` · `create-collection` · `add-to-collection` · `set-inventory` · `create-discount` · `graphql_mutation` / `graphql_query` / `graphql_schema` · `search_docs_chunks` · `validate_graphql_codeblocks` · nanobanana `gemini_generate_image` / `gemini_edit_image` / `set_aspect_ratio` (images, règles halal) | Store complet en DRAFT, mot de passe activé, rien de live |
| **7 passe SEO** | § 4 ci-dessous | `meta-tags-optimizer` · `on-page-seo-auditor` · `claude-seo:seo-schema` · `schema-markup-generator` · `claude-seo:seo-ecommerce` · `claude-seo:seo-technical` · `keyword-research` · `marketing-skills:ai-seo` | `update-product` · `graphql_mutation` (metafields SEO, pages) · Ubersuggest : `site_audit` · `pagespeed_audit` · `page_overview` · `backlinks_overview` · `seo_opportunities` (§2bis) | Checklist SEO du SHIP GATE pré-validée |
| **8 SHIP GATE** | `00_CERVEAU_MERE/05_SHIP GATE` | § 5 ci-dessous : `playwright-cli` · `claude-seo:seo-visual` · `marketing-skills:page-cro` · `claude-seo:seo-page` · `claude-seo:seo-technical` | `bulk-update-product-status` (DRAFT→ACTIVE **après GO Raji**) | Verdict 5 gates + screenshots → **GO de Raji = seul déclencheur du live** |
| **9 lancement** | `05_CERVEAU_META_ADS/marketing` | `marketing-skills:launch-strategy` · `marketing-skills:paid-ads` · `marketing-skills:ad-creative` · `marketing-skills:social-content` · `marketing-skills:email-sequence` · `marketing-skills:analytics-tracking` · `marketing-skills:ab-test-setup` · `marketing-skills:marketing-ideas` (débloque un canal qui patine) · `marketing-skills:image` · `marketing-skills:video` · **famille `claude-ads`** (§ 2quater) : `claude-ads:ads-setup` → `claude-ads:ads-plan` → `claude-ads:ads-google` / `claude-ads:ads-meta` / `claude-ads:ads-tiktok` → `claude-ads:ads-launch` (**--draft**) → `claude-ads:ads-monitor` · `claude-ads:ads-optimize` · `claude-ads:ads-landing` (audit post-clic) · `claude-ads:ads-audit` | nanobanana (visuels ads, règles halal) · `create-discount` (promo lancement réelle) | `05_CERVEAU_META_ADS/Plan lancement (template)` rempli : plan 30 j + créas + plan de mesure |
| **10 feedback loop** | mode INTELLIGENCE | `performance-reporter` · `rank-tracker` · `alert-manager` · `dataviz` (visualiser les exports) | `run-analytics-query` · `list-orders` · `list-customers` · Ubersuggest : `create_project` · `add_project_keywords` · `project_position_info` (suivi positions du store) | Export → `raw/` → ingest wiki : offre gagnante, copy qui vend, patterns CRO |

---

## 2bis. MCP Ubersuggest — données SEO live (France)

> [!info] Rôle dans l'usine
> Ubersuggest fournit les **chiffres réels FR** (volumes, difficulté, backlinks, positions) que les skills SEO ne peuvent qu'estimer. Les **skills = méthode/interprétation** (`keyword-research` cadre la recherche, `serp-analysis` lit le paysage, `claude-seo:*` audite) ; **Ubersuggest = la donnée chiffrée** qui alimente ces skills. On n'oppose pas : le skill décide QUOI chercher, Ubersuggest donne le CHIFFRE, le cerveau interprète.

> [!warning] Recette d'appel (obligatoire)
> Toujours `locId: 2250` + `language: "fr"` → data France. Sans locId = « Global » + `seo_difficulty` bridé. Compte tier0 (gratuit) : quota journalier limité (100 rapports/jour, tous points d'entrée confondus), un champ premium peut revenir `null`. **`null` ≠ zéro : on laisse vide, on n'invente jamais un chiffre** (GATE HALAL — zéro donnée inventée).
>
> **Fallback obligatoire quand le MCP est épuisé ou en erreur : l'interface web Ubersuggest via Playwright** (app.neilpatel.com, même compte — volume, intention, CPC, difficulté identiques). La validation d'une niche ne s'arrête jamais sur un quota : on finit la grille à 100 % par le web, relevé noté `ubersuggest(web)` + date. Compteur exact restant : `/api/get_token`. Le comparatif Google Trends reste le pré-filtre gratuit AVANT de dépenser un rapport (détail : `04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention` § constat 2026-08-18).

> [!danger] Ne remplace PAS le vocabulary mining
> Ubersuggest donne des volumes, **pas des verbatims**. Le persona (`02_CERVEAU_CREATION_ET_CONVERSION/persona` §3c) se construit toujours sur les mots RÉELS du client (avis, Reddit, TikTok). Ubersuggest valide/priorise les seeds minés ; il ne les remplace pas.

| Étape | Outils `mcp__ubersuggest__*` | Produit → atterrit dans |
|---|---|---|
| **2 — seeds & volume** | `keyword_overview` · `keyword_metrics` · `keyword_suggestions` · `match_keywords` · `google_suggestions` · `content_ideas` | volume/difficulté/intention/saisonnalité + longue traîne + questions → table **SEO** du BRIEF (les questions → FAQ) |
| **2 — SERP & intention** | `serp_analysis` · `estimate_serp_clicks` | qui rank, format gagnant, potentiel de clics → calibrage **Awareness** + pages cibles |
| **2/7 — concurrents & domaine** | `competitors` · `domain_overview` · `domain_keywords` · `domain_top_pages` · `traffic_value` | mots-clés/pages/valeur trafic d'un concurrent → table **Concurrents** + teardowns |
| **7 — page & on-page** | `page_overview` · `page_keywords` · `page_shares` | sur quoi une page rank / partages → priorités on-page |
| **7 — backlinks** | `backlinks` · `backlinks_overview` · `backlink_opportunity` · `linking_domains` · `anchor_texts` | profil de liens + opportunités → plan netlinking (double `backlink-analyzer`) |
| **7 — audit technique & Perf** | `site_audit` (+ `site_audit_pages`/`_results`/`_status`) · `validate_site` · `pagespeed_audit` · `seo_opportunities` | erreurs techniques + CWV → gate **Perf** + quick wins |
| **10 — suivi positions** | `create_project` · `add_project_keywords` · `add_project_competitors` · `project_position_info` · `list_projects` | tracking des mots-clés du BRIEF dans le temps → feedback loop wiki |
| **utilitaires** | `auth_status` · `location_suggest` · `location_details` | vérif compte / résolution locId |
| **AI/GEO (optionnel)** | `brand_config` · `brand_prompts` · `brand_visibility_overview` | visibilité de la marque dans les réponses IA → complète `marketing-skills:ai-seo` |

Overlap assumé : `serp_analysis`, `backlinks*`, `site_audit`, `pagespeed_audit` recoupent `serp-analysis` / `backlink-analyzer` / `claude-seo:seo-technical`. Règle : pour un **chiffre FR précis** → Ubersuggest ; pour une **analyse/reco structurée** → le skill. Les deux se nourrissent.

---

## 2ter. distilly — profils de personne (matière humaine → profil réutilisable)

> [!info] Ce que c'est
> `distilly` (installé dans `.claude/skills/distilly`, dépôt `github.com/titanwings/distilly`) n'est pas un skill qui rédige : c'est un **créateur de skills**. Il prend la matière d'une personne (transcripts, messages, documents, sources publiques), l'analyse sur deux pistes — **work** (standards, méthode, cadres de décision) et **persona** (expression, déclencheurs, comportement) — et en sort un profil packagé comme skill invocable. Quatre familles : `owner` (Raji lui-même), `colleague`, `relationship`, `celebrity` (figures publiques, avec une chaîne de recherche en six dimensions pour les sous-titres et transcripts).

| Usage dans l'usine | Famille | Matière | Sortie |
|---|---|---|---|
| **Mentor** — la méthode d'un formateur consultable à l'arbitrage (ex. corpus EcomBoss, 172 leçons) | `celebrity` (budget-friendly par défaut) ou `colleague` | `raw/transcripts/` | skill `celebrity-<slug>` : cadres de décision, heuristiques, ADN d'expression, contradictions assumées |
| **Profil opérateur** — l'agent sait pour qui il travaille (refus, ton anti-IA, gate halal) | `owner` | sources déjà présentes sur la machine, détectées par `tools/owner_sources.py discover` | `~/.distilly/owner/profile.md` + bloc entre marqueurs dans `~/.claude/CLAUDE.md` |
| **Persona acheteur** (étape 2 — optionnel) | `relationship` ou `colleague` | verbatims minés par `persona` § 3c : avis, Reddit, TikTok | profil structuré qui **alimente** le BRIEF § 1-3 |

> [!danger] `persona` garde l'autorité sur le BRIEF
> distilly modélise **une personne identifiée à partir de son propre matériel** ; le persona acheteur est un agrégat d'inconnus. Sur l'étape 2, distilly est un **outil de structuration des verbatims**, jamais le pilote : la méthode reste `02_CERVEAU_CREATION_ET_CONVERSION/persona`, et les champs § 1-3 du BRIEF sont écrits par le cerveau CRÉATION. Un profil distilly qui contredit le BRIEF a tort par définition.

> [!warning] Règles d'appel
> - **Écriture** : les profils générés passent par `tools/skill_writer.py` uniquement — jamais de fichier de profil écrit ou corrigé à la main (une correction se fait par le flow `evolve`).
> - **Stockage** : `--base-dir _Systeme/profils` (la source versionnée, visible dans le vault), puis `--install-claude-skill` pour la copie exécutable dans `.claude/skills/<famille>-<slug>/`. Les profils ne portent **aucun wikilink** : ce sont des artefacts générés, pas des notes du graph.
> - **Ancrage** : un profil est source-grounded. Zéro trait inventé, les contradictions de la personne sont gardées telles quelles, et le profil ne prétend pas cloner qui que ce soit. C'est le GATE HALAL appliqué à une personne : pas de citation fabriquée.
> - **Secrets** : les collecteurs Lark / DingTalk / Slack ne servent pas ici. Aucun token, App Secret ou code OAuth n'entre dans la conversation — si un collecteur devient nécessaire, Raji lance son `--setup` dans son propre terminal.
> - **Wiki** : le profil est un outil, pas une note. Ce qui mérite d'être cité (un pattern, un seuil, une offre gagnante) part au wiki par `ingest` en mode INTELLIGENCE.
> - **Mise à jour du dépôt** : re-cloner et remplacer `.claude/skills/distilly` en entier. Dépendance unique : `requests` (déjà présent). Les extras de `requirements-optional.txt` ne s'installent que si un collecteur est utilisé.

Routes : `00_CERVEAU_MERE/00_Orchestrateur` § 3C (deux lignes : `distille` / `profil owner`) et § 3A étape 2b.

---

## 2quater. claude-ads (opérations payantes, étape 9) et diagram-design (figures d'article)

> [!info] Ce qui est entré le 2026-11-01
> Deux familles installées depuis `github.com/topics/agent-skills`, après constat que tout le reste de la liste (anthropic, impeccable, taste, humanizer, marketing-skills, mattpocock, karpathy, ponytail) était déjà en place.
> - `claude-ads` (dépôt `agricidaniel/claude-ads`, même auteur que `claude-seo` et `claude-blog`) : 33 skills, 25 sous-agents, 12 régies. Propriétaire : `05_CERVEAU_META_ADS`. **Partagé** avec `01_CERVEAU_INTENTION_ET_VEILLE` pour tout ce qui est Google/Shopping, qui capte une intention et non une interruption.
> - `diagram-design` (dépôt `cathrynlavery/diagram-design`) : 45 types de diagrammes éditoriaux rendus en HTML/SVG autonomes, sans dépendance. Propriétaire : `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE` pour les schémas, consommé à l'étape 7 pour les figures d'article.

| Besoin réel | Skill | Produit → atterrit dans |
|---|---|---|
| **Cadrer le compte** avant toute campagne (client, objectif, garde-fous) | `claude-ads:ads-setup` | profil de contraintes relu à chaque run. C'est là qu'on inscrit les refus halal et le marché FR |
| **Plan de lancement chiffré** (canaux, budgets, mesure) | `claude-ads:ads-plan` · `claude-ads:ads-budget` · `claude-ads:ads-math` | complète `05_CERVEAU_META_ADS/Plan lancement (template)`, ne le remplace pas |
| **Par régie** | `claude-ads:ads-google` · `claude-ads:ads-meta` · `claude-ads:ads-tiktok` · `claude-ads:ads-pinterest` | réglages et pièges spécifiques à la plateforme |
| **Créa** | `claude-ads:ads-creative` · `claude-ads:ads-create` · `claude-ads:ads-photoshoot` | **gate halal avant tout usage** : ces skills proposent spontanément des visages et des femmes en visuel. La production d'images reste `nanobanana` ou la recette carrousel du cerveau 03 |
| **Audit post-clic** de la page qui reçoit le clic payant | `claude-ads:ads-landing` | message match, mobile, perf, friction. Double utile du gate CRO, à 390 px d'abord |
| **Surveillance et arbitrage** | `claude-ads:ads-monitor` · `claude-ads:ads-optimize --draft` · `claude-ads:ads-test` · `claude-ads:ads-attribution` | constats sourcés → étape 10, puis wiki |
| **Figures d'un article, schéma du vault** | `diagram-design` (+ `export-diagram`, `import-mermaid`) | HTML/SVG autonome → `Niches/<niche>/build-theme/articles/`, puis `televerser_figures.py` |

> [!warning] Trois règles d'appel
> - **Jamais d'écriture compte sans GO de Raji.** `ads-launch` et `ads-optimize` s'appellent avec `--draft`. Mettre une campagne en ligne est du même ordre que passer un produit DRAFT→ACTIVE : décision de Raji, pas de l'agent.
> - **Le gate HALAL passe après le skill, pas avant.** `ads-creative`, `ads-photoshoot` et `ads-dna` sont des skills génériques de régie : ils produisent de la fausse rareté, des compteurs et des personnes en visuel. Tout output traverse `00_CERVEAU_MERE/04_Conformité HALAL` avant d'entrer dans un livrable.
> - **Coût de contexte assumé.** `claude-ads` ajoute ~6 600 tokens toujours chargés à **chaque** session, y compris une session wiki ou un build Liquid. `diagram-design` ~600. Si une passe longue sur un thème devient serrée : `claude plugin disable claude-ads`, puis `enable` à l'étape 9.

Routes : `claude-ads` est inscrit dans `00_CERVEAU_MERE/00_Orchestrateur` § 3A étape 9 (signaux ajoutés : `google ads`, `la campagne`, `audit de campagne`, `la landing`). `diagram-design` n'a **pas** de ligne de route : le blog n'en a aucune dans § 3, il s'appelle depuis l'étape 7 contenu (§ 4 ci-dessous). Trou connu, à traiter quand une route blog sera écrite.

---

## 3. Détail par cerveau

### `02_CERVEAU_CREATION_ET_CONVERSION/persona` (étape 2 — produit le BRIEF)

| Skill | Quand / produit → atterrit dans |
|---|---|
| `marketing-skills:customer-research` | Dès l'ouverture de la niche. Produit : méthode + questions de mining (avis, Reddit, TikTok) → sections **Persona** (douleurs, désirs, vocabulaire exact, objections) du BRIEF. |
| `marketing-skills:marketing-psychology` | Après le mining, pour interpréter. Produit : biais/leviers applicables à CE persona → **Awareness & sophistication** + **Angle** du BRIEF. |
| `marketing-skills:competitor-profiling` | Une fois 3-5 concurrents identifiés. Produit : profil angle/prix/faiblesse par concurrent → table **Concurrents** du BRIEF + un `04_CERVEAU_NICHE_ET_SOURCING/Teardown concurrent (template)` par concurrent sérieux. |
| `deep-research` | Niche inconnue du wiki, ou claim à vérifier. Produit : rapport sourcé (marché, vocabulaire réel) → BRIEF + à ingérer dans le wiki après (section **Sources** du BRIEF). |
| `keyword-research` | En fin de brief. Produit : mots-clés + volume + intention → table **SEO** du BRIEF. |
| `serp-analysis` | Sur les 3-5 mots-clés principaux. Produit : qui gagne et avec quel format → affine **Sophistication** + table **SEO**. |

### `02_CERVEAU_CREATION_ET_CONVERSION/offres` (étape 3)

| Skill | Quand / produit → atterrit dans |
|---|---|
| `marketing-skills:pricing-strategy` | Avec le prix psychologique du BRIEF en entrée. Produit : prix, ancrage, structure → `offre.prix`, `prix_barre_justifie` (seulement si VRAI). |
| `marketing-skills:marketing-psychology` | Pour la construction du stack. Produit : ordre de présentation valeur/garantie → `offre.stack_valeur`, `offre.garantie`. |
| `marketing-skills:lead-magnets` | Si la niche supporte une capture email avant achat. Produit : aimant (guide, quiz) → `offre.bundle` ou plan lancement. |
| `marketing-skills:referral-program` | Post-lancement seulement (il faut des clients). Produit : mécanique de parrainage → plan étape 9/10. |
| Filtre systématique | Toute urgence proposée par un skill passe le test `urgence_reelle` du BRIEF — compteur bidon = coupé (GATE HALAL). |

### `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design` (étape 4)

| Skill / MCP | Quand / produit → atterrit dans |
|---|---|
| `ui-ux-pro-max:ui-ux-pro-max` | En premier, avec `direction_art` du BRIEF en entrée. Produit : style, palette, typo, layout → `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Design tokens` instanciés + Blueprint. |
| `marketing-skills:page-cro` | Sur le wireframe page produit. Produit : ordre des sections, above-the-fold → Blueprint (sections justifiées par `persona.objections` + `angle`). |
| `marketing-skills:form-cro` | Formulaires (newsletter, contact). Produit : champs minimaux → Blueprint. |
| `marketing-skills:popup-cro` | Si popup prévu (exit intent, capture). Produit : déclencheur + design — jamais de fausse urgence (HALAL). |
| `marketing-skills:site-architecture` | Structure collections/pages/menus. Produit : arborescence → Blueprint + prépare le maillage SEO (étape 7). |
| Figma `generate_design` / `get_screenshot` / `create_new_file` | Maquette avant build quand la page est complexe. Produit : mockup visuel à valider → `Niches/<niche>/assets/`. |

### `02_CERVEAU_CREATION_ET_CONVERSION/copy` (étape 5)

| Skill | Quand / produit → atterrit dans |
|---|---|
| `marketing-skills:product-marketing-context` | En premier : charge le contexte produit/marché depuis le BRIEF. Produit : base commune pour tous les skills copy suivants. |
| `marketing-skills:copywriting` | Corps du travail. Produit : hero (calibré sur `awareness`), titres/descriptions produits, sections → `Copy.md`, mappé au Blueprint, dans le `vocabulaire` du BRIEF. |
| `marketing-skills:marketing-psychology` *(partagé)* | Choix des leviers par bloc (preuve, projection, aversion à la perte — dans les limites HALAL). Même skill que persona/offres, mais contexte = le bloc de copy à écrire, pas le persona global. → `Copy.md`. |
| `seo-content-writer` | Pages collections + contenu long. Produit : textes optimisés sur les mots-clés du BRIEF → `Copy.md` + étape 7. |
| `marketing-skills:copy-editing` | Passe de relecture sur tout. Produit : copy resserrée, claire → `Copy.md` final. |
| `humanizer:humanizer` | Dernière passe obligatoire. Produit : zéro odeur IA dans le texte publié. |
| `marketing-skills:email-sequence` | Emails transactionnels + bienvenue. Produit : séquence → `Copy.md` § emails (transparence délai ≤ 30 j incluse). |

### `05_CERVEAU_META_ADS/marketing` (étape 9)

| Skill | Quand / produit → atterrit dans |
|---|---|
| `marketing-skills:launch-strategy` | En premier. Produit : plan 30 j séquencé sur `persona.ou_il_traine` → `05_CERVEAU_META_ADS/Plan lancement (template)`. |
| `marketing-skills:analytics-tracking` | AVANT le premier euro d'ads. Produit : plan de mesure (événements, UTM) → Plan lancement § tracking. |
| `marketing-skills:paid-ads` | Si budget ads. Produit : structure campagnes + audiences → Plan lancement (lancement effectif = manuel, cf § 7). |
| `marketing-skills:ad-creative` | Après paid-ads. Produit : scripts/hooks créas depuis `angle` + `angles secondaires` → Plan lancement + assets. |
| `marketing-skills:social-content` | Canal organique. Produit : calendrier posts dans le vocabulaire du persona → Plan lancement. |
| `marketing-skills:ab-test-setup` | Dès qu'il y a du trafic. Produit : plan de tests (une variable à la fois, `variantes_ab` du BRIEF d'abord). |
| `marketing-skills:marketing-ideas` | Canal sec ou plan qui patine (aucune idée ne sort du BRIEF). Produit : brainstorm → **re-filtré par le BRIEF + le GATE HALAL** avant d'entrer au Plan lancement. Jamais une idée brute non filtrée. |
| `marketing-skills:image` / `marketing-skills:video` | Production des créas. Règles halal images appliquées (zéro visage d'homme, aucune femme). |
| `marketing-skills:cold-email` / `marketing-skills:co-marketing` / `marketing-skills:community-marketing` | Optionnels selon la niche (B2B-ish, partenariats, communauté existante). Produit : volets additionnels du Plan lancement. |

---

## 3bis. Skills partagés vs propres

> [!info] Deux natures de skill
> Un skill est soit **propre** à un cerveau (un seul l'invoque), soit **partagé** (plusieurs cerveaux, chacun avec SON contexte). L'orchestrateur ([[00_CERVEAU_MERE/00_Orchestrateur]]) passe toujours le contexte du cerveau appelant — un skill partagé ne reçoit jamais un contexte générique.

| Skill partagé | Cerveaux | Contexte passé (diffère à chaque appel) |
|---|---|---|
| `marketing-skills:marketing-psychology` | persona · offres · copy | persona : lecture awareness/angle · offres : construction du stack de valeur · copy : levier par bloc |
| `marketing-skills:product-marketing-context` | persona · copy | persona : consolidation fin de brief · copy : base commune avant rédaction |
| `marketing-skills:email-sequence` | copy · marketing | copy : emails transactionnels + bienvenue · marketing : séquences de lancement |
| `keyword-research` | persona (étape 2) · SEO (étape 7) | persona : seeds depuis les verbatims · SEO : cluster/longue traîne |
| `playwright-cli` | build (étape 6) · SHIP GATE (étape 8) | build : vérif visuelle · gate : test checkout + viewport mobile |
| nanobanana (`gemini_*`) | build (images produit) · marketing (créas ads) | mêmes règles halal, usages différents |

Tous les autres skills sont **propres** (ex. `ui-ux-pro-max` → design, `marketing-skills:pricing-strategy` → offres, `humanizer` → copy). En cas de doute sur l'appartenance : un skill est propre par défaut ; il n'est partagé que s'il figure dans ce tableau.

---

## 4. Étape 7 — passe SEO détaillée

Ordre d'exécution (chaque bloc écrit via `update-product` / `graphql_mutation`) :

1. **On-page** : `meta-tags-optimizer` (titles + meta descriptions uniques, mots-clés du BRIEF, variantes CTR) puis `on-page-seo-auditor` (audit Hn, alt text, placement mots-clés — corriger tout ce qui sort en priorité haute).
2. **Schema** : `claude-seo:seo-schema` (détection + validation) + `schema-markup-generator` (génération JSON-LD Product / Organization / BreadcrumbList / FAQ). Jamais d'`aggregateRating` sans avis réels (HALAL).
3. **E-commerce** : `claude-seo:seo-ecommerce` — schema produit complet, visibilité Google Shopping, gaps marketplace.
4. **Technique** : `claude-seo:seo-technical` — sitemap, robots.txt, canonicals, index, vitesse. Alimente directement le gate Perf.
5. **Contenu long terme** (post-live, trafic gratuit) : `keyword-research` (cluster autour de la niche) → `content-gap-analysis` (ce que les concurrents couvrent et pas nous) → `claude-blog:blog-write` (articles FR répondant aux requêtes longue traîne du BRIEF) → `geo-content-optimizer` (citations dans ChatGPT/Perplexity/AI Overviews — le SEO de 2026 inclut les moteurs IA) → `diagram-design` (figures éditoriales HTML/SVG autonomes d'un article : comparatif, timeline, funnel, arbre de décision, téléversées par `build-theme/outils/televerser_figures.py`, zéro personne représentée).
6. **Suivi** (étape 10) : `rank-tracker` (positions sur les mots-clés du BRIEF) · `performance-reporter` (dashboard périodique) · `alert-manager` (alerte chute de position/trafic).

Complément : `marketing-skills:ai-seo` (stratégie citations IA au niveau store) · `internal-linking-optimizer` (maillage produits ↔ collections ↔ blog, une fois le contenu publié).

---

## 5. SHIP GATE outillé (étape 8)

Ordre strict `00_CERVEAU_MERE/05_SHIP GATE` : **HALAL → Brand → CRO → SEO → Perf.**

| Gate | Outillage | Preuve produite |
|---|---|---|
| ☪️ HALAL | Manuel (checklist `00_CERVEAU_MERE/04_Conformité HALAL`) — aucun skill ne décide ici | Checklist cochée item par item ; un rate = NO-GO immédiat |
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
| **Régies pub** (Meta Ads, TikTok Ads, Google Ads) | Aucun MCP régie. `claude-ads` (installé le 2026-11-01) audite, planifie, surveille et optimise, mais ses écritures compte sont *capability-gated* : en pratique il sort des **plans de changement en brouillon**, pas une campagne en ligne. | `claude-ads:ads-plan` + `claude-ads:ads-launch --draft` + `marketing-skills:ad-creative` produisent plan + créas prêts à uploader ; **mise en ligne manuelle par Raji** (interface pilotée sous Playwright si besoin, mémoire `google-ads-piloter-interface-playwright`). |
| **Création du store** | Le lien `get-new-store-previews` doit être **signé par Raji** — incompressible. | Préparer 2-3 previews, Raji choisit et signe, la suite est full-auto. |
| **Paiements** (Shopify Payments, PayPal) | Configuration = identité + coordonnées bancaires → **manuel Raji**. | Bloquer un créneau à l'étape 6 ; le SHIP GATE CRO vérifie que le checkout passe réellement. |
| **Apps Shopify tierces** (reviews, upsell) | Pas d'installation d'app via MCP. | Faire sans (sections natives + metafields via `graphql_mutation`) ou installation manuelle Raji si indispensable. |
| **Domaine custom + emails pro** | Achat/DNS = manuel. | Le store fonctionne en `.myshopify.com` pour le gate ; domaine avant lancement ads. |

Tout manque découvert en cours de build → l'ajouter ici (cette page est vivante) + noter dans [[🗂️ DASHBOARD]].
