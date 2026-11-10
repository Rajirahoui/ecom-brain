# Prompts — Atelier 27, décors v7

Génération effectuée avec l’outil image intégré. Pour contourner sa limite de cinq références sans perdre les teintes fournisseur, les variantes nécessaires ont été réunies en planches de contact temporaires, sans altérer les fichiers source. Le premier rendu validé a ensuite été joint aux huit générations suivantes comme verrou de **suspension seulement**.

Pour chaque image, la requête exacte était la concaténation du bloc commun et du bloc de scène ci-dessous, avec les références listées.

## Bloc commun exact

```text
Create a square 1:1 photorealistic French everyday-home product image. Use the first referenced real-home photograph as the architectural and social base: preserve its ordinary scale, believable materials and lived-in character, but compose a close fragment around the requested table, island or counter. Do not copy or introduce any existing lamp from the base.

Install exactly the requested number of identical Atelier 27 pendant lights. On every pendant, from top to bottom: a round matte-black ceiling canopy flush to the ceiling, 10 cm diameter and 2 cm thick; a clearly visible copper-brown twisted textile cord made of two braided strands, never black, never smooth and never plastic; maximum cord length 100 cm; a brushed-brass socket with its small lateral rotary switch; the exact flared 26 cm × 20 cm metal shade with slightly raised rim and open cut-out crown around the socket; a visible lit filament bulb underneath, warm 2700 K. Preserve the product geometry from the supplier photographs and the validated pendant reference. Only recolor the metal shade to the named sold colors. Do not copy the reference scene.

The closest shade occupies 20–35% of the image height. Adjacent pendants hang at deliberately staggered heights, except bedside pendants, which must be perfectly symmetrical. Warm end-of-day or evening light; the Atelier 27 bulbs are the dominant visible light source. No other lamp or pendant is present or switched on. Keep one believable everyday object and restrained table dressing. No person, hand, face, woman, silhouette or character in artwork. No text, lettering, logo, watermark, price, review, number or dimension.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.
```

## 01 — cuisine, trois coloris

Références : `raw/decors-reels/projection/atelier-27-v7--palette-vitaminee.jpg` ; planche temporaire issue des variantes Jaune moutarde, Bleu ciel et Rose ; `description/11.jpg` ; `description/07.jpg` ; `atelier-27-decors-v5/08-hauteur-reglable.png`.

```text
Scene: a compact open kitchen with a practical wood peninsula, based on the real 45 m² apartment photograph. Place exactly three Atelier 27 pendants above the peninsula at visibly staggered heights. From left to right the shade colors are sold Mustard yellow, sold Sky blue and sold Pink. This is the palette image. Keep the pale mineral floor, wood cabinetry and warm red accent as ordinary fragments, add two or three pieces of tableware and fruit, and frame tightly enough for the nearest shade to be a product subject rather than a ceiling detail.
```

## 02 — table de cuisine familiale

Références : `raw/decors-reels/projection/atelier-27-v7--banquette-repas.jpg` ; planche temporaire Vert sauge + Blanc ; `description/11.jpg` ; `description/07.jpg` ; rendu 01 validé.

```text
Scene: a modest family kitchen with white cabinets, pale vertical backsplash and medium oak floor, based on the real Oberkampf photograph. Place exactly two Atelier 27 pendants above a rectangular family dining table, at clearly staggered heights. Shade colors: sold Sage green and sold White. Keep a towel, a small flower vase, two place settings and a fruit bowl; no restaurant styling and no designer-showroom finish.
```

## 03 — table de séjour

Références : `raw/decors-reels/projection/atelier-27-v7--douai-cuisine.jpg` ; planche temporaire Noir + Jaune moutarde ; `description/11.jpg` ; `description/07.jpg` ; rendu 01 validé.

```text
Scene: an ordinary French living-dining room based on the real Douai home, with oak floor, grey sofa fragment, woven rug, simple wood dining table and skirting boards. Place exactly two Atelier 27 pendants above the dining table at staggered heights. Shade colors: sold Black and sold Mustard yellow. Keep two plates, a water glass and one book; abstract or landscape wall art only, no human figure.
```

## 04 — comptoir de petite cuisine

Références : `raw/decors-reels/projection/atelier-27-v7--duplex-44m2.jpg` ; planche temporaire Bleu ciel + Blanc ; `description/11.jpg` ; `description/07.jpg` ; rendu 01 validé.

```text
Scene: a compact 44 m² duplex kitchen under a sloping ceiling, retaining light-wood cabinetry, old timber beams, dark worktop and three ordinary adjustable stools. Place exactly two Atelier 27 pendants over the counter at staggered heights. Shade colors: sold Sky blue and sold White. Keep a coffee maker, a small tray and one plant. All roof openings are fully covered and no other light fixture remains.
```

Correction exacte appliquée à la première sortie 04 :

```text
Edit only the competing light source: remove the glowing under-cabinet strip and any residual task-light glow beneath the wall cabinets. Preserve the same room, framing, two pendants, their colors, counts, geometry, brown twisted cords, black canopies, brass sockets, warm filament bulbs and all other objects. The two Atelier 27 pendants must be the only visible switched-on light fixtures.
```

## 05 — coin repas de T2

Références : `raw/decors-reels/projection/atelier-27-v7--studio-biscornu.jpg` ; planche temporaire Rose + Vert sauge ; `description/11.jpg` ; `description/07.jpg` ; rendu 01 validé.

```text
Scene: a compact 20 m² apartment living-dining corner based on the real attic studio, retaining pale parquet, a sofa fragment, radiator, simple bentwood chairs and a small wood dining table. Place exactly two Atelier 27 pendants above the table at staggered heights. Shade colors: sold Pink and sold Sage green. Keep a vase and tableware for two, with one casually placed book; make the room tidy and attainable rather than luxurious.
```

## Contrôle des références

The supplier contact sheet supplied only shade color. `description/11.jpg` supplied the copper-brown twisted cord and brass socket; `description/07.jpg` supplied the black ceiling canopy; `08-hauteur-reglable.png`, then image 01, supplied the already validated relationship between canopy, cord, crown, socket and bulb. No reference scene other than the named real-home base was permitted to influence the room.

## Retouche ciblée du 2026-09-27 — image 01

Édition avec `01-cuisine-ilot-jaune-bleu-rose.png` comme cible unique :

```text
Use case: precise-object-edit
Asset type: Shopify product carousel lifestyle image
Input image: the supplied image is the edit target.
Primary request: Make only two small object replacements on the backsplash counter area. Replace the framed black drawing resting against the red tile backsplash with a tasteful abstract print made only of simple non-figurative geometric shapes; it must contain no person, face, body, silhouette, animal, lettering, number, or recognizable figure. Replace the pair of dark labeled bottles immediately to the right of the plant with one single clear-glass bottle of olive oil, containing natural golden-green oil, with a simple unlabeled stopper and no text or logo.
Strict invariants: preserve the three Atelier 27 pendant lights pixel-faithfully in design and appearance: their brown two-strand twisted textile cords, black ceiling canopies, brushed-brass sockets with side knobs, open-crown metal shades, mustard/sky-blue/pink colors, filament bulbs and glow. Do not alter their position, size, geometry, color, light, shadows or reflections. Preserve the exact camera framing, crop, perspective, exposure, lighting, kitchen architecture, red backsplash, cabinets, island, fruit bowl, towel, cutting board, stool, plants and every other object. Do not move, add or remove anything else. No text, label, logo, watermark, person, hand or figure. Output the same square composition.
```

La sortie générée a fourni les deux remplacements. Seules les zones intérieures de l’estampe et des bouteilles ont été réinjectées dans le PNG d’origine ; les suspensions et tout le reste de l’image conservent ainsi leurs pixels d’origine.
