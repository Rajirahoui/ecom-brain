# Prompts reproductibles — Atelier 27, neuf coloris

## Génération retenue

- date : 2026-09-16 ;
- moteur : skill `imagegen`, outil intégré ;
- mode : huit éditions précises séparées avec deux références locales ;
- dimensions natives : `1254 × 1254 px` ;
- aucune retouche bitmap, surcouche, interpolation ou recadrage après génération ;
- `09-coloris-vert-sauge.png` n'a pas été généré : il est la copie exacte du cover validé.

## Références jointes à chacune des huit générations

1. `Niches/luminaires/assets/carrousels/atelier-27-v3/01-cover-fond-blanc.png` — cible d'édition et verrou absolu de cadrage, échelle, géométrie, câble, douille, ampoule, lumière et fond ;
2. `Niches/luminaires/assets/carrousels/atelier-27-v1/11-neuf-coloris.png` — référence fournisseur utilisée uniquement pour caler la teinte d'émail demandée.

## Prompt commun

```text
Use case: precise-object-edit
Asset type: square catalog variant packshot for Estrora, French market.
Input images:
- Image 1 is the exact edit target and immutable composition lock: the approved Atelier 27 sage-green product cover.
- Image 2 is the supplier color reference sheet. Use it only to match the requested enamel color; do not copy its steps, background, camera angle, detached shade, or composition.
Primary request: Edit Image 1 by changing ONLY the painted enamel color specified below.
Preserve Image 1 exactly in every other respect: same 1:1 framing, exact pixel placement if possible, same scale, low eye-level camera angle, centered single pendant, straight twisted black textile cable reaching the top edge, brass socket and side switch knob, lit Edison filament bulb, warm glow, exact flared cone silhouette, rolled lower rim, exact upper opening geometry, matte painted finish, edge contours, lighting, and pure white #FFFFFF seamless background.
Scene/backdrop: pure white #FFFFFF edge to edge; no floor, no room, no furniture, no exterior, no décor.
Style/medium: premium photorealistic studio catalog photography.
Constraints: exactly one pendant; no text, logo, brand, price, dimension, arrow, watermark, person, hand, face, man, or woman. Do not redesign, crop, move, rotate, rescale, or relight the product. Do not alter brass, cable, bulb, glow, shadows, openings, or silhouette.
Output intent: one square PNG, exactly 1254 × 1254 px.
```

## Variantes

### `01-coloris-jaune-moutarde.png`

```text
Requested enamel: the mustard-yellow shade shown by the top-left product in Image 2 — warm muted ochre/mustard yellow, matte, not lemon, not orange.
Interior: preserve the warm cream interior from Image 1.
```

### `02-coloris-gris.png`

```text
Requested enamel: the medium neutral gray shown by the top-center product in Image 2 — balanced neutral gray, matte, neither blue nor brown.
Interior: preserve the warm cream interior from Image 1.
```

### `03-coloris-rose.png`

```text
Requested enamel: the powder pink shown by the top-right product in Image 2 — soft muted dusty blush pink, matte, not saturated.
Interior: preserve the warm cream interior from Image 1.
```

### `04-coloris-kaki.png`

```text
Requested enamel: the khaki olive green-beige shown by the middle-left product in Image 2 — muted warm khaki, matte, clearly browner and duller than sage.
Interior: preserve the warm cream interior from Image 1.
```

### `05-coloris-noir-interieur-blanc.png`

```text
Requested exterior enamel: the matte black shade shown by the middle-center product in Image 2.
Requested interior enamel: clean true white, clearly visible across the entire underside of the shade. This white interior is the defining difference from the all-black variant. Keep the lit bulb's warm glow, but the interior surface itself must read as white, not cream, gold, gray, or black.
```

### `06-coloris-noir-integral.png`

```text
Requested exterior enamel: the matte black shade shown by the middle-right product in Image 2.
Requested interior enamel: matte black across the entire underside of the shade, clearly visible. This black interior is the defining difference from the black-with-white-interior variant. Preserve the lit warm Edison bulb and its localized glow without turning the black interior cream, white, or gold.
```

### `07-coloris-blanc.png`

```text
Requested enamel: the slightly warm matte white shown by the bottom-left product in Image 2 — soft off-white, not gray and not yellow.
Interior: matching slightly warm matte white. Keep delicate neutral edge modeling and soft contour definition so the white shade remains fully legible against the pure white #FFFFFF background; do not add a dark outline or heavy shadow.
```

### `08-coloris-bleu-ciel.png`

```text
Requested enamel: the soft sky blue shown by the bottom-center product in Image 2 — light muted powder blue, matte, not cyan and not saturated.
Interior: preserve the warm cream interior from Image 1.
```

## Vert sauge

`09-coloris-vert-sauge.png` est la copie directe de `Niches/luminaires/assets/carrousels/atelier-27-v3/01-cover-fond-blanc.png`. Aucun prompt n'a été utilisé pour ce fichier.
