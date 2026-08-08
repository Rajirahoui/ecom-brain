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

## Le Cerveau Mère + les 5 cerveaux

> [!info] Hiérarchie
> Le Cerveau Mère porte ce qui est vrai sur **toutes** les niches (identité, catalogue, stratégie, gates) et abrite le chef qui route. Les 5 cerveaux spécialisés produisent. Schéma complet : [[CLAUDE.md]] § Hiérarchie de contrôle.

| Cerveau | Ce qu'il fait | Étapes | Entrer par |
|---|---|---|---|
| 🧭 **00 MÈRE** | contexte global · HALAL (veto) · SHIP GATE · le chef qui route | 8 + transverse | [[00_CERVEAU_MERE/00_Orchestrateur]] |
| 🔍 **01 INTENTION** | capte la demande **qui existe déjà** — SEO, GEO, Google Ads, veille | 7 | [[01_CERVEAU_INTENTION_ET_VEILLE/00_Cerveau INTENTION]] |
| 🧠 **02 CRÉATION** | persona (**RACINE** — produit le BRIEF) · offre · copy · angles | 2 · 3 · 5 | [[02_CERVEAU_CREATION_ET_CONVERSION/00_Cerveau CREATION]] |
| 🎨 **03 TECHNIQUE** | blueprint · build Shopify MCP · tokens · vitesse & mobile | 4 · 6 | [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/00_Cerveau TECHNIQUE]] |
| 🎯 **04 NICHE** | **filtre amont** — valide un produit avec une grille par canal · sourcing · marges | 0 · 1 | [[04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE]] |
| 📣 **05 META ADS** | crée la demande **par interruption** — campagnes, scaling, créas, briefs | 9 | [[05_CERVEAU_META_ADS/00_Cerveau META]] |

> [!tip] Pourquoi 01 et 05 sont séparés
> `01` s'adresse à quelqu'un qui **cherche** (intention formulée) ; `05` à quelqu'un qui **ne cherchait rien** (interruption). Deux états d'esprit, deux méthodes — et deux grilles de validation produit différentes dans `04`. Un produit qui passe l'une peut échouer l'autre.

## Matière première à ingérer (backlog wiki)

- `~/Documents/E-Commerce/` — ancien workspace : dossiers NICHE, PERSONNAS, PRODUIT, MARKETING, SEO, fournisseur. **À ingérer progressivement dans le wiki** (copier dans `raw/` d'abord — jamais travailler direct dessus).
- `~/Documents/ETSY/` et le vault Vinted — patterns transposables (sourcing, images, méthode).

## Setup nouveau PC

1. Ouvrir ce dossier comme vault Obsidian.
2. Claude Code : les MCP nécessaires = **Shopify** (build), **Figma** (design), **nanobanana** (images). Skills : `marketing-skills`, `claude-seo`, `ui-ux-pro-max` (cf [[_Systeme/Skills — carte d'intégration]]).
   Transcription vidéo : `brew install yt-dlp ffmpeg` + `uv tool install mlx-whisper`.
3. Git : repo racine = ce dossier. Checkpoint après chaque étape pipeline + chaque ingest.
