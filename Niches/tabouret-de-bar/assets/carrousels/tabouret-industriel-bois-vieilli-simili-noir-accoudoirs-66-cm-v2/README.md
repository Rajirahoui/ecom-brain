---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar industriel à accoudoirs : dossier bandeau en bois aspect vieilli, assise carrée en similicuir noir, structure en métal noir, piètement en H, assise fixe à 66 cm — lot de 2"
fournisseur: "Temu 606869733081999"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar industriel, bois vieilli et noir, 66 cm

Nouveau produit N123 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n123.py`, accoudoirs reformulés ensuite dans la config) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D17, îlot en terrazzo clair à éclats terracotta, meubles blancs, parquet de chêne. Le bois vieilli et le noir ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Références** (1600 px ramenées à 1000) :
- 1 : `galerie/01`, deux tabourets de trois-quarts (décor ignoré) ;
- 2 : `galerie/03`, deux tabourets vus d'en haut ;
- 3 : `galerie/08` recadrée, un tabouret de face ;
- 6 : encart de `galerie/06`, dossier en bois et manchette (macro).

**Cas particuliers :**
- **Photos du fournisseur** : toutes en situation, d'aspect image de synthèse ; pas de vue sur fond blanc, pas de vraie vue de dos : image 9 = trois-quarts droite, image 10 = gros plan des pieds.
- **Accoudoirs** : de chaque côté, un tube noir légèrement incliné prolonge un pied au-dessus de l'assise jusqu'à un court accoudoir à manchette rembourrée qui rejoint le bout du dossier (prompt « copy this frame EXACTLY as in image 1 »).
- **Cotes** : seule la hauteur d'assise est donnée (66 cm) ; l'image 3 ne porte que « 66 cm ». `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1094 600 "v:66 cm:460:690:900"`.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 66 cm : pour un plan de 90 à 95 cm. » Script repris du N109, `_travail/guide_hauteurs.py`. Sol y = 1192, assise y = 390, seuil 14, graines entre les pieds, entre les traverses, sous elles et sous l'accoudoir.
- **Avis** : carte sur l'image 12, avis réel de ce modèle (« Couleurs rétro, dossier en bois », Sissoko A., 01-10-2026, 5 étoiles, en français) : « Les chaises sont magnifiques. Les assises sont profondes. » Mots inchangés. Carte : `_travail/carte_avis.py`, y = 330.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prise de l'image 1 (prise allemande à clips) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1119,138,1179,196, puis un flou de 0,8. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise du fond de l'image 12 (point entre les trous) : même greffe, boîte 1108,200,1161,253, puis un flou de 0,8. Avant : `_travail/12-fond-avis-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- dossier bandeau incurvé en bois aspect vieilli, fixé par des pattes noires ;
- accoudoirs courts à manchette noire, assise carrée profonde en similicuir noir ;
- quatre pieds noirs, piètement en H ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
