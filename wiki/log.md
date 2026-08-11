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

## [2026-08-08] schema-change | restructuration 6 cerveaux | _Brains/_Ressources/_Templates dissous dans 00_CERVEAU_MERE + 5 cerveaux spécialisés ; HALAL et SHIP GATE dans la Mère ; discipline de liens contraignante (CLAUDE.md) outillée par _Scripts/graph_audit.py et delink.py ; modularité du graph -0,009 -> +0,392 ; champ brains: renommé cerveaux:

## [2026-08-08] ingest | Google Ads / Shopping (Yass Fox, 2025-01-16) | 1re source du wiki : 17 claims horodatées, dont Merchant Center exigeant des délais décomposés identiques au site (converge avec le gate HALAL) et seuils de volume de recherche asserted par un vendeur de formation ; résultats d'élèves marqués speculation, non republiables

## [2026-08-08] ingest | concept-extract:2025-01-16-guide-complet-google-ads | 12 concepts + 5 entites + 2 topics crees, 7 relations, 0 doublon (wiki vierge) ; 8 candidats ecartes par le filtre qualite ; champ cerveaux: etendu a MERE

## [2026-08-11] refactor | discipline de liens etendue aux index | regle 6 dans CLAUDE.md : le graph d'Obsidian n'est pas oriente, donc les fichiers racine et _Systeme ne lient plus que des hubs. 61 wikilinks degrades en chemin code-inline dans 8 fichiers ; modularite +0,490 -> +0,568, intra-lobe 68% -> 81%, 0 orphelin. graph_audit.py et delink.py corriges sur 4 angles morts : dossiers en point non exclus (comptait 285 fichiers au lieu de 76), cibles .base non resolues, wikilinks entre backticks comptes comme liens, aliases ignores. Alias poses sur les 8 hubs.

## [2026-08-11] ingest | concept-extract:2025-01-16-guide-complet-google-ads (2e passe) | 5 concepts + 1 entite crees a partir des candidats ecartes en 1re passe : Validation de niche, Phase d'apprentissage, Shopping Standard vs Performance Max, Taux de conversion, Preuve inverifiable, Nabu. 1 candidat maintenu IGNORE (durabilite d'une boutique : posture d'auteur, fond deja porte par le gate HALAL) et delie dans la source. ROAS break-even resolu en alias existant de ROAS, lien source corrige en [[ROAS|ROAS break-even]]. 3 relations declarees.

## [2026-08-08] refactor | hygiene du noyau | CLAUDE.md 275 -> 190 lignes (-31% de contexte par tour) : bloc INTELLIGENCE deplace en wiki/_SCHEMA.md derriere un pointeur, table des skills et specificites Shopify degonflees (duplication), via le skill writing-for-agents
