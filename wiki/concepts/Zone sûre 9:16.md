---
type: concept
title: Zone sûre 9:16
aliases: [Safe zone, Zone de sécurité, Zones d'interface, Zone utile 9:16, Sous-titres en zone sûre, Marges d'interface Meta]
topics: [[[Acquisition payante]]]
knowledge_domain: technical
cerveaux: [META, TECHNIQUE]
relations:
  - {type: complète, target: "[[Hook body CTA]]"}
created: 2026-11-08
updated: 2026-11-08
tags: [ecom, concept, video, sous-titres, meta-ads, tiktok]
---

# Zone sûre 9:16

> Connaissance précise et durable. Une seule note par idée, enrichie au fil des sources. Alias : voir frontmatter.

## Définition synthétique

La partie d'une vidéo verticale 1080 × 1920 que l'interface de Meta, Instagram ou TikTok ne recouvre pas (légende, boutons, barre de progression, nom du compte). Tout texte, logo, prix, bouton et sous-titre s'y tient ; ce qui déborde est lu à moitié ou pas du tout. Le cerveau 05 exigeait déjà « hors des zones d'interface » sans jamais chiffrer les marges.

## Points importants

- Marges sur 1080 × 1920 : 269 px en haut, 440 px en bas, 80 px sur les côtés ; zone utile y = 269 à 1480. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § REGLES-MAISON § 5, omar § sous-titres)
- Les sous-titres visent le tiers bas de la zone utile, vers 65 % de la hauteur de l'image. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § ziad § 8)
- Style adulte : Montserrat Bold ou Inter Bold ~56 px, blanc avec contour noir et ombre légère, mot prononcé en jaune #FFD43B, groupes de 3 à 5 mots calés sur la voix, 2 lignes au plus, ~30 caractères par ligne, pas de pastille. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § REGLES-MAISON § 5, ziad § 8)
- Produit enfant : police ronde, blanc contour, apparition mot par mot, couleur douce. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § omar § sous-titres)
- Jamais sur un visage, le produit ou une pancarte ; une planche d'essai avec le gabarit en surimpression se valide avant de rendre le lot. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § omar § sous-titres)
- Même en reproduction à l'identique d'une pub, on ne recopie pas un style de sous-titre qui masque l'image (grosse pastille, bloc plein écran). `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § omar § D, ziad § 8)
- Le contrôle se fait sur une image par séquence de sous-titres (début, milieu, fin au minimum), pas sur parole. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § omar § C.6)

## Méthodes

Gabarit de contrôle sur une image extraite de la vidéo (zone utile en vert, interdits en rouge) :

```bash
ffmpeg -y -ss 5 -i rendu.mp4 -frames:v 1 -vf "drawbox=x=0:y=0:w=1080:h=269:color=red@0.35:t=fill,drawbox=x=0:y=1480:w=1080:h=440:color=red@0.35:t=fill,drawbox=x=80:y=269:w=920:h=1211:color=green@0.9:t=4" zone_sure.jpg
```

Le contrôleur vidéo du pack (`raw/pack-agents-ads/outils/controle_video.py`) refuse en code 1 tout texte posé dans les bandes recouvertes et tout cartouche posé sur le produit alors que le haut du cadre est vide.

## Chiffres

- 269 px (haut), 440 px (bas), 80 px (côtés) sur 1080 × 1920, 2026-10 `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § REGLES-MAISON § 5)
- ~56 px : taille des sous-titres adultes, 3 à 5 mots, 2 lignes, 2026-10 `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § ziad § 8)

## Sources

- [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § REGLES-MAISON § 5, omar § sous-titres et § C.6, ziad § 8, outils/controle_video.py.

## Concepts liés

- [[Hook body CTA]] : le texte à l'écran du hook se place dans cette zone.
- [[Voix IA]] : les sous-titres se calent sur la voix, groupe par groupe.
- [[Image de départ validée]] : la planche d'essai des sous-titres suit la même logique de validation avant le lot.
