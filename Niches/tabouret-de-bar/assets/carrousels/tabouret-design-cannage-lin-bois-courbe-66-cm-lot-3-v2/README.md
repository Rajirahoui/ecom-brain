---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar design : dossier en cannage synthétique encadré de bois cintré teinte noyer, coussin rond en lin beige, quatre pieds en bois courbé teinte noyer, anneau repose-pieds en métal noir, assise fixe à 66 cm — lot de 3"
fournisseur: "Temu 608944672055327"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar design, dossier cannage et lin, 66 cm

Nouveau produit N98 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n98.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D18, îlot blanc à plan en marbre noir veiné d'or, crédence assortie, meubles blancs, sol en pierre claire. Le noyer, le cannage et le lin clair ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/04`, trois-quarts sur fond blanc ;
- 2 : `galerie/02`, de face ;
- 3 : `galerie/05`, de profil ;
- 4 : `galerie/07`, de dos ;
- 5 : `galerie/02` (aucun schéma de cotes chez le fournisseur) ;
- 6 : `detail/08`, cannage et cadre noyer de près (macro).

**Cas particuliers :**
- **Cannage synthétique** (« rotin PE ») : la fiche dit cannage synthétique.
- **Pivot** du fournisseur : jamais montré ni décrit (règle de Raji).
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos (dos du dossier en noyer plein, petite fenêtre en cannage, deux montants plats noirs vissés).
- **Hauteur fixe, guide sur le plan de la fiche** : le fournisseur conseille un plan de 86 à 91 cm (34-36 pouces), et la fiche le reprend à cinq endroits. Le guide suit la fiche pour que la page ne dise pas deux choses :
  - panneau « Îlot, plan de 86 à 91 cm » ;
  - écart affiché « 20 à 25 cm » ;
  - sous-titre « Le fabricant conseille 20 à 25 cm entre l'assise et le dessus du plan. » au lieu de « Comptez 25 à 30 cm… » ;
  - phrase du bas : « Assise fixe à 66 cm : pour un plan de 86 à 91 cm. »
  - **À trancher par Raji** : garder le plan du fabricant, ou passer fiche et guide à 90 à 95 cm comme les autres tabourets de 66 cm.
  - Script repris du N84 (`_travail/guide_hauteurs.py`). Graines entre les pieds, au-dessus et au-dessous de l'anneau. Sol y = 1155, assise y = 380, seuil 10.
- **Cote :** 66 cm (hauteur d'assise), la seule donnée par le fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque et référence** du fournisseur : jamais citées.

**Moteur :** Codex compte 1, le soir du 25-11. Plusieurs images récupérées dans `generated_images` (Codex bloqué après la génération) ; image 7 au deuxième essai.

**Retouches :**
- Prise de l'image 1 (point central, broches en haut et en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1103,170,1150,220, puis un flou de 0,8. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (même défaut) : même greffe, boîte 1167,115,1220,172, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- dossier horizontal arrondi, cannage couleur miel dans un cadre en bois cintré noyer, deux montants plats noirs coudés sous l'assise ;
- coussin rond épais en lin beige très clair ;
- quatre pieds en bois courbé noyer, anneau repose-pieds noir vissé, patins ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-design-dossier-cannage-lin-66-cm-lot-de-3`, 12 images, `gid://shopify/Product/16417398358341`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
