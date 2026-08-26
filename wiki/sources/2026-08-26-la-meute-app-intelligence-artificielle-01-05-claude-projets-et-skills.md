---
type: source
title: "La Meute (app) — Intelligence Artificielle 1 à 5 : Claude, projets, skills et sections"
created: 2026-08-26
updated: 2026-08-26
tags: [ia, la-meute, claude, projets, skills, liquid, shopify]
sources: "[[raw/transcripts/2026-08-14-la-meute-24-5-intelligence-artificielle-03-creer-ses-projets-skills-et-automatisati]]"
auteur: "intervenant La Meute (module IA)"
publie: 2026-02
duree: 00:38:30
conflit_interet: "formateur vendant l'accès à sa communauté"
---

# La Meute (app) — Intelligence Artificielle 1 à 5 : Claude, projets, skills et sections

## Résumé

La première moitié du module IA, **reprise à l'identique** dans la refonte. Elle enseigne exactement l'architecture que le vault applique déjà — **projets pour le contexte, skills pour la méthode** — et une technique de build qui, elle, n'est pas dans le vault : reproduire une section Shopify à partir d'une capture d'écran.

Autres sources : [[raw/transcripts/2026-08-14-la-meute-24-5-intelligence-artificielle-01-presentation-de-claude-ia]] · [[raw/transcripts/2026-08-14-la-meute-24-5-intelligence-artificielle-02-prompter-comme-un-pro]] · [[raw/transcripts/2026-08-14-la-meute-24-5-intelligence-artificielle-04-comment-reproduire-les-meilleures-sectio]] · [[raw/transcripts/2026-08-14-la-meute-24-5-intelligence-artificielle-05-visuels-et-videos-produit-pro-avec-l-ia]]

## Claims

- **[L3 00:00:26]** `asserted` — **Le projet porte le contexte** : toutes les conversations d'un projet savent pour qui elles travaillent et sur quoi. Exemple donné : un projet « Blog Sac-Cabine » contenant les règles SEO, les collections à mailler, le ton, des PDF et des guides. → concepts: [[Protocole de recherche produit]]
- **[L3 00:00:47]** `asserted` — **La skill porte la méthode** : une compétence encodée pour une tâche précise, active partout, contenant format, règles et interdictions, déclenchée automatiquement quand la demande correspond. → concepts: —
- **[L3 00:01:06]** `asserted` — ⭐ **La combinaison est la clé** : « le projet dit pour qui on travaille, la skill dit comment faire ». On ne réexplique plus le contexte à chaque demande. → concepts: —
- **[L4 00:00:00]** `asserted` — ⭐ **Reproduire une section Shopify en trois étapes** : ① repérer la section chez un concurrent ② en faire une capture, **plus une capture de la version mobile via l'inspecteur** ③ envoyer le tout à Claude avec la description voulue, qui rend du **code Liquid prêt à coller**. → concepts: [[Liquid]], [[Trois piliers CRO]]
- **[L8 00:00:29]** `asserted` — **L'IA ne voit pas, elle décompose** : un prompt image s'analyse en quatre couches simultanées, la **couche 1 (sujet principal) portant le poids maximum** — ce qu'on met en premier définit le résultat dominant. → concepts: [[Direction artistique]]

## Contradictions repérées

- **Le vault applique déjà cette architecture, et de façon plus stricte** : `CLAUDE.md` distingue les skills de méthode (`superpowers:*`) des skills d'exécution, et le routage par mode joue le rôle du projet. Rien à importer côté méthode — c'est une confirmation externe du modèle.
- ⭐ **La technique de reproduction de section est nouvelle pour le vault** — `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE` couvre le blueprint design et la recette build, mais pas ce raccourci capture → Liquid. La précision qui compte : **capturer aussi la version mobile**, sinon la section rendue ne tient pas sur téléphone.
- ⚠️ **Point de vigilance pour le gate** : reproduire la section d'un concurrent est légitime sur la **forme** (mise en page, structure) ; reprendre son contenu — avis, chiffres, témoignages, promesses — ne l'est pas. La source ne pose pas cette limite.
- **La couche visuelle du module est traitée ailleurs au vault** : la génération d'images produit passe par la recette carrousel (img2img) et `mcp nanobanana`, avec les règles halal appliquées. La leçon 8 sur la structure du prompt image reste utile comme grammaire.
