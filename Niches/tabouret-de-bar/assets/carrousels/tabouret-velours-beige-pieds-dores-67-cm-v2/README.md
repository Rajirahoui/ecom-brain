---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours beige, dossier coque arrondi, assise ronde, quatre pieds fins en métal doré, cadre repose-pieds doré, assise fixe à 67 cm — lot de 2"
fournisseur: "Temu 603577036727991"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours beige, pieds dorés, 67 cm

Nouveau produit N47 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D19 « Brique et bleu nuit » (le beige et le doré ressortent sur le bleu nuit).
- Pichet en céramique blanche avec eucalyptus, planche ronde en chêne clair vide.

**Références** :
- 1 : `detail/07`, trois-quarts sur fond blanc ;
- 2 : `galerie/01`, deux tabourets sur fond blanc ;
- 3 : `galerie/06`, face ;
- 4 : `galerie/04`, dos de la coque (trois-quarts arrière en situation : vraie vue de dos) ;
- 5 : `galerie/03`, cotes (102 cm au total, 67 cm d'assise, assise 45 x 40 cm et 5 cm d'épaisseur, dossier 34 cm, 50 x 50 cm au sol) ;
- 6 : `galerie/04`, velours (macro).

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos lisse, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau, Îlot (plan de 92 à 97 cm, fiche), « Assise fixe à 67 cm : pour un plan de 92 à 97 cm. » Script repris du N44 (`_travail/guide_hauteurs.py`), graines entre les pieds.
- **Cotes :** 102 cm (hauteur totale) et 67 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.

**Moteur :** Codex compte 2, le 24-11 (compte 1 à sa limite), tout au premier essai sauf l'image 1 (2e essai, 1er refusé pour quota).

**Retouches :**
- Prise de l'image 1 (allemande) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 1119,167,1174,224). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (allemande) : même greffe, boîte 1154,106,1204,155, puis flou de 0,7. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- velours beige grège, dossier coque en pétale lisse avec couture de bord, assise ronde séparée ;
- quatre pieds fins dorés, cadre repose-pieds carré doré ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-velours-beige-pieds-dores-67-cm-lot-de-2`, 12 images, `gid://shopify/Product/16412047868229`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
