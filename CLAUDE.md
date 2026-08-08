# CLAUDE.md — Ecom Brain : Usine à stores Shopify (Modes, Routing, Pipeline & Schéma Wiki)

> À lire au début de chaque session. Ce projet a DEUX modes. On route d'abord, on agit ensuite.
> Cloné du système Vinted (méthode prouvée), adapté à la **création de stores Shopify par niche**, full-auto via **Shopify MCP** (API officielle — zéro risque ToS). Marché = **France/EU** par défaut.

---

## 🔀 Modes & Routing (lire en premier)

Projet **opérationnel par défaut**, **intelligence à la demande**.

| Mode | Quand | Piloté par | Touche |
|---|---|---|---|
| **OPÉRATIONNEL** (défaut) | "nouvelle niche", "go store X", brief, design, copy, build, offre, lancement, "où en sommes-nous" | `00_CERVEAU_MERE/00_Orchestrateur.md` (chef) → `📖 PLAYBOOK.md` + le cerveau de l'étape | Niches/, DASHBOARD, Shopify (MCP) |
| **INTELLIGENCE** (wiki) | "ingest", "query", "lint", "save", déposer un fichier dans `raw/`, "qu'est-ce qu'on sait sur X" | ce CLAUDE.md (§ wiki) + `wiki/index.md` | wiki/ seulement |

**Règle de routing :** si l'utilisateur veut *créer/optimiser/lancer un store ou une niche* → OPÉRATIONNEL (ne pas lancer le flux wiki). S'il veut *capturer/synthétiser/rappeler une connaissance* → INTELLIGENCE. Si ambigu : faire la tâche opé et **déposer passivement** une note dans le wiki après.

## 🧭 Hiérarchie de contrôle (un chef, cinq cerveaux)

Les cerveaux ne sont **pas des pairs à plat**. Un cerveau mère au-dessus, cinq cerveaux spécialisés dessous, une racine d'artefact.

```
                    CLAUDE.md  ← constitution (ce fichier)
                        │
              00_CERVEAU_MERE  ← contexte global + gates (HALAL, SHIP GATE)
       [[00_CERVEAU_MERE/00_Orchestrateur]]  ← CHEF : route, arbitre, tient le fil
                        │  délègue selon l'étape (PLAYBOOK)
   ┌──────────┬─────────┼─────────┬──────────┐
  01          02        03        04         05
INTENTION  CRÉATION  TECHNIQUE  NICHE     META ADS
 (Google)  (persona   (Shopify  (filtre   (interruption)
           = RACINE    design)   amont)
           d'artefact : produit le BRIEF, que les autres CONSOMMENT)
```

- **[[00_CERVEAU_MERE/00_Orchestrateur]]** = le chef opérationnel. Il ne produit aucun livrable : il route la demande (mode + étape + cerveau), pose les gates au bon moment, arbitre les conflits (ordre d'autorité **HALAL > Brand > CRO > SEO > Perf**) et tient le fil de session. Il **pointe**, il ne récite pas.
- **Le Cerveau Mère porte ce qui ne change pas d'une niche à l'autre** : identité de marque, catalogue consolidé, stratégie, et les deux gates. Un cerveau spécialisé qui contredit le Cerveau Mère a tort par définition.
- **persona** (dans `02`) reste la **racine d'artefact** (produit le BRIEF) — distinct du contrôle : la racine dit *quoi*, le chef dit *qui agit quand*.
- **Contexte confiné** : chaque cerveau travaille avec ses propres fichiers. Une donnée ultra-spécifique reste dans son cerveau, elle ne remonte pas alourdir le Cerveau Mère. C'est ce qui évite qu'une session doive tout charger pour agir.
- **Skills propres vs partagés** : un skill peut appartenir à un seul cerveau (`ui-ux-pro-max` → `03`) ou être partagé (`marketing-skills:marketing-psychology` → `02` + `04`). Répartition dans [[_Systeme/Skills — carte d'intégration]] ; pour un partagé, on passe le contexte du cerveau appelant.
- **Discipline de liens** : voir § Architecture ci-dessous. Elle est contraignante, pas indicative.

## 🗺️ Source de vérité (un seul endroit par chose — jamais dupliquer)

| Type de connaissance | Vit dans | PAS dans |
|---|---|---|
| La méthode (le pipeline usine, l'ordre des étapes) | `📖 PLAYBOOK.md` | wiki |
| L'expertise ET les recettes d'un cerveau (construire un persona, une offre, un design, une campagne…) | le dossier du **cerveau concerné** | PLAYBOOK/wiki |
| Ce qui est vrai sur toutes les niches (identité, catalogue, stratégie, gates) | `00_CERVEAU_MERE/` | les cerveaux spécialisés |
| Outillage qui ne sert aucun cerveau en particulier (carte skills, recettes wiki/vidéo) | `_Systeme/` | cerveaux |
| Intelligence cumulative (personas construits, teardowns concurrents, offres gagnantes, swipe copy, fournisseurs, patterns CRO) | `wiki/` | _Ressources |
| Transcript brut d'une vidéo (mot à mot, horodaté) | `raw/transcripts/` — immuable | wiki (n'y va que la synthèse citée) |
| État d'une niche (statut, étape, store, métriques) | frontmatter de `Niches/<niche>/_index.md` (rendu live par `Niches/Niches.base`) | table markdown recopiée |
| Tracker vivant (vue d'ensemble + Prochaine action + log) | `🗂️ DASHBOARD.md` (embarque la Base) | wiki/log |
| Artefacts par niche (BRIEF NICHE rempli, blueprint, copy finale) | `Niches/<niche>/` | les cerveaux |
| Routeur cross-session (pointeurs) | mémoire `~/.claude/.../memory/` | — |

Test : *"quand est-ce que je fais ça ?"* → PLAYBOOK. *"comment je fais ça ?"* → le cerveau qui l'exécute. *"vrai sur toutes les niches ?"* → 00_CERVEAU_MERE. *"connaissance qui grandit à mesure qu'on apprend"* → wiki. *"produit d'une niche précise"* → Niches/.

---

## 🧠 LE BRIEF NICHE — artefact racine (la colonne vertébrale)

**Règle n°1 du système :** le persona n'est pas un cerveau pair, c'est la racine. `02_CERVEAU_CREATION_ET_CONVERSION/persona.md` **produit** le BRIEF NICHE ; tous les autres cerveaux le **consomment**. Aucun cerveau ne réinvente le persona dans son coin. Le BRIEF est le **seul** artefact liable d'un cerveau à l'autre.

Schéma (template complet : [[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)]]) :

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

> [!warning] Aucun store ne passe live sans la checklist [[00_CERVEAU_MERE/05_SHIP GATE]], dans cet ordre
> **HALAL (veto) → Brand (confiance) → CRO (convertit) → SEO (trafic) → Perf (vitesse).**
> Un critère rate → on ne publie pas. Le gate est **intégré au build** (étapes 4-7), pas seulement vérifié à la fin. C'est aussi l'ordre d'arbitrage du chef ([[00_CERVEAU_MERE/00_Orchestrateur]] §4).

## ☪️ GATE HALAL — Bai Salam (transverse, veto absolu)

> [!danger] Veto absolu — une condition manque, on ne publie pas
> Tout store/produit passe [[00_CERVEAU_MERE/04_Conformité HALAL]] :
> - produit licite · pas de contrefaçon · description vraie (état, matière, origine)
> - **zéro chiffre/avis/témoignage inventé**
> - **zéro fausse urgence ni fausse rareté** (compteurs bidons, stocks mensongers = mensonge = interdit)
> - **zéro visage d'homme visible** + **aucune femme** sur les images
> - délai annoncé ≤ 30 j + respecté · transparence dropshipping/sur-commande · paiement intégral · fournisseur fiable

## 🔁 ANTI-DOUBLON (transverse)

Avant d'ouvrir une niche : vérifier qu'elle n'est PAS déjà en usine (active ou abandonnée avec raison). Inventaire courant → [[🗂️ DASHBOARD]]. Niche abandonnée = garder la ligne + la raison (on n'y retourne pas sans nouvelle donnée).

---

## Architecture

Architecture **5 Cerveaux + Cerveau Mère**. Un dossier = un cerveau = un lobe du graph. Chaque cerveau porte sa méthode, ses gabarits et ses fichiers de travail — on ne cherche plus « la ressource » ailleurs que dans le cerveau qui s'en sert.

```
Ecom Brain/
├── CLAUDE.md                ← constitution (ici)
├── 🚀 START HERE.md         ← index d'entrée
├── 📖 PLAYBOOK.md           ← pipeline usine (étapes 0→10) — le FIL, transverse aux cerveaux
├── 🗂️ DASHBOARD.md         ← tracker niches/stores + prochaine action
├── 📜 Journal sessions.md   ← historique daté
│
├── 00_CERVEAU_MERE/         ← CONTEXTE GLOBAL : ce qui est vrai sur TOUTES les niches
│   ├── 00_Orchestrateur.md      ← CHEF — route, arbitre, tient le fil (ne produit rien)
│   ├── 01_Identite_Marque.md    ← mission, valeurs, tonalité, ce qui ne change jamais
│   ├── 02_Catalogue_Produits.md ← catalogue consolidé toutes niches
│   ├── 03_Strategie_Generale.md ← objectifs, marchés, critères d'arrêt d'une niche
│   ├── 04_Conformité HALAL.md   ← VETO ABSOLU (transverse)
│   └── 05_SHIP GATE.md          ← aucun store live sans 5/5 (transverse)
│
├── 01_CERVEAU_INTENTION_ET_VEILLE/   ← capte la demande QUI EXISTE (SEO · GEO · Google Ads)
├── 02_CERVEAU_CREATION_ET_CONVERSION/← persona (RACINE : produit le BRIEF) · offres · copy
├── 03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/← design · build Shopify MCP · tokens · perf
├── 04_CERVEAU_NICHE_ET_SOURCING/     ← FILTRE AMONT : valide par canal · sourcing · marges
├── 05_CERVEAU_META_ADS/              ← crée la demande par INTERRUPTION (Meta/TikTok)
│
├── _Systeme/                ← ne sert aucun cerveau en particulier (carte skills, recettes wiki/vidéo)
├── _Scripts/                ← automatisation versionnée (transcribe.sh, srt2md.py, relink.py)
├── Niches/                  ← un dossier par niche + Niches.base (tracker live)
│   └── <niche>/_index.md    ← record card (frontmatter = source de l'état, lu par la Base)
├── raw/                     ← sources immuables (intelligence) · `raw/transcripts/` = vidéos transcrites
└── wiki/                    ← base de connaissance générée (intelligence) + `wiki/_gabarits/`
```

**Deux axes, pas un seul.** Les dossiers disent **QUI** agit (le cerveau) ; le `📖 PLAYBOOK.md` dit **QUAND** (l'étape). Les deux se croisent :

| Étape du pipeline | Cerveau qui l'exécute |
|---|---|
| 0 anti-doublon · 1 intake niche | `04_CERVEAU_NICHE_ET_SOURCING` |
| 2 persona → BRIEF NICHE · 3 offre · 5 copy | `02_CERVEAU_CREATION_ET_CONVERSION` |
| 4 blueprint design · 6 build Shopify | `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE` |
| 7 passe SEO | `01_CERVEAU_INTENTION_ET_VEILLE` |
| 8 SHIP GATE | `00_CERVEAU_MERE` (gate, pas production) |
| 9 lancement · ads | `05_CERVEAU_META_ADS` (payant) + `01` (organique/Google) |
| 10 feedback loop | `wiki/` (mode INTELLIGENCE) |

**Google ≠ Meta, volontairement.** `01` capte une intention déjà formulée (l'internaute cherche) ; `05` crée la demande par interruption (l'internaute ne cherchait rien). Deux états d'esprit, deux méthodes, deux grilles de validation produit (`04`) — on ne lance pas sur Meta un produit qui ne marche que sur Google.

### 🔗 Discipline de liens (contraignante — elle fait le graph)

> [!important] Un fichier lie son cerveau, pas le vault entier
> 1. Un fichier lie **les autres fichiers de son propre cerveau** — librement.
> 2. Il lie **le hub de son cerveau** (`00_Cerveau <NOM>.md`).
> 3. Le hub d'un cerveau est **le seul** autorisé à lier `[[00_CERVEAU_MERE/00_Orchestrateur]]`.
> 4. **Jamais** de wikilink vers `📖 PLAYBOOK`, `🗂️ DASHBOARD`, `CLAUDE.md`, `🚀 START HERE`, ni vers un fichier d'un autre cerveau. On les cite en **texte simple** : « voir le PLAYBOOK étape 7 », pas `[[📖 PLAYBOOK]]`.
> 5. Exception unique : le **BRIEF NICHE**, artefact partagé, reste liable depuis n'importe quel cerveau.
>
> Mesure : `python3 _Scripts/graph_audit.py`. Un lien navigationnel de plus = un lobe de moins.

---

## Spécificités Shopify (vs Vinted)

- **API officielle.** Shopify MCP = sanctionné par la plateforme. Full-auto sans risque ToS — on construit à découvert, pas de cadence humaine à simuler.
- **Seule étape manuelle incompressible :** la création d'un store passe par un lien d'inscription (`get-new-store-previews` → Raji signe → vrai store). Tout le reste (produits, collections, thème, pages, menus, promos, analytics) = full-auto via MCP.
- **Multi-stores :** une niche = un store. `switch-shop` pour cibler le bon store avant toute opération. Toujours vérifier avec `get-shop-info` qu'on est sur le bon store avant d'écrire.
- **Outils dédiés d'abord, GraphQL ensuite :** create-product, create-collection, create-discount… couvrent le courant. Pages, menus, metafields, thème, blogs → `graphql_mutation` (valider avec `graphql_schema` / `search_docs_chunks` avant).
- **Mode brouillon :** produits créés en `DRAFT`, store derrière mot de passe pendant le build. Passage `ACTIVE`/live = après SHIP GATE + validation Raji (même logique que le mode brouillon Vinted).
- **Feedback loop :** `run-analytics-query` après lancement → ce qui a converti (offres, pages, produits) retourne au wiki. Le store N+1 part plus intelligent que le store N.
- **Marché FR/EU :** contenu en français, prix TTC, mentions légales/CGV/rétractation 14 j (droit conso EU), RGPD (bannière cookies, politique de confidentialité).
- Recette complète : [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP)]].

## 🧰 Skills & MCP — carte d'intégration (résumé)

Chaque cerveau **orchestre des skills existants** au lieu de réinventer. Carte complète : [[_Systeme/Skills — carte d'intégration]].

| Cerveau | Skills & MCP principaux |
|---|---|
| `01` INTENTION | `claude-seo:seo-audit` / `seo-ecommerce` / `seo-schema` · `keyword-research` · `serp-analysis` · `meta-tags-optimizer` · `marketing-skills:ai-seo` · `marketing-skills:programmatic-seo` · MCP `ubersuggest` |
| `02` CRÉATION — persona | `marketing-skills:customer-research` · `marketing-skills:marketing-psychology` · `deep-research` · `marketing-skills:competitor-profiling` |
| `02` CRÉATION — offres | `marketing-skills:pricing-strategy` · `marketing-skills:lead-magnets` · `marketing-skills:referral-program` · Shopify `create-discount` |
| `02` CRÉATION — copy | `marketing-skills:copywriting` · `copy-editing` · `humanizer` · `seo-content-writer` · `marketing-skills:email-sequence` |
| `03` TECHNIQUE | `ui-ux-pro-max` · `marketing-skills:page-cro` / `form-cro` / `popup-cro` · Figma MCP · `shopify-plugin:shopify-liquid` · `playwright-cli` · **Shopify MCP** (étape 6) |
| `04` NICHE | `deep-research` · `marketing-skills:competitor-profiling` · `firecrawl` · `keyword-research` · `serp-analysis` |
| `05` META ADS | `marketing-skills:launch-strategy` · `paid-ads` · `ad-creative` · `social-content` · `ab-test-setup` · `analytics-tracking` |
| images produit (`03`/`05`) | `mcp nanobanana` (gemini_generate_image / gemini_edit_image) — **règles halal appliquées** : zéro visage d'homme, aucune femme |

---

# INTELLIGENCE mode — Schéma Wiki

> Actif uniquement en mode INTELLIGENCE (ingest/query/lint/save). Ne jamais lancer ce flux pour une tâche opérationnelle.

## Domaine

Le wiki suit le **e-commerce D2C**, Shopify en sujet principal. Axes : niches et personas, offres et pricing, CRO et design de conversion, copywriting (swipe file), acquisition (ads, SEO, email, organique), fournisseurs et logistique, concurrents et teardowns, plateformes (Shopify, alternatives), régulation (droit conso EU, RGPD, DSA).

## Trois couches

1. **`raw/`** — sources (articles, PDF, transcripts, screenshots, data, exports analytics). **Immuable.** Lecture seule. Images dans `raw/assets/`, transcrits vidéo dans `raw/transcripts/` (produits par `_Scripts/transcribe.sh`, jamais édités à la main).
2. **`wiki/`** — pages markdown que je rédige et maintiens.
3. **`CLAUDE.md`** — schéma et règles.

## Layout wiki

```
wiki/
  sources/     une page par source (résumé + key takeaways), datée YYYY-MM-DD-<slug>.md
  entities/    sociétés, marques, fournisseurs, outils, personnes, régulateurs
  concepts/    sujets récurrents (aov, ltv, awareness-levels, offer-stack, cro-patterns…)
  topics/      hubs de navigation, grandes catégories stables (Ecommerce, Paid Ads…) — rare, pas de contenu propre
  syntheses/   analyses multi-sources, thèses, comparaisons
  queries/     Q&R sauvegardées
  index.md     catalogue — à lire en premier pour répondre
  log.md       journal chronologique — append à chaque opération
```

## Conventions de page

Frontmatter YAML obligatoire :

```yaml
---
type: source | entity | concept | topic | synthesis | query
title: Titre lisible
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags: [ecom, ...]
sources: [[source-slug]]
---
```

`concept`/`entity` portent en plus `aliases: []`, `topics: [[[Topic]]]`, `knowledge_domain: ecommerce|technical|general`, `brains: []` (lequel des 5 cerveaux — `persona`/`offres`/`design`/`copy`/`marketing` — consomme cette connaissance ; vide = général, aucun cerveau spécifique), `relations: [{type, target}]` (types fermés : `dépend_de`/`utilise`/`permet`/`contredit`/`complète`) — schéma complet, anti-doublon et gabarits : [[_Systeme/Recette Knowledge Brain]].

Filenames kebab-case. Sources datées `YYYY-MM-DD-<slug>.md`. Wikilinks `[[slug]]` toujours ; liens orphelins OK (marquent une page à écrire). Une **claim n'est pas un type de page** : elle vit en ligne dans la section `## Claims` de sa source, jamais en fichier séparé (anti-sprawl) — voir [[_Systeme/Recette Knowledge Brain]].

## Opérations

- **Transcribe** : `_Scripts/transcribe.sh <URL|fichier>` → `raw/transcripts/YYYY-MM-DD-<slug>.md` horodaté (sous-titres existants si dispo, sinon Whisper local — bascule automatique). La capture n'est **pas** une ingestion : elle s'arrête à `raw/`. Recette : [[_Systeme/Recette transcription vidéo]]. Raccourci bout en bout : `/ingest-video`.
- **Ingest** (high-touch, défaut) : lire la source en entier → discuter 3-6 takeaways + contradictions, **attendre l'OK** → écrire la page source avec ses `## Claims` → MAJ `index.md` → append `log.md` → reporter. Jamais batch sans OK. Contradiction = ajouter la nouvelle claim, garder l'ancienne, lier le conflit (ne jamais supprimer). Ne crée/enrichit **pas** les pages concept/entity — c'est `/concept-extract` (couche 2, [[_Systeme/Recette Knowledge Brain]]), décorrélé exprès pour qu'un souci d'extraction ne pollue jamais un ingest frais.
- **Concept-extract** (couche 2) : `/concept-extract <slug-source> [--dry-run]` — filtre qualité > quantité, résout contre l'existant (lexical puis jugement Claude, anti-doublon en 3 passes), trace la provenance concept→claim→source→timestamp, propose des relations (types fermés). Gate avant écriture, comme Ingest. Recette : [[_Systeme/Recette Knowledge Brain]].
- **Query** : lire `index.md` → pages candidates → répondre avec citations `(source: [[slug]])` / `(wiki: [[slug]])`. Si le wiki est insuffisant : le dire, ne pas inventer. Proposer de sauver en `wiki/queries/`.
- **Lint** : contradictions · stale (>30j) · orphelins · liens cassés · concepts manquants (terme 3+ fois sans page) · lacunes. Triage, pas d'auto-fix.
- **Hygiène du noyau** (rituel ~mensuel, ou dès qu'une session doit charger beaucoup de contexte pour démarrer) : `CLAUDE.md` trop long/redondant → proposer une compression ; [[🗂️ DASHBOARD]] désynchronisé de l'état réel des niches ; un `_Brains/*.md` qui a dérivé de la pratique observée. Triage seulement — aucune réécriture sans l'accord de Raji, le noyau est la constitution.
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
