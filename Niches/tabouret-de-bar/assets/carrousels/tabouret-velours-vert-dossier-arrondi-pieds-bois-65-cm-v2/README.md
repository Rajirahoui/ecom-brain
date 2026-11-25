---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours vert bouteille, dossier arrondi, coussin épais à passepoil, pieds en bois massif noir, anneau repose-pieds noir, assise fixe à 65 cm — lot de 2"
fournisseur: "Temu 606460989816682"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours vert à dossier arrondi, 65 cm

Nouveau produit N92 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D12, cuisine blanche sans poignées, grands placards en chêne, îlot en chêne clair à plan blanc, trois suspensions en globes plissés. Le vert et le noir ressortent.
- Pichet en céramique blanche avec des tulipes blanches, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/03`, deux tabourets verts sur fond blanc ;
- 2 : `galerie/12`, deux tabourets verts devant un îlot ;
- 3 : `detail/16`, deux tabourets verts de face ;
- 4 : `detail/05`, vue de dos du MÊME modèle en marron (forme seulement : la couleur reste le velours vert) ;
- 5 : `galerie/04`, cotes : 65 cm, 94,5 cm, dossier 30, assise 47 x 43, coussin 10, 51 au sol, anneau à 20 cm ;
- 6 : `galerie/03` recadrée, velours de près (macro).

**Cas particuliers :**
- **Vue de dos** : le fournisseur ne la montre qu'en marron ; elle sert pour la forme. Image 9 = dos, image 10 = gros plan du dos.
- **Pivot** du fournisseur : jamais montré ni décrit (règle de Raji).
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N85 (pieds noirs, anneau) (`_travail/guide_hauteurs.py`).
  - Graines entre les pieds, au-dessus et au-dessous de l'anneau. Sol y = 1213, assise y = 368.
- **Cotes :** 94,5 cm (hauteur totale) et 65 cm (assise), du fournisseur.
- **Avis** : un seul, en allemand, sur le coloris marron : pas de carte. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 (quota du compte 1 atteint), le 25-11, tout au premier essai sur ce compte.

**Retouches :**
- Prise de l'image 1 (marques au centre, sur les côtés et en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1006,284,1062,343. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (marques sur les côtés) : même greffe, boîte 1172,306,1228,364, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- velours vert bouteille, dossier arrondi en coque, lisse au dos ;
- coussin épais à passepoil posé sur une base du même velours ;
- quatre pieds évasés en bois noir, anneau repose-pieds en métal noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-vert-velours-pieds-bois-65-cm-lot-de-2`, 12 images, `gid://shopify/Product/16415695241541`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
