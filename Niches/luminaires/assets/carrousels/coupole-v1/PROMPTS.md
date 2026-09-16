# Coupole — carrousel v1

> Série préparée le 2026-09-10 pour génération avec l'outil `imagegen` intégré, à partir des quatre photos fournisseur validées de la variante A du produit AliExpress `1005009819402347`. Recherche préalable : [RECHERCHE-DECORS.md](./RECHERCHE-DECORS.md). Brouillon uniquement ; ne pas brancher au store avant validation de Raji.

## Livrables

1. `01-cover-fond-blanc.png` — variante A seule, allumée, sur fond blanc pur, sans texte.
2. `02-paris-club-noyer-blanc-laiton.png` — console en noyer d'un petit appartement parisien esprit club. [Recherche décor](./RECHERCHE-DECORS.md#1-petit-paris--club--console-en-noyer)
3. `03-saint-germain-tactile-blanc-laiton.png` — bureau noyer, travertin et Rosso Levanto à Saint-Germain. [Recherche décor](./RECHERCHE-DECORS.md#2-saint-germain-tactile--bureau-pierre-noyer-et-rosso-levanto)
4. `04-pigalle-art-deco-blanc-laiton.png` — chevet Art déco contemporain terre de Sienne. [Recherche décor](./RECHERCHE-DECORS.md#3-pigalle-art-déco-contemporain--chevet-terre-de-sienne)
5. `05-batignolles-british-mediterraneen-blanc-laiton.png` — bibliothèque ocre, noyer et textile discret. [Recherche décor](./RECHERCHE-DECORS.md#4-batignolles-british-méditerranéen--bibliothèque-ocre)
6. `06-barcelone-nordique-blanc-laiton.png` — chevet minéral en pierre, microciment et chêne clair. [Recherche décor](./RECHERCHE-DECORS.md#5-barcelone-nordique-minéral--chevet-bois-clair)
7. `07-brutalisme-adouci-blanc-laiton.png` — bureau béton, noyer et yakisugi. [Recherche décor](./RECHERCHE-DECORS.md#6-brutalisme-domestique-adouci--bureau-béton-et-yakisugi)
8. `08-paris-seventies-blanc-laiton.png` — console rouge bronze, loupe et travertin. [Recherche décor](./RECHERCHE-DECORS.md#7-paris-seventies--console-travertin-et-rouge-bronze)
9. `09-neo-folklore-francais-blanc-laiton.png` — bibliothèque de campagne, chaux, tomettes et chêne. [Recherche décor](./RECHERCHE-DECORS.md#8-néo-folklore-français-2026--bibliothèque-de-maison-de-campagne)
10. `10-dimensions.png` — packshot coté, seules valeurs `30 cm`, `40 cm` et `17,5 cm`, sans symbole de diamètre.

## Verrou produit commun

- Modèle unique : **variante A uniquement**, montrée dans les photos fournisseur `01.jpg`, `02.jpg`, `04.jpg` et `06.jpg`.
- Silhouette : lampe à poser de 40 cm de haut ; base cylindrique ronde, large et basse, en laiton satiné ; tige centrale fine combinant partie basse en noyer chaud et partie haute en laiton ; abat-jour en verre blanc opalin nervuré verticalement, en coupole aplatie de 30 cm de diamètre ; grand disque circulaire plat en laiton posé au sommet ; fin anneau de laiton sous le bord inférieur du verre ; chaînette de tirage en laiton terminée par un petit poids cylindrique.
- Proportions à conserver : abat-jour Ø 30 cm, hauteur totale 40 cm, base Ø 17,5 cm. La coupole est plus large que la base, avec profil bas et ovoïde ; la tige reste centrée et la chaînette tombe verticalement à droite de la tige.
- Finition unique : verre nervuré blanc chaud, laiton satiné doré doux, noyer brun chaud. La température de lumière autorisée dans la série est 3000 K ; le verre ne devient ni ambre, ni transparent, ni tissu.
- Les photos `03.png` et `05.png` sont interdites : variantes B1/B2 avec pied cylindrique en bois plein, abat-jour tambour en tissu plissé et interrupteur au fil. Aucun de ces attributs ne doit apparaître.
- Les quatre images fournisseur ne servent que de verrou produit. Ne reprendre ni leurs pièces, ni leurs meubles, ni leur main, ni leurs livres, ni leurs cadres, ni leurs textes.
- Exactement une lampe par image. Aucune personne, main, silhouette, reflet humain, œuvre d'art figurative, photographie encadrée, titre de livre lisible ou marque.
- Aucun texte sur 01 à 09. Aucun logo, watermark, nom de marque, avis, note, prix, réduction, compteur, urgence ou claim.

## Références produit jointes

- `Niches/luminaires/assets/products/ae-1005009819402347/01.jpg` — vue d'ensemble allumée, silhouette et implantation.
- `Niches/luminaires/assets/products/ae-1005009819402347/02.jpg` — macro frontale, nervures, anneaux, fût et chaînette ; ignorer la main et le livre.
- `Niches/luminaires/assets/products/ae-1005009819402347/04.jpg` — vue trois-quarts, disque supérieur et finition ; ignorer cadre et livres.
- `Niches/luminaires/assets/products/ae-1005009819402347/06.jpg` — vue sombre, proportions de la variante A ; ignorer les livres.

Les quatre fichiers doivent être joints à chaque génération et désignés comme références de produit, jamais comme décor à reproduire.

## Direction des prompts

- Format carré 1:1, sortie native visée 1254 × 1254 px, photographie éditoriale d'intérieur photoréaliste.
- Une seule lampe dans chaque scène ; la lampe occupe 32 à 45 % de la hauteur de l'image dans les lifestyles afin que l'échelle de 40 cm reste crédible.
- Régime varié : huit familles architecturales distinctes, recomposées à partir des sources de [RECHERCHE-DECORS.md](./RECHERCHE-DECORS.md), sans copie d'une photographie existante.
- Alternance : console → bureau → chevet → bibliothèque → chevet → bureau → console → bibliothèque ; clair et sombre sont volontairement alternés.
- La lampe est allumée à 3000 K dans tous les décors. La cover et la planche dimensions restent des vues studio.
- Accessoires bas, génériques, sans inscription ; aucun cadre figuratif, aucune couverture de livre lisible, aucune autre lampe.
- Priorité QC : géométrie de la variante A, verre réellement nervuré, disque supérieur large et plat, fin anneau inférieur, jonction noyer/laiton de la tige, base ronde, chaînette unique.

## Prompts finaux exacts

### 01 — Cover fond blanc

```text
Use case: product-mockup
Asset type: square Shopify product-gallery cover
Input images: Images 1-4 are the four real supplier photographs of variant A. Use them only as an absolute product identity and geometry lock. Ignore and remove every supplier room, hand, book, frame, printed word and reflected person. Images 3 and 5 from the supplier set are not provided because they show forbidden different variants.
Primary request: Create a high-end photorealistic studio packshot of exactly ONE complete Coupole table lamp, variant A, switched on, isolated against a pure white seamless background.
Subject: preserve the supplier product exactly: wide low round satin-brass base; centered slender stem with warm walnut lower section and brass upper section; flattened low oval dome lampshade in warm-white vertically ribbed opaline glass, exactly Ø 30 cm in real scale; broad flat circular satin-brass cap on top; very thin brass ring under the lower glass edge; one fine brass pull chain hanging vertically to the right of the stem and ending in one small cylindrical brass weight. Total real height 40 cm, base Ø 17.5 cm. Do not redesign or re-proportion any component.
Composition/framing: square 1:1, final intent 1254 × 1254 px; straight-on slight three-quarter product view; entire base, chain, shade and top cap fully inside frame; centered; product occupies about 78 percent of canvas height.
Lighting/mood: lamp emits even warm 3000 K light through the ribbed glass; neutral soft studio fill preserves the walnut and satin brass; only a faint soft grounding shadow.
Color palette: pure white #FFFFFF, warm opaline white #F4E9D5, walnut #6A432C, muted satin brass #B08A52.
Constraints: exactly one lamp; variant A only; no furniture, room, decor, cable, person, hand, silhouette, reflection, text, logo, watermark, label, review, rating, price, discount, urgency or dimensions.
Avoid: cylindrical wooden base, fabric drum shade, pleated textile, switch on power cord, amber or clear glass, mushroom cap in metal, missing pull chain, two chains, heavy shadow, gray background, CGI, cropped product.
```

### 02 — Petit Paris club, console en noyer

[Recherche décor](./RECHERCHE-DECORS.md#1-petit-paris--club--console-en-noyer)

```text
Use case: product-mockup
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-4 are real supplier photographs of variant A and are an absolute lock for the lamp only. Never reproduce their rooms, hand, books, frames or text.
Primary request: Create an original editorial interior photograph of a compact high-end Paris apartment with exactly ONE Coupole lamp, variant A, switched on, placed on a low walnut console. Recombine the documented 2026 Paris club codes without copying any existing photograph.
Scene/backdrop: warm ivory mineral-plaster wall, dark smoked-oak herringbone parquet, one shallow walnut library niche, no visible window and no figurative art.
Furniture/materials: 140 cm satin-walnut console, edge of one chocolate leather lounge chair, one low abstract unmarked glass dish. Keep all accessories lower than the lamp.
Composition/framing: square 1:1, final intent 1254 × 1254 px; eye-level three-quarter view; lamp on the right third of the console, fully visible and dominant, realistic 40 cm height and 30 cm shade relative to furniture; no other lamp.
Lighting/mood: late-afternoon side light around 3800 K; lamp at warm 3000 K; restrained editorial contrast and natural surface texture.
Color palette: ivory #E9E0D3, walnut #604130, chocolate #3A2924, soft black #242220, satin brass #A67C45.
Product lock: exact supplier variant A — round low brass base, walnut-and-brass central stem, flattened vertically ribbed white opaline-glass dome, broad flat brass top disc, thin brass lower rim and one brass pull chain. Preserve every proportion and finish.
Constraints: exactly one lamp; no person, hand, human reflection, readable book, frame, artwork, text, logo, watermark, brand, rating, price, discount or urgency.
Avoid: generic beige showroom, ornate gold decor, extra lamps, table lamp with fabric shade, transparent glass, altered dome, missing chain, copied supplier composition, CGI.
```

### 03 — Saint-Germain tactile, bureau pierre et noyer

[Recherche décor](./RECHERCHE-DECORS.md#2-saint-germain-tactile--bureau-pierre-noyer-et-rosso-levanto)

```text
Use case: product-mockup
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-4 are real supplier photographs of variant A and lock only the exact lamp. Exclude every source-room element, hand, book, frame and printed word.
Primary request: Create an original photorealistic editorial view of a small Saint-Germain-des-Prés home office with exactly ONE Coupole lamp switched on at the corner of a built-in walnut desk.
Scene/backdrop: softly irregular chalk-white plaster wall, medium oak floor, one narrow travertine doorway reveal; no wall art.
Furniture/materials: built-in walnut writing desk with a thin Rosso Levanto marble insert, simple brown timber-and-cane chair, one closed plain notebook with no text.
Composition/framing: square 1:1, final intent 1254 × 1254 px; natural seated-eye three-quarter angle; lamp fully visible on the desk corner, truthful 40 cm overall height, shade Ø 30 cm, base Ø 17.5 cm; clean working space and no second light source.
Lighting/mood: clear morning window light from the left around 4300 K; lamp at 3000 K creating a soft ribbed glow on the plaster; realistic shadows.
Color palette: chalk #EEE8DE, walnut #684735, Rosso Levanto #6F2630, travertine #D0B995, brass #B08A52.
Product lock: exact supplier variant A, including flattened ribbed white opaline glass dome, large flat brass top disc, thin brass lower ring, centered walnut-and-brass stem, round low brass base, one vertical brass pull chain and all supplier proportions.
Constraints: exactly one lamp; no people, hands, reflections, readable page, photograph, figurative art, text, logo, watermark, brand, review, price or promotion.
Avoid: coworking office, rustic desk, large marble slab, fabric shade, solid wood cylinder base, clear glass, chain used by a hand, extra lamp, CGI.
```

### 04 — Pigalle Art déco contemporain, chevet terre de Sienne

[Recherche décor](./RECHERCHE-DECORS.md#3-pigalle-art-déco-contemporain--chevet-terre-de-sienne)

```text
Use case: product-mockup
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-4 are real supplier photographs of variant A, used solely as an absolute product lock. Do not reuse any supplier room, hand, book, frame or typography.
Primary request: Create an original refined Art Deco contemporary bedroom in Pigalle with exactly ONE Coupole lamp switched on, centered on a wide integrated bedside table.
Scene/backdrop: matte brown-bordeaux wall panels with restrained vertical geometry, pale oak herringbone floor, no picture or wall light.
Furniture/materials: brown lacquered oak bedside unit, earth-of-Siena velvet headboard, small cream marble inset, plain ecru bed linen with no pattern.
Composition/framing: square 1:1, final intent 1254 × 1254 px; low eye-level three-quarter bedside view; complete lamp in the left-middle foreground, realistic 40 cm height and Ø 30 cm shade, enough surrounding room to read as a French apartment.
Lighting/mood: early evening with soft blue ambient light around 7000 K at the far edge; lamp alone glows at 3000 K; cinematic but natural, rich restrained shadows.
Color palette: bordeaux #5A2830, earth of Siena #A55F3E, honey oak #B58A5D, cream #E6D8C5, brass #B38B52.
Product lock: preserve the exact supplier variant A geometry, materials and proportions: low round brass base, slender walnut-and-brass stem, flattened vertically ribbed white opaline glass dome, broad flat brass cap, thin lower brass ring and one brass pull chain.
Constraints: one lamp only; no person, body part, reflection, readable book, artwork, photo, text, logo, watermark, review, price, discount or urgency.
Avoid: casino decor, excessive ornament, multiple gold accessories, Murano redesign, opaque metal mushroom shade, fabric shade, missing walnut, extra lamp, CGI.
```

### 05 — Batignolles british-méditerranéen, bibliothèque ocre

[Recherche décor](./RECHERCHE-DECORS.md#4-batignolles-british-méditerranéen--bibliothèque-ocre)

```text
Use case: product-mockup
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-4 are the four real supplier locks for variant A. Preserve only the exact lamp and discard every supplier backdrop, hand, book, frame and printed element.
Primary request: Create an original lived-in but uncluttered Batignolles library-work nook mixing restrained British and Mediterranean codes, with exactly ONE Coupole lamp switched on inside an open walnut bookcase.
Scene/backdrop: desaturated ochre wall, dark brown oak parquet, cream painted lower panel.
Furniture/materials: built-in walnut shelving with one thick secretary shelf, edge of a tubular chair upholstered in tiny brown-ochre wool check, two plain unmarked ceramic objects, books shown only as blank page blocks or spines turned away.
Composition/framing: square 1:1, final intent 1254 × 1254 px; frontal three-quarter library view; lamp centered in a generous open bay, fully visible, dominant, realistic 40 cm height and Ø 30 cm shade; no other luminaire.
Lighting/mood: overcast afternoon daylight around 4200 K; lamp at 3000 K warming the niche; natural grain, low visual noise.
Color palette: ochre #C79745, cream #E8DDCB, walnut #624333, dusty rose #C99082, brown #332823.
Product lock: exact variant A from supplier — satin-brass round base, walnut lower stem and brass upper stem, flattened ribbed white opaline-glass dome, broad flat brass top disc, thin lower ring and one weighted brass pull chain. No redesign.
Constraints: exactly one lamp; no people, hands, silhouettes, reflections, readable text, book titles, art, photograph, logo, watermark, rating, price, promotion or urgency.
Avoid: coastal clichés, blue stripes, maximalist English clutter, generic beige room, fabric lampshade, cylindrical wooden pedestal, extra lamp, CGI.
```

### 06 — Barcelone nordique minéral, chevet bois clair

[Recherche décor](./RECHERCHE-DECORS.md#5-barcelone-nordique-minéral--chevet-bois-clair)

```text
Use case: product-mockup
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-4 are real supplier photographs and lock the exact variant A lamp only. Do not copy their staging, human hand, books, frame, text or objects.
Primary request: Create an original calm Nordic-mineral bedroom in a renovated Barcelona apartment, credible for a French design buyer, with exactly ONE Coupole lamp gently switched on on a low oak bedside table.
Scene/backdrop: partially exposed pale limestone wall, continuous warm-gray microcement floor, filtered linen curtain outside the frame.
Furniture/materials: low pale-oak bedside table, natural linen headboard and bedding, one small unglazed stoneware dish without motif, light-oak wall shelf kept empty.
Composition/framing: square 1:1, final intent 1254 × 1254 px; airy eye-level three-quarter view; lamp fully visible at truthful 40 cm height and 30 cm shade width; large quiet areas around it and no other lamp.
Lighting/mood: diffuse morning daylight around 4800 K; subtle 3000 K lamp glow; soft truthful shadow and photographic texture.
Color palette: limestone #D8CEBC, pale oak #C5A574, microcement #9B958B, linen #D9CDBA, brass #AF8750, walnut accent #5C3D2C.
Product lock: preserve supplier variant A exactly: round low satin-brass base, centered walnut-and-brass stem, flattened vertically ribbed warm-white opaline glass dome, broad flat brass top cap, thin lower brass rim and one brass pull chain.
Constraints: exactly one lamp; no human, hand, reflection, plant, readable page, picture, artwork, text, logo, watermark, rating, price or marketing claim.
Avoid: empty beige showroom, Japandi cliché, dark stone bathroom, bedside pendant, fabric shade, amber glass, missing chain, resized lamp, CGI.
```

### 07 — Brutalisme domestique adouci, bureau béton et yakisugi

[Recherche décor](./RECHERCHE-DECORS.md#6-brutalisme-domestique-adouci--bureau-béton-et-yakisugi)

```text
Use case: product-mockup
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-4 are real supplier photographs of variant A and must lock the lamp exactly. Ignore all supplier interiors, hands, books, frames, photos and text.
Primary request: Create an original softened-brutalist European home office with exactly ONE Coupole lamp switched on at the end of a monolithic walnut desk.
Scene/backdrop: warm board-formed concrete wall, matte pale limestone floor, one narrow vertical yakisugi panel; no red brick, pipework or industrial props.
Furniture/materials: deep walnut desk slab, simple cognac leather chair edge, one smooth stone and one plain unmarked pencil cup placed below shade height.
Composition/framing: square 1:1, final intent 1254 × 1254 px; architectural frontal three-quarter view; complete lamp on the right side of the desk, realistic 40 cm height and Ø 30 cm shade; no other lamp or bright object.
Lighting/mood: cool dusk through a tall lateral opening around 7000 K; lamp at 3000 K creates a warm local pool and emphasizes glass ribs; controlled deep shadows, natural camera grain.
Color palette: concrete #77736E, limestone #B7AA91, yakisugi #24211E, walnut #4C3528, cognac #935E36, brass #AA824E.
Product lock: exact supplier variant A in unchanged geometry and finish — low round brass base, walnut-and-brass central stem, broad flat brass cap, flattened vertically ribbed white opaline-glass dome, thin lower brass ring and one weighted brass pull chain.
Constraints: exactly one lamp; no person, body part, reflection, readable page, art, photo, text, logo, watermark, brand, price, review or promotion.
Avoid: cheap industrial loft, exposed pipes, red bricks, monumental room, fabric shade, metal mushroom lamp, clear glass, extra chain, extra light, CGI.
```

### 08 — Paris seventies, console travertin et rouge bronze

[Recherche décor](./RECHERCHE-DECORS.md#7-paris-seventies--console-travertin-et-rouge-bronze)

```text
Use case: product-mockup
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-4 are the real supplier product locks for variant A. Use only their lamp geometry and materials; remove every source room, hand, book, frame, artwork and word.
Primary request: Create an original sophisticated Paris 1970s entrance with exactly ONE Coupole lamp switched on, placed on a low burl-wood console against a red-bronze mineral wall.
Scene/backdrop: hand-finished red-bronze wall, matte Roman travertine floor, rounded smoked-bronze mirror positioned so it reflects only wall and ceiling, never a person.
Furniture/materials: low burl-wood console with simple geometry, edge of one tobacco wool pouf, one low plain travertine bowl without inscription.
Composition/framing: square 1:1, final intent 1254 × 1254 px; editorial eye-level three-quarter view; lamp offset on the console but fully visible, realistic total height 40 cm, shade Ø 30 cm, base Ø 17.5 cm; no other luminaire.
Lighting/mood: late autumn afternoon around 3600 K; lamp at 3000 K; soft controlled glow reflected once in bronze mirror, tactile filmic finish.
Color palette: red bronze #874A3E, travertine #C9B08D, burl #8A5D3C, smoked bronze #66554A, tobacco #704834.
Product lock: exact supplier variant A — wide low round satin-brass base, slender walnut and brass stem, low flattened vertically ribbed white opaline-glass dome, broad flat brass top disc, thin lower brass ring and one vertical brass pull chain. Keep proportions unchanged.
Constraints: exactly one physical lamp and at most its subtle mirror glow, never a second reflected lamp; no people, hands, human reflections, books, photo, figurative art, text, logo, watermark, price, review or urgency.
Avoid: disco room, orange plastic, mirrored duplicate lamp, maximalist clutter, fabric shade, opaque metal dome, clear glass, redesigned 1970s lamp, CGI.
```

### 09 — Néo-folklore français 2026, bibliothèque de campagne

[Recherche décor](./RECHERCHE-DECORS.md#8-néo-folklore-français-2026--bibliothèque-de-maison-de-campagne)

```text
Use case: product-mockup
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-4 are the four real supplier photographs of variant A. They are an absolute lock for the lamp only. Do not reuse their rooms, hands, books, frames, images or text.
Primary request: Create an original 2026 neo-folklore reading corner in a restored French country house, with exactly ONE Coupole lamp switched on at the center of a built-in oak library console. The room must feel authentic and restrained, never themed.
Scene/backdrop: irregular ecru lime-plaster wall, genuine old terracotta tile floor, one sanded oak beam crossing high in frame.
Furniture/materials: solid-oak bookcase with integrated console shelf, edge of a rush-seat chair, one flat-woven brown and slate-blue geometric textile, two plain stoneware pots; books have blank spines or pages turned away.
Composition/framing: square 1:1, final intent 1254 × 1254 px; natural frontal three-quarter view; lamp fully visible in a generous central bay, realistic 40 cm height and Ø 30 cm shade; no other lamp.
Lighting/mood: winter morning daylight around 4300 K from a small side window; lamp at 3000 K warms the alcove; subtle natural imperfections and editorial photography.
Color palette: lime #E5DDCF, terracotta #A65F45, oak #9A704E, brown wool #5E4436, slate #4D5C63, brass #AA824D.
Product lock: preserve exact supplier variant A geometry and materials: round low satin-brass base, centered walnut-and-brass stem, flattened warm-white vertically ribbed opaline-glass dome, broad flat brass top cap, thin brass ring below the glass and one weighted brass pull chain.
Constraints: exactly one lamp; no person, hand, silhouette, reflection, readable book, title, photo, figurative art, text, logo, watermark, brand, rating, price, promotion or urgency.
Avoid: château staging, Provençal cliché, decorative roosters, floral motifs, excessive rustic clutter, fabric drum shade, solid wooden pedestal, amber glass, extra lamp, CGI.
```

### 10 — Dimensions

```text
Use case: infographic-diagram
Asset type: square Shopify product-gallery dimensions image
Input images: Images 1-4 are real supplier photographs of variant A and are the absolute product geometry lock. Use them only to reconstruct the exact lamp. Ignore all supplier rooms, hands, books, frames and text.
Primary request: Create a clean photorealistic studio dimension plate of exactly ONE complete Coupole table lamp, variant A, switched off, centered on a pure warm-white seamless background. Add only three precise thin dimension annotations in French.
Subject: exact supplier variant A — wide low round satin-brass base; centered slender stem with walnut lower section and brass upper section; flattened low oval dome shade in vertically ribbed warm-white opaline glass; broad flat circular brass cap on top; thin brass ring under the lower glass edge; one brass pull chain to the right. Preserve real proportions: shade Ø 30 cm, total height 40 cm, base Ø 17.5 cm.
Composition/framing: square 1:1, final intent 1254 × 1254 px; straight-on front view; entire lamp fully visible with clear breathing room for dimension lines; no perspective distortion.
Text (verbatim): "Ø 30 cm" on a horizontal dimension line spanning the shade; "40 cm" on one vertical dimension line spanning floor to top cap; "Ø 17,5 cm" on a horizontal dimension line spanning the base. No other characters or words.
Typography/graphics: dark warm-gray modern sans serif, medium weight, large enough for mobile; fine straight dimension lines with small end ticks; no arrows pointing to decorative features.
Lighting/mood: neutral soft studio light around 4000 K; lamp off so the ribs remain crisp; subtle grounding shadow only.
Color palette: background #F7F4EE, line and text #3A3732, opaline #ECE7DE, walnut #68452F, satin brass #AF8851.
Constraints: exactly one lamp; exactly the three quoted labels; decimal comma in "17,5"; correct diameter symbol Ø; no person, hand, reflection, furniture, room, logo, watermark, brand, title, claim, review, price, discount or urgency.
Avoid: 305 mm, 406 mm, 175 mm, 18 cm, 35 × 55 cm, 40 × 60 cm, extra measurements, English labels, text errors, feet or inches, variant B, fabric shade, cylindrical wooden base, missing chain, CGI.
```

Correctif typographique final exact :

```text
Use case: text-localization
Asset type: final square Shopify product-gallery dimensions image
Input image: the immediately preceding generated dimensions plate is the edit target.
Primary request: Change ONLY the bottom dimension label from "Ø 17.5 cm" to the exact French text "Ø 17,5 cm" using a decimal comma. Preserve every other pixel, layout choice, line, product detail, dimension and label unchanged.
Text (verbatim) that must remain exactly: top "Ø 30 cm"; left "40 cm"; bottom "Ø 17,5 cm".
Constraints: the bottom label must use a comma between 17 and 5; exactly three labels total; do not alter the lamp, its geometry, materials, chain, background, scale, framing, typography size, line placement or lighting; no added text, logo, watermark or object.
Avoid: "17.5", "175", extra labels, changed lamp, relighting, crop, layout shift.
```

Correctif final demandé par Raji :

```text
Use case: text-localization
Asset type: final square Shopify product-gallery dimensions image
Input image: the immediately preceding generated dimensions plate is the edit target.
Primary request: Remove ONLY the diameter symbol "Ø" and the following space from the top and bottom labels. Preserve every other pixel, layout choice, line, product detail, dimension and label unchanged.
Text (verbatim) that must remain exactly: top "30 cm"; left "40 cm"; bottom "17,5 cm". There must be no diameter symbol anywhere.
Constraints: exactly three labels total; keep the French decimal comma in "17,5 cm"; do not alter the lamp, its geometry, materials, chain, background, scale, framing, typography size, dimension lines, line placement or lighting; no added text, logo, watermark or object.
Avoid: "Ø", "17.5", "175", extra labels, changed lamp, relighting, crop, layout shift.
```

## Mode de génération

Les dix images sont générées une par une avec l'outil `imagegen` intégré. Les quatre photographies fournisseur validées sont jointes séparément à chaque appel comme verrous de produit. Les décors sont composés à partir de la recherche citée, sans reprise d'une photographie d'intérieur existante. Après génération : contrôle visuel individuel, contrôle des dimensions 1254 × 1254 et contrôle anti-doublon par hash. Toute dérive de variante, de géométrie, de texte ou de présence humaine entraîne une régénération ciblée.
