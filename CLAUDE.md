# CLAUDE.md — Ecom Brain : Usine à stores Shopify (Modes, Routing, Pipeline & Schéma Wiki)

> À lire au début de chaque session. Ce projet a DEUX modes. On route d'abord, on agit ensuite.
> Cloné du système Vinted (méthode prouvée), adapté à la **création de stores Shopify par niche**, full-auto via **Shopify MCP** (API officielle — zéro risque ToS). Marché = **France/EU** par défaut.

---

## 🔀 Modes & Routing (lire en premier)

Projet **opérationnel par défaut**, **intelligence à la demande**.

| Mode | Quand | Piloté par | Touche |
|---|---|---|---|
| **OPÉRATIONNEL** (défaut) | "nouvelle niche", "go store X", brief, design, copy, build, offre, lancement, "où en sommes-nous" | `📖 PLAYBOOK.md` + `_Brains/` + `_Ressources/` | Niches/, DASHBOARD, Shopify (MCP) |
| **INTELLIGENCE** (wiki) | "ingest", "query", "lint", "save", déposer un fichier dans `raw/`, "qu'est-ce qu'on sait sur X" | ce CLAUDE.md (§ wiki) + `wiki/index.md` | wiki/ seulement |

**Règle de routing :** si l'utilisateur veut *créer/optimiser/lancer un store ou une niche* → OPÉRATIONNEL (ne pas lancer le flux wiki). S'il veut *capturer/synthétiser/rappeler une connaissance* → INTELLIGENCE. Si ambigu : faire la tâche opé et **déposer passivement** une note dans le wiki après.

## 🗺️ Source de vérité (un seul endroit par chose — jamais dupliquer)

| Type de connaissance | Vit dans | PAS dans |
|---|---|---|
| La méthode (le pipeline usine, les étapes HOW) | `📖 PLAYBOOK.md` | wiki |
| L'expertise des cerveaux (comment construire un persona, une offre, un design…) | `_Brains/` | PLAYBOOK/wiki |
| Recettes/configs exécutées en cours de tâche (recette build MCP, SHIP GATE, design tokens, carte skills) | `_Ressources/` | wiki |
| Intelligence cumulative (personas construits, teardowns concurrents, offres gagnantes, swipe copy, fournisseurs, patterns CRO) | `wiki/` | _Ressources |
| Tracker vivant (niches, stores, statuts, log usine) | `🗂️ DASHBOARD.md` | wiki/log |
| Artefacts par niche (BRIEF NICHE rempli, blueprint, copy finale) | `Niches/<niche>/` | _Brains |
| Routeur cross-session (pointeurs) | mémoire `~/.claude/.../memory/` | — |

Test : *"recette que j'exécute"* → _Ressources/PLAYBOOK. *"expertise réutilisable d'un cerveau"* → _Brains. *"connaissance qui grandit à mesure qu'on apprend"* → wiki. *"produit d'une niche précise"* → Niches/.

---

## 🧠 LE BRIEF NICHE — artefact racine (la colonne vertébrale)

**Règle n°1 du système :** le persona n'est pas un cerveau pair, c'est la racine. `_Brains/persona.md` **produit** le BRIEF NICHE ; design, copy, offres, marketing le **consomment**. Aucun cerveau ne réinvente le persona dans son coin.

Schéma (template complet : [[_Templates/BRIEF NICHE (template)]]) :

```yaml
niche / produit
persona:        démo, psycho, journée type, douleurs, désirs, objections, vocabulaire exact, où il traîne
awareness:      niveau de conscience (Schwartz) + sophistication du marché
angle:          le gros mécanisme (big idea marketing)
offre:          prix psychologique, bundle, garantie, urgence (RÉELLE uniquement)
preuve:         ce qui crée confiance DANS cette niche
seo:            mots-clés cibles + intention
direction_art:  mood, couleurs, références visuelles
```

Le BRIEF rempli vit dans `Niches/<niche>/BRIEF NICHE.md`. Tout livrable (design, copy, offre, ads) cite le champ du BRIEF qu'il applique.

## 🏭 Pipeline usine (résumé — détail : [[📖 PLAYBOOK]])

```
0 anti-doublon → 1 intake niche → 2 persona → BRIEF NICHE → 3 offre → 4 blueprint design
→ 5 copy → 6 build Shopify (MCP) → 7 passe SEO → 8 SHIP GATE → 9 lancement → 10 feedback loop (analytics → wiki)
```

Une niche = une passe complète du pipeline. Reprise de session : "où en sommes-nous" → lire [[🗂️ DASHBOARD]], reprendre à l'étape marquée.

## 🚦 SHIP GATE (transverse, obligatoire)

Aucun store ne passe live sans la checklist [[_Ressources/SHIP GATE (checklist)]], **dans cet ordre** :
**HALAL (veto) → Brand (confiance) → CRO (convertit) → SEO (trafic) → Perf (vitesse)**.
Un critère rate → on ne publie pas. Le gate est intégré au build (étapes 4-7), pas seulement vérifié à la fin.

## ☪️ GATE HALAL — Bai Salam (transverse, veto absolu)

Tout store/produit passe [[_Ressources/Conformité HALAL (e-commerce)]] : produit licite · pas de contrefaçon · description vraie (état, matière, origine) · **zéro chiffre/avis/témoignage inventé** · **zéro fausse urgence ni fausse rareté** (compteurs bidons, stocks mensongers = mensonge = interdit) · **zéro visage d'homme visible** + **aucune femme** sur les images · délai annoncé ≤ 30 j + respecté · transparence dropshipping/sur-commande · paiement intégral · fournisseur fiable. Si une condition manque → on ne publie pas.

## 🔁 ANTI-DOUBLON (transverse)

Avant d'ouvrir une niche : vérifier qu'elle n'est PAS déjà en usine (active ou abandonnée avec raison). Inventaire courant → [[🗂️ DASHBOARD]]. Niche abandonnée = garder la ligne + la raison (on n'y retourne pas sans nouvelle donnée).

---

## Architecture

```
Ecom Brain/
├── CLAUDE.md                ← schéma (ici)
├── 🚀 START HERE.md         ← index d'entrée (nouvelle niche / reprise / requête wiki)
├── 📖 PLAYBOOK.md           ← pipeline usine (étapes 0→10)
├── 🗂️ DASHBOARD.md         ← tracker niches/stores + prochaine action
├── 📜 Journal sessions.md   ← historique daté
├── _Brains/                 ← expertise des 5 cerveaux
│   ├── persona.md           ← RACINE — produit le BRIEF NICHE
│   ├── offres.md            ← pricing psycho, bundles, garanties, promos
│   ├── design.md            ← BRIEF → blueprint store Shopify (sections, tokens, CRO)
│   ├── copy.md              ← BRIEF → titres, descriptions, hero, FAQ, emails
│   └── marketing.md         ← BRIEF → canaux, lancement, ads, acquisition
├── _Ressources/             ← recettes exécutées (SHIP GATE, recette MCP, tokens, carte skills, halal)
├── _Templates/              ← gabarits (BRIEF NICHE, blueprint store, page produit, teardown)
├── _Scripts/                ← automatisation versionnée (future)
├── Niches/                  ← un dossier par niche (BRIEF rempli, blueprint, copy, assets)
├── raw/                     ← sources immuables (intelligence)
└── wiki/                    ← base de connaissance générée (intelligence)
```

---

## Spécificités Shopify (vs Vinted)

- **API officielle.** Shopify MCP = sanctionné par la plateforme. Full-auto sans risque ToS — on construit à découvert, pas de cadence humaine à simuler.
- **Seule étape manuelle incompressible :** la création d'un store passe par un lien d'inscription (`get-new-store-previews` → Raji signe → vrai store). Tout le reste (produits, collections, thème, pages, menus, promos, analytics) = full-auto via MCP.
- **Multi-stores :** une niche = un store. `switch-shop` pour cibler le bon store avant toute opération. Toujours vérifier avec `get-shop-info` qu'on est sur le bon store avant d'écrire.
- **Outils dédiés d'abord, GraphQL ensuite :** create-product, create-collection, create-discount… couvrent le courant. Pages, menus, metafields, thème, blogs → `graphql_mutation` (valider avec `graphql_schema` / `search_docs_chunks` avant).
- **Mode brouillon :** produits créés en `DRAFT`, store derrière mot de passe pendant le build. Passage `ACTIVE`/live = après SHIP GATE + validation Raji (même logique que le mode brouillon Vinted).
- **Feedback loop :** `run-analytics-query` après lancement → ce qui a converti (offres, pages, produits) retourne au wiki. Le store N+1 part plus intelligent que le store N.
- **Marché FR/EU :** contenu en français, prix TTC, mentions légales/CGV/rétractation 14 j (droit conso EU), RGPD (bannière cookies, politique de confidentialité).
- Recette complète : [[_Ressources/Recette build Shopify (MCP)]].

## 🧰 Skills & MCP — carte d'intégration (résumé)

Chaque cerveau **orchestre des skills existants** au lieu de réinventer. Carte complète : [[_Ressources/Skills — carte d'intégration]].

| Cerveau / étape | Skills & MCP principaux |
|---|---|
| persona | `marketing-skills:customer-research` · `marketing-skills:marketing-psychology` · `deep-research` · `marketing-skills:competitor-profiling` |
| offres | `marketing-skills:pricing-strategy` · `marketing-skills:lead-magnets` · `marketing-skills:referral-program` · Shopify `create-discount` |
| design | `ui-ux-pro-max` · `marketing-skills:page-cro` / `form-cro` / `popup-cro` · Figma MCP · `shopify-plugin:shopify-liquid` |
| copy | `marketing-skills:copywriting` · `copy-editing` · `humanizer` · `seo-content-writer` · `marketing-skills:email-sequence` |
| marketing | `marketing-skills:launch-strategy` · `paid-ads` · `ad-creative` · `social-content` · `ab-test-setup` · `analytics-tracking` |
| SEO (étape 7) | `claude-seo:seo-audit` / `seo-ecommerce` / `seo-schema` · `keyword-research` · `meta-tags-optimizer` · `marketing-skills:ai-seo` |
| build (étape 6) | **Shopify MCP** (create-product, collections, discounts, graphql) |
| images produit | `mcp nanobanana` (gemini_generate_image / gemini_edit_image) — règles halal appliquées |

---

# INTELLIGENCE mode — Schéma Wiki

> Actif uniquement en mode INTELLIGENCE (ingest/query/lint/save). Ne jamais lancer ce flux pour une tâche opérationnelle.

## Domaine

Le wiki suit le **e-commerce D2C**, Shopify en sujet principal. Axes : niches et personas, offres et pricing, CRO et design de conversion, copywriting (swipe file), acquisition (ads, SEO, email, organique), fournisseurs et logistique, concurrents et teardowns, plateformes (Shopify, alternatives), régulation (droit conso EU, RGPD, DSA).

## Trois couches

1. **`raw/`** — sources (articles, PDF, transcripts, screenshots, data, exports analytics). **Immuable.** Lecture seule. Images dans `raw/assets/`.
2. **`wiki/`** — pages markdown que je rédige et maintiens.
3. **`CLAUDE.md`** — schéma et règles.

## Layout wiki

```
wiki/
  sources/     une page par source (résumé + key takeaways), datée YYYY-MM-DD-<slug>.md
  entities/    sociétés, marques, fournisseurs, outils, personnes, régulateurs
  concepts/    sujets récurrents (aov, ltv, awareness-levels, offer-stack, cro-patterns…)
  syntheses/   analyses multi-sources, thèses, comparaisons
  queries/     Q&R sauvegardées
  index.md     catalogue — à lire en premier pour répondre
  log.md       journal chronologique — append à chaque opération
```

## Conventions de page

Frontmatter YAML obligatoire :

```yaml
---
type: source | entity | concept | synthesis | query
title: Titre lisible
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags: [ecom, ...]
sources: [[source-slug]]
---
```

Filenames kebab-case. Sources datées `YYYY-MM-DD-<slug>.md`. Wikilinks `[[slug]]` toujours ; liens orphelins OK (marquent une page à écrire).

## Opérations

- **Ingest** (high-touch, défaut) : lire la source en entier → discuter 3-6 takeaways + contradictions, **attendre l'OK** → proposer le plan de pages → écrire (source + entités/concepts cités) → MAJ `index.md` → append `log.md` → reporter. Jamais batch sans OK. Contradiction = ajouter la nouvelle claim, garder l'ancienne, lier le conflit (ne jamais supprimer).
- **Query** : lire `index.md` → pages candidates → répondre avec citations `(source: [[slug]])` / `(wiki: [[slug]])`. Si le wiki est insuffisant : le dire, ne pas inventer. Proposer de sauver en `wiki/queries/`.
- **Lint** : contradictions · stale (>30j) · orphelins · liens cassés · concepts manquants (terme 3+ fois sans page) · lacunes. Triage, pas d'auto-fix.
- **Feedback loop usine** (spécifique Ecom Brain) : après chaque lancement, les données réelles (analytics Shopify, offres qui convertissent, copy qui vend) s'ingèrent comme n'importe quelle source — `raw/` d'abord, wiki ensuite.

## Règles wiki

- Seul `raw/` fait autorité ; toute claim wiki trace vers une source (sauf synthèses, spéculation autorisée si marquée).
- Labels de confiance : `cited` / `asserted` / `speculation`.
- Chiffres = toujours unité + date. Dates absolues.
- Ne jamais supprimer une claim contredite : ajouter + lier.
- Pas de fluff, pas d'emoji dans les pages wiki. Une source = une page source.
- **Git checkpoint** après chaque ingest/save/schema-change (repo racine = `Ecom Brain/`).

## Format log / index

- `log.md` append-only : `## [YYYY-MM-DD] <op> | <sujet> | <détail 1 ligne>` (op ∈ ingest/query/lint/save/refactor/schema-change).
- `index.md` sections (Sources/Entities/Concepts/Syntheses/Queries), 1 ligne/entrée `- [[slug]] — résumé`, tri = MAJ récente d'abord.

## Boundaries

- En mode wiki : ne **jamais** modifier hors `wiki/`. Ne **jamais** modifier `raw/`. Toujours MAJ index.md + log.md. Flag les contradictions.
