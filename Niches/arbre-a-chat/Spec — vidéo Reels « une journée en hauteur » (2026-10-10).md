---
type: spec
title: Vidéo Reels « une journée en hauteur », arbre A1 184 cm
niche: arbre-a-chat
etape: 9 (lancement, créa Meta)
created: 2026-10-10
tags: [ecom, video, meta-ads, reels, hyperframes, flora, arbre-a-chat]
---

# Spec : Reels « une journée en hauteur »

Validée par Raji le 2026-10-10 : concept A, voix off masculine posée et chaleureuse. Elle fait suite au premier test muet (`videos/a1-184-reels`, commit d364e12), jugé trop statique : Raji veut un chat qui bouge, une voix, du son, de l'émotion, un rendu premium.

## 1. Ce que dit le relevé des pubs concurrentes (10/10)

Relevé de 19 pubs vidéo Meta, plus 3 hors sujet, via TrendTrack et la bibliothèque publicitaire Meta.

- **Un vrai chat en mouvement dès la première seconde** : 15 pubs sur 22. Les pubs muettes sans chat (Griffe d'Amour 63 k, Katzimini 30 k) touchent 5 à 20 fois moins de monde que petrebels (610 k en FR, 1,33 M en DE), qui a chat, voix et sous-titres.
- **Sous-titres incrustés mot à mot**, aux couleurs de la marque : 12 sur 22.
- **Angle « un meuble, pas un arbre à chat moche »** : 9 sur 22. C'est la big idea du `[[BRIEF NICHE]]` § 3 : l'angle est validé par le marché, mais d'autres l'occupent déjà.
- **11 pubs sur 22 montrent une femme**, et 5 utilisent une fausse urgence. Ni l'un ni l'autre n'est transposable chez nous.

Côté whatships.com : un sujet par plan, gros plans sur la matière, caméra lente, plans de 1,5 à 4 s, texte rare, logo seulement à la fin.

## 2. Le film

Format 9:16 (1080 × 1920), environ 22 s, voix off FR, musique d'ambiance générée, sous-titres mot à mot.

| # | Temps | Visuel de départ | Mouvement généré | Voix off |
|---|---|---|---|---|
| 1 | 0 à 3 s | `assets/chat-a1-184/02-salon` | le chat au sommet relève la tête, la queue bouge | « Le matin, il guette d'en haut. » |
| 2 | 3 à 6 s | `07-sisal` | le chat griffe le poteau, gros plan | « Ses griffes, c'est sur le sisal. » |
| 3 | 6 à 9 s | `02-salon` | le chat descend d'un plateau à l'autre | « Il passe d'un étage à l'autre. » |
| 4 | 9 à 12 s | `06-niche` | le chat dans la niche cligne des yeux | « L'après-midi, il disparaît. » |
| 5 | 12 à 17 s | `01-packshot` | animation HyperFrames : 184 cm, 8 niveaux, 7 poteaux sisal | « Cent quatre-vingt-quatre centimètres. Huit niveaux. Sept poteaux en sisal. » |
| 6 | 17 à 22 s | salon, puis carte de fin | plan calme, puis CHATELIERS + chateliers.com | « Un meuble pour lui. Un salon pour vous. » |

Les visuels de départ avec texte incrusté passent d'abord par l'inpainting déjà utilisé sur le premier test.

## 3. Règles HALAL propres à la vidéo générée

- **Le chat illustre, il ne prouve pas.** Aucun plan généré ne sert de démonstration : pas de « l'arbre ne bouge pas », pas de faux client, pas de « vidéo de nos clients ».
- **L'arbre doit être fidèle au produit.** Pour chaque plan, je compare la première et la dernière image au visuel de départ : plateaux, poteaux, niches, coloris. Un plan dont l'arbre change de forme est une description fausse : il est jeté et régénéré.
- **Aucune personne générée** dans aucun plan.
- **Chiffres** : uniquement ceux de la fiche fournisseur (184 cm, 8 niveaux, 7 poteaux sisal). Ni prix, ni délai, ni urgence.
- Meta pose de lui-même la mention « Info IA » sur les visuels réalistes générés. On ne la contourne pas.

## 4. Chaîne de production

1. **Plan test** : le plan 2 via Flora (photo vers vidéo, Seedance ou Kling). On mesure la qualité, la fidélité de l'arbre et le coût en crédits. **Raji décide** avant de lancer les 5 autres. Si la qualité est insuffisante, repli sur l'API Runway.
2. **Génération des plans 1, 3, 4 et 6**, contrôlés un par un selon le § 3.
3. **Voix off** FR masculine via Flora (voix Google), puis transcription mot à mot pour caler les sous-titres.
4. **Musique** d'ambiance générée, mixée sous la voix.
5. **Montage HyperFrames** dans `videos/a1-184-journee/` : une sous-composition par plan, recadrage en 9:16, sous-titres Figtree aux couleurs Chateliers, chiffres animés, carte de fin en Young Serif.
6. **Vérification** : `check` vert, captures au milieu de chaque plan, aperçu Studio, **rendu seulement sur le GO de Raji**.

## 5. Critères de réussite

- Le chat bouge dans 4 plans sur 6, l'arbre reste fidèle dans tous les plans.
- La voix est intelligible, posée, calée sur l'image, et chaque mot des sous-titres arrive avec sa voix.
- `hyperframes check` passe, contraste AA.
- Gate HALAL passé, plan par plan.
- La vidéo n'est pas diffusée sans décision de Raji.
