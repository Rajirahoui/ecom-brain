---
type: cerveau
title: Cerveau META ADS — créer la demande par interruption
cerveau: META
updated: 2026-12-01
tags: [meta-ads, paid-social, creative, interruption, qamar-v2]
aliases:
  - META
  - Cerveau 05
---

# 📢 Cerveau META ADS

> **Mission** — créer la demande là où elle n'existe pas encore. Sur Meta, personne ne cherche le produit : le fil défile, et c'est la créa qui arrête le pouce. Ce cerveau trouve le produit, monte la boutique de testing, produit les créas, structure le testing, décide quand couper et quand monter.
> **Depuis le 2026-11-10, ce cerveau est l'ancien vault « Obsidian Meta »**, fusionné ici à la demande de Raji. Méthode en vigueur : **formation Qamar Ecom v2** (la v1 reste la référence pour ce que la v2 ne couvre pas). L'ancien contenu du 05 est archivé, rien n'est supprimé.

---

## 1. Où aller

| Je veux… | Fichier |
|---|---|
| savoir par où commencer | [[05_CERVEAU_META_ADS/🚀 START HERE Meta]] |
| la méthode, étape par étape (recherche produit, analyse de marché, persona, boutique de testing, offre, warm-up du compte, créas, testing, lecture des KPI, scaling) | [[05_CERVEAU_META_ADS/📖 PLAYBOOK Meta]] |
| l'état courant et la prochaine action | [[05_CERVEAU_META_ADS/🗂️ DASHBOARD Meta]] |
| l'historique des sessions Meta | [[05_CERVEAU_META_ADS/📜 Journal Meta]] |
| les règles complètes, dont le schéma du wiki Meta (ingest, query, lint) | [[05_CERVEAU_META_ADS/Règles du cerveau Meta]] |
| les constantes du compte pub | [[05_CERVEAU_META_ADS/_Ressources/Constantes compte]] |
| monter une boutique de testing | [[05_CERVEAU_META_ADS/_Ressources/Checklist - Création boutique testing]] |
| la connaissance Meta accumulée (concepts, outils, sources Qamar) | [[05_CERVEAU_META_ADS/wiki/index]] |

Les autres dossiers du cerveau :

- `_Ressources/` — recettes et setups : recherche produit (Q4, fichier pour les coachs), vérification d'un concurrent, production et montage des créas, visuels Photoshop, flows Klaviyo (méthode Qamar), transcription de la formation v2, compte et accès, Launcher Meta Ads (prompt de Malocom, rangé, pas construit : [[05_CERVEAU_META_ADS/_Ressources/Recette - Launcher Meta Ads]]).
- `_Templates/` — brief campagne, brief créa, analyse concurrent.
- `Campagnes/` — un dossier par produit (Kit compression voyage, créas Rhona) et `Campagnes/_Recherche-produit/` : catalogues TrendTrack, validations Meta, recherche Early Market en continu et ses outils (`_outils-early/`). **Avant toute recherche TrendTrack** : lire [[05_CERVEAU_META_ADS/Campagnes/_Recherche-produit/_outils-early/TT-v3-filtres-reference]] (chaque filtre de l'écran = son paramètre API, niches v3 dans `tt-v3-niches.json`).
- `Equipe_Ads/` — l'équipe créas en agents (rapatriée de `~/AgentsAds` le 2026-11-14, pour exister aussi sur le PC Windows) : **omar** (prompts et contrôle PASS / CORRIGER), **hamid** (statics), **ziad** (vidéos, Grok Imagine 1.5 via Kie), **yassine** (page produit Shopify), **nadia** (email et rétention Klaviyo, tout en brouillon — pack de Malocom du 2026-11-20 : [[05_CERVEAU_META_ADS/Equipe_Ads/guides/09-NADIA-EMAIL-KLAVIYO]]). On les appelle par leur prénom. Sites de référence pour le montage vidéo et le design de pages (ziad, yassine) : [[05_CERVEAU_META_ADS/Equipe_Ads/guides/10-SITES-MONTAGE-ET-DESIGN]]. Agents dans `.claude/agents/`, skills dans `.claude/skills/`. Règles : [[05_CERVEAU_META_ADS/Equipe_Ads/REGLES-MAISON]] · nommage : [[05_CERVEAU_META_ADS/Equipe_Ads/08-NAMING]] · mode d'emploi : [[05_CERVEAU_META_ADS/Equipe_Ads/guides/04-UTILISER-LES-AGENTS]] · modèles IA : [[05_CERVEAU_META_ADS/Equipe_Ads/guides/05-IA-GENERATIVES]]. Toute génération Kie est payante : devis (`--dry-run`) et oui de Raji avant.
- `raw/` — transcriptions Qamar v1 (`raw/formation-qamar-ecom/`) et v2 (`raw/formation-qamar-ecom-v2/`). Immuable.
- `_Scripts/qamar-v2/` — transcription de la formation v2.
- `_Archives/` — PLAYBOOK v1, checklist v1, ancien AGENTS.md, et l'ancien contenu du 05 (§ 6).

## 2. Deux usages

1. **La méthode Qamar complète** (cas par défaut) : recherche produit TrendTrack, analyse de marché, boutique de testing, créas, testing, scaling. Le [[05_CERVEAU_META_ADS/📖 PLAYBOOK Meta]] pilote.
2. **Le lancement payant d'un store Ecom Brain** (étape 9 du pipeline) : on applique les étapes créas, testing et scaling du PLAYBOOK Meta, **après le GO du SHIP GATE** (aucun euro sur un store sans GO, règle inchangée). Le BRIEF NICHE de la niche fournit l'angle, le vocabulaire et l'offre.

## 3. Règles du cerveau

Reprises de l'ex-CLAUDE.md d'Obsidian Meta. Le détail est dans [[05_CERVEAU_META_ADS/Règles du cerveau Meta]].

- **💸 GATE BUDGET** — aucune dépense (lancement, hausse de budget, duplication d'ad set) sans OK explicite de Raji **avec le montant**. Tout se crée en PAUSE ou en brouillon, Raji active lui-même.
- **📚 Qamar v2 > v1** — sur tout sujet que la v2 traite, c'est elle qui fait foi. Une règle v1 contredite est marquée « remplacée par la v2 », jamais effacée. Les données opérationnelles (Campagnes, recherches, DASHBOARD, Journal) ne sont jamais réécrites après coup.
- **⚖️ Politiques Meta et droit FR/UE** — pas de faux avis, de faux avant/après, de claims santé, de prix barré fictif ni de fausse urgence. Risque : rejet des pubs, compte pub restreint. Les points où la v2 pose un risque sont marqués ⚖️ dans le PLAYBOOK : Raji tranche.
- **Mesure d'abord** — pixel et CAPI vérifiés avant le premier euro, ROAS break-even calculé par produit.
- **🧭 Navigateur** — toute tâche navigateur de ce cerveau passe par le serveur MCP `playwright-meta` (profil Chrome dédié `pw-meta-profile`), jamais par un autre serveur Playwright.
- **Gate halal supprimé** (décision de Raji, 2026-07-29). Ne pas le réintroduire sans demande explicite.
- **Recherche Early Market en continu** — elle tourne sur le PC Windows. Son prompt : `Campagnes/_Recherche-produit/_outils-early/cron-recherche-early.txt`, avec des chemins relatifs à la racine d'Ecom Brain. C'est une tâche opérationnelle : pas de pré-vol de méthode à chaque passage.
- **Wiki Meta** — il garde son propre schéma et vit dans le 05 (`wiki/`). Il n'est pas encore fusionné avec le wiki racine : 7 sources Qamar existent dans les deux, en versions différentes.
- **Deux PC** — Ecom Brain se synchronise par GitHub entre le Mac et le PC Windows. Fonctionnement et mise en route : `_Systeme/Synchro multi-PC (GitHub)`.

## 4. Rétention (rattachée par adjacence)

Le vault n'a pas de cerveau rétention : la base que la publicité a payée se monétise ici.

| Fichier | Ce qu'il possède |
|---|---|
| [[05_CERVEAU_META_ADS/Retention_Email_et_SMS]] | flows panier abandonné et post-achat, SMS, cadre RGPD, condition de graduation en cerveau à part |
| [[05_CERVEAU_META_ADS/Equipe_Ads/guides/09-NADIA-EMAIL-KLAVIYO]] | **email d'un store Meta** : l'agent nadia et ses skills (pack de Malocom, 2026-11-20), méthode Meta telle que livrée |
| [[05_CERVEAU_META_ADS/Recette montage flows email Klaviyo]] | **stores Google seulement** (époque Google Ads) : le montage rejoué d'Olyvor (compte, domaine d'envoi, 3 flows, popup, 9 mails, pièges de l'API). **Utilisée par le-sac-chat et luminaires.** Ses règles (zéro urgence, aucun délai dans les mails) ne s'appliquent pas à un store Meta |

## 5. Skills

| Skill (nom exact) | Quand |
|---|---|
| `carte-avatar` | carte avatar d'un produit (PLAYBOOK Meta, étape 0.2 Persona) : verbatims sourcés, sous-avatars, sous-avatars libres d'un marché bouché. Outil de l'Angle Switch ; en Early ou Proof Market, il nourrit la page, pas les créas. SOP de Samy Carter (Qamar) |
| `marketing-skills:paid-ads` | structure de testing, budgets, logique d'achat média |
| `marketing-skills:ad-creative` | déclinaisons d'un angle, variantes de hooks |
| `marketing-skills:ab-test-setup` | une variable, une durée, un seuil décidés d'avance |
| `marketing-skills:analytics-tracking` | pixel, CAPI, événements, UTM, commande test (bloquant avant le premier euro) |
| `marketing-skills:launch-strategy` | séquencement d'un lancement de store Ecom Brain |

Dispatch, arbitrage entre cerveaux et fil de session appartiennent à [[00_CERVEAU_MERE/00_Orchestrateur]].

## 6. Archive de l'ancien cerveau 05

`_Archives/Ancien cerveau 05 (2026-11-10)/` garde la méthode d'avant la fusion : ancien hub (dont l'opposition interruption/intention et le filtre politiques), plan de lancement 30 jours (`marketing`), gabarit de plan de lancement, structures de campagne, règles de scaling, funnel créatif, hooks et angles, briefs UGC. Consultable, plus en vigueur.

## Passage de relais

Le pipeline est un **cycle** : la boucle de feedback referme le wiki sur la niche suivante. Ce cerveau n'est ni le premier ni le dernier.

| | Cerveau | Ce qui transite |
|---|---|---|
| **← recoit de** | [[01_CERVEAU_INTENTION_ET_VEILLE/00_Cerveau INTENTION|Cerveau INTENTION]] | store live valide SEO, mesure installee et verifiee par commande test |
| **→ transmet a** | [[wiki/index|Wiki]] | donnees reelles de lancement : analytics, offres qui convertissent, creas qui accrochent (etape 10) |

Un relais ne se court-circuite pas : si l'entree manque, la demande remonte au cerveau amont via [[00_CERVEAU_MERE/00_Orchestrateur]], elle ne se comble pas au jugé.
