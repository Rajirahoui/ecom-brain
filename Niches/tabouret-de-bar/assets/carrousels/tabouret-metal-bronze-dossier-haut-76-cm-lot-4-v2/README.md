---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar industriel tout métal, finition bronze patiné, haut dossier cintré à panneau central, assise carrée à poignée, quatre pieds évasés, assise fixe à 76,5 cm — lot de 4"
fournisseur: "Temu 603668891989134"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar industriel en métal bronze à dossier haut, 76 cm, lot de 4

Nouveau produit N21 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D25 « Damier beige » (premier usage pour un nouveau produit).
- Îlot enduit beige, étagères en bois foncé, sol en damier beige.

**Références** :
- 1 : `galerie/02`, recadrée sur le tabouret (sans les médaillons ni le texte allemand) ;
- 2 : `galerie/01`, quatre tabourets à un comptoir ;
- 3 : photo client `avis-photos/002-2`, assise et dossier de trois-quarts ;
- 5 : `galerie/03`, cotes ;
- 6 : `galerie/02`, recadrée sur le dossier et l'assise.

**Cas particuliers :**
- **Pas de vue de dos** fournisseur : image 9 = trois-quarts depuis l'autre côté ; image 10 = pieds, barreaux et patins.
- **Hauteur fixe** : un seul panneau, Îlot de bar (plan de 100 à 105 cm), « Assise fixe à 76,5 cm : pour un plan de 100 à 105 cm. » Guide copié du N20, silhouette tirée de `_travail/06-profil-brut.png` (près du sol : métal foncé « max < 170 », graines dans le dos et sous le barreau).
- **Cotes :** 116 cm (hauteur totale) et 76,5 cm (assise), du fournisseur.
- **Avis** (image 12) : n° 3 de `refs/temu-603668891989134/avis.json`, 5 étoiles, coloris Bronze, texte entier : « Parfait, je recommande +++ ». Écartés : n° 1 (qualité / prix), n° 2 (conseille des coussins), n° 4 (livreur et prix), n° 5 (coups et vis abîmés), n° 6 (polonais). Les « +++ » sont dessinés en DM Sans demi-gras (ceux de Gloock sortaient minces et pâles).

**Moteur :** Codex compte 1, le 24-11, tout au premier essai (la file attendait depuis le quota du 22-11).

**Retouches :**
- Prise du fond de l'image 12 (point entre les trous, griffes sur les côtés) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 1035,305,1084,352). Avant : `_travail/12-fond-avis-avant-prise.png`. La prise de l'image 1 était déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- métal bronze patiné, haut dossier cintré avec panneau central embouti ;
- assise carrée à poignée découpée, quatre pieds évasés, barreaux sur les quatre côtés, patins ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-industriel-metal-bronze-dossier-haut-lot-de-4`, 12 images, `gid://shopify/Product/16411436712261`. Vérifié : DRAFT, 12 médias prêts, alts identiques à la fiche.
