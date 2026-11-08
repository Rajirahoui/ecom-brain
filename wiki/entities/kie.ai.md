---
type: entity
title: kie.ai
aliases: [kie, kie.py, api.kie.ai, Kie AI]
entity_kind: plateforme
topics: [[[Acquisition payante]]]
knowledge_domain: technical
cerveaux: [TECHNIQUE, META]
relations:
  - {type: utilise, target: "[[Nano Banana]]"}
created: 2026-11-08
updated: 2026-11-08
tags: [ecom, entity, image-ia, video-ia, api]
---

# kie.ai

> Société, marque, outil, plateforme, personne ou régulateur. Une seule note par entité.

## Ce que c'est

Agrégateur d'API de génération d'images et de vidéos payé au crédit, avec un seul compte et un seul solde pour Nano Banana, GPT Image, Wan, Kling, Seedance et Veo. Le pack La Meute y fait passer toute sa production par un pont Python (`raw/pack-agents-ads/outils/kie.py`) qui estime le coût avant chaque envoi. **Non testé dans le vault** : aucune clé `KIE_API_KEY`, aucun appel réel ; les chiffres ci-dessous sont ceux relevés par le pack.

## Points importants

- Trois endpoints : création de tâche, lecture d'état et de résultat, solde (appel gratuit) ; dépôt de fichiers sur un domaine séparé, transit qui expire en 24 h à 3 jours, l'original reste sur le disque. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § outils/kie.py)
- Garde-fous du pont : `--dry-run` sans aucune connexion, solde relu avant tout envoi et refus sous un plancher, coût estimé à partir d'une grille datée (images au forfait, vidéos à la seconde), refus au-dessus d'un plafond par appel sauf `--go`, palier absent de la grille facturé au majorant, modèle sans tarif connu refusé. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § outils/kie.py, config/kie.example.json)
- Modèles vidéo et leur usage dans le pack : Wan 3.0 par défaut (clips parlants, lip-sync piloté par la voix, 2 à 30 s), Wan 3.0 Prime pour le rendu final, Kling 3.0 pour le mouvement physique et les plans muets, Seedance 2.x pour les personnages stylisés et les plans multi-références, Veo 3.1 pour le son natif et les dialogues longs. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 05-IA-GENERATIVES, ziad § 5)
- Seedance 2.0 : le 480p accepté par l'API n'a aucun prix affiché et retombe sur le majorant ; Kling : la grille parle de 720P/1080P/4K quand l'API expose std/pro/4K, correspondance à confirmer sur une facture. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § config/kie.example.json)

## Chiffres

- 8 / 16 / 32 crédits par seconde : Wan 3.0 en 480p / 720p / 1080p, 2026-10-21 `cited` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § config/kie.example.json)
- 12,2 / 25,2 / 50,4 crédits par seconde : Wan 3.0 Prime, 2026-10-21 `cited` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § config/kie.example.json)
- 14 à 67 crédits par seconde : Kling 3.0 selon résolution et son, 2026-09-22 `cited` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § config/kie.example.json)
- 41 (720p), 102 (1080p), 208 (4K) crédits par seconde : Seedance 2.0 sans entrée vidéo ; Seedance 2.5 : 28 / 63 / 158, 2026-09-22 `cited` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § config/kie.example.json)
- 18 crédits (0,09 $) en 1K et 2K, 24 en 4K : Nano Banana Pro par image, 2026-09-22 `cited` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § config/kie.example.json)

## Sources

- [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § outils/kie.py, config/kie.example.json, 02-CLES, 05-IA-GENERATIVES, ziad § 5.

## Concepts / entités liés

- [[Nano Banana]] : le moteur d'image qu'il facture.
- [[Image de départ validée]] : la méthode que ses garde-fous servent (devis avant envoi, 480p d'abord).
- [[ElevenLabs]] : le fournisseur de voix du même pack, hors kie.ai.
