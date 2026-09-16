# Brief Codex — Nébuleuse 32 : planche de cotes, fil réglable + abat-jour

> Fiche Estrora : « Nébuleuse 32 — Abat-jour sculptural blanc 32 × 19,5 cm », handle `nebuleuse-32-abat-jour-sculptural-blanc`, **ACTIVE**, 16 visuels.
> Références produit : `Niches/luminaires/refs/temu-601105434989785/` (`galerie/01` à `08`).

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain`.

## OBJECTIF

Produire **une image carrée 1254 × 1254 px**, nommée `07-cotes-fil-et-abat-jour.png`, dans `Niches/luminaires/assets/carrousels/nebuleuse-32-decors-v2/`.

Elle porte **toutes les cotes en une seule planche** : la hauteur de fil réglable **et** les dimensions de l'abat-jour. Demande de Raji du 2026-09-15.

## LES TROIS SEULES VALEURS AUTORISÉES

| Cote | Valeur | Source |
|---|---|---|
| Fil | `100 cm` maximum, **réglable** | donnée par Raji le 2026-09-15, fournisseur actuel |
| Largeur de l'abat-jour | `32 cm` | planche cotée fournisseur `galerie/05` |
| Hauteur de l'abat-jour | `19,5 cm` | même planche |

**Interdit** : toute autre valeur, toute plage inventée (« de 30 à 100 cm » n'est sourcé nulle part), toute cote de rosace ou de douille, tout claim commercial.

## L'IMAGE

- **fond blanc pur**, lumière studio neutre, aucune pièce, aucun meuble, **aucun extérieur** (§ 13 de la recette) ;
- **le même produit répété trois fois côte à côte**, suspendu à trois hauteurs différentes : fil long à gauche, moyen au centre, court à droite ;
- les trois exemplaires sont **identiques** — même abat-jour blanc à lames, même câble blanc fin, même douille blanche, même rosace blanche ;
- les trois rosaces sont **alignées en haut**, sur une même ligne de plafond implicite ; seule la longueur de fil change ;
- **flèche verticale à double pointe** à gauche, de la ligne des rosaces au haut de l'abat-jour le plus bas, cotée `100 cm` ;
- **flèche horizontale à double pointe** sous l'exemplaire de droite, d'un bord à l'autre de l'abat-jour, cotée `32 cm` ;
- **flèche verticale courte** sur le côté droit de ce même exemplaire, cotée `19,5 cm` ;
- lignes de cote **fines, grises, continues**, pointes nettes ; chiffres en serif brun d'encre, lisibles en vignette mobile ;
- **un libellé sous la composition**, serif à empattements francs, brun d'encre, ligne à environ 8 % de la hauteur de l'image : `Hauteur réglable jusqu'à 100 cm` ;
- rien d'autre : aucun logo, aucune marque, aucun prix, aucune autre cote, aucune icône.

Les cotes de l'abat-jour se lisent sur **un seul** des trois exemplaires, pas sur les trois : sinon la planche devient illisible.

## VERROUS PRODUIT — § 11 de la recette

- **Silhouette** : lames blanches irrégulières qui se chevauchent en couches courbes. Référence frontale : `galerie/04` et `galerie/05`. Une silhouette devenue sphérique, florale ou plus volumineuse que la référence est rejetée.
- **Échelle** : 32 × 19,5 cm. C'est une petite suspension, le moteur la transforme volontiers en lustre.
- **Quincaillerie** : câble blanc fin, douille blanche, rosace blanche — jamais de laiton, jamais de cordon tressé brun. Ce produit n'est pas Atelier 27.
- Aucune personne, aucune main, aucun visage.

## QC

```
sips -g pixelWidth -g pixelHeight Niches/luminaires/assets/carrousels/nebuleuse-32-decors-v2/07-cotes-fil-et-abat-jour.png
```

- [ ] PNG carré 1254 × 1254
- [ ] trois exemplaires strictement identiques, seules les longueurs de fil diffèrent
- [ ] rosaces alignées sur une même ligne haute
- [ ] exactement trois cotes : `100 cm`, `32 cm`, `19,5 cm`
- [ ] les cotes d'abat-jour portent sur un seul exemplaire
- [ ] libellé exact : `Hauteur réglable jusqu'à 100 cm`
- [ ] quincaillerie entièrement blanche
- [ ] lames comptables, aucune boule blanche cramée
- [ ] fond blanc pur, aucun décor, aucun extérieur
- [ ] aucune autre valeur affichée

Mets à jour `README.md` et `PROMPTS.md` du dossier. **Ne touche pas à Shopify.**
