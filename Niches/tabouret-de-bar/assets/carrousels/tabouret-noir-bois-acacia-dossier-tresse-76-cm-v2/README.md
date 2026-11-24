---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar noir et bois : assise carrée en acacia massif, dossier bas en résine tressée noire, piètement gainé de résine tressée, repose-pieds sur quatre côtés, assise fixe à 76 cm — lot de 2"
fournisseur: "Temu 607461901701810"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar noir et bois, acacia et dossier tressé, 76 cm

Nouveau produit N56 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D22 « Enduit beige et rotin » (le noir et l'acacia ressortent sur l'enduit beige).
- Pichet en grès crème avec branches d'olivier, planche ronde en noyer vide.

**Références** (toutes les photos fournisseur sont des mises en scène avec des personnes ou du texte : recadrées) :
- 1 : `galerie/04` recadrée, les deux tabourets entre les colonnes de texte ;
- 2 : `galerie/05` côté gauche, deux tabourets en situation, sans les vignettes ;
- 3 : `galerie/05`, vignettes (résine, acacia, piètement) ;
- 5 : `galerie/07`, schéma (86 cm, 40 x 44 cm) ;
- 6 : vignette de la résine tressée (macro).

**Cas particuliers :**
- **Piètement** : en acier (fiche) gainé de résine tressée noire, visible sur les photos. Le prompt le décrit ainsi.
- **Pas de vue de dos** : image 9 = trois-quarts depuis l'autre côté, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau, Îlot de bar (plan de 100 à 105 cm, fiche), « Assise fixe à 76 cm : pour un plan de 100 à 105 cm. » Script repris du N51 (`_travail/guide_hauteurs.py`), graines entre les pieds.
- **Cotes :** 86 cm (hauteur totale) et 76 cm (assise). Le fournisseur se contredit (infographie 40 x 40 x 76, schéma 40 x 44 x 86) ; l'assise est à 76 cm des deux côtés et la fiche suit le schéma.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- La table de bar des photos fournisseur n'est pas fournie : jamais montrée.

**Moteur :** Codex compte 2, le 25-11 (compte 1 à sa limite), tout au premier essai sauf les images 1 et 2 (2e essai, 1er refusé pour quota).

**Retouches :**
- Prise de l'image 1 (allemande) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 65,332,113,381). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (prise double allemande) : plaque française simple greffée au centre (boîte 50,254,84,288). Le reste de la plaque double est effacé par retouche OpenCV, puis flou de 0,7. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- assise carrée en acacia miel, dossier bas en résine tressée noire ;
- quatre pieds et traverses gainés de résine tressée noire, caches de vis dorés, repose-pieds sur quatre côtés ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-noir-et-bois-acacia-dossier-tresse-76-cm-lot-de-2`, 12 images, `gid://shopify/Product/16412215443781`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
