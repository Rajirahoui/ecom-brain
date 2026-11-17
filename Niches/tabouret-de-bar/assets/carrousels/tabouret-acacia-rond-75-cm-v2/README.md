---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar rond en bois d'acacia, sans dossier, assise fixe à 75 cm — lot de 2"
fournisseur: "Temu 604085990334732"
created: 2026-11-17
statut: préparé, images pas encore générées (quota Codex et ChatGPT web épuisés jusque vers 22 h 26 le 17-11) ; rien de changé sur Shopify
---

# Carrousel v2 — Tabouret de bar rond en bois d'acacia 75 cm

Génération automatique lancée par Raji le 17-11, sur le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`) et le script Codex du rouge (`../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh`). Ce qui change : le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'avis, plus les cadrages d'un tabouret sans dossier à piètement carré. Ces cadrages sont repris des deux autres tabourets de ce type du lot : l'industriel noir et bois (`../tabouret-industriel-noir-bois-sans-dossier-v2/`) et le métal noir (`../tabouret-metal-noir-empilable-76-cm-lot-4-v2/`).

**État au 17-11, 13 h :** préparation faite en mode « sans moteur ». Les deux moteurs d'images sont à court de quota jusque vers 22 h 26 : aucun essai de génération n'a été lancé, Shopify n'a pas été touché. La fiche garde son carrousel v1. Sont prêts :
- les références ;
- les 11 prompts ;
- `generer_codex.sh` et `generer_web.sh` ;
- les valeurs des cotes et du guide ;
- la carte d'avis ;
- les 12 textes alternatifs (`alts.json` du dossier de travail du lot).

**Décor :** D23 « Poutres et blanc chaulé », pour les images 1 et 12. Le texte anglais de la bibliothèque est repris mot pour mot en tête du bloc DECOR. D23 a un îlot (« a wooden island ») : la composition du gabarit ne change pas.
- **Îlot :** façade en planches de chêne teinté foncé, du brun des poutres, plan en chêne foncé épais, à 104 cm (assise à 75 cm, donc 29 cm d'écart). L'îlot est foncé pour que l'acacia miel ressorte devant lui.
- **Derrière :** meubles blancs à portes planes, plan arrière en pierre calcaire claire, mur à la chaux, plafond bas à poutres sombres, deux suspensions en fibre tressée, sol en tomettes carrées de terre cuite.
- **Ajouts du brief :** prise murale française (décrite en détail comme pour le métal noir : deux trous ronds, une broche de terre en haut, ni griffes ni broche en bas), deux objets sur l'îlot (une cruche blanche avec des branches d'olivier, une petite carafe d'eau), aucune nourriture.
- **Habillage du plan arrière :** une planche à découper et une pile de bols crème.

**Coloris :** un seul, l'acacia (`#a8692f` dans la fiche). Le prompt prend la couleur de la galerie du fournisseur : miel à brun moyen, veines plus sombres, finition huilée satinée.

**Références jointes au moteur** (toutes viennent de `refs/temu-604085990334732/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/01.jpg`, tabouret de gauche recadré seul (celui de droite porte l'étiquette de la marque) | forme : vue nette presque de face, sans texte ; assise ronde, ceinture, pieds carrés évasés, traverses décalées sur deux niveaux |
| `refs/2-fournisseur-assise.jpg` | `galerie/04.jpg` | vraie couleur de l'acacia, lames collées, veinage, bord arrondi |
| `refs/3-fournisseur-traverses.jpg` | `galerie/06.jpg` | pieds carrés, traverses décalées, têtes de boulons |
| `refs/6-fournisseur-matiere.jpg` | `galerie/04.jpg`, recadrée sur le grain, un aboutage et le bord | matière, pour l'image 4 (avec la 2) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/07.jpg`). Le dossier `detail/` est une copie exacte de `galerie/` (mêmes fichiers, md5 identiques).

**Cas particuliers du brief (§ 3) :**
- **Pas de photo client utilisable** : les 5 photos d'avis (`avis-photos/006-1`, `012-1` à `012-4`) montrent une assise fendue et un pied fissuré. Elles sont rattachées à d'autres fiches (`goodsId` 603590190021901). Les trois références sont donc des photos du fournisseur, comme le prévoit le brief.
- **Sans dossier** : l'image 7 est un gros plan de l'assise (`07-gros-plan-assise`).
- **Pas de vue de dos réelle** : ni le fournisseur ni un client n'ont de photo de l'arrière, et ce piètement carré est le même sur ses quatre faces. Pas de dos inventé. Les images 9 et 10 deviennent deux autres positions, prises parmi les angles des photos réelles :
  - 9 : vue de face légèrement plongeante sur le dessus de l'assise (`09-vue-plongeante`, angle de `galerie/04` et `05`) ;
  - 10 : gros plan des pieds et des deux niveaux de traverses, de trois-quarts, coupé à gauche (`10-gros-plan-repose-pieds`, angle de `galerie/06`).
- **Face (image 8)** : de face strict, ce piètement serait presque identique au profil de l'image 6. L'image 8 le montre donc de face « par un pied » (tourné de 45°, symétrique), comme les deux autres modèles sans dossier.
- **Image 11** : trois-quarts avant, miroir de la photo 1 (côté étroit à droite), pour ne pas répéter la 9 ni la photo 1.
- **Hauteur fixe** : le guide (image 5) n'a qu'un panneau, recentré. 75 cm + 25 à 30 cm donnent un plan de 100 à 105 cm. C'est la règle du brief (assise vers 75-80 cm, table haute de 105 cm) et le plan conseillé de la fiche. Panneau « Table haute, plan de 100 à 105 cm » ; phrase du bas : « Assise fixe à 75 cm : pour un plan de 100 à 105 cm. »
- **Lot de 2** : rien à adapter.

**Produit (bloc PRODUIT des prompts) :**
- Tout en acacia massif.
- Assise ronde de 30 cm en lames collées, bord arrondi.
- Petite ceinture carrée sous l'assise, en retrait du bord.
- Quatre pieds carrés évasés (34 × 34 cm au sol), fixés à l'extérieur des angles de la ceinture.
- Traverses carrées sur deux niveaux, servant de repose-pieds. À chaque niveau, les traverses avant et arrière sont un peu plus basses que les traverses latérales (décalées, comme sur `galerie/01` et `06`).
- Petites têtes de boulons argentées sur les faces extérieures des pieds.
- Ni métal (hors boulons), ni étiquette, ni patins.

**Cotes (image 3, `_travail/cotes.py`) :** valeurs du fournisseur seulement.
- 30 cm : assise. La planche du fournisseur écrit « Ø 30cm », notre image n'a jamais de « Ø ».
- 75 cm : hauteur d'assise, qui est aussi la hauteur totale. La planche `galerie/07` dit 75,5 cm, le texte du fournisseur et la fiche disent 75 cm : on garde 75 cm, la valeur du titre.
- 18 cm et 24 cm : traverses avant, haute et basse, tracées d'un pied à l'autre comme sur la planche du fournisseur.
- 34 cm : encombrement au sol entre les pieds avant (planche et fiche ; le texte du fournisseur dit 35 × 35 cm hors tout).
- Pas de profondeur : elle ne se lit pas de face.
- Les coordonnées sont à mesurer sur la base générée. Le script refuse de tourner tant qu'elles ne sont pas remplies.

**Moteur prévu :** Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` :
- garde-temps de 7 min, une relance ;
- code 3 = quota ; le script cherche aussi `usage_limit` dans la sortie ;
- deux files en parallèle au plus.

Secours, seulement si Codex répond « usage limit » : `_travail/generer_web.sh` avec `_travail/gpt_image_web.mjs` (version corrigée du rouge, qui referme son onglet).

Les prompts sont écrits par `_travail/ecrire_prompts.py`, sur la structure exacte du gris. Les cadrages des images 6 à 11 sont repris de l'industriel noir et bois et du métal noir.

**Avis retenu (image 12) :** avis n° 5 de `refs/temu-604085990334732/avis.json`, 4 étoiles, 25 août 2026, variante « 2 pcs. Tabourets de bar en bois d'acacia » (le lot de 2 de la fiche, seul coloris).
- **Texte complet :** « Ça rend super bien mais les vis ont donné du fil à retordre ».
- **Carte :** coupée avec […], mots inchangés : « Ça rend super bien […] ». Quatre étoiles pleines et une grisée, la citation, rien d'autre (`_travail/carte_avis.py`, rendu vérifié sur un fond provisoire : carte de 436 × 182 px).
- **Pourquoi lui :** seuls les avis n° 1, 2 et 5 sont rattachés à cette fiche (`goodsId` 604085990334732). Le n° 1 est le même texte, du même client, sur la variante « 4 pcs ». Le n° 2 (« fait le job ») ne dit rien du produit. Le n° 5 dit qu'il est beau, ce que demande le brief. La partie coupée parle des vis du montage.
- **Les autres avis** (n° 3, 4, 6 à 17) viennent de fiches voisines et sont en italien, espagnol ou allemand : écartés.
- **Si la coupe était refusée :** passer à l'image 12 de secours du brief (« situation », sans carte). `python3 _travail/ecrire_prompts.py --situation` écrit aussi `prompts/12-situation.txt` ; la générer à la place de `12-fond-avis`, la nommer `12-situation.png` et mettre le 12e texte alternatif à « Tabouret de bar rond en bois d'acacia près d'un îlot en bois foncé, cuisine aux poutres apparentes ».

**Textes alternatifs :** les 12 sont prêts dans `alts.json`, dans le dossier de travail du lot (hors vault : `scratchpad/lot/18-tabouret-acacia-rond-75-cm/`). Le premier décrit l'îlot en bois foncé et les poutres : à ajuster si l'image 1 sort autrement.

## Reprise (après 22 h 26)

```bash
cd "/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-acacia-rond-75-cm-v2"
./_travail/generer_codex.sh 01-ilot-deux-tabourets 02-fond-blanc-deux-angles 03-cotes-base 04-macro-bois 06-profil > _travail/fileA.log 2>&1 &
./_travail/generer_codex.sh 07-gros-plan-assise 08-face 09-vue-plongeante 10-gros-plan-repose-pieds 11-trois-quarts-avant 12-fond-avis > _travail/fileB.log 2>&1 &
```

Puis, après contrôle de chaque image (§ 5 du brief), avec `F=/private/tmp/claude-501/-Users-redle-Desktop-Ecom-Brain/d6f86e86-f8d4-4578-bb6c-e27e1ccaca76/scratchpad/fonts` :
1. `_travail/cotes.py` : remplir les coordonnées listées en tête du script, en les mesurant sur `_travail/03-cotes-base.png` (balayage des lignes et colonnes non blanches, seuil 200). Puis `python3 _travail/cotes.py _travail/03-cotes-base.png 03-cotes.png`. Une traverse qui ne se lit pas : ne pas la tracer.
2. `python3 _travail/guide_hauteurs.py "$F" 06-profil.png 05-guide-hauteurs.png`. Rien à mesurer : la silhouette est le masque entier du profil. Vérifier qu'aucune ombre portée ne s'y ajoute sous les pieds. Testé sur la photo du fournisseur : le panneau sort bien.
3. `python3 _travail/carte_avis.py "$F" _travail/12-fond-avis.png 12-avis-client.png [haut de la carte]` : poser la carte sur la façade de l'îlot, au centre vide entre les deux tabourets.
4. Mise en ligne (§ 6 du brief) :
   - sauvegarde des médias v1 ;
   - 12 JPEG qualité 86, nommés `tabouret-de-bar-acacia-rond-75-cm-lot-de-2-<NN-nom>.jpg`, dans `jpg/` du dossier de travail ;
   - `carrousel_un.py gid://shopify/Product/16370109055301 <dossier>/jpg <dossier>/alts.json` ;
   - vérification `/products/tabouret-de-bar-acacia-rond-75-cm-lot-de-2.json` ;
   - fiche `.json` ;
   - planche contact.

Les 12 images attendues, dans l'ordre :

| # | Fichier | Contrôle propre à ce modèle |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | deux tabourets entiers, environ 60 % de la largeur ; plan nettement plus haut que les assises ; prise française ; pas de 3e traverse ni de dossier |
| 2 | `02-fond-blanc-deux-angles.png` | à gauche par l'angle, à droite presque de face |
| 3 | `03-cotes.png` | base `_travail/03-cotes-base.png` + `cotes.py` |
| 4 | `04-macro-bois.png` | acacia huilé miel et brun, lames collées, bord arrondi ; ni vernis brillant, ni pin clair |
| 5 | `05-guide-hauteurs.png` | `guide_hauteurs.py`, un panneau |
| 6 | `06-profil.png` | élévation stricte, assise vue par la tranche, rien qui dépasse des pieds |
| 7 | `07-gros-plan-assise.png` | coupé à droite |
| 8 | `08-face.png` | par un pied, symétrique |
| 9 | `09-vue-plongeante.png` | dessus de l'assise visible, deux traverses par face, pas plus |
| 10 | `10-gros-plan-repose-pieds.png` | coupé à gauche, deux niveaux de traverses, boulons |
| 11 | `11-trois-quarts-avant.png` | côté étroit à droite (miroir de la photo 1) |
| 12 | `12-avis-client.png` | fond `_travail/12-fond-avis.png`, centre vide, mêmes îlot et objets qu'à l'image 1 |

L'attribution de D23 dans la table des décors est laissée à l'agent principal (fichier partagé).
