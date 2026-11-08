---
type: concept
title: Image de départ validée
aliases: [Image-first, Image de départ, Première image validée, 480p d'abord, Deux échecs = changer d'approche, Économie de crédits IA, Assets d'abord]
topics: [[[Acquisition payante]]]
knowledge_domain: technical
cerveaux: [TECHNIQUE, META]
relations:
  - {type: utilise, target: "[[Nano Banana]]"}
  - {type: utilise, target: "[[kie.ai]]"}
created: 2026-11-08
updated: 2026-11-08
tags: [ecom, concept, video-ia, image-ia, production]
---

# Image de départ validée

> Connaissance précise et durable. Une seule note par idée, enrichie au fil des sources. Alias : voir frontmatter.

## Définition synthétique

Méthode de production IA où aucune vidéo n'est tirée avant qu'une image fixe ait été validée : produit fidèle au packshot, personnage, cadrage, décor, texte. L'image coûte quelques centimes et porte la quasi-totalité des défauts ; la vidéo s'anime ensuite en basse définition, et le rendu final ne se paie qu'une fois le plan validé. Deux essais ratés sur un même plan déclenchent un changement d'approche, jamais un troisième tirage identique.

## Points importants

- Ordre fixe : image de départ validée, vidéo en 480p, rendu final du même prompt en haute définition (Wan 3.0 puis Wan 3.0 Prime 720p dans le pack). `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 05-IA-GENERATIVES, REGLES-MAISON § 10)
- Une image coûte quelques centimes, une vidéo ratée 10 à 40 fois plus ; d'où le devis annoncé avant tout envoi et le solde relu en direct, jamais de mémoire. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § LISEZ-MOI, 02-CLES)
- Deux échecs sur un plan = autre cadrage, plan coupé en deux, image de fin imposée ou autre modèle ; un troisième essai exige un motif écrit au journal des reprises. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § omar § vidéo, ziad § 10)
- Le modèle vidéo n'a aucune mémoire : assets d'abord (planche personnage, lieux, accessoires), descripteur recopié mot pour mot dans chaque prompt, une seule chose change par itération, 10 à 15 itérations au plus puis on simplifie le plan. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § prod-ai-video)
- Planche personnage en 3 images dont le plein pied sans tête, sinon le modèle prend le visage sur le mauvais plan ; visage le plus crédible, pas le plus beau, reflet dans la pupille. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § prod-ai-video § pré-production)
- Une image ne repasse jamais entière deux fois dans un modèle : la texture meurt, la peau devient plastique ; retoucher localement et recomposer sur l'original. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § prod-ai-video, prod-ai-image § anti-échec)
- Le packshot est placé en référence, jamais décrit ; aucun mot de qualité (« 4K », « realistic ») quand on part d'une photo, sinon peau cireuse. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § prod-ai-image § packshot)
- Jamais d'âge chiffré ni de mot évoquant un mineur dans un prompt vidéo, dans aucune langue. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § prod-ai-video, seedance-director)
- Gate du vault : la méthode vaut pour un visuel sans personne ou avec un homme réel ; aucune femme, et aucun avatar présenté comme client ou témoin (`00_CERVEAU_MERE/04_Conformité HALAL`).

## Méthodes

1. Analyser la source sans dépenser (découpage au dixième de seconde, transcription, pauses de voix).
2. Planche personnage puis image de départ 9:16 par plan, packshot réel en référence.
3. Planche « plan original | notre image de départ », verdict PASS plan par plan avant la moindre vidéo.
4. Vidéo 480p, contrôle à 2 images par seconde sur toute la durée, puis rendu haute définition du plan validé.
5. Journal : plan, essai, prompt entier, modèle, coût, motif du rejet.

## Chiffres

- 0,20 à 0,50 $ : static 1:1 reproduit en 2 à 3 essais, 2026-10 `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 02-CLES § coût)
- 3 à 10 $ : vidéo UGC 30-45 s reproduite plan par plan, 480p puis 720p, 2026-10 `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 02-CLES § coût)
- 8 / 16 / 32 crédits par seconde : Wan 3.0 en 480p / 720p / 1080p, relevé kie.ai du 2026-10-21 `cited` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § config/kie.example.json)
- 12,2 / 25,2 / 50,4 crédits par seconde : Wan 3.0 Prime, même relevé `cited` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § config/kie.example.json)
- 18 crédits (0,09 $) : une image Nano Banana Pro en 1K ou 2K via kie.ai, 2026-09-22 `cited` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § config/kie.example.json)

## Contradictions / points de vue

- **[[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § omar § verdict** : une correction est un prompt réécrit, jamais une retouche (`asserted`).
- **[[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § hamid § 3 étape 7** : retouche Pillow ciblée quand c'est plus fiable qu'une regénération (prix, logo, petite mention), jamais sur le produit lui-même (`asserted`). Le pack ne tranche pas entre ses deux agents.

## Sources

- [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 05-IA-GENERATIVES, REGLES-MAISON, omar, ziad, prod-ai-video, prod-ai-image : la méthode entière et ses coûts.
- [[wiki/sources/2026-07-20-qamar-creatives-module|Qamar 5.1 et 5.2]] § 5.2 : pipeline antérieur (mock-up Gemini, statiques Nano Banana, vidéos Higgsfield, Kling 3.0, voix ElevenLabs), sans la règle de l'image validée d'abord.

## Concepts liés

- [[Nano Banana]] : le moteur d'image de départ par défaut dans le pack.
- [[kie.ai]] : l'agrégateur qui facture images et vidéos et porte la grille de tarifs.
- [[Projets IA]] : l'architecture d'agents qui applique la méthode (un contrôleur, trois producteurs).
- [[Hook body CTA]] : la structure que la vidéo produite doit servir.
