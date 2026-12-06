---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar sans dossier : assise rectangulaire en selle (50 x 32 cm, 8 cm d'épaisseur), creusée au milieu du grand côté et relevée aux deux bouts, en simili cuir blanc surpiqué en panneaux avec passepoil ; quatre pieds carrés en métal blanc, ceinture blanche sous l'assise, cadre repose-pieds de quatre traverses ; assise fixe à 61 cm, 40 x 33 cm au sol — lot de 2"
fournisseur: "Temu 609450136062151"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar sans dossier blanc, selle, 61 cm

Nouveau produit N192 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n192.py`, structure reprise du N81 `tabouret-sans-dossier-similicuir-gris-pieds-blancs-61-cm-lot-4` (même forme et mêmes cotes : sans dossier, assise selle, pieds blancs, cadre repose-pieds, fixe à 61 cm) ; matière, couleur, vues et décor réécrits ; guide du N81, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D6, îlot en chêne fumé foncé à retombée, crédence en carreaux beige, sol en pierre claire. Le blanc ressort sur le bois foncé.
- Pichet en céramique blanche mate avec quelques branches d'eucalyptus, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/07` recadrée (0,40,385,790), le tabouret de gauche seul, de trois-quarts sur fond blanc (le lot n'est jamais en référence 1) ;
- 2 : `galerie/05`, deux tabourets blancs devant un îlot ;
- 3 : `galerie/48`, deux tabourets blancs sur fond blanc, autre angle ;
- 5 : `galerie/42`, cotes en pouces du schéma du coloris gris, mêmes cotes (24 = 61 cm, 19,7 x 12,6 = 50 x 32 cm, 3,2 = 8 cm, 15,9 x 13 = 40 x 33 cm) ;
- 6 : `galerie/01` recadrée (0,150,620,550), l'assise blanche de près (macro).

**Cas particuliers :**
- **Même forme que le N81** (gris à pieds blancs) et que le N193 (marron à pieds noirs) : couleurs différentes, pas des doublons.
- **Annonce à 51 photos** avec les coloris marron, noir et gris : seules les photos blanc sur blanc servent.
- **Pas de vue de dos** : image 9 = vue d'un peu plus haut, image 10 = pieds et cadre repose-pieds.
- **Nom de marque** de l'annonce : jamais cité.
- **Hauteur** : Un panneau, îlot (plan de 85 à 90 cm, assise fixe de 61 cm), avec la phrase « Assise fixe à 61 cm : pour un plan de 85 à 90 cm. » Script repris du N81 (pieds blancs sur fond blanc), lancé avec SOL = 1141 et SEAT = 152, graines 640,600 (entre les pieds) et 640,1000 (sous la traverse).
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1055 313 "v:61 cm:244:800:880" "h:50 cm:116:790:160"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex le 06-12 : le compte 1 au quota, bascule automatique sur le compte 2, qui a fait les 11 images du premier coup. Synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Image 12 (prise à clips) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîte 58,153,116,212), puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`. Image 1 : prise déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % par `scratchpad 888034603823/marges_doux.py` : même réduction que `_travail/marges.py`, mais les blancs passent à 255 par une rampe douce (220 à 250) au lieu du seuil net à 240, qui laissait un liseré gris à bord dur autour du socle. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- simili cuir blanc surpiqué en panneaux, passepoil, assise en selle creusée au milieu ;
- quatre pieds carrés en métal blanc, ceinture, cadre repose-pieds de quatre traverses ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
