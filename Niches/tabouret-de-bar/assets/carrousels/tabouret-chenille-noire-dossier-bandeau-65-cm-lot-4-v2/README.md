---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en chenille noire, dossier en bandeau incurvé sur deux montants, assise ronde épaisse, structure et repose-pieds en métal noir, assise fixe à 65 cm — lot de 4"
fournisseur: "Temu 609759910552518"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar chenille noire à dossier bandeau, 65 cm

Nouveau produit N17 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D13 « Chêne clair et chevrons » (déjà pris par N11 : ici appareil à gauche).
- Grand vase blanc de pampa séchée, planche ronde en chêne vide.

**Références** (photos du fournisseur ; aucun avis) :
- 1 : `galerie/04`, trois-quarts sur fond blanc ;
- 2 : `galerie/01`, quatre tabourets à un îlot ;
- 3 : `galerie/03`, face ;
- 5 : `galerie/05`, cotes ;
- 6 : `galerie/06`, chenille du dossier et de l'assise de près.

**Cas particuliers :**
- **Pas de vue de dos** :
  - image 9 : trois-quarts depuis l'autre côté ;
  - image 10 : pieds et repose-pieds.
- **Hauteur fixe** : un panneau, « Assise fixe à 65 cm : pour un plan de 90 à 95 cm » (guide copié du N14). Silhouette = masque de `_travail/06-profil-brut.png`, deux graines dans les vides entre les pieds (`620,700` et `620,960`).
- **Cotes :** 93 cm (hauteur totale) et 65 cm (assise), du fournisseur.
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2, tout au premier essai.

**Retouches :**
- Prise de l'image 1 : conforme, laissée.
- Prise de l'image 12 (prise allemande, broches en haut et en bas) : remplacée par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`), flou de 1,2. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- dossier en bandeau ovale de chenille noire, porté haut par les deux montants arrière ;
- assise ronde épaisse en chenille noire ;
- quatre pieds droits en métal noir, cadre repose-pieds carré.

## Sur la boutique (2026-11-22)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine bloquée en 429) : `tabouret-de-bar-chenille-noire-dossier-bandeau-65-cm-lot-de-4` (`gid://shopify/Product/16403594707269`), 12 images.
- Vérifié à la création : statut DRAFT, 12 médias, alts identiques à la fiche.
