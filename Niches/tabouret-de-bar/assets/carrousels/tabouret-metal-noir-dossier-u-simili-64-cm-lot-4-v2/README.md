---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en métal noir mat : dossier en U (barre haute ronde et épaisse de 50 cm, légèrement cintrée, sur deux montants qui prolongent les pieds arrière) avec deux tiges fines en V ; assise carrée en simili cuir noir rembourré (39 cm de profondeur) sur un fin cadre noir ; quatre pieds fins légèrement fuselés ; traverses repose-pieds à 23 cm ; assise fixe à 64 cm, hauteur totale 95 cm, 50 x 43 cm — lot de 4"
fournisseur: "Temu 609707834068767"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar noir en métal, dossier en U, 64 cm

Nouveau produit N186 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n186.py`, structure reprise du N146 (structure : métal noir, assise fixe) ; produit, vues, matière et décor réécrits ; guide du N185, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D3, îlot cannelé : façade en lames verticales de chêne miel, plan en quartz blanc, mur en enduit beige chaud, meubles bas beiges, deux planches à découper posées contre le mur, larges lames de chêne au sol. Le noir ressort sur le miel et le blanc.
- Petit bol en grès avec trois citrons, deux tasses en céramique blanche vides.

**Références** :
- 1 : `galerie/02` recadrée (42,112,386,760), la face du schéma (un seul tabouret ; le lot de 4 n'est pas en référence 1, sinon l'image des cotes montre le groupe) ;
- 2 : `galerie/04` recadrée (310,95,800,800), trois-quarts rapproché sans les pictos ;
- 3 : `galerie/02` recadrée (448,110,770,752), le profil du schéma ;
- 4 : `galerie/06` recadrée (5,340,430,760), deux tabourets vus de dos ;
- 5 : `galerie/02`, cotes (50, 95, 64, 23, 39, 43 cm) ;
- 6 : `galerie/04` recadrée (310,420,800,800), l'assise (macro) ; 7 : `galerie/01`, le lot de 4 (gardée).

**Cas particuliers :**
- **Vrai dos** sur `galerie/06` : image 9 = dos ; image 10 = gros plan des pieds et des traverses (plus parlant que le dos d'un dossier ajouré).
- **galerie/05 écartée** : contour turquoise publicitaire tracé sur la barre du dossier.
- **Textes anglais** des photos du fournisseur : ignorés.
- **Nom de modèle** de l'annonce : jamais cité.
- **Hauteur** : Un panneau, îlot de cuisine (plan de 90 à 95 cm, assise fixe de 64 cm), avec la phrase « Assise fixe à 64 cm : pour un plan de 90 à 95 cm. » Script repris du N185, lancé avec SOL = 1207 et SEAT = 429 (échelle de la fiche : 95 cm du sol au haut de la barre du dossier), graines 640,700, 640,940 (entre les deux traverses du profil) et 640,1050.
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1096 634 "v:95 cm:176:730:1000" "v:64 cm:468:668:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex le 06-12 : le compte 1 au quota (trois refus en 13 s), bascule automatique sur le compte 2, qui a fait les 11 images du premier coup. Synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Image 12 (prise à clips) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîte 1140,42,1189,98), puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`. Image 1 : prise déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % par `scratchpad 888034603823/marges_doux.py` : même réduction que `_travail/marges.py`, mais les blancs passent à 255 par une rampe douce (220 à 250) au lieu du seuil net à 240, qui laissait un liseré gris à bord dur autour du socle. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- métal noir mat, barre haute ronde et épaisse, deux tiges en V, assise carrée en simili cuir noir sur un fin cadre ;
- quatre pieds fins, traverses basses ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
