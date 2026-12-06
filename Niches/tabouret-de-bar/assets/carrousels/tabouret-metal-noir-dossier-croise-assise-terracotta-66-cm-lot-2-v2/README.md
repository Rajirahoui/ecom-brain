---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en métal noir mat : dossier haut (38 x 39 cm) à bandeau plat cintré et deux plats croisés en X, entre deux montants qui prolongent les pieds arrière ; assise carrée en simili cuir terracotta effet vieilli (41 x 41 cm) sur un fin cadre noir ; quatre pieds droits ; traverses repose-pieds à 19 cm ; assise fixe à 66 cm, hauteur totale 104,5 cm — lot de 2"
fournisseur: "Temu 609381953444709"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar noir et terracotta à dossier croisé

Nouveau produit N189 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n189.py`, structure reprise du N186 (structure : métal noir, assise fixe, vrai dos, 10 = pieds) ; produit, vues, matière et décor réécrits ; guide du N186, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D17, terrazzo : îlot en terrazzo clair à éclats terracotta, murs et meubles bas blancs, parquet de chêne clair. Le noir et le terracotta ressortent.
- Pichet en céramique blanche avec quelques herbes sèches, deux tasses en céramique blanche vides.

**Références** :
- 1 : `galerie/08` nettoyée (étiquettes de cotes 15.5, 26, 7.5, 16.14 et 41.2 effacées, lignes de cote pointillées blanchies : `ref1_n189.py`) puis recadrée (62,50,505,790), un seul tabouret de face ;
- 2 : `galerie/06`, trois tabourets devant un plan ;
- 3 : `galerie/03` recadrée (0,0,800,740) sans le texte, assise et croix de près ;
- 4 : `galerie/01`, deux tabourets vus de dos à trois-quarts ;
- 5 : `galerie/08`, cotes en pouces (41,2 = 104,5 cm, 26 = 66 cm, 7,5 = 19 cm) ;
- 6 : `galerie/03` recadrée (80,80,780,560), l'assise (macro) ; 7 : `galerie/07`, quatre tabourets (gardée).

**Cas particuliers :**
- **Aucune photo sur fond blanc** : référence 1 = le schéma des cotes nettoyé, jamais une photo de groupe.
- **galerie/04 écartée** : collage avec les jambes d'une personne.
- **Vrai dos** sur `galerie/01` : image 9 = dos ; image 10 = pieds et traverses (traverse avant, traverse arrière et barre centrale).
- **Plan conseillé** : la fiche reprend le fabricant (89 à 109 cm, trop large) ; le guide s'en tient à la règle des 25 à 30 cm, 91 à 96 cm.
- **Textes italiens et anglais** des photos du fournisseur : ignorés. **Nom de modèle** de l'annonce : jamais cité.
- **Hauteur** : Un panneau, îlot de cuisine (plan de 91 à 96 cm, assise fixe de 66 cm), avec la phrase « Assise fixe à 66 cm : pour un plan de 91 à 96 cm. » Script repris du N186, lancé avec SOL = 1176 et SEAT = 456 (échelle de la fiche : 104,5 cm du sol au haut du dossier), graines 640,750 (entre les pieds, sous l'assise) et 640,1100 (sous la traverse).
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1125 445 "v:104,5 cm:120:575:1030" "v:66 cm:490:790:900"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex le 06-12 : le compte 1 au quota, bascule automatique sur le compte 2, qui a fait les 11 images du premier coup. Synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Image 12 (prise à clips) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîte 50,65,107,123), puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`. Image 1 : prise déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % par `scratchpad 888034603823/marges_doux.py` : même réduction que `_travail/marges.py`, mais les blancs passent à 255 par une rampe douce (220 à 250) au lieu du seuil net à 240, qui laissait un liseré gris à bord dur autour du socle. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- métal noir mat, dossier haut à bandeau cintré et croix en X, montants dans le prolongement des pieds arrière, assise carrée en simili cuir terracotta effet vieilli sur un fin cadre ;
- quatre pieds droits, traverses basses ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
