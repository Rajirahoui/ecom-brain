---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours matelassé en carrés, coque d'une pièce à dossier bas, dos lisse, quatre pieds fuselés en acier noir, repose-pieds carré noir, assise fixe à 65 cm, hauteur totale 88 cm — lot de 4 couleurs : rose, bleu pastel, gris clair, gris foncé"
fournisseur: "Temu 608866557354070"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours matelassé, rose, bleu pastel et gris, 65 cm

Nouveau produit N136 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n136.py`, reprise du N132, même modèle que les N115, N121 et N132) ; prompts : `../_outils/carrousel_v2.py`, puis une ligne « COLOURS IN THIS IMAGE » ajoutée à chaque prompt.

**Décor :** D20, îlot peint en bleu nuit à plan épais en marbre blanc veiné de gris, meubles blancs, crédence en marbre, parquet en point de Hongrie. Les tons pastel et le noir ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Couleurs, image par image** (lot mixte, comme le N132) : 1 = rose + bleu pastel, 2 = gris clair + gris foncé, 3 et 8 = bleu pastel, 6 = gris clair, 4, 7 et 11 = rose, 9 et 10 = gris foncé (vraie vue de dos du fournisseur en gris foncé), 12 = gris clair + rose.

**Références** (800 px) :
- 1 : `galerie/02`, les quatre couleurs ;
- 2 : `galerie/05`, gris clair de profil ;
- 3 : `galerie/03`, bleu pastel de face ;
- 4 : `galerie/04`, gris foncé de trois-quarts arrière (vrai dos) ;
- 5 : `galerie/06`, cotes : 88, 45, 39 ;
- 6 : `galerie/06` recadrée, matelassage rose (macro).

**Cas particuliers :**
- **Vraie vue de dos** (d'après `galerie/04`) : image 9 = dos, image 10 = gros plan du dos lisse.
- **Hauteur fixe** : un panneau Îlot de cuisine (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. » Script repris du N132, `_travail/guide_hauteurs.py`. Sol y = 1199, assise y = 292, seuil 14, graines 627,650 et 627,1100.
- **Cotes :** 88 cm (hauteur totale) et 65 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1109 790 "v:88 cm:143:620:1010" "v:65 cm:395:790:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 (point entre les trous) et 12 (encoches sur les côtés) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 243,167,310,233 et 46,141,91,188, puis un flou de 0,8 (image 1) et de 1 (image 12). Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque d'une pièce en velours matelassé en carrés, dos lisse, dans les quatre couleurs du lot ;
- quatre pieds fuselés en acier noir, repose-pieds carré noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
