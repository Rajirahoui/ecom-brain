---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en tissu chenille beige, dossier ovale entouré d'un arceau doré, pieds noirs à embouts dorés, repose-pieds en Y, assise fixe à 65,5 cm — lot de 2"
fournisseur: "Temu 609855205131518"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar beige en chenille à arceau doré, 65,5 cm

Nouveau produit N79 : la fiche existait dans le vault, pas sur la boutique. Même annonce Temu que l'autre coloris (N78 marron clair, N79 beige), deux fiches. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D6, cuisine en bois foncé, îlot à plan cascade en bois sombre, crédence en carreaux beiges. Le crème, le noir et le doré ressortent.
- Pichet en céramique crème avec des graminées séchées, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/07`, trois-quarts sur fond blanc ;
- 2 : `detail/36`, autre trois-quarts ;
- 3 : `detail/35`, de profil ;
- 4 : `detail/38`, de dos ;
- 6 : `galerie/13`, chenille et arceau de près (macro).
- 5 : `galerie/02`, cotes (texte allemand ignoré) : 52 x 57 x 87, assise 65,5 cm, repose-pieds à 20 cm.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Couleur** : les deux teintes (marron clair taupe et beige crème) sont proches sur les photos. Les photos ont été triées par coloris. La couleur reste à vérifier à la commande (voir la fiche, `a_valider`).
- **« Hauteur réglable »** du titre fournisseur = patins réglables de 1 cm, pas un vérin : assise fixe.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65,5 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N63, pour les pieds en métal noir (`_travail/guide_hauteurs.py`).
  - Graines entre les pieds, sous le repose-pieds, dans le triangle du Y et sous l'arceau. Sol y = 1141, assise y = 388.
- **Cotes :** 87 cm (hauteur totale) et 65,5 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 25-11. Les images 2, 6, 7 (deux essais), 8 et 11 ont été récupérées dans `generated_images` : Codex était resté bloqué après la génération (code 124 à 450 s).

**Retouches :**
- Prise de l'image 1 (marques au centre et en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1140,222,1190,272. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (point au centre, marques sur les côtés et en bas) : même greffe, boîte 1110,195,1169,254, puis un flou de 0,9. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- chenille beige chinée, dossier ovale rembourré ;
- arceau en tube doré autour du dossier, qui sert d'accoudoirs ;
- pieds fuselés noirs à embouts dorés, repose-pieds en Y ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-beige-chenille-noir-et-dore-65-cm-lot-de-2`, 12 images, `gid://shopify/Product/16414337171781`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
