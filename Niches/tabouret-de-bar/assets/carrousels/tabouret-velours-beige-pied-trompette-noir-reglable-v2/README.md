---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours beige grisé (grège clair) : coque enveloppante d'une pièce, dossier de 22 cm qui descend en deux petits accoudoirs arrondis, intérieur lisse, extérieur surpiqué en losanges, passepoil le long des bords ; assise rembourrée 40 x 35 cm ; colonne noire à vérin, levier, repose-pieds en boucle et socle rond de 45 cm en trompette noirs, assise réglable de 64 à 84 cm, hauteur totale 86 à 106 cm — à l'unité"
fournisseur: "Temu 604337245917797"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar velours beige réglable, pied trompette noir

Nouveau produit N177 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n177.py`, structure reprise du N172 (simili rouge brique, réglable, colonne noire à repose-pieds en boucle, guide à deux panneaux), produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D19, mur de briques, meubles bas bleu nuit, îlot bleu nuit à plan en chêne massif, sol en grandes dalles de pierre grise. Le beige et le noir ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/05`, trois-quarts sur fond blanc ;
- 2 : `galerie/01`, trois-quarts en situation ;
- 3 : `galerie/04`, la coque de près (losanges) ;
- 4 : `detail/05`, trois-quarts arrière de près (vrai dos) ;
- 5 : `galerie/02`, schéma coté ;
- 6 : `galerie/04` recadrée (40,250,640,850), les losanges (macro).

**Cas particuliers :**
- **Pivot** annoncé : jamais montré ni décrit (règle de Raji).
- **Pas de vue de dos entière** : image 9 = trois-quarts droite ; image 10 = gros plan du dos (le dos réel existe de près, `detail/05`).
- **Vendu à l'unité.**
- **Hauteur** : Deux panneaux, îlot (plan d'environ 90 cm, assise 64 à 65 cm) et table haute (plan d'environ 105 cm, assise 75 à 80 cm), avec la phrase « Ce tabouret se règle de 64 à 84 cm : il convient aux deux. » Script repris du N172, constantes reprises sur `_travail/06-profil-brut.png` (échelle sur le socle de 45 cm, contrôlée par le dossier) ; boucle du repose-pieds évidée ; socle vu de haut redessiné en cône court et plaque plate.
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1128 560 "v:86 à 106 cm:185:560:1050" "v:64 à 84 cm:547:755:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 06-12 (11 images du premier coup), synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Image 1 : prise déjà française (terre en haut), laissée telle quelle. Image 12 (prise sans terre) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîte 1145,80,1191,127), puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % par `scratchpad 888034603823/marges_doux.py` : même réduction que `_travail/marges.py`, mais les blancs passent à 255 par une rampe douce (220 à 250) au lieu du seuil net à 240, qui laissait un liseré gris à bord dur autour du socle. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- velours beige grisé, coque enveloppante à petits accoudoirs, intérieur lisse, extérieur surpiqué en losanges, passepoil ;
- colonne noire à vérin, levier noir, repose-pieds en boucle noir, socle rond noir en trompette ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
