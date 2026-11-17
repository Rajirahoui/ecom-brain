---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar industriel carré, bois rustique et métal noir, sans dossier, assise fixe à 72 cm — lot de 4"
fournisseur: "Temu 603562541170348"
created: 2026-11-17
statut: en ligne (2026-11-18), génération automatique du lot
---

# Carrousel v2 — Tabouret de bar industriel carré, bois rustique et métal noir

Génération automatique lancée par Raji le 17-11, sur le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`) et le script Codex du rouge (`../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh`). Ce qui change : le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'avis. Les cadrages d'un tabouret sans dossier à piètement carré sont repris de l'industriel noir et bois (`../tabouret-industriel-noir-bois-sans-dossier-v2/`) et du métal noir empilable (`../tabouret-metal-noir-empilable-76-cm-lot-4-v2/`).

Préparé le 17-11 vers 13 h pendant que les deux moteurs d'images étaient à court de quota (références, prompts, scripts, carte, textes alternatifs), généré et mis en ligne le 18-11 après minuit, quand le quota Codex est revenu.

**Décor :** D21 « Vert forêt laqué », pour les images 1 et 12. D21 a un îlot : composition du gabarit. Îlot à façade en lattes de chêne clair, plan en pierre beige pâle, rehaussé à 100 cm (assise à 72 cm, donc 28 cm d'écart) ; derrière, façades laquées vert sapin à poignées laiton, plan de travail en pierre pâle et crédence en marbre clair veiné de gris ; parquet chêne chaud ; lumière dorée du soir venue d'une source hors champ. Habillage ajouté : une étagère en chêne avec des bols en grès crème, deux suspensions coniques en laiton. Ajouts du brief : prise murale française sur la crédence, deux objets sur l'îlot (un vase blanc avec des tulipes blanches, un bougeoir en laiton), aucune nourriture. Lattes de chêne **clair** voulues pour que l'assise brune et les pieds noirs ressortent.

**Coloris :** un seul chez le fournisseur (« Couleur », brun rustique et noir). La couleur du prompt vient de la photo du client : brun moyen chaud, taches fumées brun-gris, fines veines sombres, chant d'un brun plus clair.

**Références jointes au moteur** (toutes viennent de `refs/temu-603562541170348/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/03.jpg`, entière | forme : quatre tabourets nets sur fond blanc, sans texte, vus de trois-quarts un peu d'en haut ; les tabourets se chevauchent trop pour en isoler un proprement |
| `refs/2-client-couleur.jpeg` | avis n° 5 du relevé complet (`avis-photos/005-1.jpeg`), recadrée sur un tabouret | vraie couleur de l'assise et de l'acier, dessus de l'assise, cadre et barreaux décalés, vu d'en haut |
| `refs/3-client-rangee.jpeg` | même avis (`avis-photos/005-2.jpeg`), recadrée (étagère de droite retirée) | trois tabourets en rang : chant de l'assise, cadre vu de côté, barreaux décalés |
| `refs/6-client-matiere.jpeg` | même avis (`avis-photos/005-1.jpeg`), recadrée sur l'assise | matière, pour l'image 4 (avec la 2 pour la couleur) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/02.jpg`, identique à `detail/01.jpg`). Pas de `refs/4-client-dos` : voir plus bas.

**D'où viennent les photos de clients.** `avis.json` ne garde aujourd'hui que 4 avis, sans photo. Les photos de `avis-photos/` viennent du relevé complet du 14-11 (42 avis, version du fichier dans le commit `cc3a7b7f`). Dans ce relevé, `005-1` et `005-2` sont les deux photos de l'avis n° 5 (5 étoiles, « facile et rapide a monter », 28 avr. 2026), avec le même `goodsId` 603562541170348 : c'est bien ce modèle. Les autres photos ne sont pas de cette fiche et ne sont pas utilisées : `008-1` (`goodsId` 603938552134283), `011-1` (604047117503323), `013-1` et `013-2` (603875788571635). Les deux photos du client sont prises d'en haut au grand-angle : les pieds y semblent se resserrer vers le sol ; le prompt rappelle qu'ils sont droits et parallèles. Sur les 11 images, ils le sont.

**Produit (bloc PRODUIT des prompts) :** assise carrée de 30 × 30 cm, 2 cm d'épaisseur, coins légèrement arrondis, débord d'environ 1 cm, décor bois rustique mat ; ceinture carrée en plats d'acier noir sous l'assise, têtes de vis rondes ; quatre pieds droits en tube carré d'acier noir mat ; un barreau plat par face, cadre repose-pieds à 23 cm du sol, les deux barreaux qui arrivent sur un même pied décalés ; bouts de pieds carrés. Ni dossier, ni vérin, ni chrome.

**Cas particuliers du brief appliqués :**
- **Lot de 4** : l'image 1 montre deux tabourets (gabarit), et le prompt précise qu'il n'y en a pas d'autres dans l'image.
- **Sans dossier** : l'image 7 est un gros plan de l'assise (`07-gros-plan-assise.png`).
- **Pas de vue de dos réelle** : aucune photo de client ou du fournisseur n'est prise de l'arrière, et ce piètement carré est le même sur ses quatre faces. Pas de dos inventé : les images 9 et 10 deviennent deux autres positions prises parmi les angles des photos réelles. 9 : trois-quarts plongeant, côté étroit à gauche (`09-vue-plongeante.png`, angle de la photo du client `005-1`, miroir de `galerie/03.jpg`). 10 : gros plan des pieds et du cadre repose-pieds, de trois-quarts, coupé à gauche (`10-gros-plan-repose-pieds.png`, détail de `galerie/03.jpg`). L'image 11 garde le sens de `galerie/03.jpg` (côté étroit à droite) : 9 et 11 ne se répètent pas.
- **Face (image 8)** : de face strict, ce piètement serait identique au profil de l'image 6. L'image 8 montre le tabouret de face « par un pied » (tourné de 45°, symétrique), comme les deux modèles carrés du lot.
- **Hauteur fixe** : le guide (image 5) n'a qu'un panneau, recentré. 72 cm + 25 à 30 cm donnent un plan de 97 à 102 cm : ni îlot de 90 cm (18 cm d'écart), ni table haute de 105 cm (33 cm). Panneau « Bar, plan d'environ 100 cm », plan dessiné à 100 cm (28 cm d'écart), même tournure que le gris (« plan d'environ 90 cm »). Phrase du bas : « Assise fixe à 72 cm : pour un plan de bar d'environ 100 cm. » Le fournisseur annonce un plan de 89 à 99 cm (texte de la fiche, pas touché) : 100 cm en est le haut, arrondi ; le bas de sa plage ne laisse que 17 cm, sous la règle des 25 à 30 cm écrite en tête de la planche.
- **Cotes (image 3)** : valeurs du fournisseur seulement (`galerie/02.jpg` et fiche) : 30 cm et 30 cm (les deux côtés de l'assise), 72 cm (hauteur d'assise, aussi hauteur totale), 23 cm (repose-pieds). Pas de « Ø ». Base en trois-quarts vu un peu d'en haut, comme la planche du fournisseur, pour que les deux côtés de l'assise se lisent. Pas tracés : le plan conseillé (pas une cote du tabouret), le poids, la charge.
- **Avis** : un vrai avis en français qui convient existe (n° 4) : l'image 12 garde la carte, pas de `12-situation`.

**Moteur :** Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (garde-temps de 7 min, une relance), deux files en parallèle (`fileA`, `fileB`), puis `fileC` pour la reprise de l'image 8. Les 11 images sont sorties au premier essai, de 65 s à 3 min 25 chacune ; l'image 8 a été refaite une fois (75 s). Aucun quota touché le 18-11. ChatGPT web (`generer_web.sh`, `gpt_image_web.mjs` du rouge) pas utilisé. Le 17-11, aucun moteur n'avait été essayé : le quota des deux était épuisé.

Les prompts sont écrits par `_travail/ecrire_prompts.py`. Repris des autres modèles du lot : la prise française détaillée, ajoutée aussi en ligne de composition des images 1 et 12 ; les barreaux avant et arrière cachés derrière les pieds au profil ; les trois-quarts 9 et 11 en miroir.

| # | Fichier | Contrôle (18/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | 2 tabourets entiers devant l'îlot en lattes de chêne clair, plan en pierre beige, façades vert sapin à poignées laiton, crédence en marbre, étagère en chêne avec bols crème, deux suspensions coniques en laiton, vase de tulipes et bougeoir sur l'îlot, parquet chêne. Prise zoomée : deux trous ronds, broche de terre en haut, rien de net en bas, ni griffes (française). Plan nettement plus haut que les assises. Les deux tabourets prennent environ 62 % de la largeur. Produit fidèle : assise carrée décor bois rustique, ceinture noire, quatre pieds droits, un barreau par face. Ni dehors, ni personne, ni nourriture. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face. Entiers. |
| 3 | `03-cotes.png` | `_travail/cotes.py` : 30 cm et 30 cm sur les deux bords arrière du dessus de l'assise, 72 cm à gauche (du coin avant gauche de l'assise au bas du pied avant gauche), 23 cm du sol au dessous du barreau avant, le long du pied avant droit. La base (`_travail/03-cotes-base.png`) est sortie face large à gauche et pied le plus proche à droite, l'inverse du prompt : gardée, elle est fidèle et tout se lit ; la cote 23 cm est posée à gauche du pied avant droit, étiquette à gauche de la ligne. Coordonnées mesurées par `_travail/mesurer_cotes.py` (aperçu `_travail/03-cotes-mesure.png`) ; le coin arrière gauche repris à la main (le bord arrière est presque plat, l'extrême glissait). L'étiquette du côté court est poussée hors de la ligne pour ne pas mordre sur l'assise. |
| 4 | `04-macro-bois.png` | Décor bois rustique mat, brun chaud, taches sombres, veinage fin ; un coin arrondi et le chant traversent l'image en diagonale. Ni vernis, ni chêne clair. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Un seul panneau recentré : bar, plan d'environ 100 cm, assise 72 cm, 25 à 30 cm d'écart. Silhouette tirée de `06-profil.png` par seuil, nette : assise, ceinture, deux pieds, un barreau. |
| 6 | `06-profil.png` | Élévation de côté stricte, assise vue par la tranche, ceinture et barreau de ce côté avec leurs têtes de vis, rien ne dépasse des pieds. |
| 7 | `07-gros-plan-assise.png` | Gros plan de l'assise, de la ceinture noire, des têtes de vis et du haut des pieds, coupé à droite. |
| 8 | `08-face.png` | Refaite une fois. 1er essai (`_travail/08-face-essai1-rejete.png`) : vu d'en haut, dessus de l'assise visible, trop proche de la 9 alors que le prompt voulait la caméra à hauteur d'assise. 2e essai (caméra exigée exactement à hauteur du dessus de l'assise) : de face par un pied, symétrique, assise vue par la tranche, barreaux décalés. |
| 9 | `09-vue-plongeante.png` | Trois-quarts vu d'en haut, côté étroit à gauche, dessus de l'assise entier, un barreau par face, décalés, pieds droits. |
| 10 | `10-gros-plan-repose-pieds.png` | Gros plan des pieds et du cadre repose-pieds, têtes de vis aux jonctions, coupé à gauche, pied droit entier jusqu'au sol. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant, face large à gauche, côté étroit à droite, pied le plus proche à droite du centre. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` (décor D21, mêmes îlot, façades, crédence, étagère et suspensions qu'à l'image 1 ; vase à gauche, bougeoir à droite ; prise zoomée : deux trous ronds, broche de terre métallique en haut, française). Carte `_travail/carte_avis.py` posée sur les lattes de l'îlot (y = 545), au centre vide entre les deux tabourets. |

**Avis retenu (image 12) :** avis n° 4 de `refs/temu-603562541170348/avis.json`, coloris « Couleur » (le seul du modèle), 4 étoiles, 1 mars 2026. Texte complet : « jolis tabourets, conformes aux photos , simples à monter, qui semblent solides et bien ajustés (pas de "branlement" ou de grincements). Malheureusement une des assises était abîmée.. pas de chance certainement, mais je recommande ce produit très correct pour le prix ! ». Gardé : le début, mots inchangés, jusqu'à « bien ajustés » (seule l'espace avant la virgule après « photos » est retirée) : « jolis tabourets, conformes aux photos, simples à monter, qui semblent solides et bien ajustés ». Coupé : l'assise arrivée abîmée (l'envoi) et le prix. La carte porte 4 étoiles pleines et une grisée, la citation sur cinq lignes, rien d'autre (ni nom, ni date, ni modèle). Écartés : n° 1 « génial très bonne qualité 👍 » (court, émoji), n° 2 (retard de livraison, Temu), n° 3 « des tabourets bien costaud » (ne dit que la solidité). L'avis n° 5 du relevé complet (« facile et rapide a monter ») n'est plus dans `avis.json` : pas pris pour la carte.

## En ligne sur Shopify (2026-11-18)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-industriel-carre-sans-dossier-lot-de-4` (`gid://shopify/Product/16369324032325`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Sauvegarde des 9 médias du v1 (identifiants, textes alternatifs, URL) avant l'envoi : `sauvegarde-produit/tabouret-industriel-carre-sans-dossier-lot-4-v1-medias.json`, dans le dossier temporaire de la session du lot.
- Envoi en JPEG qualité 86, nommés `tabouret-de-bar-industriel-carre-sans-dossier-lot-de-4-<NN-nom>.jpg`.
- Ordre de l'opération : nouvelles images ajoutées, attente qu'elles soient prêtes (12 READY), puis retrait des 9 anciennes (aucune erreur).
- Vérifié sur la boutique (`/products/tabouret-de-bar-industriel-carre-sans-dossier-lot-de-4.json`) : 12 images, première image avec le texte alternatif « Deux tabourets de bar industriels bois rustique et métal noir devant un îlot en lattes de chêne, cuisine vert forêt ».
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-industriel-carre-sans-dossier-lot-4.json`, qui pointe désormais vers ce dossier (`carrousel`).

Les 2 copies de ce produit (`tabouret-industriel-carre-sans-dossier-lot-4--metal` et `--noir-et-bois`, registre `fiches-produits/_copies.md`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
