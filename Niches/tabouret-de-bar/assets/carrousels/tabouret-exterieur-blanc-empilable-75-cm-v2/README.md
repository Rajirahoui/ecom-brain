---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar d'extérieur empilable en technopolymère blanc, dossier percé de petits carrés, quatre pieds droits, barres repose-pieds, assise fixe à 75 cm — à l'unité"
fournisseur: "Temu 609393764580134"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar extérieur blanc empilable, 75 cm

Nouveau produit N55 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D21 « Vert forêt laqué » (le blanc ressort sur le vert et le chêne).
- Pichet en céramique blanche avec eucalyptus, planche ronde en chêne clair vide.

**Références** (seulement trois photos, toutes sur fond blanc ; `detail/01` = `galerie/01`) :
- 1 : `galerie/01`, trois-quarts avant ;
- 2 : `galerie/03`, face ;
- 3 et 4 : `galerie/02`, trois-quarts arrière (vraie vue de dos) ;
- 6 : `galerie/01` recadrée sur le dossier percé (macro).

**Cas particuliers :**
- **Vraie vue de dos** (trois-quarts arrière) : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau, Îlot de bar (plan de 100 à 105 cm, fiche), « Assise fixe à 75 cm : pour un plan de 100 à 105 cm. » Script repris du N42 (`_travail/guide_hauteurs.py`) : blanc sur fond blanc, graines entre les pieds et dans l'ombre au sol.
- **Cotes :** 108,5 cm (hauteur totale) et 75 cm (assise), lues dans le texte du fournisseur (aucun schéma).
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Usage** : intérieur et extérieur abrité, rien de plus promis. **Prix** fournisseur très élevé : à revoir (fiche, `a_valider`).

**Moteur :** Codex compte 2, le 25-11 (compte 1 à sa limite). Tout au premier essai sauf l'image 10, et les images 1 et 2 au 2e essai (1er refusé pour quota).

**Image 10 :** le 1er essai montrait des barres de repose-pieds juste sous l'assise, bien trop haut (elles sont à environ 19 cm du sol). Refaite avec un cadrage limité au dossier, à l'assise et au haut des pieds. Gardé : `_travail/10-gros-plan-dos-essai1.png`.

**Retouches :**
- Prise de l'image 1 (allemande) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 1116,108,1179,170). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (allemande) : même greffe, boîte 1160,138,1212,200, puis flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- plastique blanc mat, dossier rectangulaire percé d'une grille de petits carrés, porté par les pieds arrière ;
- assise plate carrée, quatre pieds droits, barres repose-pieds basses ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-exterieur-blanc-empilable-75-cm`, 12 images, `gid://shopify/Product/16412203155781`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
