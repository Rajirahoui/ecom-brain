---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours côtelé moutarde (grosses côtes), dossier en bandeau incurvé, assise en selle, structure en tube d'acier laqué blanc avec repose-pieds en T, assise fixe à 63,5 cm — lot de 2"
fournisseur: "Temu 606802221618532"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours côtelé moutarde, structure blanche, 63,5 cm

Nouveau produit N42 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D14 « Noir mat et noyer » (le moutarde et le blanc ressortent sur le noir).
- Pichet en céramique blanche avec eucalyptus, planche ronde en chêne clair vide.

**Références** (photos avec texte, recadrées) :
- 1 : `galerie/06` côté gauche, trois-quarts sur fond blanc, sans les vignettes ;
- 2 : `galerie/03`, deux tabourets à un îlot ;
- 3 : `galerie/07` côté gauche, autre angle (cotes ignorées) ;
- 5 : `galerie/07`, cotes en pouces (36,5" = 93 cm, 25" = 63,5 cm, repose-pieds 10" = 25 cm, 20 x 20" = 51 x 51 cm) ;
- 6 : `galerie/06`, vignette du dossier côtelé ;
- 7 : `galerie/06`, vignettes du piètement (gardée, pas jointe au moteur).

**Cas particuliers :**
- **Pas de vue de dos propre** : image 9 = trois-quarts depuis l'autre côté, image 10 = gros plan du piètement.
- **Hauteur fixe** : un panneau, Îlot (plan de 88 à 93 cm, fiche), « Assise fixe à 63,5 cm : pour un plan de 88 à 93 cm. » Script repris du N36 (`_travail/guide_hauteurs.py`). Tubes blancs sur fond blanc : graines dans les boucles fermées du piètement, rien sous le patin (sol à y = 1186).
- **Cotes :** 93 cm (hauteur totale) et 63,5 cm (assise, au creux de la selle), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Prix** fournisseur élevé : à revoir (fiche, `a_valider`).

**Moteur :** Codex compte 1, le 24-11. Tout au premier essai sauf l'image 9.

**Image 9 :**
- Le 1er essai inventait le piètement : cadre de repose-pieds fermé, pas de montant central ouvert en V. Gardé : `_travail/09-trois-quarts-droite-essai1.png`.
- 2e essai : le prompt impose la vue du tabouret de droite de la référence 2. Le piètement est juste, mais l'image montrait le même côté que l'image 11.
- L'image est donc retournée en miroir. Le tabouret est symétrique (boucle et repose-pieds dans l'axe, voir la vue de face), le miroir montre donc fidèlement l'autre côté. Avant : `_travail/09-trois-quarts-droite-essai2-avant-miroir.png`.

**Retouches :**
- Prise de l'image 1 (allemande) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 1146,214,1205,272). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (allemande, floue) : même greffe, boîte 1164,132,1207,184, puis flou de 1,2 comme le fond. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- velours côtelé moutarde à grosses côtes, dossier en bandeau sur un montant blanc, assise en selle ;
- piètement en tube blanc : montant central double ouvert en V vers le sol, grand tube incliné avec patin, repose-pieds en T ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-velours-cotele-moutarde-structure-blanche-lot-de-2`, 12 images, `gid://shopify/Product/16411918369093`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
