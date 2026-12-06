---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en simili cuir rose poudré : dossier rectangulaire capitonné à boutons en losanges (38 cm), assise large capitonnée 50 x 47 cm, deux accoudoirs épais rembourrés en boucle (C couché, fente ouverte vers l'arrière), vérin, levier, colonne, repose-pieds en T et socle rond de 45 cm chromés, assise réglable de 65 à 85 cm, hauteur totale 103 à 123 cm, largeur 62 cm — lot de 2"
fournisseur: "Temu 604116306732600"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar rose capitonné à accoudoirs, réglable

Nouveau produit N182 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n182.py`, structure reprise du N171 (même style : simili capitonné à accoudoirs en C, pied chromé réglable) ; guide du N171, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D10, îlot en zellige vert d'eau à plan en travertin, meubles bas en chêne clair sous un plan en travertin, mur crème, sol en grandes dalles claires, soleil rasant. Le rose et le chrome ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/01` recadrée (0,220,820,1400), trois-quarts gauche ;
- 2 : `galerie/02`, de face ;
- 3 : `galerie/03`, de profil ;
- 5 : `galerie/02` (pas de schéma chez le fournisseur) ;
- 6 : `galerie/02` recadrée (360,70,790,390), le capitonnage (macro).

**Cas particuliers :**
- **Pivot** annoncé : jamais montré ni décrit (règle de Raji).
- **Trois photos seulement** chez le fournisseur, ni schéma ni vue de dos : image 9 = trois-quarts droite, image 10 = gros plan du pied.
- **Même style que le N171** (bordeaux, à l'unité) : autre annonce, autres cotes (assise 65-85 cm, socle de 45 cm, repose-pieds en T au lieu de l'anneau).
- **Petite étiquette noire** sous le bas de l'accoudoir en C, sur les images 1, 2, 3 (base des cotes), 6, 9, 11 et 12 : effacée. Fond blanc : `scratchpad 888034603823/retouche_etiquette.py` (bord d'assise reconstruit colonne par colonne) ; profil : bord voisin recopié ; scènes 1 et 12 : `scratchpad 888034603823/inpaint_etiquette.py` (inpainting OpenCV). Avant : `_travail/*-avant-etiquette.png`. Les versions brutes des images 9 et 11 la gardent.
- **Hauteur** : Deux panneaux, îlot (plan d'environ 90 cm, assise 65 cm) et table haute (plan d'environ 105 cm, assise 75 à 80 cm), avec la phrase « Ce tabouret se règle de 65 à 85 cm : il convient aux deux. » Script repris du N171, constantes reprises sur `_travail/06-profil-brut.png` (échelle sur le socle de 45 cm) ; fente de l'accoudoir évidée ; colonne chromée redessinée pleine (reflet blanc) ; socle vu de haut redessiné en cône et plaque plate.
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1089 640 "v:103 à 123 cm:161:545:1050" "v:65 à 85 cm:470:835:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex le 06-12 : le compte 1 a atteint son quota au lancement (trois refus en 11 à 14 s), bascule automatique sur le compte 2, qui a fait les 11 images du premier coup. Synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Image 12 (prise allemande) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîte 51,40,111,100), puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`. Image 1 : prise déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % par `scratchpad 888034603823/marges_doux.py` : même réduction que `_travail/marges.py`, mais les blancs passent à 255 par une rampe douce (220 à 250) au lieu du seuil net à 240, qui laissait un liseré gris à bord dur autour du socle. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- simili cuir rose poudré satiné, dossier rectangulaire capitonné à boutons en losanges, assise capitonnée à boutons, accoudoirs épais en C dont la fente s'ouvre vers l'arrière ;
- vérin, levier, colonne, repose-pieds en T et socle rond chromés ;
- aucune étiquette (après retouche), aucune personne, aucune vue sur l'extérieur, prises françaises.
