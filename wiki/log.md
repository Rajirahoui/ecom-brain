---
type: log
title: Wiki log — journal chronologique
created: 2026-07-07
updated: 2026-07-07
tags: [ecom, log]
---

# Wiki log

Append-only. Format : `## [YYYY-MM-DD] <op> | <sujet> | <detail 1 ligne>` — op ∈ ingest/query/lint/save/refactor/schema-change.

## [2026-07-07] schema-change | creation du wiki | structure initiale (sources/entities/concepts/syntheses/queries), domaine = e-commerce D2C Shopify

## [2026-08-08] schema-change | pipeline video | ajout op Transcribe + couche raw/transcripts/ (transcribe.sh : sous-titres ou Whisper local) ; ingest via /ingest-video, recette dans _Ressources

## [2026-08-08] schema-change | knowledge brain couche 2 | types concept/entity/topic étendus (aliases, relations, knowledge_domain), claims = ligne dans source (pas de fichier), anti-doublon 3 passes phase 1 (lexical + jugement Claude, sans vector DB), /concept-extract décorrélé de /ingest-video ; phase 2 (LanceDB + mlx-community/multilingual-e5-large-mlx + /brain-ask) planifiée, pas codée

## [2026-08-08] schema-change | mémoire par cerveau + hygiène noyau | suite à ingestion vidéo nath.build (archi "5 cerveaux") : ajout champ brains: (tag, pas de silo physique) sur concept/entity, ligne mémoire ajoutée aux inputs copy/design/marketing (persona/offres l'avaient déjà), rituel Hygiène du noyau ajouté à l'op Lint (CLAUDE.md § Opérations)
