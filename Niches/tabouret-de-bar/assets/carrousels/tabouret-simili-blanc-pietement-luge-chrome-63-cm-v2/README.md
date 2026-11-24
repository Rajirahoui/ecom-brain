---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en simili cuir blanc, dossier droit à couture centrale et poignée chromée, assise épaisse, piètement luge (cantilever) chromé, barre repose-pieds, assise fixe à 63,5 cm — lot de 2"
fournisseur: "Temu 609342225005509"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en simili cuir blanc, piètement luge chromé, 63,5 cm

Nouveau produit N36 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D24 « Pierre grise brute ».
- Pichet en grès gris foncé avec branches d'olivier, planche en chêne brut vide.

**Références** (photos avec texte, recadrées) :
- 1 : `galerie/02`, deux tabourets sur fond gris, sans le titre ni le sachet de visserie (masqué) ;
- 2 : `galerie/04`, deux tabourets à un îlot, sans le titre ;
- 3 : `galerie/01`, côté droit : profil du schéma (cotes ignorées) ;
- 5 : `galerie/01`, cotes (96,5 cm au total, 63,5 cm d'assise, dossier 33,8 cm, assise 39 x 43,2 cm, repose-pieds à 22,8 cm, 33 x 46,5 cm au sol) ;
- 6 : `galerie/09`, recadrée sur le haut du dossier (sans la main ni la tache) ;
- 7 : `galerie/08`, piètement de près (gardée, pas jointe au moteur).

**Cas particuliers :**
- **Pas de vue de dos propre** (seulement en situation, avec une vue sur l'extérieur) : image 9 = trois-quarts depuis l'autre côté ; image 10 = gros plan du piètement luge.
- **Hauteur fixe** : un panneau, Îlot (plan de 88 à 93 cm, fiche), « Assise fixe à 63,5 cm : pour un plan de 88 à 93 cm. » Guide copié du N35 ; bande du sol lue au ras du sol pour garder le patin du piètement luge.
- **Cotes :** 96,5 cm (hauteur totale) et 63,5 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.

**Moteur :** Codex compte 1, le 24-11, tout au premier essai.

**Retouches :**
- Prise de l'image 1 (point entre les trous, marques sur les côtés) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 1123,129,1176,185). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (allemande, floue) : même greffe, boîte 1128,109,1173,155, puis flou de 1,8 comme le fond. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- simili cuir blanc, dossier droit à couture centrale, poignée chromée, assise épaisse ;
- piètement luge chromé (barres avant, patins au sol, rien sous l'arrière de l'assise), barre repose-pieds ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-simili-blanc-pietement-luge-chrome-63-cm-lot-de-2`, 12 images, `gid://shopify/Product/16411771437381` (2e lancement : le 1er a coupé sur l'envoi d'une image, rien n'avait été créé). Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
