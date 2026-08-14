---
type: dashboard
title: DASHBOARD — Usine à stores
updated: 2026-08-14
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
> **→ INGEST WIKI, module par module, avec le gate.** C'est là que la valeur se crée : le mot à mot est du brut, pas de la connaissance. **Module 05 fait** (17 pages source + 25 concepts + 9 entités). Reste : **09 SEO ON-SITE** (12 leçons, ~45 000 mots) → **13 Google Ads** (16 leçons). Jamais en masse — le filtre qualité *est* le produit.
>
> Pour chaque module : lire les images clés du dossier `raw/skool-la-meute/frames/<slug>/` (gestes, valeurs saisies, écrans), fusionner avec le mot à mot, puis passer le gate wiki. Chaque transcript d'action porte déjà un callout vers son dossier d'images. **Cibler les fenêtres où la parole est déictique** — sur le module 05, 16 images bien choisies ont donné plus que les 89 autres.
>
> **⚠️ 200 leçons uniques, pas 202.** Deux doublons mot pour mot subsistent, invisibles à la clé titre+durée parce que la même vidéo est publiée dans deux cours sous un titre réécrit : « 17. Méga Menu (obligatoire) » (cours 5) = « 5. Création du méga-menu » (cours 9), et « 5. Recherche de Niche » (cours 13) = « Pré-requis avant de te lancer » (cours 6). Le méga menu est **déjà ingéré** via le module 05 — ne pas le refaire. Détection qui marche : `(durée, nombre de mots)` sur les transcripts, pas encore codée dans `_Scripts/skool_pipeline.py`.
>
> **Transcription TERMINÉE le 2026-08-14 21:16** — **202/202 leçons, 45 h, 633 033 mots** dans `raw/transcripts/`. Couche visuelle : **133 leçons, ~4 200 images** dans `raw/skool-la-meute/frames/` (671 Mo, gitignoré), **non encore décrites**. Pipeline : `_Scripts/skool_pipeline.py` — `list` pour l'état, `run --group action|cours|lives`, `run --tout` pour les écartées, `redup`, `frames-dedupe`.
>
> **`frames-dedupe` reste à lancer** : `python3 _Scripts/skool_pipeline.py frames-dedupe --seuil 8` écarterait **894 images sur 4 212 (21,2 %)** sans perte de contenu. Il **supprime** des fichiers → le classifieur de permissions le bloque. À autoriser par Raji, comme `yt-dlp` l'a été. Non bloquant : on peut ingérer sans.
>
> **Périmètre (décision Raji, 2026-08-14)** : Introduction, État d'Esprit & Organisation et les 31 rediffusions de lives sont écartés — 45 leçons, 44 h, ni méthode ni geste. Ils restent dans l'inventaire et se retraitent avec `run --tout`.
>
> Source énumérée : `raw/skool-la-meute/_inventaire.json` — 34 cours, **380 leçons**, dont **247 retenues (88,9 h)** et **133 doublons écartés**.
>
> **Reste dû par Raji** : connexion `https://qamar-ecom.mykajabi.com/login` (Qamar Ecom) sur la fenêtre Playwright. Si Kajabi sert du DRM, on ne contourne pas. Plus les 4 chiffres de `00_CERVEAU_MERE/03_Strategie_Generale` — trésorerie engageable, plafond de test par niche, heures/semaine, marge brute minimale.
>
> **Attention tokens** : les tokens Mux (`_tokens.json`, non versionné) ont été rafraîchis le **14/08 19:31**, donc périmés vers le **15/08 19:31**. Ils ne servent plus qu'à retraiter les écartées ou à ré-extraire des images — les rejouer depuis le navigateur connecté avant tout nouveau run.
>
> **Leçon d'énumération (2026-08-13)** : dédupliquer sur l'ID de vidéo n'écarte **rien** ici — La Meute héberge deux formations dont les modules communs ont été ré-uploadés. La clé qui marche est **titre + durée**. L'ID prouve l'identité, jamais la différence.

## 🏭 Niches en usine

![[Niches.base#🏭 En usine]]

## 🟢 Stores live

![[Niches.base#🟢 Live]]

## ⚫ Niches abandonnées (on n'y retourne pas sans nouvelle donnée)

![[Niches.base#⚫ Abandonnées]]

## 📜 Log usine (dernières opérations — historique complet : [[📜 Journal sessions]])

- **2026-08-14** — Transcription La Meute **terminée** : 202/202 leçons, 45 h, 633 033 mots dans `raw/transcripts/`, plus ~4 200 images clés sur 133 leçons d'action. Le corpus est complet ; rien n'est encore ingéré au wiki.
- **2026-08-13** — Skool/La Meute énuméré : 34 cours, 380 leçons (116,9 h) → 258 retenues (91 h), 122 doublons écartés. Inventaire dans `raw/skool-la-meute/_inventaire.json`. Téléchargement bloqué sur une règle de permission à poser par Raji.
- **2026-07-09** — Hiérarchie orchestrateur + optimisation Obsidian : ajout [[00_CERVEAU_MERE/00_Orchestrateur]] (chef), DASHBOARD passé en Base live ([[Niches/Niches.base|Niches.base]]), carte skills complétée (skills partagés).
- **2026-07-07** — Création du système Ecom Brain (charpente + 5 cerveaux + ressources + wiki).
