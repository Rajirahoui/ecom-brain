---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar : dossier arrondi en cannage de rotin cerclé de bois courbé ton miel, porté par deux tubes noirs, assise en simili cuir noir sur une coque en bois courbé, structure et repose-pieds en métal noir, assise fixe à 65,5 cm, hauteur totale 94 cm — lot de 2"
fournisseur: "Temu 608845082540674"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar cannage et simili noir, métal noir, 65,5 cm

Nouveau produit N146 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n146.py`, structure reprise du N145, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D1, meubles bas vert sauge, crédence en zellige blanc, étagère en chêne, îlot sauge à plan en chêne épais, parquet de chêne clair. Le noir, le miel et le rotin ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Références** (1500 px ramenées à 1000) :
- 1 : `galerie/03`, deux tabourets sur fond blanc ;
- 2 : `galerie/02` recadrée, trois-quarts du schéma (cotes ignorées) ;
- 3 : `galerie/01`, quatre tabourets autour d'une table (décor ignoré) ;
- 5 : `galerie/02`, cotes : 94, 65,5, assise 41 x 37, 45 x 45 ;
- 6 : `galerie/03` recadrée sur le dossier (macro).

**Cas particuliers :**
- **Trois photos seulement** chez le fournisseur (scène, schéma, fond blanc).
- **Autre modèle** que le cannage simili marron à cadre noir (96,5 cm) : ici 94 cm, 45 x 45 (fiche).
- **Pas de vue de dos ni de profil** : image 9 = trois-quarts droite, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau Îlot de cuisine (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65,5 cm : pour un plan de 90 à 95 cm. » Script repris du N145, `_travail/guide_hauteurs.py`. Sol y = 1201, assise y = 372, seuil 24, graines 627,700, 627,900, 560,1100, 700,1100, 627,1050, 627,1150 et 600,1180 (l'ombre sous le tabouret laissait des points).
- **Cotes :** 94 cm (hauteur totale) et 65,5 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1099 780 "v:94 cm:137:640:1010" "v:65,5 cm:432:760:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (prises allemandes) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 72,210,140,278 et 58,126,99,172, puis un flou de 0,8 (image 1) et de 1,4 (image 12). Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- dossier arrondi en cannage de rotin dans un cadre en bois courbé ton miel, porté par deux tubes noirs ;
- assise en simili cuir noir sur une coque en bois courbé ;
- quatre pieds et barres repose-pieds en métal noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
