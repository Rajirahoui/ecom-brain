---
description: Extrait les concepts/entités d'une page source, résout contre l'existant (anti-doublon), relie, trace la provenance
argument-hint: <slug-source> [--dry-run]
allowed-tools: Bash(grep:*), Bash(ls:*), Bash(git add:*), Bash(git commit:*), Read, Write, Edit, Glob, Grep
---

Mode **INTELLIGENCE**, couche 2. Recette de référence complète : `_Systeme/Recette Knowledge Brain.md` — la lire si un point n'est pas clair ici, ne pas improviser le schéma. Phase actuelle : **1** (lexical + jugement Claude, pas de vector DB).

Cible : $ARGUMENTS (slug ou nom partiel d'une page `wiki/sources/`)

## Étape 1 — Charger la source

Trouver et lire en entier `wiki/sources/<...slug...>.md`. Si introuvable ou ambigu (plusieurs matches), lister les candidats et demander lequel. Extraire la section `## Claims`.

## Étape 2 — Filtrer (qualité > quantité)

Pour chaque claim, lister les candidats `→ concepts: [[...]]`. Garder seulement ceux qui passent le test : *une 2e source parlerait probablement aussi de ça* — pas un détail jetable, pas un nom de campagne ponctuelle, pas un chiffre isolé sans le concept qu'il illustre. Étiqueter chaque candidat rejeté `[IGNORÉ]` avec la raison en une ligne (pour le rapport, pas pour écriture).

## Étape 3 — Classer

Pour chaque candidat retenu : `concept` (idée précise et durable) vs `entity` (société/marque/outil/plateforme/personne/régulateur) vs déjà couvert par un `topic` existant. En cas de doute, relire `wiki/_gabarits/Concept (template).md` et `wiki/_gabarits/Entity (template).md` § exemples.

## Étape 4 — Résolution anti-doublon (3 passes, jamais silencieux)

1. **Lexical** : `grep -ril` sur `title:` et `aliases:` dans `wiki/concepts/` et `wiki/entities/` — match exact/quasi-exact (casse, accents, singulier/pluriel) → même page.
2. **Jugement** : pas de match lexical → lire les titres+aliases de toutes les pages `wiki/concepts/*.md` et `wiki/entities/*.md` existantes, raisonner si le candidat est un synonyme d'une page existante sous un autre nom. Si oui → enrichir + ajouter l'alias.
3. **Zone grise** (proche mais distinct) → nouvelle page + relation proposée vers la page proche, jamais de fusion forcée.

Chaque décision (`NOUVEAU` / `ENRICHIT` / `LIÉ`) doit apparaître dans le rapport avec sa raison en une ligne.

## Étape 4bis — `cerveaux:`

Pour chaque candidat retenu, déduire quel(s) cerveau(x) (`MERE`/`INTENTION`/`CREATION`/`TECHNIQUE`/`NICHE`/`META`) consommeraient cette connaissance — d'après le contenu de la claim (pricing → `CREATION`, hook publicitaire → `META`, pattern de conversion visuelle → `TECHNIQUE`, vocabulaire/douleur client → `CREATION`, mot-clé/SERP → `INTENTION`, critère de validation produit → `NICHE`, contrainte valable sur toutes les niches → `MERE`). Vide si vraiment général (aucun cerveau spécifique). Ne pas cocher tous les cerveaux par défaut — ça viderait le filtre de son utilité.

## Étape 5 — Relations

Proposer des relations seulement si la claim ou le contexte les affirme réellement (liste fermée : `dépend_de`, `utilise`, `permet`, `contredit`, `complète`). Ne jamais inventer une relation pour enrichir le graph artificiellement.

## Étape 5bis — Réconciliation (obligatoire — un ingest n'est pas terminé sans elle)

Pour chaque candidat retenu, répondre : **est-ce que ça change ce qu'un cerveau DÉCIDE ?**

- non → le concept reste classé comme à l'étape 4bis, rien de plus.
- oui → classer la ligne (candidat, cerveau que `cerveaux:` désigne, issue) dans la file de réconciliation — **en mémoire, pour le rapport de l'étape 6** ; rien n'est écrit sur disque à cette étape. Une des quatre issues : `confirme` · `précise` · `contredit` · `ajoute`.

Le wiki dit ce qu'une source **affirme**. Le cerveau dit ce que le vault **décide**, daté, en citant le chemin `wiki/…` en code inline — **jamais** en `[[wikilink]]`, ce qui recoudrait les deux lobes du graph (discipline de liens, `CLAUDE.md`).

Un cas `contredit` ne se tranche **jamais** ici : il remonte à Raji, groupé avec les autres arbitrages en attente — jamais tranché au fil de l'eau par l'agent.

Cette file entre dans le rapport de l'étape 6. Détail du mécanisme : `docs/superpowers/specs/2026-08-15-arc-retour-wiki-cerveaux-design.md` § 5a.

## Étape 6 — GATE (toujours, avant toute écriture)

Afficher le rapport complet (format exact : `_Systeme/Recette Knowledge Brain.md` § `/concept-extract`) : concepts/entités NOUVEAU/ENRICHIT/LIÉ/IGNORÉ, relations proposées, contradictions détectées, file de réconciliation (cerveaux impactés, cas `contredit` en attente d'arbitrage), hook opérationnel contextuel (selon `knowledge_domain` — ne pas forcer un hook e-commerce sur du contenu technique/général).

- Si `--dry-run` : s'arrêter ici. Ne rien écrire, ne rien demander de plus.
- Sinon : **attendre l'OK explicite de Raji** avant l'étape 7.

## Étape 7 — Écriture (après OK seulement, jamais en `--dry-run`)

1. Nouvelles pages : depuis `wiki/_gabarits/Concept (template).md` / `Entity (template).md` / `Topic (template).md` (topic seulement si vraiment une nouvelle grande catégorie — rare).
2. Pages enrichies : ajouter aux sections `## Chiffres` / `## Contradictions / points de vue` / `## Sources` / `## Concepts liés` — **ne jamais écraser une ligne existante**, seulement ajouter. Mettre à jour `updated:` en frontmatter. Ajouter un alias si un synonyme a été résolu à l'étape 4.2.
3. Provenance : chaque ligne ajoutée porte `(source: [[slug-source]] @HH:MM:SS)` + le label `cited`/`asserted`/`speculation` recopié **tel quel** depuis la claim d'origine (jamais réévalué à la hausse).
4. Si la claim source utilise un synonyme du nom canonique, corriger le lien dans `wiki/sources/<slug>.md` en `[[Canonique|Libellé original]]` — jamais laisser un lien orphelin vers un synonyme qui a déjà une page.
5. `relations:` en frontmatter (dédupliquer — ne pas rajouter une relation déjà présente).
6. `wiki/index.md` — sections Concepts/Entities (+ Topics si créé), une ligne par page, MAJ récente en premier.
7. `wiki/log.md` — append `## [YYYY-MM-DD] ingest | concept-extract:<slug> | <N nouveaux, M enrichis, K relations>`.
8. Fiche de réconciliation (si la file classée à l'étape 5bis n'est pas vide) : écrire chaque ligne à `docs/superpowers/reconciliation/<AAAA-MM-JJ>-<NN>-<CERVEAU>.md` (`NN` = numéro du cerveau source, ex. `01_CERVEAU_INTENTION...` → `01`) — créer le fichier s'il n'existe pas encore pour ce cerveau et cette date, sinon append une ligne à son tableau.
9. Git checkpoint.

Ne rien modifier hors `wiki/` (jamais `raw/`, jamais `Niches/` sans demande explicite même si un hook opé est identifié — le signaler seulement). Exception unique : la fiche de réconciliation (point 8 ci-dessus), seul écrit autorisé hors `wiki/` pendant un ingest — elle n'écrit **jamais** dans un cerveau. La promotion effective d'une ligne `confirme`/`précise`/`ajoute` vers un fichier de cerveau, et l'arbitrage d'une ligne `contredit`, sont un travail séparé qui suit l'OK de Raji, jamais fait par `/concept-extract` lui-même.
