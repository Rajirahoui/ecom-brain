---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours bleu pétrole matelassé en carrés, coque d'une pièce à dossier bas, pieds fuselés en acier noir, repose-pieds carré noir, assise fixe à 65 cm, hauteur totale 88 cm — lot de 4"
fournisseur: "Temu 608866557375344"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar bleu en velours matelassé, 65 cm

Nouveau produit N115 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n115.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D23, cuisine blanc chaulé sous des poutres foncées, îlot en bois blanchi à plan en bois, sol en tomettes, suspensions en fibre tressée. Le bleu ressort.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/04` recadrée, trois-quarts sur fond blanc (cotes coupées) ;
- 2 : `galerie/02`, quatre tabourets sur fond blanc ;
- 3 : `galerie/03`, de face ;
- 4 : `galerie/05`, trois-quarts arrière (vrai dos) ;
- 5 : `galerie/04`, cotes : 88 cm, 43 x 35,5 ;
- 6 : `galerie/06`, matelassage de près (macro).

**Cas particuliers :**
- **Même famille** que les velours capitonnés 76 cm (rose foncé N38, vert foncé N20) : configuration reprise du N38, ici en 65 cm et en bleu.
- **Vraie vue de dos** (d'après `galerie/05`) : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot de cuisine (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. » Script repris du N14 (velours, pieds noirs, 65 cm), `_travail/guide_hauteurs.py`. Graines entre les pieds, au-dessus et au-dessous du repose-pieds. Sol y = 1176, assise y = 330, seuil 14.
- **Cotes :** 88 cm (hauteur totale, schéma) et 65 cm (assise, texte du fournisseur). `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1103 660 "v:88 cm:172:700:1010" "v:65 cm:416:720:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Nom de modèle et marque** de l'annonce : jamais cités.

**Moteur :** Codex compte 1, le 02-12. Images 8 à 12 refaites après un rebase de la synchro git qui avait retiré les prompts du disque. Image 8 refaite une fois de plus : le velours y virait au vert sarcelle (version écartée : `_travail/_v1-08/08-face-sarcelle.png`) ; le prompt 08 précise « the blue side of petrol, never a green-blue ».

**Retouches :**
- Prises des images 1 et 12 (point entre les trous) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 1099,284,1159,343 et 1161,262,1214,320, puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8 et 11 ramenées à 80 % (`_travail/marges.py`), la 9 y était déjà. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque d'une pièce en velours bleu pétrole, dossier bas évasé, matelassage en carrés sur le dossier et l'assise, dos lisse ;
- quatre pieds fuselés en acier noir, repose-pieds carré noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
