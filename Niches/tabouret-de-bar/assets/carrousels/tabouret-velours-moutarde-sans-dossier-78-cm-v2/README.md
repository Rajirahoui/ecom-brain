---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar sans dossier, assise carrée en velours moutarde, piètement en tube carré d'acier noir, repose-pieds carré, 78 cm — à l'unité"
fournisseur: "Temu 609216060357533"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar moutarde en velours sans dossier, 78 cm

Nouveau produit N51 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D25 « Damier beige » (le moutarde et le noir ressortent sur l'enduit clair).
- Pichet en grès crème avec herbes séchées, planche ronde en noyer vide.

**Références** (seulement trois photos utiles) :
- 1 : `galerie/01`, vue presque de face sur fond blanc ;
- 2 : `galerie/02`, assise de près ;
- 3 : `galerie/03`, piètement et repose-pieds de près ;
- 6 : `galerie/02`, velours (macro).
- `galerie/04` (cinq tabourets d'autres couleurs) : écartée, seul le moutarde est en vente.

**Cas particuliers :**
- **Sans dossier**, pas de vue de dos : image 9 = vue plongeante, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau, Îlot de bar (plan de 103 à 108 cm, fiche), « Assise fixe à 78 cm : pour un plan de 103 à 108 cm. » Script repris du N49 (`_travail/guide_hauteurs.py`), graines entre les pieds.
- **Cote :** 78 cm (hauteur, assise comprise), lue dans le texte du fournisseur (aucun schéma).
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Assise** annoncée à 28 x 28 cm (petite) et **prix** fournisseur élevé : à vérifier (fiche, `a_valider`).

**Moteur :** Codex compte 2, le 24-11 (compte 1 à sa limite), tout au premier essai sauf les images 1 et 2 (2e essai, 1er refusé pour quota).

**Retouches :**
- Prise de l'image 1 (point entre les trous, marques sur les côtés) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 42,252,86,300). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (marques sur les côtés et en bas) : même greffe, boîte 63,87,124,162, puis flou de 0,5. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- coussin carré épais en velours moutarde ;
- quatre pieds droits en tube carré noir, ceinture sous l'assise, repose-pieds carré bas ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-moutarde-velours-sans-dossier-78-cm`, 12 images, `gid://shopify/Product/16412149186885`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
