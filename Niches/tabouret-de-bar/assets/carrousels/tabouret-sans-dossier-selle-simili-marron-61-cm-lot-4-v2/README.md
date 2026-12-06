---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar sans dossier : assise rectangulaire en selle (50 x 32 cm, 8 cm d'épaisseur), creusée au milieu du grand côté et relevée aux deux bouts, en simili cuir marron chocolat surpiqué en panneaux avec passepoil ; quatre pieds carrés en métal noir, ceinture noire sous l'assise, cadre repose-pieds de quatre traverses ; assise fixe à 61 cm, 40 x 33 cm au sol — lot de 4"
fournisseur: "Temu 606632536852378"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar sans dossier marron, selle, 61 cm

Nouveau produit N193 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n193.py`, structure reprise du N81 `tabouret-sans-dossier-similicuir-gris-pieds-blancs-61-cm-lot-4` (même forme et mêmes cotes : sans dossier, assise selle, cadre repose-pieds, fixe à 61 cm) ; matière, couleur, vues et décor réécrits ; guide du N189 (pieds noirs), produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D11, cuisine blanche minimale : îlot blanc mat à plan blanc fin, mur blanc uni, meubles bas blancs sans poignées, parquet de chêne clair. Le marron et le noir ressortent.
- Pichet en céramique blanche mate avec quelques branches d'eucalyptus, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/01` nettoyée (étiquettes de cotes effacées : `ref_n193.py`) puis recadrée (80,150,580,910), le seul tabouret du schéma (le lot de 4 n'est jamais en référence 1) ;
- 2 : `galerie/05`, deux tabourets devant un îlot ;
- 3 : `galerie/12` de l'annonce 609450136062151 (N192), même modèle marron à pieds noirs, deux tabourets sur fond blanc ;
- 5 : `galerie/01`, cotes en pouces (24 = 61 cm, 19,7 x 12,6 = 50 x 32 cm, 3,2 = 8 cm, 15,9 x 13 = 40 x 33 cm) ;
- 6 : `galerie/31` de l'annonce 609450136062151, le coin de l'assise marron de près (macro) ; 7 : `galerie/02`, quatre tabourets (gardée).

**Cas particuliers :**
- **Même forme que le N81** (gris à pieds blancs) et que le N192 (blanc) : couleurs différentes, pas des doublons.
- **Une seule photo sur fond blanc** dans l'annonce (le schéma) : références 3 et 6 tirées de l'annonce du N192, qui montre le même modèle en marron.
- **Pas de vue de dos** : image 9 = trois-quarts, retournée en miroir (Codex l'avait faite sous le même angle que l'image 11 ; produit symétrique ; avant : `_travail/09-vue-plongeante-avant-miroir.png`), image 10 = pieds et cadre repose-pieds.
- **Nom de marque** de l'annonce : jamais cité.
- **Hauteur** : Un panneau, îlot (plan de 85 à 90 cm, assise fixe de 61 cm), avec la phrase « Assise fixe à 61 cm : pour un plan de 85 à 90 cm. » Script repris du N189 (pieds noirs), lancé avec SOL = 1137 et SEAT = 165 (assise en selle : bouts à y 148, creux à y 174), graines 640,600 (entre les pieds) et 640,1000 (sous la traverse).
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1052 630 "v:61 cm:255:815:890" "h:50 cm:190:805:140"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex le 06-12 : le compte 1 au quota, bascule automatique sur le compte 2, qui a fait les 11 images du premier coup. Synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Images 1 (prise hybride à broche et clips) et 12 (prise à clips) : plaques françaises greffées (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîtes 53,90,120,156 et 31,107,86,164), puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % par `scratchpad 888034603823/marges_doux.py` : même réduction que `_travail/marges.py`, mais les blancs passent à 255 par une rampe douce (220 à 250) au lieu du seuil net à 240, qui laissait un liseré gris à bord dur autour du socle. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- simili cuir marron chocolat surpiqué en panneaux, passepoil, assise en selle creusée au milieu ;
- quatre pieds carrés en métal noir, ceinture, cadre repose-pieds de quatre traverses ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
