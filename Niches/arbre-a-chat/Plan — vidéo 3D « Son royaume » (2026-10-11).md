---
type: plan
title: Plan, vidéo 3D « Son royaume »
niche: arbre-a-chat
etape: 9 (lancement, créa TikTok et Meta)
created: 2026-10-11
tags: [ecom, video, 3d, plan, arbre-a-chat]
---

# Plan : vidéo 3D « Son royaume »

> **Pour l'agent qui exécute :** superpowers:executing-plans, cases à cocher.

**But :** un film 3D de 13 s, 9:16, entièrement en code, sans aucune dépense.

**Architecture :** projet HyperFrames `videos/a1-184-3d/`. Une composition Three.js plein cadre porte la scène et la caméra, une couche HTML porte les textes, le son est synthétisé par `outils/sfx.py`.

**Outils :** HyperFrames 0.8.145 (via `plugin-cli.mjs`, Node 22), Three.js 0.181.2 (CDN), venv du scratchpad pour le son, juge Flora gratuit.

**Spec :** `Niches/arbre-a-chat/Spec — vidéo 3D « Son royaume » (2026-10-11).md`

## Contraintes globales

- 0 $ : devis Flora avant chaque appel, refus de tout appel au-dessus de 0 $.
- Aucune personne. Chiffres : 184 cm, 8 niveaux, 7 poteaux sisal.
- Palette : crème `#f5efe6`, terracotta `#b4532a`, chêne `#c8a27a`, espresso `#2b1f14`, lumière dorée `#ffc98a`.
- Rendu seulement sur le GO de Raji.

## Points de vigilance

1. **Un plan en retard** : un objet visible une image de trop après une coupe. Les temps de coupe sont des constantes uniques, lues par la caméra comme par les objets.
2. **Un écran noir au rendu** : la scène doit être construite avant le premier `hf-seek`, ou la construction doit être déclarée dans `window.__hf.buildReady`.
3. **Un saut du chat qui traverse un plateau** : les positions des plateaux sont dérivées d'une seule table des niveaux, et le chat se pose sur la hauteur du niveau visé.
4. **Les textes sous les icônes TikTok** : ils restent dans la zone sûre (y entre 250 et 1450, x jusqu'à 900).
5. **Un mauvais nombre de niveaux** : la table des niveaux en compte 8, et c'est vérifié sur la capture du plan large.

---

### Tâche 1 : projet et scène fixe (salon, arbre, chat)

- [ ] Créer le projet avec `hf init` dans un dossier temporaire, puis copier les fichiers dans `videos/a1-184-3d/`, avec les polices et `02-salon.jpg`.
- [ ] Écrire `compositions/scene.html` : salon, arbre (table `NIVEAUX` de 8 entrées), chat articulé en position assise, lumière de l'heure dorée, caméra en plan large.
- [ ] `check` vert, capture à t = 0,5 s.
- [ ] Juge Flora gratuit sur la capture : description, puis verdict « personne visible : non », émotion perçue.
- [ ] **ARRÊT : montrer l'image fixe à Raji** et corriger avant d'animer.

### Tâche 2 : animation et caméra

- [ ] Constantes de coupe `COUPES = [0, 1, 2, 3, 4.5, 6, 7.5, 9.5, 11.5, 13]`, et une fonction par plan qui rend la position et la cible de la caméra.
- [ ] Trajectoire du chat : courbes de saut entre les niveaux de `NIVEAUX` (montée en arc, écrasement à l'appel, étirement en l'air, écrasement à la réception) ; queue en onde, clignements, oreilles.
- [ ] Pompon : pendule frappé à t = 4,8 s. Coucher de soleil entre 9,5 et 11,5 s. Le chat s'enroule à partir de 10 s.
- [ ] `check` vert, captures au milieu de chaque plan, juge gratuit sur chacune.

### Tâche 3 : textes, fin réelle, son

- [ ] Couche HTML : accroche, compteur de niveaux, « 7 poteaux en sisal », « 184 cm », « Son endroit préféré », fondu vers `02-salon.jpg` et carte CHATELIERS « Clique juste en dessous ».
- [ ] Son : `outils/sfx.py` étendu avec `ronron` et `plink`, test d'abord (durée, niveau, début et fin sans clic), puis génération des fichiers et pose sur la ligne de temps.
- [ ] `check` vert, captures inspectées.

### Tâche 4 : validation et rendu

- [ ] `preview --background`, question à Raji.
- [ ] Sur son GO : rendu haute qualité `renders/a1-184-3d.mp4`, contrôle `ffprobe` (13 s, 1080 × 1920, audio).
- [ ] `flora_get_usage` : dépense inchangée. `_index.md` mis à jour, commit.
