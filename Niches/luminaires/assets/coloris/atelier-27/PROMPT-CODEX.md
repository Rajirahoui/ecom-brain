# Brief Codex — Atelier 27 : les neuf coloris, un packshot chacun sur fond blanc

> Produit AliExpress `1005005467227694`, aspiré dans `Niches/luminaires/refs/ae-1005005467227694/`.
> Fiche Estrora : « Atelier 27 — Abat-jour en métal Ø 27 cm », handle `atelier-27-abat-jour-metal`.
> Série carrousel existante : `Niches/luminaires/assets/carrousels/atelier-27-decors-v5/` et `atelier-27-v3/`. **On n'y touche pas.** Ces images-ci viennent en plus, et ne rejoindront pas le carrousel.

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain` (niche luminaires, marque Estrora, marché France).

## CE QUI CHANGE, ET POURQUOI

La fiche a **neuf coloris**. Le sélecteur de la fiche affiche une pastille par coloris, et le panier reprend la même image. Aujourd'hui ces neuf pastilles sont des **découpes** d'une planche commune (`atelier-27-v1/11-neuf-coloris.png`) : chaque abat-jour y est posé sur des marches de pierre, fond beige. Ça se voit, et ce n'est pas un packshot.

Il faut **un vrai packshot par coloris, sur fond blanc pur**, dans la même facture que le cover du produit.

## OBJECTIF

Produire **neuf PNG carrés 1254 × 1254 px** dans `Niches/luminaires/assets/coloris/atelier-27/`, qui **remplacent** les fichiers du même nom :

| fichier | coloris |
|---|---|
| `01-coloris-jaune-moutarde.png` | jaune moutarde |
| `02-coloris-gris.png` | gris moyen neutre |
| `03-coloris-rose.png` | rose poudré |
| `04-coloris-kaki.png` | kaki, vert-beige olive |
| `05-coloris-noir-interieur-blanc.png` | noir mat dehors, **intérieur blanc** |
| `06-coloris-noir-integral.png` | noir mat dehors, **intérieur noir** |
| `07-coloris-blanc.png` | blanc mat légèrement chaud |
| `08-coloris-bleu-ciel.png` | bleu ciel doux |
| `09-coloris-vert-sauge.png` | vert sauge |

**Le vert sauge ne se génère pas.** Le cover du produit est déjà ce packshot, en vrai : copie `Niches/luminaires/assets/carrousels/atelier-27-v3/01-cover-fond-blanc.png` vers `09-coloris-vert-sauge.png`. Une vraie photo bat toujours un rendu.

## LA RÉFÉRENCE, ET C'EST LE VERROU

`Niches/luminaires/assets/carrousels/atelier-27-v3/01-cover-fond-blanc.png` — le cover validé, vert sauge, fond blanc. **Joins-le à chaque génération.** Les huit images ne changent qu'une chose par rapport à lui : la couleur de l'émail de l'abat-jour.

Tout le reste reste identique, au pixel près si possible :

- **même cadrage, même échelle, même angle de caméra, même hauteur d'œil** que le cover ;
- **douille en laiton** avec sa molette d'interrupteur sur le côté ;
- **câble textile noir torsadé**, rectiligne, montant jusqu'au bord haut du cadre ;
- **ampoule Edison à filament, allumée**, lumière chaude visible sous l'abat-jour ;
- **intérieur crème** de l'abat-jour visible sous le rebord — sauf pour les deux noirs, voir le tableau ;
- silhouette de l'abat-jour : cône évasé, rebord roulé en bas, **trois ouvertures rectangulaires** dans la partie haute conique, laissant voir l'ampoule ;
- finition **mate**, jamais brillante ;
- **fond blanc pur `#FFFFFF`**, lumière studio neutre, aucune ombre portée lourde, aucun sol, aucune pièce, aucun meuble, **aucun extérieur**.

Pour la cohérence de la série : si un rendu s'écarte du cadrage du cover, tu le refais. Les neuf images doivent pouvoir défiler l'une après l'autre sans qu'on voie autre chose changer que la couleur.

## CONTRAINTES NON NÉGOCIABLES

- Un seul luminaire par image, jamais deux.
- **Aucun texte**, aucun logo, aucune marque, aucun prix, aucune cote, aucune flèche, aucun filigrane.
- Aucune personne, aucune main, aucun visage.
- Les couleurs sont celles du catalogue fournisseur — regarde `atelier-27-v1/11-neuf-coloris.png` pour caler la teinte exacte de chaque coloris avant de générer. Ne pas inventer une couleur que le produit ne fait pas.
- `05` et `06` se distinguent **uniquement** par l'intérieur de l'abat-jour : blanc franc pour `05`, noir pour `06`. C'est leur seule raison d'exister côte à côte, elle doit se voir.
- Le `07` blanc doit rester lisible sur fond blanc : léger modelé sur les bords, pas de silhouette qui disparaît.

## QC

```
for f in Niches/luminaires/assets/coloris/atelier-27/0*.png; do sips -g pixelWidth -g pixelHeight "$f"; done
```

- [ ] neuf PNG carrés 1254 × 1254
- [ ] `09-coloris-vert-sauge.png` est bien la copie du cover, pas un rendu
- [ ] même cadrage, même échelle, même angle sur les neuf
- [ ] douille laiton, câble noir torsadé, ampoule allumée sur les neuf
- [ ] `05` intérieur blanc, `06` intérieur noir, la différence se voit
- [ ] fond blanc pur, aucun décor, aucun extérieur, aucun texte, aucune main
- [ ] teintes calées sur `atelier-27-v1/11-neuf-coloris.png`

Écris `PROMPTS.md` et `README.md` dans le même dossier, sur le modèle de `Niches/luminaires/assets/carrousels/macaron-ampoule-v1/`. **Ne touche pas à `alts.json`. Ne touche pas à Shopify** — le branchement des variantes se fait ensuite par `Niches/luminaires/build-media/poser_coloris.py`.
