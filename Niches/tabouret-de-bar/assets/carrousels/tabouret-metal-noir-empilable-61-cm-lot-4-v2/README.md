---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar empilable sans dossier, style atelier, tout en métal noir, assise carrée à poignée découpée, assise fixe à 61 cm — lot de 4"
fournisseur: "Temu 609024128958007"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar empilable en métal noir, 61 cm

Nouveau produit N80 : la fiche existait dans le vault, pas sur la boutique. Version 61 cm du modèle 76 cm déjà en brouillon (`../tabouret-metal-noir-empilable-76-cm-lot-4-v2/`). Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D25, sol en damier crème et beige, comptoir en enduit blanc cassé, étagères en bois. Le noir ressort.
- Pichet en céramique blanche avec des brins d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/02`, quatre tabourets sur fond blanc ;
- 2 : `galerie/01`, quatre tabourets dans une cuisine (décor ignoré) ;
- 3 : `galerie/04` recadrée, un tabouret de trois-quarts ;
- 5 : `galerie/04`, cotes : 61 cm, 30 x 30, 40 x 40, repose-pieds à 18 cm ;
- 6 : `galerie/02` recadrée, assise de près (macro).
- `galerie/03` (avec une personne) : pas jointe.

**Cas particuliers :**
- **Sans dossier**, piètement identique sur ses quatre faces : image 9 = vue plongeante, image 10 = gros plan des pieds.
- **Style** des chaises d'atelier en métal : aucun nom de marque, ni sur la fiche ni dans les images.
- **Hauteur fixe** : un panneau Îlot (plan de 85 à 90 cm, fiche) avec la phrase « Assise fixe à 61 cm : pour un plan de 85 à 90 cm. »
  - Script repris du N65, pour les pieds en métal noir (`_travail/guide_hauteurs.py`).
  - Graines entre les pieds, sous la traverse et entre la ceinture et le croisillon. Sol y = 1139, assise y = 147.
- **Cotes :** une seule, « 61 cm » (hauteur d'assise), du fournisseur. La vue est de trois-quarts : une cote au sol de 40 cm tomberait sur la diagonale. La cote du repose-pieds (18 cm) chevauchait un pied : retirée.
- **Avis** : un seul, 5 étoiles, sans texte. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 25-11. Les images 1, 3 (après deux essais), 7, 9, 10, 11 et 12 ont été récupérées dans `generated_images` : Codex était resté bloqué après la génération (code 124 à 450 s). L'image 4 est sortie au deuxième essai.

**Retouches :**
- Prise de l'image 1 (point entre les trous) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 55,289,112,346. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (point au centre, marque en bas) : même greffe, boîte 78,201,140,262, puis un flou de 0,9. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- métal noir mat, assise carrée à rebord roulé et poignée découpée ;
- quatre pieds évasés en tôle pliée, avec leur fente vers le bas ;
- croisillon sous l'assise, traverses repose-pieds sur les quatre côtés, patins noirs ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-metal-noir-empilable-61-cm-lot-de-4`, 12 images, `gid://shopify/Product/16414501896517`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
