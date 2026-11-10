# Prompts reproductibles — Macaron, packshots de variante cotés

## Génération retenue

- date : 2026-09-16 ;
- moteur : skill `imagegen`, outil intégré ;
- mode : retouche `precise-object-edit`, une génération indépendante par variante ;
- format natif obtenu : PNG carré, 1254 × 1254 px ;
- chaque génération joint le packshot cible et `Niches/luminaires/assets/carrousels/macaron-v1/cotes-trois-tailles.png` ;
- aucune retouche bitmap, surcouche typographique ni modification du produit après génération.

## Rôle des deux images jointes

1. le packshot de variante est la **cible d’édition** et verrouille le luminaire, sa teinte, sa matière, son cadrage, son échelle, son câble, son ombre et le fond ;
2. `cotes-trois-tailles.png` est une **référence de style uniquement** pour les deux flèches et le libellé. Ses autres produits et son texte `Fil de 150 cm` ne doivent jamais être repris.

## Prompt de production

Le prompt ci-dessous a été exécuté séparément pour chacun des six fichiers, avec les substitutions consignées dans la table suivante.

```text
Use case: precise-object-edit
Asset type: square product-carousel variant image for Estrora, French market.
Primary request: Edit Image 1 only by adding two dimension arrows and one dimension label. Preserve the product photograph itself pixel-faithfully as much as possible.
Input images:
- Image 1: EDIT TARGET. Exact approved packshot of the {COLORS} Macaron pendant. This image controls the product, colors, material, cord, framing, scale, position, shadow and pure-white background.
- Image 2: STYLE REFERENCE ONLY. Copy only its dimension-annotation grammar; do not copy its extra products or the words "Fil de 150 cm".
Required annotations:
- Add one thin discreet gray vertical double-headed arrow to the right of the pendant body, aligned from the top of the upper shell to the bottom of the lower shell. It measures pendant body height only; exclude the black cord.
- Add one thin discreet gray horizontal double-headed arrow below the pendant, aligned to the left and right edges of the widest shell.
- Center exactly one single-line label beneath the horizontal arrow.
Text (verbatim): "{LABEL}"
Typography: dark ink-brown classic serif with distinct bracketed serifs, matching Image 2; exact multiplication sign ×; spaces exactly as written.
Scene/backdrop: preserve pure white #FFFFFF edge to edge.
Constraints: CHANGE ONLY by adding these two arrows and the one label. Keep exactly one suspension. Keep identical geometry, shell shapes, exact {COLORS} hues, matte texture, pale intermediate disc, black textile cord, crop, scale, position and soft shadow from Image 1. No redraw, recolor, reposition or rescale. No other text. No product name, price, logo, brand, cord mention or watermark. No décor, room, furniture, exterior, person, hand or face.
Output: square PNG, same 1254 × 1254 composition as Image 1.
```

## Substitutions exécutées

| fichier final | Image 1 — cible d’édition | `{COLORS}` | `{LABEL}` |
|---|---|---|---|
| `packshot-cote-moutarde-et-rose.png` | `macaron-v1/packshot-moutarde-et-rose.png` | `mustard and powder-pink` | `18 cm × 24 cm` |
| `packshot-cote-rose-et-marine.png` | `macaron-v1/packshot-rose-et-marine.png` | `rose and navy` | `18 cm × 24 cm` |
| `packshot-cote-anthracite-et-marine.png` | `macaron-v1/packshot-anthracite-et-marine.png` | `anthracite and navy` | `22 cm × 22 cm` |
| `packshot-cote-rose-et-vert-menthe.png` | `macaron-v1/packshot-rose-et-vert-menthe.png` | `rose and mint green` | `22 cm × 22 cm` |
| `packshot-cote-bleu-ciel-et-jaune.png` | `macaron-v1/packshot-bleu-ciel-et-jaune.png` | `sky blue and yellow` | `29 cm × 28 cm` |
| `packshot-cote-bleu-ciel-et-orange.png` | `macaron-v1/packshot-bleu-ciel-et-orange.png` | `sky blue and orange` | `29 cm × 28 cm` |

## Contrôles effectués

- `sips` : six PNG de 1254 × 1254 px ;
- inspection visuelle : une suspension, deux flèches fines, une seule ligne de texte et aucun décor sur chaque rendu ;
- OCR Tesseract : un seul libellé de dimensions détecté par fichier, sans texte parasite ;
- comparaison SSIM sur la zone produit hors cotations : de 0,957 à 0,985 selon la variante, avec cadrage et silhouette conservés.
