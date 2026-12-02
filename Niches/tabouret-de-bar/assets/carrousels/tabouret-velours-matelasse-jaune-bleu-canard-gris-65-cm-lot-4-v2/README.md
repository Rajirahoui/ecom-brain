---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours matelassé en carrés, coque d'une pièce à dossier bas, dos lisse, quatre pieds fuselés en acier noir, repose-pieds carré noir, assise fixe à 65 cm, hauteur totale 88 cm — lot de 4 couleurs : jaune, bleu canard, gris clair, gris foncé"
fournisseur: "Temu 608866557355987"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours matelassé, jaune, bleu canard et gris, 65 cm

Nouveau produit N132 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n132.py`, reprise du N121, même modèle que le N115) ; prompts : `../_outils/carrousel_v2.py`, puis une ligne « COLOURS IN THIS IMAGE » ajoutée à chaque prompt.

**Décor :** D5, meubles en noyer à poignées laiton, péninsule en noyer à plan blanc fin, mur blanc, grands carreaux gris clair au sol. Les velours et le noir ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Couleurs, image par image** (lot mixte, comme le N121) : 1 = jaune + bleu canard, 2 = gris clair + gris foncé, 3, 4 et 8 = bleu canard, 6 = gris foncé, 7, 9 et 10 = jaune (vraie vue de dos du fournisseur en jaune), 11 = gris clair, 12 = gris foncé + jaune.

**Références** :
- 1 : `galerie/02`, les quatre couleurs ;
- 2 : `galerie/05`, gris foncé de profil ;
- 3 : `galerie/03`, bleu canard de face ;
- 4 : `galerie/04`, jaune de trois-quarts arrière (vrai dos) ;
- 5 : `galerie/06`, cotes : 88, 43, 35,5 ;
- 6 : `galerie/03` recadrée, matelassage bleu canard (macro).

**Cas particuliers :**
- **Vraie vue de dos** (d'après `galerie/04`) : image 9 = dos, image 10 = gros plan du dos lisse.
- **Hauteur fixe** : un panneau Îlot de cuisine (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. » Script repris du N121, `_travail/guide_hauteurs.py`. Sol y = 1190, assise y = 303, seuil 14, graines 627,627 et 627,1019.
- **Cotes :** 88 cm (hauteur totale) et 65 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1099 800 "v:88 cm:143:620:1010" "v:65 cm:393:800:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prise de l'image 12 (broche en haut et en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1122,91,1175,148, puis un flou de 1 (prise hors de la zone nette). Avant : `_travail/12-situation-avant-prise.png`. Prise de l'image 1 : déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque d'une pièce en velours matelassé en carrés, dos lisse, dans les quatre couleurs du lot ;
- quatre pieds fuselés en acier noir, repose-pieds carré noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
