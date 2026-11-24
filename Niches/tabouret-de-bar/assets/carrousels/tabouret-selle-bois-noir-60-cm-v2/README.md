---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar industriel sans dossier, assise selle creusée en bois finition noire, piètement en tube carré d'acier noir, traverses à deux hauteurs, assise fixe à 60 cm — lot de 2"
fournisseur: "Temu 605951381848032"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar industriel, assise selle en bois noir, 60 cm

Nouveau produit N49 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D23 « Poutres et blanc chaulé » (le noir ressort sur le blanc chaulé et la terre cuite).
- Pichet en céramique blanche avec branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/03`, deux tabourets sur fond blanc, trois-quarts (`galerie/09` = même photo) ;
- 2 : `galerie/05`, deux tabourets en situation ;
- 3 : `galerie/08` recadrée sous le texte, assise de près ;
- 5 : `galerie/04`, cotes en pouces (assise 23,7" = 60 cm, plateau 15,7 x 11,8" = 40 x 30 cm et 1,6" = 4 cm, traverses 4,8" et 6,7" = 12 et 17 cm, sol 17,2 x 13,3" = 44 x 34 cm) ;
- 6 : `galerie/08` recadrée (macro).

**Cas particuliers :**
- **Sans dossier**, pas de vue de dos : image 9 = vue plongeante, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau, Îlot (plan de 85 à 90 cm, fiche), « Assise fixe à 60 cm : pour un plan de 85 à 90 cm. » Script repris du N48 (`_travail/guide_hauteurs.py`), graines entre les pieds et les traverses.
- **Cote :** 60 cm (assise), du fournisseur.
- **Avis** (image 12) : n° 1, le seul, de `refs/temu-605951381848032/avis.json`, 5 étoiles, coloris noir. Texte entier, mots inchangés : « Top facile à monter ». Il parle du produit (le montage), comme « Montage facile » déjà retenu sur l'industriel noir et bois. Carte (`_travail/carte_avis.py`, copiée du N37) posée sur la façade de l'îlot (y = 640) ; à y = 520, elle mordait sur le plan de travail.
- Bouteilles d'alcool des photos fournisseur : jamais reprises. Bois de l'assise (massif ou panneau) : à vérifier (fiche, `a_valider`).

**Moteur :** Codex compte 2, le 24-11 (compte 1 à sa limite), tout au premier essai sauf les images 1 et 2 (2e essai, 1er refusé pour quota).

**Retouches :**
- Prise de l'image 1 (petite marque en bas) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 1110,231,1176,299). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise du fond de l'image 12 (allemande) : même greffe, boîte 1136,322,1194,379, puis flou de 0,6. Avant : `_travail/12-fond-avis-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- assise épaisse en bois noir à grain visible, creusée en arc d'un bout à l'autre ;
- pieds en tube carré d'acier noir légèrement évasés, traverses à deux hauteurs ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-selle-bois-noir-60-cm-lot-de-2`, 12 images, `gid://shopify/Product/16412099641669`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
