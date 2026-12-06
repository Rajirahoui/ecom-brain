---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar sans dossier : assise en selle rembourrée en simili cuir vert foncé effet vieilli (44,5 x 44,5 cm), arrière relevé en petit rebord arrondi avec une couture, creux au milieu, avant arrondi qui retombe ; quatre pieds carrés en bois teinté noir légèrement écartés, traverses repose-pieds à 23 cm ; assise fixe à 66,5 cm, 72 cm au haut du rebord — lot de 4"
fournisseur: "Temu 607527332855816"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar vert, assise selle, bois noir, 66,5 cm

Nouveau produit N190 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n190.py`, structure reprise du N88 `tabouret-sans-dossier-selle-similicuir-noir-71-cm` (structure : sans dossier, assise selle en simili, 9 = vue plongeante) ; produit, vues, matière et décor réécrits ; guide du N189, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D25, damier beige : îlot en enduit blanc cassé à plan enduit, mur en enduit avec deux étagères en bois foncé et quelques céramiques crème, sol en grands carreaux crème et beige posés en damier. Le vert et le noir ressortent.
- Pichet en céramique crème avec quelques herbes sèches, planche ronde en bois foncé vide.

**Références** :
- 1 : `galerie/09` recadrée (250,200,1000,1000), un seul tabouret vert de trois-quarts (le lot de 4 n'est jamais en référence 1) ;
- 2 : `galerie/05`, deux tabourets verts sur fond blanc ;
- 3 : `galerie/12` recadrée (380,600,900,1300), le tabouret vert seul devant un îlot (la personne assise sur l'autre est hors cadre) ;
- 5 : `galerie/04`, cotes en pouces (26,2 = 66,5 cm, 28,3 = 72 cm, 17,5 = 44,5 cm, 9,1 = 23 cm) ;
- 6 : `galerie/05` recadrée (220,380,800,700), l'assise de près (macro).

**Cas particuliers :**
- **Même modèle en marron et en noir** plus loin dans la file (autres annonces) : couleurs différentes, pas des doublons.
- **Photos des autres couleurs** (noir, marron), comparatif bois/métal et photo avec une personne : écartés ou recadrés.
- **Pas de vue de dos** : image 9 = vue d'un peu plus haut, image 10 = pieds et traverses.
- **Plan conseillé** : la fiche reprend le fabricant (86 à 97 cm) ; le guide s'en tient à la règle des 25 à 30 cm, 92 à 97 cm.
- **Nom de marque** de l'annonce : jamais cité.
- **Hauteur** : Un panneau, îlot de cuisine (plan de 92 à 97 cm, assise fixe de 66,5 cm), avec la phrase « Assise fixe à 66,5 cm : pour un plan de 92 à 97 cm. » Script repris du N189, lancé avec SOL = 1172 et SEAT = 176 (échelle de la fiche : 72 cm du sol au haut du rebord arrière), graines 640,600 (entre les pieds) et 640,1050 (sous la traverse).
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1087 390 "v:72 cm:211:490:1010" "v:66,5 cm:278:735:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex le 06-12 : le compte 1 au quota, bascule automatique sur le compte 2, qui a fait les 11 images du premier coup. Synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Image 12 (prise à clips) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîte 49,162,107,229), puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`. Image 1 : prise déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % par `scratchpad 888034603823/marges_doux.py` : même réduction que `_travail/marges.py`, mais les blancs passent à 255 par une rampe douce (220 à 250) au lieu du seuil net à 240, qui laissait un liseré gris à bord dur autour du socle. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- simili cuir vert bouteille effet vieilli, rebord arrière arrondi avec couture, avant qui retombe ;
- quatre pieds carrés en bois teinté noir, traverses basses ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
