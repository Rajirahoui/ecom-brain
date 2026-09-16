# Palet — carrousel v1

> Série préparée le 2026-09-10 pour la fiche Shopify brouillon « Palet — Suspension disque LED, Ø 30 ou 40 cm ». Recherche préalable : [RECHERCHE-DECORS.md](./RECHERCHE-DECORS.md). Génération image-to-image avec l’outil `imagegen` intégré ; ne pas brancher au store avant validation de Raji.

## Livrables

1. `01-cover-fond-blanc.png` — packshot vert, une seule suspension, fond blanc pur, sans texte.
2. `02-paris-seventies-rouge.png` — salle à manger Paris seventies, rouge, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#1-paris-seventies--inox-wengé-et-rouge)
3. `03-japonisant-parisien-vert.png` — cuisine-repas japonisante parisienne, vert, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#2-japonisant-parisien--chêne-clair-inox-et-vert)
4. `04-provence-minerale-beige.png` — cuisine provençale minérale, beige, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#3-cuisine-provençale-minérale--chaux-pierre-et-beige)
5. `05-campagne-francilienne-vert.png` — salle à manger de campagne francilienne, vert, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#4-campagne-francilienne--chaux-chêne-et-vert)
6. `06-art-deco-parisien-rouge.png` — salle à manger Art déco parisienne, rouge, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#5-art-déco-parisien-réinterprété--laque-noyer-et-rouge)
7. `07-bureau-chromatique-beige.png` — bureau chromatique parisien, beige, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#6-bureau-chromatique-parisien--béton-ciré-plâtre-et-beige)
8. `08-bureau-brutaliste-vert.png` — bureau brutaliste tempéré, vert, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#7-bureau-brutaliste-tempéré--béton-acier-sablé-et-vert)
9. `09-dimensions-30.png` — packshot coté rouge, seules inscriptions `30 cm` et `9 cm`.
10. `10-dimensions-40.png` — packshot coté beige, seules inscriptions `40 cm` et `9 cm`.

Total attendu : exactement dix fichiers PNG carrés de 1254 × 1254 px.

## Verrou produit commun

- Produit : suspension Palet AliExpress `1005008554761179`, en métal, avec câble noir.
- Géométrie exacte : disque circulaire plat et très fin, dessus légèrement bombé et bord extérieur arrondi ; diffuseur blanc circulaire continu et encastré sur toute la face inférieure ; sphère centrale posée au sommet du disque ; câble noir vertical entrant au sommet de la sphère.
- La sphère supérieure est **rouge sur les trois finitions vendables**. Elle ne change jamais de couleur.
- Finitions vendables uniquement : disque vert + sphère rouge ; disque rouge + sphère rouge ; disque beige + sphère rouge.
- La finition blanche avec sphère chromée visible dans la sixième photo fournisseur est une référence négative, non vendable : ne jamais la générer.
- Tailles sourcées : `Ø 30 × H 9 cm` et `Ø 40 × H 9 cm`. Câble : `140 cm`. Aucune autre cote n’est affichable.
- Chaque décor montre **exactement une suspension**. Aucun doublon, reflet formant un faux second exemplaire, applique, lampadaire ou autre suspension.
- Aucune personne. Aucun texte sur les scènes 01 à 08. Aucun logo, filigrane, nom de marque, avis, note, prix, remise, compteur ou urgence.

## Références produit jointes

Chaque génération reçoit les cinq mêmes entrées :

1. `contact-sheet.png` — planche temporaire contenant les six photos fournisseur, utilisée comme verrou global de silhouette, variantes et angles ;
2. `01.jpg` — gros plan frontal vert, verrou principal du bord, du bombé, de la sphère rouge et du diffuseur ;
3. `02.jpg` — beige en situation, verrou d’échelle et de profil ;
4. `03.jpg` — vert, beige et rouge ensemble, verrou des trois coloris vendables ;
5. `04.jpg` — vues beige en plongée, verrou du disque circulaire et de la liaison sphère-disque.

La planche inclut `06.jpg` uniquement pour compléter l’observation des volumes. Sa finition blanche à sphère chromée est explicitement interdite et doit être ignorée.

## Direction des prompts

- Format carré 1:1, intention finale 1254 × 1254 px, photographie éditoriale d’intérieur photoréaliste.
- Les références fournisseur servent uniquement de verrou produit ; leurs pièces, compositions, accessoires, textes et éventuelles marques ne sont jamais repris.
- Sept familles architecturales distinctes, recomposées à partir des sources de [RECHERCHE-DECORS.md](./RECHERCHE-DECORS.md).
- Une seule suspension par scène, verticalement alignée avec le centre d’une table, d’un îlot ou d’un bureau. Échelle domestique crédible : disque de 30 ou 40 cm, jamais monumental.
- Angle légèrement sous le disque sur les scènes lifestyle pour rendre visibles la finesse du profil, la sphère rouge et le diffuseur inférieur continu.
- Alternance clair/sombre, contemporain/patrimonial et organique/architectural ; même niveau de photographie premium sur toute la série.
- Lumière du Palet en blanc chaud ou blanc neutre selon la scène, sans halo brûlé ; balance avec une lumière naturelle crédible correspondant à l’heure indiquée.

## Prompts finaux exacts

### 01 — Cover fond blanc

```text
Use case: compositing
Asset type: square Shopify product-gallery cover
Input images: Image 1 is a contact sheet containing all six real supplier photos. Images 2-5 are enlarged real supplier locks for exact silhouette, profile, sold colors, red sphere, continuous underside diffuser and scale. Use every input only to preserve the exact Palet product. Do not reuse any supplier room, furniture, layout, text or watermark. The white-disc/chrome-sphere example visible only in Image 1 is a forbidden unsold finish and must be ignored.
Primary request: Create a clean photorealistic studio packshot of exactly one complete Palet pendant in the exact supplier green finish with the mandatory glossy red sphere, switched on, against a pure white seamless background.
Subject: preserve the supplier geometry exactly: one extremely thin flat circular metal disc with a subtly convex glossy top and softly rounded outer edge; one continuous recessed white luminous diffuser covering the underside; one centered glossy red sphere sitting directly on top of the disc; one thin straight black cable entering the top center of the red sphere. No canopy, no extra stem, no bulb, no ring, no holes, no ornament.
Composition/framing: square 1:1, final intent 1254 × 1254 px; slightly low frontal three-quarter view so the thin profile, complete circular rim, red sphere and continuous luminous underside are all clearly visible. Centered, entire product silhouette inside frame, product occupies about 72 percent of canvas. Only a short clean length of black cable continues upward and exits at the top center.
Lighting/mood: neutral high-end product photography, soft studio fill, diffuser glowing warm white without clipping, tiny soft grounding shadow only, pure white #FFFFFF background.
Constraints: exactly one suspension; exact supplier green disc and red sphere; no furniture, room, décor, props, people, hands, text, logo, brand, watermark, label, review, rating, price, discount, urgency or heavy shadow.
Avoid: white disc, chrome sphere, green sphere, beige sphere, thick UFO body, dome shade, visible bulb, canopy, second lamp, cropped rim, gray background, hard shadow, CGI plastic look.
```

### 02 — Paris seventies, rouge

[Recherche décor](./RECHERCHE-DECORS.md#1-paris-seventies--inox-wengé-et-rouge)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a contact sheet containing all six real supplier photos. Images 2-5 are enlarged supplier locks for the exact Palet silhouette, profile, sold colors, red sphere, continuous underside diffuser and scale. Preserve the real product only; never copy supplier rooms or embedded content. Ignore the forbidden white-disc/chrome-sphere finish visible in Image 1.
Primary request: Create an original photorealistic editorial photograph of a compact 1970s Paris dining room with exactly one red Palet pendant centered above a round smoked-glass dining table.
Scene/backdrop: one wall clad in brushed stainless-steel sheets with fine vertical joints, a full-height wenge storage wall with a small smoked-mirror niche, and a continuous warm-gray sealed screed floor. This must feel like a real 66 m² Paris apartment, not a large showroom.
Furniture/materials: round smoked-glass table on a restrained chrome pedestal, three low burnt-orange velvet dining chairs, one simple ceramic bowl. No bar, no alcohol, no clutter.
Product lock: exact supplier red metal disc and mandatory red sphere; extremely thin flat disc, subtly convex glossy top, softly rounded rim, continuous white underside diffuser, centered red sphere directly on the disc, thin vertical black cable. Actual domestic Ø 40 cm scale; never monumental.
Composition/framing: square 1:1, final intent 1254 × 1254; eye-level architectural three-quarter view, camera slightly below the disc so its continuous underside diffuser is visible. Pendant fully inside frame and visually dominant, aligned with the exact table center.
Lighting/mood: late autumn afternoon through an unseen side window, soft neutral daylight, pendant switched on in warm white, controlled reflections on steel and smoked glass, subtle filmic texture.
Color palette: brushed steel, dark wenge, warm concrete gray, burnt orange, exact supplier red.
Constraints: exactly one pendant and no other visible luminaire; no people; no text, logo, watermark, artwork signature, brand, review, rating, price, discount or urgency; original room only.
Avoid: two pendants, reflected duplicate lamp, beige Scandinavian room, industrial loft clichés, exposed pipes, brick wall, giant table, thick lamp body, chrome sphere, white disc, CGI.
```

### 03 — Japonisant parisien, vert

[Recherche décor](./RECHERCHE-DECORS.md#2-japonisant-parisien--chêne-clair-inox-et-vert)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a contact sheet of all six real supplier photos. Images 2-5 enlarge the exact Palet geometry, scale, sold colors, red sphere and continuous underside diffuser. Use them only as product locks. Do not reproduce supplier staging. Ignore the unsold white-disc/chrome-sphere example in Image 1.
Primary request: Create an original photorealistic editorial photograph of a small Paris kitchen-dining space with a restrained 1970s Japanese influence and exactly one green Palet pendant above a compact oval oak table.
Scene/backdrop: orthogonal custom cabinetry in pale oak, existing slim aluminum window frames, warm off-white mineral-plaster walls, matte oak floor, one low built-in bench upholstered in plain ecru wool.
Furniture/materials: compact oval pale-oak table, two curved timber chairs, one black stoneware vessel and one folded natural-linen runner only. No ikebana branch and no decorative overload.
Product lock: exact supplier green metal disc with mandatory glossy red sphere; extremely thin flat circular disc, subtle convex top, rounded outer edge, full continuous white underside diffuser, red sphere directly centered on top, one thin straight black cable. Credible Ø 30 cm scale.
Composition/framing: square 1:1, final intent 1254 × 1254; calm frontal three-quarter view. Pendant fully visible in the upper center and aligned with the oval table, camera slightly below the disc to reveal the luminous underside without thickening the profile.
Lighting/mood: overcast morning, diffuse neutral side light through the aluminum-framed window, pendant softly on in warm white, real oak grain and soft natural shadows.
Color palette: warm off-white, pale oak, soft aluminum gray, ecru, exact supplier green and red sphere.
Constraints: exactly one pendant; no additional light fixture; no people; no text, logo, watermark, brand, review, rating, price, discount or urgency; original interior only.
Avoid: generic Japandi showroom, zen spa, bamboo props, multiple pendants, white disc, chrome sphere, oversized lamp, floating sphere, thick dome, CGI.
```

### 04 — Provence minérale, beige

[Recherche décor](./RECHERCHE-DECORS.md#3-cuisine-provençale-minérale--chaux-pierre-et-beige)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a contact sheet containing all six real supplier photos. Images 2-5 are enlarged supplier product locks for exact Palet geometry, profile, sold variants, mandatory red sphere, continuous underside diffuser and scale. Do not copy any supplier room. Ignore the forbidden white-disc/chrome-sphere finish.
Primary request: Create an original photorealistic editorial photograph of a compact kitchen with dining corner in a restored Drôme Provençale bastide, showing exactly one beige Palet pendant above a short rectangular oak table.
Scene/backdrop: softly irregular ivory limewash walls, one shallow original ceiling vault, matte old terracotta floor tiles, a short limestone worktop, simple dark-oak lower kitchen fronts, one ecru linen curtain. No exterior view and no Mediterranean resort clichés.
Furniture/materials: short solid-oak table, three restrained rush-seat chairs, one handmade stoneware jug and two plain plates. Sparse lived-in styling.
Product lock: exact supplier beige metal disc with mandatory glossy red sphere; extremely thin flat circular disc with gently convex top and rounded edge, one uninterrupted white underside diffuser, red sphere centered directly on the disc, thin straight black cable. Credible Ø 40 cm scale.
Composition/framing: square 1:1, final intent 1254 × 1254; natural eye-level three-quarter view, pendant centered over the table and set against the limewash wall, full disc and sphere inside frame, slightly low viewing angle revealing the diffuser.
Lighting/mood: filtered summer midday from side shutters, warm natural bounce without overexposure, pendant on in warm white, tactile limewash, stone and terracotta texture.
Color palette: limestone ivory, muted terracotta, honey-brown oak, ecru linen, exact supplier beige and red sphere.
Constraints: exactly one pendant and no other visible light; no people; no text, logo, watermark, brand, review, rating, price, discount or urgency; original room only.
Avoid: arches to a blue sea, hotel styling, olive-tree cliché, blue-and-white tourism palette, extra pendants, chrome sphere, white disc, thick shade, giant fixture, CGI.
```

Correctif végétation final exact :

```text
Use case: precise-object-edit
Asset type: final square Shopify lifestyle product-gallery image
Input images: Image 1 is the edit target. Image 2 contains all six real supplier photos. Images 3-5 are enlarged supplier product locks and override Image 1 for exact Palet geometry, profile, beige finish, mandatory red sphere and continuous underside diffuser.
Primary request: Preserve the complete Drôme Provençale kitchen-dining architecture, camera angle, square composition, limewash walls, shallow vault, terracotta floor, limestone worktop, dark-oak cabinetry, oak table, rush chairs, warm midday light, exact beige Palet pendant, red sphere, glowing underside and all product proportions from Image 1. Change only the plant styling.
Correction: remove every olive branch, leafy branch and potted tree from the room, including the large floor pot on the left and the branches in the central jug. Replace the central jug with one low plain unglazed stoneware vessel containing no plant, and leave the left floor area clear. Keep the two plain plates and linen cloth. Do not add any new object elsewhere.
Product constraints: exactly one pendant; keep the exact extremely thin beige disc, subtle convex top, rounded edge, uninterrupted white underside diffuser, centered glossy red sphere directly on the disc and thin straight black cable. Do not alter its scale, position, lighting or color.
Constraints: no vegetation, no people, no text, logo, watermark, brand, review, rating, price, discount or urgency; no other visible light.
Avoid: olive tree, olive branches, flowers, plants, added décor, second pendant, white disc, chrome sphere, thick shade, changed room, changed product, CGI.
```

### 05 — Campagne francilienne, vert

[Recherche décor](./RECHERCHE-DECORS.md#4-campagne-francilienne--chaux-chêne-et-vert)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 contains all six real supplier photos in a contact sheet. Images 2-5 are enlarged locks for exact Palet silhouette, profile, three sold finishes, mandatory red sphere, continuous diffuser and real scale. Use references only for the product. Never reproduce supplier interiors. Ignore the white-disc/chrome-sphere unsold finish.
Primary request: Create an original photorealistic editorial dining room in a small restored country house in Île-de-France, with exactly one green Palet pendant centered above a round oak dining table.
Scene/backdrop: pale velvety limewash walls, sanded and revarnished solid-oak beams, oak floor laid in three visibly different plank widths, a compact under-stair kitchen in the background with bronze-lacquer lower fronts and a pale mineral worktop.
Furniture/materials: round patinated oak table, four simple vintage dining chairs upholstered in muted green-gray wool, one small brown wood sideboard and one plain ceramic plate. Rural through real material only, not themed props.
Product lock: exact supplier green disc and mandatory glossy red sphere; extremely thin flat circular metal disc, subtle convex top, rounded perimeter, continuous white luminous underside, sphere centered directly on top, thin vertical black cable. Credible Ø 30 cm scale.
Composition/framing: square 1:1, final intent 1254 × 1254; natural eye-level view, complete pendant silhouette in the upper middle, aligned with the center of the round table, camera slightly below disc level.
Lighting/mood: overcast Île-de-France morning, cool soft window light from one side, pendant warmly lit and creating a gentle pool on the oak tabletop, truthful patina and film grain.
Color palette: pale lime, medium oak, bronze brown, muted green-gray, exact supplier green and red sphere.
Constraints: exactly one pendant, no second or reflected duplicate; no people; no text, logo, watermark, brand, review, rating, price, discount or urgency; original room only.
Avoid: farmhouse signs, baskets and fake rustic clutter, Mediterranean villa, luxury manor scale, multiple lamps, white disc, chrome sphere, oversized product, CGI.
```

### 06 — Art déco parisien, rouge

[Recherche décor](./RECHERCHE-DECORS.md#5-art-déco-parisien-réinterprété--laque-noyer-et-rouge)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a contact sheet of the six real supplier photos. Images 2-5 enlarge the real Palet geometry, sold colors, red sphere, continuous underside diffuser and scale. Preserve the product exactly and use no supplier-room content. Ignore the forbidden white disc with chrome sphere.
Primary request: Create an original high-end editorial photograph of a Paris Haussmann dining room reinterpreted through restrained Art Deco and 1970s design, with exactly one red Palet pendant over an oval smoked-walnut dining table.
Scene/backdrop: preserved wall mouldings painted matte midnight blue, a low smoked-walnut panelled section, one simple aubergine-lacquer niche, oak chevron parquet, one narrow smoked mirror with plain edges. Patinated brass appears only on small cabinet pulls.
Furniture/materials: oval smoked-walnut table, four low chairs in deep brown-red velvet, one pale porcelain bowl. No bar, no alcohol, no chandelier, no candles.
Product lock: exact supplier red metal disc and red sphere; extremely thin flat circular disc with subtle convex gloss, rounded outer edge, one continuous recessed white underside diffuser, centered red sphere directly on disc, thin straight black cable. Credible Ø 40 cm scale.
Composition/framing: square 1:1, final intent 1254 × 1254; slightly low, symmetrical frontal three-quarter photograph. Pendant complete and central, diffuser visible, aligned with the oval table.
Lighting/mood: evening with faint cool blue exterior light behind plain sheer curtains, pendant warm white as the main visible source, restrained indirect fill from outside the frame, rich natural shadows.
Color palette: midnight blue, smoked walnut, aubergine, brown-red velvet, small patinated-brass accents, exact supplier red.
Constraints: exactly one pendant and no other visible luminaire; no people; no text, logo, watermark, brand, review, rating, price, discount or urgency; original interior only.
Avoid: casino, gilded palace, excessive brass, geometric wallpaper, candles, fireplace flames, second lamp, chrome sphere, white disc, thick UFO shape, CGI.
```

### 07 — Bureau chromatique, beige

[Recherche décor](./RECHERCHE-DECORS.md#6-bureau-chromatique-parisien--béton-ciré-plâtre-et-beige)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a contact sheet of all six real supplier photos. Images 2-5 are enlarged product locks for the exact Palet silhouette, profile, sold colors, red sphere, continuous underside diffuser and scale. Use them only to preserve the product. Do not copy supplier scenes. Ignore the unsold white-disc/chrome-sphere example.
Primary request: Create an original photorealistic editorial home-office photograph in a compact Paris attic apartment, with exactly one beige Palet pendant centered over a built-in stained-oak desk.
Scene/backdrop: a softly rounded plaster opening into the work niche, green polished concrete from floor to mid-wall, muted plum-purple mineral paint above, white ceiling, one roof window outside the crop providing side light.
Furniture/materials: curved built-in desk-console in stained oak, one tubular chrome chair with plain plum velvet seat, one small yellow modular shelf placed low in the background, one closed unbranded notebook and a plain ceramic pencil cup. No monitor, no legible documents.
Product lock: exact supplier beige metal disc with mandatory glossy red sphere; extremely thin flat circular disc, subtle convex top, softly rounded rim, uninterrupted white underside diffuser, centered sphere directly on top, thin vertical black cable. Credible Ø 30 cm scale.
Composition/framing: square 1:1, final intent 1254 × 1254; frontal architectural view with desk, chair and niche clearly establishing a home office. Pendant fully visible above the desk, camera slightly below the disc, vertical cable straight.
Lighting/mood: early afternoon neutral roof light from one side, pendant switched on in neutral white, horizontal color fields remain matte, chrome reflections realistic and limited.
Color palette: mineral green, muted plum, stained oak, chrome, small yellow accent, exact supplier beige and red sphere.
Constraints: exactly one pendant and no other visible lamp; no people; no text, logo, watermark, brand, review, rating, price, discount or urgency; original interior only.
Avoid: gaming setup, office tower, monitor glow, generic beige room, extra pendant, white disc, chrome sphere, thick shade, oversized fixture, CGI.
```

Correctif carnet final exact :

```text
Use case: precise-object-edit
Asset type: final square Shopify lifestyle product-gallery image
Input images: Image 1 is the edit target. Images 2-4 are real supplier product locks and override Image 1 only if needed to preserve the exact Palet geometry, beige finish, mandatory glossy red sphere and continuous underside diffuser.
Primary request: Preserve Image 1 completely: the compact Paris attic home office, square framing, plaster arch, plum and mineral-green walls, roof light, oak desk, chrome chair, yellow shelf, vegetation, framed abstract geometric artwork, lighting, exact beige Palet pendant, red sphere, cable, scale and position. Change only the notebook on the desk.
Correction: remove the notebook and every mark, letter, word or text-like glyph on it. Replace it with one completely plain, unmarked, closed plum-colored rectangular folio with no writing, no logo, no embossing, no seam label and no visible pages. Do not add or remove anything else.
Product constraints: exactly one pendant; preserve the extremely thin beige disc, subtle convex glossy top, rounded edge, continuous recessed white diffuser, centered glossy red sphere directly touching the disc and thin straight black cable. Do not alter product color, proportions, position or illumination.
Constraints: no people; no text of any kind anywhere; no letters; no logo; no watermark; no brand; no additional luminaire.
Avoid: writing, glyphs, notebook title, logo, signature, altered furniture, altered plants, changed artwork, second pendant, white disc, chrome sphere, beige sphere, thick shade, changed room, changed product, CGI.
```

### 08 — Bureau brutaliste tempéré, vert

[Recherche décor](./RECHERCHE-DECORS.md#7-bureau-brutaliste-tempéré--béton-acier-sablé-et-vert)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a contact sheet containing all six real supplier photos. Images 2-5 enlarge exact product locks for Palet geometry, scale, sold colors, mandatory red sphere and the continuous white underside diffuser. Preserve only the product; never reuse supplier rooms. Ignore the forbidden white-disc/chrome-sphere finish in Image 1.
Primary request: Create an original photorealistic editorial photograph of a compact residential study in a converted French loft, interpreting 2026 Brutalist Tide in a tempered domestic way, with exactly one green Palet pendant above a pale monolithic work table.
Scene/backdrop: one cast-concrete wall with fine formwork lines, charcoal volcanic-stone floor slabs, low blackened-oak built-in shelving, one narrow side window, normal domestic ceiling height. No vast penthouse and no industrial pipes.
Furniture/materials: compact pale limestone work table with softened rectangular corners, one charcoal wool armchair, two matte sandblasted-steel shelves, one small unglazed stoneware object. Sparse and functional.
Product lock: exact supplier green metal disc with mandatory glossy red sphere; extremely thin flat circular disc, subtly convex glossy top, rounded edge, continuous recessed white underside diffuser, centered red sphere directly touching disc, thin straight black cable. Credible Ø 40 cm scale.
Composition/framing: square 1:1, final intent 1254 × 1254; eye-level architectural three-quarter view, pendant fully visible and centered over the table, camera slightly below disc height to show the glowing underside.
Lighting/mood: blue hour, cool raking exterior light from the narrow window, pendant in warm white concentrated on the pale work surface, deep but readable shadows and authentic material texture.
Color palette: concrete gray, charcoal stone, pale limestone, blackened oak, sandblasted steel, exact supplier green and red sphere.
Constraints: exactly one pendant and no other visible luminaire; no people; no text, logo, watermark, brand, review, rating, price, discount or urgency; original room only.
Avoid: warehouse, exposed ducts, brick loft, monumental architecture, several lamps, white disc, chrome sphere, oversized product, thick dome, CGI.
```

Correctif accessoires final exact :

```text
Use case: precise-object-edit
Asset type: final square Shopify lifestyle product-gallery image
Input images: Image 1 is the edit target. Image 2 is a contact sheet of all six supplier photos. Images 3-5 are enlarged supplier product locks and override Image 1 for exact Palet geometry, scale, green finish, red sphere and continuous underside diffuser.
Primary request: Preserve the complete compact residential Brutalist study, square framing, concrete wall, charcoal stone floor, blackened-oak shelving, pale limestone table, chair, blue-hour light, exact green Palet pendant, mandatory red sphere, glowing underside, scale and position from Image 1. Change only the accessories.
Correction: remove the laptop and every electronic device, logo, book, book spine, document, plant, leafy branch and framed graphic from the entire image. Clear the tabletop except for one plain unmarked stoneware pencil cup. Clear the shelves except for one small unglazed abstract stoneware object with no writing. Keep all architecture and furniture unchanged.
Product constraints: exactly one pendant; preserve the extremely thin green disc, subtle convex glossy top, rounded edge, continuous recessed white diffuser, centered glossy red sphere directly touching the disc and thin straight black cable. Do not alter its color, proportions, position or lighting.
Constraints: no people, no text of any kind, no letters, no logo, no watermark, no brand, no electronics, no other visible luminaire.
Avoid: laptop, tablet, phone, books, paper, plants, artwork, added décor, second pendant, white disc, chrome sphere, thick shade, changed room, changed product, CGI.
```

### 09 — Dimensions, 30 cm

Prompt de génération exact :

```text
Use case: infographic-diagram
Asset type: square Shopify dimensions slide
Input images: Image 1 is a contact sheet containing all six real supplier photos. Images 2-5 are enlarged supplier locks for exact Palet silhouette, profile, sold colors, mandatory red sphere, continuous underside diffuser and scale. Use every input only to preserve the product. Ignore the forbidden white-disc/chrome-sphere finish.
Primary request: Create a clean photorealistic dimension packshot of exactly one red Palet pendant in the sourced Ø 30 × H 9 cm version, on a pure white studio background.
Subject: exact supplier geometry in strict side elevation: extremely thin flat circular red metal disc with subtly convex top and rounded outer edge, continuous white underside diffuser, centered glossy red sphere directly on top, thin black cable rising vertically and exiting the top edge. No canopy, bulb, stem, ring, holes or extra hardware.
Composition/framing: square 1:1, final intent 1254 × 1254 px; centered complete product with generous white margins, side elevation slightly low enough to show a narrow band of the continuous diffuser. One thin dark-gray horizontal dimension line with arrowheads spans the full widest disc below it. One thin dark-gray vertical dimension line with arrowheads spans only the product body from the bottom of the disc to the top of the red sphere, not the cable.
Text (verbatim): "Ø 30 cm" and "H 9 cm"
Typography: clean dark-gray sans-serif, large and mobile-legible; place "Ø 30 cm" centered below the horizontal line and "H 9 cm" beside the vertical line. Render each exact label once. No other text or number.
Lighting/mood: neutral soft studio light, tiny soft shadow only, pure white #FFFFFF.
Constraints: only the two exact text labels are visible; exact red disc and red sphere; one product; no people, furniture, décor, title, caption, cable measurement, logo, watermark, badge, price, discount or urgency.
Avoid: wrong diameter, H 12 cm, 140 cm label, extra measurement, white disc, chrome sphere, green sphere, perspective distortion, thick product, cut cable, CGI.
```

Correctif typographique final exact :

```text
Use case: text-localization
Asset type: final square Shopify dimensions slide
Input images: Image 1 is the edit target. Images 2-5 are real supplier product locks for exact Palet geometry and must not change.
Primary request: Change only the two measurement labels in Image 1. Replace the horizontal label "Ø 30 cm" with exactly "30 cm". Replace the vertical label "H 9 cm" with exactly "9 cm".
Text (verbatim): "30 cm" and "9 cm"
Typography and layout: preserve the same clean dark-gray sans-serif type, size, alignment, spacing, horizontal arrow and vertical arrow. Keep the horizontal line spanning the disc and the vertical line spanning the complete product body from the lowest bottom surface of the disc to the top of the red sphere.
Constraints: remove the diameter symbol completely; remove the letter H completely; the only text or numbers anywhere are exactly "30 cm" and "9 cm", each once. Preserve the red Palet, red sphere, cable, pure white background, lighting and geometry unchanged.
Avoid: Ø, O with stroke, H, D, multiplication sign, extra symbol, extra number, extra text, changed arrow, changed product, logo, watermark.
```

### 10 — Dimensions, 40 cm

Prompt de génération exact :

```text
Use case: infographic-diagram
Asset type: square Shopify dimensions slide
Input images: Image 1 is a contact sheet containing all six real supplier photos. Images 2-5 are enlarged supplier locks for exact Palet silhouette, profile, sold colors, mandatory red sphere, continuous underside diffuser and scale. Use every input only to preserve the product. Ignore the forbidden white-disc/chrome-sphere finish.
Primary request: Create a clean photorealistic dimension packshot of exactly one beige Palet pendant in the sourced Ø 40 × H 9 cm version, on a pure white studio background.
Subject: exact supplier geometry in strict side elevation: extremely thin flat circular beige metal disc with subtly convex top and rounded outer edge, continuous white underside diffuser, centered glossy red sphere directly on top, thin black cable rising vertically and exiting the top edge. No canopy, bulb, stem, ring, holes or extra hardware.
Composition/framing: square 1:1, final intent 1254 × 1254 px; centered complete product with generous white margins, side elevation slightly low enough to show a narrow band of the continuous diffuser. One thin dark-gray horizontal dimension line with arrowheads spans the full widest disc below it. One thin dark-gray vertical dimension line with arrowheads spans only the product body from the bottom of the disc to the top of the red sphere, not the cable.
Text (verbatim): "Ø 40 cm" and "H 9 cm"
Typography: clean dark-gray sans-serif, large and mobile-legible; place "Ø 40 cm" centered below the horizontal line and "H 9 cm" beside the vertical line. Render each exact label once. No other text or number.
Lighting/mood: neutral soft studio light, tiny soft shadow only, pure white #FFFFFF.
Constraints: only the two exact text labels are visible; exact beige disc and red sphere; one product; no people, furniture, décor, title, caption, cable measurement, logo, watermark, badge, price, discount or urgency.
Avoid: wrong diameter, H 12 cm, 140 cm label, extra measurement, white disc, chrome sphere, beige sphere, perspective distortion, thick product, cut cable, CGI.
```

Correctif typographique et flèche verticale final exact :

```text
Use case: precise-object-edit
Asset type: final square Shopify dimensions slide
Input images: Image 1 is the beige Ø 40 cm edit target. Image 2 is the approved red 30 cm dimensions slide and is a layout reference for the correct full-height vertical arrow. Images 3-5 are real supplier locks and override every other input for exact beige Palet geometry and mandatory red sphere.
Primary request: Preserve Image 1's centered beige Palet, red sphere, cable, pure white background, lighting, horizontal dimension line and overall square framing. Correct the vertical arrow to match Image 2's logic, and simplify both labels.
Dimension correction: the vertical dark-gray arrow must span the complete product body, with its lower arrowhead aligned to the lowest bottom surface of the disc and its upper arrowhead aligned to the top of the red sphere. It must not include any cable. Keep the horizontal arrow spanning the full widest disc.
Text replacement: replace "Ø 40 cm" with exactly "40 cm". Replace "H 9 cm" with exactly "9 cm".
Text (verbatim): "40 cm" and "9 cm"
Constraints: remove the diameter symbol completely; remove the letter H completely; only "40 cm" and "9 cm" may appear, each exactly once. Preserve the beige disc, red sphere, thin profile, continuous white underside diffuser and cable unchanged.
Avoid: Ø, O with stroke, H, D, multiplication sign, extra symbol, extra number, arrow measuring sphere only, arrow ending at disc top, arrow including cable, changed product, white disc, chrome sphere, beige sphere, logo, watermark.
```

## Mode de génération

Génération image-to-image avec l’outil `imagegen` intégré. Les six photos fournisseur servent uniquement de verrou produit commun via une planche de contact et quatre agrandissements critiques. Les sept décors viennent de la recherche sourcée et sont recomposés sans reprise d’une photographie existante. Chaque sortie finale est contrôlée en grand, ramenée à 1254 × 1254 px si nécessaire, puis soumise au gate HALAL avant conservation dans ce dossier.
