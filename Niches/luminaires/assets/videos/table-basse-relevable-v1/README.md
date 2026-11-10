# Vidéo — table basse relevable et extensible (v1, 2026-10-19)

**En ligne sur la fiche** (brouillon) : `plan-sequence-15s-v2.mp4`, position 2 du carrousel, juste après l'image 1. Téléversée par `Niches/luminaires/build-media/ajouter_video.py`.

- Un seul plan de 15 s, sans coupure, carré 1440 × 1440, sans son, sans texte, aucun humain.
- Salon d'un T2 de Bordeaux, le soir, différent du salon du carrousel (`RECHERCHE-DECORS.md`).
- Déroulé : table fermée (0-2 s), plateau levé vers le canapé (2-4 s), arrêt sur la table levée (4-7 s, demande de Raji), second panneau ouvert comme un livre (7-11 s), grande table dépliée (11-15 s). La caméra tourne autour de la table pendant tout le plan.
- Modèle : **MiniMax H3** sur Higgsfield, 2K, 15 s, 30 crédits. Mode « références seules » : le modèle refuse de mélanger image de départ et images de référence. Références : `cle-A0-fermee-vide.png`, `cle-B3-levee-vide.png`, `cle-C-depliee-vide.png`, trois retouches d'une même image (même caméra, seule la table change).
- Images clés faites par Codex, brief et corrections dans `PROMPT-CODEX.md`, prompts dans `PROMPTS.md`.

`plan-sequence-v1.mp4` : première version de 10 s, sans arrêt sur la table levée. Gardée pour comparaison.

## Ce qui a été refusé, et pourquoi

1. Une image fixe du carrousel avec un zoom (« une photo qui bouge »).
2. Kling 3.0 Omni avec deux images clés générées séparément : le sol se déformait, et le plateau montait tout droit au lieu d'avancer vers le canapé.
3. MiniMax H3 caméra fixe avec une tasse et un livre sur le plateau : « trop IA », objets figés.

Leçons dans la mémoire `video-produit-vraie-animation`.

## Lecture dans la fiche

La fiche Estrora n'utilise pas la galerie de Horizon mais sa galerie maison, dans `sections/estrora-fiche.liquid`. Jusqu'au 2026-10-19, elle affichait chaque média comme une image : la vidéo n'y apparaissait que par son affiche. Depuis, demande de Raji, une vidéo y est une vraie balise `<video>` muette et en boucle. Elle démarre seule dès qu'elle est visible aux deux tiers et s'arrête quand on change de vue. Rien n'est téléchargé avant (`preload="none"`), et la source est le mp4 1080p. Le zoom la montre avec ses contrôles. Testé dans Chrome sans fenêtre, sur ordinateur et sur téléphone : en pause avant, lecture sur la vue 2, en pause sur la vue 3.
