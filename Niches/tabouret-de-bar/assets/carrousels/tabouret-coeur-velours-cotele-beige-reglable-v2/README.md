---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar réglable à dossier en forme de cœur, velours côtelé beige, vérin, demi-anneau repose-pieds et socle chromés, assise de 61 à 82,5 cm — lot de 2"
fournisseur: "Temu 609773600766995"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar beige à dossier cœur en velours côtelé, réglable

Nouveau produit N74 : la fiche existait dans le vault, pas sur la boutique. C'est la même annonce Temu que les deux autres coloris du dossier cœur (N72 rouge, N73 vert, N74 beige), avec trois fiches. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D14, meubles noir mat, îlot plaqué noyer à plan noir fin ; le beige et le chrome ressortent.
- Vase en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/03`, deux tabourets beiges sur fond blanc ;
- 2 : `galerie/02`, en situation (décor ignoré) ;
- 3 : `galerie/05`, coloris beige, forme et cotes (forme seulement) ;
- 5 : `galerie/05`, cotes : assise 61 à 82,5 cm, total 85 à 106,5 cm, dossier 46 x 23,5, assise 39 x 33,5, socle 38,5 cm ;
- 6 : `galerie/03` recadrée, dossier (macro).
- Les photos avec des personnes et des textes (`galerie/06`, `07`, `09` à `12`) ne sont pas jointes.

**Cas particuliers :**
- **Pas de vue de dos** : image 9 = trois-quarts vu de l'autre côté, image 10 = gros plan du pied.
- **Pivot** éventuel : jamais montré ni décrit (règle de Raji).
- **Hauteur réglable** : deux panneaux, Îlot (61 à 65 cm, plan d'environ 90 cm) et Table haute (75 à 80 cm, plan d'environ 105 cm), avec la phrase « Ce tabouret se règle de 61 à 82,5 cm : il convient aux deux. »
  - Script repris du N67 (`_travail/guide_hauteurs.py`), constantes reprises sur le profil.
  - Échelle : socle de 38,5 cm, soit 11,79 px/cm. Assise y = 328, sol y = 1188 : l'assise est à environ 73 cm sur la photo. ZONES (575, 800), TRANCHE (580, 795).
  - Le repose-pieds est fixé sur le fût bas : la colonne est raccourcie ou rallongée au-dessus de lui.
- **Cotes :** « 85 à 106,5 cm » (hauteur totale), « 61 à 82,5 cm » (assise) et « 38,5 cm » (socle), du fournisseur.
- **Couleur et lot de 2** : la variante Temu est mal libellée. Vérifier au panier (voir la fiche, `a_valider`).
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 25-11. L'image 1 a été récupérée dans `generated_images` : Codex était resté bloqué après la génération.

**Retouches :**
- Prise de l'image 1 (allemande) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 114,164,176,225. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (point au centre) : même greffe, boîte 30,148,80,198, puis un flou de 0,7. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- velours côtelé beige à côtes verticales, dossier en forme de cœur, assise arrondie ;
- levier, colonne, demi-anneau repose-pieds et socle rond chromés ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-beige-dossier-coeur-velours-cotele-lot-de-2`, 12 images, `gid://shopify/Product/16413803217221`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
- 1er envoi coupé pendant l'upload des images (erreur SSL vers le serveur de stockage) ; aucun produit créé (vérifié par le handle) ; 2e envoi passé.
