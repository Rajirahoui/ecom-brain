# Prompts de génération — correction 2

Génération réalisée avec l'outil intégré `image_gen`, le 2026-10-19. Conformément à la règle de Raji, **une seule génération a été lancée pour chaque image, sans relance**. Les deux générations ont utilisé l'image 01 retenue comme base commune de composition, accompagnée des verrous fournisseur `galerie/01.jpg`, `galerie/03.jpg` et `galerie/06.jpg`.

## 01-repas-canape-ouverte.png

```text
Use case: precise-object-edit
Asset type: square ecommerce product-carousel lifestyle photograph, corrected open-state image.
Primary request: Edit Image 1 by adding a small, realistic set of everyday weekday-evening objects to the existing open table and its open storage compartments. Do not remake the scene. Preserve Image 1's camera, crop, low front-left three-quarter viewpoint, table size in frame, table geometry, light ecru rug, gray sofa, cushions, dark throw, glowing small lamp, closed curtains, radiator, framed artwork, floor, lighting, shadows and color exactly.
Input images:
- Image 1: EDIT TARGET and immutable composition master selected by Raji. Change only by adding the specified objects.
- Images 2, 3, 4: supplier PRODUCT LOCK for the exact table finish, mechanism, compartments, hinges, proportions and legs. Do not copy their original rooms, graphics, text or props.
Existing table state must remain unchanged: exactly one table; matte-black plain storage box with no handle or drawer; two black metal U-frame legs; light subtly gray oak-effect top; two panels fully unfolded; black lift arms visible; central panel junction and small gold/brass hinges visible.
Objects on the tabletop, all small and naturally scaled, placed only on the REAR PANEL nearest the sofa: one open unbranded laptop with a dark neutral blank screen and no logo, one closed plain notebook with one pen, one plain ceramic mug, and one small green houseplant in a simple pot near the center. Place one small unbranded television remote near the outer edge of the rear panel. Keep the entire FRONT UNFOLDED PANEL nearest the camera completely empty and unobstructed so its full oak surface, the junction of the two panels and the gold/brass hinges remain clearly visible.
Objects inside the open black storage box beneath the raised top: one neatly folded soft throw blanket, exactly two or three modest magazines with no legible titles or logos, and one compact board-game box with no readable name, no trademark and no logo. Arrange them naturally inside the compartments without overflowing or hiding the black lift mechanism.
Realism: ordinary affordable objects from a real French T2 living room on a weekday evening; subtle wear and real material texture; no showroom styling; no visible brand.
Invariants: everything outside the newly added objects remains pixel-position consistent with Image 1. The table stays the hero and is not obscured. Keep all table edges, legs, mechanism and front panel fully readable.
Constraints: exactly one generation; one table; no people; no chairs; no food anywhere; no plates or cutlery; no alcohol; no exterior; no readable text; no logo; no watermark.
Avoid: moving the camera, changing crop, changing table geometry or state, moving furniture, black rug, objects on the front panel, oversized laptop or plant, too many props, clutter, brand marks, readable magazine or game titles, invented light source, CGI/plastic look.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

## 09-mecanisme-gros-plan.png

Une seule génération, sans relance. Références : image 03 validée pour le salon du soir, la table levée non dépliée et le coffre rempli, puis `galerie/01.jpg`, `galerie/05.jpg` et `galerie/06.jpg` comme verrou fournisseur du mécanisme.

```text
Use case: image compositing from four references.
Asset type: square 1254 × 1254 px ecommerce product-carousel photograph, IMAGE 9 — mechanism close-up.

PRIMARY REQUEST
Create an exceptionally realistic close-up smartphone-quality product photograph of ONE complete lift arm and its gas strut on the RIGHT SIDE of the Estrora lift-top coffee table. The table is raised but absolutely NOT unfolded. It is in the exact same cozy living room at night as reference image 1. The lift mechanism must follow the supplier mechanism in references 2, 3, and 4 with high geometric fidelity. Do not invent or redesign any component.

REFERENCE ROLES AND PRIORITY
1. Reference image 1 is the locked continuity reference for the evening living room, warm atmosphere, gray-beige sofa, light rug, black storage chest, oak-effect raised tabletop, table proportions, and stored beige folded throw. Ignore and remove its bowl and glasses. Do not copy its mechanism if it conflicts with the supplier references.
2. References 2, 3, and 4 are the authoritative product references. Copy their actual lift geometry: flat matte-black stamped-steel linkage arms, their spacing, pivots, silver circular rivet heads/bolts, attachment brackets, and the gas-strut arrangement. Ignore all supplier text, graphics, objects, daytime rooms, and styling.
3. Product identity must remain the same: black rectangular storage chest on black rectangular metal sled legs, thick light oak-effect engineered-wood top with subtle manufactured woodgrain, raised as one closed panel and not unfolded.

COMPOSITION AND CAMERA
- Tight three-quarter close-up of the RIGHT-SIDE lift mechanism, photographed from approximately 50 cm away and 55 cm above the floor, below the raised tabletop, looking almost straight at the linkage from a right-side three-quarter angle.
- 50 mm full-frame equivalent, f/2.8, natural shallow depth of field.
- The lift assembly is the unmistakable hero and occupies most of the square frame, fully readable rather than cropped into abstraction.
- Keep visible: the underside of the raised tabletop across the upper part of frame, the upper rim of the black storage chest across the lower part, and the correct connection points between them.
- In the softly blurred background: only a small corner of the beige folded throw inside the chest and the gray-beige sofa, enough to establish continuity with reference image 1.
- No top-down view, no wide room view, no isolated cutout, no exploded diagram.

MECHANICAL FIDELITY — CRITICAL
- Show ONE real, load-bearing scissor/linkage assembly made from flat matte-black powder-coated steel arms matching the supplier references.
- Show the real pivot pattern, circular rivets/bolts, overlapping flat links, upper bracket fixed under the tabletop, and lower bracket fixed inside the chest.
- Show ONE gas strut integrated exactly like the supplier product: a black cylindrical body and a slender polished chrome piston rod inserted concentrically into it, with physically plausible end mounts. The chrome portion is a thin rod, never a thick silver cylinder.
- All joints must connect logically and bear the raised top. No floating, bent, fused, duplicated, missing, decorative, or impossible pieces.
- Do not add coil springs, cables, hinges unrelated to this mechanism, oversized hydraulic cylinders, extra arms, extra pistons, or fantasy hardware.
- The tabletop is raised but CLOSED as one panel: no second leaf, no split top, no unfolding seam being opened.

MATERIAL REALISM
- Matte black powder-coated steel with fine real microtexture, mild edge wear, tiny normal machining irregularities, and believable screws/rivets.
- Only the piston rod is chrome, with a restrained warm highlight; the black cylinder remains satin-to-matte.
- The tabletop is oak-effect laminated engineered wood, not solid timber: a realistic printed grain layer and subtle edge banding, no exaggerated pores or rustic live edge.
- The chest is matte black manufactured board/metal with realistic joins and slight tonal variation.
- Nothing is pristine or perfectly symmetrical; use subtle real-world tolerances without making the product damaged.
- No glossy advertising metal, no CGI, no 3D-render appearance, no plastic-looking steel, no over-sharpening.

LIGHTING
- Same evening ambience as reference image 1.
- A small 2700 K household lamp is off frame, creating soft warm directional light, gentle natural shadows, a subtle reflection along the chrome rod, and only a subdued sheen on the black steel.
- Realistic smartphone exposure and color, slight optical softness away from the focal plane, restrained contrast, no studio rim light, no dramatic spotlight, no artificial glow.

ABSOLUTE EXCLUSIONS
No text, no labels, no dimensions, no numbers, no arrows, no callouts, no icons, no diagrams, no logo, no brand mark, no watermark. No hand and no person. No food or drink. No bowl, glass, crumbs, or tableware. No extra mechanism. No duplicated hardware.

Interior only. No window showing the outside, no glazed door, no balcony, no terrace, no garden, no street, no landscape, no sky. Any window in frame is fully covered — closed curtain, opaque sheer, interior shutter, lowered blind or frosted glass — and nothing is visible through it. Daylight may enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract or landscape art without any figure. No human or human-like figure in any frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle; kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

## 05-recevoir-depliee.png

Une seule génération, sans relance. Références : images 01 et 03 validées pour le salon, la table, les verres et la boisson, puis `galerie/01.jpg`, `galerie/03.jpg` et `galerie/06.jpg` comme verrou fournisseur.

```text
Use case: compositing
Asset type: square 1254 × 1254 ecommerce product-carousel lifestyle photograph, IMAGE 5, “recevoir des amis”.
Primary request: Create one highly photorealistic evening photograph of the exact same French T2 living room and exact same Estrora lift-top coffee table, now RAISED AND FULLY UNFOLDED as an aperitif table set for four absent guests. The arrangement must look genuinely lived-in and imperfect, never styled like a glossy advertisement. No people.
Input images and roles:
- Image 1: main reference for the exact living room identity and the table in its raised, fully unfolded two-panel configuration. Preserve the same light-gray sofa, cushions, dark throw, light ecru low-pile rug, closed curtains, radiator, off-white walls, small glowing lamp and warm evening atmosphere. Remove Image 1’s laptop, plant, mug, notebook, remote and storage contents from the new tabletop.
- Image 2: reference for the validated ordinary stemmed glasses and validated beverage appearance: slightly translucent red-purple non-alcoholic grape juice at exactly one third of each glass, with exactly one ordinary slightly irregular ice cube per glass. No fruit, no berries, no mint.
- Images 3, 4 and 5: strict supplier PRODUCT LOCK. Preserve the exact table identity and proportions: light slightly gray oak-effect top with fine grain, matte-black solid storage box without handle or drawer, two inset black metal U-frame legs, black lift mechanism, small gold/brass hinges, raised height 61.5 cm, fully unfolded top about 100 × just under 100 cm. Do not copy supplier rooms, props, writing, graphics or daylight.
Scene/backdrop: the same living room as Images 1 and 2, at the same warm evening time. Closed opaque curtains with nothing visible outside; same sofa, dark throw, ecru rug, radiator, artworks and small lamp. No new lamps, no exterior view.
Composition/framing: square photograph from a three-quarter angle, camera slightly elevated at about 1.2 m, viewed from the OPPOSITE SIDE of the table compared with Images 1 and 2 so the framing is distinct. The entire single table and its U-frame legs remain readable and occupy 55–65% of the image width, with the sofa behind it. The raised unfolded top is clearly two connected oak panels, nearly square, with small gold hinges visible. The storage chest is completely hidden below the unfolded top. Place one round beige fabric pouf at the free end of the table, clearly positioned as the fourth seat.
Four-place glass layout — critical: exactly FOUR matching ordinary, inexpensive clear stemmed glasses, each logically in front of one seat. Exactly THREE glasses form one neat but subtly imperfect row side by side along the tabletop edge nearest the sofa, corresponding to three sofa seats. The FOURTH glass stands alone at the end of the table directly in front of the round beige pouf. No glass in the middle of the table, no face-to-face pair, no fifth glass. Every glass contains the same slightly translucent red-purple NON-ALCOHOLIC grape juice at exactly one third of the bowl height, with a flat calm surface and exactly ONE slightly irregular ice cube floating in it. Subtle realistic condensation and warm lamp reflections only. No fruit, berries, mint, garnish, straw, bottle, carafe or alcohol.
Food arrangement: at the center of the unfolded table, one ordinary wooden serving board with a modest, casually arranged selection of plain crackers, a few cherry tomatoes and small cubes of cheese only; no cured meat and no charcuterie. Add exactly one modest ceramic bowl of naturally uneven potato chips and exactly one modest ceramic bowl of green and dark olives. Add exactly FOUR small folded paper napkins, one associated naturally with each place. The board and bowls must leave enough visible oak surface to read the two-panel tabletop.
Natural realism: real-home weekday evening photograph, plausible domestic scale, slightly varied cheese cubes and crackers, a few chips naturally irregular inside their bowl, tomatoes and olives not perfectly spaced, napkin folds not identical, ordinary thick inexpensive glassware, slightly non-perfect ice cubes, subtle wear and wood grain, coherent soft contact shadows. Nothing symmetrical or showroom-perfect, but the four glass positions remain unambiguous.
Cleanliness: absolutely NO crumbs, flakes, spills, droplets, stains or loose food anywhere on the oak tabletop. All chips remain inside their bowl; all crackers, tomatoes and cheese stay on the board; all olives stay in their bowl.
Lighting/mood: warm evening light only from the existing small lamp and existing room lighting, realistic exposure, gentle natural shadows, no fake HDR, no CGI gloss.
Strict product invariants: exactly one table; table fully raised and fully unfolded; two oak panels form a near-square surface; small gold/brass hinges visible; black lift arms plausible beneath; matte-black box and black U-frame legs retain the exact geometry and scale of the references; table is about half the sofa length; no oversized dining table; no visible open storage.
Constraints: exactly four glasses in the required 3+1 placement; each drink one-third full with exactly one ice cube; exactly one beige round pouf; exactly one wooden aperitif board; exactly one chip bowl; exactly one olive bowl; exactly four paper napkins; no crumbs; no alcohol; no charcuterie; no people; no other seating; no exterior; no readable text; no logo; no watermark.
Avoid: glasses grouped in the center, four glasses in one row, glasses opposite each other, missing or extra glass, more than one ice cube per glass, full or half-full drinks, wine-like presentation, wine, rosé, sangria, cocktails, berries, fruit garnish, mint, alcohol bottles, meat, salami, ham, crumbs, scattered chips, spills, perfect geometric food arrangement, luxury crystal, showroom styling, fully folded tabletop, closed low table, visible storage compartments, wrong table color, handles, drawers, wooden legs, black rug, distorted proportions, multiple tables, chairs, people, daylight, invented light sources, plastic CGI appearance.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

### Correction 3 de l'image 3 — jus de raisin réaliste au tiers et plateau propre

Une seule génération corrective, sans relance, à partir de l'image 3 précédente.

```text
Use case: precise-object-edit
Asset type: correction 3 of ecommerce product-carousel image 3.
Primary request: Edit Image 1 with exactly two localized corrections: make the drinks in the two existing stemmed glasses look like ordinary, realistic servings of red-purple grape juice, and remove every chip crumb from the tabletop. Preserve the entire scene otherwise.
Input images:
- Image 1: EDIT TARGET and immutable master. Keep its camera, crop, table, raised-but-not-unfolded state, filled storage compartments and every stored object, bowl of chips, two glasses and their positions, sofa, dark throw, ecru rug, curtains, radiator, artworks, blank upper-right wall, glowing lamp, lighting, shadows and room geometry unchanged.
- Images 2, 3, 4: supplier PRODUCT LOCK. Preserve the exact table geometry, materials, finish, hinges, lift mechanism, storage box and U-frame legs.
Drink correction — critical: keep exactly the same two ordinary supermarket-quality clear stemmed wine-glass-shaped glasses side by side. In each glass, remove all whole berries, fruit pieces and mint completely. Fill each glass to exactly ONE THIRD of its bowl height with a slightly translucent RED-PURPLE NON-ALCOHOLIC GRAPE JUICE. The liquid surface is flat and calm. Put exactly ONE ordinary, slightly irregular ice cube floating in each glass—one cube per glass, no more. Add only subtle realistic condensation/fogging on the outside of each glass and natural reflections from the small warm lamp. The modest one-third serving and single ice cube must make the drink read as everyday fruit juice, never wine. No bottle, carafe, garnish, straw, fruit or mint.
Tabletop cleanup: remove every chip crumb and speck from the entire oak tabletop. Restore clean continuous wood grain where crumbs were. Keep all potato chips inside the ceramic bowl. The chips should look naturally uneven, with at least one visibly irregular chip near the top rather than a perfect uniform stack. Do not move or resize the bowl.
Natural realism: ordinary inexpensive glassware with slight thickness, not fine crystal; non-perfect ice cubes; subtle condensation, not glossy advertising droplets; naturally varied chips; realistic warm reflections and soft contact shadows. The scene should feel photographed in a real home on a weekday evening, never perfectly styled, sterile, overly glossy or CGI.
Strict invariants: do not alter the angle, framing, table scale, compact 100 × 50 cm folded tabletop, 61.5 cm raised height, gold/brass hinges, visible black lift arms, matte-black storage box, U-frame legs, rug, furniture, lighting or the organization of the storage contents. Do not add, remove or move any other object.
Constraints: exactly one generation; exactly two glasses; grape juice at one-third fill in each; exactly one ice cube per glass; no berries; no fruit pieces; no mint; no crumbs anywhere on table; chips remain only in bowl; no alcohol; no bottle; no people; no exterior; no text; no logo; no watermark.
Avoid: full or half-full glasses, multiple ice cubes, fruit garnish, floating berries, mint leaf, wine-like presentation, red wine, rosé, sangria, cocktail styling, perfect crystal glassware, sparkling advertising gloss, crumbs, moving the bowl or glasses, changing storage contents, changing camera or table, adding wall art at upper-right, CGI/plastic appearance.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

### Correction de l'image 3 — verres à pied et mur nu

Une seule génération corrective, sans relance, à partir de l'image 3 précédente.

```text
Use case: precise-object-edit
Asset type: correction of ecommerce product-carousel image 3.
Primary request: Edit Image 1 with exactly two localized changes only: replace the two existing straight water tumblers with exactly two classic stemmed wine-glass-shaped glasses filled with clear sparkling water, and remove the seaside-village framed picture at the upper-right corner. Preserve everything else exactly.
Input images:
- Image 1: EDIT TARGET and immutable master. Keep its camera, crop, table, table state, bowl of chips, crumbs, placement of the two glasses, sofa, dark throw, light ecru rug, curtains, radiator, small glowing lamp, remaining artwork, lighting, shadows, colors and room geometry unchanged.
- Images 2, 3, 4: supplier PRODUCT LOCK. Preserve the exact table geometry, raised-but-not-unfolded state, finish, lift mechanism, box and U-frame legs.
Change 1 — glasses: in the exact current positions beside the chip bowl on the sofa-side edge, replace the two cylindrical tumblers with exactly TWO classic clear wine glasses: traditional rounded wine bowl, slender stem and circular foot. Keep them immediately side by side at the same scale and alignment. Fill both only with transparent, colorless, crystal-clear sparkling water. Show a few small natural carbonation bubbles in the water. The liquid must be completely clear and neutral like water—no red, pink, rosé, amber, yellow, golden, brown or cloudy tint, and nothing that could visually resemble wine or alcohol. No bottle, label or other drink container.
Change 2 — wall: remove only the large framed seaside-village picture partially visible in the upper-right corner. Reconstruct that area as the same plain off-white wall with matching texture, warm illumination and shadow. Do not remove or alter the other existing framed artworks.
Strict invariants: preserve the exact original camera and every pixel-position relationship outside those two edit areas. Keep exactly one table, raised to 61.5 cm but NOT unfolded, compact 100 × 50 cm stacked top, visible black lift arms, matte-black plain storage box, light oak top, gold/brass hinges, black U-frame legs. Keep the ceramic bowl of plain potato chips and all existing crumbs untouched. Keep the original warm evening lighting.
Constraints: exactly one generation; only two edits; exactly two stemmed wine glasses; clear sparkling water only; no alcohol; no bottle; no people; no exterior; no text; no logo; no watermark.
Avoid: changing camera or crop, moving table or bowl, changing chip quantity, moving glasses apart, adding a third glass, tinted liquid, wine-like liquid, champagne flute, cocktail glass, tumbler, goblet without stem, altering furniture, adding or removing other artwork, changing table configuration, CGI/plastic look.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

## 03-chips-canape-levee.png

Une seule génération, sans relance. Références : image 01 validée comme référence du salon et de la table, puis `galerie/01.jpg`, `galerie/03.jpg` et `galerie/06.jpg` comme verrou fournisseur.

```text
Use case: compositing
Asset type: square ecommerce product-carousel lifestyle photograph, image 3.
Primary request: Create a new photorealistic view of the exact same French T2 living room shown in Image 1, but from the television side facing the gray sofa. Show the locked lift-top table raised to sofa-dining height but NOT unfolded, with a simple ceramic bowl of plain potato chips and exactly two straight water tumblers side by side along the sofa-side edge of the tabletop.
Input images:
- Image 1: immutable reference for the room identity, table scale and materials, evening atmosphere, gray sofa, dark throw, ecru rug, closed curtains, radiator, two framed landscapes and glowing small lamp. Do not copy its camera angle or its tabletop/storage objects.
- Images 2, 3, 4: supplier PRODUCT LOCK for exact table geometry, finish, dimensions, lift mechanism, box and legs. Do not copy their original rooms, text, graphics or props.
Scene and camera: same living room as Image 1. Camera is now on the television side, facing the sofa, approximately 80 cm above the floor and slightly shifted to the left. The table stands between camera and sofa and fills 55–65% of the square image width, complete and fully visible including both feet, with a little air around it. The gray sofa is directly behind and may be cropped at both sides. Preserve the same light-gray upholstery, cushions, dark throw, plain large light-ecru low-pile rug, closed opaque linen curtains, white radiator, two framed landscapes, and the existing small lamp switched on. Warm weekday-evening light. No cream armchair, dining table, dining chair or sideboard in the frame.
Exact table state — critical: exactly one table. The top is lifted to 61.5 cm on clearly visible black metal lift arms/gas struts, but it remains FOLDED, NOT UNFOLDED. The tabletop is one compact 100 × 50 cm rectangle because its two equal hinged leaves remain stacked together. It is neither fully closed nor extended into a square. Show the double-layer edge and small gold/brass folding hinges subtly, while the tabletop remains only 50 cm deep. Preserve the matte-black solid rectangular storage box with full plain front, no handle and no drawer; exactly two inset black metal U-frame legs; light subtly gray oak-effect engineered-wood top with fine grain and barely rounded corners. Keep believable proportions.
Tabletop props — only these: along the far edge nearest the sofa, place one simple ceramic bowl about 15 cm wide filled with plain potato chips, plus exactly two straight clear water tumblers about 10 cm high placed immediately side by side next to the bowl and aligned along that same sofa-side edge. Both glasses belong to two people sitting next to each other on the sofa; do not separate them to opposite sides of the table. Clear water only, no stemware. A few natural chip crumbs may be near the bowl. No other object anywhere on or inside the table.
Realism: authentic ordinary French apartment photograph; physically correct contact shadows and glass reflections from the existing small lamp; chips, bowl and glasses at true domestic scale; nothing floating; placement slightly lived-in rather than perfectly staged.
Lighting: evening light from the room's same three existing fixtures only—the small sofa-end lamp, the rattan pendant and the mushroom lamp, even if some fixtures fall outside this new crop. No daylight, exterior glow or invented light source.
Constraints: exactly one generation; one table; lifted but not unfolded; compact 100 × 50 cm top; visible black lift arms; light ecru rug; one chip bowl; exactly two water tumblers side by side on sofa-side edge; no people; no chairs; no other food; no alcohol; no exterior; no text; no logo; no watermark.
Avoid: copying Image 1's front-left angle, fully unfolded square top, fully closed table, oversized tabletop, separated glasses, wine glasses, extra cups, extra props, clutter, black rug, missing lift mechanism, handle, drawer, wooden legs, changed sofa or room, invented lights, wide-angle distortion, CGI/plastic appearance.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

## 02-meme-salon-fermee.png

```text
Use case: precise-object-edit
Asset type: square ecommerce product-carousel lifestyle photograph, corrected closed-state image matching Image 1.
Primary request: Starting from Image 1 as the immutable composition base selected by Raji, preserve the exact camera, square crop, low front-left three-quarter viewpoint, table floor position and scale, light ecru rug, gray sofa, cushions, dark throw, glowing small lamp, closed curtains, radiator, framed artwork, floor, lighting, shadows and color. Change only the table from raised and unfolded to fully closed coffee-table mode, then place the specified realistic everyday objects on it. Do not remake or redesign the room.
Input images:
- Image 1: COMPOSITION MASTER. Preserve every room element and the camera exactly.
- Images 2, 3, 4: supplier PRODUCT LOCK for exact table materials, proportions, construction, hinges and legs. Do not copy their rooms, graphics, text or props.
Closed table state: exactly one table in the identical floor position and orientation. Fold the two oak leaves completely together into one compact rectangular 100 x 50 cm top and lower it fully to 48.5 cm. The black lift arms, gas struts, storage compartments and all stored objects are completely hidden. Preserve the matte-black solid rectangular storage box with full plain front, no handle and no drawer; exactly two inset black metal U-frame legs; light subtly gray oak-effect top with fine grain and barely rounded corners; small gold/brass folding hinges may remain subtly visible at the edge.
Tabletop objects, all modestly sized and naturally arranged: one small unbranded television remote, exactly two plain books stacked with no readable title or logo, one plain ceramic mug resting on one simple coaster, and the same small green houseplant in a simple neutral pot. No other object.
Realism: ordinary affordable objects from a real French T2 living room on a weekday evening; subtle wear, believable scale and natural material texture; no showroom styling; no visible brand.
Invariants: the room background must align with Image 1 for direct before/after overlay. Sofa, cushion seams, throw, lamp, curtain folds, radiator, artwork, rug edges and floor lines must stay fixed. The table remains the dominant subject and all of it, including both U-shaped feet, is visible.
Constraints: exactly one generation; one closed table; closed storage; no people; no chairs; no food anywhere; no plates or cutlery; no alcohol; no exterior; no readable text; no logo; no watermark.
Avoid: moving camera or furniture, changing crop, black rug, raised or split top, visible mechanism or storage, more objects than requested, clutter, brand marks, readable book titles, invented light source, wide-angle distortion, CGI/plastic look.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

## 04-rangement-cache.png

Une seule génération, sans relance. Références : images 01 et 03 validées pour le lieu et la table, puis `galerie/01.jpg`, `galerie/03.jpg` et `galerie/06.jpg` comme verrou fournisseur.

```text
Use case: compositing
Asset type: square ecommerce product-carousel lifestyle photograph, image 4 focused on hidden storage.
Primary request: Create a close photorealistic 45-degree overhead view into the open storage chest of the exact same lift-top coffee table in the same French T2 living room as Images 1 and 2. The tabletop is raised but remains folded, exposing organized everyday objects in the black compartments. The hidden storage is the clear hero.
Input images:
- Image 1: reference for exact room identity, everyday styling and the plain ceramic mug to place on the tabletop.
- Image 2: reference for the same room, the table in the correct raised-but-NOT-unfolded state, evening lighting, gray sofa, dark throw, light ecru rug, closed curtains and glowing small lamp. Do not copy its chips or glasses.
- Images 3, 4, 5: strict supplier PRODUCT LOCK for the table geometry, dimensions, compartment layout, depth, lift mechanism, finish, black box and U-frame legs. Do not copy their rooms, text, graphics or props.
Composition and camera: camera in front of the table and somewhat above it, looking down at approximately 45 degrees, close enough that the OPEN BLACK STORAGE CHEST and its compartments fill 60–70% of the square image. The inside of the chest, not the tabletop, is the central focus and is fully readable. The light-gray sofa and dark throw are only suggested behind with mild natural depth-of-field blur. Keep some light-ecru rug visible around the table. The full table may be tightly cropped at its outer edges if needed, but the black front, compartment walls, visible lift arms and relationship between top and chest must remain clear.
Exact table state: exactly one table. The light-oak top is raised to 61.5 cm on visible black metal lift arms/gas struts but remains FOLDED, NOT UNFOLDED, as a compact 100 × 50 cm stacked top. Preserve the matte-black solid rectangular box with plain front, no handle and no drawer; exactly two inset black metal U-frame legs where visible; light subtly gray oak-effect top with fine grain and barely rounded corners; small gold/brass hinges. The storage depth beneath the top is physically realistic at about 20 cm. Respect the supplier compartment proportions: approximately 42 × 30 cm, 43.5 × 24 cm, and 44.6 cm.
Objects inside the compartments, organized like a tidy but lived-in home, without overflowing:
- one folded beige wool throw blanket;
- exactly two unbranded television remote controls;
- one neatly coiled phone charging cable;
- exactly three or four modest magazines stacked, with no readable titles or logos;
- one ordinary deck of playing cards;
- one plain compact board-game box with no name, text, trademark or logo.
Arrange these across the distinct compartments at true domestic scale. Leave visible areas of the black compartment bottoms and black dividers between objects so the capacity and structure remain obvious. Nothing protrudes above the chest walls.
Tabletop: only one plain ceramic mug matching the mug from Image 1, modestly sized. Absolutely nothing else on the raised folded top. No chips, no glasses, no plant, no laptop, no notebook, no remote on top.
Scene: same gray sofa, dark throw, light-ecru low-pile rug, closed opaque curtains, small existing lamp switched on, warm evening atmosphere. No village/seaside picture on the upper-right wall. No exterior visible.
Lighting: plausible warm evening light from the same room fixtures only, with coherent soft shadows inside the compartments and enough detail retained in black surfaces. No invented lamp or daylight.
Style: authentic product/interior photography in an ordinary furnished French apartment; realistic fabric, paper, plastic and cable textures; subtle wear; not a catalog CGI render.
Constraints: exactly one generation; storage chest fills 60–70% of image; 45-degree overhead view; raised but not unfolded top; visible black lift arms; specified objects only; black bottoms visible; one mug only on top; no people; no food; no alcohol; no exterior; no readable text; no logo; no watermark.
Avoid: room-wide shot, eye-level angle, closed chest, fully unfolded square top, overflowing storage, objects covering every black surface, duplicated objects, more than two remotes, loose tangled cable, readable magazine covers, branded game box, chips, water or wine glasses, plant or laptop, black rug, handle, drawer, wooden legs, distorted proportions, invented light, fake HDR, plastic CGI appearance.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

### Correction 2 de l'image 3 — coffre rempli et jus de fruits rouges

Une seule génération corrective, sans relance, à partir de l'image 3 précédente et de l'image 4 validée.

```text
Use case: precise-object-edit
Asset type: correction 2 of ecommerce product-carousel image 3.
Primary request: Edit Image 1 with exactly two changes: fill its currently empty open storage compartments with the same organized everyday belongings shown in Image 2, and change the clear water in its two existing stemmed glasses into an unmistakably non-alcoholic red-berry fruit juice garnished with ice, berries and mint. Preserve everything else in Image 1 exactly.
Input images:
- Image 1: EDIT TARGET and immutable master. Keep its camera, crop, table, raised-but-not-unfolded state, bowl of potato chips, crumbs, two stemmed glasses and their positions, sofa, dark throw, light ecru rug, curtains, radiator, existing artworks, plain upper-right wall, glowing lamp, lighting, shadows, colors and room geometry unchanged.
- Image 2: supporting reference for the exact household items and their tidy arrangement inside the compartments: folded beige wool throw, two remotes, coiled charging cable, stacked magazines, deck of cards and checker-pattern board-game box. Transfer these belongings into Image 1's storage chest while preserving Image 1's viewpoint.
- Images 3, 4, 5: supplier PRODUCT LOCK. Preserve the table geometry, dimensions, raised-but-not-unfolded configuration, lift mechanism, black box, compartment structure, finish and U-frame legs.
Change 1 — fill the open chest: place the same belongings as Image 2 inside Image 1's black compartments, arranged in the same tidy, lived-in way: one folded beige wool throw; exactly two unbranded black remote controls; one neatly coiled light charging cable; exactly three or four magazines stacked with no readable text; one deck of playing cards; one compact wooden game box with a checkerboard pattern and no logo or readable name. Keep the objects below the chest rim, preserve visible black compartment bottoms and dividers between them, and do not hide the black lift arms.
Change 2 — beverages: keep the exact two classic stemmed wine-glass-shaped glasses side by side in their existing positions next to the chip bowl, but replace only their clear water. Each glass contains a translucent red-purple NON-ALCOHOLIC mixed red-berry fruit juice, like blackcurrant and red-grape juice. Make it visually unmistakable as a fresh fruit mocktail, NOT wine: include two or three clearly visible angular ice cubes, several visible whole berries inside each glass (blueberries and small raspberries), and one fresh green mint leaf in each glass. The color is rich red-purple but slightly translucent around the ice. No foam, no wine-like clarity, no bottle, no carafe, no alcohol packaging.
Strict invariants: keep the exact original angle, framing, table scale, tabletop, compact 100 × 50 cm folded top, 61.5 cm raised height, gold/brass hinges, visible black lift arms, matte-black plain box, U-frame legs, chip bowl, chips, crumbs, glass shapes, glass placement and warm evening illumination. Do not change or add anything else.
Realism: true domestic scale; realistic refraction through glass and ice; natural condensation; berries partially submerged; fresh mint leaves clearly visible; storage items cast coherent shadows inside the chest; no floating objects.
Constraints: exactly one generation; only the storage contents and beverage contents change; exactly two stemmed glasses; both drinks visibly non-alcoholic berry juice; ice plus berries plus mint in each glass; no wine appearance; no bottle; one chip bowl unchanged; no people; no exterior; no text; no logo; no watermark.
Avoid: plain red liquid without garnish, transparent wine-like red liquid, red wine, rosé, sangria, alcohol bottle, cork, label, champagne, missing ice, missing fruit, missing mint, third glass, moving glasses, changing chip bowl, altering table or camera, overflowing storage, different objects from Image 2, hiding lift mechanism, adding wall art at upper-right, CGI/plastic appearance.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

## 05-repas-tele-vue-canape.png — image 5 remplacée

Une seule génération, sans relance. Références : vue réelle large du salon pour le mur opposé, image 03 validée pour la table et le tapis, puis `galerie/01.jpg`, `galerie/03.jpg` et `galerie/06.jpg` comme verrou fournisseur.

```text
Use case: compositing
Asset type: square 1254 × 1254 ecommerce product-carousel lifestyle photograph, replacement IMAGE 5, “weekday dinner in front of the TV”.
Primary request: Create an exceptionally realistic first-person smartphone photograph of what a person sees while seated on the gray sofa in this exact French T2 living room, about to continue an ordinary weekday dinner at the raised coffee table while facing the opposite sage-green wall and a switched-off television. No person, body part, hand or leg is visible; only the subtle seated viewpoint communicates the presence of the viewer. It must feel like a genuine imperfect phone photo taken in a real occupied apartment, never an advertising render.
Input images and roles:
- Image 1: MAIN ROOM REFERENCE for the opposite wall of the same real living room. Preserve its sage-green wall, dark low wooden sideboard with metal handles, laminate flooring, skirting boards, mushroom lamp and vase with red berries. Reframe from the sofa toward this wall. Remove the dining table and chairs, the original small black coffee table, all windows and the PAP watermark. Add the specified television on the sideboard.
- Image 2: validated reference for the exact Estrora table in this living room and its raised-but-NOT-unfolded state, light-gray oak top, matte-black box, black mechanism, gold hinge, warm evening lighting and ecru rug. Do not copy its chips, glasses or storage contents.
- Images 3, 4 and 5: strict supplier PRODUCT LOCK only. Preserve the table’s true geometry and scale: one compact 100 × 50 cm panel, raised to 61.5 cm, light slightly gray oak-effect fine-grain top with barely rounded corners, small gold/brass hinges, matte-black solid box without handle or drawer, two inset black metal U-frame legs and plausible black lift arms. Never copy supplier rooms, text, graphics, props or daylight.
Viewpoint and framing: subjective seated-eye view from the center-right portion of the gray sofa, eye height about 105 cm above the floor, gentle downward angle toward the table, equivalent 28–35 mm smartphone lens with no wide-angle distortion. Square crop. The raised tabletop fills approximately the lower half of the frame and sits naturally close in front of the viewer’s knees, but no knees are shown. At the very bottom edge only, include a soft out-of-focus strip of gray sofa seat and one soft out-of-focus corner of a gray cushion, irregularly cropped, to establish the seated position. Focus is on the plate and tabletop; the sideboard and TV are slightly softer, with natural f/2.8-like depth of field.
Room and background: directly ahead is the sage-green wall from Image 1. Against it stands the same dark low wooden sideboard with its metal handles. On the sideboard sits exactly one unbranded 43-inch flat-screen television, switched OFF: completely blank black screen with only subtle soft reflections of the warm room lamps, no image, text, logo, interface, standby light or readable mark. Keep the existing mushroom lamp switched on and the existing vase of red berries on the sideboard. Include the real lamp cable descending casually behind or from the sideboard. No window, door, dining table, chair or exterior appears anywhere in frame.
Table state — critical: exactly one Estrora coffee table, RAISED BUT NOT UNFOLDED, matching Image 2. The top remains one compact rectangular 100 × 50 cm stacked panel, never opened into a square and never doubled. Height 61.5 cm. The near oak edge is clearly visible and one small gold/brass hinge is visible on the LEFT side. Preserve the correct black lift mechanism, matte-black box and U-frame legs only where naturally visible below the tabletop. The light-ecru rug from the validated carousel images remains beneath it.
Weekday meal — critical placement: all meal items sit in a close, practical cluster directly in front of the single sofa seat, on the near half of the tabletop; nothing is placed along the far edge. Include exactly:
- one ordinary deep white ceramic pasta plate containing a normal portion of pasta with matte homemade tomato sauce, already eaten by several bites so the portion is visibly incomplete and naturally disturbed;
- exactly one ordinary metal fork resting diagonally inside the plate, its handle naturally angled toward the viewer;
- a small believable smear of tomato sauce on one part of the plate rim;
- exactly one plain straight-sided everyday water glass, half full of clear water;
- exactly one lightly crumpled white paper napkin;
- exactly one plain black unbranded TV remote lying beside them, buttons visible but no readable branding.
Food realism and cleanliness: pasta strands/shapes and sauce look homemade and matte, not glossy; uneven placement from eating; no basil, parsley, cheese garnish or decorative topping; no artificial steam. No loose crumbs, sauce drops, splashes, stains or food anywhere on the tabletop outside the plate. The water glass has ordinary thickness and subtle room reflections, not luxury crystal.
Lighting: only the actual living-room sources—warm mushroom lamp on the sideboard, small sofa-end lamp off-frame right, and rattan pendant off-frame above. Mixed soft 2700 K evening light with believable shadow directions. Warm white balance but not orange; dark areas retain slight natural phone-camera noise instead of polished HDR.
Smartphone realism: authentic handheld phone-photo perspective, very slight non-perfect leveling and micro-composition, mild evening grain, modest dynamic range, gentle lens softness toward corners, believable material wear and fabric folds, not over-sharpened. The table and dinner are clear but not clinically perfect. Include one natural crease in the blurred sofa fabric and the faint lamp reflection in the black TV screen.
Strict constraints: one table only; raised but not unfolded; one plate only; one fork only; one water glass only; one crumpled paper napkin only; one remote only; TV off and blank; same living room; same sage wall and dark sideboard; no people or body parts; no window; no exterior; no dining furniture; no alcohol; no meat; no brand; no readable text; no logo; no watermark.
Avoid: third-person room shot, camera standing above the table, visible person, hands, feet or knees, staged catalog composition, fully unfolded table, closed low table, square tabletop, oversized dining table, multiple tables, food placed at far edge, untouched perfect meal, decorative basil, shiny sauce, fake steam, loose crumbs, spills, wine glass, bottle, beer, charcuterie, television turned on, screen content, UI, logos, daylight, window, PAP watermark, studio lighting, orange color cast, perfect symmetry, HDR, hyper-sharp product render, CGI, plastic surfaces.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

### Correction de l'image 5 — photo de vente, cola, chips et coffre rangé

Une seule génération corrective, sans relance, à partir de l'image 5 précédente et de l'image 4 validée.

```text
Use case: precise-object-edit
Asset type: correction of square ecommerce product-carousel IMAGE 5, a clean desirable sales photograph.
Primary request: Edit Image 1 once. Keep its convincing seated point of view and same living room, but turn the scene from a messy eaten dinner into a clean, realistic and desirable product-use photograph. Make exactly these changes: remove the pasta plate, fork and crumpled napkin; replace the water with a brandless glass of cola with two ice cubes; add one bowl of chips beside it on the sofa side; neatly fill the visible storage chest with the specified belongings from Image 2; and shift the framing slightly so the television and table sit a little LEFT of center rather than perfectly centered.
Input images and roles:
- Image 1: EDIT TARGET and composition master. Preserve its first-person seated viewpoint from the gray sofa, blurred sofa edge and cushion at the bottom, eye height, gentle downward angle, sage-green wall, dark wooden sideboard with metal handles, switched-off black television with soft lamp reflections, vase of red berries, mushroom lamp and cable, warm evening lighting, ecru rug, exact raised-but-not-unfolded table, black lift mechanism, U-frame legs and all room geometry unless explicitly changed below.
- Image 2: STORAGE CONTENT REFERENCE. Transfer the same real-looking folded beige throw, modest magazines, wooden checker-pattern game box and two ordinary black remote controls into Image 1’s visible black storage chest. Use this image only for those objects and their tidy scale and materials.
- Images 3 and 4: strict supplier PRODUCT LOCK. Preserve the exact table geometry, compact 100 × 50 cm folded top raised to 61.5 cm, light slightly gray oak-effect top, small gold/brass hinges, matte-black box without handle or drawer, black lift arms and black metal U-frame legs. Do not copy supplier rooms, props, graphics or text.
Tabletop cleanup — critical: completely remove the white pasta plate, every piece of pasta, every trace and smear of tomato sauce, the metal fork and the crumpled paper napkin from Image 1. Restore clean, continuous light-oak wood grain and natural warm reflections beneath them. The tabletop must be pristine yet natural: no crumbs, no stains, no spills, no loose food, no napkin and no cutlery anywhere.
New serving — critical: on the near half of the tabletop, clearly on the SOFA SIDE and within easy reach of the seated viewer, place exactly:
- ONE ordinary straight-sided unbranded drinking glass containing realistic dark-brown carbonated COLA, about half to two-thirds full, with warm translucent brown highlights at the edges, exactly TWO ordinary slightly irregular ice cubes, small natural carbonation bubbles and exactly ONE subtle condensation droplet on the outside. No logo, lettering, bottle, can, straw, lemon or garnish.
- ONE modest matte ceramic bowl filled with naturally irregular potato chips, placed beside the cola glass. All chips stay inside the bowl; no chip or crumb lies on the tabletop.
- Keep exactly ONE existing plain black unbranded TV remote, but straighten it neatly beside the glass and bowl, parallel to a nearby table edge. No second tabletop remote.
Storage chest — critical: fill the currently empty visible black chest below the raised top in a clean organized way inspired by Image 2. Include exactly one folded beige knitted throw, a small stack of three or four modest magazines with no readable titles, one compact wooden box with a checkerboard pattern and no text or logo, and exactly two ordinary black remote controls. Distribute them naturally across the compartments, below the rim; keep black compartment bottoms, black dividers and lift arms partially visible. Nothing overflows, protrudes or looks staged in perfect symmetry. Do not add a cable, playing cards or any other storage object.
Composition correction: preserve the seated sofa point of view and square format, but reframe very slightly toward the viewer’s RIGHT so the television, sideboard and table become subtly LEFT OF CENTER. The adjustment should be small and natural, like the phone was moved a few centimeters; do not create a new angle, crop out the table, enlarge the TV, or distort perspective. Retain the soft blurred gray sofa foreground along the bottom.
Sales-photo realism: clean and desirable but unmistakably real. Preserve the authentic warm 2700 K domestic evening light, subtle phone-camera grain, modest dynamic range, real wood grain, ordinary glass thickness, slightly imperfect ice, natural chips and coherent soft shadows. No glossy beverage-ad styling, sterile showroom perfection, CGI or over-sharpening.
Strict invariants: change only the tabletop items, storage contents and slight framing offset. Keep the same room, TV off and blank, wall, sideboard, lamp, vase, cable, rug, table state and product geometry. Exactly one table; top raised but NOT unfolded; exactly one cola glass with exactly two ice cubes; exactly one chip bowl; exactly one tabletop remote; exactly two remotes in storage; no pasta; no plate; no fork; no napkin; no crumbs; no people or body parts; no window; no exterior; no dining furniture; no alcohol; no readable text; no logo; no watermark.
Avoid: customer-review messiness, dirty plate, pasta, tomato sauce, fork, cutlery, napkin, crumbs, chips outside bowl, water instead of cola, black liquid without translucent brown edges, beer, alcohol, cola bottle or can, branded glass, logo, straw, lemon, more or fewer than two ice cubes, wet tabletop, overflowing storage, random clutter, cable, playing cards, hidden compartments, changed table shape, unfolded square top, closed low table, centered symmetrical composition, television turned on, screen content, daylight, HDR, studio lighting, orange cast, CGI, plastic surfaces.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

## 06-dimensions-levee.png

Une seule génération, sans relance. Références : images 03 et 04 validées pour le salon, la table et le coffre, puis `galerie/01.jpg` et `galerie/03.jpg` comme verrou fournisseur.

```text
Use case: compositing
Asset type: square 1254 × 1254 ecommerce product-carousel dimensional lifestyle photograph, IMAGE 6.
Primary request: Create one exceptionally photorealistic evening sales photograph showing the exact Estrora coffee table in the same validated living room, fully visible, centered, RAISED but NOT UNFOLDED, with its open storage chest neatly filled and its empty tabletop annotated with exactly three accurate dimension callouts: “100 cm”, “50 cm”, and “61,5 cm”. The photo must answer how much floor space the table needs and how high the raised top reaches while remaining a believable real-home photograph.
Input images and roles:
- Image 1: ROOM, ANGLE AND TABLE-STATE REFERENCE. Preserve the same gray sofa, dark throw, light-ecru low-pile rug, closed opaque curtains, radiator, off-white walls, small glowing lamp and warm evening atmosphere. Use the raised-but-not-unfolded table state, but remove its chip bowl, glasses and every other tabletop object.
- Image 2: STORAGE CONTENT REFERENCE. Reproduce the same tidy, realistic contents and true domestic scale: one folded beige knitted throw, a small stack of three or four modest magazines, exactly two ordinary black remote controls, one neatly coiled charging cable, one deck of playing cards, and one compact wooden checker-pattern game box. No readable cover text or logos.
- Images 3 and 4: strict supplier PRODUCT LOCK. Preserve exact product geometry and dimensions: compact 100 × 50 cm folded tabletop raised to 61.5 cm, light slightly gray oak-effect fine-grain top with barely rounded corners, small gold/brass hinges, matte-black solid storage box with no handle and no drawer, black lift arms, and exactly two inset black metal U-frame legs. Do not copy supplier rooms, props, white background, writing, arrows or graphics.
Camera and composition: front-facing three-quarter-neutral product view from the side opposite the sofa, camera height approximately 110 cm, gentle 10–15 degree downward angle, equivalent 35 mm lens with no wide-angle distortion. The entire single table, including both U-frame legs, fits comfortably in the square frame and occupies 65–75% of image width. Center the table while leaving clean breathing room on all sides for the three dimension lines. The sofa remains behind the table as room context. No cropping of feet, tabletop corners, arrows or labels.
Table state — critical: the tabletop is RAISED to 61.5 cm but remains FOLDED and NOT UNFOLDED: one compact 100 × 50 cm rectangular top, never a square and never doubled. Black lift arms are visible and mechanically plausible. The open black storage chest below is clearly readable.
Storage — critical: organize the exact belongings from Image 2 inside the black compartments: folded beige knitted throw; three or four magazines; exactly two black remotes; one neatly coiled charging cable; one deck of playing cards; one compact checker-pattern wooden game box. All objects remain below the chest rim. Leave visible areas of black compartment bottoms, dividers and lift arms. Nothing overflows, floats, duplicates or looks crammed.
Tabletop: absolutely EMPTY and clean so dimensions read immediately. No drink, bowl, mug, plant, laptop, remote, food, crumbs or decoration on the oak top.
Dimension graphics — render exactly and only these three callouts:
1. Text exactly “100 cm” once. A thin dimension line runs horizontally in perspective along the full FRONT EDGE of the raised tabletop, from its left front corner to its right front corner.
2. Text exactly “50 cm” once. A thin dimension line runs in correct perspective along the RIGHT SIDE DEPTH of the tabletop, from the right front corner to the right back corner.
3. Text exactly “61,5 cm” once, using a decimal COMMA. A thin VERTICAL dimension line stands to the LEFT of the table from the floor level up to the top surface of the raised tabletop.
Each line is 2–3 pixels visually at 1254 px and terminates with small perpendicular end ticks, not arrowheads. Align every line precisely with the real table edge or height in perspective; do not let lines cross the table or stored objects.
Typography and graphic style: labels in a clear editorial serif with pronounced serifs, similar in spirit to Young Serif, regular weight, approximately 5% of image height, perfectly legible on mobile. No box, badge, shadow, outline or background behind text. Use ink-brown #3B2A20 where the photograph is light; switch only a segment or label to warm off-white #F3EEE6 if it lies over a dark zone. The callouts should feel carefully typeset over a real photograph, not like supplier graphics.
Exact text lock: The only text anywhere in the image must be these exact strings, each exactly once and with identical spelling and spacing:
“100 cm”
“50 cm”
“61,5 cm”
Do not omit, duplicate, translate or alter them. Do not render “61.5 cm”, “100cm”, “50cm”, “61,5cm”, “approx.”, “environ”, diameter symbols, extra numbers, captions, titles or any other characters.
Lighting and realism: only the existing living-room lamps provide light: warm 2700 K small sofa lamp plus existing room illumination, with coherent soft shadows under the table. Preserve realistic evening exposure, subtle phone-camera grain, modest dynamic range, real oak grain, knitted fibers, paper edges, cable texture, rug weave, matte painted metal and mild signs of ordinary use. Clean and desirable, but never perfectly symmetrical, overly glossy, saturated, HDR, CGI or plastic.
Strict constraints: exactly one table; same salon; table fully visible and centered; raised but not unfolded; storage open and well filled; tabletop completely empty; exactly three dimension lines; exactly three text labels; values only 100 cm, 50 cm, 61,5 cm; no other text; no people; no body parts; no exterior; no dining table; no chair; no alcohol; no logo; no watermark.
Avoid: fully unfolded square top, closed low table, empty storage, overflowing clutter, tabletop props, cropped legs, distorted perspective, wrong measurements, decimal point, missing comma, extra dimensions, extra text, thick arrows, arrowheads, bright orange supplier lines, technical white-background infographic, floating labels, unreadable typography, window view, daylight, invented light source, studio lighting, hard shadows, fake HDR, glossy CGI, plastic wood or fabric.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No logo, no watermark. No text other than the exact three dimension labels specified above.
```

## 07-dimensions-fermee.png

Une seule génération, sans relance. Références : image 06 validée comme verrou de composition et de graphisme, image 02 validée pour la table fermée et les objets, puis `galerie/01.jpg` et `galerie/03.jpg` comme verrou fournisseur.

```text
Use case: precise-object-edit
Asset type: square 1254 × 1254 ecommerce product-carousel dimensional lifestyle photograph, IMAGE 7.
Primary request: Transform Image 1 into the matching “table closed” companion image. Preserve the exact same living room, camera position, lens, crop, lighting, table position, product identity, 100 cm and 50 cm dimension-line layout and photographic realism. Change only the table state, the height measurement, the visibility of the storage/mechanism, and the specified small tabletop objects. The result must crossfade naturally with Image 1 and make the tabletop visibly descend from raised height to normal coffee-table height.
Input images and roles:
- Image 1: EDIT TARGET and immutable composition master. Keep the exact square framing, camera height, 35 mm perspective, sofa, dark throw, ecru rug, closed curtains, radiator, off-white walls, small glowing lamp, warm evening lighting, shadows, table footprint, U-frame legs, graphic colors, serif typography and placement of the “100 cm” and “50 cm” callouts. Do not modify this source file; create a new image.
- Image 2: validated CLOSED-TABLE and tabletop-prop reference. Use its lowered flat tabletop, invisible lift arms and closed storage chest, plus one small potted plant, exactly two stacked books, one mug on a coaster and one straight remote control. Preserve Image 1’s room composition rather than Image 2’s crop.
- Images 3 and 4: strict supplier PRODUCT LOCK. Preserve the exact table geometry and dimensions: closed size 100 × 50 × 48.5 cm, light slightly gray oak-effect fine-grain top with barely rounded corners, small gold/brass hinges, matte-black solid box without handle or drawer, and exactly two inset black metal U-frame legs. Do not copy supplier rooms, props, text, graphics or daylight.
Table transformation — critical: LOWER the existing tabletop until it lies flat and closed directly on top of the matte-black storage box at exactly 48.5 cm above the floor. The storage chest is completely closed and invisible inside. Remove every visible black lift arm, gas strut, compartment, blanket, magazine, cable, playing card, game box and stored remote. The table remains one compact 100 × 50 cm rectangular coffee table, folded and not unfolded. Keep the same floor position and orientation as Image 1.
Tabletop objects — critical: place exactly four small, tidy everyday elements on the BACK HALF of the closed tabletop, on the SOFA SIDE, leaving the entire front edge and both dimension lines unobstructed:
- exactly ONE modest living green plant in a plain off-white ceramic pot;
- exactly TWO ordinary closed books stacked neatly, with muted unbranded covers and no readable text;
- exactly ONE plain off-white ceramic mug resting on exactly ONE round cork coaster;
- exactly ONE plain black unbranded television remote placed straight and orderly.
Use natural domestic scale. Keep generous visible oak surface between objects. Nothing overlaps a dimension line. No other object, food, crumbs, drink bottle, loose paper or decoration on the tabletop.
Dimension graphics — preserve and update exactly:
1. Keep text exactly “100 cm” once, in the same position and style as Image 1, with its thin horizontal in-perspective line along the full FRONT EDGE of the tabletop.
2. Keep text exactly “50 cm” once, in the same position and style as Image 1, with its thin in-perspective line along the RIGHT SIDE DEPTH of the tabletop.
3. Completely REMOVE the old “61,5 cm” label and its vertical line. Replace them with text exactly “48,5 cm” once, using a decimal COMMA. Its thin VERTICAL line stands to the LEFT of the table from floor level only up to the top surface of the CLOSED tabletop. This 48.5 cm line must be visibly and substantially SHORTER than the 61.5 cm line in Image 1, with its top tick aligned to the lower closed top.
Each line is visually 2–3 pixels at 1254 px and ends with small perpendicular end ticks, never arrowheads. Align all three lines precisely with the real table edges and height.
Typography and graphic lock: match Image 1 exactly—clear editorial serif with pronounced serifs, Young Serif-like, regular weight, approximately 5% of image height, ink-brown #3B2A20 on light areas, no box, badge, outline, shadow or background.
Exact text lock: The only text anywhere in the output must be these exact three strings, each exactly once:
“100 cm”
“50 cm”
“48,5 cm”
Do not retain “61,5 cm”. Do not render “48.5 cm”, “100cm”, “50cm”, “48,5cm”, “approx.”, “environ”, a diameter symbol, titles, captions, book text or any extra characters.
Matched composition and realism: preserve Image 1’s front-facing view from the side opposite the sofa, camera around 110 cm high with gentle 10–15 degree downward angle, equivalent 35 mm lens, table centered at the same scale with all feet visible. Preserve only actual 2700 K living-room light, coherent soft floor shadows, subtle evening phone-camera grain, modest dynamic range, realistic oak grain, ceramic, paper, cork, foliage, rug weave and matte painted metal. Clean, desirable and real, not overly polished.
Strict invariants: only table state, storage/mechanism visibility, height callout and specified tabletop objects change. Exactly one table; closed and lowered; storage invisible; lift arms invisible; exactly one plant; exactly two books; exactly one mug; exactly one coaster; exactly one remote; exactly three dimension lines; labels only 100 cm, 50 cm, 48,5 cm; no people; no body parts; no exterior; no dining furniture; no alcohol; no logo; no watermark.
Avoid: raised top, open chest, visible storage contents, visible lift arms, unfolded square top, wrong height, old 61,5 cm text, vertical line as tall as Image 1, missing comma, extra dimensions, extra text, overlapping props and arrows, objects on front edge, oversized plant or books, readable book titles, crooked remote, empty tabletop, thick arrows, arrowheads, orange supplier graphics, technical white-background infographic, distorted perspective, window view, daylight, invented light source, hard studio shadow, HDR, glossy CGI, plastic wood, perfectly sterile surfaces.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No logo, no watermark. No text other than the exact three dimension labels specified above.
```

## 08-matiere-gros-plan.png

Une seule génération, sans relance. Références : image 07 validée pour le salon, la table fermée, la lumière, la tasse et le dessous-de-verre, puis `galerie/01.jpg`, `galerie/03.jpg` et `galerie/05.jpg` comme verrou fournisseur et construction.

```text
Use case: compositing
Asset type: square 1254 × 1254 ecommerce product-carousel macro material photograph, IMAGE 8.
Primary request: Create one exceptionally realistic, clean sales photograph in a soft macro close-up of the FRONT-LEFT CORNER of the exact Estrora coffee table, CLOSED and lowered, in the same living room at night. The image must honestly reveal the real engineered-wood oak décor panel and powder-coated metal construction without implying solid wood or luxury materials. No text anywhere.
Input images and roles:
- Image 1: validated SAME ROOM, CLOSED TABLE, finish, evening-light and mug reference. Preserve the same gray sofa, light-ecru rug, 2700 K warm lamp atmosphere, closed table state, light slightly gray oak-effect top, matte-black chest, black U-frame legs, small gold/brass hinges, plain off-white mug and cork coaster. Ignore and remove all dimension lines, numbers, plant, books and remote; do not alter Image 1 itself.
- Images 2 and 3: strict supplier PRODUCT LOCK for table geometry, true proportions, light oak-effect panel, matte-black box, small brass hinges, U-frame legs and lift-top construction. Do not copy supplier rooms, props, text, white background, arrows or graphics.
- Image 4: supporting construction reference for the black powder-coated U-frame leg, lift-table edge relationship and metal details only. Do not copy its inset graphics, labels, text, room or props.
Composition and camera: intimate soft-macro photograph from about 60 cm away, camera at approximately the tabletop height of 50 cm above the floor, aimed at the table’s FRONT-LEFT CORNER with a very slight downward angle. Equivalent 50–70 mm lens, f/2.8-style shallow depth of field without distortion. The front-left corner assembly is the sharp focal plane and dominates the frame. Square crop.
Required visible material stack, clearly readable from top to bottom:
1. the TOP SURFACE of the closed tabletop: light, slightly gray oak-effect ENGINEERED-WOOD PANEL with a fine, regular printed décor grain and matte touch;
2. the FRONT AND LEFT EDGE BANDING: slightly rounded edge, same oak décor, honest thin manufactured edge treatment, with no solid end-grain and no illusion of a thick solid-oak slab;
3. exactly ONE small functional gold/brass-colored hinge at the front-left edge, realistic stamped metal, tiny screw heads and mild ordinary manufacturing variation—not polished jewelry;
4. the MATTE-BLACK STORAGE BOX directly under the closed top, solid plain face with no handle or drawer, showing a very subtle painted texture;
5. the FRONT-LEFT BLACK METAL U-FRAME LEG descending from the box, including its squared welded corner and believable powder-coated finish with faint microtexture and a discreet real weld seam.
Material truth — critical: the tabletop is engineered wood / particle-board or MDF-type panel with an applied printed oak décor and edge banding. Show regular printed grain, subtle repetition and a consistent panel surface. No deep pores, no carved grain, no dramatic cathedral grain, no natural cracks, no sapwood, no end grain, no deep knots and no exposed solid timber fibers. It must look good and durable but never like solid wood.
Metal truth: black steel frame and box with matte powder coating, slight fine orange-peel microtexture where light grazes it, realistic straight seams and one understated weld at the U-leg corner. No chrome. No brass anywhere except the single hinge. No mirror-like highlights.
Foreground prop: keep only the plain off-white ceramic mug on its round cork coaster from Image 1, positioned at the far edge of the tabletop near the boundary of the frame and softly OUT OF FOCUS. It is a scale cue, not the subject. No plant, books, remote or any other tabletop object.
Background: same living room, but reduced to soft natural bokeh: a recognizable patch of light-ecru rug below and gray sofa behind. No window, curtain opening, exterior, people or extra furniture. Do not use circular artificial blur rings; depth transitions must look optical and gradual.
Lighting: one actual living-room lamp off-frame to the LEFT provides warm 2700 K raking light across the tabletop edge, hinge, black box and metal leg, revealing fine grain and subtle paint relief. Coherent soft shadows only; no studio softbox, rim light, spotlight or invented source.
Photographic realism: true evening photo with gentle sensor grain, modest dynamic range, subtle corner softness, ordinary manufacturing tolerances, believable screw alignment, tiny nearly invisible dust level, matte reflections and no over-retouching. Clean product-sales quality, not messy, but still physically real.
Strict constraints: exactly one closed table detail; front-left corner; top surface, edge banding, exactly one brass hinge, matte-black box and black U-frame welded leg all visible; one blurred mug on one cork coaster at frame edge; same salon; no other props; no people; no exterior; no readable text; no numbers; no dimension lines; no logo; no watermark.
Avoid: solid-oak appearance, live edge, end grain, dramatic knots, deep natural pores, luxurious hardwood, veneer peeling, damaged edge, rough unfinished chipboard, exposed particle core, glossy laminate, plastic wood, shiny chrome, brass leg, multiple hinges as focal points, invisible hinge, rounded wooden legs, missing black storage box, missing welded U-frame leg, fully open or raised table, macro of unrelated object, perfectly smooth CGI, 3D render, saturated colors, fake HDR, heavy artificial bokeh circles, studio lighting, text, arrows, measurement labels.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

## 10-petit-dejeuner-matin.png

Une seule génération, sans relance. Références : image 03 validée comme verrou du salon et de la table levée non dépliée, image 04 validée pour les objets rangés dans le coffre, puis `galerie/01.jpg` et `galerie/06.jpg` comme verrou fournisseur.

```text
Use case: precise-object-edit
Asset type: square 1254 × 1254 px ecommerce product-carousel lifestyle photograph, IMAGE 10 — Sunday breakfast.

PRIMARY REQUEST
Transform reference Image 1 into an exceptionally realistic, clean sales photograph of the exact same French living room and exact same Estrora lift-top coffee table on a quiet Sunday morning. Preserve the room and product identity, but change the evening light to natural morning daylight and replace all existing food and drinks with the exact breakfast arrangement below. The table remains RAISED to 61.5 cm and absolutely NOT UNFOLDED: one compact 100 × 50 cm tabletop panel only. No people and no text.

INPUT IMAGES AND ROLES
- Image 1: EDIT TARGET and immutable continuity master. Preserve its exact gray sofa, cushions, dark throw, light ecru rug, radiator, off-white walls, closed pale curtains, framed art, room proportions, table position, light oak-effect tabletop, matte-black storage chest, black U-frame legs, small gold/brass hinges, black lift arms, and raised single-panel state. Remove its chip bowl and both stemmed glasses completely. Turn its visible lamp fully OFF.
- Image 2: validated storage-content reference only. Keep the open storage beneath the raised top neatly filled with the same ordinary objects: folded beige throw, two black remote controls, coiled white cable, modest magazines, deck of playing cards, and small wooden game box. Ignore Image 2’s mug, crop, camera angle, evening light and tabletop styling.
- Images 3 and 4: strict supplier PRODUCT LOCK for the true table geometry, proportions, light oak-effect engineered-wood top, matte-black plain storage box without handle or drawer, black metal U-frame legs, gold/brass hinges, and lift mechanism. Do not copy their rooms, daylight views, laptops, food, text, graphics or props.

SCENE AND MORNING LIGHT
- Same living room as Image 1, now photographed on Sunday morning.
- Every artificial lamp is switched OFF; any visible bulb is dark and emits no glow.
- Soft natural daylight enters from the LEFT through fully DRAWN pale linen curtains. The curtains remain closed across the entire window and glow softly from transmitted daylight, but they are opaque enough that absolutely no exterior, sky, building, foliage, silhouette or window reflection can be seen.
- Neutral natural morning light at approximately 5000–5500 K, with long, faint, soft-edged shadows extending gently toward the RIGHT.
- Allow slight believable natural overexposure on the left portion of the oak tabletop nearest the curtains, while retaining material detail elsewhere.
- No warm evening cast, no sunlight beam with a visible outdoor source, no artificial fill light, no studio lighting.

CAMERA AND COMPOSITION
- Square frame, three-quarter view from the side opposite the sofa.
- Camera approximately 1.2 m above the floor with a gentle downward angle, equivalent 35 mm lens, believable smartphone perspective with no wide-angle distortion.
- The full table and both U-frame legs remain readable. The table occupies approximately 55–65% of the image width, with the sofa behind it.
- Keep a clean, natural sales-photo composition, slightly reframed from Image 1 only as needed to meet this camera height and table scale.
- The tabletop is visibly raised at 61.5 cm on black lift arms but remains folded as ONE rectangular panel, never opened into a square and never split into two serving surfaces.
- The storage opening under the raised top remains visible and neatly filled exactly as described from Image 2.

EXACT BREAKFAST ARRANGEMENT — CRITICAL
Place all breakfast items in one shallow, tidy horizontal arrangement along the SOFA-SIDE edge of the raised tabletop, directly in front of two adjacent sofa seats. Nothing is placed face-to-face and the camera-side half of the tabletop remains largely clear.
- Exactly TWO ordinary matte white ceramic coffee cups, side by side, each resting on its own matching white saucer. Both contain fresh dark coffee. Show only the faintest trace of natural steam above each cup, barely visible and never theatrical.
- Exactly TWO simple straight-sided clear drinking glasses of orange juice, side by side immediately next to the two coffee cups. Each glass is filled to exactly TWO THIRDS of its height. The juice is natural muted orange with slight visible pulp, not neon, not transparent soda, and not a glossy advertisement drink.
- Exactly ONE small woven wicker bread basket containing exactly THREE whole golden croissants and exactly TWO whole pains au chocolat. All five pastries are intact, uncut and unbitten. Their shapes and laminated layers are naturally irregular and credible.
- Exactly ONE small plain unbranded jam jar with exactly ONE small spoon resting inside it. No readable label.
- Exactly TWO folded fabric napkins, one for each place, with subtly different natural folds.
- No other food, drink, crockery, cutlery or breakfast object. No plates beyond the two required saucers. No butter, fruit, bread loaf, knife, carafe, bottle or flowers.

CLEANLINESS AND REALISM
- Nothing has been started: no bites, no cuts, no torn pastry, no used napkin, no spoonful removed, no coffee stain and no partially eaten food.
- Absolutely NO crumbs, flakes, sugar, droplets, spills, rings or stains anywhere on the tabletop. All pastries remain inside the basket.
- Authentic real-home materials: delicate flaky pastry layers without artificial shine, matte ceramic with tiny natural glaze variation, slightly thick everyday glassware, subtle orange pulp, woven wicker fibers, linen napkin weave, fine oak-effect printed grain, matte powder-coated black metal, believable contact shadows.
- Natural minor asymmetry and everyday manufacturing tolerances; clean and desirable but not showroom-perfect.
- Very fine photographic sensor grain, modest dynamic range, restrained sharpness, slight natural optical softness away from the focal plane.
- The result must look like a genuine high-quality smartphone photo taken in a real home, never CGI, never 3D, never over-retouched.

PRODUCT INVARIANTS
Exactly one Estrora table; light slightly gray oak-effect engineered-wood top; one raised but non-unfolded 100 × 50 cm panel; height visually 61.5 cm; small gold/brass hinges; matte-black plain storage chest with no handle and no drawer; two black metal U-frame legs; black lift arms visible; open storage neatly filled with the validated objects; realistic scale relative to sofa. Do not change the product color, proportions, construction or position.

ABSOLUTE EXCLUSIONS
No people, hands or body parts. No chair or dining table. No extra cups, glasses, pastries, baskets, jars, spoons or napkins. No stemmed glasses. No alcohol. No food outside the basket. No crumbs. No exterior view or reflection. No saturated colors, orange color cast, HDR, hard studio shadow, glossy advertising food, perfect CGI symmetry, plastic-looking pastry, fake steam plume, 3D render, text, numbers, labels, dimensions, logo or watermark.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

## 10-pied-macro.png — image 10 remplacée

Une seule génération, sans relance. Références : image 07 validée pour le salon et la table fermée, image 08 validée pour la matière et le cadre en U, puis `galerie/01.jpg`, `galerie/03.jpg` et `galerie/06.jpg` comme verrou fournisseur.

```text
Use case: compositing
Asset type: square 1254 × 1254 px ecommerce product-carousel macro photograph, REPLACEMENT IMAGE 10 — metal foot detail.

PRIMARY REQUEST
Create one exceptionally realistic sales photograph in a ground-level macro close-up of the exact FRONT-LEFT U-FRAME FOOT of the Estrora coffee table, precisely where the black metal frame contacts the ecru rug. The table is CLOSED and lowered in the same validated living room at night. Make the stable, well-finished construction immediately credible. No text anywhere.

INPUT IMAGES AND ROLES
- Image 1: validated SAME ROOM and CLOSED-TABLE continuity reference. Preserve its evening atmosphere, light ecru rug, off-white wall and skirting board, gray sofa, light oak-effect closed top, matte-black storage box, and exact rectangular black U-frame leg identity. Ignore and remove all dimension graphics, numbers and tabletop objects; do not recreate its wider composition.
- Image 2: primary validated MATERIAL AND ANGLE reference. Use its exact front-left U-frame geometry, rectangular tube section, matte-black powder coat, relationship between the leg and the underside of the black storage box, oak-effect laminate, ecru rug and warm evening room. Move the camera much lower and tighter to the point of floor contact. Ignore its mug and brass hinge as focal subjects.
- Images 3, 4 and 5: strict supplier PRODUCT LOCK. Preserve the true table construction, proportions, two inset rectangular U-shaped black steel frames, matte-black plain storage box without handle or drawer, and light slightly gray oak-effect engineered-wood top. Use them only for product geometry. Ignore all supplier rooms, white backgrounds, text, numbers, arrows, graphics, props, daylight and alternate raised/unfolded states.

SUBJECT AND PRODUCT STATE
- Exactly one table, CLOSED and lowered to its normal coffee-table position.
- Hero subject: the lower FRONT-LEFT CORNER of the left rectangular U-frame leg, where its vertical upright meets its lower horizontal rail and rests on the rug.
- Show a clearly engineered rectangular hollow-steel frame: one vertical square/rectangular tube and one low horizontal square/rectangular tube meeting at a crisp 90-degree welded corner.
- Show a small, plausible, discreet BLACK protective floor pad directly beneath the lowest metal surface. The pad must be visibly compressed into and genuinely contacting the rug fibers; it is functional, aligned and physically attached, never floating.
- The upper edge of the composition includes only the lower portion of the matte-black storage box supported by the frame.
- In the softly blurred background, retain only a small amount of light oak-effect laminate, a white skirting board, and the lower edge of the gray sofa from the same salon.

CAMERA AND COMPOSITION
- Square macro photograph from rug level.
- Camera approximately 15 cm above the floor and approximately 40 cm from the foot, with a subtle low-angle upward view.
- Equivalent 60–85 mm macro/short-telephoto lens, f/2.8, natural shallow depth of field and no wide-angle distortion.
- The welded corner, protective pad, exact metal-to-rug contact and nearby rug weave are the razor-sharp focal plane and occupy the central foreground.
- The vertical upright rises through the left/central portion of frame; the lower horizontal rail recedes naturally from the welded corner and clearly reads as part of one U-shaped support.
- Keep enough of the frame visible to understand the stable U construction, but do not turn this into a wide product shot.
- Background transitions into gentle optical blur, not artificial circular bokeh and not an abstract black shape.

MATERIAL FIDELITY — CRITICAL
- Real black powder-coated steel, deep matte/satin black with fine subtle orange-peel microtexture visible only in grazing light.
- One neat, narrow, industrial weld at the inside of the 90-degree corner: clean and believable, with slight real-world variation, never a thick decorative bead.
- Straight tube edges, plausible wall thickness and ordinary manufacturing tolerances. No impossible seams, melted geometry, warped tube or floating frame.
- The protective pad is understated black rubber or dense polymer, thin and functional, with a slight realistic compression against the rug.
- Ecru low-pile rug in extreme foreground with individually readable woven fibers, small natural height variations and believable pressure around the foot.
- Matte-black storage box above, realistic join line and subtle painted texture.
- The light oak-effect material visible only in the background is laminated engineered wood with fine printed grain, never solid timber.
- Nothing is perfectly sterile: allow extremely subtle dust and tiny normal finish variation, while keeping the product clean, undamaged and desirable.

LIGHTING AND MOOD
- Same evening living room as the validated carousel.
- One small household lamp is OFF FRAME and provides warm 2700 K grazing light from the side.
- The raking light draws one restrained thin highlight along a single edge of the black steel and reveals the rug relief and fine powder-coat texture.
- A soft, physically coherent shadow from the foot falls across the rug.
- Maintain deep but readable blacks with real tonal detail. No crushed silhouette.
- No studio softbox, rim light, spotlight, flash, HDR, artificial glow or polished advertising reflection.

PHOTOGRAPHIC REALISM
- A genuine close photograph taken in a real occupied home: modest dynamic range, very fine sensor grain, natural optical falloff, subtle corner softness and realistic focus breathing.
- Clean ecommerce quality without over-retouching. The steel, weld, protective pad and carpet fibers must feel tactile and physically present.
- The result must look like a real photograph, never CGI, 3D, CAD, a product render or a synthetic material study.

STRICT INVARIANTS
Exactly one front-left U-frame foot; table closed; same salon at night; matte-black rectangular powder-coated steel; lower horizontal rail plus vertical upright; crisp welded corner; exactly one discreet black protective pad in contact with the ecru rug; lower black storage box at top; softly blurred oak laminate, white skirting board and gray sofa behind; no other table state; no changes to images 1–9.

ABSOLUTE EXCLUSIONS
No text, numbers, labels, dimensions, arrows, icons, logo or watermark. No chrome, silver trim, polished metal, glossy black mirror finish, rust, corrosion, scratches, damage, coarse weld, oversized weld bead, exposed sharp burr, visible screw through the floor pad, caster, wheel, furniture glide shaped like a foot, wooden leg, round tube, missing horizontal rail, missing vertical upright, floating pad, floating leg, second table, raised tabletop, open storage, food, drink, people, hands or body parts. No saturated orange cast, fake HDR, studio light, advertising gloss, CGI or 3D render.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

## 03-chips-canape-levee.png — refaite dans le style des photos Homary

Une seule génération réussie, sans relance. Références : version 03 précédente comme verrou de contenu, `concurrent-homary-48018/hd/02.jpg` pour l’angle, `hd/01.jpg` pour la lumière, puis `galerie/01.jpg` et `galerie/06.jpg` comme verrou fournisseur.

```text
Use case: compositing
Asset type: square 1254 × 1254 px ecommerce product-carousel lifestyle photograph, IMAGE 3 remade with Homary-inspired staging.

PRIMARY REQUEST
Recreate ONLY the current Estrora carousel Image 3 as an exceptionally realistic daylight catalogue photograph. Preserve our exact table, its raised-but-not-unfolded state, its open and neatly filled storage, and every specified tabletop item. Change only the camera staging, daylight, composition and visual restraint using the two Homary competitor photographs as references. Never copy or blend in the competitor’s product, architecture, window, stools, drawers, logo or individual props.

INPUT IMAGES AND STRICT ROLES
- Image 1: CONTENT AND PRODUCT-STATE MASTER. Keep the exact Estrora table identity and color, raised single-panel state, open storage, black lift arms, light oak-effect top, matte-black chest, black U-frame legs, small gold/brass hinges, stored objects, chip bowl, two stemmed glasses, beverage appearance and clean tabletop. The new framing and daylight may change, but the table and contents must not.
- Image 2, Homary hd/02: COMPOSITION REFERENCE ONLY. Borrow only its centered front-facing slight three-quarter viewpoint, camera height, mild downward angle, full table visibility, sofa directly behind, table-to-frame scale, airy spacing and restrained catalogue composition. Do NOT copy its table, wooden cabinet body, drawers, wheels, integrated stools, books, glasses, laptop, mug, shelving, plants, window, exterior or any architecture.
- Image 3, Homary hd/01: DAYLIGHT AND SOBRIETY REFERENCE ONLY. Borrow only its clear soft neutral daylight, calm low-saturation palette, clean exposure and uncluttered visual restraint. Do NOT copy its table, sofa design, laptop, magazine, takeaway cup, cactus, glass side table, lamp, windows, stools, drawers or any specific object.
- Images 4 and 5: STRICT SUPPLIER PRODUCT LOCK. Preserve our true product geometry and proportions from galerie/01.jpg and galerie/06.jpg: a 100 × 50 cm light slightly gray oak-effect two-part top with fine grain and small gold/brass hinges; raised to 61.5 cm but still folded as ONE compact panel; matte-black plain storage chest with no handle and no drawer; three internal compartments; two inset rectangular black-metal U-frame legs; black lift arms. Ignore all supplier rooms, text, arrows, dimensions, graphics, objects and alternate unfolded styling.

OUR LIVING ROOM IN DAYLIGHT
- Keep OUR validated living room, not the competitor’s room: light-gray sofa with its existing cushions directly behind the table, dark charcoal throw casually folded over one sofa arm, textured light-ecru rug, light oak laminate floor, simple off-white wall and the familiar restrained French T2 proportions.
- The wall behind the sofa is solid and unbroken. Absolutely NO visible window, window frame, glazed door, exterior opening, plants outside, garden, balcony, sky or reflected window.
- Any household lamp that remains visible is fully switched OFF: dark bulb, no glow, no warm pool of light. Do not invent a lamp.
- Daylight comes only from an unseen window OFF FRAME to the RIGHT, filtered through an unseen sheer curtain.

CAMERA AND COMPOSITION — FOLLOW IMAGE 2 ONLY FOR THESE QUALITIES
- Square frame, table centered.
- Front-facing slight three-quarter angle, camera approximately 120 cm above the floor, gentle downward view, equivalent 35 mm lens with natural perspective.
- Show simultaneously the top surface of the raised tabletop, the complete open storage interior, all lift arms, the full black storage chest, both complete U-frame legs and their contact with the rug.
- The whole table fills approximately 60–70% of image width, with modest breathing room around it.
- The sofa sits immediately behind and is visible across most of its length, naturally cropped at the left and right edges.
- The ecru rug occupies the lower portion of frame. No chair, stool, dining table or extra furniture around the coffee table.
- Keep all table geometry straight and plausible; no wide-angle stretching, keystone distortion or enlarged dining-table scale.

TABLE STATE — IMMUTABLE
- Exactly ONE Estrora table.
- Table RAISED to working height but absolutely NOT UNFOLDED: the top remains one compact 100 × 50 cm rectangular surface. The second leaf remains folded together with it; do not create a square top or a second visible serving panel.
- Open storage clearly visible beneath the raised top.
- Light slightly gray oak-effect engineered-wood top with fine believable printed grain, modest edge banding and small functional gold/brass hinges.
- Matte-black plain storage chest, no handle, no drawer, no wheels.
- Two rectangular black powder-coated metal U-frame legs, slightly inset, both fully visible.
- Black lift arms connect the chest and raised tabletop logically.
- Product remains realistically about half the sofa length.

STORAGE CONTENT — KEEP IDENTICAL AND NEAT
Inside the open chest, preserve exactly the current ordinary objects, arranged neatly without overflow:
- one folded beige knitted throw;
- exactly two black television remote controls;
- one neatly coiled white cable;
- a small stack of modest magazines with no readable titles;
- one deck of playing cards;
- one compact wooden game box with a checkerboard pattern.
No added books, laptop, drawer, divider shelf, plant, glassware or competitor object inside the storage. Do not hide the black lift mechanism.

TABLETOP CONTENT — KEEP IDENTICAL
Place all tabletop objects only along the SOFA-SIDE half of the raised top, leaving generous clean oak surface visible:
- exactly ONE modest ceramic bowl containing naturally irregular potato chips;
- exactly TWO matching ordinary clear stemmed wine-glass-shaped glasses, side by side;
- in EACH glass: slightly translucent red-purple NON-ALCOHOLIC grape juice filled to exactly ONE THIRD of the bowl height, with a flat calm surface and exactly ONE ordinary slightly irregular ice cube;
- no fruit, berries, mint, garnish, straw, bottle or carafe.
Absolutely NO crumbs, flakes, spills, droplets or stains anywhere on the tabletop. All chips stay inside the bowl. No other tabletop object.

DAYLIGHT
- Clear, soft natural daytime light at approximately 5000–5500 K enters from OFF FRAME RIGHT through an unseen sheer curtain.
- Soft believable shadows fall gently toward the LEFT, including coherent shadows beneath the table and legs.
- Bright and airy but never blown out; retain detail in the light oak grain, gray upholstery, black chest and rug weave.
- Gentle natural reflections on the two glasses only, no glossy advertising sparkle.
- No artificial lamp light, no orange evening cast, no visible sunbeam, no studio flash, no HDR.

REALISM AND MATERIALS
- Genuine catalogue photograph made in a real lived-in home, not a 3D render.
- Crisp but natural material detail: fine oak-effect printed grain and edge banding, matte powder-coated metal, realistic black chest panels, knitted loops of the beige stored throw, woven relief of the ecru rug, gray sofa fabric, thick everyday glassware, subtle juice translucency and non-perfect ice cubes.
- Natural minor asymmetry, plausible manufacturing tolerances, realistic contact shadows and restrained fine sensor grain.
- Keep the table clean and desirable without perfect synthetic symmetry or plastic surfaces.
- Use natural depth of field that keeps the entire table and its contents readable; no fake background blur or cutout edges.

COMPETITOR NON-COPY RULE — ABSOLUTE
Use the Homary photographs ONLY for angle, composition, daylight and sobriety. Do not reproduce or hybridize their wooden storage table, four cube stools, drawers, drawer pulls, wheels, central secondary lift platform, thick natural-wood cabinet, books, laptop, spectacles, coffee cup, shelving tower, window, exterior plants, glass side table, cactus, lamp, sofa form, branding or any proprietary detail. Our Estrora product must remain unmistakably the black-chest table with two black U-frame legs from Images 1, 4 and 5.

STRICT EXCLUSIONS
No window in frame. No exterior. No reflected window. No Homary product element. No wooden storage cabinet body. No drawer. No integrated stool. No wheel. No handle. No second table. No unfolded top. No oversized tabletop. No extra storage object. No extra glass. No extra ice cube. No wine, sangria or cocktail appearance. No bottle. No crumbs. No people, hands or body parts. No saturated colors, plastic texture, artificial blur, CGI, 3D render, text, numbers, arrows, logo or watermark.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

### Correction version jour — deux assiettes avec serviettes et couverts

Une seule génération corrective, sans relance, à partir de la version jour.

```text
Use case: precise-object-edit
Asset type: square 1254 × 1254 px ecommerce product-carousel lifestyle photograph, IMAGE 3 daylight correction.

PRIMARY REQUEST
Edit Image 1 with ONE strictly localized tabletop change. Remove the existing chip bowl and both existing stemmed glasses completely. In their place, arrange exactly TWO clean empty white place settings side by side along the tabletop edge nearest the sofa. Preserve every other part of Image 1 exactly: same pixels in the room, daylight, camera, crop, table, open storage, mechanisms, legs, stored objects, shadows and materials.

INPUT IMAGE ROLE
- Image 1 is the EDIT TARGET and immutable master. It is the approved daylight version. Do not restage, relight, recrop or reinterpret it. Change only the objects on the raised tabletop in the small area currently occupied by the chip bowl and two glasses.

REMOVE — COMPLETE AND CLEAN
- Remove exactly the ceramic bowl and every potato chip inside it.
- Remove exactly both stemmed glasses, their red-purple liquid, their ice cubes, reflections, contact shadows and condensation.
- Restore continuous realistic oak-effect grain and coherent daylight/contact shadows beneath all removed objects.
- Leave no crumbs, flakes, rings, droplets, stains, ghost silhouettes, glass reflections, food or drink.

ADD — EXACTLY TWO EMPTY PLACE SETTINGS
Place the following ONLY on the SOFA-SIDE half of the raised tabletop, in the same general zone where the removed items stood:
- exactly TWO ordinary flat round dinner plates in plain matte white ceramic, empty, spotless and unbranded;
- the two plates are SIDE BY SIDE in one row parallel to the sofa, never face to face, evenly associated with two adjacent sofa seats;
- exactly TWO folded beige linen napkins, one placed immediately to the LEFT of each plate;
- exactly TWO plain stainless-steel dinner forks, one for each setting, placed neatly on or beside its corresponding napkin to the left of the plate;
- exactly TWO plain stainless-steel table knives, one for each setting, placed immediately to the RIGHT of its corresponding plate with blade facing inward.
The two settings should read as a real table laid just before food is served. Use modest everyday French-home scale, slight natural asymmetry and believable contact shadows. Keep generous visible oak surface around them and leave the camera-side half of the tabletop completely clear.

NOTHING ELSE ON THE TABLETOP
No bowl, chips, snack, food of any kind, glass, cup, beverage, bottle, carafe, spoon, placemat, coaster, flower, decoration, third plate, extra napkin or extra utensil. Exactly two plates, two napkins, two forks and two knives only.

ABSOLUTE INVARIANTS — KEEP IDENTICAL TO IMAGE 1
- Same square crop, camera position, front slight three-quarter angle, approximately 120 cm camera height, mild downward view and 35 mm perspective.
- Same bright soft daylight, exposure, 5000–5500 K neutral color, direction and soft shadows.
- Same solid-wall living room with light-gray sofa, existing patterned cushions, dark throw on the arm, ecru textured rug, pale oak floor, radiator, closed pale curtain and wall art. No furniture or decor moves.
- Same exact Estrora table position, scale and geometry: raised to working height but NOT unfolded, one compact light oak-effect 100 × 50 cm top, small gold/brass hinges, matte-black plain storage chest, two black U-frame legs and black lift arms.
- Same open storage and precisely the same contents in precisely the same arrangement: folded beige knitted throw, two black remote controls, coiled white cable, magazines, deck of playing cards and wooden checkerboard game box.
- Do not change, add, remove, obscure or rearrange anything inside the storage.
- Same realistic product materials, table edges, mechanism connections, rug contact and all room shadows.
- No competitor-product element and no new window, exterior or reflected opening.

REALISM
Real daylight catalogue photography in a genuine home. Plates have subtle matte ceramic glaze variation, napkins have believable beige linen weave and imperfect folds, cutlery has restrained natural metal reflections without advertising gloss. Coherent contact shadows and perspective. Fine natural sensor texture, no artificial blur, no CGI smoothness, no over-retouching.

STRICT EXCLUSIONS
No food, crumbs, chips, bowl, drink, liquid, glassware, bottle or additional tabletop object. No people, hands or body parts. No change to camera, crop, lighting, room, table, storage, contents or background. No saturated colors, plastic surfaces, fake HDR, studio lighting, artificial bokeh, CGI, 3D render, text, numbers, logo or watermark.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

### Correction d’orientation des couverts — première tentative non retenue

Une seule génération corrective. Version non retenue par Raji.

```text
Use case: precise-object-edit
Asset type: square 1254 × 1254 px ecommerce product-carousel lifestyle photograph, IMAGE 3 cutlery-orientation correction.

PRIMARY REQUEST
Edit Image 1 by correcting ONLY the orientation of the four existing utensils. The current fork and knife positions read backwards for diners seated on the sofa. Preserve every other pixel and object exactly.

CORRECT ORIENTATION — CRITICAL
For EACH of the two side-by-side place settings, interpret the gray sofa behind the table as the diner’s side:
- keep exactly ONE fork on the LEFT side of its plate;
- keep exactly ONE knife on the RIGHT side of its plate;
- rotate both utensils so their HANDLES point toward the SOFA / rear tabletop edge, closest to the seated diner;
- their working ends point away from the sofa, toward the camera-side half of the tabletop;
- each knife’s cutting blade faces INWARD toward its plate, never outward;
- keep the forks neatly aligned and naturally parallel to the knives;
- preserve exactly two forks and exactly two knives, ordinary plain stainless steel.

IMMUTABLE INVARIANTS
Do not move, resize, rotate, recolor or restyle either white empty plate or either folded beige linen napkin. Keep each napkin to the left of its corresponding plate. Keep the same camera, crop, daylight, shadows, sofa, curtains, radiator, wall art, rug, floor, table, raised-but-not-unfolded state, hinges, black chest, lift arms, U-frame legs, open storage and every stored object exactly unchanged.

No food, bowl, chips, crumbs, glassware, beverage, bottle or any additional tabletop object. Do not add or remove anything except the minimal rotation/repositioning required to make the existing cutlery face the correct way.

Photorealistic local edit with coherent contact shadows and restrained metal reflections. No warped utensils, fused cutlery, duplicate pieces, text, logo or watermark.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```

### Correction d’orientation des couverts — deuxième tentative non retenue

Une seule génération corrective. Version non retenue par Raji.

```text
Use case: precise-object-edit
Asset type: square 1254 × 1254 px ecommerce product-carousel lifestyle photograph, IMAGE 3 cutlery direction correction.

CORRECT ONLY THE FOUR UTENSILS IN IMAGE 1. The sofa is at the TOP/BACK of the image and the camera is at the BOTTOM/FRONT.

For EACH of the two place settings:
- exactly one fork remains on the LEFT of the plate;
- exactly one knife remains on the RIGHT of the plate, with its cutting edge facing inward toward the plate;
- align fork and knife front-to-back, approximately perpendicular to the sofa edge;
- the FORK TINES and the KNIFE POINTED TIP must point directly TOWARD THE SOFA, toward the TOP/BACK of the image;
- the HANDLES of both fork and knife must point directly TOWARD THE CAMERA, toward the BOTTOM/FRONT of the image;
- make this direction visually unmistakable, not diagonal and not sideways.

Do not change the two empty white plates, two folded beige napkins, their positions, the tabletop, oak grain, hinges, daylight, shadows, camera, crop, sofa, curtains, radiator, wall art, rug, floor, table, open storage, mechanisms, legs or any stored object. Preserve every non-utensil pixel as closely as possible.

No food, bowl, chips, crumbs, glasses, drinks, bottles, extra utensil, spoon, text, logo or watermark. Exactly two forks and two knives. Photorealistic local edit with natural contact shadows and restrained stainless-steel reflections.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

No people in frame. No text, no logo, no watermark.
```

### Correction de perspective des places — tentative non retenue

Une seule génération corrective. Version non retenue par Raji.

```text
Use case: precise-object-edit
Asset type: square 1254 × 1254 px ecommerce product-carousel lifestyle photograph, IMAGE 3 place-setting perspective correction.

CORRECT ONLY THE TWO PLACE SETTINGS IN IMAGE 1 SO THEY ARE ORIENTED FOR PEOPLE SEATED ON THE GRAY SOFA.

VIEWPOINT LOGIC — CRITICAL
The diners sit on the sofa at the TOP/BACK of the image and face toward the camera at the BOTTOM/FRONT. Arrange each setting from THEIR perspective, not the camera’s perspective.

For EACH of the two plates, as seen in the final image from the camera:
- place exactly ONE dinner KNIFE on the CAMERA-LEFT side of the plate; this is the diner’s RIGHT side;
- place exactly ONE dinner FORK on the CAMERA-RIGHT side of the plate; this is the diner’s LEFT side;
- place the folded beige linen NAPKIN on the CAMERA-RIGHT side with its fork, corresponding to the diner’s LEFT;
- point every utensil HANDLE toward the SOFA / TOP-BACK of the image, closest to the seated diner;
- point the fork tines and knife tip away from the diner, toward the CAMERA / BOTTOM-FRONT of the image;
- the knife’s cutting edge faces inward toward its plate;
- align the utensils clearly front-to-back, not sideways and not diagonally.

The finished place settings must look unmistakably usable by two people sitting on the sofa, not by people standing at the camera side.

PRESERVE EVERYTHING ELSE
Keep exactly two empty white plates, two beige napkins, two forks and two knives. Preserve the same plate positions, same raised tabletop, same oak grain, gold hinges, daylight, shadows, camera, crop, sofa, curtains, radiator, wall art, rug, floor, table geometry, open storage, mechanisms, legs and every stored object. Do not change or add anything outside the minimum repositioning of napkins and utensils.

No food, bowl, chips, crumbs, glassware, drink, bottle, third place setting, spoon, text, logo or watermark. Photorealistic local edit, coherent contact shadows, ordinary stainless-steel cutlery.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. No exterior reflected in any mirror.

No people in frame. No text, no logo, no watermark.
```

### Correction finale — retrait complet des couverts

Une seule génération corrective, sans relance. Version enregistrée dans `03-chips-canape-levee.png`.

```text
Use case: precise-object-edit
Asset type: square 1254 × 1254 px ecommerce product-carousel lifestyle photograph, IMAGE 3 utensil removal.

Edit Image 1 by removing ALL cutlery from the tabletop:
- remove exactly both forks;
- remove exactly both knives;
- remove every utensil reflection and contact shadow;
- restore the continuous realistic oak-effect grain or beige linen texture directly beneath them.

Keep exactly TWO empty white ceramic plates and exactly TWO folded beige linen napkins. Preserve their existing positions on the sofa-side half of the tabletop. Do not add any replacement object.

Preserve everything else exactly: same camera, crop, daylight, shadows, sofa, curtains, radiator, wall art, rug, floor, raised-but-not-unfolded table, oak top, gold hinges, matte-black chest, lift arms, U-frame legs, open storage and every stored object.

The tabletop must contain only the two empty plates and two folded napkins. No fork, knife, spoon, utensil, food, bowl, chips, crumbs, glassware, drink, bottle or additional object.

Photorealistic localized removal with coherent texture reconstruction and natural shadows. No people, text, logo or watermark.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. No exterior reflected in any mirror.

No people in frame. No text, no logo, no watermark.
```

### Image 3 — harmonisation de la lumière du soir

Une seule génération. Version enregistrée dans `03-chips-canape-levee.png`.

```text
Use case: lighting-weather
Asset type: square 1254 × 1254 px ecommerce product-carousel lifestyle photograph, IMAGE 3 evening-light correction.

INPUT ROLES
- Image 1 is the EDIT TARGET and the absolute lock for content and composition.
- Images 2 and 3 are LIGHTING REFERENCES. Copy their evening ambience, exposure, warm lamp light, and shadow direction.
- Images 4 and 5 are PRODUCT-IDENTITY REFERENCES only. Preserve the exact table design already present in Image 1.

PRIMARY REQUEST
Change ONLY the lighting of Image 1 from daylight to the same evening lighting seen in Images 2 and 3. Preserve Image 1's framing and every object exactly. This is a localized lighting/time-of-day edit, not a scene regeneration.

EVENING LIGHT — MUST MATCH IMAGES 2 AND 3
- Night has fallen. No daylight, no blue/cold off-frame source, no window shadow.
- The visible source is the small switched-on table lamp on the side table at the left end of the sofa, in front of the closed white sheer curtain, with its warm bulb visible. If its exact framing is partially cut, preserve its warm glow on curtain and wall.
- The closed white sheer curtain at left is softly lit amber by the lamp; nothing is visible through it.
- About 2700 K warm golden-white light. Off-white walls become warm cream; the light-gray sofa must remain gray, not orange.
- Light comes from the left and rear. Give the front edge of the oak top a soft warm reflection. Cast soft, long shadows beneath the table toward the right and foreground over the cream rug.
- Match the exposure of Image 2: the room remains clearly readable; preserve detail in the matte-black chest and keep the open storage interior legible.
- No daylight, sky, window-cast shadows, studio flash, HDR, saturated orange, or artificial halo.

ABSOLUTE CONTENT AND COMPOSITION LOCK — CHANGE NOTHING EXCEPT LIGHTING
Keep Image 1's exact front slight three-quarter angle, camera, square crop, raised-but-NOT-unfolded table, position, scale, geometry, oak grain, gold hinges, black lift arms, matte-black chest, black U-frame legs, open filled storage, and the exact stored contents: folded beige throw, two remote controls, coiled white charging cable, magazines, playing cards, and checkerboard game box.
Keep exactly two empty white plates and exactly two folded beige linen napkins in their present positions. No cutlery.
Keep the light-gray sofa, cushions, dark throw on the armrest, cream rug, wood floor, radiator, closed curtain, walls, and framed art unchanged.
Do not add, remove, move, resize, restyle, or replace any object. Preserve all non-lighting pixels and geometry as closely as possible.

Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.

Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.

No people in frame. No text, no logo, no watermark.
```
