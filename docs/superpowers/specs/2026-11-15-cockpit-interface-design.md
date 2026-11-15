---
type: spec
title: Cockpit, interface de pilotage de l'usine à stores
created: 2026-11-15
statut: approuvé
---

# Cockpit : interface de pilotage de l'usine à stores

## 1. Intention

Raji pilote aujourd'hui ses stores depuis Obsidian et Claude Code dans un terminal. Il veut une interface à lui, sobre, qui montre l'état de chaque store et lance le travail de l'IA d'un clic, avec plus tard son équipe, en ligne, et toutes les extensions qu'il utilise (Playwright en tête).

Succès V1 : Raji ouvre le Cockpit le matin, voit ce qui est dû aujourd'hui sur chaque store, et lance une recherche produit, des articles SEO ou un audit sans ouvrir de terminal, en suivant l'agent en direct et en validant ce qui écrit ou publie.

## 2. Objectifs, non-objectifs, anti-objectifs

**Objectifs V1**
- Cinq pages : Accueil, Niches, Recherche, Performance, Contenu & SEO.
- Quatre actions IA : question libre (⌘K), nouvelle recherche produit, articles SEO, audit d'un store.
- Recherche sémantique sur tout le vault (base vectorielle).
- Local, sur le Mac de Raji, un seul utilisateur.
- Architecture qui passe en ligne et en équipe sans réécriture.

**Non-objectifs V1**
- Hébergement, comptes, rôles d'équipe (V2).
- Meta Ads dans Performance : aucun store n'y tourne.
- Remplacer Obsidian ou Claude Code : les deux continuent de marcher à l'identique.
- Le design final. La V1 est propre et neutre ; une passe design suit (section 9).

**Anti-objectifs (échec même si ça marche)**
- Une action qui écrit sur Shopify ou publie sans clic de Raji.
- Un chiffre affiché qui n'a pas de source : un bloc non branché dit « non branché », jamais une donnée d'exemple (gate HALAL : zéro chiffre inventé).
- Un secret (jeton Shopify, clé API) copié dans le vault ou dans le dépôt de l'app.
- Deux agents qui se marchent dessus sur le même store ou le même navigateur (incidents déjà vécus : sessions parallèles qui s'écrasent, profil Chrome partagé qui récupère la mauvaise image).

## 3. Contraintes tirées du vault

- **Le vault reste maître.** Toute donnée métier vit dans les `.md` du vault. L'app lit et écrit ces fichiers ; sa propre base ne contient que des caches, l'index vectoriel et l'historique des actions.
- **Une niche = un store.** L'état d'une niche vit dans le frontmatter de `Niches/<niche>/_index.md` (`statut`, `etape_suivante`, `store_url`, `updated`). `Niches/Niches.base` et `🗂️ DASHBOARD.md` le lisent et doivent continuer de marcher.
- **Accès Shopify** : Admin API par jeton `client_credentials` valable 24 h, un fichier `~/.shopify-<nom>.env` par boutique (`ecombrain` = Chateliers, `calinuage` = Calinuage), renouvelé par `_Scripts/shopify_token.sh <nom>`. Le nom du fichier ne suit pas le nom de la niche : il faut une table niche vers fichier env.
- **GSC** : `_Scripts/gsc_perf.py <site> --jours N --json <fichier>` existe et marche (ADC, en-tête `x-goog-user-project`). Calinuage n'est lisible que via Chrome debug (compte différent).
- **Google Ads** : aucun accès API aujourd'hui, lecture faite au navigateur.
- **Recherche produit** : 31 campagnes dans `04_CERVEAU_NICHE_ET_SOURCING/Recherches/<date> - Campagne N (...)/`, chacune avec `Synthèse.md` (frontmatter + verdict), `Plan.md`, `Recherche.xlsx` (gabarit ECOM BOSS, produit par `_Scripts/build_recherche.py`) et `_donnees/`. Les campagnes anciennes n'ont pas toutes un classeur.
- **Articles** : programmés sur les blogs Shopify (`isPublished false` + `publishDate`). `articleCreate` publie par défaut : tout envoi passe par les scripts existants qui le savent.
- **Claude Code** : le vault porte `CLAUDE.md`, `.claude/settings.json` (hooks dont le routage `_Scripts/route.py`), `.claude/skills/`, `.mcp.json` (Playwright en mode extension, shadcn, reactbits). Les skills et MCP utilisateur vivent dans `~/.claude/`.

## 4. Approches considérées

| | Principe | Pour | Contre |
|---|---|---|---|
| **A. Next.js + Claude Agent SDK** (retenue) | Front Next.js ; un serveur Node fait tourner le Agent SDK avec le vault comme dossier de travail | Mêmes skills, MCP, hooks et routage que Claude Code ; suivi en direct, interruption, validation outil par outil ; passe en ligne tel quel | Node côté serveur, scripts Python appelés en sous-processus |
| B. Next.js + back Python + `claude -p` | FastAPI réutilise les scripts, l'agent en ligne de commande | Python partout | Agent en boîte noire : suivi et validation fragiles ; équipe difficile à brancher |
| C. Tableau de bord dans Obsidian | Bases, plugins | Zéro code | Ni actions IA, ni équipe en ligne ; ce n'est pas une interface codée |

Raji a choisi **A** le 2026-11-15. Vercel est exclu pour la mise en ligne : ni Playwright, ni agents longs, ni système de fichiers.

## 5. Ce qui est décidé

### 5.1 Emplacement et pile

- **Dépôt séparé, hors vault** : `~/Documents/ecom-cockpit/` (dépôt git à lui). Motif : `node_modules` et le build pollueraient Obsidian et le git du vault ; même décision que pour le socle thème. Le chemin du vault est une variable d'environnement (`VAULT_DIR`).
- Next.js (App Router) + TypeScript + Tailwind + shadcn/ui. Un seul processus : pages et routes API.
- `@anthropic-ai/claude-agent-sdk` avec `cwd = VAULT_DIR` et `settingSources: ['user', 'project']`, pour charger CLAUDE.md, hooks, skills et `.mcp.json` exactement comme une session Claude Code.
- SQLite local (`better-sqlite3`) dans le dossier de l'app pour : historique des actions, caches de Performance et Contenu, index vectoriel (`sqlite-vec`).

### 5.2 Ossature

```
┌ Barre latérale ──┐┌ [Store : Tous ▾]                 [⌘K Demander au cerveau] ┐
│ Accueil          ││                                                            │
│ Niches           ││   contenu de la page, filtré par le store choisi           │
│ Recherche        ││                                                            │
│ Performance      ││                                                            │
│ Contenu & SEO    ││                                                            │
│ ──────────────── ││                                                            │
│ Actions  (2 ●)   ││                                                            │
│ Réglages         ││                                                            │
└──────────────────┘└────────────────────────────────────────────────────────────┘
```

- **Réglages** : Connexions (section 5.7) et plafonds de dépense.
- **Sélecteur de store** : filtre global, persistant dans l'URL (`?store=arbre-a-chat`). « Tous » par défaut.
- **⌘K** : champ unique. Une question est répondue par recherche vectorielle + agent ; une demande d'action lance un agent (section 5.5).
- **Actions** : file des agents, avec compteur de ceux qui attendent une validation.

### 5.3 Les pages et leur source

| Page | Contenu | Source |
|---|---|---|
| **Accueil** | Tâches dues ou en retard par store ; actions en cours ou en attente de validation ; échéances (article qui paraît aujourd'hui, relevé GSC daté) ; 4 chiffres globaux (CA 7 j, commandes 7 j, clics GSC 7 j, articles programmés) | frontmatter `taches`, table des actions, caches Shopify et GSC |
| **Niches** | Une carte par niche : nom de marque, étape 0 à 10 du pipeline, prochaine tâche, store relié ou non | `Niches/*/_index.md` |
| **Fiche niche** | Onglets Vue (pipeline, tâches cochables), BRIEF (rendu de `BRIEF NICHE.md`), Store (produits avec statut ACTIVE/DRAFT, thème en ligne), Journal (historique `etape_suivante` + actions de la niche) | vault + Shopify Admin API |
| **Recherche** | Liste des campagnes (date, canal, marché, verdict en une ligne) ; fiche campagne : rendu de `Synthèse.md` + table des candidats lue dans `Recherche.xlsx` quand il existe ; bouton « Nouvelle campagne » | dossiers `Recherches/` |
| **Performance** | Par store et période (7, 28, 90 j) : CA, commandes, panier moyen (Shopify) ; clics, impressions, position, top requêtes et pages (GSC). Google Ads affiche « non branché » | Shopify Admin API, `gsc_perf.py` |
| **Contenu & SEO** | Calendrier des articles programmés et publiés par store ; par article : clics et position GSC ; top requêtes du store | Shopify (articles des blogs), `gsc_perf.py --dim page/query` |

Les caches portent leur date de relevé, affichée à côté du chiffre, et un bouton « Rafraîchir ».

### 5.4 Tâches (changement du vault)

Nouveau champ dans le frontmatter de chaque `_index.md` :

```yaml
taches:
  - quoi: "Reposer les 3 liens retour (poser_liens_retour.py)"
    quand: 2026-11-20      # facultatif
    fait: false
```

- `etape_suivante` n'est pas supprimé : c'est une seule chaîne de blocs datés séparés par `||` (parfois `|`), du plus récent au plus ancien. L'onglet Journal la découpe sur ces séparateurs, en lecture seule. La Base Obsidian continue de marcher.
- Seules `arbre-a-chat` et `doudou-peluche` ont un store (`store_url`). Une niche sans store affiche « pas de store » dans l'onglet Store, Performance et Contenu.
- Découpage initial des 4 niches fait une fois, à la main avec Claude, validé par Raji avant écriture.
- L'app coche et ajoute des tâches en réécrivant le seul champ `taches` (le reste du fichier reste octet pour octet).
- Règle à ajouter au vault : une session Claude Code met à jour `taches` en plus de `etape_suivante`.

### 5.5 Actions IA

Une action = un appel au Agent SDK avec un prompt modèle, le store choisi et des paramètres saisis dans un petit formulaire.

| Action | Paramètres | Ce que fait l'agent | Rendu |
|---|---|---|---|
| Question libre (⌘K) | texte | route comme une session normale (hook `route.py`) ; outils de lecture d'abord | réponse en flux + sources cliquables |
| Nouvelle recherche produit | canal (Meta / Google), marché, prix plancher, consignes | suit le protocole du cerveau 04, produit le dossier de campagne et `Recherche.xlsx` | la campagne apparaît dans Recherche |
| Articles SEO | store, nombre, cluster ou mots-clés, dates | recherche, rédaction au format court, gate, puis envoi programmé | brouillons visibles avant envoi ; calendrier mis à jour |
| Audit d'un store | store, périmètre (perf, mobile 390 px, cohérence, GMC) | Playwright + harnais existants du store | rapport rendu dans la page, copié dans le dossier de la niche |

**Suivi** : le flux de messages de l'agent arrive en direct (Server-Sent Events) : texte, outil appelé, résultat résumé. Bouton Interrompre.

**Validation (décidé par Raji le 2026-11-15 : Shopify et publication)** : le callback `canUseTool` du SDK arrête l'agent et affiche une carte dans Actions pour tout ce qui touche une boutique ou publie : mutation GraphQL Admin, programmation ou publication d'article, push de thème, et tout script du vault qui écrit sur Shopify. Passent sans clic : la lecture, les écritures dans le vault (rattrapables par git), les outils qui consomment du quota (Ubersuggest, TrendTrack, Firecrawl, ChatGPT). Raji approuve ou refuse ; le refus est rendu à l'agent avec sa raison.

Les scripts Python ne disent pas sur leur ligne de commande s'ils écrivent. Un registre dans l'app classe chaque script connu (`lecture` / `écrit Shopify`) ; un script absent du registre est traité comme `écrit Shopify` jusqu'à classement. *Choix de Claude.*

**Navigateur (décidé par Raji le 2026-11-15)** : un profil Chrome dédié au Cockpit, lancé par l'app en mode debug sur un port à lui, où Raji se connecte une fois (admin Shopify, GSC Calinuage, Google Ads, ChatGPT). Le MCP Playwright de l'agent s'y rattache. Il ne partage jamais le profil ni le port 9222 de Raji.

**Concurrence** : un seul agent à la fois par store, et un seul agent à la fois qui tient Playwright. Les suivants attendent dans la file, visiblement.

**Historique** : chaque action est enregistrée (type, store, paramètres, statut, messages, coût en jetons, début, fin, fichiers du vault modifiés) et reste consultable.

**Git** : une action ne commite jamais. Sa fiche liste les fichiers modifiés ; Raji commite (bouton « Commiter » proposé, message en anglais, jamais de push). *Choix de Claude.*

**Limite connue** : le verrou ne voit que les agents du Cockpit, pas les sessions Claude Code du terminal. V2 : fichier verrou dans le vault lu par un hook commun. *Choix de Claude.*

**Scopes Shopify** : vérifiés par un appel test au build, avec l'accord de Raji. Sans `read_all_orders`, la période la plus longue de Performance est 60 jours. *Choix de Claude.*

### 5.6 Base vectorielle

- **Corpus** : tous les `.md` du vault sauf `node_modules`, `.obsidian`, `output/`, les thèmes Shopify téléchargés. `raw/transcripts/` inclus.
- **Découpage** : par titre (H2/H3), environ 500 à 800 mots par morceau, chemin du fichier et titre gardés en métadonnées.
- **Plongements** : modèle multilingue local (famille `multilingual-e5`, via `@huggingface/transformers` dans Node). Motif : le français, aucune clé, aucune donnée qui sort du Mac.
- **Mise à jour** : surveillance des fichiers (`chokidar`) + empreinte par fichier ; seuls les fichiers changés sont réindexés.
- **Usage** : outil exposé à l'agent (serveur MCP en processus via le SDK) et recherche directe dans ⌘K. Toute réponse cite ses fichiers sources.
- **En ligne** : la même table passe sur Postgres + pgvector.

### 5.7 Secrets et accès

- Les jetons restent dans `~/.shopify-*.env` ; l'app les lit au besoin et appelle `shopify_token.sh` quand le jeton a plus de 23 h.
- Table niche vers fichier env dans la config de l'app (pas un secret) : `arbre-a-chat → ecombrain`, `doudou-peluche → calinuage`.
- L'app n'écoute que sur `127.0.0.1` en V1.
- **IA : clé API Anthropic** dès la V1 (décidé par Raji le 2026-11-15), facturée à l'usage. Plafond par action et plafond mensuel réglables, dépense affichée sur chaque action et dans Réglages.
- **Page Réglages > Connexions** (demandée par Raji) : une ligne par service, avec sa clé ou son accès, son état (branché, expiré, absent) et un bouton Tester. V1 : Claude (clé API, obligatoire), Shopify (une ligne par store, lit `~/.shopify-*.env`), Google (GSC), TrendTrack, Ubersuggest, Firecrawl, Chrome du Cockpit (connecté ou non). Les clés saisies sont rangées hors vault, dans `~/.ecom-cockpit/secrets.env` en droits 600, jamais affichées en clair après saisie. Un service non branché grise les actions qui en dépendent au lieu d'échouer en cours de route.
- En V2, chaque membre d'équipe aura ses propres connexions ou celles de l'équipe, chiffrées côté serveur.

## 6. Ordre de livraison

1. Ossature + lecture du vault : Accueil, Niches, fiche niche, Recherche (zéro action, zéro API).
2. Champ `taches` : découpage des 4 niches validé, cocher depuis l'app.
3. Performance et Contenu : caches Shopify et GSC.
4. Réglages > Connexions, puis moteur d'actions : SDK, flux en direct, validation, file, historique, plafonds. Première action : question libre.
5. Base vectorielle, branchée sur ⌘K et sur l'agent.
6. Les trois actions métier : audit, articles, recherche produit.
7. Passe design (section 9).

Chaque étape est utilisable seule.

## 7. Laissé au constructeur

- Structure interne du code, découpage des composants, nommage.
- Bibliothèque de lecture `.xlsx` et correspondance des colonnes du gabarit ECOM BOSS.
- Librairie de graphes (contrainte : lisible en clair et en sombre).
- Taille exacte des morceaux et modèle précis de la famille e5.
- Forme exacte de la liste blanche lecture seule, tant que la règle « tout ce qui écrit attend un clic » tient.

## 8. Passage en ligne (V2, pour mémoire)

Serveur à soi (VPS ou Mac mini toujours allumé), pas Vercel. Vault synchronisé par git, Playwright avec un navigateur sur le serveur, connexion par compte, rôles, pgvector, clé API Anthropic. Les extensions utilisées par Raji (MCP, skills) se réinstallent sur le serveur depuis la même config.

## 10. Révision du 2026-11-15 au soir : centralisé et gratuit

Décidé par Raji le 2026-11-15 (soir). Cette section remplace les passages contraires des sections 2, 5 et 8.

- **Un serveur central, pas le Mac.** Oracle Cloud « Always Free » (VM ARM `VM.Standard.A1.Flex`, 4 OCPU, 24 Go, Ubuntu 24.04). Vercel, Render et Netlify écartés : ni Chrome, ni agent long, ni disque. L'hébergement n'est plus un non-objectif de la V1. Repli si Oracle refuse : même design sur un petit serveur payant (Hetzner ARM).
- **Tout sur la même machine** : app Next.js (plan 1 inchangé, `VAULT_DIR=/srv/vault`), worker des agents (processus séparé), SQLite, Chrome du Cockpit, scripts Python, jetons Shopify et ADC Google. Seuls 80, 443 et 22 (clé SSH) sont ouverts ; l'app, le port CDP et l'écran distant écoutent sur `127.0.0.1`.
- **Accès** : HTTPS par Caddy sur un sous-domaine DuckDNS gratuit, mot de passe (`basic_auth` de Caddy) tant que Raji est seul. Comptes et rôles restent V2.
- **Vault** : clone git partiel du dépôt GitHub sur le serveur, `git pull --ff-only` toutes les 5 minutes quand l'arbre est propre. Le bouton « Commiter » de la section 5.5 commite **et pousse** (sinon le Mac ne voit jamais le travail du serveur) ; le reste de la règle tient : une action ne commite jamais seule.
- **IA** : abonnement Claude de Raji par jeton `claude setup-token` (`CLAUDE_CODE_OAUTH_TOKEN`), 0 € en plus, quotas partagés avec ses sessions terminal. Clé API obligatoire dès qu'un autre membre lance un agent (règle Anthropic). Les plafonds en dollars restent, sur le coût estimé que rend le SDK.
- **Navigateur** : Chromium sur le serveur dans un écran virtuel, joignable par écran distant (noVNC) à travers un tunnel SSH, pour que Raji se connecte une fois. Le MCP Playwright de l'agent s'y rattache en CDP.
- **Base vectorielle** : reste SQLite (`sqlite-vec` + FTS5) sur le serveur. Recherche **hybride** BM25 + vecteur fusionnée par RRF, reranker seulement après un échec mesuré, jeu d'évaluation de 30 questions. Principes tirés du corpus Benoit Ferrere (`~/Downloads/benoit-ferrere-rag`) : filtre avant classement, passages récupérés traités comme données et jamais comme instructions, test d'injection rejouable.

## 9. Design (passe suivante)

Minimaliste façon Apple, blanc dominant, vert en seconde couleur inspiré de TrendTrack, mobile pensé en même temps (80 % du trafic de Raji est mobile, et l'équipe consultera au téléphone). Fait après l'étape 6, sur des pages qui marchent déjà.
