---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar fauteuil en cordage tressé effet rotin, à accoudoirs, coussin noir, quatre pieds en métal noir, repose-pieds carré à 26 cm, assise fixe à 75 cm — lot de 2"
fournisseur: "Temu 609759910562882"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar effet rotin à accoudoirs, 75 cm

Nouveau produit N9 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D14 « Noir mat et noyer », choisi pour que le rotin miel ressorte.
- Îlot en placage noyer, plan noir fin, à 102 cm ; meubles noirs mats, bandeau lumineux chaud.
- Vase crème d'herbes séchées, plateau rond en noyer vide.

**Références** (photos du fournisseur ; aucun avis) :
- 1 : `galerie/02`, deux tabourets sur fond blanc ;
- 2 : `galerie/01`, en cuisine ;
- 3 : `galerie/04`, trois-quarts ;
- 4 : `galerie/05`, vraie vue de trois-quarts arrière ;
- 5 : `galerie/06`, cotes ;
- 6 : `galerie/03`, recadrée sur le dossier.
- Le dossier a été regardé de près avant d'écrire la description (leçon du N1) : une grille ouverte de quatre montants verticaux et de sept à huit barreaux horizontaux ; accoudoirs remplis de barreaux verticaux serrés.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 de dos, image 10 dos de trois-quarts.
- **Hauteur fixe** : un panneau, « Assise fixe à 75 cm : pour un plan de 100 à 105 cm ».
- **Cotes :** 107 cm (hauteur totale), 75 cm (assise) et 48 cm (largeur), du fournisseur.
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2, tout au premier essai.

**Retouches :**
- Prises des images 1 (point entre les trous) et 12 (pas de broche, point central) : remplacées par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`), floutées comme le mur. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- cordage enroulé couleur miel, dossier en grille ouverte, accoudoirs à barreaux verticaux ;
- coussin noir attaché par deux liens ;
- quatre pieds noirs, repose-pieds carré.

## Sur la boutique (2026-11-22)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine bloquée en 429) : `tabouret-de-bar-effet-rotin-accoudoirs-75-cm-lot-de-2` (`gid://shopify/Product/16403510427973`), 12 images.
- Vérifié par l'API Admin : statut DRAFT, 12 médias, ordre et textes alternatifs OK.
