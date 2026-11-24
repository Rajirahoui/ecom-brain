---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar scandinave, coque monobloc en polypropylène blanc avec coussin blanc, quatre pieds ronds en hêtre évasés, repose-pieds en bois, assise d'environ 66 cm — lot de 4"
fournisseur: "Temu 609759910582229"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar scandinave, coque blanche et pieds en bois, lot de 4

Nouveau produit N29 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Hauteur d'assise :** non donnée par le fournisseur (92 cm au total, dossier de 26 cm). Reporté le 24-11, puis **66 cm retenus avec l'accord de Raji le 24-11** (« oui »). Fiche : « Hauteur d'assise | environ 66 cm, fixe », « Plan conseillé | 90 à 95 cm » ; `a_valider` : à mesurer à réception.

**Décor :** D6 « Bois foncé et suspensions bois ».
- Vase en céramique blanche avec graminées séchées, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/04`, trois-quarts sur fond blanc (`detail/04` = même photo) ;
- 2 : `galerie/03`, face ;
- 3 : `galerie/05`, profil ;
- 5 : `galerie/02`, quatre tabourets ;
- 6 : `galerie/04`, coque et coussin.

**Cas particuliers :**
- **Pas de vue de dos** : image 9 = trois-quarts depuis l'autre côté ; image 10 = pieds, fixation noire et repose-pieds.
- **Hauteur fixe** : un panneau, Îlot (plan de 90 à 95 cm), « Assise à environ 66 cm : pour un plan de 90 à 95 cm. » Guide copié du teck N28 ; seuil de remplissage abaissé à 5 (coque blanche sur fond blanc).
- **Cotes :** 92 cm (fournisseur) et 66 cm (assise validée par Raji).
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.

**Moteur :** Codex compte 2, le 24-11 (compte 1 à sa limite de 5 h), tout au premier essai sur ce compte.

**Retouches :**
- Prise de l'image 1 (allemande, floue) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 921,231,959,274), puis flou de 1,2 comme le fond. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (point entre les trous) : même greffe, boîte 1159,197,1202,242. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- coque blanche galbée avec coussin blanc intégré ;
- fixation noire sous l'assise, quatre pieds en hêtre évasés, cadre repose-pieds en bois ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-scandinave-coque-blanche-pieds-bois-lot-de-4`, 12 images, `gid://shopify/Product/16411649704261`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
