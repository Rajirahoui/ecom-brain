---
type: dashboard
title: DASHBOARD — Usine à stores
updated: 2026-07-09
tags: [ecom, dashboard]
---

# 🗂️ DASHBOARD — Usine à stores

> [!abstract] Comment ça marche
> Les tables ci-dessous sont **live** : elles lisent le frontmatter de chaque `Niches/<niche>/_index.md` via [[Niches/Niches.base|Niches.base]]. « Où en sommes-nous » se répond ICI.
> **On ne saisit pas l'état à la main** — on modifie le frontmatter de la niche (`statut`, `etape_suivante`, `updated`), la table se rafraîchit seule. Nouvelle niche → copier `04_CERVEAU_NICHE_ET_SOURCING/Niche — index (template)`.

> [!info] Statuts
> `brief → offre → design → copy → build → seo → gate → live → feedback` · ou `abandonnée` (+ `raison_abandon`). Détail des étapes : [[📖 PLAYBOOK]]. Qui pilote quoi : [[00_CERVEAU_MERE/00_Orchestrateur]].

## ⏭️ Prochaine action

> [!todo] Une seule ligne, toujours à jour — la première chose à faire en ouvrant une session
> **Aucune niche en cours.** Le vault se remplit avant d'ouvrir la première niche.
>
> **Prochaine action — ingest de deux formations, bloqué sur une connexion à faire par Raji.**
> Playwright MCP tourne sur un **profil navigateur vierge, séparé de Chrome**. Il faut s'y connecter **une fois** (la session persiste ensuite) sur :
> 1. `https://qamar-ecom.mykajabi.com/login` — Qamar Ecom
> 2. `https://www.skool.com/la-meute/classroom` — La Meute (Adam) · Google Ads & SEO conformes aux règles de l'Islam · alimente `01 INTENTION`, le lobe le plus maigre
>
> Ensuite, en autonomie : énumérer les curriculums (module → leçon → URL vidéo réelle) · **dédupliquer sur l'ID de vidéo, pas le titre** — Skool contient des doublons signalés par Raji · télécharger et transcrire en masse vers `raw/transcripts/` via `_Scripts/transcribe.sh` · rendre l'inventaire (leçons, durée, doublons écartés, échecs). **L'ingest wiki vient après, module par module, avec le gate** — jamais en masse : le filtre qualité est ce qui fait la valeur.
>
> Vérifié le 2026-08-13 : `yt-dlp` · `ffmpeg` · `mlx_whisper` présents. `yt-dlp` lit les cookies Chrome et franchit le 403, mais **n'a pas d'extracteur Skool** (app JS) — d'où Playwright pour l'énumération, yt-dlp pour le téléchargement. Si Kajabi sert du DRM, on ne contourne pas.
>
> **En attente de Raji, indépendamment** : les 4 chiffres de `00_CERVEAU_MERE/03_Strategie_Generale` — trésorerie engageable, plafond de test par niche, heures/semaine, marge brute minimale.

## 🏭 Niches en usine

![[Niches.base#🏭 En usine]]

## 🟢 Stores live

![[Niches.base#🟢 Live]]

## ⚫ Niches abandonnées (on n'y retourne pas sans nouvelle donnée)

![[Niches.base#⚫ Abandonnées]]

## 📜 Log usine (dernières opérations — historique complet : [[📜 Journal sessions]])

- **2026-07-09** — Hiérarchie orchestrateur + optimisation Obsidian : ajout [[00_CERVEAU_MERE/00_Orchestrateur]] (chef), DASHBOARD passé en Base live ([[Niches/Niches.base|Niches.base]]), carte skills complétée (skills partagés).
- **2026-07-07** — Création du système Ecom Brain (charpente + 5 cerveaux + ressources + wiki).
