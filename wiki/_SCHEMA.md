---
type: schema
title: Schéma du wiki — mode INTELLIGENCE
updated: 2026-08-08
tags: [wiki, intelligence, schema]
aliases:
  - SCHEMA
  - Schema wiki
---

# Schéma du wiki — mode INTELLIGENCE

> Ce fichier porte **tout** le mode INTELLIGENCE : domaine, couches, layout, conventions de page, opérations, règles, formats, limites.
> Il vit hors de `CLAUDE.md` exprès : une session opérationnelle (nouvelle niche, build, copy, lancement) ne le charge jamais. `CLAUDE.md` n'en garde que le pointeur.
> Le routage entre modes reste dans `CLAUDE.md` § Modes & Routing.

## Domaine

Le wiki suit le **e-commerce D2C**, Shopify en sujet principal. Axes : niches et personas, offres et pricing, CRO et design de conversion, copywriting (swipe file), acquisition (ads, SEO, email, organique), fournisseurs et logistique, concurrents et teardowns, plateformes (Shopify, alternatives), régulation (droit conso EU, RGPD, DSA).

## Trois couches

1. **`raw/`** — sources (articles, PDF, transcripts, screenshots, data, exports analytics). **Immuable.** Lecture seule. Images dans `raw/assets/`, transcrits vidéo dans `raw/transcripts/` (produits par `_Scripts/transcribe.sh`, jamais édités à la main), pages web capturées dans `raw/web/` (markdown rendu — les pages en JavaScript ne se récupèrent pas par un fetch simple, il faut un moteur qui exécute la page).
2. **`wiki/`** — pages markdown rédigées et maintenues par Claude.
3. **`CLAUDE.md`** — constitution et routage.

## Layout

```
wiki/
  sources/     une page par source (résumé + claims horodatées), datée YYYY-MM-DD-<slug>.md
  entities/    sociétés, marques, fournisseurs, outils, personnes, régulateurs
  concepts/    connaissances précises et durables (cac, roas, awareness-levels, cro-patterns…)
  topics/      hubs de navigation, grandes catégories stables — rares, pas de contenu propre
  syntheses/   analyses multi-sources, thèses, comparaisons
  queries/     Q&R sauvegardées
  _gabarits/   modèles de page (concept, entity, topic)
  index.md     catalogue — à lire en premier pour répondre
  log.md       journal chronologique — append à chaque opération
  _SCHEMA.md   ce fichier
```

Les trois gabarits, à copier avant d'écrire une page : [[wiki/_gabarits/Concept (template)|Concept]] · [[wiki/_gabarits/Entity (template)|Entity]] · [[wiki/_gabarits/Topic (template)|Topic]].

## Conventions de page

Frontmatter YAML obligatoire :

```yaml
---
type: source | entity | concept | topic | synthesis | query
title: Titre lisible
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags: [...]
sources: "[[wiki/sources/<slug>]]"
---
```

`concept`/`entity` portent en plus `aliases: []`, `topics: []`, `knowledge_domain: ecommerce|technical|general`, `cerveaux: []` (lequel des 6 cerveaux — `MERE`/`INTENTION`/`CREATION`/`TECHNIQUE`/`NICHE`/`META` — consomme cette connaissance ; vide = général), `relations: [{type, target}]` (types fermés : `dépend_de`/`utilise`/`permet`/`contredit`/`complète`). Schéma complet, anti-doublon et gabarits : [[_Systeme/Recette Knowledge Brain]].

Filenames kebab-case. Sources datées `YYYY-MM-DD-<slug>.md`. Wikilinks `[[slug]]` toujours ; liens orphelins OK (marquent une page à écrire).

> [!warning] Source brute et page wiki portent le même nom — par construction
> `raw/<couche>/<slug>.md` et `wiki/sources/<slug>.md` sont homonymes : un lien par nom seul est ambigu. Toute référence à l'un des deux s'écrit en **chemin complet** — `[[raw/transcripts/<slug>]]`, `[[raw/web/<slug>]]`, `[[wiki/sources/<slug>|Titre]]`.
> C'est la **seule** homonymie tolérée du vault, et elle est voulue : elle rend visible qu'une page wiki a toujours une source brute derrière elle. `python3 _Scripts/graph_audit.py` la comptera comme collision — c'est normal, il doit y en avoir exactement autant que de pages `sources/`. Toute autre collision est un défaut.

Une **claim n'est pas un type de page** : elle vit en ligne dans la section `## Claims` de sa source, jamais en fichier séparé (anti-sprawl).

## Opérations

- **Transcribe** : `_Scripts/transcribe.sh <URL|fichier>` → `raw/transcripts/YYYY-MM-DD-<slug>.md` horodaté (sous-titres existants si dispo, sinon Whisper local — bascule automatique). La capture n'est **pas** une ingestion : elle s'arrête à `raw/`. Recette : [[_Systeme/Recette transcription vidéo]]. Raccourci bout en bout : `/ingest-video`.
- **Ingest** (high-touch, défaut) : lire la source en entier → présenter 3-6 claims + contradictions, **attendre l'OK** → écrire la page source avec ses `## Claims` → MAJ `index.md` → append `log.md` → reporter. Jamais de batch sans OK. Contradiction = ajouter la nouvelle claim, garder l'ancienne, lier le conflit. Ne crée/enrichit **pas** les pages concept/entity — c'est `/concept-extract`, décorrélé exprès pour qu'un souci d'extraction ne pollue jamais un ingest frais.
- **Concept-extract** (couche 2) : `/concept-extract <slug-source> [--dry-run]` — filtre qualité > quantité, résout contre l'existant (lexical puis jugement, anti-doublon en 3 passes), trace la provenance concept→claim→source→timestamp, propose des relations (types fermés). Gate avant écriture, comme Ingest. Recette : [[_Systeme/Recette Knowledge Brain]].
- **Query** : lire `index.md` → pages candidates → répondre avec citations `(source: [[slug]])` / `(wiki: [[slug]])`. Si le wiki est insuffisant : le dire, ne pas inventer. Proposer de sauver en `wiki/queries/`.
- **Lint** : contradictions · stale (>30 j) · orphelins · liens cassés · concepts manquants (terme 3+ fois sans page) · lacunes. Triage, pas d'auto-fix.
- **Hygiène du noyau** (rituel ~mensuel, ou dès qu'une session doit charger beaucoup de contexte pour démarrer) : `CLAUDE.md` trop long ou redondant → proposer une compression ; `🗂️ DASHBOARD.md` désynchronisé de l'état réel des niches ; un fichier de cerveau qui a dérivé de la pratique observée. Triage seulement — aucune réécriture sans l'accord de Raji, le noyau est la constitution.
- **Feedback loop usine** : après chaque lancement, les données réelles (analytics Shopify, offres qui convertissent, copy qui vend) s'ingèrent comme n'importe quelle source — `raw/` d'abord, wiki ensuite.

## Règles

- Seul `raw/` fait autorité ; toute claim wiki trace vers une source (sauf synthèses, spéculation autorisée si marquée).
- Labels de confiance : `cited` / `asserted` / `speculation`. Un label se **recopie** tel quel du transcript à la source, puis de la source au concept — il ne s'améliore jamais en remontant la chaîne.
- Chiffres = toujours unité + date. Dates absolues.
- Une claim contredite se **garde** : on ajoute la nouvelle et on lie les deux.
- Pas de fluff, pas d'emoji dans les pages wiki. Une source = une page source.
- **Git checkpoint** après chaque ingest / save / schema-change (repo racine = `Ecom Brain/`).

## Format log et index

- `log.md` append-only : `## [YYYY-MM-DD] <op> | <sujet> | <détail 1 ligne>` (op ∈ ingest / query / lint / save / refactor / schema-change).
- `index.md` sections (Sources / Entities / Concepts / Topics / Syntheses / Queries), 1 ligne par entrée `- [[slug]] — résumé`, tri = MAJ récente d'abord.

## Limites

En mode wiki, les écritures restent **dans `wiki/`** — `raw/` est en lecture seule, le reste du vault n'est pas touché. `index.md` et `log.md` sont mis à jour à chaque opération, et les contradictions sont signalées.
