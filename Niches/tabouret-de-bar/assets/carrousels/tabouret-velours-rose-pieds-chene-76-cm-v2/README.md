---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours rose poudré, coque à haut dossier, quatre pieds en chêne clair, repose-pieds en croix, assise fixe à 76 cm — à l'unité"
fournisseur: "Temu 603566550946187"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar rose en velours, pieds en chêne, 76 cm

Nouveau produit N52 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D14 « Noir mat et noyer » (le rose et le chêne clair ressortent sur le noir).
- Pichet en céramique blanche avec eucalyptus, planche ronde en chêne clair vide.

**Références** (seulement trois photos produit, `detail/` = les mêmes) :
- 1 : `galerie/01`, trois-quarts sur fond blanc ;
- 2 : `galerie/02`, face ;
- 3 : `galerie/03`, profil ;
- 6 : `galerie/01` recadrée sur la coque (macro).

**Cas particuliers :**
- **Pas de vue de dos** : image 9 = trois-quarts depuis l'autre côté, image 10 = gros plan des pieds et du repose-pieds en croix.
- **Hauteur fixe** : un panneau, Îlot de bar (plan de 100 à 105 cm, fiche), « Assise fixe à 76 cm : pour un plan de 100 à 105 cm. » Script repris du N47 (`_travail/guide_hauteurs.py`), graines entre les pieds.
- **Cotes :** 112 cm (hauteur totale) et 76 cm (assise), lues dans le texte du fournisseur (aucun schéma).
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Étiquette à logo** sur le flanc des photos fournisseur : non reprise par le moteur (recherche des petites taches noires isolées : seulement des ombres sous l'assise).
- **Chêne** annoncé par le fournisseur : essence à confirmer à réception (fiche, `a_valider`).

**Moteur :** Codex compte 2, le 24-11 (compte 1 à sa limite), tout au premier essai sauf les images 1 et 2 (2e essai, 1er refusé pour quota).

**Retouches :**
- Prise de l'image 1 (point entre les trous) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 1075,238,1127,291). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (marques sur les côtés et en bas) : même greffe, boîte 1126,167,1168,209, puis flou de 0,6. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- coque en velours rose poudré à haut dossier en tulipe, coussin d'assise à couture de bord ;
- quatre pieds carrés en chêne clair évasés, croisillon sous l'assise, repose-pieds en croix ;
- aucune personne, aucune vue sur l'extérieur, aucune étiquette, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-rose-velours-pieds-chene-76-cm`, 12 images, `gid://shopify/Product/16412157968709`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
