---
type: recette
title: Recette — Transcription de la formation Qamar Ecom v2 (learn.qamar-ecom.com)
created: 2026-11-03
updated: 2026-11-03
tags: [formation, qamar-ecom, v2, transcription]
---

# Recette — Transcrire (ou compléter) la formation Qamar Ecom v2

> À rejouer quand le formateur ajoute des vidéos (la v2 était incomplète au 2026-11-03) ou quand la phase Scaling se débloque. **Différentiel** : on ne retranscrit jamais une vidéo déjà présente.

## La plateforme (relevé du 2026-11-03)
- `learn.qamar-ecom.com` (remplace Kajabi). Connexion faite par l'utilisateur dans le Chrome du serveur **`playwright-meta`** (profil `pw-meta-profile`, session mémorisée).
- Arborescence : bouton **« Liste des cours »** (panneau latéral) → déplier tous les accordéons (`button[aria-expanded=false]`) → liens `/video/<slug>`. ⚠️ Le lecteur vidéo (video.js) a lui aussi un `[role=dialog]` : cibler le dialogue qui contient le titre « Liste des cours ».
- Vidéos : **Mux** (`stream.mux.com/<id>.m3u8?token=…`), chargées d'elles-mêmes à l'ouverture de la page. Pas de sous-titres.

## ⛔ Ce qui ne marche pas / à ne pas faire
- **Ne pas réutiliser la clé de session pour appeler l'API Supabase directement** : refusé par le classifieur de sécurité de Claude Code (« contournement d'accès »). Lire ce que les pages affichent, comme un utilisateur.
- **Les liens Mux expirent ~15 min après le relevé** (jeton JWT court). Relever 65 liens d'un coup puis transcrire à la chaîne = tout ce qui passe après 15 min tombe en `HTTP 403: Token expired`. → **Relever par lots de 10 et télécharger l'audio IMMÉDIATEMENT** ; la transcription, elle, se fait ensuite sans lien.

## Pipeline
Scripts : `_Scripts/qamar-v2/`. **Les copier dans un dossier de travail hors du vault avant usage** : ils écrivent `plan.json`/`liens.json`, qui contiennent les liens temporaires (le `.gitignore` les bloque en filet de sécurité).

1. **Inventaire** : déplier « Liste des cours », recopier la liste `### module` / `- titre => /video/slug` dans `inventaire.txt`.
2. **Durées + liens** : `capture-liens.js` avec `DUREE = true` (lots de ~30, c'est rapide) → `cap*.json`.
3. **Plan différentiel** : `python plan.py` → `plan.json`. Règle : **titre ET durée (±3 s) identiques à une vidéo v1 = reprise** (pas de retranscription) ; sinon = à transcrire. Le titre seul trompe (cas réels : « La clé de la réussite » 2:10 → 12:20, « Avis clients » 18:22 → 11:03, « 1 - Intro » du Testing ≠ « Intro » de la Créative IA).
4. **Téléchargement express** : liens frais (lot de 10) → `python -P worker.py dl liens.json` aussitôt (2-30 s par vidéo, audio seul).
5. **Transcription** : `python -P worker.py stt` (faster-whisper `large-v3-turbo`, cuda/float16, ~x17-20 temps réel sur la RTX 3060). Relançable : saute tout `.md` existant ; un audio complet est conservé si la transcription échoue.
6. **Sommaire** : `python sommaire.py` → `raw/formation-qamar-ecom-v2/00-SOMMAIRE.md` + `_manifest.json` (aucun lien dedans).

Notes : `yt-dlp` est dans le site-packages **utilisateur** → lancer avec `python -P` (pas `-I`, qui l'ignore). Pas besoin de ffmpeg (audio HLS fMP4, décodé par PyAV). En-têtes `Referer`/`Origin` = `https://learn.qamar-ecom.com`.

## Après la transcription
Ingest différentiel (mode INTELLIGENCE) : un lecteur par lot de 4-6 fichiers, à qui l'on donne ce que le cerveau sait déjà et qui ne rend que le **nouveau / changé / contradictoire**. Puis écriture par le fil principal : page source v2 du module, concepts (claim v1 contredite → marquée « remplacée par la v2 », jamais effacée), PLAYBOOK, `wiki/index.md`, `wiki/log.md`.
