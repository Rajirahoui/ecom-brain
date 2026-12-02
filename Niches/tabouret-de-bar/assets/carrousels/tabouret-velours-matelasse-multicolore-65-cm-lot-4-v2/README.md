---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours matelassé en carrés, coque d'une pièce à dossier bas, pieds fuselés en acier noir, repose-pieds carré noir, assise fixe à 65 cm, hauteur totale 88 cm — lot de 4 en coloris mélangés (2 terracotta, 1 gris foncé, 1 beige)"
fournisseur: "Temu 608866557333910"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours matelassé, terracotta, gris et beige, 65 cm

Nouveau produit N121 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n121.py`, à partir de celle du N115, même modèle en bleu) ; prompts : `../_outils/carrousel_v2.py`, puis une ligne « COLOURS IN THIS IMAGE » ajoutée à chaque prompt.

**Couleurs par image** (lot mixte, comme le B8) :
- Image 1 : terracotta et gris foncé.
- Image 2 : beige et gris foncé.
- Images 9 et 10 : beige, comme la vraie vue de dos du fournisseur.
- Image 12 : terracotta et beige.
- Toutes les autres : terracotta (2 exemplaires sur 4).

**Décor :** D12, cuisine blanche sans poignées, hautes colonnes en chêne, îlot en chêne clair à plan blanc, trois suspensions plissées. Les trois couleurs ressortent.
- Pichet en céramique blanche avec des branches d'eucalyptus, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/02`, les quatre couleurs sur fond blanc ;
- 2 : `galerie/06`, terracotta de profil ;
- 3 : `galerie/03`, terracotta de face ;
- 4 : `galerie/04`, beige de trois-quarts arrière (vrai dos) ;
- 5 : `galerie/05`, cotes : 88 cm, 39 x 45 ;
- 6 : `galerie/03` recadrée, matelassage terracotta (macro).

**Cas particuliers :**
- **Hauteur d'assise** : le texte du lot écrit « assise H. 88 cm », c'est la hauteur totale ; l'assise est à 65 cm comme le N115.
- **Hauteur fixe** : un panneau Îlot de cuisine (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. » Script repris du N115, `_travail/guide_hauteurs.py`. Sol y = 1162, assise y = 310, seuil 14.
- **Cotes :** 88 cm (hauteur totale) et 65 cm (assise). `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1101 750 "v:88 cm:139:590:1010" "v:65 cm:400:750:880"`.
- **Avis** : carte sur l'image 12, avis réel de ce lot (« Couleur mixte », Virginie W. A., 11-10-2026, 5 étoiles, en français) : « Très bien ». Mots inchangés. Carte : `_travail/carte_avis.py`, y = 330, au centre, au-dessus de l'îlot, loin des assises.
- **Nom de modèle et marque** : jamais cités.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prise de l'image 1 : déjà française, rien à faire.
- Prise du fond de l'image 12 (prise allemande à clips) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 230,303,275,349, puis un flou de 0,8. Avant : `_travail/12-fond-avis-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque d'une pièce en velours, dossier bas, matelassage en carrés, dos lisse ; couleurs du lot respectées image par image ;
- quatre pieds fuselés en acier noir, repose-pieds carré noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
