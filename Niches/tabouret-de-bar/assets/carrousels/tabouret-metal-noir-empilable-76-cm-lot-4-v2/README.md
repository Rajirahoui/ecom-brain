---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar industriel empilable en métal noir, sans dossier, assise fixe à 76 cm — lot de 4"
fournisseur: "Temu 603976200220155"
created: 2026-11-17
statut: en ligne (2026-11-17), génération automatique du lot
---

# Carrousel v2 — Tabouret de bar industriel empilable en métal noir 76 cm

Fait par la génération automatique lancée par Raji le 17-11, sur le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`) et le moteur Codex du rouge (`../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh`). Seuls le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'avis changent, plus les cadrages imposés par un tabouret sans dossier à piètement carré (voir « Cas particuliers »), repris de l'industriel noir et bois (`../tabouret-industriel-noir-bois-sans-dossier-v2/`).

**Décor :** D16 « Îlot bleu ciel cannelé et marbre », pour les images 1 et 12. D16 a un îlot : composition du gabarit. Îlot à façade cannelée bleu ciel, plan en marbre blanc veiné, rehaussé à 104 cm (assise à 76 cm, donc 28 cm d'écart), façades shaker crème à boutons laiton, crédence en marbre, parquet chêne miel. Le bol de pommes rouges de la bibliothèque est retiré (aucune nourriture) : deux objets sur l'îlot, une cruche blanche avec des branches d'eucalyptus et une carafe d'eau. Habillage ajouté : planche à découper en bois contre la crédence, applique en laiton, deux suspensions dôme crème. Prise murale française (ronde, deux trous, broche de terre en haut).

**Coloris :** noir, le seul du modèle. Noir brillant, comme la galerie du fournisseur et la photo du client (avis n° 5).

**Références jointes au moteur** (toutes viennent de `refs/temu-603976200220155/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/01.jpg`, tabouret du milieu au premier plan, isolé (les pieds des trois autres tabourets effacés en blanc) | forme : vue nette de trois-quarts plongeante, sans texte |
| `refs/2-client-couleur.jpeg` | avis n° 5, coloris Noir (`avis-photos/005-1.jpeg`, recadrée sur deux tabourets) | vrai noir brillant, assise carrée et poignée, pieds évasés, barreaux |
| `refs/3-client-assise.jpeg` | avis n° 11, coloris Noir (`avis-photos/011-3.jpeg`, recadrée sur le haut) | coin de l'assise de près : rebord roulé, jupe, pied plié fixé à l'extérieur, brillant de la peinture. Recadrée au-dessus de la bosse du pied dont parle cet avis (3 étoiles) : aucune bosse n'entre dans le moteur |
| `refs/6-client-matiere.jpeg` | avis n° 11 (`avis-photos/011-3.jpeg`, recadrée sur le rebord) | matière, pour l'image 4 (avec la 2) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/05.jpg`). Pas de `refs/4-client-dos` : voir ci-dessous. Les photos `avis-photos/016-*`, `017-1` et `021-*` ne sont rattachées à aucun avis de `avis.json` (et `016-*` montre des rayures) : pas utilisées. `006-1` non plus : chaussettes blanches d'emballage sur les pieds.

**Cas particuliers du brief appliqués (17-11) :**
- **Lot de 4** : l'image 1 montre deux tabourets (gabarit), posés au sol, pas empilés.
- **Sans dossier** : l'image 7 est un gros plan de l'assise (`07-gros-plan-assise.png`).
- **Pas de vue de dos réelle** : aucune photo de client ou du fournisseur n'est prise de l'arrière, et ce piètement carré est le même sur ses quatre faces. Pas de dos inventé : les images 9 et 10 deviennent deux autres positions, prises parmi les angles des photos réelles. 9 : trois-quarts plongeant, côté étroit à gauche (`09-vue-plongeante.png`, angle de `galerie/01.jpg` et de l'avis n° 5) ; l'image 11 est son miroir, côté étroit à droite. 10 : gros plan des pieds, des barreaux et des patins, de trois-quarts, coupé à gauche (`10-gros-plan-pieds.png`, angle de `galerie/03.jpg` et `detail/03.jpg`).
- **Face (image 8)** : de face strict, ce piètement serait identique au profil de l'image 6. L'image 8 montre donc le tabouret de face « par un pied » (tourné de 45°, symétrique), comme l'industriel noir et bois.
- **Hauteur fixe** : le guide (image 5) n'a qu'un panneau, recentré. 76 cm + 25 à 30 cm donnent un plan de 101 à 106 cm : règle du brief (assise vers 75-80 cm, table haute de 105 cm) et plan conseillé de la fiche (100 à 105 cm). Panneau « Table haute, plan de 100 à 105 cm » ; phrase du bas : « Assise fixe à 76 cm : pour un plan de 100 à 105 cm. »
- **Avis** : un vrai avis en français qui convient existe (n° 3) : l'image 12 garde la carte.

**Moteur :** Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (garde-temps de 7 min, une relance), deux files en parallèle au plus (`fileA`, `fileB`, puis `fileC` et `fileD` pour les reprises). 11 images au premier essai, de 55 s à 1 min 45 chacune ; trois refaites une fois (2e essai, 60 à 75 s). Aucun quota touché, ChatGPT web (`generer_web.sh`, `gpt_image_web.mjs` du rouge) pas utilisé.

Les prompts sont écrits par `_travail/ecrire_prompts.py`.

| # | Fichier | Contrôle (17/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | 2 tabourets entiers devant l'îlot cannelé bleu ciel, plan marbre, façades shaker crème, crédence marbre avec planche en bois, applique et deux suspensions dôme, cruche d'eucalyptus et carafe sur l'îlot, prise française (zoomée : deux trous ronds, broche de terre en haut). Plan nettement plus haut que les assises. Produit fidèle : assise carrée à poignée, rebord roulé, quatre pieds pliés évasés, un barreau par face, trous près du bas des pieds, patins. Les deux tabourets prennent environ 70 % de la largeur (un peu plus que les 60 % visés, comme le rouge ; gardé, le produit n'en est que plus lisible). |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts par l'angle, à droite presque de face. |
| 3 | `03-cotes.png` | `_travail/cotes.py` : assise de 31 cm, hauteur de 76 cm, barreau repose-pieds avant à 31 cm du sol, encombrement au sol de 43 cm entre les pieds avant. Pas de « Ø ». Pas tracée : la cote « 72,5 cm » de la planche du fournisseur, dont on ne voit pas d'où elle part. La profondeur (31 et 43 cm) ne se lit pas de face. |
| 4 | `04-macro-metal.png` | Métal noir brillant, peau d'orange fine de la peinture ; le rebord roulé et la ligne en creux de l'assise traversent l'image, la jupe part dans l'ombre. Ni mat, ni chromé, ni rayure. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Un seul panneau recentré : table haute, plan de 100 à 105 cm, assise 76 cm, 25 à 30 cm d'écart. Silhouette tirée de `06-profil.png` par seuil ; les reflets clairs enfermés dans les pieds (moins de 3000 px) sont bouchés, les grands vides sous l'assise et entre les pieds restent ouverts. |
| 6 | `06-profil.png` | Refaite une fois. 1er essai (`_travail/06-profil-essai1-rejete.png`) : de petits bouts de barreaux dépassaient à l'extérieur des deux pieds. 2e essai (prompt : barreaux avant et arrière cachés derrière les pieds, bords extérieurs nets) : élévation de côté stricte, assise vue par la tranche, un seul barreau visible. |
| 7 | `07-gros-plan-assise.png` | Gros plan de l'assise, de la poignée découpée, du rebord roulé et du haut des pieds, coupé à droite. |
| 8 | `08-face.png` | Face « par un pied », symétrique ; caméra un peu au-dessus de l'assise (le prompt la voulait à hauteur d'assise ; gardé, le produit est fidèle et la poignée se voit). |
| 9 | `09-vue-plongeante.png` | Trois-quarts plongeant, côté étroit à gauche, dessus de l'assise et poignée visibles, un barreau par face. |
| 10 | `10-gros-plan-pieds.png` | Gros plan des pieds pliés, des barreaux décalés, des trous estampés et des patins, de trois-quarts, coupé à gauche. |
| 11 | `11-trois-quarts-avant.png` | Refaite une fois. 1er essai (`_travail/11-trois-quarts-avant-essai1-rejete.png`) : même sens que l'image 9 (côté étroit à gauche, comme la photo 1), donc deux fois la même vue. 2e essai (prompt « miroir de la photo 1 ») : trois-quarts avant, face large à gauche, côté étroit à droite. |
| 12 | `12-avis-client.png` | Refaite une fois. 1er fond (`_travail/12-fond-avis-essai1-rejete.png`) : prise avec une broche de terre en haut ET en bas et des griffes sur les côtés (allemande). 2e fond (`_travail/12-fond-avis.png`, ligne de composition sur la prise française) : prise française zoomée (deux trous ronds, broche en haut, plaque carrée), mêmes îlot, façades, crédence et objets qu'à l'image 1 ; cruche et carafe aux deux bouts de l'îlot. Carte `_travail/carte_avis.py` posée sur la façade cannelée de l'îlot (y = 600), au centre vide entre les deux tabourets. |

**Avis retenu (image 12) :** avis n° 3 de `refs/temu-603976200220155/avis.json`, coloris Noir (le seul du modèle), 5 étoiles, 23 juin 2025, avec une photo du client. Texte complet : « super tabouret de qualité ». Seuls les avis n° 1, 2 et 3 sont en français et rattachés à cette fiche (`goodsId` 603976200220155) : le n° 1 parle du prix (« 2x le prix ») et de la livraison, le n° 2 surtout de la livraison (« bien livré et rapidement ») ; le n° 3 ne parle que du produit. La carte le garde en entier, mots inchangés, sur deux lignes : « super tabouret / de qualité ». Cinq étoiles et la citation, rien d'autre (ni nom, ni date, ni modèle).

## En ligne sur Shopify (2026-11-17)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-metal-noir-empilable-76-cm-lot-de-4` (`gid://shopify/Product/16370142806341`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Sauvegarde des 9 médias du v1 (identifiants, textes alternatifs, URL) avant l'envoi : `sauvegarde-produit/tabouret-metal-noir-empilable-76-cm-lot-4-v1-medias.json`, dans le dossier temporaire de la session du lot.
- Envoi en JPEG qualité 86, nommés `tabouret-de-bar-metal-noir-empilable-76-cm-lot-de-4-<NN-nom>.jpg`.
- Ordre de l'opération : nouvelles images ajoutées, attente qu'elles soient prêtes (12 READY), puis retrait des 9 anciennes (aucune erreur).
- Vérifié sur la boutique (`/products/tabouret-de-bar-metal-noir-empilable-76-cm-lot-de-4.json`) : 12 images, première image avec le texte alternatif « Deux tabourets de bar industriels en métal noir brillant devant un îlot bleu ciel cannelé à plan en marbre blanc ».
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-metal-noir-empilable-76-cm-lot-4.json`, qui pointe désormais vers ce dossier (`carrousel`).

Les 2 copies de ce produit (`tabouret-metal-noir-empilable-76-cm-lot-4--noir` et `--professionnel`, registre `fiches-produits/_copies.md`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
