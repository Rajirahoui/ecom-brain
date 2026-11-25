---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à coque en bois cintré teinte noyer, garniture en similicuir cognac à bandes surpiquées, quatre pieds en bois courbé teinte noyer, anneau repose-pieds en métal noir, assise fixe à 66 cm, hauteur totale 90 cm"
fournisseur: "Temu 608958899186699"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar à coque noyer, similicuir cognac à bandes, 66 cm

Nouveau produit N106 : la fiche existait dans le vault, pas sur la boutique. Même annonce pour trois coloris (N105 vert, N106 cognac, N107 noir), trois fiches. Configuration : `_travail/config.json` (commune : `scratchpad/cfg_n105_n107.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D12, cuisine blanche sans poignées, grands meubles en chêne, îlot en chêne clair à plan blanc, trois globes plissés. Le cognac et le noyer ressortent.
- Pichet en céramique blanche avec des herbes sèches, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/14`, trois-quarts sur fond blanc ;
- 2 : `galerie/13`, de face ;
- 3 : `galerie/12`, deux cognac sur fond blanc, l'un de dos ;
- 4 : `galerie/16`, vue de dos ;
- 5 : `galerie/18`, cotes : 66 cm, 90 cm, assise 38 x 36,5, dossier 34 x 32, 40 x 40 au sol ;
- 6 : `galerie/17`, assise de près (macro).

**Cas particuliers :**
- **Quantité** non précisée chez le fournisseur (photos par deux) : à vérifier au panier (voir la fiche, `a_valider`).
- **Pieds** annoncés en hêtre, finition noyer.
- **Pivot** éventuel : jamais montré ni décrit (règle de Raji).
- **Vraie vue de dos** de ce coloris : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 66 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N85 (garniture foncée, pieds bois, anneau), `_travail/guide_hauteurs.py`. Graines entre les pieds, au-dessus et au-dessous de l'anneau. Sol y = 1175, assise y = 360, seuil 14.
- **Cotes :** 90 cm (hauteur totale) et 66 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le soir du 25-11, tout au premier essai (environ 2 minutes par image).

**Retouches :**
- Prise de l'image 1 (point central) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 71,265,117,312, puis un flou de 0,8. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (marque en bas, traces au centre) : même greffe, boîte 62,274,108,323, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque en L en bois cintré noyer, dos lisse à deux têtes de vis ;
- garniture en similicuir cognac, trois bandes surpiquées au dossier, deux coutures sur l'assise ;
- quatre pieds en bois courbé noyer, anneau repose-pieds noir vissé ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-coque-noyer-similicuir-cognac-66-cm`, 12 images, `gid://shopify/Product/16417658962245`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
