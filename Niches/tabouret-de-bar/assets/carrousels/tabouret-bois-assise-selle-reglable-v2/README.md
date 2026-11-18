---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en bois à assise selle teinte noyer, sans dossier, réglable de 60 à 81 cm — à l'unité"
fournisseur: "Temu 601099666161500"
created: 2026-11-18
statut: en ligne (2026-11-18), génération automatique du lot
---

# Carrousel v2 — Tabouret de bar en bois à assise selle, réglable

Fait dans la génération automatique lancée par Raji le 17-11, sur le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`) et le script Codex du rouge (`../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh`, repris de `../tabouret-industriel-carre-sans-dossier-lot-4-v2/`). Ce qui change : le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'avis, plus les cadrages d'un tabouret sans dossier (voir « Cas particuliers »).

**Décor :** D24 « Pierre grise brute », pour les images 1 et 12. D24 a un îlot : composition du gabarit. Îlot monolithe en pierre grise brute éclatée, plan en pierre assorti, à hauteur de bar (105 cm) ; derrière, un mur entier en tasseaux verticaux de chêne clair ; sol en grandes dalles de pierre calcaire pâle ; lumière du jour froide et douce venue d'une source hors champ. Habillage ajouté : une étagère flottante en chêne avec des bols en grès et quelques livres, deux suspensions dôme noires mates, un olivier dans un pot en pierre. Ajouts du brief : prise murale française sur les tasseaux, au-dessus du plan, deux objets sur l'îlot (un vase blanc avec des branches d'eucalyptus, un bol en grès gris vide), aucune nourriture. Îlot à 105 cm plutôt que 90 cm : le fournisseur montre le tabouret vérin sorti, les proportions de ses photos restent justes.

**Coloris :** 【Brun】, celui de la fiche (« bois teinte noyer »). Les trois photos du fournisseur de ce coloris (`galerie/03.jpg`, `galerie/09.jpg`, `detail/02.jpg`) sont un seul et même fichier. La couleur du prompt vient de la photo 1 et de la photo du client vue d'en haut : brun-roux moyen, chaleur ambrée, fil du bois droit.

**Références jointes au moteur** (toutes viennent de `refs/temu-601099666161500/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/03.jpg`, entière | forme et couleur : vue nette de trois-quarts, fond blanc, sans texte |
| `refs/2-client-profil.jpeg` | avis n° 3, coloris 【Brun】 (`avis-photos/003-1.jpeg`), recadrée (four retiré) | le tabouret vu de côté sous un plan en bois : assise par la tranche, manette, repose-pieds, vérin, socle. Une chaise noire en bois reste en partie dans le champ : le prompt dit de l'ignorer |
| `refs/3-client-assise.jpeg` | avis n° 6, coloris 【Brun】 (`avis-photos/006-1.jpeg`), recadrée sur le tabouret du premier plan | vraie couleur, dessus creusé de l'assise selle vu d'en haut |
| `refs/6-client-matiere.jpeg` | avis n° 20, coloris 【Brun】 (`avis-photos/020-1.jpeg`), recadrée sous les rayures | bois de l'assise de près, pour l'image 4 (avec la 3 pour la couleur). La partie haute de la photo, avec les rayures de l'assise abîmée, est coupée |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/04.jpg`, identique à `detail/03.jpg`). Pas de `refs/4-client-dos` : voir plus bas.

**Produit (bloc PRODUIT des prompts) :** assise selle en bois massif d'environ 41,5 × 31,5 cm et 4 cm d'épaisseur, rectangle aux coins très arrondis, dessus creusé, bord avant qui plonge en vague au milieu ; teinte noyer satinée. Dessous : platine noire, manette noire coudée à embout caoutchouc sur le côté droit ; un vérin noir mat ; repose-pieds en D en tube noir, fixé au vérin par un collier et qui fait le tour de l'avant ; large socle disque noir légèrement bombé de 41 cm. Ni dossier, ni pieds, ni chrome.

**Cas particuliers du brief appliqués :**
- **Sans dossier** : l'image 7 est un gros plan de l'assise (`07-gros-plan-assise.png`).
- **Pas de vue de dos réelle** : ni le fournisseur ni les clients ne montrent le tabouret de l'arrière. Pas de dos inventé : les images 9 et 10 deviennent deux autres positions prises parmi les angles des photos réelles. 9 : trois-quarts vu d'en haut, repose-pieds vers la gauche (`09-vue-plongeante.png`, angle de la photo du client `006-1`, miroir de `galerie/03.jpg`), qui montre le creux de l'assise. 10 : gros plan du repose-pieds, du vérin et du socle, de trois-quarts, coupé à gauche (`10-gros-plan-repose-pieds.png`, détail de `galerie/03.jpg`). L'image 11 garde le sens de `galerie/03.jpg` (repose-pieds vers la droite) : 9 et 11 ne se répètent pas.
- **Profil (image 6)** : vu du côté de la manette, comme la photo du client `003-1` : avant de l'assise à droite.
- **Réglable** : guide à deux panneaux, comme le gris ; la plage de 60 à 81 cm couvre l'îlot de 90 cm (assise de 60 à 65 cm) et la table haute de 105 cm (assise de 75 à 80 cm).
- **Vendu à l'unité** : l'image 1 montre quand même deux tabourets (gabarit).
- **Cotes (image 3)** : valeurs du fournisseur seulement (`galerie/04.jpg`) : assise de 41,5 cm de large, hauteur d'assise de 60 à 81 cm, socle de 41 cm. Pas de « Ø ». Pas tracés : la profondeur d'assise (31,5 cm, lisible sur la planche du fournisseur) parce qu'elle ne se lit pas sur une vue presque de face ; pas de hauteur totale (sans dossier, c'est la hauteur d'assise).
- **Avis** : un vrai avis en français qui convient existe (n° 1) : l'image 12 garde la carte, pas de `12-situation`.

**Moteur :** Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (garde-temps de 7 min, une relance, code 3 = quota). Deux files en parallèle (`fileA`, `fileB`), puis une file à la fois pour les reprises (`fileC` : image 1, `fileD` : fond 12). Les 13 générations sont passées au premier appel, de 60 s à 2 min 10 chacune. Aucun quota touché le 18-11 ; ChatGPT web (`generer_web.sh`, `gpt_image_web.mjs` du rouge) n'a pas servi.

Les prompts sont écrits par `_travail/ecrire_prompts.py` (structure exacte du gris). Repris des autres modèles du lot : la prise française détaillée, ajoutée aussi en ligne de composition des images 1 et 12, et les trois-quarts 9 et 11 en miroir. Après le 1er essai de l'image 1, la phrase sur la prise a été durcie : le bas de l'alvéole est vide, « exactly three features only ».

**Marges blanches :** Codex a cadré les images 6, 8, 9 et 11 trop serré (85 à 98 % de la hauteur, pour 75 % demandés). Leur fond est un blanc uni. Chaque image est réduite et recentrée sur une toile blanche par `_travail/marges.py`, ce qui ramène le tabouret à 80 % de la hauteur. Les blancs de 240 et plus sont d'abord poussés vers 255 pour qu'aucun cadre ne se voie. Les originaux sont dans `_travail/*-brut.png`. L'image 2 (83 % en hauteur et en largeur, 110 px de marge tout autour) est gardée telle quelle.

| # | Fichier | Contrôle (18/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | Refaite une fois. 1er essai (`_travail/01-ilot-deux-tabourets-essai1-rejete.png`) : prise à deux trous avec un point en haut ET un en bas (modèle allemand). 2e essai (phrase de prise durcie) : prise ronde française zoomée, deux trous côte à côte, broche de terre métallique en haut, rien en bas. 2 tabourets entiers devant l'îlot en pierre grise brute, mur de tasseaux en chêne, étagère avec bols et livres, deux suspensions noires, olivier en pot de pierre, vase d'eucalyptus et bol en grès sur le plan, dalles calcaire. Plan nettement plus haut que les assises. Les deux tabourets prennent environ 61 % de la largeur. Produit fidèle : assise selle teinte noyer au bord avant creusé, manette, repose-pieds en D, vérin et socle disque noirs. Ni dehors, ni personne, ni nourriture. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts (repose-pieds vers la droite, manette à gauche), à droite presque de face, creux de l'assise visible. Entiers. |
| 3 | `03-cotes.png` | `_travail/cotes.py` sur `_travail/03-cotes-base.png` : 41,5 cm au-dessus de l'assise (bords gauche et droit), 60 à 81 cm à droite, du dessus de l'assise au sol, 41 cm sous le socle. Coordonnées mesurées par balayage des lignes et des colonnes non blanches. |
| 4 | `04-macro-bois.png` | Bois teinte noyer satiné, fil droit ; le bord arrondi de l'assise traverse l'image en diagonale. Ni rayure, ni nœud, ni chêne clair. Un peu plus roux que la photo 1, dans la plage des photos des clients. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Îlot de 90 cm, assise de 60 à 65 cm ; table haute de 105 cm, assise de 75 à 80 cm ; « Ce tabouret se règle de 60 à 81 cm : il convient aux deux. » Silhouette tirée de `06-profil.png` par seuil (le remplissage depuis les coins du gris bouchait la boucle du repose-pieds), vérin raccourci en deux tronçons (370-605 sous la manette, 680-955 sous le repose-pieds). |
| 6 | `06-profil.png` | Profil strict côté manette, avant de l'assise à droite, assise par la tranche, repose-pieds vu de côté. Marges remises. |
| 7 | `07-gros-plan-assise.png` | Gros plan de l'assise selle vue un peu d'en haut, creux et bord avant, platine et manette, coupé à droite. |
| 8 | `08-face.png` | Face stricte : bord avant et son creux face à l'objectif, repose-pieds centré, manette d'un côté. Marges remises. |
| 9 | `09-vue-plongeante.png` | Trois-quarts vu d'en haut, repose-pieds vers la gauche, dessus creusé de l'assise visible, manette en partie cachée de l'autre côté. Marges remises. |
| 10 | `10-gros-plan-repose-pieds.png` | Gros plan du repose-pieds en D, du collier, du vérin et du socle bombé, coupé à gauche et en haut. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant dans le sens de `galerie/03.jpg`, repose-pieds vers la droite, manette à gauche. Marges remises. |
| 12 | `12-avis-client.png` | Refait une fois. 1er fond (`_travail/12-fond-avis-essai1-rejete.png`) : prise avec une broche en haut et une marque en bas, refusée comme allemande. 2e fond (`_travail/12-fond-avis.png`, même prompt que l'image 1 refaite) : prise zoomée, deux trous, broche de terre en haut, rien de net en bas (française). Mêmes îlot, tasseaux, étagère, suspensions et olivier qu'à l'image 1 ; vase à gauche, bol à droite. Carte `_travail/carte_avis.py` posée sur la pierre de l'îlot (haut de la carte à y = 570), au centre vide entre les deux tabourets. |

**Avis retenu (image 12) :** avis n° 1 de `refs/temu-601099666161500/avis.json`, coloris 【Brun】 (celui de la fiche), 5 étoiles, 23 oct. 2025. Texte complet : « Çe siège est parfait dans la cuisine et me permet de préparer les repas avec moins de fatigue: beaucoup de choses peuvent se faire assise, éplucher les légumes, tourner des confitures ou une sauce, etc, le toutca bonne hauteur. Il est de bonne facture, solide, bien équilibré, beau et confortable. Il est cependant dommage que le schéma de montage qui l’accompagne concerne une chaise à 4 pieds! On a perdu un peu de temps à monter, démonter et remonter… ». Gardé : la phrase qui parle du produit, entière, mots inchangés : « Il est de bonne facture, solide, bien équilibré, beau et confortable. » Coupés : le début (fautes « Çe » et « toutca », qu'on ne peut pas corriger) et la fin (notice de montage d'une autre chaise). La carte porte cinq étoiles et la citation sur trois lignes, rien d'autre (ni nom, ni date, ni modèle). Écartés : n° 2 (général, parle de l'emballage), n° 3 (la notice qui manque), n° 4 « très belle article / assise tout bois plein » (coloris Bois foncé, faute d'accord), n° 20 (3 étoiles, assise abîmée) ; n° 5 à 8 en allemand ou en espagnol.

## En ligne sur Shopify (2026-11-18)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-bois-assise-selle-reglable` (`gid://shopify/Product/16369362993477`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Sauvegarde des 9 médias du v1 (identifiants, textes alternatifs, URL) avant l'envoi : `sauvegarde-produit/tabouret-bois-assise-selle-reglable-v1-medias.json`, dans le dossier temporaire de la session du lot (hors vault).
- Envoi en JPEG qualité 86, nommés `tabouret-de-bar-bois-assise-selle-reglable-<NN-nom>.jpg`, par `outils/carrousel_un.py` (même dossier temporaire).
- Ordre de l'opération : nouvelles images ajoutées, attente qu'elles soient prêtes (12 READY), puis retrait des 9 anciennes (aucune erreur).
- Vérifié sur la boutique (`/products/tabouret-de-bar-bois-assise-selle-reglable.json`) : 12 images, première image avec le texte alternatif « Deux tabourets de bar à assise selle en bois teinte noyer devant un îlot en pierre grise brute ».
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-bois-assise-selle-reglable.json`, qui pointe désormais vers ce dossier (`carrousel`).

Les copies de ce produit (registre `fiches-produits/_copies.md`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
