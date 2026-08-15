# Benchmark structurel des tops sites — design

**Date :** 2026-08-15 · **Mode :** INTELLIGENCE (capture) + OPÉRATIONNEL (consommation) · **Statut :** validé par Raji, prêt pour le plan d'exécution

Sous-système **#1** de deux. Le **#2** (`2026-08-15-compilateur-theme-design.md`) consomme sa sortie. #1 se construit d'abord.

## 1. Problème

Le cerveau 03 produit aujourd'hui la structure d'un store à partir d'un squelette **générique** : `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design.md` §3.d fixe un ordre CRO en 8 sections pour toute page produit, §3.e une home en 5 sections, identiques quelle que soit la niche. Chaque section est justifiée par un champ du BRIEF, jamais par ce que le marché fait réellement.

Le crochet existe déjà et n'est pas rempli. `design.md` §2 liste un input :

> Mémoire wiki — `grep -l 'cerveaux:.*TECHNIQUE' wiki/concepts/*.md wiki/entities/*.md` — patterns CRO/layout déjà validés (quelle section convertit, quel ordre), anti-références confirmées

Mesure au 2026-08-15 : `wiki/concepts` = 43 pages, `wiki/entities` = 15, `wiki/syntheses` = **inexistant**, teardowns de stores = **0**. Le grep du §2 ne remonte rien d'exploitable sur la structure. Le cerveau 03 lit un input vide et retombe sur son squelette.

Conséquence : chaque store sort structuré comme n'importe quel store, et rien n'apprend d'une niche à la suivante.

## 2. Décisions d'axe

Quatre arbitrages posés par Raji, dans l'ordre où ils ont été pris. Chacun a un coût assumé, écrit ici pour qu'il ne soit pas redécouvert plus tard.

### 2.1 L'indexation est **par niche**, strictement

Une fiche de structure par niche, construite depuis les tops sites de **cette** niche. Pas d'archétype transversal.

Coût assumé : rien n'est exploitable tant que la niche visée n'a pas été teardownée. La capture devient donc un travail obligatoire en tête de **chaque** niche, avant l'étape 4.

### 2.2 Le benchmark est un **gate bloquant** de l'étape 4

Pas de `Niches/<niche>/Blueprint store.md` tant que la fiche de structure de la niche n'existe pas et n'est pas validée.

Cohérent avec le reste du vault : SHIP GATE, gate HALAL et anti-doublon sont tous bloquants. Un input « conseillé » serait sauté par toute session pressée, et la machinerie aurait été construite pour rien.

### 2.3 Quorum : plancher n≥5, cible 8-12, sans plafond

| Paramètre | Valeur |
|---|---|
| Plancher qui débloque l'étape 4 | **n ≥ 5**, dont **≥ 3 FR/EU**, dont **≥ 3 teardowns complets** |
| Cible | 8-12 sites, **sans plafond** |
| Ratio géo | **≥ 60 % FR/EU** à tout n |
| Règle d'arrêt | **saturation** — 3 sites consécutifs sans aucun pattern nouveau |

Plus il y a de concurrents analysés, mieux c'est (décision Raji). Le plafond dur initialement proposé sur les anglophones (≤ 2) a été remplacé par un ratio, qui protège la pertinence FR sans brider le volume.

### 2.4 Périmètre géo : FR/EU + références US/UK

Le marché cible est FR/EU. Les tops FR portent les codes de confiance locaux (mentions légales, délais, modes de paiement, réassurance). Mais le niveau structurel FR d'une niche est souvent faible : les best-in-class anglophones de la même niche servent de **plafond de qualité**.

Règle de non-contamination : un pattern observé **uniquement** hors FR/EU ne peut pas compter comme « répété dans la niche FR ». Il entre au verdict `à adapter`, jamais `à copier`.

## 3. Domicile des artefacts

`CLAUDE.md` § Source de vérité tranche déjà : *« Intelligence cumulative (personas construits, teardowns concurrents, offres gagnantes, swipe copy, fournisseurs, patterns CRO) → `wiki/`, PAS les cerveaux »*. Le cerveau 03 **consomme** la connaissance, il ne la stocke pas.

| Artefact | Chemin | Type |
|---|---|---|
| Capture brute d'une page | `raw/web/YYYY-MM-DD-<store>-<page>.md` | immuable, lecture seule |
| Teardown d'un site | `wiki/sources/YYYY-MM-DD-<store>-teardown.md` | `type: source` |
| Le store lui-même | `wiki/entities/<store>.md` | `type: entity` |
| **Fiche de structure de niche** | `wiki/syntheses/structure-niche-<slug>.md` | `type: synthesis` |

`wiki/syntheses/` est déclaré au layout de `wiki/_SCHEMA.md` et n'a jamais été peuplé. Ce sous-système l'active.

Homonymie `raw/web/<slug>` ↔ `wiki/sources/<slug>` : c'est la collision voulue et documentée du `_SCHEMA` (encadré warning). Toute référence à l'un ou l'autre s'écrit en chemin complet. `graph_audit.py` doit continuer à compter exactement autant de collisions que de pages `sources/`.

## 4. Deux profondeurs de capture

Sans cette distinction, 12 sites × 3 pages en analyse complète est ingérable, et le quorum ne sera pas tenu.

| Profondeur | Périmètre observé | Rôle |
|---|---|---|
| **Léger** (défaut) | PDP + home, **ordre des sections à 375 px uniquement** | tout le volume — compte dans `n` |
| **Complet** | + collection, nav, footer, blocs signature détaillés, structure d'offre | les 3-4 meilleurs de la niche |

Règle de comptage : **un pattern ne se compte que sur un champ observable par le teardown léger.** Un signal qui n'apparaît que dans les complets (contenu d'un bloc signature, mécanique d'offre) est reporté en prose, sans fréquence.

Les ≥ 3 teardowns complets du plancher sont les mêmes 3 sites FR/EU du plancher géo — un seul jeu, pas deux exigences cumulées.

## 5. La fiche de structure de niche

### 5.1 Frontmatter

```yaml
---
type: synthesis
title: Structure de référence — <niche>
niche: <slug>
created: YYYY-MM-DD
updated: YYYY-MM-DD
n_sites: 9
dont_fr_eu: 6
dont_complets: 4
last_recompute: YYYY-MM-DD
saturation: false
tags: [structure, teardown, cro, <niche>]
cerveaux: [TECHNIQUE]
topics: []
sources: ["[[wiki/sources/...-teardown]]", ...]
---
```

`topics:` est renseigné selon la liste fermée de `2026-08-15-wiki-topics-design.md` — une page porte exactement un topic.

### 5.2 Corps

| Section de la fiche | Contenu |
|---|---|
| Sites teardownés | table : nom, URL, marché, profondeur, date |
| **PDP — structure répétée** | l'ordre des sections. C'est le livrable principal. |
| **Home — structure répétée** | idem |
| Collection | structure, présence/absence d'intro texte |
| Navigation et footer | profondeur de menu, entrées, réassurance footer |
| **Blocs signature de la niche** | ce que ces sites ont et que le squelette générique n'a pas — guide des tailles, calculateur, comparatif matières, table de compatibilité… |
| **Ce qu'aucun ne fait** | l'absence unanime est un signal, pas un oubli |
| Journal de recompute | date, n avant/après, verdicts basculés |

### 5.3 Les trois colonnes obligatoires

Chaque ligne des tables de structure porte :

| Colonne | Valeurs | Rôle |
|---|---|---|
| `fréquence` | `7/9 (78 %)` — brut **et** pourcentage | seuil de descente au blueprint |
| `provenance` | `FR/EU` · `US/UK` · `les deux` | applique la règle §2.4 |
| `verdict` | `à copier` · `à adapter` · **`interdit`** | filtre HALAL et transférabilité |

### 5.4 Seuils de fréquence

Proportionnels, puisque `n` bouge :

| Fréquence | Statut | Effet à l'étape 4 |
|---|---|---|
| **≥ 60 %** | pattern | descend au blueprint **par défaut** |
| 30-60 % | variante | optionnelle, à justifier si retenue |
| < 30 % | bruit | ignoré |

### 5.5 Deux garde-fous non négociables

1. **Un pattern à 100 % mais dark reste `interdit`.** Fausse rareté, faux compteur, faux avis, confirmshaming, cases pré-cochées : on **documente** ce que le marché fait, on ne le copie jamais. Le gate HALAL (`00_CERVEAU_MERE/04_Conformité HALAL`) garde son veto absolu, et il s'exerce ici à l'écriture de la fiche, pas seulement au SHIP GATE.
2. **Un pattern `US/UK` seul ne peut pas être `à copier`.** Il entre `à adapter`, et l'adaptation doit être écrite.

## 6. L'opération `teardown`

Huitième opération du mode INTELLIGENCE, ajoutée à `wiki/_SCHEMA.md` § Opérations. Même forme que `ingest` et `concept-extract` : gate avant écriture, jamais de batch sans OK.

### 6.1 Entrées

- La niche et son BRIEF §8 (concurrents), déjà rempli par le cerveau 04 à l'étape 1.
- Les tops rankers organiques sur les mots-clés money du BRIEF §6.

**Aucune machinerie de découverte nouvelle.** Le cerveau 04 (`04_CERVEAU_NICHE_ET_SOURCING`) et le cerveau 01 collectent déjà les concurrents ; on lit leur sortie.

### 6.2 Deux modes

| Mode | Effet |
|---|---|
| Création | premier passage sur une niche : capture, teardowns, écriture de la fiche |
| **Ajout + recompute** | ajoute un ou plusieurs sites, **recalcule toutes les fréquences**, rebascule les verdicts qui changent de seuil, met à jour `n_sites` / `last_recompute`, journalise dans la fiche |

Le mode ajout est ce qui rend la fiche **vivante**. Effet secondaire souhaitable : un pattern qui passe sous 60 % après de nouveaux teardowns se dégrade tout seul en variante, sans intervention.

### 6.3 Séquence

1. Établir la liste des sites (BRIEF §8 + tops rankers), vérifier le ratio géo.
2. Capturer chaque page dans `raw/web/` — `firecrawl-scrape` pour le contenu, `playwright-cli` pour le rendu réel **à 375 px** (l'ordre des sections mobile diffère du desktop, et c'est l'ordre mobile qui nous intéresse : `design.md` §3.b, mobile-first).
3. Écrire un teardown par site dans `wiki/sources/`, `## Claims` = sections observées dans l'ordre, label de confiance `cited` (c'est de l'observation directe).
4. Créer/mettre à jour `wiki/entities/<store>.md`.
5. Agréger : fréquences, provenances, verdicts.
6. **Gate — présenter à Raji** : structure PDP et home proposées, blocs signature retenus, patterns marqués `interdit` avec la raison. Attendre l'OK.
7. Écrire `wiki/syntheses/structure-niche-<slug>.md`, mettre à jour `wiki/index.md`, append `wiki/log.md` (`## [date] teardown | <niche> | n=9, 4 patterns PDP, 2 interdits`).
8. Git checkpoint (règle `_SCHEMA` § Règles).

### 6.4 Cas « la niche ne fournit pas 3 sites FR/EU sérieux »

Ce n'est **pas** un blocage du design, et ce n'est pas un motif de bypass. C'est un verdict sur la niche : elle n'a pas de concurrence structurée, donc soit le marché n'existe pas, soit on n'a pas su le chercher.

Traitement : retour au cerveau 04, concepts `Validation de niche` et `Règle de coupe` (`wiki/concepts/`). Pas de « on fera avec 2 ».

## 7. Consommation à l'étape 4

### 7.1 Nouveau §3.a-bis de `design.md` — « Structure de référence »

Placé **avant** §3.c (architecture pages) : on lit le marché avant de dessiner.

Contenu : charger `wiki/syntheses/structure-niche-<slug>.md`, en extraire l'ordre PDP, l'ordre home, les blocs signature `≥ 60 %`, et la liste des patterns `interdit` (qui deviennent des anti-références au même titre que celles du BRIEF §7).

### 7.2 Le §3.d cesse d'être « l'ordre »

Aujourd'hui : *« Ordre fixe, chaque position justifiée »*, 8 sections.
Demain : **plancher CRO et fallback**. L'ordre effectif vient de la fiche de niche.

Le §3.d garde donc son autorité sur ce qui est **obligatoire** (above-the-fold mobile complet, objections traitées, cross-sell jamais avant la garantie) mais plus sur l'**ordre exact**.

### 7.3 Ordre d'autorité

**HALAL > BRIEF > structure de référence.**

- Un pattern à 100 % sans champ du BRIEF pour le justifier **ne passe pas**. La règle d'or de `design.md` §1 (« une section sans justification saute ») reste intacte : le marché propose, le BRIEF dispose.
- Un pattern `interdit` ne descend jamais, quelle que soit sa fréquence.

### 7.4 Le Blueprint trace la provenance

`03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Blueprint store (template).md` :

- nouveau **§0 « Structure de référence appliquée »** : la fiche source, son `n`, et la liste des **deltas** — chaque écart au marché doit être écrit et motivé.
- nouvelle colonne `source_structure:` à côté de `brief_applique:` dans §3 et §4. Valeurs : `fiche-niche 7/9 (78 %)` ou `BRIEF seul`.

Ces deux champs sont ce que le sous-système #2 lira pour compiler.

### 7.5 Discipline de liens

Les fiches `syntheses/` lient entre elles et `wiki/index`. Le cerveau 03 **ne les wikilinke pas** — règle 4 de `CLAUDE.md` § Discipline de liens (jamais de lien vers un fichier d'un autre lobe). Il les cite en chemin complet en code inline et les charge par `grep`, exactement comme son §2 le fait déjà pour la mémoire wiki.

Vérification après implémentation : `python3 _Scripts/graph_audit.py` — aucune arête nouvelle entre le lobe 03 et le lobe wiki.

## 8. Fichiers

### Nouveaux

| Fichier | Rôle |
|---|---|
| `wiki/_gabarits/Teardown structurel (template).md` | gabarit d'une page `sources/` de teardown |
| `wiki/_gabarits/Structure de niche (template).md` | gabarit de la fiche `syntheses/` |
| `.claude/skills/teardown/SKILL.md` | l'opération, sur le modèle de `ingest-video` et `concept-extract` |

### Modifiés

| Fichier | Modification |
|---|---|
| `wiki/_SCHEMA.md` | 8e opération `teardown` ; `syntheses/` activé ; gabarits listés |
| `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design.md` | §2 (input fiche), §3.a-bis (nouveau), §3.d (recadré en plancher), §4 (skills), §6 (DoD : +2 cases) |
| `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Blueprint store (template).md` | §0 nouveau, colonne `source_structure` en §3 et §4 |
| `📖 PLAYBOOK.md` | étape 3.5 « Benchmark structurel » |
| `00_CERVEAU_MERE/00_Orchestrateur.md` | §3A (route étape 3.5) et §3B (signal `teardown`) |
| `wiki/index.md`, `wiki/log.md` | section Syntheses, entrée de log |

## 9. Definition of done

- [ ] `wiki/_SCHEMA.md` porte l'opération `teardown` et le dossier `syntheses/`.
- [ ] Les deux gabarits existent et sont référencés depuis le `_SCHEMA`.
- [ ] `/teardown` fonctionne en mode création **et** en mode ajout + recompute.
- [ ] Le recompute rebascule effectivement un verdict qui change de seuil (vérifié sur un cas).
- [ ] `design.md` §3.a-bis existe, §3.d est explicitement un plancher et non un ordre.
- [ ] Le Blueprint template porte §0 et la colonne `source_structure`.
- [ ] `📖 PLAYBOOK` et `00_Orchestrateur` routent l'étape 3.5.
- [ ] `python3 _Scripts/graph_audit.py` : zéro arête nouvelle entre lobe 03 et lobe wiki, collisions `raw/web` ↔ `wiki/sources` = nombre de pages `sources/`.
- [ ] Git checkpoint.

## 10. Hors périmètre

- La découverte des concurrents (cerveaux 01 et 04 la font déjà).
- Le teardown de la **copy**, des **offres** et des **prix** : ce sous-système observe la **structure** seule. La copy relève du cerveau 02, les offres du 02 également, les prix du 04.
- Toute génération de code : c'est le sous-système #2.
- Un script d'extraction automatique de structure depuis le DOM. Rejeté : l'ordre sémantique d'un thème Shopify custom ne s'extrait pas de façon fiable, et les deux jugements qui comptent — « pattern ou bruit ? », « halal ou dark pattern ? » — ne s'automatisent pas. Capture assistée, agrégation par jugement, gate humain.
