---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar industriel noir et bois vieilli, sans dossier, assise fixe à 71 cm — lot de 2"
fournisseur: "Temu 601099662939845"
created: 2026-11-17
statut: en ligne (2026-11-17), génération automatique du lot
---

# Carrousel v2 — Tabouret de bar industriel noir et bois vieilli

Fait par la génération automatique lancée par Raji le 17-11, sur le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`) et le moteur Codex du rouge (`../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh`). Seuls le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'avis changent, plus les cadrages imposés par un tabouret sans dossier à piètement carré (voir « Cas particuliers »).

**Décor :** D8 « Enduit arrondi et zellige vert », pour les images 1 et 12. D8 a un îlot : composition du gabarit. Îlot aux angles arrondis en enduit blanc chaud, plan en noyer, à 98 cm (assise à 71 cm, donc 27 cm d'écart), crédence en zellige vert bouteille, parquet chêne. Habillage ajouté : étagère en noyer avec bols en grès et cruche en laiton, applique en laiton, deux suspensions globe opalines. Ajouts du brief : prise murale française (ronde, deux trous, broche de terre), deux objets sur l'îlot (cruche en grès avec branches d'olivier, carafe d'eau), aucune nourriture.

**Coloris :** celui de la fiche, « Couleur Du Grain De Bois Rétro » chez le fournisseur (décor bois vieilli, `#6b4a2f`). La couleur du prompt vient des photos de clients de ce coloris : brun moyen chaud, reflets miel, taches et stries presque noires. La galerie du fournisseur tire vers l'orangé.

**Références jointes au moteur** (toutes viennent de `refs/temu-601099662939845/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/05.jpg`, tabouret de gauche recadré | forme : vue nette de trois-quarts, coloris rétro, sans texte |
| `refs/2-client-couleur.jpeg` | avis n° 49, coloris Rétro (`avis-photos/049-1.jpeg`, recadrée) | vraie couleur de l'assise et de l'acier, barreaux vus d'en haut. Photo prise dehors : deux trouées de la palette du fond (gravier, herbe) repeintes en gris pour qu'aucun jardin n'entre dans le moteur |
| `refs/3-client-assise-barreaux.jpeg` | avis n° 22, coloris Rétro (`avis-photos/022-2.jpeg`, recadrée) | décor de l'assise de près, chant, pieds carrés, barreaux décalés |
| `refs/6-client-matiere.jpeg` | avis n° 22 (`avis-photos/022-2.jpeg`, recadrée sur l'assise) | matière, pour l'image 4 (avec la 2 pour la couleur) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/04.jpg`). Pas de `refs/4-client-dos` : voir ci-dessous.

**Cas particuliers du brief appliqués (17-11) :**
- **Sans dossier** : l'image 7 est un gros plan de l'assise (`07-gros-plan-assise.png`).
- **Pas de vue de dos réelle** : aucune photo de client ou du fournisseur n'est prise de l'arrière, et ce piètement carré est le même sur ses quatre faces, si bien qu'un « dos » ne serait qu'une copie de la face. Pas de dos inventé : les images 9 et 10 deviennent deux autres positions, prises parmi les angles des photos réelles. 9 : vue de face légèrement plongeante, qui montre le dessus de l'assise (`09-vue-plongeante.png`, angle de l'avis n° 49). 10 : gros plan des pieds, des deux niveaux de repose-pieds et des patins, de trois-quarts, coupé à gauche (`10-gros-plan-repose-pieds.png`, détails de `galerie/15-16.jpg`).
- **Face (image 8)** : de face strict, ce piètement serait identique au profil de l'image 6. L'image 8 montre donc le tabouret de face « par un pied » (tourné de 45°, symétrique), et l'image 11 un trois-quarts plus fermé.
- **Hauteur fixe** : le guide (image 5) n'a qu'un panneau, recentré. 71 cm + 25 à 30 cm donnent un plan de 96 à 101 cm : panneau « Bar, plan de 95 à 100 cm », le plan conseillé de la fiche. Ni îlot de 90 cm (19 cm d'écart), ni table haute de 105 cm (34 cm).
- **Avis** : un vrai avis en français qui convient existe (n° 9) : l'image 12 garde la carte.

**Moteur :** Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (garde-temps de 7 min, une relance), deux files en parallèle (`fileA`, `fileB`). 11 images au premier essai, de 50 s à 3 min 30 chacune ; l'image 9 refaite une fois (2e essai, 80 s). Aucun quota touché, ChatGPT web (`generer_web.sh`, `gpt_image_web.mjs` du rouge) pas utilisé.

Les prompts sont écrits par `_travail/ecrire_prompts.py`.

| # | Fichier | Contrôle (17/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | 2 tabourets entiers devant l'îlot en enduit aux angles arrondis, plan noyer, crédence zellige vert, étagère noyer avec bols et cruche en laiton, applique, deux globes, cruche d'olivier et carafe sur l'îlot, prise française ronde (zoomée : deux trous, broche de terre). Plan nettement plus haut que les assises. Les deux tabourets prennent environ 60 % de la largeur. Produit fidèle : assise ronde décor bois vieilli, quatre pieds carrés noirs évasés, barreaux sur deux niveaux décalés, patins. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche par l'angle (un pied en avant), à droite presque de face. |
| 3 | `03-cotes.png` | `_travail/cotes.py` : assise de 30 cm, hauteur de 71 cm, barreaux avant de 18,5 cm (haut) et 22,5 cm (bas), tracés d'un pied à l'autre comme sur la planche du fournisseur. Pas de « Ø ». Pas d'autre cote : le fournisseur n'en donne pas. |
| 4 | `04-macro-bois.png` | Décor bois vieilli brun chaud, reflets miel, taches sombres ; le bord arrondi de l'assise traverse l'image en diagonale, chant visible dessous. Mat, ni vernis ni chêne clair. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Un seul panneau recentré : bar, plan de 95 à 100 cm, assise 71 cm, 25 à 30 cm d'écart ; « Assise fixe à 71 cm : pour un plan de bar de 95 à 100 cm. » Silhouette tirée de `06-profil.png` par seuil (le blanc entre les pieds et les barreaux reste vide ; le remplissage depuis les coins du gris faisait un trapèze plein). |
| 6 | `06-profil.png` | Élévation de côté stricte, assise vue par la tranche. |
| 7 | `07-gros-plan-assise.png` | Gros plan de l'assise, du cadre noir vissé et du haut des pieds, coupé à droite. |
| 8 | `08-face.png` | Face « par un pied », symétrique, caméra un peu au-dessus de l'assise (le prompt la voulait à hauteur d'assise ; gardé, le produit est fidèle). |
| 9 | `09-vue-plongeante.png` | Refaite une fois. 1er essai (`_travail/09-vue-plongeante-essai1-rejete.png`, caméra à 40°) : trois barreaux sur la face avant et barreaux latéraux en moignons, pas fidèle. 2e essai (caméra à 25°, nombre de barreaux écrit) : deux barreaux par face, barreaux arrière visibles entre les pieds arrière, barreaux latéraux décalés, dessus de l'assise visible. |
| 10 | `10-gros-plan-repose-pieds.png` | Gros plan des pieds et des deux niveaux de barreaux, de trois-quarts, coupé à gauche, patins sous les pieds. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant, tourné à gauche. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` (décor D8, mêmes îlot, crédence et objets qu'à l'image 1 ; cruche et carafe aux deux bouts de l'îlot), carte `_travail/carte_avis.py` posée sur l'enduit de l'îlot (y = 520), au centre vide entre les deux tabourets. |

**Avis retenu (image 12) :** avis n° 9 de `refs/temu-601099662939845/avis.json`, coloris « Couleur Du Grain De Bois Rétro / 2 pièces » (le coloris de la fiche), 4 étoiles, 28 juin 2026. Texte complet : « Montage facile / Correspond au descriptif ». C'est le seul avis en français de ce coloris ; il parle du montage et de la fidélité au descriptif. La carte le garde en entier, mots inchangés, sur les deux lignes du client : « Montage facile / Correspond au descriptif ». Quatre étoiles pleines et une grisée, la citation, rien d'autre (ni nom, ni date, ni modèle).

## En ligne sur Shopify (2026-11-17)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-industriel-noir-et-bois-lot-de-2` (`gid://shopify/Product/16369196335429`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Sauvegarde des 9 médias du v1 (identifiants, textes alternatifs, URL) avant l'envoi : `sauvegarde-produit/tabouret-industriel-noir-bois-sans-dossier-v1-medias.json`, dans le dossier temporaire de la session du lot.
- Envoi en JPEG qualité 86, nommés `tabouret-de-bar-industriel-noir-et-bois-lot-de-2-<NN-nom>.jpg`.
- Ordre de l'opération : nouvelles images ajoutées, attente qu'elles soient prêtes (12 READY), puis retrait des 9 anciennes.
- Vérifié sur la boutique (`/products/tabouret-de-bar-industriel-noir-et-bois-lot-de-2.json`) : 12 images, première image avec le texte alternatif « Deux tabourets de bar industriels noir et bois vieilli devant un îlot en enduit blanc, crédence en zellige vert ».
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-industriel-noir-bois-sans-dossier.json`, qui pointe désormais vers ce dossier (`carrousel`).

Les 2 copies de ce produit (`tabouret-industriel-noir-bois-sans-dossier--noir` et `--vintage`, registre `fiches-produits/_copies.md`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
