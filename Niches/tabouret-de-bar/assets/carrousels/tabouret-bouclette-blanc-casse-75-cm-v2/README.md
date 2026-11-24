---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en bouclette blanc cassé, coussin d'assise et coussin de dossier séparés, structure en métal noir mat, repose-pieds en H, assise fixe à 75 cm — lot de 2"
fournisseur: "Temu 604171671544422"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en bouclette blanc cassé, pieds noirs, 75 cm

Nouveau produit N33 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D14 « Noir mat et noyer ».
- Pichet en grès blanc avec graminées séchées, planche ronde en chêne clair vide.

**Références** (photos de 1500 à 4672 px ramenées à 1200) :
- 1 : `galerie/04`, trois-quarts (cotes ignorées) ;
- 2 : `galerie/03`, deux tabourets à un bar (couleur) ;
- 3 : `galerie/05`, profil ;
- 4 : `galerie/06`, vraie vue de dos ;
- 5 : `galerie/04`, cotes (104 cm au total, 75 cm d'assise, assise 42 x 40 cm, dossier 42 x 26 cm, 46,5 x 53 cm au sol) ;
- 6 : `galerie/06`, recadrée sur la bouclette et les montants du dos.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos (montants plats noirs vissés sur la bouclette), image 10 = gros plan du dos. L'image 12 montre les tabourets de dos, ce que les photos du fournisseur permettent.
- **Hauteur fixe** : un panneau, Îlot de bar (plan de 100 à 105 cm), « Assise fixe à 75 cm : pour un plan de 100 à 105 cm. » Guide copié du N22 ; seuil 8 (bouclette claire sur fond blanc) et graines dans les vides et sur l'ombre du sol.
- **Cotes :** 104 cm (hauteur totale) et 75 cm (assise), du fournisseur.
- **Avis** : le seul avis (5 étoiles) n'a pas de texte. L'image 12 est une situation.
- **Usage** : annoncé intérieur/extérieur, mais le fournisseur demande un endroit sec : décor intérieur seulement.

**Moteur :** Codex compte 2, le 24-11 (images 1 et 2 au 2e essai, après le refus du compte 1 à sa limite de 5 h).

**Retouches :**
- Prise de l'image 1 (allemande) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 1092,459,1138,508). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (allemande, vue de biais sur le flanc de l'îlot) : plaque française déformée en perspective sur le quadrilatère de la plaque d'origine (1121,418 / 1182,411 / 1183,484 / 1123,493), teinte ramenée, léger flou. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- bouclette blanc cassé, coussins d'assise et de dossier séparés, coutures ;
- montants plats noirs au dos, quatre pieds fins noirs, repose-pieds en H ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-bouclette-blanc-casse-75-cm-lot-de-2`, 12 images, `gid://shopify/Product/16411689976133`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
