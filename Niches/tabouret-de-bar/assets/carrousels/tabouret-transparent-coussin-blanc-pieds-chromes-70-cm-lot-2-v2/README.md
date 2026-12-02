---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à coque d'une pièce en plastique transparent à fin relief vertical, coussin blanc posé sur l'assise, quatre pieds fins chromés évasés sur une plaque chromée, repose-pieds carré chromé à 24,8 cm, assise fixe à 69,8 cm, hauteur totale 96,5 cm — lot de 2"
fournisseur: "Temu 609617102918987"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar transparent, coussin blanc, pieds chromés, 69,8 cm

Nouveau produit N134 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n134.py`, structure du N124 réécrite : coussin, relief, pieds évasés sur plaque) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D26, îlot à lattes verticales de noyer, plan épais en travertin, crédence et plan arrière en travertin, meubles en chêne, grandes dalles claires, lumière dorée du soir. La coque claire, le blanc et le chrome ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** (toutes les photos du fournisseur portent un texte allemand ou une main : recadrées) :
- 1 : `galerie/02` recadrée, deux tabourets (sans la quincaillerie ni le texte) ;
- 2 : `galerie/01` recadrée, trois-quarts (schéma coté, chiffres ignorés) ;
- 3 : `galerie/10` recadrée, pieds et plaque sous l'assise ;
- 5 : `galerie/01`, cotes : 96,5, 69,8, 24,8, assise 38 x 33 ;
- 6 : `galerie/09` recadrée sans la main, coque et coussin (macro).

**Cas particuliers :**
- **Autre modèle** que les N124-N126 : coussin blanc, relief vertical dans la coque, pieds évasés vissés sur une plaque.
- **Pas de vue de dos** : image 9 = trois-quarts droite, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 95 à 100 cm, fiche) avec la phrase « Assise fixe à 69,8 cm : pour un plan de 95 à 100 cm. » Script repris du N124, `_travail/guide_hauteurs.py`. Sol y = 1206, assise y = 307, seuil 10, graines 627,697 et 627,1045 (le contour de la coque ferme la silhouette).
- **Cotes :** 96,5 cm (hauteur totale) et 69,8 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1116 720 "v:96,5 cm:136:600:1010" "v:69,8 cm:405:700:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 (petite encoche en bas) et 12 (point entre les trous, encoches sur les côtés) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 1000,192,1054,244 et 1161,131,1203,180, puis un flou de 0,8 (image 1) et de 1,2 (image 12, prise hors de la zone nette). Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque d'une pièce en plastique transparent à fin relief vertical, coussin blanc posé sur l'assise ;
- quatre pieds fins chromés évasés, vissés sur une plaque chromée, repose-pieds carré chromé ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
