---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours vert sapin surpiqué, dossier incliné, piètement luge doré, assise fixe à 67 cm — lot de 4"
fournisseur: "Temu 607628432357213"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours vert surpiqué, piètement luge doré, 67 cm

Nouveau produit N58 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D3, îlot en chêne miel cannelé et quartz blanc. Le vert et le doré ressortent.
- Pichet blanc avec branches d'eucalyptus, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/03`, quatre tabourets verts sur fond blanc ;
- 2 : `galerie/04` côté gauche, même modèle en noir vu de face (forme seulement) ;
- 3 : `galerie/04` côté droit, même modèle en noir vu de profil (forme seulement) ;
- 5 : `galerie/04`, cotes : 96 cm au total, 67 cm d'assise, assise 40 x 43 cm, coussin 12 cm, 46 x 52,5 cm, repose-pieds à 24 cm ;
- 6 : `galerie/03` recadrée, velours vert (macro).

**Cas particuliers :**
- **Pas de vue de dos propre** : l'image 9 est un trois-quarts vu de l'autre côté, l'image 10 un gros plan du piètement luge.
- **Vue de face** (images 2 et 8) : les pieds arrière, plus serrés, se voient entre les pieds avant, comme sur la photo fournisseur de face.
- **Hauteur fixe** : un panneau Îlot (plan de 92 à 97 cm, fiche) avec la phrase « Assise fixe à 67 cm : pour un plan de 92 à 97 cm. »
  - Script repris du N47 (`_travail/guide_hauteurs.py`), avec des graines dans le piètement luge.
- **Cotes :** 96 cm (hauteur totale) et 67 cm (assise), toutes deux du fournisseur.
- **Avis** : le seul avis de la fiche Temu (n° 1, 5 étoiles, coloris Blanc du même modèle). Texte entier, mots inchangés : « parfait magnifique rien super bien dans ma cuisine blanche et bois ».
  - La carte est posée sur le mur, au-dessus du plan de travail. À y = 640, elle couvrait le bord des deux assises.
- **Coloris** : seul le vert est en vente.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2, le 25-11 (compte 1 à sa limite). Tout est passé au premier essai, sauf les images 1 et 2 : leur 1er essai a été refusé pour quota.

**Retouches :**
- Prise de l'image 1 (broche au centre, entre les trous) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1146,144,1208,204. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 : déjà française, rien à faire.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- velours vert sapin à canaux verticaux, dossier incliné à petites ailes, coussin épais surpiqué ;
- piètement en barres plates dorées, patins en U au sol, repose-pieds droit à l'avant ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-vert-dore-velours-surpique-67-cm-lot-de-4`, 12 images, `gid://shopify/Product/16412229108037`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
