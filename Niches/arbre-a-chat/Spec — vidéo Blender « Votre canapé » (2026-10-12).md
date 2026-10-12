---
type: spec
title: Vidéo Blender « Votre canapé ne mérite pas ça », arbre A1 184 cm
niche: arbre-a-chat
etape: 9 (lancement, créa TikTok et Meta)
created: 2026-10-12
tags: [ecom, video, 3d, blender, hyperframes, tiktok, arbre-a-chat]
---

# Spec : vidéo Blender « Votre canapé ne mérite pas ça »

Validée par Raji le 2026-10-12 :
- Blender, style film d'animation douce ;
- le chaton peluche tigré de l'essai 3 (`videos/a1-184-blender/rendus/chat-skin-v5.png`) ;
- accroche sur la douleur du canapé griffé, au vouvoiement ;
- 8 plans, 15 s, 3 accroches sur le même corps ;
- voix off Piper, voix d'homme ;
- **zéro dépense**.

Elle remplace « Son royaume » (2026-10-11), jugée faible par Raji : la 3D n'était pas assez belle, l'accroche était faible et aucune objection n'était traitée.

## 1. Contraintes

- Format 9:16 (1080 × 1920), 15 s, 30 i/s (450 images).
- Rythme Qamar :
  - 3 plans dans les 3 premières secondes ;
  - accroche en haut de l'image, sur 1 à 1,5 ligne, pendant 3 s ;
  - pas de silence ;
  - sous-titres de 3 mots maximum par ligne ;
  - CTA à la fin, sans lien.
- Gate HALAL :
  - aucune personne à l'image ;
  - chiffres limités à la fiche fournisseur (184 cm, 8 niveaux, 7 poteaux sisal) et au droit de retour de 14 jours ;
  - pas d'urgence, pas de lien ;
  - la 3D illustre et ne prouve rien : aucune promesse que le chat « ne griffera plus le canapé », la copy dit seulement que le sisal est là pour ses griffes (banque de copy, douleur n°5) ;
  - le film se termine sur la vraie photo du produit.
- **0 $** : Blender, Piper, ffmpeg et HyperFrames en local. Aucune génération payante.
- Zéro tiret cadratin dans les textes à l'écran.

## 2. Technique

Projet : `videos/a1-184-blender/`.

**Unités**, une responsabilité chacune :

| Fichier | Rôle | Dépend de |
|---|---|---|
| `outils/chat.py` | le chat v5 (corps Skin, tête sculptée, yeux, oreilles, moustaches, fourrure) plus un squelette généré depuis le Skin ; fonctions de pose `assis`, `tete_vers`, `griffer`, `saut`, `couche`, `paupieres` | Blender |
| `outils/decor.py` | salon d'après `build-theme/maquette-a1/a1-salon.jpg` (parquet en chevrons, moulures, fenêtre, lumière dorée), canapé bouclé crème avec accrocs et fils effilochés, arbre A1 d'après `a1-packshot.jpg` | Blender |
| `outils/plans.py` | une entrée par plan (caméra, poses clés, intervalle d'images) ; rendu d'une image fixe ou d'une séquence PNG | `chat.py`, `decor.py` |
| `outils/voix.py` | voix off Piper (modèle FR homme), découpe des silences par ffmpeg (`silenceremove`, -45 dB) | Piper, ffmpeg |
| `outils/sfx.py` | sons de « Son royaume » (souffle, pop, ronron, plink) plus un grattement de griffes sur sisal et sur tissu | numpy |
| `index.html` | montage HyperFrames : séquences en MP4, textes, sous-titres, sons, voix ; variable `accroche` pour les 3 variantes | HyperFrames |

**L'escalade n'est jamais montrée.** Le montage coupe la montée : c'est ce qui rend l'animation tenable.

**Rendu** : Cycles GPU Metal, débruitage. Une image fixe par plan d'abord, puis l'animation. Environ 20 s par image, donc environ 2 h 30 pour le film complet. Si le temps double, on passe à 24 i/s.

## 3. Le film

| Plan | Temps | Image | Texte |
|---|---|---|---|
| s1 | 0 à 1 s | gros plan, la patte du chaton tire des fils sur l'accoudoir bouclé | accroche, en haut, jusqu'à 3 s |
| s2 | 1 à 2 s | le canapé et ses accrocs, le chaton tourne la tête vers nous, oreilles basses, l'air coupable | |
| s3 | 2 à 3 s | il bondit hors champ, flou de mouvement | |
| s4 | 3 à 6 s | l'A1 dans le salon, la caméra monte du pied au sommet | « 184 cm · 8 niveaux » |
| s5 | 6 à 8,5 s | gros plan, il griffe un poteau sisal | « 7 poteaux sisal. Ses griffes ont leur place. » |
| s6 | 8,5 à 11 s | au sommet, couché, clignement lent, un pompon se balance | « Il choisit son étage. » |
| s7 | 11 à 13 s | plan large calme, canapé flou au premier plan, lui en haut de l'arbre | « Il n'y monte pas ? Retour sous 14 jours. » |
| s8 | 13 à 15 s | vraie photo `a1-salon.jpg`, mention « En vrai » | « Chateliers · arbre à chat A1 » |

**Accroches** (seul le texte de s1 à s3 change) :
- A : « Votre canapé ne mérite pas ça. »
- B : « Il a encore choisi le canapé ? »
- C : « Le canapé ou le sisal ? »

**Voix off**, une par accroche, puis le même corps : « 184 centimètres, huit niveaux. Sept poteaux en sisal, pour ses griffes. Il n'y monte pas ? Retour sous quatorze jours. » (la phrase déborde de 0,4 s sur la fin de s6 pour tenir dans le temps)

**Son** : grattement sur le tissu (s1), souffle de coupe (s3), grattement sur le sisal (s5), ronron (s6), pop des textes, plink du pompon.

## 4. Contrôle

- **7 images fixes** (s1 à s7, s8 est la vraie photo) montrées à Raji avant toute animation. Rien n'est animé sans son GO.
- Contrôle de la voix : écoute du premier rendu Piper. S'il sonne faux, on passe sans voix et le reste du film ne change pas.
- `hyperframes check` vert, captures au milieu de chaque plan, inspection à l'œil.
- Rendu final des 3 variantes seulement sur le GO de Raji. Aucune diffusion.

## 5. Critères de réussite

- Le chaton se lit comme un chat attachant à chaque plan, sans membre qui traverse le décor.
- On reconnaît l'A1 de la photo : deux perchoirs en haut, deux niches à arches, un hamac, des pompons, du sisal.
- Le canapé griffé se lit en moins d'une seconde.
- Aucune personne n'apparaît.
- Le dernier plan montre le vrai produit.
- Zéro dépense.
