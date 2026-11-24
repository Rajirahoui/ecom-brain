---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours côtelé beige, coque enveloppante à passepoil, gros coussin d'assise, quatre pieds en acier noir évasés, cadre repose-pieds bas, assise fixe à 65 cm — lot de 2"
fournisseur: "Temu 609323434528432"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours côtelé beige, 65 cm

Nouveau produit N30 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D21 « Vert forêt laqué ».
- Pichet en céramique blanche avec graminées séchées, planche ronde en bois foncé vide.

**Références** :
- 1 : `galerie/01`, deux tabourets sur fond blanc (`detail/01` = même photo) ;
- 2 : `galerie/07`, recadrée sur le tabouret (sans la notice de montage) ;
- 3 : `galerie/02`, deux tabourets à un îlot ;
- 5 : `galerie/05`, cotes (88 cm au total, 65 cm d'assise, dossier 29 cm, assise 39 x 41 cm, repose-pieds à 17 cm, 49 x 52 cm au sol) ;
- 6 : `galerie/04`, recadrée sur le velours côtelé.

**Cas particuliers :**
- **Pas de vue de dos propre** (le dos n'apparaît qu'avec une personne assise) : image 9 = trois-quarts depuis l'autre côté ; image 10 = pieds et repose-pieds.
- **Hauteur fixe** : un panneau, Îlot (plan de 90 à 95 cm), « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. » Guide copié de la coque blanche N29.
- **Cotes :** 88 cm (hauteur totale) et 65 cm (assise), du fournisseur.
- **Avis** (image 12) : n° 1, le seul, de `refs/temu-609323434528432/avis.json`, 5 étoiles, coloris Beige. Texte entier, mots inchangés : « Super qualité, les chaises hautes sont confortables et telles que décrites sur le descriptif. » Carte sur quatre lignes (sur trois, elle débordait sur les tabourets), posée sur la façade de l'îlot (y = 540).
- **Siège pivotant** annoncé par le fournisseur : ni montré ni écrit (règle de Raji). **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2, le 24-11 (compte 1 à sa limite de 5 h), tout au premier essai sur ce compte.

**Retouches :**
- Prise de l'image 1 (point entre les trous) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 152,108,210,165). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise du fond de l'image 12 (allemande) : même greffe, boîte 31,206,81,255. Avant : `_travail/12-fond-avis-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- velours côtelé beige à fines côtes verticales, coque enveloppante à passepoil, gros coussin ;
- quatre pieds en acier noir évasés, cadre repose-pieds carré bas ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-velours-cotele-beige-65-cm-lot-de-2`, 12 images, `gid://shopify/Product/16411660255557`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
