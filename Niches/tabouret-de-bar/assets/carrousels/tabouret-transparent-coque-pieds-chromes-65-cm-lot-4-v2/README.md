---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à coque d'une pièce en plastique transparent, quatre pieds fins chromés, repose-pieds carré à 16,7 cm, assise fixe à 65 cm, hauteur totale 101,6 cm — lot de 4"
fournisseur: "Temu 609580327270831"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar transparent, pieds chromés, 65 cm

Nouveau produit N124 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n124_n125.py`, à partir de celle du N54) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D19, mur en briques rouges, meubles bas bleu nuit, plan en chêne massif, robinet noir, dalles de pierre gris clair. La coque claire et le chrome ressortent.
- Pichet en céramique blanche avec des branches d'eucalyptus, planche ronde en chêne clair vide.

**Références** :
- 1 : `detail/11` recadrée, coque de près sur ses pieds chromés (texte coupé) ;
- 2 : `detail/02` recadrée, face sur fond blanc (schéma coté, chiffres ignorés) ;
- 3 : `detail/02` recadrée, profil ;
- 5 : `detail/02`, cotes : 101,6 cm, 65 cm, coque 43 x 38, dossier 40,6, profondeur 50,8, repose-pieds 16,7 ;
- 6 : `detail/11` recadrée (macro).

**Cas particuliers :**
- **Même dessin** que le N54 (`../tabouret-coque-transparente-pieds-dores-65-cm-lot-4-v2/`, autre vendeur) ; même fabricant décliné en trois fiches (pieds chromés, dorés, noirs).
- **Matière de la coque** : « plastique transparent » sur la fiche, rien de plus.
- **Pas de vraie vue de dos** : image 9 = trois-quarts droite, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. » Script repris du N54, `_travail/guide_hauteurs.py` (le contour de la coque transparente ferme la silhouette). Sol y = 1212, assise y = 424, seuil 10.
- **Cotes :** 101,6 cm (hauteur totale) et 65 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1090 760 "v:101,6 cm:139:500:1010" "v:65 cm:485:740:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prise de l'image 1 (point entre les trous) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1157,181,1215,239, puis un flou de 0,8.
- Prise de l'image 12 (prise allemande à clips) : même greffe, boîte 1132,53,1185,101, puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque d'une pièce en plastique transparent incolore, dossier incliné au bord roulé ;
- quatre pieds fins chromés, repose-pieds carré ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
