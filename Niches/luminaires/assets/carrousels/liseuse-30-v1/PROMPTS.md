# Liseuse 30 — carrousel v1

> Série préparée le 2026-09-10 pour génération avec l'outil `imagegen` intégré, à partir des quatre photos fournisseur qui montrent le modèle WD256 doré retenu (`01.jpg`, `04.jpg`, `05.jpg`, `06.jpg`). Recherche préalable : [RECHERCHE-DECORS.md](./RECHERCHE-DECORS.md). Brouillon uniquement ; ne pas brancher au store avant validation de Raji.

## Livrables

1. `01-cover-fond-blanc.png` — un exemplaire doré seul sur blanc pur, sans texte.
2. `02-parisien-noyer-travertin-dore.png` — chambre parisienne noyer et travertin, exactement deux appliques dorées. [Recherche décor](./RECHERCHE-DECORS.md#1-parisien-noyer-et-travertin--deux-appliques)
3. `03-brutalisme-doux-parisien-dore.png` — chambre brutaliste douce en béton et chêne grisé, exactement deux appliques dorées. [Recherche décor](./RECHERCHE-DECORS.md#2-brutalisme-doux-parisien--deux-appliques)
4. `04-art-deco-contemporain-dore.png` — chambre Art déco contemporaine bleu nuit et bordeaux, exactement deux appliques dorées. [Recherche décor](./RECHERCHE-DECORS.md#3-art-déco-contemporain--deux-appliques)
5. `05-neo-folklore-europeen-dore.png` — chambre néo-folklore en argile, chêne sculpté et laine, exactement deux appliques dorées. [Recherche décor](./RECHERCHE-DECORS.md#4-néo-folklore-européen--deux-appliques)
6. `06-couloir-mineral-in-materia-dore.png` — couloir minéral en argile et calcaire, exactement une applique dorée. [Recherche décor](./RECHERCHE-DECORS.md#5-couloir-minéral-in-materia--une-applique)
7. `07-coin-lecture-seventies-inox-dore.png` — coin lecture seventies, inox, laque olive et cognac, exactement une applique dorée. [Recherche décor](./RECHERCHE-DECORS.md#6-coin-lecture-seventies-inox-et-laque--une-applique)
8. `08-mur-nu-nordic-craft-dore.png` — grand mur clair Nordic craft, exactement une applique dorée. [Recherche décor](./RECHERCHE-DECORS.md#7-mur-nu-nordic-craft-clair--une-applique)
9. `09-escalier-saint-germain-dore.png` — escalier travertin, verre et chêne, exactement une applique dorée. [Recherche décor](./RECHERCHE-DECORS.md#8-escalier-saint-germain-travertin-et-verre--une-applique)
10. `10-dimensions.png` — un exemplaire doré coté avec les seules valeurs `30 cm`, `Ø 4 cm`, `10 cm`, `12 cm`.

## Verrou produit commun

- Modèle unique : celui des références fournisseur `01.jpg`, `04.jpg`, `05.jpg` et de l'exemplaire entièrement doré à droite de `06.jpg`.
- Géométrie fixe : platine murale circulaire et peu épaisse ; petit spot de lecture orientable en cylindre court fixé directement sur la platine et dirigé vers le bas ; point de sortie du câble distinct sur la même platine ; câble noir vertical très fin ; long cylindre pendant de 30 cm, étroit, en métal doré avec rainures verticales fines ; deux minces bagues diffusantes blanches près de son extrémité et un embout diffusant blanc ; deux sources lumineuses simultanément visibles.
- Finition unique : doré laiton brossé sur toutes les pièces métalliques. Aucune pièce noire hors câble électrique fin ; aucune variante noir-et-doré.
- Le petit spot orientable fait partie du produit et ne doit jamais disparaître. Il reste distinct du cylindre suspendu.
- `02.jpg` et `03.jpg` sont des modèles interdits : aucune platine plate sans spot, aucun col tubulaire cintré, aucun long cylindre lisse reproportionné.
- Échelle : applique murale compacte lue à hauteur d'épaule ; le cylindre suspendu mesure réellement 30 cm et ne devient ni suspension de plafond ni grande lampe décorative.
- Aucune personne, femme ou visage ; aucune œuvre, affiche, signature, photo, texte décoratif, marque, logo ou filigrane.
- Aucun avis, note, prix, remise, urgence, badge ou chiffre. Seule la slide 10 porte du texte, limité aux quatre cotes sourcées.
- Les quatre références servent uniquement à préserver le produit. Leurs pièces, murs, meubles, tableaux, affiches, compositions, textes et artefacts ne doivent jamais être reproduits.

## Références produit jointes

Chaque génération reçoit séparément les quatre fichiers suivants :

- `Niches/luminaires/assets/products/ae-1005008174845403/01.jpg` — verrou de la platine ronde, du petit spot orientable, du câble et du cylindre doré ; ignorer l'affiche en arrière-plan.
- `Niches/luminaires/assets/products/ae-1005008174845403/04.jpg` — verrou de la géométrie complète et des deux faisceaux ; ignorer le tableau signé et toute la chambre.
- `Niches/luminaires/assets/products/ae-1005008174845403/05.jpg` — verrou de l'usage réel en paire symétrique.
- `Niches/luminaires/assets/products/ae-1005008174845403/06.jpg` — seul l'exemplaire entièrement doré de droite est une référence ; ignorer les deux variantes de gauche.

## Direction des prompts

- Format carré 1:1, intention finale native `1254 × 1254 px`, photographie éditoriale photoréaliste.
- Cover et dimensions : exactement un exemplaire. Slides 02 à 05 : exactement deux exemplaires strictement identiques, symétriques et à la même hauteur autour d'une tête de lit. Slides 06 à 09 : exactement un exemplaire.
- Régime varié : huit familles architecturales réellement distinctes, recomposées à partir de [RECHERCHE-DECORS.md](./RECHERCHE-DECORS.md), jamais une même pièce recolorée.
- Les décors alternent clair/sombre, patrimonial/contemporain et organique/architectural. Le laiton brossé et le traitement photographique premium font la cohérence de série.
- Aucun texte sur les neuf premières slides. Le décor ne contient pas non plus de titre de livre, affiche, signalétique, écran, photographie ou œuvre lisible.
- Priorité de génération : géométrie produit > nombre d'exemplaires > finition dorée > implantation crédible > décor.

## Prompts finaux exacts

### 01 — Cover fond blanc

```text
Use case: product-mockup
Asset type: square Shopify product-gallery cover
Input images: Images 1-4 are real supplier photographs. Images 1, 2 and 3 show the accepted all-gold WD256 product; in Image 4 use ONLY the all-gold fixture on the far right. Use the references only to preserve the exact product. Never reproduce their rooms, poster, signed artwork, typography or layouts.
Primary request: Create a close, photorealistic studio packshot of exactly ONE complete accepted WD256 wall light in brushed brass gold, isolated against a pure white seamless background.
Subject: exact thin circular wall plate; exact short adjustable cylindrical reading spotlight mounted directly on that plate and aimed down; separate cable exit on the same plate; very thin straight black cable; exact slim 30 cm vertically suspended brushed-brass cylinder with fine vertical fluting, two narrow white illuminated rings near its lower end and one white diffusing end cap. Both light sources are visibly on but controlled. Preserve every proportion and spacing from the accepted supplier references.
Composition/framing: square 1:1, final intent 1254 × 1254 px; straight-on slight three-quarter product view, entire wall plate, arm, cable and hanging cylinder fully inside frame; product occupies about 72 percent of the canvas; generous clean white margin; no wall texture, furniture or room.
Lighting/mood: neutral high-end studio fill with soft brushed-metal highlights; warm light only from the two real product sources; minimal feather-light grounding shadow, no heavy cast shadow.
Color palette: pure white #FFFFFF, brushed brass #B38A4A, white diffusers, only the hairline cable is black.
Constraints: EXACTLY ONE complete fixture; exact accepted WD256 geometry is the highest priority; two distinct light sources; brushed-brass gold finish on every metal part; no text, logo, watermark, label, review, rating, price, discount, urgency, extra object, artwork or person.
Avoid: the rejected flat plate without reading spot, bent black gooseneck, long smooth cylinder, black or black-and-gold variant, missing adjustable spot, ceiling pendant, redesigned proportions, extra fixture, gray background, heavy shadow, CGI.
```

### 02 — Parisien noyer et travertin doré

[Recherche décor](./RECHERCHE-DECORS.md#1-parisien-noyer-et-travertin--deux-appliques)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-4 are real supplier references for the accepted all-gold WD256 wall light. In Image 4 use ONLY the all-gold fixture on the far right. They lock product geometry and finish only. Do not reproduce any supplier room, poster, signed artwork, text or layout.
Primary request: Create an original photorealistic editorial bedroom in a compact Paris apartment with EXACTLY TWO identical accepted WD256 wall lights in brushed brass gold, installed symmetrically at the same height on either side of a double headboard.
Scene/backdrop: warm ivory mineral-plaster wall with a low field of narrow smoked-walnut battens behind the bed; honey oak point-de-Hongrie parquet; no wall art.
Furniture/materials: low cream bouclé upholstered bed, identical floating smoked-walnut bedside shelves with thin ivory-travertine tops, sand and ecru linen bedding, restrained uncluttered styling.
Composition/framing: square 1:1, final intent 1254 × 1254 px; balanced frontal three-quarter architectural view; both complete fixtures fully visible and dominant, perfectly aligned and equally spaced from the centered headboard; believable compact 30 cm cylinder scale at shoulder height; no people.
Lighting/mood: late-afternoon side daylight around 4000 K; both real light sources on each fixture at warm 2700 K; focused spot beams point toward the two bedside shelves; subtle filmic texture.
Color palette: ivory #EAE4D8, walnut #5A3B2A, travertine #D7C4A5, sand #C7B59B, brushed brass #B38A4A.
Product lock: every copy keeps the exact circular plate, short adjustable down-facing spotlight, separate cable exit, hairline black cable, slim fluted 30 cm hanging cylinder, two narrow white rings and white diffuser end cap. The two copies are identical in size, finish, orientation and light color.
Constraints: EXACTLY TWO fixtures and no third; all metal brushed-brass gold; no black fixture; no text anywhere, logos, watermarks, books with readable titles, artwork, photographs, mirrors, reviews, ratings, prices, discounts or urgency.
Avoid: asymmetry, different heights, unequal products, oversized pendants, ceiling suspension, missing spot arm, generic beige hotel, ornate Haussmannian overload, copied interior, CGI.
```

### 03 — Brutalisme doux parisien doré

[Recherche décor](./RECHERCHE-DECORS.md#2-brutalisme-doux-parisien--deux-appliques)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-4 are real supplier locks for the accepted all-gold WD256 wall light; in Image 4 use ONLY the all-gold fixture on the right. Preserve product only and never reuse supplier interiors, poster, signed artwork, text or composition.
Primary request: Create an original photorealistic soft-brutalist Paris bedroom with EXACTLY TWO identical accepted WD256 wall lights in brushed brass gold, mounted symmetrically at the same height beside a centered headboard.
Scene/backdrop: real sanded raw concrete wall with visible aggregate and subtle tonal irregularity, not faux panels; industrial solid gray-oak parquet flooring; no artwork.
Furniture/materials: low charcoal wool headboard, identical monolithic Roman-travertine bedside blocks, stone-gray linen coverlet and exactly one small oxide-red plain cushion; no exposed pipes or brick.
Composition/framing: square 1:1, final intent 1254 × 1254 px; near-frontal eye-level view; both fixtures complete, equal and fully visible; cylinders remain compact at real 30 cm scale and hang clear of the headboard; strict symmetric placement reads as a real fitted bedroom.
Lighting/mood: bright morning window light around 5000 K from one side; both sources of both fixtures on at 3000 K, producing controlled pools that reveal the concrete grain without theatrical haze.
Color palette: concrete #9A948B, gray oak #8B7C6B, charcoal #343536, oxide #8A3F32, brushed brass #B38A4A.
Product lock: exact thin round plate, exact short pivoting reading cylinder aimed down, separate thin black cable, exact long narrow vertically fluted gold cylinder with two narrow white illuminated rings and a white diffusing tip. No geometry drift between copies.
Constraints: EXACTLY TWO identical gold fixtures; no third light; no people; no text, logo, watermark, artwork, photograph, title, review, rating, price, discount or urgency.
Avoid: industrial loft cliché, pipes, brick, giant concrete room, black fixture, black-and-gold product, smooth long tube, flat plate without reading spot, different mounting heights, CGI.
```

### 04 — Art déco contemporain doré

[Recherche décor](./RECHERCHE-DECORS.md#3-art-déco-contemporain--deux-appliques)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-4 are real supplier references for the accepted all-gold WD256 wall light. In Image 4 use only the gold fixture on the far right. Lock the exact product; do not copy supplier rooms, posters, paintings, signatures, text or layouts.
Primary request: Create an original contemporary Art Deco bedroom in a French city apartment with EXACTLY TWO identical accepted WD256 fixtures in brushed brass gold, symmetrically mounted at the same height on each side of the bed.
Scene/backdrop: matte midnight-blue lacquered timber wall panels with thin vertical joints; a centered eggshell-plaster inset behind the headboard; plain plum-brown wool carpet; absolutely no wall art.
Furniture/materials: curved matte burgundy velvet headboard, two identical dark-stained oak cylindrical bedside tables with small ivory-travertine tops, plain ivory and burgundy bedding; restrained geometry, no casino ornament.
Composition/framing: square 1:1, final intent 1254 × 1254 px; frontal editorial view with controlled symmetry; both fixtures fully visible and correctly spaced; compact shoulder-height scale; the long suspended cylinders echo the panel joints without touching furniture.
Lighting/mood: evening interior, low ambient level around 3200 K; all four real product sources on at 2700 K; focused downward beams and gentle warm cylinder glow, no chandelier or competing decorative lamp.
Color palette: midnight #172231, burgundy #6B2837, eggshell #E7DDD0, dark oak #4A3027, brushed brass #B38A4A.
Product lock: exact circular plate, exact short adjustable down-facing reading spot on the plate, separate hairline black cable, exact 30 cm slim fluted gold hanging cylinder, two thin white rings and white end diffuser. Both products identical in shape, height, finish and orientation.
Constraints: EXACTLY TWO fixtures; only brushed-brass gold; no black product; no people; no text, logo, watermark, monogram, artwork, photograph, books, review, rating, price, discount or urgency.
Avoid: ornate palace, casino Art Deco, excessive gold trim, asymmetry, oversized bedside pendants, ceiling fixtures, missing pivot spot, flat plate, copied room, CGI.
```

### 05 — Néo-folklore européen doré

[Recherche décor](./RECHERCHE-DECORS.md#4-néo-folklore-européen--deux-appliques)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-4 are real supplier references for the accepted gold WD256 fixture; in Image 4 only the all-gold fixture at right is valid. Preserve exact product geometry and finish only. Never reproduce source rooms, poster, signed art, text or composition.
Primary request: Create an original photorealistic French bedroom interpreting 2026 European Neo-Folklore through restrained craft, with EXACTLY TWO identical accepted WD256 wall lights in brushed brass gold, aligned symmetrically at the same height around the headboard.
Scene/backdrop: hand-troweled rose-clay lime plaster and one shallow geometric smoked-oak relief panel serving as the headboard; wide smoked-oak floorboards; no figurative motifs and no wall art.
Furniture/materials: solid oak bed, natural linen bedding, two identical minimal floating oak shelves, one low painted storage chest at the foot of the bed with abstract cobalt and madder blocks but no symbols or writing, handwoven ecru-and-madder wool rug.
Composition/framing: square 1:1, final intent 1254 × 1254 px; eye-level, calm asymmetry in furnishings but strict symmetry of the two complete fixtures; each at real compact 30 cm cylinder scale and shoulder height.
Lighting/mood: diffuse winter morning around 4800 K; both sources on each fixture at 3000 K; soft shadows reveal wood carving and woven fibers.
Color palette: clay #B47C6A, smoked oak #6A4B36, ecru #D8C8AC, madder #8A403E, brushed brass #B38A4A.
Product lock: exact round plate, exact short articulated reading cylinder aimed down, separate thin black cable, exact slender vertically fluted gold hanging cylinder with two narrow white light rings and one white diffusing cap. Identical copies only.
Constraints: EXACTLY TWO fixtures; all metal gold; no people, women or faces; no text, logo, watermark, artwork, signature, emblem, review, rating, price, discount or urgency.
Avoid: rustic theme décor, fake ethnographic props, boho clutter, black variant, mismatched copies, staggered heights, ceiling pendant, missing reading arm, copied photograph, CGI.
```

### 06 — Couloir minéral In Materia doré

[Recherche décor](./RECHERCHE-DECORS.md#5-couloir-minéral-in-materia--une-applique)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-4 are real supplier product locks for the accepted all-gold WD256 wall light. In Image 4 use ONLY the gold fixture on the far right. Preserve the product exactly and ignore every supplier room, poster, painting, signature, text and layout.
Primary request: Create an original photorealistic editorial view down a narrow contemporary French apartment corridor with EXACTLY ONE accepted WD256 wall light in brushed brass gold mounted at shoulder height on the long wall.
Scene/backdrop: hand-troweled rose-beige clay plaster on the long wall, one short return wall in bush-hammered pale limestone, large gray-beige limestone floor slabs with fine joints, no wall art or mirror.
Furniture/materials: one very slim cantilevered brushed-ash console left mostly empty; no vase, sculpture, framed object or signage.
Composition/framing: square 1:1, final intent 1254 × 1254 px; diagonal architectural perspective; the complete fixture sits in the middle third and remains fully legible, cylinder free of edges and furniture, real compact 30 cm scale; the passage still reads as usable.
Lighting/mood: late-day raking daylight around 4200 K from an unseen doorway; both product sources on at 3000 K, the adjustable spot grazing the limestone and the suspended cylinder lighting a separate lower pool.
Color palette: clay #B9A18E, limestone #C8BBA4, ash #A78967, shadow #5B554E, brushed brass #B38A4A.
Product lock: exact thin round plate, exact short adjustable cylindrical spot attached to it and aimed down, distinct cable exit, hairline black cable, exact narrow 30 cm fluted gold hanging cylinder with two slim white illuminated bands and a white diffuser tip.
Constraints: EXACTLY ONE fixture; no second wall light; gold metal only; no people; no text, numbers, logos, watermarks, artwork, photographs, books, reviews, ratings, prices, discounts or urgency.
Avoid: hotel corridor repetition, multiple sconces, black or black-gold product, oversized pendant, smooth long tube, bent gooseneck, flat plate without spotlight, clutter, copied room, CGI.
```

### 07 — Coin lecture seventies inox doré

[Recherche décor](./RECHERCHE-DECORS.md#6-coin-lecture-seventies-inox-et-laque--une-applique)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-4 are real supplier references for the accepted all-gold WD256 product; in Image 4 only the far-right gold fixture is valid. Preserve exact product geometry and finish. Do not reproduce supplier bedrooms, poster, signed artwork, text or layout.
Primary request: Create an original photorealistic 1970s-informed European reading nook with EXACTLY ONE accepted WD256 wall light in brushed brass gold, positioned just behind and above a low reading chair at shoulder height.
Scene/backdrop: warm beige polished mineral plaster surrounding a narrow vertical olive-green lacquered wall recess; medium-brown parquet with one restrained tobacco resin inset below the chair; no artwork.
Furniture/materials: low cognac wool-bouclé lounge chair, small brushed-stainless wall shelf, very slim dark steel bookcase at the far edge with books turned so no title is readable; no floor lamp.
Composition/framing: square 1:1, final intent 1254 × 1254 px; off-center editorial three-quarter view; complete fixture unobstructed and dominant above the chair, real compact 30 cm cylinder scale; scene reads immediately as a reading nook, not a showroom.
Lighting/mood: late autumn afternoon around 3800 K; both product sources on at 2700 K, reading spot directed toward the chair seat and cylinder casting a second soft pool on the wall; controlled reflections on steel.
Color palette: mineral beige #A89A88, olive lacquer #4D5B3B, stainless #B8BCC0, cognac #9A5D36, tobacco #6B4635, brushed brass #B38A4A.
Product lock: exact circular plate, exact short pivoting cylindrical reading spot, separate thin black cable, exact slim vertically fluted 30 cm gold cylinder with two narrow white glowing rings and a white diffusing end cap.
Constraints: EXACTLY ONE fixture; brushed-brass gold metal only; no people, text, logo, watermark, readable book title, artwork, photograph, review, rating, price, discount or urgency.
Avoid: brown retro theme park, chrome overload, floor lamp, black fixture, ceiling pendant, missing reading spot, flat wall plate, long smooth tube, copied composition, CGI.
```

### 08 — Mur nu Nordic craft doré

[Recherche décor](./RECHERCHE-DECORS.md#7-mur-nu-nordic-craft-clair--une-applique)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-4 are real supplier locks for the accepted all-gold WD256 wall light. In Image 4 use ONLY the all-gold fixture on the far right. Use the references only for the exact product; never copy supplier rooms, artwork, text or framing.
Primary request: Create an original photorealistic Nordic-craft interior in a French home with EXACTLY ONE accepted WD256 wall light in brushed brass gold installed on a large quiet wall at shoulder height.
Scene/backdrop: fine-grain off-white lime plaster wall with no molding, art, picture or mirror; wide bleached-oak floorboards.
Furniture/materials: one low bleached-oak bench offset toward the edge of frame, one pearl-gray handwoven wool cushion, one small frosted-glass abstract vessel far from the lamp; abundant empty wall remains.
Composition/framing: square 1:1, final intent 1254 × 1254 px; calm frontal-oblique view with strong negative space; fixture is the single focal point, complete and fully visible, compact 30 cm cylinder scale; bench is not centered under it.
Lighting/mood: very diffuse Nordic morning daylight around 5200 K; both product sources softly on at 3000 K; low contrast, truthful plaster, wood grain and textile texture.
Color palette: chalk #ECEAE3, pale stone #D8D2C6, bleached oak #C7B99E, pearl wool #A8AAA6, brushed brass #B38A4A.
Product lock: exact round wall plate, exact short adjustable cylindrical reading arm aimed down, separate hairline black cable, exact long slender vertically fluted gold cylinder with two thin white illuminated rings and a white diffuser tip.
Constraints: EXACTLY ONE fixture; no other lamp; gold metal only; no people; no text, logo, watermark, artwork, photo, signage, book, review, rating, price, discount or urgency.
Avoid: generic Japandi bedroom, centered showroom vignette, boho accessories, black product, ceiling suspension, enlarged lamp, missing arm, smooth cylinder, copied room, CGI.
```

### 09 — Escalier Saint-Germain doré

[Recherche décor](./RECHERCHE-DECORS.md#8-escalier-saint-germain-travertin-et-verre--une-applique)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-4 are real supplier references for the accepted all-gold WD256 wall light; in Image 4 only the all-gold fixture at far right is valid. They lock product geometry and gold finish only. Do not reuse any supplier room, poster, painting, signature, text or composition.
Primary request: Create an original photorealistic editorial stair landing in a compact Saint-Germain Paris apartment with EXACTLY ONE accepted WD256 wall light in brushed brass gold mounted at shoulder height relative to the intermediate landing.
Scene/backdrop: cream mineral-plaster walls, an ivory vein-cut travertine stair stringer, medium-brown stained-oak treads with pale mineral risers, clear glass balustrade with discreet fixings; no wall decoration.
Furniture/materials: simple stained-oak handrail only; no console, sculpture, vase, painting or framed photograph.
Composition/framing: square 1:1, final intent 1254 × 1254 px; upward diagonal view that clearly reads as a real staircase; complete fixture fully visible on the landing wall, hanging cylinder clear of rail and glass, believable compact 30 cm scale.
Lighting/mood: blue hour, cool 6500 K light from one high unseen window; both product sources on at warm 2700 K; short spotlight aimed toward the first steps and suspended cylinder warming the landing wall.
Color palette: cream #E5DDD0, travertine #D2BE9E, stained oak #76563E, pale glass gray #C6CCCB, brushed brass #B38A4A.
Product lock: exact thin circular plate, exact short articulated cylindrical reading spot mounted on the plate, separate hairline black cable, exact vertically fluted slim 30 cm gold hanging cylinder, two narrow white glowing rings and white diffusing end cap.
Constraints: EXACTLY ONE fixture; no second sconce; all metal brushed-brass gold; no people; no text, numbers, logos, watermarks, artwork, photographs, reviews, ratings, prices, discounts or urgency.
Avoid: hotel staircase, grand mansion, multiple wall lights, black or black-gold product, oversized pendant, ceiling mount, missing spot arm, flat plate, copied interior, CGI.
```

### 10 — Dimensions

```text
Use case: infographic-diagram
Asset type: square Shopify dimensions slide
Input images: Images 1-4 are real supplier references for the accepted all-gold WD256 fixture. In Image 4 use ONLY the all-gold fixture at the far right. Preserve exact geometry and brushed-brass gold finish. Never reproduce source rooms, poster, signed artwork, text or layouts.
Primary request: Create a clean photorealistic dimension packshot of exactly ONE complete accepted WD256 wall light on a pure white studio background, with only four sourced dimension labels.
Subject: exact thin circular wall plate; exact short adjustable cylindrical reading spot mounted directly on it and aimed down; separate cable exit; hairline black vertical cable; exact slim vertically fluted brushed-brass hanging cylinder with two narrow white rings and white diffusing end cap. Show the complete fixture unlit so dimension arrows remain legible.
Composition/framing: square 1:1, final intent 1254 × 1254 px; centered strict three-quarter technical view with generous white margins. Use four thin dark-gray dimension lines with simple arrowheads: vertical line along the full hanging bar labeled "30 cm"; short line spanning its diameter labeled "Ø 4 cm"; horizontal wall-to-cable-axis offset labeled "10 cm"; horizontal wall-to-reading-spot-tip offset labeled "12 cm". Keep lines separate, unambiguous and outside the product silhouette.
Text (verbatim): "30 cm", "Ø 4 cm", "10 cm", "12 cm"
Typography: clean dark-gray sans-serif, large enough for mobile, each label rendered exactly once; no title, legend, unit conversion or extra character.
Lighting/mood: neutral studio lighting, pure white #FFFFFF background, minimal soft contactless shadow, accurate brushed-metal highlights.
Constraints: EXACTLY ONE complete fixture; the only text or numbers anywhere are exactly "30 cm", "Ø 4 cm", "10 cm", "12 cm"; product geometry highest priority; all metal brushed-brass gold; no people, logo, watermark, brand, voltage, material label, wattage, review, rating, price, discount or urgency.
Avoid: any fifth measurement, duplicated label, missing diameter symbol, dimension invented from perspective, black variant, black-and-gold variant, rejected flat plate, bent gooseneck, smooth long cylinder, missing reading spot, room decor, CGI.
```

## Mode de génération

Génération image-to-image avec l'outil `imagegen` intégré, un appel séparé par asset. Les quatre photos fournisseur retenues servent de verrou produit sur chaque appel. Les images fournisseur `02.jpg` et `03.jpg` ne sont jamais jointes. Les décors sont recomposés depuis la recherche citée, sans reprise d'une photographie existante.
