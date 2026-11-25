---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar sans dossier, assise selle incurvée en similicuir noir, quatre pieds fins en métal noir, traverses repose-pieds sur deux hauteurs, hauteur fixe de 71,5 cm — lot de 2"
fournisseur: "Temu 607161790875566"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar sans dossier noir, assise selle, 71,5 cm

Nouveau produit N88 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D17, îlot habillé de terrazzo crème à éclats terracotta, noirs et gris, meubles blancs sans poignée, parquet en chêne. Le noir ressort.
- Pichet en céramique blanche avec des brins d'eucalyptus, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/02`, deux tabourets sur fond blanc ;
- 2 : `galerie/02` recadrée, un tabouret ;
- 3 : `galerie/03`, deux tabourets à un îlot (décor ignoré) ;
- 5 : `galerie/01`, cotes : 71,5 cm, assise 45 x 36, 43 x 45 au sol, traverses à 20 et 23 cm ;
- 6 : `galerie/02` recadrée, assise de près (macro).
- Seulement 3 photos distinctes chez le fournisseur.

**Cas particuliers :**
- **Pivot** éventuel : jamais montré ni décrit (règle de Raji).
- **Sans dossier** : image 9 = vue plongeante, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau « Bar » (plan de 100 à 110 cm, fiche) avec la phrase « Assise fixe à 71,5 cm : pour un bar de 100 à 110 cm. »
  - Script repris du N80, pour le métal noir (`_travail/guide_hauteurs.py`).
  - Graines entre les pieds, entre les deux traverses (sinon l'espace se remplissait), sous les traverses et dans l'ombre au sol. Sol y = 1124, haut de la selle y = 145.
- **Cotes :** une seule, « 71,5 cm » (hauteur au bout relevé de la selle), du fournisseur. L'assise est vue en biais : une cote de largeur tomberait de travers.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex, le 25-11 : compte 1, puis compte 2 quand le compte 1 a atteint son quota. Les images 2, 4, 6, 7 et 8 ont été récupérées dans `generated_images` : Codex était resté bloqué après la génération (code 124 à 450 s). Les images 9, 10, 11 et 12 viennent du compte 2.

**Retouches :**
- Prise de l'image 1 (prise allemande à clips) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 485,187,543,246. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (point entre les trous) : même greffe, boîte 77,57,132,115, puis un flou de 0,9. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- assise selle en similicuir noir, creusée au milieu et relevée aux deux bouts ;
- petite plaque carrée noire sous l'assise ;
- quatre pieds fins en tube rond noir, évasés, traverses sur deux hauteurs ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-sans-dossier-noir-assise-selle-lot-de-2`, 12 images, `gid://shopify/Product/16415400067397`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
