---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar sans dossier, assise en tambour gainée de peau de chèvre à poil (brun roux et blanc), quatre pieds en branches de teck brut, barreaux en carré, assise fixe à 76 cm — à l'unité"
fournisseur: "Temu 609463557820317"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en bois de teck et peau de chèvre, 76 cm

Nouveau produit N45 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D6 « Bois foncé et suspensions bois » (le teck clair et la peau ressortent sur le chêne fumé).
- Pichet en grès crème avec herbes séchées, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/01`, trois-quarts, peau brun roux et blanc ;
- 2 : `galerie/02`, autre pièce, peau brune ;
- 3 : `galerie/05`, peau de près ;
- 5 : `galerie/07`, cotes (76 cm, 35 x 35 cm) ;
- 6 : `galerie/05`, peau (macro) ;
- 7 : `galerie/06`, pied et barreau de près (gardée).
- `galerie/03` (peau noire et beige) et `galerie/04` (quatre pièces différentes) montrent que chaque peau diffère : pas jointes au moteur.

**Cas particuliers :**
- **Sans dossier**, pas de vue de dos (presque identique de tous côtés) : image 9 = vue plongeante, image 10 = gros plan des pieds.
- **Chaque peau est unique** : sur l'image 1, les deux tabourets ont des taches différentes ; la fiche le dit (`a_valider`).
- **Hauteur fixe** : un panneau, Îlot de bar (plan de 100 à 105 cm), « Assise fixe à 76 cm : pour un plan de 100 à 105 cm. » Script repris du teck rond N28 (`_travail/guide_hauteurs.py`), graines entre les pieds.
- **Cote :** 76 cm seulement. Les 35 cm au sol ne se lisent pas sur une base de trois-quarts.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Matière animale** (peau de chèvre à poil) : à vérifier pour les règles d'annonce (fiche, `a_valider`).

**Moteur :** Codex, le 24-11. Compte 1 pour les images 1 à 4, compte 2 ensuite (compte 1 à sa limite). Image 8 : délai dépassé, image reprise dans le dossier de Codex (déjà générée). Tout au premier essai.

**Retouches :**
- Prise de l'image 1 (allemande) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 1043,231,1090,278). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (allemande, un peu floue) : même greffe, boîte 1145,148,1201,209, puis flou de 1,0. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- assise en tambour gainée de peau de chèvre brun roux et blanc, coutures visibles ;
- quatre pieds en branches de teck brut évasés, barreaux en carré ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-peau-de-chevre-teck-76-cm`, 12 images, `gid://shopify/Product/16411973550405`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
