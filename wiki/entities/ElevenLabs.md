---
type: entity
title: ElevenLabs
aliases: [Eleven Labs, Eleven v4, ElevenLabs v4, ElevenLabs Music]
entity_kind: outil
topics: [[[Acquisition payante]]]
knowledge_domain: technical
cerveaux: [META]
relations: []
created: 2026-11-08
updated: 2026-11-08
tags: [ecom, entity, voix, audio, ia]
---

# ElevenLabs

> Société, marque, outil, plateforme, personne ou régulateur. Une seule note par entité.

## Ce que c'est

Générateur de voix et de musique par IA, accessible par interface et par API (`ELEVENLABS_API_KEY`). Dans le pack La Meute c'est la seule source de voix (UGC, voix off, témoignages joués) et un fournisseur de musique instrumentale ; il porte aussi la reconnaissance vocale qui sert à vérifier une prise contre son script.

## Points importants

- Modèle Eleven v4 ; stabilité 3 à 10 %, similarité 91 à 96 %, balisage automatique, trois générations du texte entier. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 07-VOIX § 2)
- Voix prises dans la bibliothèque publique (ton « UGC creator », « warm », « narrative ») et écoutées avant ; jamais de Voice Design ni de conversion de voix. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 07-VOIX § 2, ziad § 6)
- ElevenLabs Music pour la musique de fond, toujours « no vocals » ; Speech to Text pour la vérification mot à mot. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 05-IA-GENERATIVES § son, 07-VOIX § 3)
- Coût : quelques centimes par pub. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 02-CLES § coût)
- Déjà présent dans le pipeline créas IA de la formation Qamar (voix ElevenLabs puis montage CapCut). `cited` ([[wiki/sources/2026-07-20-qamar-creatives-module|Qamar 5.1 et 5.2]] § 5.2)

## Sources

- [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 07-VOIX-ULTRA-NATURELLE, 02-CLES, 05-IA-GENERATIVES, ziad § 6.
- [[wiki/sources/2026-07-20-qamar-creatives-module|Qamar 5.1 et 5.2]] § 5.2 : place de l'outil dans le pipeline antérieur.

## Concepts / entités liés

- [[Voix IA]] : la méthode qui en tire une voix indiscernable.
- [[kie.ai]] : l'autre fournisseur du pack, pour l'image et la vidéo.
