---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à coque en bouclette crème, dossier étroit, arceau en métal doré formant les accoudoirs, quatre pieds en bois teinte noyer, repose-pieds carré doré, assise fixe à 67,5 cm, hauteur totale 88 cm — lot de 2"
fournisseur: "Temu 609494427878988"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en bouclette crème, arceau doré, 67,5 cm

Nouveau produit N99 : la fiche existait dans le vault, pas sur la boutique. Même annonce pour deux versions (N99 bouclette crème et doré, N100 similicuir marron et noir), deux fiches. Configuration : `_travail/config.json` (commune : `scratchpad/cfg_n99_n100.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D20, îlot peint en bleu nuit à plan épais en marbre blanc, meubles hauts blancs, parquet foncé en chevrons. La bouclette crème, le doré et le noyer ressortent.
- Pichet en céramique blanche avec des tulipes blanches, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/06`, trois-quarts sur fond blanc ;
- 2 : `galerie/02`, deux tabourets devant un îlot (décor ignoré) ;
- 3 : `galerie/07`, l'arceau doré autour du dossier, de près ;
- 5 : `galerie/05`, schéma des cotes (titre en allemand ignoré) : 67,5 cm, 88, 54,7 aux accoudoirs, assise 42, repose-pieds à 25,5, 48 x 44 au sol ;
- 6 : `galerie/08`, bouclette de près (macro).

**Cas particuliers :**
- **Coque** : le fournisseur annonce du plastique et un panneau à base de bois pour la coque, des pieds en « bois massif » (voir la fiche, `a_valider`).
- **Pivot** éventuel : jamais montré ni décrit (règle de Raji).
- **Pas de vue de dos** chez le fournisseur : image 9 = trois-quarts droite, image 10 = gros plan du piètement.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 67,5 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N84 (tissu clair, pieds bois), `_travail/guide_hauteurs.py`. Graines sous l'arceau, entre les pieds, au-dessus et au-dessous du repose-pieds. Sol y = 1134, assise y = 365, seuil 10.
- **Cotes :** 88 cm (hauteur totale, haut de l'arceau) et 67,5 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le soir du 25-11. Images 6, 9 et 12 récupérées dans `generated_images` (Codex bloqué après la génération).

**Retouches :**
- Prise de l'image 1 : déjà française, rien à faire.
- Prise de l'image 12 (point central, marques sur les côtés et en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 78,123,127,172, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque d'une seule pièce en bouclette crème, assise et dossier étroit et haut ;
- arceau en tube rond doré autour du dossier, qui forme les accoudoirs et redescend sur les côtés de l'assise ;
- quatre pieds plats en bois teinte noyer, repose-pieds carré doré, patins ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-bouclette-creme-arceau-dore-pieds-bois-67-cm-lot-de-2`, 12 images, `gid://shopify/Product/16417424638277`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
