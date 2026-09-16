# Atelier 27 — carrousel v3

> Série générée le 2026-09-10 avec l'outil `imagegen` intégré, à partir des huit photos fournisseur de l'abat-jour Temu `601100366703821`. Recherche préalable : [RECHERCHE-DECORS.md](./RECHERCHE-DECORS.md). Brouillon uniquement ; ne pas brancher au store avant validation de Raji.

## Livrables

1. `01-cover-fond-blanc.png` — suspension verte allumée, cadrée de près sur fond blanc pur, sans texte ; accessoires électriques de mise en situation.
2. `02-bauhaus-parisien-jaune-gris-bleu.png` — cuisine Bauhaus parisienne, exactement trois abat-jour jaune, gris et bleu côte à côte, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#1-bauhaus-parisien-compact--coloris-jaune-gris-et-bleu)
3. `03-seventies-inox-rose.png` — salon-salle à manger seventies inox, rose, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#2-seventies-inox-et-miroirs--coloris-rose)
4. `04-maison-campagne-kaki.png` — maison de campagne francilienne, kaki, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#3-maison-de-campagne-francilienne--coloris-kaki)
5. `05-cabane-atlantique-bleu-blanc-kaki.png` — cuisine atlantique bretonne, exactement trois abat-jour bleu, blanc et kaki côte à côte, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#4-cabane-atlantique-bretonne--coloris-bleu-blanc-et-kaki)
6. `06-chalet-retro-noir.png` — chalet rétro alpin, tout noir, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#5-chalet-retro-alpin--coloris-tout-noir)
7. `07-bistrot-fifties-vert-rose-jaune.png` — cuisine-bistrot fifties, exactement trois abat-jour vert, rose et jaune côte à côte, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#6-cuisine-bistrot-fifties--coloris-vert-rose-et-jaune)
8. `08-neo-folklore-noir-blanc.png` — entrée néo-folklore 2026, noir et blanc, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#7-neo-folklore-2026--coloris-noir-et-blanc)
9. `09-dimensions.png` — packshot vert coté, seule inscription : `27 cm`, sans symbole de diamètre.

## Verrou produit commun

- Produit vendu : **abat-jour seul**. Câble, rosace, douille E27 et ampoule ne sont que des accessoires de mise en situation dans la cover allumée et les sept scènes lifestyle.
- Géométrie réelle à conserver : dôme métallique peu profond et évasé, bord roulé légèrement relevé, col supérieur étroit avec exactement trois ouvertures hautes réparties autour de sa circonférence, petite ouverture centrale de fixation E27.
- À l'angle frontal retenu, deux ouvertures du col sont visibles et la troisième reste au dos. Une ouverture centrale frontale ou quatre ouvertures visibles entraînent le rejet.
- Diamètre réel : 27 cm. Sur la slide 09, la ligne horizontale matérialise le diamètre et l'inscription est uniquement `27 cm`, sans symbole. Aucune hauteur, aucun poids, aucune épaisseur ni autre cote n'est affichable.
- Coloris autorisés uniquement : jaune, gris, rose, kaki, noir et blanc, tout noir, blanc, bleu, vert.
- Zéro personne, texte lifestyle, marque, logo, watermark, avis, note, prix, remise, compteur ou urgence.

## Références produit jointes

Les huit fichiers fournisseur ont tous servi au verrou produit :

- `01-cd54259f.png`
- `02-5016a2a5.png`
- `03-5a3e1116.png`
- `04-09b786ea.png`
- `05-4b3bc0c4.png`
- `06-4afe11b6.png`
- `07-dcd905b5.png`
- `08-470f96ba.png`

Le moteur intégré accepte cinq fichiers de référence maximum. Les huit vues ont donc été réunies sans retouche dans une planche de contact temporaire, jointe à chaque génération comme `Image 1`. Les deux vues frontales et les deux vues de fixation les plus critiques ont aussi été jointes séparément en `Images 2-5`. La planche temporaire n'est pas un livrable.

## Direction des prompts

- Format carré 1:1, sortie native 1254 × 1254 px, photographie éditoriale photoréaliste.
- Régime varié : sept familles architecturales distinctes, toutes recomposées à partir des sources du fichier de recherche.
- Les scènes 02, 05 et 07 montrent exactement trois abat-jour côte à côte, de même taille, à même hauteur et avec entraxes réguliers ; les quatre autres scènes lifestyle montrent exactement un abat-jour.
- Échelle compacte crédible : chaque exemplaire représente un diamètre réel de 27 cm par rapport au meuble de référence.
- Implantation : environ 90 cm au-dessus d'un plan de cuisine et environ 105 cm au-dessus d'une table compacte.
- Les décors alternent clair/sombre, urbain/rural et patrimonial/contemporain.
- Anti-doublon visuel : la cover est un gros plan allumé ; la slide 09 est un abat-jour non monté coté ; la scène 08 est une entrée sans table, distincte de la salle à manger campagne.
- Aucun intérieur source n'est reproduit ; seules ses matières, ses associations chromatiques et sa logique d'éclairage sont transposées.

## Prompts finaux exacts

### 01 — Cover fond blanc

Prompt de génération exact :

```text
Use case: product-mockup
Asset type: square Shopify product-gallery cover
Input images: Image 1 is a contact sheet containing all eight real supplier photos; Images 2-5 are enlarged supplier locks for silhouette, colors, collar openings and E27 fixing. Use them only to preserve the exact Atelier 27 product. Do not reproduce supplier layouts, text or watermarks.
Primary request: Create a close-up photorealistic studio product photograph of exactly one Atelier 27 shade in the exact supplier green color, installed as a working pendant and switched on, against a pure white seamless background.
Subject: the exact shallow flared painted-metal dome, raised rolled rim, narrow upper collar with exactly three tall openings around its circumference, correct collar size and supplier proportions. Use the same low front three-quarter viewing angle as the supplier front photos so two collar openings are visible and the third remains hidden behind. A simple black braided cord, discreet compatible E27 socket and clear warm filament bulb may be visible only as staging accessories; the shade remains the unmistakable sold product.
Composition/framing: square 1:1, final intent 1254 × 1254 px; close product view, centered, complete silhouette with rim fully inside frame, product occupies about 75 percent of the canvas, no furniture or room.
Lighting/mood: bulb visibly on at warm 2700 K, warm light softly illuminating the pale underside and immediate white background; neutral soft studio fill keeps the exact green exterior and collar details clearly legible; subtle contact-free shadow only.
Color palette: pure white #FFFFFF, exact supplier green #648A66, restrained warm bulb glow.
Constraints: exactly one lamp; product geometry highest priority; lampshade alone is sold and electrical parts are staging only; no text, logo, brand, watermark, label, review, rating, price, discount, urgency or extra object; no people.
Avoid: unlit bulb, wide room view, furniture, heavy shadow, gray background, clipped rim, oversized collar, front-center collar opening, four openings, redesigned dome, extra shades, CGI.
```

Correctif géométrique final exact :

```text
Use case: precise-object-edit
Asset type: final square Shopify product-gallery cover
Input images: Image 1 is the edit target. Images 2-5 are real supplier references and override Image 1 for product geometry.
Primary request: Keep the pure white background, switched-on warm bulb, black braided cord, close framing, exact green color, lighting and overall composition of Image 1. Change only the viewing angle and upper collar geometry so the Atelier 27 shade matches the supplier photos exactly.
Product correction: rotate the shade to the supplier low front three-quarter angle. The narrow upper collar has exactly three tall openings distributed around its circumference; from this angle exactly TWO openings are clearly visible and the third is hidden at the rear. There must be no opening centered straight toward camera and no fourth opening. Preserve the exact shallow flared dome, raised rolled rim, collar height, collar width and product proportions from Images 2-5.
Constraints: exactly one fully visible working lamp, shade dominant and close, pure white seamless background; lampshade alone is sold and cord/socket/bulb are staging only; no text, logo, watermark, extra object or person.
Avoid: one center-front opening, three visible openings, four openings, altered dome, cropped rim, unlit bulb, room scene, furniture, CGI.
```

### 02 — Bauhaus parisien jaune, gris et bleu

[Recherche décor](./RECHERCHE-DECORS.md#1-bauhaus-parisien-compact--coloris-jaune-gris-et-bleu)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a contact sheet containing all eight real supplier photos; Images 2-5 are enlarged supplier locks for silhouette, variants and E27 fixing. Use every supplier view only to preserve the exact Atelier 27 product. Do not copy any supplier room, text, watermark or layout.
Primary request: Create an original photorealistic editorial photograph of a compact Bauhaus-inspired Paris kitchen with EXACTLY THREE Atelier 27 shades aligned side by side above a 180 cm kitchen island. Left to right colors: supplier yellow, supplier gray, supplier blue. All three must be the same Ø 27 cm size, same geometry, same mounting height and equally spaced in a perfectly straight horizontal row.
Scene/backdrop: matte chalk-white walls, one restrained yellow ceiling band, graphite kitchen fronts with small cross-shaped chrome handles, speckled full-body porcelain worktop and backsplash.
Furniture/materials: 180 cm pale birch island with clean worktop, three simple black leather and tubular chrome stools, restrained uncluttered styling.
Composition/framing: square 1:1, final intent 1254 × 1254 px; symmetrical frontal three-quarter architectural view; all three shades fully visible and dominant in the upper half, none cropped. Realferenz scale: each shade exactlybish Ø 27 cm, lower rims 90 cm above worktop, equal gaps.
Lighting/mood: late-morning cross-light around 4000 K, all three E27 bulbs at 3000 K, clean lived-in Paris apartment, subtle real shadows.
Color palette: chalk #F2F0E8, graphite #282A2B, chrome #BFC4C7, birch #D6B98A; exact supplier colors yellow #E0BC24, gray #B4B2AD, blue #79ADB8.
Product lock: preserve each copy exactly: shallow flared painted-metal dome, raised rolled rim, three tall upper collar openings around the circumference, correct collar size and real supplier proportions. No redesign or variation between the three copies.
Constraints: EXACTLY THREE shades and no fourth shade; strict left-to-right sequence yellow, gray, blue; shade alone is sold, cord/rose/socket/bulb are staging only; no copied interior; no people; no text, logo, watermark, review, rating, price, discount or urgency.
Avoid: single pendant, two pendants, four pendants, unequal sizes, staggered heights, color drift, Japandi, Mediterranean, brutalist, mineral kitchen, oversized pendants, extra holes, CGI.
```

### 03 — Seventies inox rose

[Recherche décor](./RECHERCHE-DECORS.md#2-seventies-inox-et-miroirs--coloris-rose)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a contact sheet containing all eight real supplier photos; Images 2-5 are enlarged supplier locks for silhouette, variants and E27 fixing. Use every supplier view only to preserve the exact Atelier 27 product. Do not copy supplier rooms, typography or layouts.
Primary request: Create an original high-end 1970s European salon-dining photograph with exactly one Atelier 27 shade in the supplier rose color, mounted on a simple compatible E27 pendant kit over a small round dining table.
Scene/backdrop: one smoked-mirror wall with fine joints, other walls pale peach mineral plaster, satin tobacco-brown resin floor.
Furniture/materials: round brushed-stainless-steel table, chrome pedestal, two low burnt-orange velvet chairs, smoked-mirror console, one restrained rust-pink geometric wool rug.
Composition/framing: square 1:1, final intent 1254 × 1254; editorial three-quarter view, no people; the shade fully visible and dominant but truthful. Lower rim about 105 cm over table, actual compact Ø 27 cm scale.
Lighting/mood: late autumn afternoon side light around 3800 K, bulb 2700 K, controlled reflections in steel and mirror, natural filmic texture.
Color palette: stainless #B8BCC0, smoked mirror #706C68, peach #E7B29E, tobacco #6B4635, burnt orange #C96432, exact supplier rose #D9828E.
Product lock: exact shallow flared metal dome, raised rolled rim, exactly three tall upper collar openings, correct collar size, painted metal texture and supplier proportions. No redesign.
Constraints: exactly one shade; shade alone sold; cable, rose, socket and bulb staging only; no people, no text, logo, watermark, brand, review, rating, price, discount or urgency; original scene only.
Avoid: brutalist penthouse, casino Art Deco, beige organic salon, oversized light, extra lampshades, altered dome, CGI shine.
```

### 04 — Maison de campagne kaki

[Recherche décor](./RECHERCHE-DECORS.md#3-maison-de-campagne-francilienne--coloris-kaki)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a contact sheet containing all eight real supplier photos; Images 2-5 are enlarged supplier locks for silhouette, variants and E27 fixing. Use every supplier view only to preserve the exact Atelier 27 product; never reuse supplier interiors or embedded text.
Primary request: Create an original photorealistic editorial dining room in a small restored country house in Île-de-France. Install exactly one Atelier 27 shade in the supplier kaki color on a simple compatible E27 pendant kit above a short oak farmhouse table.
Scene/backdrop: pale hand-applied limewash walls with slight irregularity, exposed sanded oak beams, solid oak floor in three plank widths, a small transition patch of genuine old terracotta tiles near the doorway.
Furniture/materials: patinated oak table, mismatched rush-seat chairs, brown vintage wood sideboard, one restrained woven striped textile. No Mediterranean arches.
Composition/framing: square 1:1, final intent 1254 × 1254; natural eye-level view; shade fully visible at compact real Ø 27 cm scale, lower rim about 105 cm above tabletop.
Lighting/mood: overcast morning side light around 4000 K from one window, bulb off or barely glowing at 2700 K, quiet truthful material texture.
Color palette: lime #E7E0D2, oak #9A704B, terracotta #A9563C, straw #C7A66B, brown #5B4435, exact supplier kaki #8D865F.
Product lock: preserve exactly the shallow flared painted-metal dome, slightly raised rolled rim, exactly three tall openings around the upper collar, correct collar scale and real proportions.
Constraints: one shade only; sold item is shade alone, electrical kit only staged; no people, text, logo, watermark, review, rating, price, discount, urgency or copied room.
Avoid: Mediterranean villa, Japandi, generic beige organic room, luxury staging, oversized pendant, extra holes or shades, fake rustic clutter.
```

### 05 — Cabane atlantique bleue, blanche et kaki

[Recherche décor](./RECHERCHE-DECORS.md#4-cabane-atlantique-bretonne--coloris-bleu-blanc-et-kaki)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a contact sheet of all eight real supplier photos; Images 2-5 are enlarged supplier locks for silhouette, colors and E27 fixing. Use all supplier views only to preserve the exact Atelier 27 product. Do not copy supplier interiors or any supplier text.
Primary request: Create an original photorealistic editorial photograph of an Atlantic coastal kitchen-dining room in Quiberon, Brittany, with EXACTLY THREE Atelier 27 shades aligned side by side above a long 190 cm breakfast island. Left to right colors: supplier blue, supplier white, supplier kaki. All three are identical Ø 27 cm products except color, mounted at the same height with perfectly even horizontal spacing.
Scene/backdrop: walls and partial ceiling clad in matte Nordic pine with soft pink undertones, wide gray-washed timber floorboards, one large restrained sea-facing window with blue-gray rainy horizon, no nautical props.
Furniture/materials: 190 cm blue-gray granite island with pale sky-gray breakfast surface, three light-wood rush-seat stools, muted wool plaid curtain, minimal everyday ceramics.
Composition/framing: square 1:1, final intent 1254 × 1254; balanced frontal three-quarter view. All three shades fully visible across the upper-middle of frame, none cropped. Each is compact real Ø 27 cm, lower rims 90 cm above island, equal gaps.
Lighting/mood: bright rainy afternoon, diffuse exterior 6000 K, all three bulbs at subtle 3000 K, warm/cool balance and realistic wet-sky softness.
Color palette: pink pine #C9A68F, granite #7C858A, gray wood #8A8076, sand #D7C28B; exact supplier blue #79ADB8, white #EEEAE2, kaki #8D865F.
Product lock: every copy keeps the exact shallow flared metal dome, raised rolled rim, three tall upper collar openings openings around the circumference, correct collar size, painted finish and supplier proportions. No differences in shape or scale.
Constraints: EXACTLY THREE shades, no fourth; strict left-to-right blue, white, kaki; shadefangs alone sold, electrical kits staging only; no people, no text, logo, watermark, review, rating, price, discount or urgency; original room.
Avoid: single/two/four pendants, unequal heights, oversized shades, Mediterranean villa, beach clichés, shells, anchors, extra holes, CGI.
```

### 06 — Chalet rétro noir

[Recherche décor](./RECHERCHE-DECORS.md#5-chalet-retro-alpin--coloris-tout-noir)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a contact sheet of all eight supplier photos; Images 2-5 enlarge the real product silhouette, variants and E27 fixing. Use every supplier view only as a product lock. Ignore source-room compositions and text.
Primary request: Create an original photorealistic editorial photograph of a compact retro Alpine chalet game-and-reading nook in Europe. Install exactly one Atelier 27 shade in the supplier all-black finish on a simple compatible E27 pendant kit above a small square game table.
Scene/backdrop: matte cedar wall cladding, large blue-gray slate floor slabs, lighter timber ceiling, a high horizontal window with soft snow glow.
Furniture/materials: small square travertine table, built-in bench upholstered in muted cobalt-and-brown wool plaid, two vintage cognac leather chairs, one striped linen cushion.
Composition/framing: square 1:1, final intent 1254 × 1254; eye-level three-quarter view, the shade fully visible and graphically silhouetted. Actual compact Ø 27 cm scale, lower rim about 105 cm above table.
Lighting/mood: winter blue hour, diffuse 6500 K window light, bulb 2700 K, restrained secondary lighting, cinematic but natural.
Color palette: cedar #7B5A43, slate #48545E, travertine #C4AF8D, cognac #9A5D36, cobalt #31558C, exact supplier black #242321.
Product lock: preserve the exact shallow flared metal dome, raised rolled rim, exactly three tall upper collar openings, correct collar size, matte painted metal and real proportions.
Constraints: exactly one shade; sold item is shade alone; cord, rose, socket and bulb only staged; no people, text, logo, watermark, review, rating, price, discount or urgency.
Avoid: brutalist penthouse, giant chalet hall, antlers, fake luxury, oversized lamp, altered geometry, extra holes or lights, CGI.
```

### 07 — Cuisine-bistrot fifties verte, rose et jaune

[Recherche décor](./RECHERCHE-DECORS.md#6-cuisine-bistrot-fifties--coloris-vert-rose-et-jaune)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a contact sheet of all eight real supplier photos; Images 2-5 enlarge supplier locks for the exact silhouette, colors and E27 fixing. Use all supplier views only to preserve the Atelier 27 product. Never reproduce supplier rooms or text.
Primary request: Create an original photorealistic editorial urban European kitchen that mixes a 1950s American diner with a restrained French-bistro banquette. Install EXACTLY THREE Atelier 27 shades aligned side by side above a straight 180 cm dining counter. Left to right colors: supplier green, supplier rose, supplier yellow. All three must have identical Ø 27 cm geometry and size, equal mounting height and even horizontal spacing.
Scene/backdrop: upper walls ivory, matte coral wainscot, continuous petrol-blue resin floor.
Furniture/materials: coral-pink MDF kitchen fronts, dark gray faux-marble worktop with amber veining, curved brown timber brasserie banquette behind the counter, three simple tubular stools, minimal non-dominant brass details.
Composition/framing: square 1:1, final intent 1254 × 1254; nearly frontal editorial view so the row is unmistakable. All three shades fully visible in the upper half, none cropped. Each compact real Ø 27 cm, lower rims 90 cm above counter, equal gaps.
Lighting/mood: early evening with last natural light around 4500 K, all three bulbs at 3000 K, clear appetizing exposure and genuine material texture.
Color palette: ivory #F2E8D8, coral #C9675A, petrol blue #345E68, brown wood #714B35, amber #B77B3B; exact supplier green #648A66, rose #D9828E, yellow #E0BC24.
Product lock: preserve each product exactly: shallow flared painted-metal dome, raised rolled rim, three tall upper collar openings around circumference, correct collar scale and supplier proportions. No shape variation between copies.
Constraints: EXACTLY THREE shades and no fourth; strict left-to-right green, rose, yellow; shade alone sold, electrical kits staging only; no people; no text, logo, watermark, review, rating, price, discount or urgency; original interior.
Avoid: single/two/four pendants, staggered heights, unequal sizes, generic café signage, restaurant branding, Art Deco casino, mineral kitchen, oversized pendants, extra holes, CGI.
```

### 08 — Entrée néo-folklore noir et blanc

[Recherche décor](./RECHERCHE-DECORS.md#7-neo-folklore-2026--coloris-noir-et-blanc)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a contact sheet of all eight real supplier photos; Images 2-5 enlarge locks for exact silhouette, variants and E27 fixing. Use all supplier views only to preserve the Atelier 27 product. Do not reuse supplier rooms, text or layout.
Primary request: Create an original photorealistic editorial entrance hall in a French townhouse interpreting Maison&Objet 2026 Neo-Folklore through restrained contemporary craft. Install exactly one Atelier 27 shade in the real supplier black-and-white variant, black exterior and light white interior, as the central ceiling light of the entry.
Scene/backdrop: a narrow but airy entrance with one hand-troweled rose-brown clay-plaster wall, other walls chalk white, artisanal terracotta-tile floor with irregular setting and pale joints, a compact straight oak staircase at the back. No dining room and no dining table.
Furniture/materials: slim solid-elm console against one side wall, one hand-painted storage chest in muted cobalt and madder red, restrained carved wooden coat pegs, one crackle-glazed ceramic vessel and one striped linen runner. Sparse, useful and lived-in, never rustic-theme décor.
Composition/framing: square 1:1, final intent 1254 × 1254; frontal architectural perspective down the entry, pendant fully visible near the upper center, compact real 27 cm diameter, lower rim about 210 cm above the floor; console and stairs establish scale without sitting directly under the shade.
Lighting/mood: diffuse winter morning around 5000 K entering from an unseen side window, bulb softly on at 2700 K and reflected by the white interior, natural texture and balanced exposure.
Color palette: clay #A86F5F, terracotta #A9553B, elm #9B6B43, muted cobalt #49677A, madder #8A3F3C, chalk #ECE8DF, exact supplier black/white #292724/#EAE7E1.
Product lock: preserve exactly the shallow flared painted-metal dome, raised rolled rim, three tall upper collar openings around the circumference, correct small collar, real proportions and bicolor finish. No redesign.
Constraints: exactly one shade; shade alone sold, cord/rose/socket/bulb staging only; no person, dining table, dining chairs, text, logo, watermark, review, rating, price, discount or urgency; original scene only.
Avoid: previous dining-room composition, farmhouse table, Mediterranean villa, generic rustic farmhouse, boho clutter, theme-park folklore, beige organic room, oversized lamp, extra holes or shades, CGI.
```

### 09 — Dimensions

Prompt de génération exact :

```text
Use case: infographic-diagram
Asset type: square Shopify dimensions slide
Input images: Image 1 is a contact sheet containing all eight supplier photos; Images 2-5 are enlarged supplier locks for exact silhouette, collar openings and E27 fixing. Use them only to preserve the exact Atelier 27 product and verified geometry.
Primary request: Create a clean photorealistic dimension packshot of exactly one unmounted Atelier 27 metal lampshade alone in the exact supplier green color on pure white, shown from a strict low side-elevation profile that is clearly different from the frontal cover image.
Subject: exact shallow flared metal dome, raised rolled rim, narrow upper collar with three tall openings around its circumference, correct small central E27 fixing opening and real supplier proportions. No cord, ceiling rose, socket, bulb, retaining ring or hardware.
Composition/framing: square 1:1, final intent 1254 × 1254 px; centered complete side silhouette with generous white margins. A single thin dark-gray horizontal dimension line with arrowheads runs beneath the full widest outer rim, from the left outer edge to the right outer edge.
Text (verbatim): "27 cm"
Typography: one clean dark-gray sans-serif label centered below the single horizontal line, large and perfectly legible; render exactly once. Do not use the diameter symbol.
Lighting/mood: neutral studio light, minimal soft contact shadow, pure white background.
Constraints: the only text or number anywhere is exactly "27 cm"; no diameter symbol, no height, weight, thickness, E27, product name or second measurement; product identity highest priority; lampshade alone is sold; no people, logos, watermarks, badges, price, discount, urgency or extra object.
Avoid: frontal three-quarter cover composition, lit bulb, cord, vertical arrows, height measurements, multiple dimensions, title, caption, icons, room decor, redesigned collar, oversized fixing hole, CGI.
```

Correctif géométrique final exact :

```text
Use case: precise-object-edit
Asset type: final square Shopify dimensions slide
Input images: Image 1 is the edit target. Images 2-5 are real supplier references and override Image 1 for product geometry.
Primary request: Preserve the white background, unmounted green shade, horizontal arrow line, the single exact text “27 cm”, typography, lighting and generous framing of Image 1. Change only the product angle and upper collar geometry to match the supplier photos.
Product correction: use a low oblique side three-quarter profile, distinct from the installed illuminated cover. The collar has exactly three tall openings around its circumference; from the chosen angle exactly TWO openings are visible and the third is hidden behind. No opening may sit centered straight toward camera. Preserve the exact shallow flared dome, raised rolled rim, collar scale and supplier proportions from Images 2-5. Keep the width line aligned to the widest outside rim.
Constraints: the only text anywhere is exactly “27 cm”; no diameter symbol, no other measurement, no cord, socket, bulb, hardware, logo, watermark, extra object or person.
Avoid: one center-front opening, three visible openings, four openings, frontal cover composition, height dimension, extra text, redesigned product, CGI.
```

## Mode de génération

Génération image-to-image avec l'outil `imagegen` intégré. Les huit photos fournisseur ont servi uniquement de verrou produit. Les décors ont été composés à partir de la recherche citée, sans reprise d'une photographie d'intérieur existante.
