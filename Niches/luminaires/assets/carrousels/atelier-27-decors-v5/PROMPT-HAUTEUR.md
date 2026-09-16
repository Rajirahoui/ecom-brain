# Brief Codex — Atelier 27 : image « hauteur réglable »

> Fiche Estrora : « Atelier 27 — Abat-jour en métal », handle `atelier-27-abat-jour-metal`, **ACTIVE**, 11 visuels.
> Fournisseur réel : AliExpress `1005005467227694`, aspiré dans `Niches/luminaires/refs/ae-1005005467227694/`.

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain`.

## OBJECTIF

Produire **une image carrée 1254 × 1254 px** dans `Niches/luminaires/assets/carrousels/atelier-27-decors-v5/`, nommée `08-hauteur-reglable.png`. Elle porte **toutes les cotes du produit en une seule planche** : la hauteur de fil réglable **et** les dimensions de l'abat-jour.

Demande de Raji du 2026-09-15.

## CE QUI EST VRAI, ET RIEN D'AUTRE

Le fournisseur écrit, sur `galerie/04` : *« wire 100cm ajustable »*, et sur `description/08` : *« Firmly suspended wire, with a length of 1M and adjustable length »*.

Donc **100 cm est un maximum, pas une valeur fixe** : le fil se raccourcit à la pose. C'est exactement ce que l'image doit dire.

Les trois seules valeurs autorisées sur l'image :

| Cote | Valeur | Source |
|---|---|---|
| Fil | `100 cm` maximum, réglable | `galerie/04`, `description/08` |
| Diamètre de l'abat-jour | `Ø 26 cm` | `variantes/02` à `08` |
| Hauteur de l'abat-jour | `20 cm` | mêmes planches |

**Interdit** : toute autre valeur, toute plage inventée (« de 30 à 100 cm » n'est pas sourcé), toute cote de rosace, tout claim commercial.

## L'IMAGE

- **fond blanc pur**, lumière studio neutre, aucune pièce, aucun meuble, **aucun extérieur** (§ 13 de la recette) ;
- **le même produit répété trois fois côte à côte**, suspendu à trois hauteurs différentes : fil long à gauche, moyen au centre, court à droite ;
- les trois exemplaires sont **identiques** — même abat-jour coloris `Noir intégral`, même fil textile tressé brun, même douille laiton à bouton rotatif, même rosace noire ;
- les trois rosaces sont **alignées en haut**, sur une même ligne de plafond implicite ; seule la longueur de fil change ;
- **flèche verticale à double pointe** à gauche, de la ligne des rosaces au haut de l'abat-jour le plus bas, cotée `100 cm` ;
- **flèche horizontale à double pointe** sous l'exemplaire de droite, d'un bord à l'autre de l'abat-jour, cotée `Ø 26 cm` ;
- **flèche verticale courte** sur le côté droit de ce même exemplaire, cotée `20 cm` ;
- lignes de cote **fines, grises, continues**, pointes nettes ; chiffres en serif brun d'encre, lisibles en vignette mobile ;
- **un libellé sous la composition**, serif à empattements francs, brun d'encre, ligne à environ 8 % de la hauteur de l'image : `Hauteur réglable jusqu'à 100 cm` ;
- rien d'autre : aucun logo, aucune marque, aucun prix, aucune autre cote, aucune icône.

Les cotes de l'abat-jour se lisent sur **un seul** des trois exemplaires, pas sur les trois : sinon la planche devient illisible.

## VERROUS PRODUIT

- Abat-jour : coupole évasée, bord relevé, intérieur clair, **Ø 26 cm × 20 cm**. Références : `refs/ae-1005005467227694/variantes/02` à `08`.
- Fil : cordon textile **tressé brun torsadé**, jamais un câble plastique lisse — `description/08`, `description/11`.
- Douille : **laiton brossé**, bouton rotatif latéral — `description/09`, `10`, `11`.
- Rosace : disque de fer **noir** — `description/07`.
- Aucune personne, aucune main, aucun visage.

## QC

```
sips -g pixelWidth -g pixelHeight Niches/luminaires/assets/carrousels/atelier-27-decors-v5/08-hauteur-reglable.png
```

- [ ] PNG carré 1254 × 1254
- [ ] trois exemplaires strictement identiques, seules les longueurs de fil diffèrent
- [ ] rosaces alignées sur une même ligne haute
- [ ] exactement trois cotes : `100 cm`, `Ø 26 cm`, `20 cm`
- [ ] les cotes d'abat-jour portent sur un seul exemplaire
- [ ] libellé exact : `Hauteur réglable jusqu'à 100 cm`
- [ ] fil tressé et non lisse, douille laiton à bouton, rosace noire
- [ ] fond blanc pur, aucun décor, aucun extérieur
- [ ] aucune autre valeur affichée

Mets à jour `README.md` et `PROMPTS.md` du dossier. **Ne touche pas à Shopify.**


## APRÈS

Cette planche remplace `07-cotes-fil-et-abat-jour.png`, qui portait les mêmes cotes sans dire que le fil est réglable. Signale-le dans le `README.md` ; le retrait de l'ancienne de la fiche Shopify est fait ailleurs.
