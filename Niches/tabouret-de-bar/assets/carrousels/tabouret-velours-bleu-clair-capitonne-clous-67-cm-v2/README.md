---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours bleu clair, haut dossier capitonné à boutons, clous argentés, anneau au dos, pieds en bois clair grisé avec barreaux, assise fixe à 67 cm — lot de 2"
fournisseur: "Temu 604292131995904"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours bleu clair capitonné à clous, 67 cm

Nouveau produit N61 : la fiche existait dans le vault, pas sur la boutique. C'est le même modèle que le N7 orange (`../tabouret-velours-orange-capitonne-bois-v2/`, pieds noirs), dont la configuration a été reprise. Ici, les pieds sont en bois clair grisé. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D13, îlot en chêne clair, plan blanc, parquet en chevrons, lumière neutre. Le bleu reste fidèle.
- Pichet en céramique blanche avec des tulipes blanches, serviette en lin pliée sur une assiette blanche vide.

**Références** :
- 1 : `galerie/26`, de face sur fond blanc ;
- 2 : `galerie/24`, recadrée sur le tabouret de droite (trois-quarts) ;
- 3 : `galerie/25`, recadrée sur le tabouret de gauche (trois-quarts, plus de côté) ;
- 4 : `galerie/24`, recadrée sur le tabouret de gauche vu de dos (anneau) ;
- 5 : `detail/06`, coloris gris, cotes : 103,5 cm, 67 cm, 40 cm, 49,5 x 47, 60 cm ;
- 6 : `galerie/26` recadrée, capitonnage et clous (macro).
- Les autres coloris (gris, bleu marine, orange, noir, crème) ne sont pas joints.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos (anneau argenté en haut au centre).
- **Anneau mal placé** : sur les images 3 et 7, Codex avait accroché l'anneau sur le bord du dossier, visible de face. Chez le fournisseur, il est au milieu du dos.
  - Image 7 : recadrée juste avant l'anneau (carré de 1180 px repris à 1254, zoom d'environ 6 %). Avant : `_travail/07-gros-plan-dossier-assise-avant-anneau.png`.
  - Image 3 : l'anneau était sur le fond blanc, à droite du bord. Le fond a été repeint jusqu'au bord interpolé, puis les derniers points retouchés. Avant : `_travail/03-cotes-base-avant-anneau.png`.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 67 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N58 (`_travail/guide_hauteurs.py`). Le test près du sol est changé en « min < 205 » : les pieds en bois clair grisé sont peu saturés, alors que l'ombre de sol reste au-dessus de 220.
  - Graines entre les pieds, au-dessus et au-dessous de la barre.
- **Cotes :** 103,5 cm (hauteur totale) et 67 cm (assise), toutes deux du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 25-11, tout au premier essai. Les images 3, 7 et 10 ont été récupérées dans `generated_images` : Codex était resté bloqué après la génération (code 124 à 450 s).

**Retouches :**
- Prise de l'image 1 : déjà française, rien à faire.
- Prise de l'image 12 (allemande, point au centre, terre en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 21,143,84,206, puis un flou de 0,6. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- velours bleu clair, dossier haut capitonné en losanges, coins du haut évasés, clous argentés sur les bords et sous l'assise ;
- anneau argenté au dos, pieds en bois clair grisé avec barreaux ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-bleu-clair-velours-capitonne-67-cm-lot-de-2`, 12 images, `gid://shopify/Product/16412263317829`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
