# Brief Codex — Macaron : les six packshots de variante, cotés

> Produit AliExpress `1005005422092584`, aspiré dans `Niches/luminaires/refs/ae-1005005422092584/`.
> Fiche Estrora : « Macaron — Suspension à deux coques, six modèles », handle `macaron-suspension-deux-coques`, **ACTIVE**.
> Série existante : `Niches/luminaires/assets/carrousels/macaron-v1/`. **On n'y touche pas.** Les nouveaux fichiers vont dans le dossier de ce brief.

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain` (niche luminaires, marque Estrora, marché France).

## CE QUI CHANGE, ET POURQUOI

Les six packshots de variante sont rangés à la fin du carrousel. Cliquer un modèle dans le sélecteur amène la galerie sur son packshot : c'est le seul endroit où le client voit la pièce seule.

Or Macaron se vend en **trois tailles**, et le prix suit la taille — 114,99 € / 129,99 € / 139,99 €. Le client qui clique « Bleu ciel et orange » voit le prix monter sans voir pourquoi : le packshot ne dit pas que cette pièce fait 29 cm de large quand la première en fait 18. La cote doit être **sur l'image du modèle**, pas seulement sur la planche commune.

## OBJECTIF

Produire **six PNG carrés 1254 × 1254 px** dans `Niches/luminaires/assets/carrousels/macaron-cotes-v1/` :

| fichier de sortie | source à reprendre (`macaron-v1/`) | cote à porter |
|---|---|---|
| `packshot-cote-moutarde-et-rose.png` | `packshot-moutarde-et-rose.png` | `18 cm × 24 cm` |
| `packshot-cote-rose-et-marine.png` | `packshot-rose-et-marine.png` | `18 cm × 24 cm` |
| `packshot-cote-anthracite-et-marine.png` | `packshot-anthracite-et-marine.png` | `22 cm × 22 cm` |
| `packshot-cote-rose-et-vert-menthe.png` | `packshot-rose-et-vert-menthe.png` | `22 cm × 22 cm` |
| `packshot-cote-bleu-ciel-et-jaune.png` | `packshot-bleu-ciel-et-jaune.png` | `29 cm × 28 cm` |
| `packshot-cote-bleu-ciel-et-orange.png` | `packshot-bleu-ciel-et-orange.png` | `29 cm × 28 cm` |

Ces cotes viennent de la fiche fournisseur. **Aucune autre valeur ne s'affiche.** Première valeur = largeur, seconde = hauteur du luminaire, cordon exclu.

## LA MÉTHODE

C'est une **retouche**, pas une nouvelle image. Pour chaque ligne du tableau, prends le packshot source comme cible d'édition et ajoute la cotation. Rien d'autre ne bouge :

- même suspension, mêmes coques, mêmes couleurs, même matière mate, même cordon textile noir ;
- même cadrage, même échelle, même position dans le cadre, même ombre portée douce ;
- même fond blanc pur `#FFFFFF`.

Si un rendu redessine le luminaire, déplace la pièce ou change la teinte, il est refusé : le client compare ces six images entre elles et avec les décors.

## LE STYLE DE COTATION — déjà fixé, à copier

La référence est `Niches/luminaires/assets/carrousels/macaron-v1/cotes-trois-tailles.png`. **Joins-la à chaque génération.** Elle donne la grammaire, et on n'en invente pas une autre :

- **flèche verticale** à droite de la pièce, double pointe, trait gris fin, alignée sur le haut de la coque haute et le bas de la coque basse — la hauteur du luminaire, cordon exclu ;
- **flèche horizontale** sous la pièce, double pointe, même trait gris, alignée sur les bords de la coque la plus large ;
- **un libellé unique**, centré sous la flèche horizontale, serif à empattements francs, brun d'encre, du type `18 cm × 24 cm` — le séparateur est le signe multiplié `×`, pas la lettre x ;
- les traits restent **fins et discrets** : ils cotent, ils ne décorent pas.

## CONTRAINTES NON NÉGOCIABLES

- Une seule suspension par image, jamais deux.
- **Aucun autre texte** : pas de nom de modèle, pas de prix, pas de logo, pas de marque, pas de mention de cordon, pas de filigrane.
- Aucune personne, aucune main, aucun visage.
- Aucun décor, aucune pièce, aucun meuble, **aucun extérieur**.
- Les chiffres sont exactement ceux du tableau. Une cote inventée est un mensonge sur la fiche — veto.
- Le `×` et l'espace insécable doivent sortir proprement : `18 cm × 24 cm`, pas `18cm x 24cm`.

## QC

```
for f in Niches/luminaires/assets/carrousels/macaron-cotes-v1/packshot-cote-*.png; do sips -g pixelWidth -g pixelHeight "$f"; done
```

- [ ] six PNG carrés 1254 × 1254
- [ ] luminaire identique au packshot source sur chacun : forme, couleurs, cadrage, échelle, ombre
- [ ] flèche verticale et flèche horizontale, trait gris fin, comme `cotes-trois-tailles.png`
- [ ] libellé exact du tableau, avec le signe `×`, en serif brun, une seule ligne
- [ ] aucun autre texte, aucun décor, aucune main
- [ ] les deux `18 cm × 24 cm` portent la même cote, idem pour les deux `22` et les deux `29`

Écris `PROMPTS.md` et `README.md` dans le même dossier, sur le modèle de `Niches/luminaires/assets/carrousels/macaron-ampoule-v1/`. **Ne touche pas à Shopify** — le remplacement des médias et la liaison aux variantes se font ensuite par script.
