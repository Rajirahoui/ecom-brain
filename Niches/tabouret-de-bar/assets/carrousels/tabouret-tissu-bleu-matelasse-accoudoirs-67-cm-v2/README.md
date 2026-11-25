---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en tissu bleu, coque enveloppante matelassée à boutons avec accoudoirs, pieds fuselés en métal noir, repose-pieds carré, assise fixe à 67 cm — lot de 2"
fournisseur: "Temu 603566550946066"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en tissu bleu matelassé à accoudoirs, 67 cm

Nouveau produit N66 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D5, cuisine en noyer avec plan blanc. Le bleu ressort sur le noyer.
- Pichet en céramique blanche avec eucalyptus, petite pile de serviettes en lin.

**Références** :
- 1 : `galerie/01`, deux tabourets sur fond blanc ;
- 2 : `galerie/02` recadrée (1000,380,1780,1680) sur la vue de profil ;
- 3 : `galerie/04`, matelassage de près ;
- 4 : `galerie/03`, vraie vue de dos ;
- 5 : `galerie/02`, cotes : 54 x 57,5, 93,5 cm, 67 cm, dossier 27 cm, assise 36 x 42 ;
- 6 : `galerie/05`, bord de la coque et haut du pied (macro).

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 67 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N65, pour les pieds en métal noir (`_travail/guide_hauteurs.py`).
  - Sur le profil, l'assise est cachée dans la coque. SEAT = 372 a été déduit du rapport fiche (67 sur 93,5 cm, dossier de 27 cm).
- **Cotes :** 93,5 cm (hauteur totale) et 67 cm (assise), toutes deux du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Nom de modèle** du fournisseur : jamais cité.

**Moteur :** Codex compte 1, le 25-11, tout au premier essai. Les images 2, 3, 7 et 11 ont été récupérées dans `generated_images` : Codex était resté bloqué après la génération (code 124 à 450 s).

**Retouches :**
- Prise de l'image 1 (point au centre, terre en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1056,161,1111,216. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (sans broche de terre) : même greffe, boîte 1082,42,1141,102, puis un flou de 1,1, car le fond est flou. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- tissu bleu pétrole chiné ;
- coque enveloppante matelassée à petits boutons, accoudoirs, dos lisse ;
- pieds fuselés noirs à bague, repose-pieds carré ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-tissu-bleu-matelasse-67-cm-lot-de-2`, 12 images, `gid://shopify/Product/16413003481413`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
