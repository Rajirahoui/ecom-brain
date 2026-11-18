---
type: spec
title: Cortex à deux opérateurs, site en ligne, agents sur vos PC, GitHub au milieu
created: 2026-11-16
statut: brouillon (relecture avant approbation)
remplace: sections 5.1, 5.5, 5.7 et 10 de 2026-11-15-cockpit-interface-design.md, et la partie A du plan 3
---

# Cortex à deux opérateurs : site en ligne, agents sur vos PC, GitHub au milieu

## 1. Intention

Cortex sert à **deux opérateurs**, Raji et redle. Chacun a ses stores, et tous deux partagent la même méthode (cerveaux, wiki, scripts, skills).

- **Les agents tournent sur le PC de chacun**, dans Claude Code (ou Codex chez redle), avec les skills du vault, son propre compte, son Chrome et ses jetons. C'est déjà comme ça que redle travaille aujourd'hui.
- **Le site Cortex**, en ligne et gratuit, sert de partout, téléphone compris, à **voir, cocher et ajouter**. On y voit ses niches, ses tâches et ses campagnes, on coche une tâche, on ajoute un dossier de contexte. Aucun agent ne se lance depuis le site.
- **GitHub (`Rajirahoui/ecom-brain`)** relie tout. Chaque opérateur a sa branche, et une branche `socle` porte la méthode commune. La synchro est automatique.
- **Au premier message** dans le vault, l'IA configure le poste de la personne (skill `/cortex-setup`).

Succès :
- Raji ouvre Cortex au téléphone, voit les tâches dues de ses stores et en coche une. Le soir, sur son Mac, son agent la voit cochée.
- Une amélioration de méthode faite par redle (une skill, une page du wiki) arrive dans le vault de Raji sans manipulation.
- Rien ne se perd, et aucun jeton ne quitte le PC de son propriétaire.

## 2. Objectifs, non-objectifs, anti-objectifs

**Objectifs**
- **Site Cortex en ligne gratuit**, connexion par GitHub réservée aux deux opérateurs. Pages du plan 1 :
  - Accueil, Niches, fiche niche, Recherche ;
  - plus une page Contexte et l'état de la synchro dans Réglages.
- **Écritures depuis le site** : cocher et ajouter une tâche, déposer des fichiers de contexte. Tout part sur la branche de l'opérateur connecté.
- **Sur chaque PC** :
  - synchro automatique (sessions d'agent, modifications faites à la main dans Obsidian, sessions Codex) ;
  - cerveau local (recherche hybride dans le vault) ;
  - garde-fou « écriture Shopify = confirmation » ;
  - configuration au premier message.
- **Socle commun** recopié automatiquement chez l'autre, avec une carte de conflit quand les deux ont modifié le même fichier.

**Non-objectifs**
- Lancer ou suivre un agent depuis le site : Claude Code s'en charge, et sa télécommande permet de le faire au téléphone quand le PC est allumé.
- Un serveur à nous.
- Plus de deux opérateurs, ou un écran d'invitation.
- Les médias lourds dans git.
- Fusionner vos niches.

**Anti-objectifs (échec même si ça marche)**
- Une modification perdue, ou un « force push ».
- Un opérateur qui modifie sans le vouloir une niche ou un fichier propre à l'autre.
- Un secret dans git. Il y en a un aujourd'hui : un jeton d'extension Playwright en clair dans `.codex/config.toml` sur la ligne de redle.
- Une écriture sur Shopify sans confirmation.
- Un chiffre inventé sur le site : tout bloc sans donnée affiche « Non branché ».

## 3. Ce qu'on a constaté (2026-11-16)

- **Deux lignes divergentes depuis le 2026-08-30.**
  - Ta ligne locale `fiche-produit-socle` a 598 commits non poussés. Ils bloquent sur un commit du 2026-10-27 qui ajoute 2,1 Go d'images Calinuage, au-delà de la limite de 2 Go par push.
  - `main` est la ligne de redle, poussée à peu près toutes les heures par ses hooks.
- **Très peu de conflits.** Seuls 12 fichiers communs ont été modifiés des deux côtés, listés en section 5.5.
- **Deux opérateurs distincts.** Raji est en entreprise individuelle (EI), redle exploite en personne physique sous des noms commerciaux. La version de redle a retiré les mentions du « gate religieux ».
- **redle synchronise déjà.** Son `_Scripts/sync-git.sh` est testé (7 tests). Les hooks de Claude Code l'appellent au début de session, en fin de réponse et à la fermeture. Il annule un rebase en conflit et garde le travail local. Il exclut les fichiers de plus de 50 Mo. Un `.gitattributes` fusionne les journaux par union.
- **Côté Codex chez redle**, seul le hook de routage est branché, sans synchro.
- **Toi** : aucun plugin Obsidian, aucun hook de synchro. Seul le routage est branché.
- **Accès au dépôt.**
  - Le dépôt fait 8,7 Go chez GitHub, au-delà des 5 Go recommandés.
  - Il a trois collaborateurs en écriture en plus de Raji : `lucien-wrq`, `gvyjijjj` et `mhandanin`.
  - Les commits de redle ne sont rattachés à aucun compte GitHub.
  - Avec l'offre GitHub gratuite, on ne peut pas protéger une branche d'un dépôt privé.
- **Ton débit montant** mesuré : environ 0,8 Mbit/s.
- **Hébergement du site** (benchmark du 2026-11-16) :

  | Hébergeur | Ce qu'il donne | Limite |
  |---|---|---|
  | Netlify gratuit | usage pro autorisé | 300 crédits par mois, 15 par mise en ligne de production (les aperçus sont gratuits). Crédits épuisés = sites en pause. Pas de mot de passe sur l'offre gratuite. |
  | Render gratuit | | s'endort, environ une minute de réveil |
  | Vercel gratuit | | interdit l'usage commercial |

## 4. Approches considérées

| | Principe | Pour | Contre |
|---|---|---|---|
| A. Un serveur + GitHub | Un VPS (environ 13 € par mois) fait tourner site et agents | Agents lançables du téléphone, PC éteint | Payant, serveur à tenir, jeton d'abonnement Claude en zone grise sur un serveur |
| B. Sans serveur, agents chez Anthropic | Site en ligne et tâches cloud Claude Code | Presque gratuit | Aucun navigateur connecté, chaque run reclone 9 Go |
| C. Le Mac de Raji comme serveur | Comme A, derrière un tunnel | 0 € | redle dépend du Mac de Raji |
| **D. Site en ligne + agents sur les PC** (retenue par Raji le 2026-11-16) | Site gratuit sur l'API GitHub ; chacun lance ses agents chez lui | 0 €, chacun son compte et son Chrome, aucun secret sur internet, reprend la pratique actuelle de redle | Un agent ne tourne que si le PC de son opérateur est allumé |

## 5. Ce qui est décidé

### 5.1 Site Cortex

- **Base** : l'app Next.js du plan 1, hébergée sur Netlify gratuit. *Choix de Claude* : pas de mise en veille, usage pro autorisé. Repli : Render.
- **Mises en ligne de production** uniquement depuis une branche de release du dépôt Cortex, pour rester sous 300 crédits par mois. Les aperçus sont gratuits.
- **Lecture des données** : par l'API GitHub, sur la branche de l'opérateur connecté. L'arbre du dépôt et le contenu des fichiers sont mis en cache par empreinte, et un webhook de push GitHub invalide ce cache.
  - Les lecteurs du plan 1 (niches, campagnes, classeur) restent les mêmes ; seule leur source change, du disque à GitHub.
- **Écriture d'une tâche** : l'éditeur chirurgical existant (`transformer`) calcule le nouveau texte. L'API GitHub l'écrit en fournissant l'empreinte du fichier lu. Si le fichier a changé entre-temps, GitHub refuse et la carte « le fichier a changé, recharge » s'affiche, comme aujourd'hui.
- **Recherche ⌘K sur le site** : par titre et par chemin de fichier dans l'arbre. *Choix de Claude* : la recherche par le sens vit dans les agents (section 5.6).

### 5.2 Connexion et droits

- **Une « GitHub App » Cortex**, installée sur le seul dépôt `ecom-brain`, avec les droits minimaux : contenu en lecture et écriture, webhooks.
- **Connexion par cette app** (Auth.js), réservée à deux identifiants GitHub autorisés. Les commits faits depuis le site portent l'identité GitHub de l'opérateur. Aucun jeton personnel n'est stocké en dehors de la session.
- **Le site n'écrit que sur la branche de l'opérateur connecté**, et seulement dans ses chemins propres ou dans `Contexte/`. La seule exception est la résolution d'un conflit de socle (section 5.5).

### 5.3 Branches et chemins

- **`socle`** (nouvelle) : la méthode commune.
- **`raji`** : ta ligne, sans les médias lourds (section 5.8).
- **`main`** : reste la ligne de redle. Rien ne change sur son PC.
- **Le fichier `cortex.yml`**, à la racine de chaque branche, liste les chemins du socle et la correspondance entre opérateur et branche.
  - **Socle proposé** : `01_` à `05_CERVEAU_*`, `00_CERVEAU_MERE/` sauf `01_Constantes_Operateur.md`, `wiki/`, `raw/`, `_Scripts/`, `_Systeme/`, `.claude/`, `.codex/`, `.agents/`, `docs/`, `CLAUDE.md`, `AGENTS.md`, `📖 PLAYBOOK.md`, `🚀 START HERE.md`, `cortex.yml`, `.gitattributes`, `.gitignore`.
  - **Propre à chacun** : tout le reste, notamment `Niches/`, `🗂️ DASHBOARD.md`, `📜 Journal sessions.md`, `00_CERVEAU_MERE/01_Constantes_Operateur.md`, `OPERATEUR.md` et `Contexte/`.

### 5.4 Synchro sur chaque PC

- **Script de synchro** : `_Scripts/sync-git.sh`, celui de redle, généralisé et testé. Il pousse et récupère la branche de l'opérateur.
- **Quand il tourne** :
  - par les hooks de Claude Code (début de session, fin de réponse, fermeture) ;
  - par une tâche planifiée toutes les 10 minutes (launchd sur Mac, Planificateur de tâches sur Windows). Elle couvre les modifications faites à la main dans Obsidian et les sessions Codex.
- **Ce qu'il garde du script actuel** : il ne bloque jamais une session, annule un rebase en conflit sans rien perdre, laisse les fichiers de plus de 50 Mo sur le PC, et passe son tour si git est occupé.

### 5.5 Socle commun

- **Propagation**, faite par `sync-git.sh` sur les PC. *Choix de Claude* : pas de GitHub Actions, dont les minutes gratuites seraient vite consommées avec un push à chaque réponse d'agent.
  - **Au moment de pousser** : si des commits touchent des chemins du socle, leurs nouvelles versions sont reportées sur `socle`, par un commit filtré qui garde l'auteur et porte la mention `Cortex-Sync`.
  - **Au moment de récupérer** : `socle` est fusionné dans la branche de l'opérateur.
  - Pas de boucle : un commit marqué `Cortex-Sync` n'est jamais reporté une seconde fois.
- **Conflit** (le même fichier du socle modifié des deux côtés depuis la dernière synchro) :
  - le report de ce fichier s'arrête, et la modification reste sur la branche de l'opérateur ;
  - une note de conflit est écrite dans `.cortex/conflits.json` sur sa branche ;
  - le site affiche une carte avec les deux versions et une version fusionnée proposée ;
  - l'opérateur tranche sur le site, et le site écrit la version choisie sur `socle`.
- **Reconstruction initiale de `socle`** : fusion à trois de tes chemins de socle et de ceux de redle, depuis la base du 2026-08-30. Les fichiers modifiés d'un seul côté passent tels quels. Les 12 fichiers modifiés des deux côtés sont proposés fusionnés par un agent, puis validés par Raji et redle :

  `CLAUDE.md`, `00_Orchestrateur`, `01_Constantes_Operateur` (devient propre à chacun), `00_Cerveau INTENTION`, `Structures_Campagnes_Google`, `Page produit (template)`, `Niche, index (template)`, `Tableur de recherche produit`, `Criteres_Volumes_et_Intention`, `Skills, carte d'intégration`, `wiki/index`, `wiki/log`.
- **Règles propres** : l'identité légale, les refus, les planchers et les gates propres à un opérateur vivent dans un `OPERATEUR.md` par branche. `CLAUDE.md` et `AGENTS.md` du socle l'importent, donc chaque agent lit la constitution commune plus les règles de son opérateur.

### 5.6 Cerveau local

- **L'index hybride** des tâches C1 à C3 du plan 3 (BM25 + vecteurs, fusion RRF), avec l'outil `vault_search` de C5, devient un **serveur MCP local**. Claude Code et Codex le lancent sur chaque PC.
- **Ce qu'il indexe** : le vault de l'opérateur, c'est-à-dire le socle, ses chemins propres et `Contexte/`.
- **Mise à jour** : réindexation incrémentale au début de chaque session, et après chaque synchro qui ramène des fichiers.

### 5.7 Garde-fou Shopify sur les PC

- Le classement des outils de la tâche B2 du plan 3, avec ses règles et ton registre validé, devient un **hook `PreToolUse`** de Claude Code.
  - **Écriture Shopify, publication, clic dans l'admin Shopify, Google Ads ou Merchant Center** : confirmation demandée.
  - **`git commit` et `git push`** : refus. C'est le hook de synchro qui commite, le bouton « Commiter » n'existe plus.
- **Côté Codex** : même script branché dans `.codex/hooks.json`, au niveau de ce que Codex permet (à vérifier par le constructeur).

### 5.8 Configuration au premier message

- **Skill `/cortex-setup`** dans le socle, et la même procédure décrite dans `AGENTS.md` pour Codex. À la première session dans le vault, si le poste n'est pas configuré, l'agent :
  1. vérifie git, Node 22, Python 3 et l'accès SSH à GitHub ;
  2. met le vault sur la branche de l'opérateur ;
  3. branche les hooks et la tâche planifiée de synchro ;
  4. installe le cerveau local et construit l'index ;
  5. installe le garde-fou ;
  6. range les jetons hors de git (variables locales, jamais dans `.codex/config.toml` ni dans `.mcp.json`) ;
  7. donne l'adresse du site.
- **Toute action est relançable** sans dégât. Ce qui est fait est noté dans un fichier local ignoré par git.

### 5.9 Médias lourds et dossiers de contexte

- **Ta ligne.** Les médias lourds de `Niches/*` (assets, visuels, créas, vidéos, rushes) sont retirés de l'historique non poussé, et le `.gitignore` du socle les exclut. Les fichiers restent sur ton Mac, et une branche de sauvegarde est faite avant. Décidé par Raji le 2026-11-16.
- **La ligne de redle** n'est pas réécrite. Le `.gitignore` du socle empêche d'ajouter de nouveaux médias, et la limite de 50 Mo par fichier de `sync-git.sh` reste.
- **Dossiers de contexte** (page Contexte, ou glisser-déposer dans ⌘K) :
  - `.md`, `.txt` et `.csv` sont commités tels quels dans `Contexte/<dossier>/` ;
  - PDF et DOCX sont convertis en markdown par le site, et l'original est commité aussi s'il fait 10 Mo ou moins ;
  - images et vidéos sont refusées avec un message.

  Le cerveau local les indexe à la synchro suivante. *Choix de Claude pour les formats et les tailles.*

### 5.10 Reprise de l'existant

| Élément | Devenir |
|---|---|
| Plan 1 (interface, lecteurs, éditeur de tâches) | repris ; la source passe du disque à GitHub |
| Plan 3, partie A (serveur) | abandonnée |
| Plan 3, B1 (base d'actions) | inutile pour l'instant |
| Plan 3, B2 (classement des outils) | devient le hook (section 5.7) |
| Plan 3, B3 à B5 (worker, flux, Réglages > Connexions) | abandonnés ; Réglages montre l'état de la synchro |
| Plan 3, C1 à C5 (cerveau) | deviennent le serveur MCP local |

### 5.11 Ordre de livraison

1. Ta ligne poussée sans médias, sur la branche `raji`.
2. Site Cortex en ligne (Netlify, connexion GitHub) en lecture pour toi.
3. Écritures depuis le site : tâches, puis dossiers de contexte.
4. Sur ton Mac : synchro généralisée, tâche planifiée, garde-fou, `/cortex-setup`.
5. Socle : reconstruction, puis propagation et cartes de conflit.
6. Cerveau local (fusion de C2, puis C3 et C5 en MCP).
7. Arrivée de redle : sa connexion, `/cortex-setup` sur son PC, sortie du jeton commité.
8. Passe design.

## 6. Laissé au constructeur

- Motifs exacts du `.gitignore` des médias.
- Plomberie Git du report filtré par chemins.
- Cache du site.
- Bibliothèques de conversion PDF et DOCX.
- Distribution du cerveau local sur les deux PC (paquet depuis le dépôt Cortex ou dossier du socle).
- Forme de la carte de conflit.
- Parité exacte côté Codex.

## 7. Questions pour Raji (après relecture)

À compléter après la relecture du constructeur.
