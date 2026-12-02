---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à coque d'une pièce en plastique transparent, quatre pieds fins dorés, repose-pieds carré à 16,7 cm, assise fixe à 65 cm, hauteur totale 101,6 cm — lot de 2"
fournisseur: "Temu 609636967152014"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar transparent, pieds dorés, 65 cm

Nouveau produit N125 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n124_n125.py`, à partir de celle du N54) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D6, cuisine en bois foncé, îlot à plan cascade en bois foncé, quatre suspensions bois et blanc, crédence en carreaux beiges, sol en pierre claire. La coque claire et l'or ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : coque de près sur pieds dorés, reprise du N54 (même modèle, même finition) ;
- 2 : `detail/04` recadrée, face sur fond blanc (schéma coté, chiffres ignorés) ;
- 3 : `detail/04` recadrée, profil ;
- 5 : `detail/04`, cotes : 101,6 cm, 65 cm, coque 43 x 38, dossier 40,6, profondeur 50,8, repose-pieds 16,7 ;
- 6 : coque de près, reprise du N54 (macro).

**Cas particuliers :**
- **Même dessin** que le N54 (`../tabouret-coque-transparente-pieds-dores-65-cm-lot-4-v2/`, autre vendeur) ; même fabricant décliné en trois fiches (pieds chromés, dorés, noirs).
- **Matière de la coque** : « plastique transparent » sur la fiche, rien de plus.
- **Pas de vraie vue de dos** : image 9 = trois-quarts droite, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. » Script repris du N54, `_travail/guide_hauteurs.py` (le contour de la coque transparente ferme la silhouette). Sol y = 1196, assise y = 440, seuil 10.
- **Cotes :** 101,6 cm (hauteur totale) et 65 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1070 760 "v:101,6 cm:133:520:1010" "v:65 cm:480:745:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (prises allemandes à clips) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 55,246,103,293 et 430,231,466,267, puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque d'une pièce en plastique transparent incolore, dossier incliné au bord roulé ;
- quatre pieds fins dorés, repose-pieds carré ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
