---
type: entity
title: Nano Banana
aliases: [Nano Banana Pro, Nano Banana 2, Nano Banana 2 Lite, Gemini image, gemini-3.1-flash-image, gemini-3-pro-image, Génération d'images Gemini]
entity_kind: outil
topics: [[[Acquisition payante]]]
knowledge_domain: technical
cerveaux: [TECHNIQUE, META]
relations: []
created: 2026-11-08
updated: 2026-11-08
tags: [ecom, entity, image-ia, google, gemini]
---

# Nano Banana

> Société, marque, outil, plateforme, personne ou régulateur. Une seule note par entité.

## Ce que c'est

Nom commercial de la génération d'images native des modèles Gemini de Google. Moteur d'image par défaut du pack La Meute (statics, images de départ des vidéos, planches personnage), accessible par l'API Gemini ou via un agrégateur comme [[kie.ai]]. Déjà cité par la formation Qamar comme moteur des statiques.

## Points importants

- Quatre modèles au 2026-08-04 : Nano Banana 2 (`gemini-3.1-flash-image`, défaut, 0,5K à 4K, jusqu'à 14 images de référence, entrée vidéo), Nano Banana 2 Lite (`gemini-3.1-flash-lite-image`, 1K seulement, le moins cher), Nano Banana Pro (`gemini-3-pro-image`, texte dense et mise en page complexe), Nano Banana legacy (`gemini-2.5-flash-image`, arrêté le 2026-10-02). `cited` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § nano-banana § lineup)
- Prompts toujours en anglais, texte à rendre dans la langue cible ; pour une image chargée en texte, générer la copy d'abord puis l'image ; le ratio et la résolution sont des paramètres, pas une phrase du prompt. `cited` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § nano-banana § langue, § specs)
- Le packshot réel passe en référence et n'est jamais décrit ; Nano Banana Edit fait une seule retouche par image, jamais en chaîne. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 05-IA-GENERATIVES § images, prod-ai-image)
- Toutes les images portent un filigrane SynthID. `cited` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § nano-banana § watermarking)
- Dans le vault, le MCP nanobanana est installé sans clé (mémoire de session) ; l'accès via kie.ai n'a pas été testé.

## Chiffres

- 0,067 $ (1K), 0,101 $ (2K), 0,151 $ (4K) : Nano Banana 2 par image, 2026-08-04 `cited` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § nano-banana/references/pricing)
- 0,0336 $ : Nano Banana 2 Lite, 1K, 2026-08-04 `cited` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § nano-banana/references/pricing)
- 0,134 $ (1K et 2K), 0,24 $ (4K) : Nano Banana Pro, 2026-08-04 `cited` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § nano-banana/references/pricing)
- 18 crédits (0,09 $) en 1K et 2K, 24 crédits en 4K : Nano Banana Pro via kie.ai, 2026-09-22 `cited` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § config/kie.example.json)
- 14 : images de référence acceptées par Nano Banana 2 et Pro, 2026-08-04 `cited` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § nano-banana § références)

## Sources

- [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § skills/nano-banana (vérifié contre les docs Google le 2026-08-04), 05-IA-GENERATIVES, config/kie.example.json.
- [[wiki/sources/2026-07-20-qamar-creatives-module|Qamar 5.1 et 5.2]] § 055 : workflow Nano Banana pour les statiques.

## Concepts / entités liés

- [[Image de départ validée]] : le moteur d'image de départ de la méthode.
- [[Static design]] : ce qu'on lui demande de rendre, texte compris.
- [[kie.ai]] : l'agrégateur qui le facture en crédits.
