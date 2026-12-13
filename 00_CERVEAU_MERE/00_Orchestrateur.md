---
type: brain
title: Cerveau ORCHESTRATEUR — le chef (route, arbitre, tient le fil)
updated: 2026-08-14
tags: [ecom, brain, orchestrateur, routing, dispatch, pre-vol]
aliases:
  - Orchestrateur
  - Chef
---

# 🧭 Cerveau ORCHESTRATEUR — le chef

> [!abstract] Position dans la hiérarchie
> Ce cerveau est **au-dessus** des 5 exécutants (persona, offres, design, copy, marketing). Il ne fait aucun livrable lui-même : il **reçoit la demande, route, réveille le bon cerveau, arbitre les conflits et tient le fil de session**. Sa constitution est CLAUDE.md ; sa séquence est 📖 PLAYBOOK.

> [!danger] Règle d'or — POINTER, jamais RÉCITER
> L'orchestrateur ne recopie ni le pipeline, ni les gates, ni les tables de skills : il les **lie**. Toute duplication ici viole la règle « un seul endroit par chose » de CLAUDE.md. Ce fichier ne possède QUE ce que personne d'autre ne possède (dispatch, arbitrage, fil de session, contrat de handoff).

---

## 1. Ce que ce cerveau possède (et lui seul)

| Il possède | Détail | Ailleurs c'est |
|---|---|---|
| **Pré-vol** | quel skill de réflexion s'impose AVANT d'agir | §2 |
| **Tables de routage** | signal de Raji → mode + étape + pilote + **skills exacts** + gate | §3 |
| **Arbitrage** | qui gagne quand deux cerveaux se contredisent | §4 |
| **Fil de session** | protocole ouvrir → agir → fermer | §5 |
| **Contrat de handoff** | ce que chaque cerveau reçoit / rend | §6 |

Tout le reste est **lié, pas recopié** : modes → CLAUDE.md · étapes 0→10 → 📖 PLAYBOOK · gates → [[00_CERVEAU_MERE/05_SHIP GATE]] · détail d'un skill → Skills — carte d'intégration · état vivant → 🗂️ DASHBOARD.

> [!note] Les tables §3 sont lues par une machine
> `_Scripts/route.py` les parse et injecte la ligne qui matche dans le contexte de chaque prompt (hook `UserPromptSubmit`). D'où les balises `<!-- ROUTES:START/END -->` et la **colonne 1 en mots-clés backtickés** : c'est la clé de match. Ajouter une route = ajouter une ligne ici, nulle part ailleurs. Vérifier : `python3 _Scripts/route.py --lint`.

---

## 2. Pré-vol — réfléchir avant d'agir (obligatoire, avant le routage)

> [!danger] Un skill de méthode passe AVANT l'étape, jamais pendant
> Ces skills ne sont pas des exécutants : ils décident *comment* on va travailler. On les invoque avant d'ouvrir le moindre fichier de production. Sauter le pré-vol est le défaut n°1 du chef.

| Ce que la demande est | Skill à invoquer d'abord | Ce qu'il produit |
|---|---|---|
| Construire / refondre quelque chose qui n'existe pas encore (niche, offre, design, script, structure du vault) | `superpowers:brainstorming` | classification (spike/bounded/architectural) + design validé par Raji **avant** écriture |
| « ça marche pas », résultat inattendu, échec silencieux, chiffre qui surprend | `superpowers:systematic-debugging` | hypothèse testée, pas un patch au jugé |
| Design approuvé, exécution en ≥ 3 étapes | `superpowers:writing-plans` puis `superpowers:executing-plans` | plan écrit, étapes cochables, reprise possible après coupure |
| Avant d'annoncer « c'est fait » | `superpowers:verification-before-completion` | preuve d'exécution, pas une déclaration |
| Écrire ou modifier du code dans `_Scripts/` | `superpowers:test-driven-development` | test rouge d'abord — les scripts d'ingest touchent des données non reproductibles |
| Relire un livrable de code | `superpowers:requesting-code-review` · `/code-review` | revue structurée |

**Règle de préséance** : pré-vol (§2) → routage (§3) → gate (§4). Un gate ne rattrape jamais un pré-vol sauté.

---

## 3. Réflexe de routage (à chaque demande de Raji)

1. **Pré-vol** (§2) — la demande appelle-t-elle un skill de méthode ? Si oui, il passe en premier.
2. **Mode** — trois seulement : **OPÉ** (un store avance) · **INTEL** (une connaissance entre ou sort) · **ATELIER** (l'outillage ou le vault lui-même). Ambigu → faire la tâche opé, puis dépôt passif wiki.
3. **Ligne de route** — trouver le signal dans la table du mode ci-dessous. Elle donne l'étape, le pilote, les skills exacts, le gate.
4. **Si OPÉ** — lire `🗂️ DASHBOARD` § Prochaine action avant d'agir (anti-doublon + reprise).
5. **Gates au bon moment** — SHIP GATE pendant les étapes 4-8, jamais seulement à la fin.

> [!info] Lecture d'une table
> Une ligne = une réponse. Colonne 1 = les mots qui déclenchent (clé de match du hook). L'orchestrateur délègue au pilote, il ne produit pas.

<!-- ROUTES:START -->

### 3A. Mode OPÉRATIONNEL — un store avance

| Signal (mots déclencheurs) | Étape | Pilote | Skills exacts | Gate |
|---|---|---|---|---|
| `nouvelle niche` · `on lance` · `je veux vendre` · `anti-doublon` | 0-1 | anti-doublon `🗂️ DASHBOARD`, puis `04_CERVEAU_NICHE_ET_SOURCING` (grille par canal : Meta ≠ Google) | `superpowers:brainstorming` · `keyword-research` · `serp-analysis` · `competitor-analysis` | — |
| `sites de niche` · `chasse aux sites` · `concurrents qui vendent` | 0-1 | `04_CERVEAU_NICHE_ET_SOURCING/Methode — Chasse sites de niche Google Shopping` | `chasse-sites-niche` | niches illicites ou indémontrables écartées dès la recherche |
| `teardown` · `les concurrents` · `leur carousel` · `leur funnel` · `benchmark international` | 1b | `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Teardown concurrents (recette)` | `firecrawl` · `playwright-cli` · MCP `ubersuggest` (`serp_analysis` · `domain_top_countries` · `google_suggestions`) + TrendTrack API | adaptation de structures, jamais contrefaçon (§ 0 de la recette) |
| `le nom` · `la marque` · `le positionnement` · `le ton` · `la voix` | 2a | `02_CERVEAU_CREATION_ET_CONVERSION/marque` → BRIEF § 0 | `marketing-skills:product-marketing-context` · `marketing-skills:marketing-psychology` | aucune promesse dans le nom |
| `le persona` · `c'est qui le client` · `à qui on vend` · `les objections` | 2b | `02_CERVEAU_CREATION_ET_CONVERSION/persona` → BRIEF § 1-3, 5-8 | `marketing-skills:customer-research` · `marketing-skills:marketing-psychology` · `marketing-skills:competitor-profiling` · `keyword-research` | angle et preuve vrais |
| `le prix` · `l'offre` · `la garantie` · `le bundle` · `l'urgence` | 3 | `02_CERVEAU_CREATION_ET_CONVERSION/offres` | `marketing-skills:pricing-strategy` · `marketing-skills:lead-magnets` · `marketing-skills:marketing-psychology` | urgence RÉELLE only |
| `le design` · `le blueprint` · `les sections` · `la maquette` · `les couleurs` | 4 | `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design` | `ui-ux-pro-max:ui-ux-pro-max` · `marketing-skills:page-cro` · `marketing-skills:form-cro` · `marketing-skills:popup-cro` · `web-design-guidelines` | Brand + CRO (intégrés) |
| `décor mural` | 4 | `Niches/luminaires/assets/carrousels/applique-miroir-noire-v2/README.md` | `imagegen` | aucun texte ou claim inventé |
| `image woua` | 4 | `Niches/luminaires/assets/sections/image-woua-v1/README.md` | — | — |
| `la copy` · `le hero` · `la FAQ` · `les textes` · `la fiche produit` | 5 | `02_CERVEAU_CREATION_ET_CONVERSION/copy` | `marketing-skills:copywriting` · `marketing-skills:copy-editing` · `humanizer:humanizer` · `seo-content-writer` | zéro claim inventé |
| `build` · `crée les produits` · `le store` · `le thème` · `liquid` | 6 | `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP)` | `shopify-liquid-themes` · `liquid-theme-a11y` · `shopify-plugin:shopify-liquid` · `playwright-cli` + MCP Shopify (`switch-shop` → `get-shop-info` avant toute écriture) | tous — produits en `DRAFT` |
| `le SEO` · `les meta` · `le schema` · `les balises` · `le maillage` | 7a | `01_CERVEAU_INTENTION_ET_VEILLE` | `claude-seo:seo-ecommerce` · `claude-seo:seo-schema` · `meta-tags-optimizer` · `on-page-seo-auditor` · `marketing-skills:ai-seo` | SEO |
| `GEO` · `AEO` · `aperçus IA` · `AI Overview` · `mode IA` · `référencement IA` | 7a | `01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Regles_Google_IA_Recherche` | `marketing-skills:ai-seo` · `claude-seo:seo-ecommerce` | SEO — la règle Google officielle prime sur toute autre source |
| `merchant center` · `gmc` · `le flux produit` · `produits refusés` | 7b | `01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Merchant_Center_et_Flux_Produit` | `claude-seo:seo-ecommerce` | délai décomposé ET constaté par commande test |
| `publier` · `on publie` · `ship gate` · `c'est prêt` · `go live` | 8 | [[00_CERVEAU_MERE/05_SHIP GATE]] | `superpowers:verification-before-completion` · `playwright-cli` · `claude-seo:seo-visual` · `claude-seo:seo-page` | **les 4, ordre strict — GO de Raji = seul déclencheur** |
| `le lancement` · `les ads` · `le plan 30j` · `les créas` · `meta` · `tiktok` | 9 | `05_CERVEAU_META_ADS` (payant) + `01_CERVEAU_INTENTION_ET_VEILLE` (organique/Google) | `marketing-skills:launch-strategy` · `marketing-skills:paid-ads` · `marketing-skills:ad-creative` · `marketing-skills:analytics-tracking` · `marketing-skills:ab-test-setup` | — |
| `montage mail` · `les mails` · `flows email` · `les flows` · `klaviyo` · `emailing` · `le popup` · `strategie mail` · `strategie de mail` | 9 | `05_CERVEAU_META_ADS/Recette montage flows email Klaviyo` | `marketing-skills:emails` · `marketing-skills:popups` · `marketing-skills:copywriting` · `humanizer:humanizer` | **stores Google (le-sac-chat, luminaires) seulement** : faits vérifiés sur le store, zéro urgence, délai jamais plus court que la page d'expédition · RGPD · activation = OK de Raji |
| `carte avatar` · `carte-avatar` · `sous-avatar` · `sous-avatars` · `avatar principal` · `core avatar` · `marché bouché` · `verbatims` | Meta 0.2 | `05_CERVEAU_META_ADS/📖 PLAYBOOK Meta` étape 0.2 Persona (niche du pipeline : sortie vers le BRIEF § 1-3, 5-8) | `carte-avatar` | méthode du produit lue d'abord (`methode` du brief de campagne) · Early ou Proof Market : les hooks de la carte ne remplacent pas la copie de la preuve · verbatims mot pour mot et sourcés, 5 revérifiés |
| `nadia` · `email meta` · `klaviyo meta` · `flow post-achat` · `sondage post-achat` | 9 | agent `nadia` → `05_CERVEAU_META_ADS/Equipe_Ads/guides/09-NADIA-EMAIL-KLAVIYO` (store Meta, méthode du pack Malocom) | `klaviyo-analyst` · `ecom-klaviyo-email` · `email-marketing-bible` · `copy-email` · `copy-qa-voice` · `compliance-checker` | méthode Meta telle que livrée — PAS les règles mail Google/Olyvor · tout en brouillon, rien envoyé ni activé, aucun code promo créé sans le oui de Raji |
| `ça a converti` · `les analytics` · `les chiffres du store` · `le roas` | 10 | `05_CERVEAU_META_ADS` puis bascule INTEL (3B) | `performance-reporter` · `dataviz` · `rank-tracker` + MCP `run-analytics-query` | — |
| `où en sommes-nous` · `on en est où` · `reprise` | — | `🗂️ DASHBOARD` § Prochaine action | — | — |

### 3B. Mode INTELLIGENCE — une connaissance entre ou sort

Règles complètes du mode : [[wiki/_SCHEMA]]. Catalogue à lire en premier : [[wiki/index]].

| Signal (mots déclencheurs) | Opération | Pilote | Skills exacts | Gate |
|---|---|---|---|---|
| `ingest` · `ingère` · un fichier ou une URL déposés · `raw/` | Ingest (high-touch) | [[wiki/index]] puis [[wiki/_SCHEMA]] § Opérations | `firecrawl` (si URL vivante) | 3-6 claims présentées, **attendre l'OK** — jamais de batch · réconciliation obligatoire avant clôture (`/concept-extract` § Réconciliation) |
| `concept-extract` · `les concepts de` · `extrais les entités` | Concept-extract (couche 2) | `/concept-extract <slug-source>` | — | anti-doublon 3 passes, gate avant écriture |
| `transcris` · `cette vidéo` · une URL vidéo · `skool` | Transcribe | `/ingest-video` · `_Scripts/transcribe.sh` · `_Scripts/skool_pipeline.py` | — | s'arrête à `raw/` — capturer n'est pas ingérer |
| `qu'est-ce qu'on sait sur` · `query` · `on a déjà vu` | Query | [[wiki/index]] | — | citations `(source: [[slug]])` obligatoires · wiki insuffisant = le dire |
| `lint` · `le wiki est à jour` · `des contradictions` | Lint | [[wiki/_SCHEMA]] § Opérations | — | triage seul, **zéro auto-fix** |
| `claude.md est trop long` · `le vault a dérivé` · `hygiène` | Hygiène du noyau | [[wiki/_SCHEMA]] § Opérations | — | accord de Raji obligatoire — le noyau est la constitution |
| `feedback loop` · `retour d'expérience` · `les données du store` | Feedback loop | `raw/` d'abord, wiki ensuite | `performance-reporter` · `dataviz` | — |

### 3C. Mode ATELIER — l'outillage ou le vault lui-même

Ni un store n'avance, ni une connaissance n'entre. Hub : `_Systeme/00_Outillage`.

| Signal (mots déclencheurs) | Pilote | Skills exacts | Gate |
|---|---|---|---|
| `le script` · `le pipeline` · `ça plante` · `l'ingest est bloqué` | `_Scripts/` + `_Systeme/00_Outillage` | `superpowers:systematic-debugging` (diagnostiquer) · `superpowers:test-driven-development` (écrire) · `python-development:python-pro` | jamais de patch avant hypothèse testée |
| `le graph` · `les liens` · `les lobes` · `obsidian` · `une base` | `python3 _Scripts/graph_audit.py` → `_Scripts/delink.py --dry-run` | `obsidian:obsidian-markdown` · `obsidian:obsidian-bases` · `obsidian:obsidian-cli` | discipline de liens (CLAUDE.md § Architecture) |
| `le routage` · `claude.md` · `l'architecture du vault` · `un cerveau` | ce fichier §3 + CLAUDE.md | `superpowers:brainstorming` **obligatoire** | accord explicite de Raji |
| `une permission` · `un hook` · `settings` · `ça me demande l'autorisation` | `.claude/settings.json` | `update-config` | le classifieur refuse par défaut. **Il passe si Raji autorise explicitement dans le tour courant** — jamais sur initiative de l'agent, et l'autorisation ne se reporte pas au tour suivant |
| `souviens-toi` · `la mémoire` · `note ça pour plus tard` | `~/.claude/projects/<vault>/memory/` | `memory-management` | un fait par fichier + pointeur dans `MEMORY.md` |
| `commit` · `checkpoint` · `git` | repo racine = ce vault | `caveman:caveman-commit` | message en anglais, jamais de push non demandé |

### 3D. Mode ÉTUDES — un cours entre ou se révise

Ni un store, ni la connaissance e-commerce, ni l'outillage : les cours de Raji. Hub : `06_ETUDES/00_Cerveau ETUDES`. N'écrit que dans `06_ETUDES/` et `raw/cours/`.

| Signal (mots déclencheurs) | Opération | Pilote | Skills exacts | Gate |
|---|---|---|---|---|
| `mon cours` · `mes notes` · `le prof` · `voici le cours` · `range ce cours` | DÉPÔT | `06_ETUDES/01_Methode` §1 | — (aucun skill : lecture + rédaction fidèle) | matière connue (sinon demander) · brut archivé dans `raw/cours/` AVANT d'écrire · **bruit hors-cours filtré** (conversation privée, brouhaha, meublage — §1.3) · doutes marqués ⚠️ |
| `apprends-moi` · `fais-moi reviser` · `interroge-moi` · `explique-moi le cours` · `qu'est-ce que je revise` | APPRENDRE | `06_ETUDES/01_Methode` §3 + la page du chapitre | — | relire la page d'abord · hors page = « le prof ne l'a pas dit » · contradiction = signaler, ne pas trancher |
| `mon examen` · `mon partiel` · `mon controle` | révision ciblée | `06_ETUDES/02_Journal revisions` | — | priorité aux points faibles du `_index` de la matière |

<!-- ROUTES:END -->

> [!tip] Demande transversale
> Une demande qui touche plusieurs cerveaux (ex. « refais la page produit ») se décompose : l'orchestrateur ordonne persona (source) → offres → design → copy, chacun citant le champ du BRIEF. Jamais un cerveau aval qui réinvente l'amont.

> [!warning] Aucune ligne ne matche
> Ne pas improviser un pilote. Remonter d'un cran : quel **mode** ? puis quel **cerveau** possède ce genre de connaissance (CLAUDE.md § Source de vérité) ? Si la demande crée un besoin récurrent, elle mérite une ligne ici — la proposer à Raji.

---

## 4. Arbitrage — ordre d'autorité

> [!danger] Hiérarchie de décision (du plus fort au plus faible)
> **Brand (confiance) > CRO (convertit) > SEO (trafic) > Perf (vitesse).**
> Même ordre que le [[00_CERVEAU_MERE/05_SHIP GATE]]. Un conflit se tranche toujours par le plus haut.

Cas typiques :

- **CRO veut cacher les frais de port, Brand dit non** → Brand gagne (confiance > conversion).
- **SEO veut bourrer des mots-clés, CRO dit que la page devient illisible** → CRO gagne (SEO sert le trafic, pas au prix de la conversion).
- **Deux cerveaux revendiquent un champ du BRIEF** → celui qui le PRODUIT gagne (persona produit, les autres consomment). Voir §6.

Un livrable qui n'a pas passé son gate ne remonte pas d'un cran. L'orchestrateur bloque, ne négocie pas le veto.

---

## 5. Protocole de fil de session

> [!example] Ouvrir → Agir → Fermer (à chaque session opérationnelle)
> **Ouvrir** — lire 🚀 START HERE si perdu, sinon direct 🗂️ DASHBOARD § Prochaine action + 📜 Journal sessions (dernière entrée).
> **Agir** — router (§2-3), déléguer, poser les gates, produire l'artefact dans `Niches/<niche>/`.
> **Fermer** — MAJ frontmatter de `Niches/<niche>/_index.md` (statut + étape suivante) → la 🗂️ DASHBOARD se rafraîchit seule (Base) · append 📜 Journal sessions · **git checkpoint** (repo racine = ce vault).

> [!warning] Une seule source de vérité pour l'état
> Le statut d'une niche vit dans le **frontmatter de son `_index.md`**, lu par la Base [[Niches/Niches.base|Niches.base]]. Ne jamais re-saisir le statut à la main dans une table markdown : c'est la Base qui l'affiche. Modifier l'état = modifier le frontmatter.

---

## 6. Contrat de handoff (ce que chaque cerveau reçoit / rend)

| Cerveau | Reçoit | Rend | Écrit dans |
|---|---|---|---|
| persona | niche validée anti-doublon | BRIEF rempli (sauf offre) + teardowns | `Niches/<niche>/BRIEF NICHE.md` |
| offres | BRIEF (prix psycho) | section `offre` du BRIEF | même BRIEF |
| design | BRIEF (`direction_art`, `angle`, objections) | Blueprint + tokens instanciés | `Niches/<niche>/` + Blueprint store (template) |
| copy | BRIEF (`vocabulaire`, `awareness`) + Blueprint | tous les textes | `Niches/<niche>/Copy.md` |
| marketing | BRIEF (`ou_il_traine`, `angle`) + store live | plan 30j + créas + mesure | `Niches/<niche>/` + Plan lancement (template) |

> [!note] Règle de traçabilité
> Chaque livrable **cite le champ du BRIEF qu'il applique**. Champ manquant ou vide → on remonte à persona, on ne bricole pas dans le cerveau aval.

---

## 7. Skills — propres vs partagés

L'orchestrateur choisit le skill via Skills — carte d'intégration. Deux natures :

- **Skills propres** à un cerveau (ex. `ui-ux-pro-max` → design uniquement).
- **Skills partagés** entre cerveaux (ex. `marketing-skills:marketing-psychology` → persona + offres + copy). Pour un partagé, l'orchestrateur passe le **contexte du cerveau appelant** (le champ du BRIEF concerné), pas un contexte générique.

Détail de la répartition : Skills — carte d'intégration § skills partagés.

---

## 8. Anti-patterns du chef

- **Sauter le pré-vol** (§2). Se jeter sur un fichier de production parce que la demande « a l'air simple ». C'est le défaut le plus coûteux : un design non validé se découvre après l'écriture, pas avant.
- **Router à l'instinct alors qu'une ligne existe.** Les tables §3 sont la liste blanche. Improviser un pilote produit un livrable qui ne cite aucun champ du BRIEF.
- **Faire le travail d'un exécutant.** L'orchestrateur ne rédige pas de copy, ne dessine pas : il délègue et valide contre le BRIEF + gate.
- **Réciter au lieu de lier.** Copier le pipeline/gates ici = dette. Toujours un wikilink.
- **Sauter 🗂️ DASHBOARD à l'ouverture.** Risque de doublon de niche ou de reprise à la mauvaise étape.
- **Laisser un gate à la fin.** CRO se pose pendant la construction (étapes 2-7), pas seulement au SHIP GATE.
- **Re-saisir l'état à la main.** L'état = frontmatter `_index.md`, la Base l'affiche. Double saisie = désync garantie.
