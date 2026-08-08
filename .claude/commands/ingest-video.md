---
description: Transcrit une vidéo (URL ou fichier) puis l'ingère dans le wiki, avec gate de validation
argument-hint: <URL|fichier> [--whisper] [--lang fr] [--cookies chrome]
allowed-tools: Bash(./_Scripts/transcribe.sh:*), Bash(ls:*), Bash(grep:*), Bash(git add:*), Bash(git commit:*), Read, Write, Edit, Glob, Grep
---

Mode **INTELLIGENCE**. Recette de référence : `_Ressources/Recette transcription vidéo.md`. Règles wiki : `CLAUDE.md` § INTELLIGENCE. Couche 2 (concepts/entités/relations) : `_Ressources/Recette Knowledge Brain.md` — **pas ici**, cette commande s'arrête à la page source.

Cible : $ARGUMENTS

## Étape 1 — Anti-doublon (avant toute capture)

Lire `wiki/index.md` et lister `raw/transcripts/`. Si la même vidéo ou le même sujet/chaîne est déjà présent : le dire et demander si on enrichit la page existante plutôt que d'en créer une nouvelle. Ne pas capturer deux fois la même source.

## Étape 2 — Capture

```bash
./_Scripts/transcribe.sh $ARGUMENTS
```

Le script choisit seul la voie (sous-titres existants, sinon Whisper local) et écrit `raw/transcripts/YYYY-MM-DD-<slug>.md`. En cas d'échec, appliquer les cas particuliers de la recette § 1 (`--whisper`, `--cookies chrome`, fichier local) — ne jamais écrire un transcript à la main.

## Étape 3 — Lecture intégrale

Lire **tout** le transcript produit. Pas de skim, pas d'extraction par mots-clés.

## Étape 4 — GATE (obligatoire, s'arrêter ici)

Présenter à Raji, sans rien écrire dans `wiki/` :

- ce que couvre la vidéo (3 lignes)
- **3 à 6 claims candidates**, chacune avec son timestamp `@HH:MM:SS` et son label `cited` / `asserted` / `speculation`
- les **contradictions** avec des pages wiki existantes
- les entités et concepts qui *semblent* dignes d'une page (juste repérage — la création/fusion réelle se fait dans `/concept-extract`, pas ici)
- le **hook opé** proposé : quelle niche, quel artefact (BRIEF NICHE, offre, copy, teardown, pattern CRO)

**Attendre l'OK explicite.** Aucune écriture wiki avant.

## Étape 5 — Écriture (après OK seulement)

Écrire **uniquement** `wiki/sources/YYYY-MM-DD-<slug>.md` — frontmatter (`type: source`, `sources: [[<slug-transcript>]]`, `tags`), puis le corps avec ces sections exactes (format pinné pour que `/concept-extract` puisse le parser) :

```markdown
## Résumé

<5 lignes max>

## Claims

- **[HH:MM:SS]** `cited|asserted|speculation` — <texte de la claim>. → concepts: [[Nom Concept]], [[Nom Entité]]
- **[HH:MM:SS]** `cited|asserted|speculation` — <texte>. → concepts: [[Nom Concept]]

## Contradictions repérées

- vs [[slug-ou-page-existante]] @HH:MM:SS : <en quoi ça diverge>

## Hook opérationnel

<niche / artefact concerné, ou "aucun" si connaissance générale>
```

Règles : chiffres toujours avec unité + date, dans la claim elle-même. Une claim = une ligne, jamais de paragraphe. Le `→ concepts:` liste les candidats sans les créer (fait par `/concept-extract`). Contradiction avec une page existante = décrite ici, jamais résolue ici.

Puis : `wiki/index.md` (une ligne, MAJ récente en premier) → `wiki/log.md` (`## [YYYY-MM-DD] ingest | <sujet> | <détail 1 ligne>`) → git checkpoint.

**Ne pas créer/modifier `wiki/entities/`, `wiki/concepts/`, `wiki/topics/` ici.** Dire explicitement à Raji : « prochaine étape → `/concept-extract <slug> --dry-run` ». Ne rien modifier hors `wiki/` (et jamais `raw/`). Si le hook opé touche une niche en cours, le signaler à la fin — mais ne pas modifier `Niches/` sans demande explicite.
