---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar bohème en rotin synthétique noir tressé en chevrons, quatre pieds fins en métal noir, cadre repose-pieds noir, assise fixe à 66 cm — lot de 2"
fournisseur: "Temu 603999822560866"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar bohème en rotin noir, 66 cm

Nouveau produit N37 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D8 « Enduit arrondi et zellige vert ».
- Pichet en grès crème avec pampa séchée, planche ronde en noyer vide.

**Références** (photos de 2000 px ramenées à 1200 ; seulement trois photos en galerie) :
- 1 : `galerie/01`, deux tabourets sur fond blanc (`detail/06` = même photo) ;
- 2 : `galerie/03`, trois-quarts (cotes ignorées) ;
- 3 : `detail/07`, dossier tressé de près ;
- 5 : `galerie/03`, cotes (102 cm au total, 66 cm d'assise, 42,5 x 52 cm) ;
- 6 : `detail/08`, tressage de près.

**Cas particuliers :**
- **Pas de vue de dos** : image 9 = trois-quarts depuis l'autre côté ; image 10 = pieds et repose-pieds.
- **Hauteur fixe** : un panneau, Îlot (plan de 90 à 95 cm, fiche), « Assise fixe à 66 cm : pour un plan de 90 à 95 cm. » Guide copié du N30 ; jours du tressage refermés dans la silhouette (dilatation puis érosion).
- **Cotes :** 102 cm (hauteur totale) et 66 cm (assise), du fournisseur.
- **Avis** (image 12) : n° 3 de `refs/temu-603999822560866/avis.json`, 5 étoiles, coloris noir. Texte entier, mots inchangés : « Très jolies et conformes à la description. » Écartés : n° 1 (commande incomplète, remboursement, livraison), n° 2 (3 étoiles, qualité moyenne), n° 4 (rien sur le produit), n° 5 (sans texte). Carte posée sur la façade de l'îlot (y = 560).
- **Matière** : rotin synthétique (résine), pas du rotin naturel (fiche, `a_valider`). **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 24-11, tout au premier essai.

**Retouches :**
- Prise de l'image 1 (allemande) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 1138,125,1191,180). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise du fond de l'image 12 (point entre les trous, marque en bas) : même greffe, boîte 1166,103,1214,152. Avant : `_travail/12-fond-avis-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- coque ajourée en rotin noir tressé en chevrons, bord enroulé ;
- quatre pieds fins noirs, cadre repose-pieds carré noir ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-rotin-noir-boheme-66-cm-lot-de-2`, 12 images, `gid://shopify/Product/16411792834885`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
