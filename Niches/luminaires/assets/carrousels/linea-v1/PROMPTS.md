# Prompts exacts — carrousel Linéa v1

Mode : génération/édition `imagegen`, un appel indépendant par visuel. Format demandé : carré 1:1, sortie finale 1254 × 1254 px en PNG. Les images fournisseur verrouillent uniquement le produit ; toute inscription présente dans ces références doit disparaître.

## Verrou produit partagé

Linéa est une applique murale extérieure rigide et rectiligne : barre rectangulaire très fine et plate en aluminium noir mat, diffuseur frontal blanc continu, extrémités nettes, section réelle de 3,7 cm de haut par 2,6 cm de profondeur. Elle n’est ni ronde, ni tubulaire, ni flexible, ni épaisse. Allumée, elle produit une lumière blanc chaud crédible et un halo architectural haut/bas contre le mur. Aucun câble apparent.

## 01 — `01-cover-fond-blanc.png`

**Use case:** Shopify carousel cover for the Linéa outdoor wall light.  
**Asset type:** premium isolated product photograph, square 1:1, 1254 × 1254 px.  
**Input images:** supplier `04-6c17126a.jpg` for the exact matte-black rectangular body and white diffuser; supplier `07-97176867.jpg` for the exact ultra-thin 2.6 cm side profile; supplier `02-9041220a.jpg` only for the straight silhouette and warm light behavior. Ignore and remove every word, number, arrow and badge visible in the inputs.  
**Primary request:** create one and only one Linéa wall-light bar as a clean three-quarter packshot on a perfectly pure white seamless background. The bar is unmounted, visually floating, shown large enough to understand its flat rectangular geometry and continuous white frontal diffuser.  
**Composition/framing:** centered with generous margins, diagonal three-quarter view, full product visible, crisp straight edges, no crop, subtle soft contact shadow only.  
**Lighting/mood:** controlled neutral studio lighting, refined ecommerce realism, accurate matte-black aluminum, white diffuser not glowing.  
**Product lock:** apply the shared product lock exactly; one exemplar only.  
**Constraints:** no wall, no room, no outdoor scene, no props, no stand, no cable, no mounting hardware floating nearby, no text, no dimensions, no arrows, no logo, no watermark.  
**Avoid:** rounded neon tube, flexible LED strip, thick light bar, glossy plastic, chrome, charcoal-gray body, multiple products, dramatic shadow, off-white background.

## 02 — `02-cour-corten-noir.png`

**Use case:** Shopify lifestyle slide for Linéa.  
**Asset type:** photorealistic architectural photography edit, square 1:1, 1254 × 1254 px.  
**Input images:** `references/01-cubist-house-cour-corten.jpg` is the authoritative architecture, material, perspective and daylight reference. Supplier `01-79572773.jpg`, `02-9041220a.jpg`, `04-6c17126a.jpg` and `07-97176867.jpg` are authoritative only for the Linéa product geometry, matte-black finish, white frontal diffuser and warm up/down wash. Remove all supplier text.  
**Primary request:** preserve the recognizable Paris courtyard, Corten facade, black-framed glazing, gray pavers, vegetation and real camera perspective. Add exactly two identical Linéa bars, both vertical, on the same uninterrupted Corten wall plane.  
**Composition/framing:** architectural editorial photograph; both products fully visible, same length, same mounting height, same vertical axis orientation, perfectly parallel, evenly spaced. Keep architecture dominant and product readable.  
**Lighting/mood:** bright natural daytime, neutral-warm sun and realistic plant shadows. Both lights are switched off: white diffusers read as non-glowing material and there is no emitted light or wall halo.  
**Product lock:** apply shared lock exactly; exactly two exemplars and no other wall light.  
**Constraints:** exterior only, no people, no text, no signage, no logo, no watermark, no invented architectural openings.  
**Avoid:** round tube, flexible strip, thick black block, mismatched lengths, staggered positions, diagonal mounting, four lights, excessive amber glow, fantasy architecture.

**Final successful regeneration prompt:** “Create a SQUARE 1:1 1254 × 1254 photorealistic exterior architectural image based on the first real Paris Corten house photo. Preserve the recognizable Corten cladding, black-framed glazing, gray courtyard paving, leafy tree shadows and sunny daytime material realism, but compose a more front-facing view of one broad uninterrupted Corten wall. On that single flat wall, install EXACTLY TWO identical VERTICAL Linéa bars, OFF. Place them side by side and centered. Mandatory exact symmetry in the 2D image: both top endpoints are on the same pixel row, both bottom endpoints are on the same pixel row, both are exactly the same visible length and width, perfectly vertical and parallel, with a regular gap. Non-glowing white front diffuser inside a thin matte-black rectangular frame. Absolutely no light halos. Product: rigid straight ultra-thin flat rectangular outdoor wall bar, matte-black aluminum, continuous white frontal diffuser, actual section 3.7 × 2.6 cm, flush to wall. No cable. No people, text, logo, watermark, other wall lights, third bar, different sizes, staggered positions, diagonal mounting, round neon, flexible strip, thick bar, portrait output or landscape output.”

## 03 — `03-patio-piscine-noir.png`

**Use case:** Shopify lifestyle slide for Linéa.  
**Asset type:** photorealistic architectural photography edit, square 1:1, 1254 × 1254 px.  
**Input images:** `references/02-bouscat-villa-piscine.jpg` is authoritative for the curved white facade, pool, pale stone, dense planting, camera perspective and daytime light. Supplier `01-79572773.jpg`, `02-9041220a.jpg`, `04-6c17126a.jpg` and `07-97176867.jpg` lock the product only; erase their text.  
**Primary request:** retain the Bouscat villa’s curved lime-white wall and reflective pool. Install exactly two identical vertical Linéa bars on the same full section of curved wall, at a safe architectural distance above the paving and away from direct water contact.  
**Composition/framing:** balanced square crop, pool and planting framing the facade; bars have identical length, identical height, identical vertical orientation, parallel axes and regular spacing.  
**Lighting/mood:** soft natural daylight, neutral stone color and natural water reflections. Both products are switched off: white diffusers read as non-glowing material and there is no emitted light or wall halo.  
**Product lock:** shared lock exactly; exactly two exemplars, no other fixtures.  
**Constraints:** exterior only, no people, no text, no signage, no logo, no watermark, keep materials photographic.  
**Avoid:** pool-party styling, tropical resort clichés, warm sunset replacement, rounded fixture, bulky casing, different product sizes, asymmetric placement, extra lights.

**Final correction prompt:** “Targeted photorealistic edit of the first image only. Preserve the entire exterior French curved white villa, pool, plants, paving, daylight, square crop, camera perspective, and the exact positions, size, symmetry and geometry of the two Linéa bars. Switch both Linéa bars OFF. Remove both warm wall halos and all emitted light. The front diffusers must read as non-glowing clean white material in daylight, with natural reflections only. Keep exactly two identical vertical bars, equal length, same mounting height, parallel and evenly spaced. Do not change anything else. No people, no text, no logo, no watermark, no cables, no added fixtures, no third bar.”

## 04 — `04-toit-terrasse-noir.png`

**Use case:** Shopify lifestyle slide for Linéa.  
**Asset type:** photorealistic blue-hour architectural photography edit, square 1:1, 1254 × 1254 px.  
**Input images:** `references/03-23-terrace-toit.jpg` controls the dark cement walls, pale mineral terrace, glass guard, vegetation, perspective and blue-hour lighting. Supplier `01-79572773.jpg`, `02-9041220a.jpg`, `04-6c17126a.jpg` and `07-97176867.jpg` control only Linéa; remove all their text.  
**Primary request:** preserve the real rooftop-terrace composition while making it credible as a contemporary French townhouse terrace. Add exactly two identical vertical Linéa bars to the same charcoal mineral wall.  
**Composition/framing:** editorial wide architectural view recropped square; both bars fully visible, same length, same mounting height, parallel, on the same horizontal axis and evenly spaced.  
**Lighting/mood:** authentic blue hour with a cool deep-blue sky, subtle warm interior spill, and two realistic warm-white up/down wall washes produced by the fixtures. Maintain believable exposure and shadow direction.  
**Product lock:** shared lock exactly; exactly two exemplars.  
**Constraints:** exterior only, no people, no text, no logo, no watermark, no additional sconces.  
**Avoid:** black night with clipped shadows, orange color cast everywhere, fake HDR, futuristic skyline, round neon, thick bars, misaligned products.

## 05 — `05-terrasse-piscine-noir.png`

**Use case:** Shopify lifestyle slide for Linéa.  
**Asset type:** photorealistic blue-hour architectural photography edit, square 1:1, 1254 × 1254 px.  
**Input images:** `references/04-mirrorhouse-piscine.jpg` controls the white plaster, pale stone, glass, water, covered terrace, viewpoint and blue-hour palette. Supplier `01-79572773.jpg`, `02-9041220a.jpg`, `04-6c17126a.jpg` and `07-97176867.jpg` control only the product and must contribute no text.  
**Primary request:** keep the recognizable covered pool terrace and long white background wall, adapted as a restrained villa in southern France. Mount exactly two identical Linéa bars horizontally on that same long white wall.  
**Composition/framing:** clean one-point architectural perspective, pool reflection retained; bars are full length, exactly equal, at precisely the same height, on the same horizontal axis, parallel and evenly spaced.  
**Lighting/mood:** blue-hour cobalt sky and pool balanced by restrained warm architectural light. Each bar creates the same warm-white up/down wash against plaster with physically accurate falloff and subtle reflection in the water.  
**Product lock:** shared lock exactly; exactly two exemplars.  
**Constraints:** exterior only, no people, no text, no logo, no watermark, no extra wall lights.  
**Avoid:** luxury-ad excess, overbright orange pool, nightclub ambience, rounded tube, flexible strip, thick casing, unequal halos, nonparallel mounting.

## 06 — `06-pergola-mediterraneenne-noir.png`

**Use case:** Shopify lifestyle slide for Linéa.  
**Asset type:** photorealistic twilight architectural photography edit, square 1:1, 1254 × 1254 px.  
**Input images:** `references/05-villa-gm-terrasse.jpg` controls the Mediterranean white frame, pale deck, glazing, pool, vegetation, perspective and deep twilight. Supplier `01-79572773.jpg`, `02-9041220a.jpg`, `04-6c17126a.jpg` and `07-97176867.jpg` control only Linéa and contribute no text.  
**Primary request:** preserve the real glazed Mediterranean terrace and pool composition, credible as a Corsican or Provençal villa. Add exactly two identical vertical Linéa bars on the same white return wall beneath the covered terrace.  
**Composition/framing:** calm editorial square framing; both products unobstructed, equal length, equal mounting height, perfectly parallel, aligned on one horizontal axis and regularly spaced.  
**Lighting/mood:** deep violet-blue twilight, controlled warm interior behind glass, cool pool reflections. The two Linéa fixtures are the clear but natural warm-white wall-wash sources.  
**Product lock:** shared lock exactly; exactly two exemplars.  
**Constraints:** exterior only, no people, no text, no logo, no watermark, no colorful furniture competing with the product, no added light fixtures.  
**Avoid:** tropical resort, sunset orange sky, glowing tube, oversized bars, mismatched mounting, artificial bloom, CGI surfaces.

## 07 — `07-cour-urbaine-noir.png`

**Use case:** Shopify lifestyle slide for Linéa.  
**Asset type:** photorealistic night architectural photography edit, square 1:1, 1254 × 1254 px.  
**Input images:** `references/06-apartment-55-cour.jpg` controls the gray stucco courtyard walls, weathered timber floor, dark frames, glazed roof, vertical proportions and cool-night/warm-interior relationship. Supplier `01-79572773.jpg`, `02-9041220a.jpg`, `04-6c17126a.jpg` and `07-97176867.jpg` control only Linéa and contribute no text.  
**Primary request:** retain the enclosed exterior courtyard, adapted as the patio of a French urban townhouse. Mount exactly two identical horizontal Linéa bars on the same broad central gray wall.  
**Composition/framing:** square architectural composition with the wall centered; both bars fully visible, exactly equal in length, at the same height, on the same horizontal axis, parallel and evenly spaced.  
**Lighting/mood:** late blue hour approaching night, cool ambient sky through the roof and soft warm interior spill from the side. Both bars cast equal warm-white up/down washes with realistic stucco texture and shadow falloff.  
**Product lock:** shared lock exactly; exactly two exemplars.  
**Constraints:** exterior only, no people, no text, no logo, no watermark, no other wall light.  
**Avoid:** indoor-room interpretation, black crushed shadows, cyberpunk colors, round neon, flexible LED, thick bar, staggered or unequal fixtures.

**Final correction prompt:** “Edit the first image only. Preserve the exterior courtyard, camera, crop, materials, blue-hour sky, window, deck, lighting, product design and photographic realism. Targeted correction: the two Linéa bars must be side by side on ONE horizontal centerline, not stacked. Keep exactly two bars total. Move the lower bar to the right of the current upper bar so both are mounted at precisely the same vertical height, perfectly parallel, equal length, and evenly spaced with a clear gap between them. Their warm up/down wall washes must be identical and separate. Both bars must remain rigid, straight, ultra-thin flat rectangular matte-black aluminum with a continuous white frontal diffuser. Do not add or remove anything else. No people, text, logo, watermark, cables, extra wall lights, third bar, stacked layout or unequal length.”

## 08 — `08-facade-alpine-noir.png`

**Use case:** Shopify lifestyle slide for Linéa.  
**Asset type:** photorealistic winter blue-hour architectural photography edit, square 1:1, 1254 × 1254 px.  
**Input images:** `references/07-sprojs-house-neige.jpg` controls the red timber facade, mullioned glazing, snow, camera viewpoint and winter blue-hour light. Supplier `01-79572773.jpg`, `02-9041220a.jpg`, `04-6c17126a.jpg` and `07-97176867.jpg` control only Linéa and contribute no text.  
**Primary request:** preserve the authentic timber house and snowy setting, adapted as a contemporary chalet in the French Alps. Install exactly two identical vertical Linéa bars on the same uninterrupted red-timber side wall.  
**Composition/framing:** exterior facade view with snow foreground; both bars full, same length, same mounting height, perfectly parallel, aligned on one horizontal axis and evenly spaced.  
**Lighting/mood:** crisp steel-blue winter twilight, white snow reflection, gentle warm light behind windows. Each fixture makes an identical warm-white up/down wash that reveals the wood grain without turning orange.  
**Product lock:** shared lock exactly; exactly two exemplars.  
**Constraints:** no people or silhouettes, no text, no signs, no logo, no watermark, no extra exterior fixture.  
**Avoid:** Christmas decorations, fantasy chalet, heavy snowfall obscuring product, rounded tube, thick casing, different lengths, misalignment, overexposed halos.

## 09 — `09-dimensions-longueurs.png`

**Use case:** Shopify technical comparison slide for Linéa lengths.  
**Asset type:** premium minimalist technical product board, square 1:1, 1254 × 1254 px.  
**Input images:** supplier `03-03feb815.jpg` is authoritative only for the five available lengths; supplier `04-6c17126a.jpg` and `07-97176867.jpg` lock the thin matte-black rectangular product section and white frontal diffuser. Replace rather than reproduce all original supplier typography.  
**Primary request:** on a pure white background, show exactly five separate individual Linéa bars, one exemplar per available length, all with identical section and styling, arranged in a clean ascending comparison from shortest to longest. The visible proportional lengths must be accurate and unambiguous.  
**Composition/framing:** centered orthographic presentation with generous margins, even spacing, bars parallel, no perspective distortion. Place one exact French dimension label next to each matching bar.  
**Lighting/mood:** neutral studio rendering, matte-black aluminum, crisp white diffuser, minimal soft shadow.  
**Product lock:** shared geometry; five bars solely because this is the five-length comparison, one exemplar of each size.  
**Exact visible text:** `55 cm`, `80 cm`, `100 cm`, `120 cm`, `145 cm` — each exactly once, with spaces and lowercase `cm`. No other text.  
**Constraints:** no title, no subtitle, no marketing copy, no watts, no IP rating, no badges, no logo, no watermark, no arrows suggesting diameter.  
**Avoid:** duplicated value, missing value, wrong order, wrong proportional length, commas, periods, uppercase CM, Ø symbol, lifestyle background, rounded bar, thick body.

## 10 — `10-dimensions-section.png`

**Use case:** Shopify technical section slide for Linéa.  
**Asset type:** premium minimalist technical close-up, square 1:1, 1254 × 1254 px.  
**Input images:** supplier `04-6c17126a.jpg` locks the exact rectangular end section and construction; supplier `07-97176867.jpg` locks the 2.6 cm depth; remove and replace every original word, number, arrow and badge.  
**Primary request:** show one and only one enlarged three-quarter close-up of the Linéa bar end on pure white, revealing the very thin rectangular section, matte-black aluminum body and white frontal diffuser. Add only two precise dimension callouts: height 3.7 cm and depth 2.6 cm.  
**Composition/framing:** product section large and centered, clean technical leader lines perpendicular to the measured edges, abundant white space, unambiguous height and depth.  
**Lighting/mood:** neutral studio light, refined ecommerce realism, crisp edges, minimal soft shadow, diffuser unlit.  
**Product lock:** one exemplar only, true rectangular section, no deformation.  
**Exact visible text:** `3,7 cm` and `2,6 cm` — each exactly once. No other text.  
**Constraints:** no title, no subtitle, no watts, no IP rating, no logo, no watermark, no diameter notation and absolutely no `Ø`.  
**Avoid:** confusing arrows, swapped measurements, period decimals, repeated labels, rounded or square body, multiple bars, lifestyle background, black-on-black contrast.
