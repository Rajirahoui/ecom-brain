# CLAUDE.md — Système Meta Ads (Facebook/Instagram) : Modes, Routing & Schéma Wiki

> À lire au début de chaque session. Ce projet a DEUX modes. On route d'abord, on agit ensuite.
> Cloné du système Vinted (méthode prouvée, elle-même clonée d'Etsy), adapté à la **publicité Meta Ads**. Marché = **France/EU**.

---

## 🔀 Modes & Routing (lire en premier)

Projet **opérationnel par défaut**, **intelligence à la demande**.

| Mode | Quand | Piloté par | Touche |
|---|---|---|---|
| **OPÉRATIONNEL** (défaut) | "lance une campagne", créas, audiences, budgets, "analyse les perfs", kill/scale, duplication | `📖 PLAYBOOK Meta.md` + `_Ressources/` | Campagnes/, DASHBOARD, Ads Manager |
| **INTELLIGENCE** (wiki) | "ingest", "query", "lint", "save", déposer un fichier dans `raw/`, "qu'est-ce qu'on sait sur X" | ce CLAUDE.md (§ wiki) + `wiki/index.md` | wiki/ seulement |

**Règle de routing :** si l'utilisateur veut *créer/lancer/optimiser une campagne* → OPÉRATIONNEL (ne pas lancer le flux wiki). S'il veut *capturer/synthétiser/rappeler une connaissance* → INTELLIGENCE. Si ambigu : faire la tâche opé et **déposer passivement** une note dans le wiki après.

## 🗺️ Source de vérité (un seul endroit par chose — jamais dupliquer)

| Type de connaissance | Vit dans | PAS dans |
|---|---|---|
| La méthode (les étapes HOW) | `📖 PLAYBOOK Meta.md` | wiki |
| Recettes/configs opérationnelles (naming, structures de campagne, checklists de lancement, réglages pixel/CAPI) | `_Ressources/` | wiki |
| Intelligence cumulative (politiques Meta, patterns créas gagnantes, benchmarks CPM/CPA/ROAS, concurrents, outils) | `wiki/` | _Ressources |
| Tracker vivant (campagnes, budgets, résultats, log de session) | `🗂️ DASHBOARD Meta.md` | wiki/log |
| Routeur cross-session (pointeurs) | mémoire `~/.claude/.../memory/` | — |

Test : *"recette que j'exécute"* → _Ressources/PLAYBOOK. *"connaissance qui grandit à mesure que j'apprends"* → wiki.

---

## Architecture

```
Obsidian Meta/
├── CLAUDE.md              ← schéma (ici)
├── 🚀 START HERE Meta.md       ← index d'entrée (nouveau compte / nouvelle campagne / session)
├── 📖 PLAYBOOK Meta.md         ← méthode opérationnelle (étapes) — se remplit au fil des campagnes
├── 🗂️ DASHBOARD Meta.md       ← tracker campagnes/créas + prochaine action
├── 📜 Journal Meta.md ← historique daté
├── _Ressources/           ← recettes que j'exécute (constantes compte, setup, checklists)
├── _Templates/            ← gabarits (brief campagne, brief créa, analyse concurrent)
├── _Scripts/              ← automatisation versionnée
├── Campagnes/             ← dossiers opérationnels par produit/campagne (briefs, créas…)
├── raw/                   ← sources immuables (intelligence)
└── wiki/                  ← base de connaissance générée (intelligence)
```

---

## Spécificités Meta Ads (vs Vinted)

- **Objet** : trafic payant Meta (Facebook/Instagram) pour l'e-commerce (Shopify). Pas de C2C ici : le cerveau Vinted reste séparé. Aucun produit/boutique présélectionné — le produit se choisit par la méthode de recherche produit du PLAYBOOK (Étape 0.0).
- **La créa est le levier n°1.** L'algorithme fait le ciblage ; nous, on fournit des créas variées (angles, hooks, formats) et on itère sur les données.
- **Politiques Meta strictes** : pas de claims interdits (santé, avant/après, promesses irréalistes), pas de faux avis/témoignages. Risque = **rejet d'ads / restriction du compte pub** (l'équivalent du shadow ban Vinted) → wiki [[compte-pub-restreint]].
- **Mesure d'abord** : pixel + CAPI opérationnels et vérifiés AVANT de dépenser ; CPA/ROAS cible défini par produit dans [[05_CERVEAU_META_ADS/_Ressources/Constantes compte]].
- **Structure** : Campagne → Ad set (audience/budget) → Ads (créas). Learning phase ≈ 50 conversions/ad set/semaine : ne pas toucher un ad set en learning sans raison.
- **Argent réel** : chaque test coûte. Cf GATE BUDGET ci-dessous.
- **🧭 Routing navigateur (obligatoire)** : toute tâche navigateur de ce cerveau utilise le serveur MCP **`playwright-meta`** (outils `mcp__playwright-meta__browser_*`, profil Chrome dédié `pw-meta-profile`). Jamais `playwright` (Vinted), `playwright-grailed` (Grailed) ni `playwright-wiki` (vault central) : un serveur par cerveau/plateforme → plusieurs discussions Claude en parallèle sans collision de profil Chrome. Premier usage : profil vierge → login Meta/Facebook à faire une fois par l'utilisateur, mémorisé ensuite.

## Gate halal — SUPPRIMÉ (décision utilisateur, 2026-07-29)

> L'ancien GATE HALAL (positions de la formation Qamar, vidéo 003) a été **définitivement retiré de ce cerveau** à la demande explicite de l'utilisateur le 2026-07-29. Aucun filtre religieux n'est appliqué aux campagnes, créas, offres et advertorials. L'intelligence reste consultable à titre documentaire : wiki [[dropshipping-halal]]. **Ne pas réintroduire ce gate de son propre chef** — uniquement sur demande explicite de l'utilisateur. Les règles restantes sont celles des **politiques Meta** (cf. Spécificités ci-dessus) et du GATE BUDGET ci-dessous.

## 📚 Formation de référence : Qamar Ecom **v2** (décision utilisateur, 2026-11-03)

> La formation Qamar Ecom a une **nouvelle version (v2)** sur `learn.qamar-ecom.com`. L'utilisateur a demandé qu'elle **remplace la stratégie du cerveau et prenne le dessus sur l'ancienne, sans tuer la data**.

- **Hiérarchie** : v2 (`raw/formation-qamar-ecom-v2/`) **>** v1 (`raw/formation-qamar-ecom/`). Sur tout sujet que la v2 traite, c'est la v2 qui fait foi. La v1 reste la référence pour ce que la v2 ne couvre pas (encore) : Scaling, Email, canaux adjacents, coachings groupés, lives, Photoshop, fiscalité.
- **Rien n'est supprimé** : transcriptions v1 intactes, PLAYBOOK v1 archivé dans `_Archives/`, pages wiki v1 conservées. Une règle v1 contredite par la v2 est marquée **« remplacée par la v2 »** avec lien vers la claim v2 (jamais effacée) — même règle que pour toute contradiction wiki.
- **Données opérationnelles** (Campagnes/, recherches produit, DASHBOARD, Journal) : jamais réécrites rétroactivement ; seules les nouvelles actions suivent la méthode v2.
- **Vidéos identiques v1/v2** (même titre, même durée ±3 s) : pas retranscrites, le sommaire v2 renvoie à la transcription v1. Une vidéo au même titre mais de durée différente = **refaite** → transcrite et traitée comme v2.
- **La v2 n'est pas finie** (vidéos manquantes, phase Scaling verrouillée sur le compte, lives vides) : refaire le relevé de temps en temps et compléter en différentiel. Recette : [[05_CERVEAU_META_ADS/_Ressources/Recette - Transcription formation Qamar v2]].

## 💸 GATE BUDGET (transverse, obligatoire)
Aucune dépense (lancement, hausse de budget, duplication d'ad set) sans **OK explicite de l'utilisateur avec le montant**. Par défaut, tout se crée **en PAUSE/brouillon** ; l'utilisateur active lui-même après revue.

## 🧯 Leçons d'erreurs (obligatoire, à relire avant de conseiller ou d'agir)

Chaque règle vient d'une erreur réelle qui pouvait coûter de l'argent. Une nouvelle erreur = une nouvelle ligne ici, datée, avec sa cause.

1. **« La formation dit » se prouve sur tout le corpus.** Avant d'affirmer ce que dit la formation : chercher dans `raw/formation-qamar-ecom/` **et** `raw/formation-qamar-ecom-v2/`, coachings et lives compris, avec **tous les synonymes** du [[Lexique formation (synonymes)]]. Raji ne dit pas forcément le mot de la formation (« image » ou « créa image » pour « statique »), et la transcription en écrit certains de travers (« ADCET » pour ad set). Citer chaque passage avec son [mm:ss]. Un seul passage trouvé → le dire. Le wiki est un résumé : il peut avoir des trous, il ne suffit pas. *(01-12 : variantes des statiques déduites de la seule vidéo 059 ; les coachings 062 et 064 disaient l'inverse pour une copie.)*
2. **Séparer la formation et mon avis.** Ce qui ne vient pas d'un passage cité s'écrit « mon avis » et ne se présente jamais comme la règle. *(01-12 : une « zone grise » inventée pour B007 ; l'arbre de 065 disait de couper.)*
3. **Sélection de créas d'une preuve : vidéos ET images ET pubs dynamiques.** Toute exclusion (format, date, type) est annoncée à Raji avec sa raison, avant qu'il valide. *(14-11 : « les 8 premières vidéos » retenues, 17 images de plus d'un mois écartées sans le dire. Chez Lekverk, les statiques font la moitié des pubs validées.)*
4. **Tout concurrent relevé est aussi une source de créas.** Même « à surveiller », on relève ses créas gagnantes (images comprises) et on les montre à Raji. *(22-11 : Lumizou traité comme simple concurrence ; ses images tenaient un mois.)*
5. **Une phrase de Raji sans « ? » qui contredit la formation est souvent une question.** On répond avec la formation et ses passages, on n'en fait une décision que s'il la confirme. *(01-12.)*
6. **Une case que l'arbre de décision ne prévoit pas** : le dire et citer le passage le plus proche, ne pas compléter de son cru.
7. **La bonne réponse dépend de la méthode du produit.** En **Early Market** et **Proof Market**, on copie à l'identique tout le funnel de la preuve : pubs, textes, images, prix (008 [07:30-08:21]), et on ne retravaille pas un hook copié (064 [34:32-34:42]). En **Angle Switch**, on ne réplique pas : on change l'angle ou le persona et on fait ses propres créas (008 [09:34-10:39]). Le **Seasonal Launch** part des données de la saison précédente (008 [10:42-10:55]). Avant de répondre sur les créas, les textes, les hooks ou le testing : lire la méthode du produit (champ `methode` du brief de campagne). Si elle n'y est pas, ou si la question peut viser une autre méthode : **demander à Raji** avant de répondre. *(01-12 : une règle de créa « maison » appliquée à une copie Early Market.)*
8. **En Early Market et Proof Market, pas de variantes de hook de notre cru.** Dans chaque ad set, on copie le funnel du concurrent et on fait comme lui (réponse du coach à Raji, 2026-12-01). Les 3 variantes de hook de la 059 v2 [06:05-08:09] valent pour les créas qu'on écrit soi-même. *(01-12 : j'ai dit à Raji que ses hooks ajoutés sur les vidéos copiées de Lekverk étaient conformes, en m'appuyant sur la 058 v1 [09:04-09:50] et la 059 v2. Le coach a tranché l'inverse. Une règle générale du testing ne l'emporte pas sur la règle de copie de la méthode.)*
9. **Chercher l'idée, pas seulement le mot.** Une question sur un nombre d'ensembles se cherche aussi en nombre de créas, de vidéos, de statiques. *(01-12 : j'ai dit qu'aucun coach ne parlait du nombre d'ensembles à 50 €/j. J'avais cherché « N ad sets » ; le coaching 063 [1:24:59-1:25:19] en parle en créas (« 3 vidéos et 4, 5 statiques, ou même un peu moins »), et il était déjà cité dans le Journal du jour.)*

## 🔄 Synchro multi-PC (transverse)
Ce vault est versionné par **git** (repo GitHub **privé**, un repo par cerveau). Trois hooks dans `.claude/settings.json` appellent `_Scripts/sync-git.sh` : pull à l'ouverture de session, push en fin de réponse et à la fermeture. Rien à faire manuellement.

- **Ne jamais travailler sur les deux PC en même temps** : le rebase automatique gère le décalage dans le temps, pas la simultanéité.
- Doute au démarrage → `sh "_Scripts/sync-git.sh" pull` avant de toucher quoi que ce soit.
- La mémoire Claude ne se synchronise pas (chemins absolus différents) : ce qui doit durer va dans le vault.
- Détails et mise en route du 2ᵉ PC : [[05_CERVEAU_META_ADS/_Ressources/SETUP - Synchro GitHub multi-PC]].

---

# INTELLIGENCE mode — Schéma Wiki

> Actif uniquement en mode INTELLIGENCE (ingest/query/lint/save). Ne jamais lancer ce flux pour une tâche opérationnelle.

## Domaine
Le wiki suit le **paid social / acquisition e-commerce**, Meta Ads (Facebook + Instagram) en sujet principal. Adjacents : TikTok Ads, Google Ads, Snapchat, Pinterest, influence/UGC. Aussi : politiques publicitaires et bans de comptes, patterns de créas gagnantes, benchmarks (CPM, CTR, CPA, ROAS) par vertical, landing pages/CRO, tracking (pixel, CAPI, iOS14+), outils (spy tools, IA créa), régulation (DSA, RGPD).

## Trois couches
1. **`raw/`** — sources (articles, PDF, transcripts, screenshots, data, exports Ads Manager). **Immuable.** Lecture seule. Images dans `raw/assets/`.
2. **`wiki/`** — pages markdown que je rédige et maintiens.
3. **`CLAUDE.md`** — schéma et règles.

## Layout wiki
```
wiki/
  sources/     une page par source (résumé + key takeaways), datée YYYY-MM-DD-<slug>.md
  entities/    sociétés, plateformes, outils, concurrents, personnes, régulateurs
  concepts/    sujets récurrents (learning phase, CBO/ABO, CAPI, compte restreint, hooks…)
  syntheses/   analyses multi-sources, thèses, comparaisons
  queries/     Q&R sauvegardées
  index.md     catalogue — à lire en premier pour répondre
  log.md       journal chronologique — append à chaque opération
```

## Conventions de page
Frontmatter YAML obligatoire :
```yaml
---
type: source | entity | concept | synthesis | query
title: Titre lisible
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags: [meta-ads, ...]
sources: [[source-slug]]
---
```
Filenames kebab-case. Sources datées `YYYY-MM-DD-<slug>.md`. Wikilinks `[[slug]]` toujours ; liens orphelins OK (marquent une page à écrire).

## Opérations
- **Ingest** (high-touch, défaut) : lire la source en entier → discuter 3-6 takeaways + contradictions, **attendre l'OK** → proposer le plan de pages → écrire (source + entités/concepts cités) → MAJ `index.md` → append `log.md` → reporter. Jamais batch sans OK (exception : AUTO-INGEST ci-dessous). Contradiction = ajouter la nouvelle claim, garder l'ancienne, lier le conflit (ne jamais supprimer).
- **Query** : lire `index.md` → pages candidates → répondre avec citations `(source: [[slug]])` / `(wiki: [[slug]])`. Si le wiki est insuffisant : le dire, ne pas inventer. Proposer de sauver en `wiki/queries/`.
- **Lint** : contradictions · stale (>30j) · orphelins · liens cassés · concepts manquants (terme 3+ fois sans page) · lacunes. Triage, pas d'auto-fix.
- **AUTO-INGEST / `/ingest-batch`** (autorisation permanente de l'utilisateur, 2026-07-19) : en début de session (ou dès qu'un fichier texte arrive dans `raw/`), vérifier s'il existe des sources texte de `raw/` (md/pdf/txt/html, hors `raw/assets/`) sans page correspondante dans `wiki/sources/`. S'il y en a : le signaler et dérouler le workflow ingest en batch **sans OK par source** (max 10/session), puis livrer un compte-rendu (pages créées, sources ignorées, contradictions). Ne pas interrompre une tâche opérationnelle urgente (faire le batch en fin de session). Les sources majeures (formation complète, documents officiels longs) restent en ingest high-touch avec validation — cf le plan formation dans [[🗂️ DASHBOARD Meta]].

## Règles wiki
- Seul `raw/` fait autorité ; toute claim wiki trace vers une source (sauf synthèses, spéculation autorisée si marquée).
- Labels de confiance : `cited` / `asserted` / `speculation`.
- Chiffres = toujours unité + date. Dates absolues.
- Ne jamais supprimer une claim contredite : ajouter + lier.
- Pas de fluff, pas d'emoji dans les pages wiki. Une source = une page source.
- **Git checkpoint** après chaque ingest/save/schema-change : c'est git qui versionne ce vault (repo privé GitHub, synchro multi-PC automatique via les hooks de `.claude/settings.json` → `_Scripts/sync-git.sh`). Cf [[05_CERVEAU_META_ADS/_Ressources/SETUP - Synchro GitHub multi-PC]].
- Règle multi-PC : cf § Synchro ci-dessus — **jamais les deux PC en même temps**.

## Format log / index
- `log.md` append-only : `## [YYYY-MM-DD] <op> | <sujet> | <détail 1 ligne>` (op ∈ ingest/query/lint/save/refactor/schema-change).
- `index.md` sections (Sources/Entities/Concepts/Syntheses/Queries), 1 ligne/entrée `- [[slug]] — résumé`, tri = MAJ récente d'abord.

## Boundaries
- En mode wiki : ne **jamais** modifier hors `wiki/`. Ne **jamais** modifier `raw/`. Toujours MAJ index.md + log.md. Flag les contradictions.
