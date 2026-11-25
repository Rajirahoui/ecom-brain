---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar pliant, assise et dossier en toile tendue gris taupe, cadre en métal noir, pieds croisés en X, assise fixe à 71 cm — lot de 2"
fournisseur: "Temu 603795257977423"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar pliant en toile grise avec dossier, 71 cm

Nouveau produit N59 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D4, coin bar bohème : table haute en pin contre un mur blanc, niche arrondie, suspension en rotin. La toile gris taupe et le métal noir ressortent sur le pin clair.
- Petit pot en terre cuite avec un brin de romarin, tasse en céramique crème.
- Meuble « table » : l'image 1 s'appelle `01-table-haute-deux-tabourets.png`.

**Références** :
- 1 : `galerie/01`, deux tabourets sur fond blanc ;
- 2 : `detail/01`, les deux mêmes, sous un autre trois-quarts ;
- 3 : `galerie/02` recadrée et agrandie ×2, petite vue presque de profil (pieds croisés) ;
- 5 : `galerie/03`, cotes : 102 cm au total, 71 cm d'assise, 46 x 57 cm déplié, dossier 46 x 39, assise 41 x 42, repose-pieds à 28 cm, plié 115 x 10 cm ;
- 6 : `galerie/01` recadrée, dossier en toile (macro).
- Le reste de `galerie/02` (transport, coffre de voiture, homme) n'est pas repris.
- Les textes des photos fournisseur sont en italien et ne sont pas repris.

**Cas particuliers :**
- **Pas de vue de dos** : l'image 9 est un trois-quarts vu de l'autre côté, l'image 10 un gros plan du piètement (pieds croisés, cadre repose-pieds et ses ressorts, comme sur `galerie/01`).
- **Profil** (image 6) : le cadre repose-pieds dépasse un peu à l'avant des pieds, comme sur `galerie/01`.
- **Hauteur fixe** : un panneau, Îlot de bar (plan de 95 à 100 cm, fiche), avec la phrase « Assise fixe à 71 cm : pour un plan de 95 à 100 cm. »
  - Script repris du N57 (`_travail/guide_hauteurs.py`). Sa phrase du bas, codée en dur, disait encore « 76 cm / 100 à 105 cm » : elle a été corrigée ici et dans le N60.
  - Graines dans les triangles des pieds croisés et dans les trois cases du cadre repose-pieds.
- **Cotes :** 102 cm (hauteur totale) et 71 cm (assise), toutes deux du fournisseur.
- **Avis** : 5 avis à 5 étoiles. Un seul a du texte : il est en allemand et vient d'une annonce voisine. Pas de carte : l'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2, le 25-11 (compte 1 à sa limite). Tout est passé au premier essai, sauf les images 1 et 2 : leur 1er essai a été refusé pour quota.

**Retouches :**
- Prise de l'image 1 : déjà française, rien à faire.
- Prise de l'image 12 (point entre les trous, marque sur le côté) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 76,244,134,302, puis un flou de 0,5. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- toile gris taupe tendue sur l'assise et le dossier, fins tubes noirs mats, tube courbe sous l'avant de l'assise ;
- pieds croisés en X avec pivot, cadre repose-pieds rectangulaire à barres intérieures ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-pliant-toile-grise-dossier-71-cm-lot-de-2`, 12 images, `gid://shopify/Product/16412231565637`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
