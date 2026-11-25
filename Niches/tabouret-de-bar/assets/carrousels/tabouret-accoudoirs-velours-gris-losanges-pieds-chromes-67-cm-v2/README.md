---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar avec accoudoirs, coque enveloppante en velours gris clair matelassée en losanges, quatre pieds fins chromés, repose-pieds en cadre carré, assise fixe à 67 cm — lot de 2"
fournisseur: "Temu 604024250156590"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar à accoudoirs en velours gris, 67 cm

Nouveau produit N90 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D20, îlot peint en bleu nuit à plan épais en marbre blanc, meubles hauts blancs, parquet foncé à chevrons. Le gris clair et le chrome ressortent.
- Pichet en céramique blanche avec des tulipes blanches, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/03`, un tabouret de trois-quarts sur fond blanc ;
- 2 : `galerie/04`, deux tabourets ;
- 3 : `detail/02`, deux tabourets sous un autre angle ;
- 5 : `galerie/05`, cotes : assise 67 cm, accoudoirs 83, total 100,5, 52 x 55 ;
- 6 : `galerie/03` recadrée, losanges de près (macro).
- Seul le gris est retenu : le beige n'a que 2 photos.

**Cas particuliers :**
- **Pas de vue de dos** chez le fournisseur : image 9 = trois-quarts droite, image 10 = gros plan du piètement.
- **Étiquette** cousue sur le côté dans les photos du fournisseur : jamais montrée.
- **Hauteur d'assise** : 67 cm sur le schéma, 65 cm dans le texte du fournisseur ; la fiche et le carrousel suivent le schéma.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 67 cm : pour un plan de 90 à 95 cm. »
  - Script repris du tabouret simili blanc à pieds chromés 68 cm (`_travail/guide_hauteurs.py`) : clair sur fond blanc, seuil 8.
  - Graines entre les pieds, au-dessus et au-dessous du repose-pieds. Sol y = 1165, assise y = 440.
- **Cotes :** 100,5 cm (hauteur totale) et 67 cm (assise), du fournisseur. Les 83 cm aux accoudoirs ne sont pas tracés : en perspective, le repère tomberait mal.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 (quota du compte 1 atteint), le 25-11, tout au premier essai sur ce compte.

**Retouches :**
- Prise de l'image 1 (marques sur les côtés et en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1109,226,1165,283. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 : déjà française, rien à faire.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- velours gris clair, coque enveloppante matelassée en losanges à l'intérieur, lisse à l'extérieur ;
- accoudoirs dans le prolongement du dossier, coussin d'assise à passepoil ;
- quatre pieds fins chromés, repose-pieds en cadre carré chromé, patins noirs ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-avec-accoudoirs-velours-gris-67-cm-lot-de-2`, 12 images, `gid://shopify/Product/16415512133957`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
