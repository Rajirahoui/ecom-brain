---
type: index
title: START HERE — index d'entrée
updated: 2026-07-09
tags: [ecom, index]
---

# 🚀 START HERE — Ecom Brain

> Usine à stores Shopify : une niche entre, un store optimisé (Brand · CRO · SEO · Perf) sort, full-auto via Shopify MCP.
> Système cloné du vault Vinted (méthode prouvée). Le routage complet vit dans [[CLAUDE.md]].

## Tu veux…

| Situation | Fais ça |
|---|---|
| **Lancer une nouvelle niche** | [[📖 PLAYBOOK]] étape 0 (anti-doublon) → 1 (intake) |
| **Reprendre le travail** | « où en sommes-nous » → [[🗂️ DASHBOARD]] § Prochaine action |
| **Savoir ce qu'on sait** (niche, concurrent, pattern) | mode INTELLIGENCE → `query` → [[wiki/index]] |
| **Capturer une connaissance** (article, data, teardown) | déposer dans `raw/` → `ingest` |
| **Exploiter une vidéo** (YouTube, TikTok, formation, MP4) | `/ingest-video <URL\|fichier>` → [[_Systeme/Recette transcription vidéo]] |
| **Comprendre le système** | [[CLAUDE.md]] (routing, BRIEF NICHE, gates) |

## La colonne vertébrale (à ne jamais oublier)

1. **[[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)|BRIEF NICHE]]** = artefact racine. [[02_CERVEAU_CREATION_ET_CONVERSION/persona]] le produit, tous les autres cerveaux le consomment.
2. **[[00_CERVEAU_MERE/05_SHIP GATE|SHIP GATE]]** = HALAL (veto) → Brand → CRO → SEO → Perf. 5/5 GO + validation Raji = live.
3. **Le wiki compose** : chaque store lancé nourrit [[wiki/index]] → le store N+1 part plus intelligent.

## Le chef + les 5 cerveaux

> [!info] Hiérarchie
> Un chef route et arbitre ; cinq exécutants produisent. Schéma complet : [[CLAUDE.md]] § Hiérarchie de contrôle.

| Cerveau | Rôle | Fichier |
|---|---|---|
| 🧭 Orchestrateur | CHEF — route, arbitre, tient le fil (ne produit rien) | [[00_CERVEAU_MERE/00_Orchestrateur]] |
| 🧠 Persona | RACINE d'artefact — construit le BRIEF NICHE | [[02_CERVEAU_CREATION_ET_CONVERSION/persona]] |
| 💰 Offres | prix psycho, stack, garanties, urgence réelle | [[02_CERVEAU_CREATION_ET_CONVERSION/offres]] |
| 🎨 Design | BRIEF → blueprint store (sections, tokens, CRO) | [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design]] |
| ✍️ Copy | BRIEF → tous les textes | [[02_CERVEAU_CREATION_ET_CONVERSION/copy]] |
| 📣 Marketing | BRIEF → canaux, lancement, ads | [[05_CERVEAU_META_ADS/marketing]] |

## Matière première à ingérer (backlog wiki)

- `~/Documents/E-Commerce/` — ancien workspace : dossiers NICHE, PERSONNAS, PRODUIT, MARKETING, SEO, fournisseur. **À ingérer progressivement dans le wiki** (copier dans `raw/` d'abord — jamais travailler direct dessus).
- `~/Documents/ETSY/` et le vault Vinted — patterns transposables (sourcing, images, méthode).

## Setup nouveau PC

1. Ouvrir ce dossier comme vault Obsidian.
2. Claude Code : les MCP nécessaires = **Shopify** (build), **Figma** (design), **nanobanana** (images). Skills : `marketing-skills`, `claude-seo`, `ui-ux-pro-max` (cf [[_Systeme/Skills — carte d'intégration]]).
   Transcription vidéo : `brew install yt-dlp ffmpeg` + `uv tool install mlx-whisper`.
3. Git : repo racine = ce dossier. Checkpoint après chaque étape pipeline + chaque ingest.
