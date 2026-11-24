---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar pliant en teck massif, dossier et assise à lattes, piètement en X, repose-pieds avant, assise fixe à 76 cm — lot de 2"
fournisseur: "Temu 603574889226832"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar pliant en teck avec dossier, 76 cm

Nouveau produit N57 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D24 « Pierre grise brute » (le teck miel ressort sur la pierre grise).
- Pichet en grès foncé avec branches d'olivier, planche en chêne brut vide.

**Références** :
- 1 : `galerie/01`, deux tabourets sur fond blanc ;
- 2 : `galerie/02`, trois-quarts (cotes ignorées) ;
- 3 : `galerie/06`, dossier de près ;
- 4 : `galerie/03`, vraie vue de dos (trois-quarts arrière) ;
- 5 : `galerie/02`, cotes (114 cm au total, 76 cm d'assise, assise 44,5 cm, 39,5 x 61 cm déplié) ;
- 6 : `galerie/05`, assise de près (macro).
- `galerie/04` (démonstration du pliage) : pas jointe.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Vue de face** (image 8) : à hauteur d'assise, la perspective fait se croiser les pieds avant et arrière, comme sur un vrai tabouret pliant vu de face.
- **Hauteur fixe** : un panneau, Îlot de bar (plan de 100 à 105 cm, fiche), « Assise fixe à 76 cm : pour un plan de 100 à 105 cm. » Script repris du N43 (`_travail/guide_hauteurs.py`), graines dans les triangles du piètement en X.
- **Cotes :** 114 cm (hauteur totale) et 76 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2, le 25-11 (compte 1 à sa limite), tout au premier essai sauf les images 1 et 2 (2e essai, 1er refusé pour quota).

**Retouches :**
- Prise de l'image 1 (allemande) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 37,170,93,226). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (allemande) : même greffe, boîte 75,79,128,135, puis flou de 0,5. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- teck miel, dossier à lattes verticales dans un cadre, assise à lattes ;
- piètement pliant en X, repose-pieds avant et traverses ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-pliant-teck-dossier-76-cm-lot-de-2`, 12 images, `gid://shopify/Product/16412220686661`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
