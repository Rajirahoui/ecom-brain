---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en simili cuir rouge bordeaux : dossier rectangulaire capitonné à boutons en losanges (30,5 cm), assise large capitonnée 50 x 40 cm, deux accoudoirs épais rembourrés en boucle (C couché, fente ouverte vers l'arrière), vérin, levier, colonne, anneau repose-pieds et socle rond de 41 cm chromés, assise réglable de 63,5 à 83,5 cm, hauteur totale 93,5 à 113 cm, largeur 61 cm — à l'unité"
fournisseur: "Temu 609323971368546"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar rouge bordeaux capitonné, réglable

Nouveau produit N171 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n171.py`, structure reprise du N150 (simili vert matelassé, réglable, pas de vue de dos), produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D13, îlot en chêne clair à plan blanc épais, étagère en chêne sur mur clair, parquet en chevrons. Le bordeaux et le chrome ressortent.
- Pichet en céramique blanche avec des tulipes blanches, petite pile de deux bols en grès gris.

**Références** :
- 1 : `galerie/01`, trois-quarts gauche sur fond blanc ;
- 2 : `galerie/05`, de face ;
- 3 : `detail/07`, trois-quarts droite ;
- 5 : `galerie/04`, schéma coté ;
- 6 : `galerie/05` recadrée, le capitonnage (macro).

**Cas particuliers :**
- **Pivot** annoncé : jamais montré ni décrit (règle de Raji).
- **Pas de vue de dos ni de profil** chez le fournisseur : image 9 = trois-quarts droite, image 10 = gros plan du pied.
- **Proche** de `tabouret-simili-gris-chrome-accoudoirs` (assise 55-76) : autres cotes, gardé comme autre modèle (fiche).
- **Hauteur** : Deux panneaux, îlot (plan d'environ 90 cm, assise 63,5 à 65 cm) et table haute (plan d'environ 105 cm, assise 75 à 80 cm), avec la phrase « Ce tabouret se règle de 63,5 à 83,5 cm : il convient aux deux. » Script repris du N150, constantes reprises sur `_travail/06-profil-brut.png` (échelle sur le socle de 41 cm, contrôlée par le dossier de 30 cm) ; fente de l'accoudoir et intérieur de l'anneau évidés ; socle chromé vu de haut redessiné en cône et plaque plate.
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1090 625 "v:93,5 à 113 cm:162:760:1050" "v:63,5 à 83,5 cm:466:760:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 06-12 (11 images du premier coup), synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Prises des images 1 et 12 (point entre les trous, marque en bas) : plaques françaises greffées (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîtes 1042,140,1096,197 et 1157,148,1209,198), puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- simili cuir bordeaux satiné, dossier rectangulaire capitonné à boutons en losanges, assise capitonnée à boutons, accoudoirs épais en C dont la fente s'ouvre vers l'arrière ;
- vérin, levier, colonne, anneau repose-pieds et socle rond chromés ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
