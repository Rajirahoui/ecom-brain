---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar sans dossier, assise en selle en similicuir noir (six panneaux, passepoil), pieds noirs, repose-pieds en cadre, assise fixe à 61 cm — lot de 4"
fournisseur: "Temu 607419589593618"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar noir rembourré sans dossier, 61 cm

Nouveau produit N89 : la fiche existait dans le vault, pas sur la boutique. Même modèle que le N81 (gris et blanc), ici tout noir : configuration reprise du N81 (`_travail/config.json`, `scratchpad/cfg_n89.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D13, îlot en chêne clair à plan blanc épais, parquet en chêne à chevrons. Le noir ressort.
- Pichet en céramique blanche avec des tulipes blanches, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/02` recadrée, un tabouret de trois-quarts sur fond blanc ;
- 2 : `galerie/11`, deux tabourets devant un îlot ;
- 3 : `galerie/10`, quatre tabourets devant un îlot ;
- 5 : `galerie/08`, cotes en pouces converties : 61 cm, assise 50 x 32,5, rembourrage 8 cm, 40,4 x 33 au sol ;
- 6 : `galerie/04` recadrée sans le bandeau texte, similicuir de près (macro).

**Cas particuliers :**
- **Repose-pieds** : les photos montrent un CADRE de quatre traverses rondes vissées aux pieds, pas un H. Fiche corrigée le 25-11 (caractéristiques, description, `a_valider`), comme le N81.
- **Sans dossier** : image 9 = vue plongeante, image 10 = gros plan des pieds.
- **Hauteur fixe** : un panneau Îlot (plan de 85 à 90 cm, fiche) avec la phrase « Assise fixe à 61 cm : pour un plan de 85 à 90 cm. »
  - Script repris du N80, pour le métal noir (`_travail/guide_hauteurs.py`).
  - Graines entre les pieds et sous la traverse. Sol y = 1140, assise y = 152.
- **Cotes :** « 61 cm » (hauteur d'assise) et « 50 cm » (largeur de l'assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marques** de l'annonce : jamais citées.

**Moteur :** Codex compte 2 (quota du compte 1 atteint), le 25-11, tout au premier essai sur ce compte.

**Retouches :**
- Prise de l'image 1 (petites encoches sur les côtés du socle) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 375,125,463,215. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (petite prise d'un autre type) : même greffe, boîte 61,179,101,219, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- assise rectangulaire en selle, similicuir noir, passepoil, six panneaux surpiqués ;
- quatre pieds noirs à section carrée, ceinture sous l'assise ;
- repose-pieds en cadre de quatre traverses rondes vissées, patins noirs ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-noir-rembourre-sans-dossier-61-cm-lot-de-4`, 12 images, `gid://shopify/Product/16415461441861`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
