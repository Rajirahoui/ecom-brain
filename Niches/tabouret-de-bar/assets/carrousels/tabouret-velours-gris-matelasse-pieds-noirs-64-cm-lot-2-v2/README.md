---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours gris matelassé en carrés, coque d'une pièce à petit dossier, dos lisse à passepoil, quatre pieds fuselés en métal noir, repose-pieds carré noir à 26,5 cm, assise fixe à 64,5 cm, hauteur totale 88 cm — lot de 2"
fournisseur: "Temu 609770647988566"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours gris matelassé, 64,5 cm

Nouveau produit N135 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n135.py`, reprise du N115, même dessin, autre fabricant) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D3, îlot en chêne miel cannelé, plan en quartz blanc, mur en enduit beige chaud, deux planches à découper posées contre le mur, larges lames de chêne, lumière d'après-midi. Le gris et le noir ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Références** (2000 px ramenées à 1000) :
- 1 : `galerie/01`, deux tabourets de trois-quarts sur fond blanc ;
- 2 : `galerie/05`, deux tabourets de face ;
- 3 : `detail/06`, profil de l'assise ;
- 4 : `detail/05`, dos de près (vrai dos) ;
- 5 : `galerie/04`, cotes : 88, 64,5, 26,5, assise 42,5 x 35, 45 x 47 ;
- 6 : `galerie/01` recadrée, matelassage (macro).

**Cas particuliers :**
- **Quadrillage** : quatre colonnes et trois rangées de carrés sur le dossier, comme les photos du fournisseur.
- **Vraie vue de dos** (d'après `detail/05`) : image 9 = dos, image 10 = gros plan du dos lisse à passepoil.
- **Hauteur fixe** : un panneau Îlot de cuisine (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 64,5 cm : pour un plan de 90 à 95 cm. » Script repris du N115, `_travail/guide_hauteurs.py`. Sol y = 1212, assise y = 312, seuil 14, graines 627,650 et 627,1100.
- **Cotes :** 88 cm (hauteur totale) et 64,5 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1119 790 "v:88 cm:174:620:1010" "v:64,5 cm:426:790:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (prises allemandes) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 267,119,312,167 et 57,99,109,151, puis un flou de 1. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque d'une pièce en velours gris moyen matelassé en carrés, petit dossier, dos lisse à passepoil ;
- quatre pieds fuselés en métal noir, repose-pieds carré noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
