---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar rond en bois d'acacia, sans dossier, assise fixe à 75 cm — lot de 2"
fournisseur: "Temu 604085990334732"
created: 2026-11-17
statut: en ligne (2026-11-18), génération automatique du lot
---

# Carrousel v2 — Tabouret de bar rond en bois d'acacia 75 cm

Fait par la génération automatique lancée par Raji le 17-11. Le kit vient du gris (`../tabouret-tissu-lin-gris-clair-v2/`), le moteur Codex du rouge (`../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh`). Ce qui change : le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'image 12, plus les cadrages d'un tabouret sans dossier à piètement carré. Ces cadrages sont repris des deux autres tabourets de ce type du lot : l'industriel noir et bois (`../tabouret-industriel-noir-bois-sans-dossier-v2/`) et le métal noir (`../tabouret-metal-noir-empilable-76-cm-lot-4-v2/`).

Préparé le 17-11 (quota Codex et ChatGPT web épuisés jusqu'au soir), généré et mis en ligne le 18-11 dans la nuit, après le retour du quota Codex.

**Décor :** D23 « Poutres et blanc chaulé », pour les images 1 et 12. Le texte anglais de la bibliothèque est repris mot pour mot en tête du bloc DECOR. D23 a un îlot (« a wooden island ») : composition du gabarit.
- **Îlot :** façade en planches de chêne teinté foncé, du brun des poutres, plan en chêne foncé épais, à 104 cm (assise à 75 cm, donc 29 cm d'écart). L'îlot est foncé pour que l'acacia miel ressorte devant lui.
- **Derrière :** meubles blancs, plan arrière en pierre claire, mur à la chaux, plafond à poutres sombres, deux suspensions en fibre tressée, sol en tomettes de terre cuite.
- **Ajouts du brief :** prise murale française, deux objets sur l'îlot (une cruche blanche avec des branches d'olivier, une carafe d'eau), aucune nourriture.
- **Plan arrière :** une planche à découper et une pile de bols crème.

**Coloris :** un seul, l'acacia (`#a8692f` dans la fiche). Couleur prise sur la galerie du fournisseur : miel à brun moyen, veines plus sombres, finition huilée satinée.

**Références jointes au moteur** (toutes viennent de `refs/temu-604085990334732/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/01.jpg`, tabouret de gauche recadré seul (celui de droite porte l'étiquette de la marque) | forme : vue nette presque de face, sans texte ; assise ronde, ceinture, pieds carrés évasés, traverses décalées sur deux niveaux |
| `refs/2-fournisseur-assise.jpg` | `galerie/04.jpg` | vraie couleur de l'acacia, lames collées, veinage, bord arrondi |
| `refs/3-fournisseur-traverses.jpg` | `galerie/06.jpg` | pieds carrés, traverses décalées, têtes de boulons |
| `refs/6-fournisseur-matiere.jpg` | `galerie/04.jpg`, recadrée sur le grain, un aboutage et le bord | matière, pour l'image 4 (avec la 2) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/07.jpg`). Le dossier `detail/` est une copie exacte de `galerie/` (md5 identiques).

**Cas particuliers du brief (§ 3) :**
- **Pas de photo client utilisable** : les 5 photos d'avis (`avis-photos/006-1`, `012-1` à `012-4`) montrent une assise fendue et un pied fissuré, et sont rattachées à une autre fiche (`goodsId` 603590190021901). Les trois références sont des photos du fournisseur.
- **Sans dossier** : l'image 7 est un gros plan de l'assise.
- **Pas de vue de dos réelle** : ni le fournisseur ni un client n'ont de photo de l'arrière, et ce piètement carré est le même sur ses quatre faces. Pas de dos inventé. Les images 9 et 10 deviennent deux autres positions, prises parmi les angles des photos réelles :
  - 9 : vue de face légèrement plongeante sur le dessus de l'assise (angle de `galerie/04` et `05`) ;
  - 10 : gros plan des pieds et des traverses, de trois-quarts, coupé à gauche (angle de `galerie/06`).
- **Face (image 8)** : de face strict, ce piètement serait presque identique au profil. L'image 8 le montre donc de face « par un pied » (tourné de 45°, symétrique), comme les deux autres modèles sans dossier.
- **Hauteur fixe** : le guide (image 5) n'a qu'un panneau, recentré. 75 cm + 25 à 30 cm donnent un plan de 100 à 105 cm, la règle du brief (assise vers 75-80 cm, table haute de 105 cm) et le plan conseillé de la fiche. Panneau « Table haute, plan de 100 à 105 cm » ; phrase du bas : « Assise fixe à 75 cm : pour un plan de 100 à 105 cm. »
- **Image 12 : photo en situation, sans carte.** Voir « Avis » plus bas.

**Moteur :** Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh`, avec un garde-temps de 7 min et une relance. Deux files en parallèle au plus : `fileA` et `fileB`, puis `fileC`, `fileD` et `fileE` pour les reprises.
- 11 images au premier essai, de 65 s à 2 min 30 chacune.
- Trois refaites une fois (2e essai, 95 à 140 s), voir le tableau.
- Aucun quota touché. ChatGPT web (`generer_web.sh`) pas utilisé.

Les prompts sont écrits par `_travail/ecrire_prompts.py --situation`. Le prompt `12-fond-avis.txt` est aussi écrit, mais il ne sert pas.

| # | Fichier | Contrôle (18/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | Refaite une fois. Au 1er essai (`_travail/01-ilot-deux-tabourets-essai1-rejete.png`), la prise avait un point entre les trous et des marques en haut et en bas, de type allemand. 2e essai (ligne de composition sur la prise française) : prise française zoomée, deux trous ronds et broche de terre métallique en haut. Deux tabourets entiers devant l'îlot en planches de chêne foncé, plan épais nettement plus haut que les assises, poutres sombres, deux suspensions tressées, tomettes. Cruche d'olivier et carafe sur l'îlot ; planche et bols sur le plan arrière. Les deux tabourets prennent environ 58 % de la largeur. Produit fidèle : assise ronde en lames collées, ceinture, quatre pieds carrés évasés, traverses sur deux niveaux, boulons. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; deux tabourets de trois-quarts sous deux angles différents (celui de gauche plus tourné). |
| 3 | `03-cotes.png` | `_travail/cotes.py` sur `_travail/03-cotes-base.png`, coordonnées mesurées par balayage. Cotes tracées : assise de 30 cm, hauteur de 75 cm, traverses avant de 18 cm (haute) et 24 cm (basse), 34 cm au sol entre les pieds avant. Pas de « Ø », pas de profondeur (illisible de face). |
| 4 | `04-macro-bois.png` | Acacia huilé miel et brun, lames collées, un aboutage, bord arrondi en diagonale. Ni vernis brillant, ni pin clair. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Un seul panneau recentré : table haute, plan de 100 à 105 cm, assise 75 cm, 25 à 30 cm d'écart. Silhouette tirée de `06-profil.png` par seuil, propre, sans ombre sous les pieds. |
| 6 | `06-profil.png` | Élévation de côté stricte, assise vue par la tranche, ceinture, deux traverses ; rien ne dépasse des pieds. |
| 7 | `07-gros-plan-assise.png` | Gros plan de l'assise ronde, de la ceinture, du haut des pieds et d'un boulon, coupé à droite. |
| 8 | `08-face.png` | Face « par un pied », symétrique ; caméra un peu au-dessus de l'assise (gardé, comme les deux autres modèles sans dossier). |
| 9 | `09-vue-plongeante.png` | Face légèrement plongeante, dessus de l'assise visible, deux traverses par face, traverses latérales décalées. |
| 10 | `10-gros-plan-repose-pieds.png` | Refaite une fois. Au 1er essai (`_travail/10-gros-plan-repose-pieds-essai1-rejete.png`), le pied avant gauche restait entier, à 14 px du bord : pas de coupe à gauche. 2e essai (prompt : le bord gauche coupe ce pied) : pied gauche coupé par le bord, traverses basses sur les quatre faces, boulon, pieds carrés au sol. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant, miroir de la photo 1 (côté étroit à droite). |
| 12 | `12-situation.png` | Refaite une fois. Au 1er essai (`_travail/12-situation-essai1-rejete.png`), la prise floue montrait trois points alignés, pas lisible comme française, et le 2e tabouret était sorti dans la pièce. 2e essai : prise française nette (zoomée : deux trous, broche en haut), un tabouret de trois-quarts contre l'îlot et le second plus loin le long du même îlot. Même décor et mêmes objets qu'à l'image 1, autre cadrage, aucun texte. |

**Avis (image 12) : pas de carte.** Seuls les avis n° 1, 2 et 5 sont rattachés à cette fiche (`goodsId` 604085990334732) ; les autres viennent de fiches voisines et ne sont pas en français.
- n° 2 (« fait le job ») ne parle pas du produit.
- n° 1 et 5 : même texte du même client, 4 étoiles, variantes 4 pcs et 2 pcs : « Ça rend super bien mais les vis ont donné du fil à retordre ».
- Le 17-11, j'avais préparé une carte avec « Ça rend super bien […] ». Le coordinateur l'a refusée le 18-11 : cette coupe retire la réserve sur les vis, ce qui change le sens de l'avis.
- Il n'existe donc aucun avis qui convient. L'image 12 devient une 2e photo en situation, sans aucun texte (brief § 3, consigne de Raji du 17-11). `_travail/carte_avis.py` est gardé pour mémoire, non utilisé.

## En ligne sur Shopify (2026-11-18)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-acacia-rond-75-cm-lot-de-2` (`gid://shopify/Product/16370109055301`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Sauvegarde des 9 médias du v1 (identifiants, textes alternatifs, URL) avant l'envoi : `sauvegarde-produit/tabouret-acacia-rond-75-cm-v1-medias.json`, dans le dossier temporaire de la session du lot.
- Envoi en JPEG qualité 86, nommés `tabouret-de-bar-acacia-rond-75-cm-lot-de-2-<NN-nom>.jpg`, par `carrousel_un.py`.
- Ordre de l'opération : nouvelles images ajoutées, attente qu'elles soient prêtes (12 READY), puis retrait des 9 anciennes (aucune erreur).
- Vérifié sur la boutique (`/products/tabouret-de-bar-acacia-rond-75-cm-lot-de-2.json`) : 12 images. Premier texte alternatif : « Deux tabourets de bar ronds en bois d'acacia devant un îlot en bois foncé, cuisine blanchie à la chaux sous poutres apparentes ».
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-acacia-rond-75-cm.json`, qui pointe désormais vers ce dossier (`carrousel`).

Les 3 copies de ce produit (`tabouret-acacia-rond-75-cm--cuisine`, `--exterieur` et `--sans-dossier`, registre `fiches-produits/_copies.md`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
