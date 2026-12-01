---
type: tache
created: 2026-12-01
pour: PC Windows (RTX 3060)
statut: à faire
tags: [formation, qamar-ecom, v2, transcription]
---

# Tâche : transcrire les 9 vidéos Qamar ajoutées depuis le 2026-11-03

Écrite sur le Mac le 2026-12-01 pour le PC Windows. Hub : `05_CERVEAU_META_ADS/00_Cerveau META.md`.
La méthode est dans `05_CERVEAU_META_ADS/_Ressources/Recette - Transcription formation Qamar v2.md` : lis-la d'abord.
Cette tâche donne les écarts à cette recette. Quand les deux disent des choses différentes, c'est cette tâche qui compte.

## Ce qui est déjà fait (relevé du Mac, 2026-12-01)

Le Mac a ouvert les 74 vidéos visibles sur learn.qamar-ecom.com et les a comparées à `raw/formation-qamar-ecom-v2/_manifest.json`.
Les 65 vidéos du manifest sont toutes en ligne, avec la même durée : il n'y a rien à refaire sur elles.
**Ne refais ni l'inventaire, ni `diff.py`, ni `plan.py`.** Ces scripts renumérotent tout depuis la position dans la liste :
les fichiers 001 à 065 changeraient de numéro et seraient retranscrits en double.

## Les 9 vidéos à transcrire

Numéros 066 à 074, à la suite des 65 existantes. Les numéros 001 à 065 ne bougent pas.

| n | Module | Titre | Slug | Durée (s) |
|---|---|---|---|---|
| 66 | 1 - Recherche de produit | 8.1 - Connecter Claude à Trendtrack | `8-1-connecter-claude-a-trendtrack` | 134 |
| 67 | 1 - Recherche de produit | 8.2 - Méthode avec Claude | `8-2-methode-avec-claude` | 250 |
| 68 | Module persona avancé (phase 2) | Introduction marketing et acquisiton. | `introduction-marketing-et-acquisiton` | 1025 |
| 69 | Module persona avancé (phase 2) | 2 - Analyser le funnel d'ads en 3 secondes. | `2-analyser-le-funnel-d-ads-en-3-secondes` | 1317 |
| 70 | Module persona avancé (phase 2) | 3 - Maîtriser le Copywriting DTC | `3-maitriser-le-copywriting-dtc` | 1206 |
| 71 | Live Malcom | Automatisation e-commerce avec des agents IA | `automatisation-e-commerce-avec-des-agents-ia` | 3710 |
| 72 | Live Amine (étudiant en science) | Comprendre et réussir sa hijra (Rediffusion du 22/11/2026) | `comprendre-et-reussir-sa-hijra-rediffusion-du-22-11-2026` | 3624 |
| 73 | Live Amine (étudiant en science) | L'intention | `l-intention` | 3542 |
| 74 | Live Amine (étudiant en science) | Les clés de la réussite en islam. | `les-cles-de-la-reussite-en-islam` | 3296 |

Le « Module persona avancé » est dans la phase 2, mais il est ouvert sur le compte. Le reste de la phase 2 (Scaling) est verrouillé.

## Étapes

Travaille dans `05_CERVEAU_META_ADS/_Scripts/qamar-v2/`. Le `.gitignore` y bloque `*.json`, `*.txt`, `*.log` et `dl/` :
les liens Mux temporaires et les audios ne partent jamais sur GitHub.

1. **`plan.json`** : écris-le à la main avec ces 9 entrées seulement, chacune de la forme
   `{"n": 66, "module": "…", "title": "…", "slug": "…", "duration": 134, "action": "A TRANSCRIRE", "reuse": null, "resume": ""}`.
2. **Connexion** : avec le serveur MCP `playwright-meta`, ouvre `https://learn.qamar-ecom.com/home`.
   Si la page demande de se connecter, arrête-toi et demande à Raji de se connecter dans ce Chrome.
3. **Liens** : `capture-liens.js` avec les 9 slugs dans `slugs` et `DUREE = false`, puis enregistre `window.__fresh`
   dans `liens.json` de ce dossier (étapes de la recette).
4. **Téléchargement, tout de suite** (les liens meurent au bout d'environ 15 minutes) : `python -P worker.py dl liens.json`.
   Un lien mort donne `HTTP 403: Token expired` : recapture le lien de cette vidéo seule et relance.
5. **Transcription** : `python -P worker.py stt liens.json`. Le fichier de liens sert seulement à désigner les vidéos ;
   l'audio est déjà sur le disque, donc des liens expirés ne gênent pas.
6. **Date** : `worker.py` écrit `created: 2026-11-03` dans l'en-tête. Dans les 9 nouveaux fichiers seulement,
   remplace-la par la date du jour.
7. **Manifest et sommaire** : **ne lance pas `sommaire.py`**. Il réécrit le sommaire depuis `plan.json`
   et effacerait les 65 entrées existantes. À la place :
   - ajoute les 9 entrées à la fin de `raw/formation-qamar-ecom-v2/_manifest.json`, au format des autres
     (`statut: "NOUVEAU v2"`, `transcription: "0nn-<slug>.md"`, `v1_slug: null`) ;
   - dans `raw/formation-qamar-ecom-v2/00-SOMMAIRE.md`, ajoute une section « Ajouts du 2026-12-01 » avec les 9 lignes,
     au format des autres, et passe `updated:` à la date du jour.
     Note aussi en une ligne que « 2 - Prompt » et « Coaching Analyse et Persona 22/05/26 » ont toujours un lecteur en panne.
8. **Vérification** : 9 fichiers `066-…` à `074-…`, chacun avec une transcription horodatée non vide.
   `git status` ne doit montrer aucun `.json` de liens, aucun audio et aucun log.

## Après la transcription : un rapport, pas d'écriture dans la méthode

Lis les 6 vidéos e-commerce (066 à 071). Les 3 lives d'Amine (072 à 074) parlent de religion :
transcris-les, mais ne les mets pas dans le rapport.

Compare-les à `05_CERVEAU_META_ADS/📖 PLAYBOOK Meta.md`, à `05_CERVEAU_META_ADS/Règles du cerveau Meta.md`
(surtout § Leçons d'erreurs, règles 7 et 8) et au skill `.claude/skills/carte-avatar/SKILL.md`.
Écris le rapport dans `05_CERVEAU_META_ADS/_Scripts/qamar-v2/RAPPORT 2026-12-01 - Nouvelles vidéos.md`, en trois parties :

- **Nouveau** : ce que la méthode du vault ne dit pas encore.
- **Changé** : ce qui précise ou modifie une règle du PLAYBOOK Meta.
- **Contradictoire** : ce qui contredit le PLAYBOOK Meta, les Règles du cerveau Meta ou la réponse du coach du 2026-12-01
  (en Early Market, chaque ad set copie le funnel du concurrent, sans hooks de notre cru).

Chaque point cite sa vidéo et son [mm:ss], et dit à quelle méthode il s'applique (Early Market, Proof Market,
Angle Switch, toutes). Ce que tu déduis sans passage précis s'écrit « mon avis ».

Ne modifie **ni** le PLAYBOOK Meta, **ni** les Règles, **ni** le wiki Meta, **ni** le skill `carte-avatar` :
Raji lit le rapport et décide.

## Pour finir

- Ajoute une entrée datée au `05_CERVEAU_META_ADS/📜 Journal Meta.md` (PC Windows) : vidéos transcrites, durée totale, chemin du rapport.
- Passe `statut:` de cette tâche à `faite`.
- La synchro GitHub pousse tout en fin de réponse. Si une vidéo a échoué, dis laquelle et pourquoi.
