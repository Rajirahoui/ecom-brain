# Fusion Obsidian Meta → cerveau 05 + synchro multi-PC — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans (Raji a dit « vas-y » : exécution native, sans nouvelle question). Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** le vault `~/Desktop/Obsidian Meta` devient le cerveau `05_CERVEAU_META_ADS` d'Ecom Brain, et Ecom Brain se synchronise seul entre le Mac et le PC Windows via GitHub.

**Architecture:** copie du vault entier dans `05_CERVEAU_META_ADS/` (organisation intacte, fichiers racine renommés pour ne pas entrer en collision avec ceux d'Ecom Brain) ; les 7 fichiers de méthode de l'ancien 05 partent en archive dans le 05 ; la synchro reprend le `sync-git.sh` d'Obsidian Meta, durci pour deux PC qui tournent en même temps.

**Tech Stack:** git, sh POSIX (Git Bash sur Windows), hooks Claude Code, pytest.

**Spec:** design validé en chat le 2026-11-10 (Raji : « vas-y », robot Early Market du PC Windows arrêté). Résumé :
1. Ecom Brain synchronisé entre les deux PC par GitHub (`Rajirahoui/ecom-brain`, privé), pull au démarrage de session, push en fin de réponse.
2. Tout Obsidian Meta dans le 05 ; ses règles (GATE BUDGET, Qamar v2 > v1, navigateur `playwright-meta`, politiques Meta, gate halal supprimé) passent dans le hub du 05.
3. Rien n'est supprimé : ancien 05 archivé dans le 05 (sauf rétention + recette Klaviyo, encore utilisées par le-sac-chat et luminaires, qui restent en place) ; le dossier Obsidian Meta reste sur le Bureau.
4. Page de mise en route du PC Windows (clone, mémoire Claude, chemin du robot Early Market).
5. Journaux et logs : fusion automatique des deux versions au lieu d'un conflit.

## Global Constraints

- Jamais de suppression : déplacer en archive, garder le Bureau intact.
- Aucun fichier > 50 Mo poussé (GitHub refuse au-delà de 100 Mo).
- Le script de synchro ne bloque jamais une session : sort en 0, ne laisse jamais le dépôt au milieu d'un rebase.
- Chemins du robot Early Market relatifs à la racine d'Ecom Brain (indépendants de l'endroit du clone).
- Discipline de liens de CLAUDE.md : seul le hub du 05 sort du lobe.

## Review Focus

- Les deux PC poussent à la même minute → le second rebase et repousse, sans perte.
- Même ligne d'un fichier normal modifiée des deux côtés → rebase annulé, commit local gardé, message clair ; le dépôt n'est pas laissé en rebase.
- Un gros fichier (vidéo, zip) arrive dans le vault → il reste local, pas de push refusé en boucle.
- Deux sessions Claude sur le même Mac finissent en même temps → la seconde voit le verrou git et passe son tour.
- Lien `[[wiki/index]]` des hubs d'Ecom Brain → doit toujours ouvrir le wiki racine, pas celui du 05.

---

### Task 1: `_Scripts/sync-git.sh` (testé)

**Files:**
- Create: `_Scripts/sync-git.sh`, `_Scripts/test_sync_git.py`, `.gitattributes`

**Interfaces:**
- Produces: `sh _Scripts/sync-git.sh pull|push` ; sortie 0 dans tous les cas sauf usage invalide (1).

- [ ] **Step 1: tests** — `test_sync_git.py` monte un dépôt nu + deux clones (`pc_a`, `pc_b`) dans `tmp_path`, et vérifie :
  - `test_push_puis_pull` : fichier créé sur A, `push` sur A, `pull` sur B → fichier présent sur B.
  - `test_push_concurrent_rebase` : commits différents sur A et B, push A puis push B → le dépôt nu contient les deux.
  - `test_journal_union` : ligne ajoutée en fin de `📜 Journal sessions.md` sur A et sur B, push des deux → les deux lignes présentes, pas de marqueur `<<<<<<<`.
  - `test_conflit_rebase_annule` : même ligne de `note.md` modifiée sur A et B, push A, push B → B n'est pas en rebase (`.git/rebase-merge` absent), son commit local existe, code de sortie 0.
  - `test_gros_fichier_exclu` : fichier de 51 Mo sur A, `push` → absent du dépôt nu, listé dans `.git/info/exclude` de A.
  - `test_verrou_index` : `.git/index.lock` présent → `push` sort en 0 sans commit.
- [ ] **Step 2:** `python3 -m pytest _Scripts/test_sync_git.py -q` → FAIL (script absent).
- [ ] **Step 3:** écrire `sync-git.sh` à partir de celui d'Obsidian Meta, plus : verrou `index.lock` → sortie 0 ; après `git add -A`, désindexer tout fichier > 50 Mo (taille par `wc -c`, portable Git Bash) et l'ajouter à `.git/info/exclude` ; tout rebase qui échoue → `git rebase --abort` + message ; message de commit `Session <date> — <hostname>`.
- [ ] **Step 4:** `.gitattributes` : `*Journal*.md merge=union` et `**/log.md merge=union`.
- [ ] **Step 5:** tests → PASS.

### Task 2: copier Obsidian Meta dans le 05

- [ ] **Step 1:** `git fetch` + vérif que le clone Mac d'Obsidian Meta est à jour avec GitHub (dernier travail du PC Windows).
- [ ] **Step 2:** archiver dans `05_CERVEAU_META_ADS/_Archives/Ancien cerveau 05 (2026-11-10)/` : `marketing.md`, `Plan lancement (template).md`, `Strategies_Achat_Media/`, `Creatives_et_Briefs/` (via `git mv`). Restent en place : `Retention_Email_et_SMS.md`, `Recette montage flows email Klaviyo.md`.
- [ ] **Step 3:** `rsync` du vault vers le 05, sans `.git`, `.obsidian`, `.claude`, `.codex`, `.DS_Store`, `Sans titre.*`.
- [ ] **Step 4:** renommer : `📖 PLAYBOOK.md` → `📖 PLAYBOOK Meta.md`, `🗂️ DASHBOARD.md` → `🗂️ DASHBOARD Meta.md`, `📜 Journal sessions.md` → `📜 Journal Meta.md`, `🚀 START HERE.md` → `🚀 START HERE Meta.md`, `CLAUDE.md` → `Règles du cerveau Meta.md`, `AGENTS.md` → `_Archives/AGENTS (Obsidian Meta).md`. Réécrire les liens `[[📖 PLAYBOOK]]`, `[[🗂️ DASHBOARD]]`, `[[📜 Journal sessions]]`, `[[🚀 START HERE]]`, `[[CLAUDE]]` des fichiers copiés.
- [ ] **Step 5:** `cron-recherche-early.txt` : chemins `C:\…\Obsidian-Meta-1\` → `05_CERVEAU_META_ADS\` (relatifs). Vérif : `grep -c "Obsidian-Meta-1" cron-recherche-early.txt` → 0.

### Task 3: hub du 05 et pointeurs

- [ ] **Step 1:** réécrire `05_CERVEAU_META_ADS/00_Cerveau META.md` : mêmes frontmatter/aliases et passage de relais (Orchestrateur, INTENTION, `wiki/index`) ; carte des nouveaux fichiers ; règles reprises de l'ex-CLAUDE.md ; lignes rétention + Klaviyo ; archive.
- [ ] **Step 2:** pointeurs hors 05 vers les fichiers archivés → nouveau chemin d'archive (`grep -rn` des 7 noms).
- [ ] **Step 3:** `python3 _Scripts/check_frontiere.py` et `python3 _Scripts/graph_audit.py` : aucune violation nouvelle venant du hub ; noter le reste.

### Task 4: synchro branchée + page Windows + premier push

- [ ] **Step 1:** hooks `SessionStart` (pull), `Stop` (push, async), `SessionEnd` (push) dans `.claude/settings.json`.
- [ ] **Step 2:** `_Systeme/Synchro multi-PC (GitHub).md` : fonctionnement + mise en route du PC Windows (compte GitHub `Rajirahoui`, clone, mémoire Claude d'Obsidian Meta, `playwright-meta`, relance du robot Early Market).
- [ ] **Step 3:** une ligne dans `CLAUDE.md` (ATELIER) vers cette page ; entrée au `📜 Journal sessions.md`.
- [ ] **Step 4:** commit de tout le vault + `git push` ; vérif : `git status -sb` → pas d'`ahead`.
- [ ] **Step 5:** mémoire : cerveau Meta = ex-Obsidian Meta ; synchro multi-PC.
