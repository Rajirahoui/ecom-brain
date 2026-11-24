---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à coque d'une pièce en plastique transparent, quatre pieds fuselés dorés, repose-pieds carré doré, assise fixe à 65 cm — lot de 4"
fournisseur: "Temu 609305449328652"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar doré à coque transparente, 65 cm, lot de 4

Nouveau produit N54 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D9 « Chêne vieilli et mosaïque anthracite » (la coque claire et le doré ressortent sur le sombre).
- Pichet en céramique blanche avec branches d'olivier, planche ronde en chêne clair vide.

**Références** (toutes les photos fournisseur sont des mises en scène avec des personnes ou du texte allemand : recadrées sur les vues propres) :
- 1 : `galerie/06`, sous le titre, coque de près ;
- 2 : `detail/03` côté gauche, face sur fond blanc (cotes ignorées) ;
- 3 : `detail/03` côté droit, profil ;
- 5 : `detail/03`, cotes (101,6 cm au total, 65 cm d'assise, coque 43 x 38 cm, dossier 40,6 cm, profondeur 50,8 cm, repose-pieds à 16,7 cm) ;
- 6 : `galerie/06` recadrée (macro).

**Cas particuliers :**
- **Pas de vue de dos** : image 9 = trois-quarts depuis l'autre côté, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau, Îlot (plan de 90 à 95 cm, fiche), « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. » Script repris du N47 (`_travail/guide_hauteurs.py`) : le contour de la coque transparente ferme la silhouette ; graines entre les pieds.
- **Cotes :** 101,6 cm (hauteur totale) et 65 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Matière** de la coque non précisée (acrylique ou polycarbonate) : le prompt dit « clear plastic ». Lot de 4 à confirmer (variante « Plastique-3 », fiche `a_valider`).

**Moteur :** Codex compte 2, le 24-11 (compte 1 à sa limite), tout au premier essai sauf les images 1 et 2 (2e essai, 1er refusé pour quota). La 1re mise en file a échoué : les dossiers avaient disparu pendant un rebase de la synchro git. Ils ont été restaurés puis remis en file.

**Retouches :**
- Prise de l'image 12 (broche en haut et en bas) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 1135,82,1198,146), puis flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`. La prise de l'image 1 était déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- coque d'une pièce en plastique transparent, dossier incliné, fixations dorées visibles à travers ;
- quatre pieds fins dorés évasés, repose-pieds carré doré ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-dore-coque-transparente-65-cm-lot-de-4`, 12 images, `gid://shopify/Product/16412195717445`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
