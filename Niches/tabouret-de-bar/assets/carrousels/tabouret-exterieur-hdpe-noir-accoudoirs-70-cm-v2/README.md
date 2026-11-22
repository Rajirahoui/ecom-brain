---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar fauteuil en résine HDPE noire aspect bois, dossier à lattes verticales, larges accoudoirs plats, assise à lattes, cadre en H avec repose-pieds, assise fixe à 70 cm — lot de 2"
fournisseur: "Temu 607162730422451"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar fauteuil en résine HDPE noire, 70 cm

Nouveau produit N18 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

Usage intérieur et extérieur, **montré en intérieur** (règle : pas de vue extérieure).

**Décor :** D12 « Blanc et trois globes » (déjà pris par N8 : ici appareil à droite).
- Pichet blanc de tulipes blanches, plateau rond en chêne clair vide.

**Références** (photos du fournisseur ; aucun avis) :
- 1 : `galerie/03`, deux tabourets sur fond blanc ;
- 2 : `galerie/02`, en situation dehors (seule la proportion compte) ;
- 3 : `galerie/09`, recadrée sous le titre (assise et accoudoir de près, liseré bleu publicitaire ignoré) ;
- 5 : `galerie/08`, cotes en pouces ;
- 6 : `galerie/10`, recadrée (cadre en H).

**Cas particuliers :**
- **Pas de vue de dos** :
  - image 9 : trois-quarts depuis l'autre côté ;
  - image 10 : pieds et cadre en H.
- **Hauteur fixe** : un panneau, « Assise fixe à 70 cm : pour un plan de 95 à 100 cm » (guide copié du N16). Silhouette = masque de `_travail/06-profil-brut.png`, trois graines dans les vides fermés (sous l'accoudoir, entre les pieds, sous la traverse).
- **Cotes :** 121 cm (hauteur totale) et 70 cm (assise), du fournisseur.
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2, tout au premier essai.
- Image 9 sortie du même côté que l'image 11. Le modèle est symétrique : elle est retournée en miroir. Avant : `_travail/09-trois-quarts-droite-avant-miroir.png`.

**Retouches :**
- Prise de l'image 1 (prise allemande) : remplacée par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`), flou de 1,0. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (prise allemande) : même greffe, flou de 1,0. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- résine noire aspect bois, dossier à cinq lattes verticales sous une traverse haute ;
- larges accoudoirs plats, assise à lattes, vis inox apparentes ;
- quatre pieds carrés, cadre en H avec traverse avant basse.

## Sur la boutique (2026-11-22)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine bloquée en 429) : `tabouret-de-bar-exterieur-hdpe-noir-accoudoirs-70-cm-lot-de-2` (`gid://shopify/Product/16403615383877`), 12 images.
- Vérifié à la création : statut DRAFT, 12 médias, alts identiques à la fiche.
