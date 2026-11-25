---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar design réglable en similicuir blanc effet croco, haut dossier enroulé capitonné de 5 strass, vérin, anneau repose-pieds et socle chromés, assise de 64 à 87 cm — lot de 2"
fournisseur: "Temu 609576032248966"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar design blanc, effet croco et strass, réglable

Nouveau produit N77 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D9, îlot en chêne vieilli, plan en béton gris, mosaïque et meubles anthracite. Le blanc et le chrome ressortent.
- Pichet en céramique blanche avec des roses blanches, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/07`, trois-quarts sur fond blanc ;
- 2 : `detail/13`, de face ;
- 3 : `galerie/06`, de profil ;
- 4 : `galerie/05`, de dos ;
- 5 : `galerie/03`, cotes (texte allemand ignoré) : 64 à 87 cm, total 104 à 125, 41,5 x 43, assise 37,5, dossier 38, anneau 22 à 48, socle 45 cm ;
- 6 : `detail/08`, dossier croco et strass de près (macro).

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Pivot** éventuel : jamais montré ni décrit (règle de Raji). « Rivets en cristal » du fournisseur : la fiche dit « strass ».
- **Hauteur réglable** : deux panneaux, Îlot (64 à 65 cm, plan d'environ 90 cm) et Table haute (75 à 80 cm, plan d'environ 105 cm), avec la phrase « Ce tabouret se règle de 64 à 87 cm : il convient aux deux. »
  - Script repris du N72 (`_travail/guide_hauteurs.py`), constantes reprises sur le profil.
  - Échelle : socle de 45 cm, soit 8,69 px/cm. Assise y = 439, sol y = 1160.
  - Le repose-pieds suit l'assise (22 à 48 cm du sol, fiche) : la colonne est raccourcie d'abord SOUS lui, ZONES (870, 1035) puis (655, 800), et rallongée sous lui, TRANCHE (875, 1030).
  - Le similicuir est blanc sur fond blanc : c'est le contour gris qui ferme la silhouette.
- **Cotes :** « 104 à 125 cm » (hauteur totale), « 64 à 87 cm » (assise) et « 45 cm » (socle), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 25-11. Les images 1, 6, 9 et 10 ont été récupérées dans `generated_images` : Codex était resté bloqué après la génération (code 124 à 450 s).

**Retouches :**
- Prise de l'image 1 (allemande) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1111,205,1163,257. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (allemande) : même greffe, boîte 1144,57,1201,119, puis un flou de 0,9. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- similicuir blanc brillant à grain croco ;
- haut dossier au bord supérieur enroulé, capitonné de 5 strass (2-1-2) ;
- levier, colonne, anneau repose-pieds et socle rond chromés ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-design-blanc-effet-croco-strass-lot-de-2`, 12 images, `gid://shopify/Product/16414100816197`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
