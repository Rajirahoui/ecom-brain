# Anneau — carrousel v1

> Série produite le 2026-09-13 avec l'outil `imagegen` intégré à partir des photos fournisseur du plafonnier AliExpress `1005009774686158`. Recherche préalable : [RECHERCHE-DECORS.md](./RECHERCHE-DECORS.md). Brouillon uniquement ; aucune intégration Shopify.

## Livrables

1. `01-cover-fond-blanc.png` — Anneau noyer seul sur fond blanc pur, sans texte.
2. `02-chambre-mansardee-noyer.png` — chambre mansardée blanche, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#1-chambre-mansardée-blanche--noyer-blanc-et-gris)
3. `03-couloir-chateau-noyer.png` — couloir de château aquitain, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#2-couloir-de-château-aquitain--biscuit-miel-et-orange)
4. `04-salon-soft-brutaliste-noyer.png` — salon parisien soft-brutaliste, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#3-salon-parisien-soft-brutaliste--blanc-minéral-miroir-et-noyer)
5. `05-cuisine-chene-noyer.png` — cuisine compacte en chêne teinté, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#4-cuisine-compacte-en-chêne-teinté--blanc-brun-et-noir)
6. `06-passage-palissandre-noyer.png` — passage parisien en palissandre, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#5-passage-parisien-en-palissandre--ivoire-roussillon-et-brun-sombre)
7. `07-cuisine-graphique-noyer.png` — cuisine-salle à manger graphique, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#6-cuisine-salle-à-manger-graphique--rose-pâle-ocre-et-bordeaux)
8. `08-dimensions-40.png` — packshot coté, textes exacts `40 cm` et `H 14 cm`.
9. `09-dimensions-50.png` — packshot coté, textes exacts `50 cm` et `H 14 cm`.
10. `10-dimensions-60.png` — packshot coté, textes exacts `60 cm` et `H 14 cm`.

## Verrou produit commun

- Références fournisseur jointes : `01.jpg` verrouille la silhouette installée et la lecture des deux anneaux ; `05.png` verrouille les proportions et le diffuseur ; `06.png` verrouille le veinage noyer.
- Ignorer toute finition blanche ou noire visible ailleurs dans la galerie fournisseur. La finition unique des dix slides est : couronne extérieure et bague centrale en bois brun noyer, ruban lumineux blanc entre les deux, disque diffuseur central blanc.
- Géométrie immuable : plafonnier rond monté en surface, peu épais, composé de deux cylindres plats concentriques et étagés ; grand anneau extérieur brun, anneau lumineux blanc continu en retrait, petit anneau intérieur brun, disque central blanc lumineux. Aucune suspension, aucun câble, aucun pavillon séparé.
- Un seul plafonnier par image, exactement. Aucune duplication ni second luminaire du même modèle, même dans les couloirs et grandes pièces.
- Retirer totalement le filigrane fournisseur `CASSI Lighting Store`. Aucun texte, logo ou marque dans les rendus, sauf les deux cotes autorisées sur les slides 08 à 10.
- Dimensions affichables dans cette série : 40, 50 ou 60 cm selon la slide, hauteur 14 cm. Ne jamais employer le symbole de diamètre.
- Zéro personne, zéro femme, zéro visage, zéro avis, note, prix, remise, urgence ou claim.

## Direction des prompts

- Use case : `product-mockup` pour la cover et les dimensions ; `compositing` pour les six scènes.
- Format carré 1:1, intention finale 1254 × 1254 px, photographie éditoriale photoréaliste.
- Pour les scènes 02 à 07, Image 1 est la photographie d'intérieur réelle qui fixe architecture, matières, cadrage général et sources de lumière ; Images 2 à 4 sont les trois verrous produit fournisseur. La scène finale recombine les codes et change suffisamment le cadrage pour ne pas reproduire l'œuvre source.
- Le produit est toujours vu légèrement par dessous, fixé directement à un plafond bas, à une échelle domestique crédible. Il reste l'unique luminaire de plafond identifiable dans le cadre.
- Le noyer reste brun neutre à chaud, jamais orange, rouge, noir, gris ou blond. Le diffuseur reste blanc, sans jaunissement matière ; seule la lumière peut être chaude.

## Prompts finaux exacts

### 01 — Cover fond blanc

```text
Use case: product-mockup
Asset type: square Shopify product-gallery cover
Input images: Images 1-3 are real supplier references. Image 1 locks the installed silhouette and two concentric tiers; Image 2 locks proportions and the white diffuser; Image 3 locks the brown walnut wood grain. Ignore all supplier text, logos, watermarks, layouts and room backgrounds.
Primary request: Create a photorealistic studio packshot of EXACTLY ONE Anneau surface-mounted LED ceiling light in the brown walnut finish, isolated on a pure white seamless background.
Subject: preserve the exact supplier geometry: a thin round flush-mount fixture made of two concentric stepped flat cylinders; broad brown-walnut outer ring, continuous recessed white luminous ring, smaller brown-walnut inner ring, and a flat white central diffuser. Slight low three-quarter view so the full circular silhouette and shallow 14 cm profile read clearly. The light is softly on at 3000 K.
Composition/framing: square 1:1, final intent 1254 × 1254 px; centered, complete silhouette, product occupies about 76 percent of the canvas; no ceiling plane, furniture, room, cable, separate canopy or accessory.
Lighting/mood: high-key neutral studio fill, controlled warm emission, crisp walnut grain, very light soft grounding only, no heavy shadow.
Constraints: EXACTLY ONE fixture; brown walnut wood and white diffuser only; exact supplier proportions and concentric construction; no text, letters, numbers, logo, brand, watermark, label, person or extra object.
Avoid: pendant lamp, hanging cable, chandelier, single flat disk, three rings, off-center circles, orange wood, black or white body, dark background, heavy shadow, CGI plastic, CASSI Lighting Store.
```

### 02 — Chambre mansardée blanche

[Recherche décor](./RECHERCHE-DECORS.md#1-chambre-mansardée-blanche--noyer-blanc-et-gris)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a real photographed Paris attic bedroom and is the base reference for architecture, materials, ceiling geometry and light sources. Images 2-4 are real supplier product locks: installed silhouette, proportions and brown walnut grain. Do not copy Image 1 exactly; recombine its verified codes into an original photograph. Remove and ignore all supplier text and watermarks.
Primary request: Create an original photorealistic editorial photograph of a compact Paris attic bedroom using the architecture, materials and daylight logic of Image 1, with EXACTLY ONE Anneau ceiling light installed on the low flat section between the roof slope and the white beam.
Scene/backdrop: white sloping ceiling, one white transverse beam, slim white steel guardrail, Velux skylight, mottled pearl-gray carpet, off-white bed linen and restrained integrated joinery.
Subject: exact Anneau product from Images 2-4, flush to the ceiling, broad brown-walnut outer ring, recessed continuous white luminous ring, smaller brown-walnut inner ring, white central diffuser, shallow supplier proportions; warm light on at 3000 K.
Composition/framing: square 1:1, slightly low architectural three-quarter view; show the ceiling placement clearly and enough bed for room recognition; one fixture only, fully visible, credible 50 cm scale.
Lighting/mood: overcast morning, neutral 5000 K daylight from the Velux is the dominant real source; the fixture adds a contained 3000 K pool and truthful soft shadows.
Constraints: preserve source architecture and materials while changing camera position and object arrangement; EXACTLY ONE ceiling fixture; no other ceiling lamp; no people; no text, logo, watermark, brand, review, rating, price or urgency.
Avoid: copied source photo, invented window, high ceiling, pendant cable, duplicate rings, altered product, orange wood, cinematic haze, CGI, CASSI Lighting Store.
```

### 03 — Couloir de château aquitain

[Recherche décor](./RECHERCHE-DECORS.md#2-couloir-de-château-aquitain--biscuit-miel-et-orange)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a real photographed corridor in Château du Tertre and is the base for architecture, materials, rhythm and daylight. Images 2-4 are real Anneau supplier locks for exact geometry, proportions and brown walnut texture. Recombine the interior rather than reproducing the copyrighted photograph. Ignore every supplier word, logo and watermark.
Primary request: Create an original photorealistic editorial photograph of a broad eighteenth-century French corridor with EXACTLY ONE Anneau flush-mounted on the low powder-white ceiling in the first third of the passage.
Scene/backdrop: continuous powder-white ceiling, matte biscuit plaster, repeated tall side windows, honey-toned wood floor, restrained gray-veined marble pedestal, one burnt-orange upholstered settee and sparse sculptural antiques.
Subject: exact shallow two-tier concentric Anneau from the supplier: brown-walnut outer ring, recessed white luminous ring, smaller brown-walnut inner ring, white central diffuser; mounted directly to the ceiling, no cable; on at 3000 K.
Composition/framing: square 1:1, strong one-point perspective down the corridor, product fully visible near upper center, credible 50 cm scale; no second Anneau anywhere down the passage.
Lighting/mood: late morning, 4300 K lateral daylight from the repeated windows, gentle 3000 K ceiling glow, realistic falloff and shadows.
Constraints: EXACTLY ONE fixture; no people; no source-photo copy; no text, logo, watermark, brand, review, rating, price, discount or urgency.
Avoid: repeated ceiling lights, chandelier, palace excess, gilded fantasy, hanging lamp, red wood, distorted rings, CGI, CASSI Lighting Store.
```

### 04 — Salon parisien soft-brutaliste

[Recherche décor](./RECHERCHE-DECORS.md#3-salon-parisien-soft-brutaliste--blanc-minéral-miroir-et-noyer)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a real photographed Paris apartment and must define the low concrete ceiling, windows, curtains, materials and daylight sources. Images 2-4 are the real supplier locks for Anneau geometry, proportions and walnut grain. Create a distinct recomposed view, not a copy. Remove all supplier text and watermarks.
Primary request: Create an original photorealistic editorial photograph of a restrained soft-brutalist Paris living room with EXACTLY ONE Anneau surface-mounted between the concrete ceiling formwork lines.
Scene/backdrop: low white-mineral-stained concrete ceiling with visible seams, whitewashed herringbone parquet, floor-to-ceiling sheer curtains across two glazed façades, low white linen sofa, one gray lounge chair, round clear-glass and chrome coffee table.
Subject: the exact supplier Anneau, thin and flush, broad brown-walnut outer ring, continuous recessed white luminous ring, smaller brown-walnut inner ring and flat white central diffuser, credible 60 cm scale, softly on at 3500 K.
Composition/framing: square 1:1, wide low three-quarter architectural view that keeps the ceiling and full product legible while retaining the room's calm horizontal proportions.
Lighting/mood: bright midday, soft 5200 K daylight enters only through the two glazed façades; subtle 3500 K fixture light, natural grain and gentle film texture.
Constraints: EXACTLY ONE ceiling fixture, no other lamp visible; no people; no text, logo, watermark, brand, review, rating, price, discount or urgency; architecture and material logic faithful to Image 1 but composition original.
Avoid: all-beige generic showroom, tall ceiling, brutalist darkness, pendant wire, multiple fixtures, black body, malformed rings, CGI, CASSI Lighting Store.
```

### 05 — Cuisine compacte en chêne teinté

[Recherche décor](./RECHERCHE-DECORS.md#4-cuisine-compacte-en-chêne-teinté--blanc-brun-et-noir)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a real photographed compact Paris kitchen and is the base for architecture, materials, old ceiling beam and natural light. Images 2-4 are supplier product locks for the exact Anneau silhouette, dimensions relationship and walnut finish. Recompose the scene; do not reproduce Image 1. Ignore and remove all supplier text and watermarks.
Primary request: Create an original photorealistic editorial photograph of a tiny refined Paris kitchen with EXACTLY ONE Anneau ceiling light mounted on the low white ceiling immediately in front of the stained-oak buffet kitchen, clear of the old painted beam.
Scene/backdrop: low white ceiling with one weathered white timber beam, handleless stained-oak buffet kitchen, dark matte parquet, off-white walls, narrow side passage, minimal black tap and restrained ceramics.
Subject: exact Anneau from supplier references, directly ceiling-mounted, shallow two-tier concentric geometry, brown-walnut outer and inner rings, continuous recessed white luminous ring and white central diffuser; 40 cm scale; on at 3000 K.
Composition/framing: square 1:1, compact frontal three-quarter view with ceiling dominant enough to show the installation and wood buffet anchoring scale; product fully visible.
Lighting/mood: early afternoon, diffuse 4800 K daylight from camera-left, warm 3000 K fixture glow, short coherent shadows and true wood texture.
Constraints: EXACTLY ONE ceiling light; no other luminaire, no people, no text, logo, watermark, brand, review, rating, price, discount or urgency.
Avoid: pendant, additional spots, enlarged luxury kitchen, copied source arrangement, orange laminate, white or black fixture body, warped circles, CGI, CASSI Lighting Store.
```

Correctif 1 exact — retrait des deux appliques noires héritées de la référence :

```text
Use case: precise-object-edit
Asset type: final square Shopify lifestyle product-gallery image
Input images: Image 1 is the edit target. Images 2-4 are the supplier product locks and override Image 1 for the exact Anneau geometry and walnut finish.
Primary request: Keep the ceiling light, kitchen, old white beam, wood cabinetry, floor, daylight, framing and every other aspect of Image 1 unchanged. Remove ONLY the two small black rectangular wall-mounted light fixtures, one on the left wall and one on the right wall, and fill those spots with seamless matching off-white plaster.
Product invariant: preserve EXACTLY ONE brown-walnut Anneau ceiling light with its exact two-tier concentric supplier geometry, continuous white luminous ring and white center diffuser. Do not change its position, scale, light or wood grain.
Constraints: no other lamp remains anywhere; no people; no text, logo, watermark, brand, review, rating, price or urgency.
Avoid: modifying the ceiling light, adding objects, changing the beam, cabinet, tap, pictures, sunlight, perspective or crop; CASSI Lighting Store.
```

Correctif final exact — retrait du spot encastré restant :

```text
Use case: precise-object-edit
Asset type: final square Shopify lifestyle product-gallery image
Input images: Image 1 is the edit target. Images 2-4 are supplier locks for the exact Anneau product.
Primary request: Keep the entire image unchanged except remove the single tiny black recessed spotlight visible in the passage ceiling near the upper-right opening, directly below the white beam. Fill that tiny spot with continuous matching off-white ceiling plaster. Do not remove or alter the framed artwork, countertop objects, faucet, dark leaning panel or any other object.
Product invariant: preserve EXACTLY ONE brown-walnut Anneau ceiling light in the same position, scale, geometry, light and grain.
Constraints: after this edit the Anneau is the only light fixture visible; no text, logos, watermarks or people.
Avoid: changing crop, sunlight, beam, cabinetry, product, wall art, perspective; adding anything; CASSI Lighting Store.
```

### 06 — Passage parisien en palissandre

[Recherche décor](./RECHERCHE-DECORS.md#5-passage-parisien-en-palissandre--ivoire-roussillon-et-brun-sombre)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a real photographed Paris interior and must govern the short passage, dark rosewood-stained opening, rounded ceiling transitions, waxed-concrete floor and daylight. Images 2-4 are real supplier locks for Anneau shape, proportion and walnut grain. Recombine these codes in a new photograph, not a copy. Remove all supplier text and watermarks.
Primary request: Create an original photorealistic editorial photograph of a short Paris passage between living room and kitchen, with EXACTLY ONE Anneau flush-mounted on the small low ceiling just behind the dark wood portal.
Scene/backdrop: ivory walls, rounded ceiling corners, monumental rosewood-stained oak portal, sand-beige waxed-concrete floor, one low ivory bouclé chair and a small sage-lacquered side table; uncluttered.
Subject: exact supplier Anneau, shallow round surface mount with broad brown-walnut outer ring, continuous recessed white luminous ring, smaller brown-walnut inner ring and white central diffuser, on at 3000 K, credible 40 cm scale.
Composition/framing: square 1:1, oblique view through the portal so the fixture is seen slightly from below and centered in the passage; no second fixture deeper in the corridor.
Lighting/mood: late afternoon, diffuse 4200 K daylight from the living-room glazing off camera-right, restrained 3000 K light pool with coherent shadow direction.
Constraints: EXACTLY ONE ceiling fixture; no person; no text, logo, watermark, brand, review, rating, price, discount or urgency; source materials preserved, camera and arrangement original.
Avoid: long hotel corridor, repeated ceiling lamps, decorative arches, pendant cable, reddish product, concentric distortion, CGI, CASSI Lighting Store.
```

### 07 — Cuisine-salle à manger graphique

[Recherche décor](./RECHERCHE-DECORS.md#6-cuisine-salle-à-manger-graphique--rose-pâle-ocre-et-bordeaux)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a real photographed Paris dining room and kitchen; retain its flat low ceiling, fireplace, parquet, materials, palette and left-window daylight as the environmental base. Images 2-4 are the real Anneau supplier locks for geometry, proportions and brown walnut grain. Create a new framing and recomposed arrangement, never a literal reproduction. Remove every supplier word and watermark.
Primary request: Create an original photorealistic editorial photograph of a colorful but credible Paris kitchen-dining room with EXACTLY ONE Anneau surface-mounted above the dining table.
Scene/backdrop: pale blush walls, flat low ceiling, old honey parquet, brown-veined marble fireplace, wide kitchen opening edged by a restrained burgundy triangular motif, lacquered kitchen fronts in ochre, ivory, blush and burgundy, solid walnut dining table and cane chairs.
Subject: exact Anneau ceiling fixture from Images 2-4, broad brown-walnut outer ring, recessed white luminous ring, smaller brown-walnut inner ring, flat white central diffuser, shallow profile, credible 60 cm scale, on at 3000 K.
Composition/framing: square 1:1, symmetrical three-quarter view with table centered under the single fixture and kitchen beyond; product fully visible, slightly viewed from below.
Lighting/mood: afternoon, 4600 K natural light from the tall window on the left, gentle reflections on marble, contained 3000 K overhead illumination.
Constraints: EXACTLY ONE ceiling fixture; remove the original ceiling light from the source logic; no people; no text, logo, watermark, brand, review, rating, price, discount or urgency.
Avoid: copied source photo, second ceiling light, pendant, chandelier, ornate maximalism, orange product wood, extra rings, CGI, CASSI Lighting Store.
```

### 08 — Dimensions 40 cm

```text
Use case: infographic-diagram
Asset type: square Shopify product-dimensions slide
Input images: Images 1-3 are real supplier references and override all geometry, proportions and materials. Preserve the exact brown walnut Anneau product and remove all supplier text, logos and watermarks.
Primary request: Create a clean photorealistic dimension packshot of EXACTLY ONE brown-walnut Anneau ceiling light, switched off, on a warm-white studio background.
Subject: exact shallow two-tier concentric fixture: broad brown-walnut outer ring, white recessed ring, smaller brown-walnut inner ring and flat white central diffuser. Show a slightly elevated front three-quarter view that makes both overall width and shallow height readable.
Composition/framing: square 1:1, final intent 1254 × 1254 px; centered product, thin charcoal measurement rules with arrowheads: one horizontal rule spanning the full width and one vertical rule at the right spanning the product height.
Text (verbatim): horizontal label "40 cm"; vertical label "H 14 cm". These are the ONLY text strings in the image. Do not add a diameter symbol.
Constraints: EXACTLY ONE fixture; brown walnut finish; text must be exactly legible; no other number, unit, title, material, voltage, wattage, logo, brand, watermark or annotation; no people.
Avoid: diameter symbol, D40, 14cm without space, extra labels, second product, hanging cable, altered rings, CASSI Lighting Store.
```

### 09 — Dimensions 50 cm

```text
Use case: infographic-diagram
Asset type: square Shopify product-dimensions slide
Input images: Images 1-3 are real supplier references and override all geometry, proportions and materials. Preserve the exact brown walnut Anneau product and remove all supplier text, logos and watermarks.
Primary request: Create a clean photorealistic dimension packshot of EXACTLY ONE brown-walnut Anneau ceiling light, switched off, on a warm-white studio background.
Subject: exact shallow two-tier concentric fixture: broad brown-walnut outer ring, white recessed ring, smaller brown-walnut inner ring and flat white central diffuser. Show a slightly elevated front three-quarter view that makes both overall width and shallow height readable.
Composition/framing: square 1:1, final intent 1254 × 1254 px; centered product, thin charcoal measurement rules with arrowheads: one horizontal rule spanning the full width and one vertical rule at the right spanning the product height.
Text (verbatim): horizontal label "50 cm"; vertical label "H 14 cm". These are the ONLY text strings in the image. Do not add a diameter symbol.
Constraints: EXACTLY ONE fixture; brown walnut finish; text must be exactly legible; no other number, unit, title, material, voltage, wattage, logo, brand, watermark or annotation; no people.
Avoid: diameter symbol, D50, 14cm without space, extra labels, second product, hanging cable, altered rings, CASSI Lighting Store.
```

### 10 — Dimensions 60 cm

```text
Use case: infographic-diagram
Asset type: square Shopify product-dimensions slide
Input images: Images 1-3 are real supplier references and override all geometry, proportions and materials. Preserve the exact brown walnut Anneau product and remove all supplier text, logos and watermarks.
Primary request: Create a clean photorealistic dimension packshot of EXACTLY ONE brown-walnut Anneau ceiling light, switched off, on a warm-white studio background.
Subject: exact shallow two-tier concentric fixture: broad brown-walnut outer ring, white recessed ring, smaller brown-walnut inner ring and flat white central diffuser. Show a slightly elevated front three-quarter view that makes both overall width and shallow height readable.
Composition/framing: square 1:1, final intent 1254 × 1254 px; centered product, thin charcoal measurement rules with arrowheads: one horizontal rule spanning the full width and one vertical rule at the right spanning the product height.
Text (verbatim): horizontal label "60 cm"; vertical label "H 14 cm". These are the ONLY text strings in the image. Do not add a diameter symbol.
Constraints: EXACTLY ONE fixture; brown walnut finish; text must be exactly legible; no other number, unit, title, material, voltage, wattage, logo, brand, watermark or annotation; no people.
Avoid: diameter symbol, D60, 14cm without space, extra labels, second product, hanging cable, altered rings, CASSI Lighting Store.
```
