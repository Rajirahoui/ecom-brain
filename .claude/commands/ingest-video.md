---
description: Transcrit une vidéo (URL ou fichier) puis l'ingère dans le wiki, avec gate de validation
argument-hint: <URL|fichier> [--whisper] [--lang fr] [--cookies chrome]
allowed-tools: Bash(./_Scripts/transcribe.sh:*), Bash(ls:*), Bash(grep:*), Bash(git add:*), Bash(git commit:*), Read, Write, Edit, Glob, Grep
---

Mode **INTELLIGENCE**. Recette de référence : `_Ressources/Recette transcription vidéo.md`. Règles wiki : `CLAUDE.md` § INTELLIGENCE.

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
- **3 à 6 takeaways**, chacun avec son timestamp `@HH:MM:SS` et son label `cited` / `asserted` / `speculation`
- les **contradictions** avec des pages wiki existantes
- les entités et concepts à créer ou enrichir
- le **hook opé** proposé : quelle niche, quel artefact (BRIEF NICHE, offre, copy, teardown, pattern CRO)

**Attendre l'OK explicite.** Aucune écriture wiki avant.

## Étape 5 — Écriture (après OK seulement)

1. `wiki/sources/YYYY-MM-DD-<slug>.md` — frontmatter complet (`type: source`, `sources: [[<slug-transcript>]]`), grille de la recette § 3.4. Chiffres toujours avec unité + date. Contradiction = ajouter la nouvelle claim, garder l'ancienne, lier les deux.
2. Pages `wiki/entities/` et `wiki/concepts/` citées : créer ou enrichir.
3. `wiki/index.md` — une ligne par page, MAJ récente en premier.
4. `wiki/log.md` — append `## [YYYY-MM-DD] ingest | <sujet> | <détail 1 ligne>`.
5. Git checkpoint.

Ne rien modifier hors `wiki/` (et jamais `raw/`). Si le hook opé touche une niche en cours, le signaler à la fin — mais ne pas modifier `Niches/` sans demande explicite.
