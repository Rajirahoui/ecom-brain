---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar réglable, assise ronde en similicuir marron, dossier bas en bois courbé teinte noyer, vérin, demi-anneau repose-pieds et socle noirs, assise de 62 à 83 cm — lot de 2"
fournisseur: "Temu 606599015976875"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar bois et métal, assise similicuir marron, réglable

Nouveau produit N75 : la fiche existait dans le vault, pas sur la boutique. Ce n'est PAS le même modèle que le N27 (`tabouret-bois-courbe-simili-noir-reglable`, coque en bois courbé). Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D10, îlot en zellige vert d'eau, plan en travertin clair, meubles en chêne clair. Le marron, le noyer et le noir ressortent.
- Pichet en céramique blanche avec eucalyptus, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/04`, trois-quarts sur fond blanc ;
- 2 : `detail/02`, deux tabourets dans une cuisine (décor ignoré) ;
- 3 : `detail/07`, de profil ;
- 4 : `detail/08`, de dos ;
- 5 : `galerie/05`, cotes (texte allemand ignoré) : 62 à 83 cm, total 77 à 98, largeur 42, assise 40 x 39, dossier 15,5 cm, socle 42,5 cm ;
- 6 : `detail/04`, assise de près (macro).
- Les coloris noir et rouge vin + lin ne sont pas joints.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Pivot** éventuel : jamais montré ni décrit (règle de Raji).
- **Hauteur réglable** : deux panneaux, Îlot (62 à 65 cm, plan d'environ 90 cm) et Table haute (75 à 80 cm, plan d'environ 105 cm), avec la phrase « Ce tabouret se règle de 62 à 83 cm : il convient aux deux. »
  - Script repris du N67 (`_travail/guide_hauteurs.py`), constantes reprises sur le profil.
  - Échelle : socle de 42,5 cm, soit 10,09 px/cm. Le profil généré est un peu étiré : l'assise y est à environ 88 cm à l'échelle du socle.
  - Le repose-pieds suit l'assise (21 à 41 cm du sol, fiche) : la colonne est raccourcie d'abord SOUS le repose-pieds, ZONES (760, 1030) puis (455, 700), et rallongée sous lui, TRANCHE (770, 1020).
- **Cotes :** « 77 à 98 cm » (hauteur totale), « 62 à 83 cm » (assise) et « 42,5 cm » (socle), du fournisseur.
- **Avis** : 9 avis, tous 5 étoiles, aucun en français sur le marron. La carte reprend un avis 5 étoiles en français du coloris Noir + Similicuir (même modèle), texte entier, mots inchangés : « Bien reçus, facile à monter. Encore plus beaux que sur l'image. Belle qualité, j'adore, je suis ravie ! ».
  - La carte, sur trois lignes, est posée en haut, sur la crédence.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 25-11. Les images 1, 4, 6, 8, 10 et 11 ont été récupérées dans `generated_images` : Codex était resté bloqué après la génération (code 124 à 450 s).

**Retouches :**
- Prise de l'image 1 (sans terre) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1086,103,1152,171. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise du fond de l'image 12 (allemande) : même greffe, boîte 1146,193,1198,243, puis un flou de 0,7. Avant : `_travail/12-fond-avis-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- assise ronde épaisse en similicuir marron chocolat ;
- dossier bas en arc de bois courbé teinte noyer ;
- levier, colonne, demi-anneau repose-pieds et socle rond noirs ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-bois-et-metal-assise-similicuir-marron-lot-de-2`, 12 images, `gid://shopify/Product/16413951164741`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
