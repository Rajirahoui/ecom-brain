---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours beige, coque à demi-accoudoirs, coussin d'assise, quatre pieds en métal noir, repose-pieds carré, assise fixe à 65 cm — lot de 2"
fournisseur: "Temu 609210154716275"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar velours beige à demi-accoudoirs, 65 cm

Nouveau produit N14 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

⚠ **Même dessin que le B8** (`../tabouret-velours-accoudoirs-terracotta-gris-beige-lot-4-v2/`), autre fiche Temu : ici en beige seul et en lot de 2. La description du produit et le guide sont repris du B8.

**Décor :** D17 « Terrazzo ».
- Îlot en terrazzo crème à éclats terracotta, noirs et gris, à 92 cm ; meubles blancs, parquet de chêne.
- Petit vase en terre cuite de fleurs séchées, assiette blanche vide.

**Références** (photos du fournisseur ; aucun avis) :
- 1 : `galerie/02`, deux tabourets sur fond blanc ;
- 2 : `galerie/01`, en cuisine ;
- 3 : `galerie/03`, face ;
- 4 : `galerie/04`, vraie vue de trois-quarts arrière ;
- 5 : `galerie/05`, cotes ;
- 6 : `galerie/06`, velours et coussin de près.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 de dos, image 10 gros plan du dos.
- **Hauteur fixe** : un panneau, « Assise fixe à 65 cm : pour un plan de 90 à 95 cm ».
- **Cotes :** 92 cm (hauteur totale), 65 cm (assise) et 44 cm (largeur), du fournisseur.
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2, tout au premier essai.

**Retouches :**
- Prise de l'image 1 : conforme, laissée.
- Prise de l'image 12 (prise allemande) : remplacée par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`), flou de 1,2. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- coque enveloppante en velours beige, demi-accoudoirs arrondis ;
- coussin d'assise posé ;
- quatre pieds fuselés noirs, cadre repose-pieds noir ;
- dos lisse.

## Sur la boutique (2026-11-22)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine bloquée en 429) : `tabouret-de-bar-velours-beige-demi-accoudoirs-65-cm-lot-de-2` (`gid://shopify/Product/16403514589509`), 12 images.
- Vérifié à la création : statut DRAFT, 12 médias.
