---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours vert : assise ronde rembourrée avec un petit dossier enveloppant de 11,5 cm, quatre pieds fuselés en métal noir, anneau repose-pieds noir à 27,3 cm, assise fixe à 69,5 cm, hauteur totale 78,5 cm — lot de 2"
fournisseur: "Temu 601099625437255"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours vert, petit dossier, 69,5 cm

Nouveau produit N143 : la fiche existait dans le vault, pas sur la boutique. Même annonce que les N141 à N143 (noir, gris foncé, vert). Configuration : `_travail/config.json` (`scratchpad/cfg_n141_143.py vert`, structure reprise du N127, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D24, îlot en pierre grise brute, plan arrière en pierre, mur habillé de tasseaux de chêne, grandes dalles grises au sol. Le vert profond et le noir ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** (1600 px ramenées à 1000) :
- 1 : `galerie/13`, vert de trois-quarts sur fond blanc ;
- 2 : `galerie/14`, deux verts ;
- 3 : `galerie/15` recadrée, profil (version noire : forme seulement) ;
- 5 : `galerie/03`, cotes : 78,5, 69,5, 37,5 x 40, 11,5, 27,3, 36,5 ;
- 6 : `galerie/13` recadrée, assise et petit dossier (macro).

**Cas particuliers :**
- **Rotation** montrée par le fournisseur : ni montrée ni écrite (règle de Raji).
- **Pas de vue de dos en vert** : image 9 = trois-quarts droite, image 10 = gros plan des pieds. Le profil de référence est celui du noir (forme seulement).
- **Hauteur fixe** : un panneau Îlot de bar (plan de 95 à 100 cm, fiche) avec la phrase « Assise fixe à 69,5 cm : pour un plan de 95 à 100 cm. » Script repris du N127, `_travail/guide_hauteurs.py`. Sol y = 1170, assise y = 232, seuil 14, graines 627,700 et 627,1100.
- **Cotes :** 78,5 cm (hauteur totale) et 69,5 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1084 780 "v:78,5 cm:166:620:1010" "v:69,5 cm:285:740:880"`.
- **Avis** (image 12) : avis n° 2 de l'annonce (`refs/temu-601099625437255/avis.md`), 5 étoiles, en français, coloris noir : « Rien à dire très belle chaise , facile à monter ». Texte entier, mots et ponctuation inchangés, rien sur la couleur. L'avis n° 1 (gris foncé) parle d'une hauteur décevante : écarté ; les autres avis sont en italien, espagnol, anglais ou allemand. Carte (`_travail/carte_avis.py`) posée sur la façade de l'îlot (y = 560).
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises de l'image 1 (prise allemande) et du fond de l'image 12 (point entre les trous) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 1121,130,1186,195 et 1137,228,1196,286, puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- assise ronde rembourrée en velours vert, petit dossier bas enveloppant ;
- quatre pieds fuselés en métal noir, anneau repose-pieds noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
