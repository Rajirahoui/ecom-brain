---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar fauteuil en résine HDPE bleu marine aspect bois : dossier haut à quatre lattes verticales entre deux montants carrés sous une traverse haute légèrement cintrée, larges accoudoirs plats à 92 cm, assise à lattes, quatre pieds carrés, cadre en H avec repose-pieds, vis inox apparentes ; assise fixe à 70 cm, hauteur totale 121 cm, 63 x 60 cm — lot de 4"
fournisseur: "Temu 608940645541331"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar d'extérieur bleu marine, 70 cm

Nouveau produit N187 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n187.py`, structure reprise du N18 `tabouret-exterieur-hdpe-noir-accoudoirs-70-cm` (même modèle en noir, mêmes cotes) ; guide du N18, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D13, chêne clair et chevrons : îlot en panneaux de chêne clair à plan blanc épais, meubles bas blancs, mur blanc avec une étagère en chêne clair et deux céramiques crème, parquet en chêne clair posé en chevrons. Le bleu marine ressort.
- Pichet en céramique blanche avec quelques herbes sèches, plateau rond en chêne clair vide.

**Références** :
- 1 : `galerie/08` recadrée (195,112,553,712), le seul tabouret du schéma ; badge « 400 lbs » effacé par recopie le long des bandes (`badge_n187.py`) ; le lot de 4 n'est pas en référence 1 ;
- 2 : `galerie/01`, quatre fauteuils sous un porche (couleur et proportions) ;
- 3 : `galerie/06` recadrée sous le titre, le cadre en H (liseré bleu clair publicitaire ignoré) ;
- 5 : `galerie/08`, cotes en pouces (47,6 = 121 cm, 27,7 = 70 cm, 36,3 = 92 cm) ;
- 6 : `galerie/02` recadrée sous le titre, assise et accoudoirs de près (macro).

**Cas particuliers :**
- **Même modèle que le N18** en noir : mêmes cotes, configuration et guide repris. Dossier à **quatre** lattes (compté sur `galerie/08` et `02`), la configuration du N18 en disait cinq.
- **Usage intérieur et extérieur**, toutes les photos du fournisseur dehors : montré en intérieur (règle : pas de vue extérieure).
- **Pas de vue de dos** : image 9 = trois-quarts droite, retournée en miroir (Codex l'avait faite sous le même angle que l'image 11 ; produit symétrique ; avant : `_travail/09-trois-quarts-droite-avant-miroir.png`), image 10 = pieds et cadre en H.
- **Image 7 régénérée** : le premier essai était décentré, le fauteuil coupé à droite avec un grand vide à gauche (gardé dans `_travail/`).
- **Nom de modèle** de l'annonce : jamais cité.
- **Hauteur** : Un panneau, îlot de bar (plan de 95 à 100 cm, assise fixe de 70 cm), avec la phrase « Assise fixe à 70 cm : pour un plan de 95 à 100 cm. » Script du N18, lancé avec SOL = 1197 et SEAT = 524 (échelle de la fiche : 121 cm du sol au haut du dossier), graines 624,450 (sous l'accoudoir), 624,780, 624,960 et 624,1080 (sous la traverse basse : ombre au sol).
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1122 345 "v:121 cm:155:580:1010" "v:70 cm:570:775:890"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex le 06-12 : le compte 1 au quota (trois refus en 13 s), bascule automatique sur le compte 2, qui a fait les 11 images du premier coup, puis l'image 7 régénérée. Synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Image 12 (prise à clips) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîte 1117,91,1180,152), puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`. Image 1 : prise déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % par `scratchpad 888034603823/marges_doux.py` : même réduction que `_travail/marges.py`, mais les blancs passent à 255 par une rampe douce (220 à 250) au lieu du seuil net à 240, qui laissait un liseré gris à bord dur autour du socle. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- résine HDPE bleu marine mat aspect bois, dossier à quatre lattes, accoudoirs larges et plats, assise à lattes, vis inox ;
- quatre pieds carrés, cadre en H avec repose-pieds ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
