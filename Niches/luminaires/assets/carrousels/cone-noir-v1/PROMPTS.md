# Cone noir v1 — prompts exacts de génération

> Galerie Estrora en image-to-image. Chaque décor utilise la photo immobilière réelle indiquée dans `RECHERCHE-DECORS.md` comme base, plus les photos fournisseur `galerie/03.jpg`, `galerie/13.jpg` et `galerie/12.jpg` comme verrou produit. Format : carré 1254 × 1254 px. Finition constante : ABS lisse noir laqué profond et brillant, LED blanc chaud.

## Verrou produit commun

La lampe réelle mesure 33 cm de haut pour une base circulaire plate de 5 cm. C'est un cône plein extrêmement fin, lisse et monobloc, qui s'effile vers un sommet tranché en biais. La LED est dans la petite face inclinée et éclaire vers le bas. Aucun abat-jour, bras, bouton visible, fil branché ou texture métallique. La laque noire brillante présente des reflets nets. Toutes les scènes excluent personne, main, visage, femme, marque, logo, filigrane, texte et produit concurrent.

## 01 — `01-cover-fond-blanc.png`

```text
Use case: product-mockup
Asset type: square Shopify product-gallery cover
Input images: Image 1 locks the real glossy-black finish and illuminated angled LED face. Image 2 locks the real tall tapered geometry and flat circular base. Image 3 locks the physical angled top, LED opening and USB-C detail; ignore its white color. All supplier text is reference noise and must disappear.
Primary request: Create a photorealistic studio packshot of exactly ONE real cordless cone table lamp, switched on, on a seamless pure-white background.
Product lock: preserve the supplier product exactly: 33 cm tall, 5 cm circular flat base, extremely slender solid smooth cone tapering upward, top cut on a diagonal with the warm LED on the inclined face pointing downward. Deep glossy lacquered black smooth ABS with crisp controlled reflections. No lampshade, arm, visible button, cable or plugged wire.
Composition/framing: square 1:1, final intent 1254 × 1254 px; near-front three-quarter view at tabletop height, complete product centered, large and uncropped, generous pure-white margin. The tall narrow silhouette must read immediately on mobile.
Lighting/mood: neutral softbox studio light; LED on in warm white around 2700 K, a small contained pool of light directly below; only a very light contact shadow.
Constraints: exactly one lamp; pure white background; no furniture, decor, accessory, text, number, logo, watermark, hand, person or heavy shadow.
Avoid: matte black, metal texture, brushed metal, bulky or squat proportions, wide base, mushroom lamp, lampshade, gooseneck, separate head, visible switch, cable, gray background, horizon line, CGI plasticity.
```

## 02 — `02-salon-t2-table-basse-noir.png`

```text
Use case: compositing. Image 1 is the real Paris T2 living room and is the immutable BASE: preserve the modest gray sofa, white nesting coffee tables, flat rug, white baseboards, wall radiator, standard PVC window with eyelet curtains, laminate floor, normal room size and camera logic. Remove the existing floor lamp, PAP watermark and black decorative bowl. Change only the time to early evening. Place EXACTLY ONE supplier-locked cordless cone lamp on the front coffee table and leave one ordinary remote control lying slightly askew beside it. Lamp lock: 33 cm tall, 5 cm flat circular base, extremely slender smooth solid taper, diagonal-cut top, warm downward LED, glossy deep-black lacquered ABS; no cable, arm, shade, button or metal texture. Square 1254 × 1254, close tabletop-height crop, full lamp large enough for mobile, room still recognizably ordinary. Warm 2700 K pool below the lamp, cool window ambience, realistic reflections and shadows. No extra lamp, person, hand, face, woman, text, logo, brand or watermark. Never turn this into a loft, hotel, showroom or magazine interior.
```

## 03 — `03-cuisine-t3-plan-travail-noir.png`

```text
Use case: compositing. Image 1 is the real compact gray T3 kitchen and is the immutable BASE: preserve the ordinary gray cabinets, short worktop, washing machine, standard framed window, visible outlets, small appliances and plain floor tiles. Clear only two narrow landing zones on the worktop, remove every readable label and the PAP watermark, and keep one slightly crumpled dish towel hanging from a cabinet handle. Set the room at evening. Place EXACTLY TWO physically identical supplier-locked cordless cone lamps regularly spaced along the worktop, same scale, same tilt and same orientation. Each is 33 cm tall with a 5 cm flat circular base, extremely slender smooth solid taper, diagonal-cut top with warm downward LED, glossy deep-black lacquered ABS; no cable, shade, arm, button or metal texture. Square 1254 × 1254, close counter-height crop, both full lamps prominent. Two distinct 2700 K light pools, realistic reflections on laminate, modest domestic ambience. No third lamp, person, hand, text, logo or watermark; no luxury kitchen or showroom redesign.
```

## 04 — `04-table-familiale-noir.png`

```text
Use case: compositing. Image 1 is the real Deuil-la-Barre family dining corner and is the immutable BASE: preserve the rectangular table with floral tablecloth, four simple chairs, standard window and curtains, white baseboards, plain wall and laminate floor. This is an everyday home table, NOT a restaurant: do not add place settings, wine glasses, candles, flowers or formal tableware. Remove the PAP watermark. Keep one small off-center fruit basket and a folded dish towel as lived-in objects. Shift to evening and place EXACTLY TWO identical supplier-locked cordless cone lamps on the table axis, evenly spaced, same scale and orientation. Each is 33 cm tall, 5 cm flat circular base, extremely slender solid smooth taper, diagonal-cut LED top, glossy deep-black lacquered ABS and warm downward light; no cable, shade, arm or switch. Square 1254 × 1254, close table-height perspective, both lamps complete and readable. Two contained 2700 K pools. No third lamp, person, hand, face, woman, text, logo, watermark, dressed restaurant table, hotel or showroom.
```

## 05 — `05-chambre-t3-paire-chevets-noir.png`

```text
Use case: compositing. Image 1 is the real modest Rueil T3 bedroom and is the immutable BASE: preserve the double bed, floral bedding, small white bedside shelves, white chest of drawers, light laminate floor, baseboards, off-white painted walls and normal dimensions. Remove the existing floor lamp and both existing bedside lamps, their wires, and the PAP watermark. Keep one worn paperback lying on the chest of drawers. At evening, place EXACTLY TWO identical supplier-locked cordless cone lamps, one on each bedside shelf, same height, scale, diagonal-top orientation and spacing relative to the bed. Each is 33 cm tall with 5 cm flat circular base, extremely slender smooth solid taper, warm downward LED and deep glossy lacquered-black ABS; no cable, shade, arm, button or metallic grain. Square 1254 × 1254, frontal bedside-height crop, both full lamps and the ordinary room visible. Matching 2700 K pools. No other fixture, duplicate reflection, person, hand, text, logo, watermark, hotel styling or luxury redesign.
```

## 06 — `06-salon-t3-etagere-noir.png`

```text
Use case: compositing. Image 1 is the real small Rueil T3 living room and is the immutable BASE: preserve the compact gray two-seat sofa, low white cube shelf, white coffee table, woven rug, beige ordinary floor tiles, visible wall outlet, white baseboards and normal ceiling height. Remove the red cache-pot and PAP watermark. Place EXACTLY ONE supplier-locked cordless cone lamp on the right side of the low cube shelf behind the sofa. Leave one casually folded throw on the sofa arm as the everyday object. Keep genuine daytime window light so the black lacquer reads clearly. Lamp lock: 33 cm tall, 5 cm flat circular base, extremely slender smooth solid cone, diagonal-cut top with warm downward LED, deep glossy lacquered-black ABS; no cable, shade, arm, switch or metal texture. Square 1254 × 1254, closer shelf-height crop, full lamp prominent without erasing the ordinary room cues. No extra lamp, person, hand, text, logo, watermark, marble, architectural window wall, showroom or CGI restyling.
```

## 07 — `07-chambre-bureau-noir.png`

```text
Use case: compositing. Image 1 is the real Champigny bedroom-workspace and is the immutable BASE: preserve the compact white desk, fabric chair, simple wardrobe, bed edge, radiator below the standard PVC window, laminate floor, wood baseboards and plain painted walls. Remove the ceiling pendant, existing desk object, all other luminaires, PAP watermark and readable marks. Change only the time to dusk. Place EXACTLY ONE supplier-locked cordless cone lamp on the desk beside one open school notebook and a loose pen. Lamp lock: 33 cm tall, 5 cm flat circular base, extremely slender smooth solid taper, diagonal-cut top with warm downward LED, glossy deep-black lacquered ABS; no wire, shade, arm, button or metallic texture. Square 1254 × 1254, close desk-height crop, complete lamp large on mobile while radiator and window remain visible. Realistic 2700 K task-light pool. No second lamp, person, hand, face, woman, text, logo, watermark, executive office, loft or showroom.
```

## 08 — `08-balcon-t2-velo-noir.png`

```text
Use case: compositing. Image 1 is the real narrow balcony of the Paris T2 and is the immutable BASE: preserve the basic concrete floor, standard metal railing, simple reed privacy screen, ordinary neighboring facade, constrained width and bicycle stored against the wall. Remove only the PAP watermark. Add one small unbranded white folding shelf fixed plausibly to the railing, proportional to the tiny balcony; do not enlarge or beautify the space. At blue hour place EXACTLY ONE supplier-locked cordless cone lamp on that shelf. The bicycle remains the everyday object. Lamp lock: 33 cm tall, 5 cm flat circular base, extremely slender smooth solid taper, diagonal-cut top with warm downward LED, deep glossy lacquered-black ABS; no cable, shade, arm, switch or metal texture. Square 1254 × 1254, close shelf-height crop, complete lamp prominent, ordinary balcony still obvious. Realistic warm pool and cool dusk ambience. No extra lamp, person, hand, text, logo, watermark, skyline fantasy, hotel terrace, penthouse or resort styling.
```

## 09 — `09-jardin-maison-lotissement-noir.png`

```text
Use case: compositing. Image 1 is the real small Champigny back garden and is the immutable BASE: preserve the modest lawn, simple timber deck, folding table and chairs, rendered party walls, neighboring subdivision houses and constrained proportions. Remove only the PAP watermark. Keep the garden hose lying in the grass as the everyday object. Change the real scene to early dusk and crop closer at tabletop height. Place EXACTLY ONE supplier-locked cordless cone lamp at the center of the existing folding table. Lamp lock: 33 cm tall with 5 cm flat circular base, extremely slender smooth solid cone tapering to a diagonal-cut warm downward LED, deep glossy lacquered-black ABS; no cable, shade, arm, button or metallic grain. Square 1254 × 1254, full lamp prominent, enough party wall and neighboring facade visible to prove an ordinary home. One contained 2700 K pool with coherent dusk shadows. No second lamp, person, hand, text, logo, watermark, villa, pool, restaurant terrace, holiday home or architectural makeover.
```

## 10 — `10-dimensions.png`

```text
Use case: infographic-diagram. Create a square 1254 × 1254 clean photorealistic dimensions board on pure white showing exactly ONE supplier-locked glossy-black cordless cone lamp upright and the included USB-C charging cable coiled neatly beside it but NOT plugged in. Exact product: 33 cm tall, 5 cm flat circular base, extremely slender solid smooth cone tapering upward, top cut diagonally with LED on the inclined downward-facing plane, deep glossy lacquered-black smooth ABS; no shade, arm, visible button or metal texture. Near-front view, lamp large and complete, generous margins. Add one thin dark-gray vertical dimension line for overall height and one horizontal line across the base. The only text anywhere, each exactly once, is "33 cm" and "5 cm" in a clean large sans-serif. NEVER use the diameter symbol, inches, H, D, battery, autonomy, charge time, title, logo, badge or watermark. Neutral studio light, softly illuminated LED, minimal contact shadow. No person, hand, decor, extra product or plugged cable.
```

## Procédure

Un appel `imagegen` distinct par image. Pour 02 à 09, la photo immobilière correspondante est la première image de référence et reste la base ; les trois photos fournisseur verrouillent ensuite la géométrie et la finition. Les rendus sont copiés dans ce dossier, contrôlés visuellement un par un, puis vérifiés à 1254 × 1254 px avec hashes uniques.
