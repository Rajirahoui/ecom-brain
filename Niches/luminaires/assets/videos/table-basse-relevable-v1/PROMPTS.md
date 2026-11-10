# Prompts de génération — images clés

Mode : outil intégré `imagegen`, fond opaque. Les six références demandées ont été jointes à chaque génération ; pour respecter la limite technique de cinq fichiers, les deux photos fournisseur ont été réunies dans une planche temporaire. Pour B, les deux vues du décor ont également été réunies dans une planche temporaire afin d'ajouter `cle-A-fermee.png` comme référence principale de continuité.

## A — `cle-A-fermee.png` (retenue)

Références jointes :

- `raw/decors-reels/projection/table-basse-video--salon-t2-bordeaux.jpg`
- `raw/decors-reels/projection/table-basse-video--salon-t2-bordeaux-large.jpg`
- `Niches/luminaires/assets/carrousels/table-basse-relevable-v1/02-meme-salon-fermee.png`
- `Niches/luminaires/assets/carrousels/table-basse-relevable-v1/06-dimensions-levee.png`
- planche temporaire réunissant `Niches/luminaires/refs/temu-601105158617610/galerie/01.jpg` et `06.jpg`

```text
Use case: product-mockup
Asset type: first keyframe of a 5-second square ecommerce product video, final delivery 1254 × 1254 px
Primary request: Create a photorealistic evening catalogue photograph of the CLOSED lift-top coffee table in the real Bordeaux living room. This image establishes the exact room, objects, lighting, shadows, table placement, and instant that the later keyframe must preserve.

Input images:
Image 1: PRIMARY ROOM BASE. Preserve its Bordeaux living-room architecture and identity: mustard-yellow wall behind sofa, framed Bordeaux stone bridge landscape, wall sconce over sofa, dark anthracite-grey three-seat sofa on pale wood plinth, exact mustard/light-grey/blue-and-yellow patterned cushions, old pale pine plank floor, rounded grey column, dry branches in tall vase, dark-marble dresser and its white lamp, colorful patchwork armchair.
Image 2: WIDE ROOM REFERENCE only, for the room's spatial continuity and placement of dresser, lamp, armchair, rounded column, sofa and dry branches.
Images 3–5: PRODUCT-ONLY references. Image 5 is a contact sheet containing both supplier photos. Copy only the coffee table's construction, proportions, wood/black materials, U-shaped legs, gold hinges and lift mechanism. Do not copy any sofa, curtain, lamp, rug, floor, wall, window, decor or lighting from Images 3–5. Image 4 contains labels/arrows/dimensions: ignore and remove all of them.

Scene/backdrop: The same modest, inhabited French T2 apartment in Bordeaux shown in Images 1–2, photographed in the evening. Keep the mustard wall, bridge picture, sconce, sofa and cushions, pale pine parquet, rounded grey column, dry branches and colorful patchwork armchair. Remove the dining table and all dining chairs in the back and replace them with a visually quiet bare interior wall area or one tall potted plant. Remove the “BORDEAUX” poster, both nesting coffee tables, every PAP watermark, and all other text. Add one large plain ecru low-pile rug on the parquet in front of the sofa. Place the product coffee table centered on that rug, facing the sofa, 40 cm from the seat.

Subject/product: One rectangular lift-top coffee table, about half the sofa's length, 100 × 50 cm and 48.5 cm high in this CLOSED state. The top is flat and fully closed on the storage box; lifting arms are completely invisible. Top: pale, slightly greyed light-oak-effect panel with fine realistic grain, formed from two panels connected by small discreet gold hinges. Base: matte black rectangular storage chest with a completely plain solid front, absolutely no handle and no drawer; internal three-compartment construction must not be visible while closed. Legs: exactly two rectangular matte-black metal U frames, one at each short end and slightly inset. Match the product silhouette and construction from Images 3–5 precisely. On the tabletop place exactly two items: one plain white ceramic cup and one closed book, nothing else.

Composition/framing: square photograph, camera exactly 70 cm above floor, 35 mm equivalent lens, three-quarter front view from the table's FRONT-LEFT. The entire table and both U-frame legs are visible, filling 55–60% of image width. Sofa and mustard wall behind it. At extreme left foreground, a soft naturally out-of-focus edge of the colorful patchwork armchair cuts into the frame, giving real optical depth; only this foreground edge may be softly defocused. Bridge frame and wall sconce remain visible above sofa.

Lighting/mood: true evening interior. Only the wall sconce above sofa and the white lamp on the dresser are on, both warm soft 2700 K. No daylight and no other light source. Preserve believable contact shadows under both table legs and subtle warm falloff. Lived-in French apartment, calm and credible, not staged luxury.

Style/medium: realistic interior/product photography captured with a real camera. Natural lens perspective, subtle sensor grain, fine oak grain, knitted upholstery/cushion texture, low-pile rug relief, aged pine floorboards, woven anthracite sofa fabric. Physically plausible materials and shadows.

Continuity lock for later keyframe: establish a coherent room that can be re-photographed 35° around the table. Keep the white cup and closed book fixed on the tabletop. No objects beyond those explicitly requested.

Constraints: CLOSED table only; tabletop horizontal and resting on chest; no visible lift arm; no dining furniture; no nesting tables; no window in frame; no people; no text, logo, watermark, labels, arrows or measurements. The only blur is the natural shallow foreground blur on the armchair edge; table and room otherwise sharp. No invented testimonial or customer imagery.

Avoid: 3D render, CGI look, plastic surfaces, over-saturated colors, artificial global blur, HDR, wide-angle distortion, warped furniture, extra legs, drawers, handles, split/deployed tabletop, open storage, exterior view.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. No exterior
reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

## Plan-séquence — trois images, table vide (Raji, 2026-10-19, 19h30)

### A0 — `cle-A0-fermee-vide.png`

Référence jointe : `cle-A-fermee.png`.

```text
Use case: precise-object-edit
Asset type: keyframe for a single continuous 10-second product video
Primary request: Edit the provided image only. Remove the white mug and the green book from the tabletop, reconstructing the bare clean wood surface beneath them. Keep the tabletop closed, empty, clean, and completely bare.
Input images: Image 1 is the edit target.
Constraints: Do not regenerate the room. Change only the mug and book area on the table. Preserve the table geometry, hinges, black chest, U-shaped legs, exact camera, framing, perspective, furniture, parquet, rug, walls, sofa, armchair, decor, lighting, colors, shadows, reflections, texture, and every other pixel as closely as possible. The result must align exactly with the source image.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. No exterior
reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

### B3 — `cle-B3-levee-vide.png`

Référence jointe : `cle-B2-levee-vers-canape.png`.

```text
Use case: precise-object-edit
Asset type: keyframe for a single continuous 10-second product video
Primary request: Edit the provided image only. Remove the white mug and the green book from the raised tabletop, reconstructing the bare clean wood surface beneath them. Keep the tabletop raised, not unfolded, empty, clean, and completely bare. Keep the open chest and its folded beige throw, two remote controls, and magazines exactly as shown.
Input images: Image 1 is the edit target.
Constraints: Do not regenerate the room. Change only the mug and book area on the raised tabletop. Preserve the raised tabletop geometry, gold hinges, lift arms, black chest, U-shaped legs, open storage contents, exact camera, framing, perspective, furniture, parquet, rug, walls, sofa, decor, lighting, colors, shadows, reflections, texture, and every other pixel as closely as possible. The result must align exactly with the source image.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. No exterior
reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

### C — `cle-C-depliee-vide.png`

Références jointes : `cle-B3-levee-vide.png`, `Niches/luminaires/refs/temu-601105158617610/galerie/01.jpg`, `06.jpg` et `08.jpg`.

```text
Use case: precise-object-edit
Asset type: keyframe for a single continuous 10-second product video
Primary request: Edit Image 1 only. Change the empty raised tabletop from its raised-but-folded state into the fully raised and unfolded dining-table state. The tabletop must remain completely empty.
Input images: Image 1 is the edit target and authoritative source for the exact room, camera, lighting, table position, black chest, lift mechanism, U-shaped legs, and product identity. Images 2, 3, and 4 are supplier geometry references only; copy only the table's unfolding construction and the "Dining Table" configuration, never their rooms, objects, people, text, or lighting.
Subject geometry: The already-raised tabletop opens into two flat panels. The second panel rotates on the small gold hinges and lies flat toward the camera. Together the two panels form one large almost-square dining surface, about 100 cm wide by slightly less than 100 cm deep, at 61.5 cm above the floor. The seam between the two panels runs lengthwise across the tabletop, with the small gold hinges visible along that seam. The large surface fully covers the storage chest from above and slightly overhangs toward the camera and toward the sofa. Keep both matte-black U-shaped legs and the black chest visible below, at exactly the same position and scale as in Image 1. Keep the tabletop completely bare: nothing on it.
Constraints: Do not regenerate the room. Retouch only the table. Preserve the exact camera, framing, perspective, furniture, parquet, rug, walls, sofa, armchair, decor, lighting, colors, shadows, and every non-table pixel as closely as possible. Preserve the black chest, U-shaped legs, lift mechanism, and their position and scale. The result must align with Image 1; only the tabletop's unfolded geometry changes. No objects on the tabletop.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. No exterior
reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

## B2 — retouche de A, plateau levé vers le canapé

Références jointes :

- `Niches/luminaires/assets/videos/table-basse-relevable-v1/cle-A-fermee.png` — cible de retouche et base visuelle immuable
- `Niches/luminaires/refs/temu-601105158617610/galerie/02.jpg` — géométrie du mouvement, schéma du bas, deuxième étape
- `Niches/luminaires/refs/temu-601105158617610/galerie/01.jpg` — aspect des bras de levage

```text
Use case: precise-object-edit
Asset type: square keyframe for a product animation.
Input images: Image 1 is the EDIT TARGET and immutable visual base. Image 2 is a mechanical geometry reference: use the lower diagram, second step, for the lift-top motion. Image 3 is a mechanical reference for the black lift arms only.
Primary request: RETOUCH Image 1 only. Do not regenerate or redesign the room. Change only the coffee table's lift-top mechanism from closed to raised.

TABLE EDIT:
- Keep the tabletop folded as one single 100 x 50 cm light-oak panel; do not unfold or enlarge it.
- Raise the tabletop to 61.5 cm from the floor AND translate it 15–20 cm toward the sofa in the background. Its rear edge must overhang the storage box on the sofa side, over empty space.
- Expose the front/camera-side portion of the black storage chest. Inside, neatly show exactly: one folded beige throw, two remote controls, and two magazines.
- Show two black metal lifting arms, one at each end. Both arms lean toward the sofa like half-open compasses, matching the mechanism in Images 2 and 3.
- Golden hinges remain visible.
- Keep the white ceramic mug and closed green book at exactly the same relative positions on the tabletop; they rise and move toward the sofa with it.
- The table remains light-oak top, matte black handleless chest, black U-shaped legs.

ABSOLUTE PIXEL-LOCK INVARIANTS:
- Keep the exact same camera, perspective, square crop, framing, scale, and composition as Image 1.
- Keep the U-shaped legs and the entire black chest base in exactly the same position and size on the rug.
- Every non-table pixel must remain visually identical to Image 1: foreground patchwork armchair, pine parquet geometry, rug boundary and texture, walls, mustard wall, sofa, cushions, artwork, wall lamp, column, doors, fireplace edge, plants, lighting, shadows, and all background objects.
- Do not alter, move, redraw, warp, or reinterpret the floor, rug, furniture, walls, or lighting. Only the moving tabletop/mechanism and newly exposed storage interior may change.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. No exterior
reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.

Output intent: photorealistic catalog-photo edit. Preserve the exact realism, warm 2700 K illumination, material grain, fabric texture, parquet detail, rug relief, and contact shadows from Image 1. No 3D-render look, no plastic surfaces, no saturated colors, no artificial blur, no HDR.
```

## B — premier essai (écarté : orbite de caméra trop faible)

Références jointes :

- `Niches/luminaires/assets/videos/table-basse-relevable-v1/cle-A-fermee.png`
- planche temporaire réunissant les deux vues du décor Bordeaux
- `Niches/luminaires/assets/carrousels/table-basse-relevable-v1/02-meme-salon-fermee.png`
- `Niches/luminaires/assets/carrousels/table-basse-relevable-v1/06-dimensions-levee.png`
- planche temporaire réunissant les deux photos fournisseur

```text
Use case: product-mockup
Asset type: final keyframe of the same 5-second square ecommerce product video, final delivery 1254 × 1254 px
Primary request: Generate the SECOND photograph of the EXACT SAME ROOM AT THE EXACT SAME INSTANT as Image 1, after the camera has orbited about 35° to the right around the coffee table and moved one step closer, while the table's lift top has risen. Preserve continuity rigorously. The only changes from Image 1 are (a) the table is now lifted/open and (b) the camera viewpoint is rotated and slightly closer.

Input images:
Image 1: MASTER CONTINUITY/ROOM REFERENCE — the approved first keyframe cle-A-fermee.png. It is authoritative for the exact room architecture, mustard-wall color, dark anthracite sofa, sofa plinth, cushion count/colors/positions, bridge picture, wall sconce, dresser lamp, rounded grey column, dry branches, pale pine floor, ecru rug, table placement, warm lighting, material appearance, cup, closed book, and moment in time. Recreate all of those unchanged from the new angle. The colorful patchwork armchair existed at far-left foreground in Image 1 but must now be outside frame because the camera moved right.
Image 2: contact sheet with the two original Bordeaux room photos; use only to understand correct 3D spatial continuity of the same living room behind Image 1.
Images 3–5: PRODUCT-ONLY references. Image 5 contains both supplier photos. Copy only the coffee table construction/proportions/materials/U legs/gold hinges/lift mechanism. Never import their sofas, curtains, lamps, rugs, floors, walls, windows, props, daylight or decor. Image 4 shows the target lifted configuration; ignore all measurement labels, arrows and text.

Scene/backdrop continuity: Same modest inhabited French T2 Bordeaux living room as Image 1, same evening, unchanged. Preserve the mustard-yellow wall, bridge landscape picture and exact placement, lit wall sconce, dark anthracite three-seat sofa on pale wood plinth, exact mustard/light-grey/blue-and-yellow patterned cushions in exactly the same positions, old pale-pine plank floor, rounded grey column, dry branches, dark-marble dresser and lit white lamp, and the same plain ecru low-pile rug. The dining table/chairs, BORDEAUX poster, nesting tables and PAP watermark remain absent. No new decor. The table remains centered on the same rug, facing sofa, 40 cm from seat.

Subject/product: EXACT SAME coffee table as Image 1, same scale, materials and footprint, now in its LIFTED but NOT UNFOLDED state. One single intact 100 × 50 cm top plane is raised to 61.5 cm and translated forward toward the sofa, perfectly matching the lift configuration in Images 4–5. Do not unfold, split, extend or hinge-open the top. Pale slightly greyed light-oak-effect top with fine grain and small gold hinges; matte-black chest with plain solid front, no handle, no drawer; exactly two inset rectangular matte-black U-frame legs at the short ends. Both black metal lifting arms with gas struts are clearly visible and mechanically plausible. The open chest below reveals exactly three neat compartments containing only: one folded beige knitted throw, two remote controls, and two magazines. On the raised tabletop, the exact same plain white ceramic cup and exact same closed book from Image 1 have risen with it and remain fixed in the same positions relative to the tabletop; nothing else.

Composition/framing/camera move: square photo. Camera stays exactly 70 cm above floor with a 35 mm equivalent lens. Relative to Image 1, orbit the camera approximately 35 degrees around the table toward the RIGHT and move one human step closer. View the table almost straight-on, slightly from its FRONT-RIGHT. The colorful patchwork armchair is now completely outside frame on the left. Show the full lifted table, both U-frame legs, two black lift arms, and organized open chest. Table fills 60–65% of image width. Keep the bridge frame and lit wall sconce visible at the top. Natural changed parallax from a genuine rightward camera orbit: do not simply mirror, crop or zoom Image 1.

Lighting/mood: IDENTICAL light sources, intensity, color and instant as Image 1. Only the wall sconce above sofa and the dresser lamp emit warm soft 2700 K light; absolutely no daylight or other source. Reconstruct shadows correctly for the lifted table while keeping the room's overall light and shadow continuity. Believable contact shadows under both U legs.

Style/medium: photorealistic real-camera interior/product photograph. Same camera rendering as Image 1: natural perspective, subtle sensor grain, fine oak grain, knitted throw texture, low-pile rug relief, aged pine floorboards and woven sofa fabric. Physically plausible mechanism, materials and shadows.

Hard invariants: same room, same sofa and cushions in same positions, same rug, same architecture, same decor, same warm lighting, same cup and closed book, same table identity and position. Change only viewpoint and lift state. LIFTED, NOT UNFOLDED. No dining furniture, nesting tables, window, people, text, logo, watermark, labels, arrows or measurements.

Avoid: changed couch or cushions, changed wall/frame/sconce, re-styled room, extra decor, visible patchwork chair, different table, split or unfolded top, second tabletop leaf, tabletop hinged open, drawer, handle, extra legs, missing lift arms, messy chest, extra storage objects, extra tabletop objects, 3D render, CGI, plastic surfaces, saturated colors, artificial blur, HDR, wide-angle distortion, warped furniture, exterior view.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. No exterior
reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

## B — second essai (retenu)

Références jointes : identiques au premier essai B.

```text
Use case: product-mockup
Asset type: corrected final keyframe of the same 5-second square ecommerce product video, final delivery 1254 × 1254 px
Primary request: Generate the SECOND photograph of the EXACT SAME ROOM AT THE EXACT SAME INSTANT as Image 1, with a clearly perceptible genuine camera orbit of about 35° TO THE RIGHT around the coffee table and one step closer. The target view is almost straight-on to the long front face but still slightly from the FRONT-RIGHT. Do not reuse Image 1's camera position and do not merely zoom/crop it. Natural parallax must visibly change relationships between table, sofa, rounded column, dresser and wall while all physical objects remain fixed. The table is now lifted/open. These are the only two changes: camera pose and lift state.

Input images:
Image 1: MASTER CONTINUITY/ROOM REFERENCE — approved cle-A-fermee.png. Authoritative for exact mustard-wall color, room, dark anthracite sofa and pale wood plinth, exact cushion count/colors/positions, bridge picture, wall sconce, dresser lamp, rounded grey column, dry branches, pale pine floor, ecru rug, table identity and fixed floor position, warm lighting, cup, closed book, and moment. Reconstruct the same room correctly from the new viewpoint. The colorful patchwork chair at the left foreground in Image 1 must be completely outside the new frame.
Image 2: two-photo contact sheet of the real Bordeaux room. Use its geometry to reconstruct the true 35° rightward orbit and changed parallax.
Images 3–5: PRODUCT-ONLY references. Image 5 holds both supplier photos. Copy only the table design, U legs, hinges and lift mechanism. Never copy those images' rooms, sofas, curtains, rugs, windows, daylight or props. Ignore all text, arrows and measurements in Image 4.

Scene/backdrop: exact same modest inhabited Bordeaux T2 as Image 1, unchanged. Same mustard wall, bridge landscape picture, lit sconce, dark anthracite three-seat sofa on pale-wood plinth, exact mustard/light-grey/blue-and-yellow cushions fixed in the exact same positions, old pale-pine plank floor, rounded grey column, dry branches, dark-marble dresser and lit white lamp, same plain ecru low-pile rug. No dining table/chairs, BORDEAUX poster, nesting tables, PAP mark, or new decor. Product remains centered on the rug and 40 cm from sofa.

Product state: exact same 100 × 50 cm coffee table as Image 1, now LIFTED but NOT UNFOLDED. The one intact top plane is raised to 61.5 cm and translated toward the sofa on two clearly visible mechanically plausible black metal lifting arms with gas struts. Never split, unfold, extend, tilt or hinge-open the top. Pale slightly greyed light-oak-effect top, fine grain, small gold hinges; matte-black chest with plain solid front, no handle, no drawer; exactly two inset rectangular matte-black U-frame legs at short ends. Open chest visibly has three neat compartments containing only one folded beige knitted throw, two remote controls and two magazines. The exact white cup and closed book from Image 1 rise with the top and remain fixed at the exact same coordinates relative to that tabletop; nothing else.

Camera/composition — critical correction: square photograph; camera 70 cm above floor; 35 mm lens. Physically orbit camera 35° rightward from Image 1 around the fixed table and move one step closer. View the table almost straight-on from the FRONT-RIGHT, not the front-left. The long matte-black front face is dominant and nearly symmetric; show only a modest amount of the table's RIGHT short side. The spatial alignment of column, branches, sofa arms, cushions, dresser edge, bridge frame and sconce must shift with convincing rightward parallax. The patchwork armchair is entirely out of frame. Full table visible including both U legs, both lift arms and organized chest; table occupies 60–65% of frame width. Bridge picture and sconce visible at top. This frame must read as the end of a real camera arc, not an edit from a locked tripod.

Lighting: identical to Image 1. Only the wall sconce and dresser lamp emit warm soft 2700 K light. No daylight or additional source. Same exposure and warm falloff, with physically updated shadows for raised tabletop. Correct contact shadows below both U legs.

Style: photorealistic real-camera interior/product photo, not CGI. Same natural rendering as Image 1: subtle sensor grain, oak grain, knitted throw, rug relief, aged floorboards, woven sofa fabric.

Hard invariants: same physical room, object identities, exact sofa/cushion positions, architecture, decor, rug, light, table floor position, cup and closed book. Change only camera pose and lift state. LIFTED, NOT UNFOLDED. No window, dining furniture, nesting tables, people, text, logo, watermark, labels, arrows or measurements.

Avoid: locked viewpoint, simple crop/zoom, mirrored image, unchanged background alignment, front-left view, altered sofa/cushions/wall/frame/sconce, visible patchwork chair, re-styled room, extra decor, different table, split/unfolded top, second tabletop leaf, tilted top, drawer, handle, extra legs, missing arms, messy storage, extra objects, CGI, plastic materials, oversaturation, global blur, HDR, distortion, exterior.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. No exterior
reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```
