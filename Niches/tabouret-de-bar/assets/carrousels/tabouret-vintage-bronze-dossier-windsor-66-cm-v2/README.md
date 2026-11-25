---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar vintage en métal bronze vieilli, dossier Windsor à barreaux, assise ronde en similicuir blanc, pieds écartés, repose-pieds carré, assise fixe à 66 cm"
fournisseur: "Temu 608858772737582"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar vintage bronze, dossier Windsor, 66 cm

Nouveau produit N64 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D1, cuisine sauge avec un plan en chêne et du zellige blanc. Le bronze et le blanc ressortent sur le vert sauge.
- Pichet en céramique crème avec des brins d'olivier, planche en chêne vide.

**Références** :
- 1 : `galerie/05`, de face sur fond blanc, assise blanche ;
- 2 : `galerie/01`, deux tabourets dans une cuisine (décor ignoré) ;
- 3 : `galerie/07`, dossier de près ;
- 5 : `galerie/04`, cotes : 96 cm, dossier 30 cm, coussin 7 cm, 59 cm, largeur 43,2 cm, assise de 39 cm ;
- 6 : `detail/13`, assise blanche de près (macro).
- Les photos à assise marron (`galerie/10` à `17`) ne sont pas jointes. La fiche retient l'assise blanche, à confirmer à la commande (voir la fiche, `a_valider`).

**Cas particuliers :**
- **Pas de vue de dos ni de profil** chez le fournisseur : l'image 9 est un trois-quarts vu de l'autre côté, l'image 10 un gros plan du piètement.
- **Pivot** du fournisseur (`detail/07`, `detail/14`) : jamais montré ni décrit (règle de Raji).
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 66 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N61 (`_travail/guide_hauteurs.py`). Le test près du sol est changé en « min < 205 » : le bronze brossé n'est ni saturé ni noir partout.
  - Seuil de remplissage abaissé à 6, pour que l'assise blanche ne se confonde pas avec le fond.
  - Graines entre les pieds, au-dessus et au-dessous de la barre.
- **Cotes :** 96 cm (hauteur totale) et 66 cm (assise), toutes deux du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 25-11, tout au premier essai. Les images 2, 6 et 10 ont été récupérées dans `generated_images` : Codex était resté bloqué après la génération.

**Retouches :**
- Prise de l'image 1 (allemande, point au centre) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 952,236,1004,287. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (allemande) : même greffe, boîte 1144,163,1200,217, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- bronze vieilli (fond sombre brossé d'or) ;
- dossier Windsor à barreaux sous une traverse cintrée, assise ronde blanche dans un cercle de métal ;
- quatre pieds écartés, repose-pieds carré ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-vintage-bronze-dossier-windsor-66-cm`, 12 images, `gid://shopify/Product/16412659220805`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
- 1er envoi coupé pendant l'upload des images (connexion fermée par le serveur de stockage) ; aucun produit créé (vérifié par le handle) ; 2e envoi passé.
