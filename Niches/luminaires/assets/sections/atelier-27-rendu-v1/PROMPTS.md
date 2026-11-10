# Prompts — Atelier 27, « Le rendu chez vous » v1

Génération avec l’outil image intégré. Chaque requête a utilisé une photo de logement réelle nouvelle, une planche temporaire des coloris fournisseur, `description/11.jpg`, `description/07.jpg` et le premier décor Atelier 27 validé comme verrou de suspension uniquement.

La requête exacte pour chaque sortie est la concaténation du bloc commun ci-dessous et du bloc de scène correspondant.

## Bloc commun exact

```text
Create a square 1:1 photorealistic French everyday-home product image for the “Le rendu chez vous” section. The first reference is the only room base: retain its attainable proportions, materials and lived-in clues, while reframing closely around the requested use. Remove all original lights.

Install exactly the requested number of identical Atelier 27 pendant lights. Every pendant must have, from ceiling down: a round matte-black canopy flush to the ceiling, 10 cm diameter × 2 cm thick; a clearly legible copper-brown twisted textile cord made of two braided strands, never black, smooth or plastic, no longer than 100 cm; a brushed-brass socket with a small side rotary switch; the exact 26 cm × 20 cm flared metal shade with slightly raised rim and the open cut-out crown around the socket; and a visible lit filament bulb underneath at 2700 K. Keep the geometry of the supplier references and validated pendant image. Only the metal-shade colors named in the scene may change.

Make the product the subject: the nearest shade occupies 20–35% of image height and at least one full black canopy and brown twisted cord are readable. Pendants over a work surface hang at staggered heights; bedside pendants hang at precisely equal height. End-of-day or evening. The Atelier 27 bulbs are the dominant light and no other lamp is present or switched on. Furnish the room with a few ordinary objects, not showroom styling. No person, hand, face, woman, silhouette, human artwork, text, logo, watermark, price, review, number or dimension.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.
```

## Rendu 01 — chambre

Références : `raw/decors-reels/projection/atelier-27-rendu-v1--chambre-tilleul.jpg` ; planche temporaire Noir + Vert sauge ; `description/11.jpg` ; `description/07.jpg` ; décor 01 validé.

```text
Scene: a small, tidy bedroom based on the real 54 m² apartment photograph, with the double bed, pale walls and sage built-in storage. Install exactly two Atelier 27 pendants as bedside lamps, one on each side of the bed. They are perfectly symmetrical and hang at exactly the same height. Shade colors: sold Black on the left and sold Sage green on the right. The bed is fully made with taut white sheet, duvet falling on both sides, three pillows and a folded plaid. Keep one closed book and one small plant; no table lamp.
```

## Rendu 02 — coin repas

Références : `raw/decors-reels/projection/atelier-27-rendu-v1--bureau-20m2.jpg` ; planche temporaire Jaune moutarde + Blanc ; `description/11.jpg` ; `description/07.jpg` ; décor 01 validé.

```text
Scene: turn the compact fragment of the real colorful 20 m² apartment into a believable dining corner for two while retaining the white wall, restrained pastel geometry, dark arch and attainable scale. Place exactly two Atelier 27 pendants over a small wood dining table at staggered heights. Shade colors: sold Mustard yellow and sold White. Add two place settings, a cup and a small vase. No other pendant, wall light, floor lamp or glowing object.
```

Correction exacte appliquée :

```text
Remove only the glowing globe visible through the dark doorway and replace it with a non-luminous neutral household object. Preserve the same dining corner, composition, furniture, two Atelier 27 pendants, their exact colors, sizes, black canopies, twisted brown cords, brass sockets, open crowns and lit filament bulbs. Do not introduce any other light source or change the exposure.
```

## Rendu 03 — cuisine ouverte

Références : `raw/decors-reels/projection/atelier-27-rendu-v1--bureau-maison.jpg` ; planche temporaire Bleu ciel + Rose + Vert sauge ; `description/11.jpg` ; `description/07.jpg` ; décor 01 validé.

```text
Scene: a close fragment of the real family open kitchen with light-wood cabinetry, pale worktops, timber posts and simple pale floor. Fully neutralize the large glazed opening and retain only interior surfaces. Place exactly three Atelier 27 pendants over a practical peninsula at staggered heights. From left to right, shade colors are sold Sky blue, sold Pink and sold Sage green. Keep a chopping board, fruit and a folded towel; no extra lamp or luxury styling.
```

## Rendu 04 — bureau dans le séjour

Références : `raw/decors-reels/projection/atelier-27-rendu-v1--maison-essonne.jpg` ; planche temporaire Noir + Jaune moutarde ; `description/11.jpg` ; `description/07.jpg` ; décor 01 validé.

```text
Scene: a close, ordinary work corner in the real Essonne living room, preserving the painted stair, built-in shelves, light parquet, blue-grey wall and simple desk. Place exactly two Atelier 27 pendants above the desk at visibly staggered heights. Shade colors: sold Black and sold Mustard yellow. The closest shade must occupy at least 25% of image height. Keep a notebook, pen, mug and one plant; remove the original desk light and all other lamps.
```

Corrections exactes appliquées successivement :

```text
Edit the same image without changing the home or product design. Move the camera materially closer to the two Atelier 27 pendants and desk so the nearest complete shade occupies 20–35% of the square image height. Keep both black ceiling canopies and twisted brown cords readable, both shades complete, the desk context visible, and the same black and mustard colors. No crop through either shade.
```

```text
Perform a tighter product-led recrop of the same scene. The nearest complete Atelier 27 shade must occupy about one quarter of the frame height, with its open crown, brass socket, warm filament bulb and braided copper-brown cord clearly visible. Preserve exactly two pendants, their stagger, colors, room identity and ordinary desk objects. Do not create any additional lamp, text, person or exterior view.
```

## Résultat du verrou

Le fil torsadé brun a tenu sur les huit sorties postérieures au pilote parce que chaque demande joignait simultanément la couleur fournisseur, `description/11.jpg`, la rosace de `description/07.jpg` et le premier rendu validé. La référence validée était explicitement limitée au produit, afin de ne jamais recycler son décor.

## Retouche ciblée du 2026-09-27 — rendu 03

Édition avec `rendu-03-cuisine-bleu-rose-sauge.png` comme cible unique :

```text
Use case: precise-object-edit
Asset type: Shopify “Le rendu chez vous” lifestyle image
Input image: the supplied image is the edit target.
Primary request: Replace only the small white figurative statuette or bust on the upper shelf of the built-in shelving unit at the far left of the back wall with one simple matte off-white ceramic vase of comparable size, in a plain rounded shape, with no face, body, silhouette, decoration, lettering or logo.
Strict invariants: preserve the three Atelier 27 pendant lights pixel-faithfully in design and appearance: their brown two-strand twisted textile cords, black ceiling canopies, brushed-brass sockets with side knobs, open-crown metal shades, sky-blue/pink/sage colors, filament bulbs and glow. Do not alter their position, size, geometry, color, light, shadows or reflections. Preserve the exact camera framing, crop, perspective, exposure, lighting, timber post, kitchen architecture, island, stools, covered opening, fruit bowl, towel, chopping board, plants, shelves and every other object. Do not move, add or remove anything else. No text, logo, watermark, person, hand or figure. Output the same square composition.
```

Seule la petite zone de l’objet d’étagère provenant de la sortie générée a été réinjectée dans le PNG d’origine. Les trois suspensions et tout le reste de la scène restent pixel pour pixel ceux de la version précédente.
