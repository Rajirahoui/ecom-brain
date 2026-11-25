---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours gris clair à cadre en métal doré : assise carrée rembourrée (39 cm), dossier en bandeau rembourré (38 x 14 cm), piètement en H, assise fixe à 65 cm, hauteur totale 95 cm — lot de 6"
fournisseur: "Temu 605901167688913"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours gris, cadre doré, 65 cm

Nouveau produit N97 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n97.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D14, cuisine aux meubles noir mat, îlot plaqué noyer à plan noir fin, bandeau lumineux chaud sous les meubles hauts. Le gris clair et le doré ressortent.
- Pichet en céramique blanche avec des tulipes blanches, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/01` recadrée, un tabouret de trois-quarts (sans titre ni encarts) ;
- 2 : `galerie/05` recadrée, assise et dossier de près ;
- 3 : `galerie/06`, quatre tabourets devant un îlot (décor ignoré) ;
- 5 : `galerie/03`, cotes en pouces converties : 65 cm, 95 cm, dossier 38 x 14, assise 39, 42 x 37 au sol ;
- 6 : `galerie/01` recadrée, encart de l'assise, velours de près (macro).

**Cas particuliers :**
- **Piètement en H** : une traverse avant, une traverse arrière et une barre centrale qui les relie, comme le schéma `galerie/03`. La config décrivait le H tourné d'un quart de tour (traverses sur les côtés) : Codex a suivi les photos, les images sont justes. De face (images 2 et 8), on voit la traverse avant, la traverse arrière plus haut et la barre centrale entre les deux.
- **Pas de vue de dos** chez le fournisseur : image 9 = trois-quarts droite, image 10 = gros plan du piètement.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N90, pour le métal clair (`_travail/guide_hauteurs.py`).
  - Graines entre les pieds, au-dessus et au-dessous de la barre. Sol y = 1177, assise y = 368, seuil 10.
- **Cotes :** 95 cm (hauteur totale) et 65 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marques** de l'annonce : jamais citées.

**Moteur :** Codex compte 1, le soir du 25-11, au retour du quota. Images 2 et 11 récupérées dans `generated_images` (Codex bloqué après la génération).

**Retouches :**
- Prise de l'image 1 (marques sur les côtés et en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1146,199,1196,249, puis un flou de 0,8. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (point central, marques sur les côtés et en bas) : même greffe, boîte 1088,123,1143,182, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 9 et 11 ramenées à 80 % ; l'image 8 y était déjà (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- velours gris clair, assise carrée rembourrée, dossier en bandeau sur les deux montants arrière ;
- cadre en tube rond doré, quatre pieds droits, piètement en H, patins blancs ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-gris-et-dore-velours-65-cm-lot-de-6`, 12 images, `gid://shopify/Product/16417346421061`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
