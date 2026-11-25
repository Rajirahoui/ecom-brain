---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar sans dossier, assise ronde bombée en similicuir marron caramel, quatre pieds en tube carré d'acier noir, anneau repose-pieds, assise fixe à 78 cm — lot de 4"
fournisseur: "Temu 607008883314794"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar marron sans dossier, 78 cm

Nouveau produit N82 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D27, table haute de salle à manger en bois massif sur un tapis en jute, mur en enduit blanc chaud, affiche abstraite, suspension en papier. Le caramel et le noir ressortent. L'image 1 s'appelle `01-table-haute-deux-tabourets`.
- Pichet en céramique crème avec des graminées séchées, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/06` recadrée (cotes et silhouette coupées), un tabouret sur fond blanc ;
- 2 : `galerie/03`, quatre tabourets ;
- 3 : `galerie/03` recadrée, un tabouret de plus près ;
- 5 : `galerie/06`, cotes en pouces converties : 78 cm, Ø 37,6 cm, 42 cm au sol ;
- 6 : `galerie/03` recadrée, assise de près (macro).
- Seules `galerie/03` et `06` montrent le brun ; les autres photos (même forme, assise noire) sont écartées.

**Cas particuliers :**
- **Pivot** « 360° » du fournisseur : jamais montré ni décrit (règle de Raji).
- **Sans dossier**, rond : image 9 = vue plongeante, image 10 = gros plan des pieds.
- **Image 6** : l'anneau repose-pieds, vu exactement de profil, se lit comme une barre droite. C'est normal.
- **Hauteur fixe** : un panneau « Table haute » (plan de 105 à 110 cm, fiche) avec la phrase « Assise fixe à 78 cm : pour un bar ou une table haute de 105 à 110 cm. »
  - Script repris du tabouret moutarde 78 cm, pour les pieds noirs (`_travail/guide_hauteurs.py`).
  - Graines entre les pieds, au-dessus et au-dessous de l'anneau. Sol y = 1175, assise y = 80.
- **Cotes :** « 78 cm » (hauteur d'assise) et « 37,6 cm » (diamètre de l'assise), du fournisseur. Les 42 cm au sol tomberaient sur une diagonale : pas tracés.
- **Avis** : aucun avis propre (10 avis d'articles similaires écartés). L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 (quota du compte 1 atteint), le 25-11, tout au premier essai sur ce compte.

**Retouches :**
- Prise de l'image 1 (point entre les trous) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 74,650,120,703. Avant : `_travail/01-table-haute-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 : déjà française, rien à faire.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos brunes du fournisseur :
- dessus bombé en similicuir marron caramel, bande noire dessous ;
- fin anneau noir sous l'assise, petites équerres en haut des pieds ;
- quatre pieds droits en tube carré noir, anneau repose-pieds plat ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-marron-sans-dossier-78-cm-lot-de-4`, 12 images, `gid://shopify/Product/16414631002437`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
