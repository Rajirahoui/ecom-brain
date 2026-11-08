---
type: concept
title: Projets IA
aliases: [Projet IA, Assistant IA spécialisé, Projets ChatGPT, Instructions par rôle, Contexte confiné IA]
topics: []
knowledge_domain: technical
cerveaux: []
relations: []
created: 2026-08-27
updated: 2026-11-08
tags: [concept, ia, methode, outillage]
---

# Projets IA

## Définition synthétique

L'organisation d'un assistant conversationnel en **espaces séparés par domaine métier**, chacun avec ses propres documents de référence et ses propres instructions — plutôt qu'un assistant généraliste interrogé sur tout.

Le gain n'est pas la puissance du modèle mais la **qualité du contexte** : un espace dédié répond avec les documents qui comptent pour ce domaine, et seulement eux.

## Points importants

- ⭐ **Un projet par domaine, pas un projet fourre-tout.** L'exemple donné en couvre quatre : gestion de stock et logistique · développement produit · support et résolution de problèmes · négociation.
- ⭐ **La structure d'instructions tient en quatre blocs : rôle · projet · tâches · ressources.** Le rôle se nomme comme un poste réel (« responsable logistique e-commerce orienté data et spécialisé en prévision »), le projet donne le contexte concret, les tâches listent ce qu'on attend, les ressources rappellent les documents fournis.
- **Les documents de référence portent le domaine** : transcriptions de formations converties en PDF, y compris d'autres auteurs, pour croiser les méthodes.
- ⭐ **Le cadre d'usage est explicite : appui stratégique, jamais remplaçant.** « Ne vous dites pas que c'est lui qui va négocier pour vous — c'est lui qui va vous conseiller pour mieux négocier. » Toute sortie se relit et se réadapte.
- **Le cas d'usage type est une question de décision**, pas de rédaction : « il me reste 300 pièces, mon lead time est de X, je vends Y par jour — quand dois-je commander ? »
- Un pack d'agents complète le modèle « projet = contexte, skill = méthode » : un spécialiste par métier (statics, vidéo, page) et un contrôleur qui ne produit rien et ne dépense rien, verdict binaire PASS ou CORRIGER localisé et rattaché à la ligne de prompt à réécrire, deux corrections au plus puis changement d'approche. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § LISEZ-MOI, omar)


## Méthodes

1. Ouvrir un espace par domaine réellement distinct — si deux domaines partagent leurs documents et leurs questions, ils n'en font qu'un.
2. Y déposer les documents de référence du domaine (limite constatée : une vingtaine par projet).
3. Écrire les instructions en quatre blocs — rôle, projet, tâches, ressources.
4. Interroger avec les données réelles du moment, pas en abstrait.
5. Relire et réadapter la sortie : ce qui revient est un conseil, pas une décision.
- Une fiche produit est la seule source des faits (« un fait qui n'est pas ici n'existe pas »), avec allégations numérotées et liste « Interdit de dire » ; un registre des éléments non sourcés dont rien n'entre dans une créa ; chaque correction de l'utilisateur devient une règle écrite ; un agent ne dit jamais « c'est fait » sans contrôle par un outil. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § modeles/PRODUIT.example, REGLES-MAISON § 1 et § 10, CLAUDE.md du pack)


## Chiffres

- **Jusqu'à 20 fichiers par projet** — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-13-16-conformite-inspection-et-ia]] @00:01:08)
- **Quatre projets** dans l'exemple donné pour la seule supply chain — 2026-08 — `asserted` — (source: [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-13-16-conformite-inspection-et-ia]] @00:00:00)

## Contradictions / points de vue

- **Convergence avec l'architecture du vault, troisième occurrence indépendante.** L'ingest du module Intelligence Artificielle (26/08) relevait déjà « le projet dit pour qui on travaille, la skill dit comment faire ». Le principe appliqué ici — un espace par domaine, avec ses propres ressources — est celui du **contexte confiné** que `CLAUDE.md` applique aux six cerveaux. Trois sources distinctes y arrivent sans se citer.
- **Ce que la source ne dit pas** : comment on maintient les documents de référence à jour, ni ce qui se passe quand deux projets auraient besoin du même document.

## Sources

- [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-13-16-conformite-inspection-et-ia]] @00:00:00 — les quatre projets et leur découpage.
- [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-13-16-conformite-inspection-et-ia]] @00:02:22 — la structure rôle/projet/tâches/ressources.
- [[wiki/sources/2026-08-27-la-meute-app-passage-en-marque-13-16-conformite-inspection-et-ia]] @00:04:59 — appui stratégique, jamais remplaçant.
- [[wiki/sources/2026-08-26-la-meute-app-intelligence-artificielle-01-05-claude-projets-et-skills]] — la distinction projet / skill, relevée un jour plus tôt.
- [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § LISEZ-MOI, omar, modeles/PRODUIT.example, REGLES-MAISON : architecture à quatre agents et fiche produit source de vérité.


## Concepts liés

Aucune relation encodée : ce concept est un outillage transverse, il ne dépend d'aucun autre concept du vault et n'en conditionne aucun.
- [[Image de départ validée]] : la méthode de production que cette architecture applique.
