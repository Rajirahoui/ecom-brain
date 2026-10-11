---
type: spec
title: Vidéo 3D « Son royaume », arbre A1 184 cm
niche: arbre-a-chat
etape: 9 (lancement, créa TikTok et Meta)
created: 2026-10-11
tags: [ecom, video, 3d, threejs, hyperframes, tiktok, arbre-a-chat]
---

# Spec : vidéo 3D « Son royaume »

Validée par Raji le 2026-10-11 :
- style doux de film d'animation ;
- chat modélisé en code et articulé ;
- arbre stylisé fidèle à la configuration, puis vraie photo du A1 en dernier plan ;
- histoire « le chaton découvre son royaume » ;
- **zéro dépense** : tout en code, Flora seulement pour ses fonctions gratuites.

## 1. Contraintes

- Format 9:16 (1080 × 1920), environ 13 s, 30 i/s, rythme TikTok : une coupe toutes les 1 à 1,5 s, 3 plans dans les 3 premières secondes.
- Gate HALAL : aucune personne, la famille se suggère par les objets. Chiffres limités à ceux de la fiche (184 cm, 8 niveaux, 7 poteaux sisal). Pas d'urgence, pas de lien dans la vidéo.
- **0 $.** Aucune génération payante. Un appel Flora n'est lancé qu'après un devis (`quote: true`) à 0 $.
- Zéro tiret cadratin dans les textes.

## 2. Technique

HyperFrames avec l'adaptateur Three.js (`hyperframes-animation/adapters/three.md`) : la scène est calculée image par image depuis le temps de la vidéo (événement `hf-seek`), sans horloge. Three.js est épinglé en 0.181.2.

**Unités** :
- `salon` : mur, parquet, fenêtre et rayon de soleil, canapé, plaid, tapis, plante, table basse, tasses, cadres, dessin d'enfant ;
- `arbre` : 8 niveaux, poteaux sisal, niche, hamac, pompons, d'après `assets/chat-a1-184/01-packshot.png` ;
- `chat` : corps, tête, oreilles, yeux qui clignent, queue en segments, pattes ; écrasement et étirement au saut ;
- `camera` : plans découpés à des temps déclarés une seule fois ;
- `textes` : couche HTML au-dessus de la scène.

**Lumière** : ciel et sol doux, soleil chaud, ombres douces, brouillard léger. Le coucher de soleil se fait en variant la teinte et l'intensité au fil du temps.

## 3. Le film

| Temps | Plan | Texte |
|---|---|---|
| 0 à 1 s | gros plan, les yeux du chaton s'agrandissent | « Son royaume l'attendait » |
| 1 à 2 s | contre-plongée sur l'arbre, soleil derrière | |
| 2 à 3 s | il remue les fesses et saute sur le 1er niveau | |
| 3 à 4,5 s | 3 sauts rapides d'étage en étage | compteur jusqu'à « 8 niveaux » |
| 4,5 à 6 s | coup de patte dans le pompon, poteaux sisal au premier plan | « 7 poteaux en sisal » |
| 6 à 7,5 s | la tête par la niche | |
| 7,5 à 9,5 s | au sommet, plan large sur le salon | « 184 cm » |
| 9,5 à 11,5 s | coucher de soleil, il s'enroule et s'endort | « Son endroit préféré » |
| 11,5 à 13 s | fondu sur la vraie photo `02-salon`, CHATELIERS, « Clique juste en dessous » | |

**Son**, synthétisé en code : ronronnement, souffles de coupe, « plink » du pompon, « pop » des textes. Pas de voix off.

## 4. Contrôle

- **Image fixe d'abord** (salon, arbre et chat) montrée à Raji avant toute animation.
- `hyperframes check` vert, captures au milieu de chaque plan, inspection à l'œil.
- **Juge gratuit Flora** (`i2t-gemini-3-7-flash-i2t`, 0 crédit) sur chaque capture :
  - le paramètre est `image_urls`, au pluriel ;
  - le juge décrit l'image avant de rendre un verdict ;
  - il vérifie qu'aucune personne n'apparaît et que l'émotion est lisible.
- Rendu final seulement sur le GO de Raji.

## 5. Critères de réussite

- Le chat se lit comme un chat attachant à chaque plan.
- L'arbre montre bien 8 niveaux et des poteaux sisal.
- Aucune personne n'apparaît.
- Le dernier plan montre le vrai produit.
- Aucune dépense n'est enregistrée sur Flora (`flora_get_usage` avant et après).
