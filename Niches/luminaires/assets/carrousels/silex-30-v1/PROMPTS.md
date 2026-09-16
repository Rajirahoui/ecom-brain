# Silex 30 — carrousel v1

> Galerie produite pour Estrora à partir des six photos fournisseur AliExpress `1005010439287773` et des huit intérieurs réels documentés dans [RECHERCHE-DECORS.md](./RECHERCHE-DECORS.md). Brouillon uniquement ; aucun branchement Shopify. Le parti pris applique le `BRIEF NICHE` : registre applique concret et matière, conformité visuelle et échelle lisible ; direction de gamme provisoire premium, architecturale et matière.

## Livrables

1. `01-cover-fond-blanc.png` — packshot intégral, finition noyer foncé, fond blanc pur, sans texte.
2. `02-escalier-travertin-noyer.png` — escalier travertin, exactement trois appliques. [Recherche décor](./RECHERCHE-DECORS.md#1-escalier-sculptural-travertin-teck-et-calicot--trois-appliques)
3. `03-couloir-milanais-cannele.png` — couloir cannelé, exactement trois appliques. [Recherche décor](./RECHERCHE-DECORS.md#2-couloir-milanais-cannelé--trois-appliques)
4. `04-chambre-duplex-noyer.png` — tête de lit en noyer, exactement deux appliques. [Recherche décor](./RECHERCHE-DECORS.md#3-chambre-duplex-en-noyer--deux-appliques)
5. `05-couloir-pierre-sainte-croix.png` — passage minéral, exactement deux appliques. [Recherche décor](./RECHERCHE-DECORS.md#4-couloir-minéral-en-pierre-de-sainte-croix--deux-appliques)
6. `06-chambre-sculpturale-noyer.png` — chambre noyer et velours encre, exactement deux appliques. [Recherche décor](./RECHERCHE-DECORS.md#5-chambre-sculpturale-noyer-et-velours-encre--deux-appliques)
7. `07-salon-haussmannien-rouille.png` — salon haussmannien, exactement deux appliques. [Recherche décor](./RECHERCHE-DECORS.md#6-salon-haussmannien-blanc-et-velours-rouille--deux-appliques)
8. `08-entree-voutee-ivoire.png` — entrée voûtée ivoire, exactement deux appliques. [Recherche décor](./RECHERCHE-DECORS.md#7-entrée-voûtée-ivoire-à-fresques-bleues--deux-appliques)
9. `09-entree-theatrale-bleu-noir.png` — entrée bleu-noir, exactement deux appliques. [Recherche décor](./RECHERCHE-DECORS.md#8-entrée-théâtrale-bleu-noir-et-terrazzo--deux-appliques)
10. `10-dimensions.png` — planche cotée 30 × 25 cm, déport mural 17 cm, sans symbole de diamètre.

## Verrou produit commun

- Produit : applique murale fixe Silex 30, modèle fournisseur BL2416, 30 cm de large × 25 cm de haut, déport mural 17 cm.
- Géométrie immuable : grand disque arrière de travertin crème poreux ; disque avant rond en bois décalé vers la gauche et chevauchant la pierre ; demi-sphère/globe opalin au point de recouvrement, légèrement décalé vers la droite ; trois volumes distincts, jamais concentriques ni reproportionnés.
- Finition unique sur les dix images : **noyer foncé**, brun sombre veiné comme les photos fournisseur 01 et 02. Les vues 03, 04 et 05 ne donnent jamais le coloris. La 04 ne sert qu'à l'implantation en série ; la 05 ne sert qu'aux cotes.
- Orientation : produit fixé sur un mur vertical, face principale presque parallèle au mur et lisible de face ; aucun câble visible, aucun pied, bras, articulation ou suspension.
- Éclairage : globe opalin chaud, halo mural réaliste et contenu ; la pierre et le bois restent lisibles, sans surexposition.
- Fidélité : aucune variante, logo, marque, filigrane, texte fournisseur ou pièce supplémentaire. Aucun personnage. Aucun texte sur les slides 01 à 09.
- Format final : carré 1:1, 1254 × 1254 px, photographie éditoriale photoréaliste, matière naturelle visible, pas de rendu CGI.

## Direction des prompts

Les images fournisseur 01, 02 et 06 sont le verrou produit commun. Pour les trois scènes en série, la vue 04 s'ajoute comme référence d'implantation seulement, jamais de finition. Chaque lifestyle reçoit en premier la photographie d'intérieur réelle correspondante : elle verrouille architecture, matières, perspective et sources lumineuses, mais la scène finale est recomposée et ne reproduit pas la photographie source. La photo 05 n'est jointe qu'à la planche de cotes. Le régime reste varié, avec un même niveau éditorial premium et la même finition noyer foncé.

## Prompts finaux exacts

### 01 — Cover fond blanc

```text
Use case: product-mockup
Asset type: square Shopify product-gallery cover
Input images: Images 1 and 2 are the real supplier product views in the selected DARK WALNUT finish and override every other visual decision. Image 3 is a real material close-up and may lock only cream travertine texture and the three-part overlap geometry; ignore its light wood color.
Primary request: Create a clean high-end photorealistic catalog packshot of exactly one complete Silex 30 wall sconce in the dark walnut finish, mounted frontally on a seamless pure-white vertical studio plane. No room, furniture or decorative object.
Product lock: preserve exactly the real supplier geometry: one larger rear disk of porous cream travertine, one smaller round dark-walnut disk offset to the left and overlapping the stone, and one opal glass hemisphere at the overlap offset toward the right. Overall face is 30 cm wide by 25 cm high; wall projection is 17 cm. Dark brown walnut grain as supplier views 01 and 02. Never use pale oak.
Composition/framing: square 1:1, final intent 1254 × 1254 px; product centered, complete, large and uncropped, strict near-front view, generous white margin.
Lighting/mood: neutral softbox studio light; globe softly on at 2700 K, travertine pores and dark walnut grain still visible; only a very light realistic contact shadow and contained halo.
Constraints: exactly one wall-mounted sconce; pure white background; no text, number, dimensions, logo, watermark, cable, switch, hardware, person, furniture, prop or heavy shadow.
Avoid: pale oak, yellow wood, concentric circles, changed disk sizes, extra globe, pendant lamp, freestanding object, floating product, gray background, floor horizon, CGI gloss.
```

### 02 — Escalier travertin et noyer

[Recherche décor](./RECHERCHE-DECORS.md#1-escalier-sculptural-travertin-teck-et-calicot--trois-appliques)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is the real built staircase interior and is the base for architecture, materials, camera perspective and daylight. Images 2 and 3 are the real supplier Silex 30 in DARK WALNUT and lock product identity. Image 4 is a supplier material close-up and locks only cream travertine texture. Image 5 shows series placement only; ignore its pale wood finish completely.
Primary request: Recompose an original photorealistic editorial view of the same kind of compact Paris apartment staircase and install EXACTLY THREE identical Silex 30 wall sconces on the long wall following the stair rise.
Scene/backdrop: monolithic light-travertine stair with rounded lower landing, dark walnut floor, one warm teak storage block, Calicot walls and ceiling, restrained black metal console. Preserve the real source's split-level architecture and clear daylight source without copying its exact frame.
Composition/framing: square 1:1, architectural three-quarter view. Exactly three sconces form one regular ascending line parallel to the stair pitch, equally spaced, same height relative to adjacent treads, same scale and orientation. Every sconce is fully visible and reads as an installed 30 × 25 cm object.
Lighting/mood: warm late-afternoon daylight from high right openings around 4200 K; each opal globe softly on at 2700 K with a distinct contained wall halo and coherent shadows.
Product lock: every copy has the exact larger porous cream-travertine rear disk, smaller dark-walnut front disk offset left, and opal hemisphere at the overlap offset right. All three copies are strictly identical. No pale oak.
Constraints: EXACTLY THREE sconces and no fourth; no other wall light; no person, text, logo, watermark, review, rating, price, discount or urgency.
Avoid: one or two sconces, ceiling lights, staggered sizes, mirrored products, pale wood, invented staircase, hotel lobby scale, glossy CGI stone, changed overlap geometry.
```

### 03 — Couloir milanais cannelé

[Recherche décor](./RECHERCHE-DECORS.md#2-couloir-milanais-cannelé--trois-appliques)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a real built Paris corridor and is the base for proportions, fluted plaster, chevron parquet, rear window and warm daylight. Images 2 and 3 are the real supplier Silex 30 in DARK WALNUT. Image 4 locks only real cream-travertine texture. Image 5 shows repeated installation only; never copy its pale wood color.
Primary request: Create an original square editorial photograph of a narrow high-ceiling Paris corridor inspired by the real source and install EXACTLY THREE identical dark-walnut Silex 30 sconces in a straight horizontal row along the same long wall at eye height.
Scene/backdrop: fine vertical fluted plaster in warm cream, old brown chevron parquet, restrained cornice ceiling, one bright French window at the end and a single rust curtain. Remove all pendant ceiling lamps so the wall installation is the clear focus.
Composition/framing: centered long perspective with the row readable on one wall; exactly three evenly spaced sconces, identical 30 × 25 cm scale, aligned level, face orientation consistent, none cropped.
Lighting/mood: late-afternoon backlight from the end window around 4300 K; three warm 2700 K opal globes, each creating a contained oval halo on the fluted plaster; realistic falloff along the corridor.
Product lock: exact offset overlap of larger cream-travertine rear disk, smaller dark-walnut disk on the left and opal hemisphere at the overlap on the right. Strictly identical copies. No pale oak.
Constraints: EXACTLY THREE sconces, no fourth light, no person, text, logo, watermark, signage, review, rating, price, discount or urgency.
Avoid: pendants, ceiling spotlights, uneven spacing, diagonal row, duplicate errors, pale wood, marble commercial corridor, hotel, CGI, textureless walls.
```

### 04 — Chambre duplex noyer

[Recherche décor](./RECHERCHE-DECORS.md#3-chambre-duplex-en-noyer--deux-appliques)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a real built duplex bedroom and is the base for walnut millwork, blue upholstered headboard, fluted-glass guardrail, perspective and daylight. Images 2 and 3 lock the real DARK WALNUT Silex 30 product. Image 4 locks cream-travertine texture only. Image 5 demonstrates repetition only; ignore its pale wood color.
Primary request: Create an original photorealistic editorial bedroom based on the real source's architecture and install EXACTLY TWO identical Silex 30 sconces symmetrically on the walnut headboard wall, one on each side of the bed at practical reading height.
Scene/backdrop: full-height rounded walnut joinery, inset deep-blue upholstered headboard, walnut plank floor, soft gray-blue crumpled linen, a small glimpse of fluted glass and blackened steel at the mezzanine edge. Keep the room compact and credible in Paris.
Composition/framing: square 1:1, frontal three-quarter bedroom view with both sconces fully visible and balanced around the bed. Exactly two, same 30 × 25 cm scale, same height, same orientation and equal distance from the bed center.
Lighting/mood: diffuse morning daylight from the left around 4700 K, restrained joinery accent light; both opal globes softly on at 2700 K with matching halos.
Product lock: every product keeps the exact larger cream-travertine rear disk, smaller dark-walnut disk offset left and opal hemisphere at the overlap offset right. The dark walnut disk must remain visibly distinct from the walnut wall.
Constraints: EXACTLY TWO sconces; no third fixture, ceiling spotlight, pendant, person, text, logo, watermark, review, rating, price, discount or urgency.
Avoid: one or three sconces, bedside table lamps, pale oak, asymmetrical heights, oversized wall lights, hotel staging, glossy CGI bedding.
```

### 05 — Couloir pierre de Sainte-Croix

[Recherche décor](./RECHERCHE-DECORS.md#4-couloir-minéral-en-pierre-de-sainte-croix--deux-appliques)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a real built Paris passage and locks its pale mineral architecture, Sainte-Croix stone frames, chevron parquet, curtain-filtered sunlight and camera logic. Images 2 and 3 are the real DARK WALNUT Silex 30. Image 4 locks only cream-travertine pores.
Primary request: Create an original high-end editorial photograph of a quiet mineral passage in a Paris apartment and install EXACTLY TWO identical Silex 30 sconces at the same height on two successive calm plaster wall panels along the circulation.
Scene/backdrop: warm mineral plaster, thick pale Sainte-Croix stone jambs, brown chevron parquet, ivory voile curtains, one faceted pale pedestal with a single black ceramic vessel. Preserve the real source's deep passage perspective but change object placement and crop.
Composition/framing: square 1:1, deep three-quarter passage view; exactly two complete 30 × 25 cm sconces are visible, one nearer and one farther along the same circulation axis, mounted at the same real height with regular architectural spacing. Perspective may change apparent size naturally, but both products are physically identical.
Lighting/mood: low sun filtered from the right by ivory curtains around 3900 K, long warm bands and soft-edged shadows; globe gently on at 2700 K, contained halo.
Product lock: exact larger porous cream-travertine rear disk, smaller dark-walnut disk offset left, opal hemisphere at the overlap offset right. No pale oak, no concentric redesign.
Constraints: EXACTLY TWO sconces and no third; both identical in geometry, finish, orientation and light; no other lamp, person, text, logo, watermark, review, rating, price, discount or urgency.
Avoid: one or three sconces, copied source frame, symmetrical showroom, marble palace, pale wood disk, blown highlights, CGI stone.
```

### 06 — Chambre sculpturale noyer

[Recherche décor](./RECHERCHE-DECORS.md#5-chambre-sculpturale-noyer-et-velours-encre--deux-appliques)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a real built Paris bedroom and locks the sculptural walnut shelving, dark blue velvet headboard, mirrored storage, material palette and side daylight. Images 2 and 3 lock the real DARK WALNUT Silex 30. Image 4 locks cream-travertine texture only.
Primary request: Create an original photorealistic editorial bedroom using the source's architectural language and install EXACTLY TWO identical Silex 30 sconces as a real bedside pair, one on each side of the bed at practical reading height.
Scene/backdrop: tapered walnut ladder-like shelving with limited black lacquer joints, deep ink-blue upholstered headboard, warm-white wall, walnut parquet, naturally wrinkled off-white linen, restrained mirrored wardrobe.
Composition/framing: square 1:1, sufficiently wide frontal three-quarter crop to show the full bed and both complete sconces. Exactly two 30 × 25 cm sconces, mounted at the same height and equal distance from the bed center; the sculptural shelves remain asymmetrical in the wider room.
Lighting/mood: soft morning daylight from left around 4700 K, natural shadow texture; opal globe softly on at 2700 K with a warm contained halo.
Product lock: exact larger porous cream-travertine rear disk, smaller DARK WALNUT disk offset left and opal hemisphere at the overlap offset right. The product must not merge into or imitate the shelving.
Constraints: EXACTLY TWO sconces and no third; both identical in geometry, finish, orientation and light; no other lamp, person, text, logo, watermark, review, rating, price, discount or urgency.
Avoid: one or three sconces, pale oak, blue product, asymmetrical mounting heights, oversized sculpture, generic hotel room, floating shelves, CGI smoothness.
```

### 07 — Salon haussmannien rouille

[Recherche décor](./RECHERCHE-DECORS.md#6-salon-haussmannien-blanc-et-velours-rouille--deux-appliques)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a real built Paris salon and locks the historic white mouldings, marble fireplace, chevron parquet, rust velvet, stone table, perspective and neutral daylight. Images 2 and 3 lock the real DARK WALNUT Silex 30. Image 4 locks cream-travertine texture only.
Primary request: Create an original photorealistic editorial salon in a lived-in Haussmann apartment and install EXACTLY TWO identical Silex 30 sconces symmetrically, one on each side of the fireplace mirror, each centered within its own quiet moulded wall panel.
Scene/backdrop: restored chalk-white mouldings and cornices, white marble mantel with black cast-iron firebox, brown chevron parquet, restrained rust velvet seating, one monolithic pale-stone coffee table and two low dark-walnut stools. Remove the existing wall lights and ceiling chandelier from the source logic.
Composition/framing: square 1:1, eye-level wide frontal three-quarter view; exactly two complete wall sconces are visible at honest 30 × 25 cm scale, same mounting height and mirrored spacing around the fireplace axis, without mirroring the product geometry itself.
Lighting/mood: soft early-afternoon window light from left around 4500 K; globe on at 2700 K, contained warm halo, travertine and dark walnut still legible.
Product lock: exact larger porous cream-travertine rear disk, smaller dark-walnut disk offset left and opal hemisphere at the overlap offset right. No pale oak.
Constraints: EXACTLY TWO sconces and no third; both keep the same left-offset walnut disk and are not horizontally flipped; no other lamp, person, text, logo, watermark, artwork label, review, rating, price, discount or urgency.
Avoid: one or three sconces, mirrored product geometry, palace opulence, gold product, chandelier, pale wood disk, fireplace fire, CGI mouldings.
```

### 08 — Entrée voûtée ivoire

[Recherche décor](./RECHERCHE-DECORS.md#7-entrée-voûtée-ivoire-à-fresques-bleues--deux-appliques)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a photograph of a real built vaulted interior and locks the ivory arches, mineral floor, pale-blue graphic linework, indirect lighting and frontal geometry. Images 2 and 3 lock the real DARK WALNUT Silex 30. Image 4 locks cream-travertine texture only.
Primary request: Recompose those architectural codes into a credible French residential entrance, not a hotel, and install EXACTLY TWO identical Silex 30 sconces symmetrically on the paired ivory wall panels that frame the main arch.
Scene/backdrop: shallow ivory plaster vaults and pillars, pale limestone floor, slim fluted console in cream with restrained mist-blue inlay, sparse hand-drawn blue mural lines high in the vault, one large dark-green potted palm. No reception desk, signage or commercial lobby cues.
Composition/framing: square 1:1, balanced frontal entrance view; exactly two complete 30 × 25 cm sconces at the same eye-level height and equal distance from the centerline of the arch, with credible scale and negative wall around each.
Lighting/mood: indirect warm-white light concealed in arch reveals around 3500 K plus diffuse side daylight; the opal globe at 2700 K creates a contained halo without flattening the plaster.
Product lock: exact larger porous cream-travertine rear disk, smaller dark-walnut disk offset left and opal hemisphere at the overlap offset right. No pale oak or yellow wood.
Constraints: EXACTLY TWO sconces and no third; both keep the same left-offset walnut disk and are not horizontally flipped; residential entrance; no person, woman, face, desk signage, text, logo, watermark, review, rating, price, discount or urgency.
Avoid: one or three sconces, mirrored product geometry, hotel reception, restaurant, copied mural, Mediterranean resort cliché, pale wood disk, blown white surfaces, CGI arches.
```

### 09 — Entrée théâtrale bleu-noir

[Recherche décor](./RECHERCHE-DECORS.md#8-entrée-théâtrale-bleu-noir-et-terrazzo--deux-appliques)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is a real built Paris entrance and locks the blue-black paneling, smoked mirror, built-in bench, terrazzo floor, bright side opening and dramatic second-day light. Images 2 and 3 lock the real DARK WALNUT Silex 30. Image 4 locks cream-travertine texture only.
Primary request: Create an original photorealistic editorial entrance based on the real source's dark theatrical material logic and install EXACTLY TWO identical Silex 30 sconces in a straight horizontal row above the long integrated bench.
Scene/backdrop: matte blue-black boiserie, one smoked-mirror plane, dark integrated bench, black-gray terrazzo floor, a narrow opening at left revealing warm chevron parquet. Remove the source's table lamps and visible ceiling spots.
Composition/framing: square 1:1, deep vertical entrance perspective; exactly two complete sconces prominent against the dark wall at true 30 × 25 cm scale, same mounting height, evenly spaced over the bench, both front planes readable and uncropped.
Lighting/mood: warm second-day light entering through the left opening around 3600 K, deep but detailed shadows; opal globe is the main warm source at 2700 K and creates a precise halo that reveals the travertine pores and dark-walnut grain.
Product lock: exact larger porous cream-travertine rear disk, smaller dark-walnut disk offset left and opal hemisphere at the overlap offset right. No pale oak, no color drift.
Constraints: EXACTLY TWO sconces and no third; both identical in geometry, finish, orientation and light; no other fixture, person, text, logo, watermark, review, rating, price, discount or urgency.
Avoid: one or three sconces, black product silhouette without material detail, ceiling spot, nightclub, hotel corridor, pale wood, blue wood, CGI gloss.
```

### 10 — Dimensions

```text
Use case: infographic-diagram
Asset type: square Shopify dimensions slide
Input images: Images 1 and 2 are the real supplier Silex 30 in the selected DARK WALNUT finish and override product identity. Image 3 is the supplier dimensions reference and may lock ONLY the sourced values 30 cm width, 25 cm height and 17 cm wall projection; ignore its pale wood color, every other label and the erroneous lampshade value. Image 4 locks only cream-travertine texture.
Primary request: Create a clean photorealistic dimension board on pure white showing the exact Silex 30 wall sconce in DARK WALNUT with one frontal view and one compact side-profile view. Display only the three sourced measurements.
Product lock: preserve the exact larger porous cream-travertine rear disk, smaller dark-walnut disk offset left and opal hemisphere at the overlap offset right. Front overall dimensions are 30 cm wide by 25 cm high. Wall projection is 17 cm. Never use pale oak.
Composition/framing: square 1:1, final intent 1254 × 1254 px; frontal view large on the left, small side profile on the right, generous white margins. Thin dark-gray dimension lines with arrowheads: horizontal width below front view, vertical height beside front view, horizontal wall-to-front depth below side view.
Text (verbatim): "30 cm"; "25 cm"; "17 cm".
Typography: clean dark-gray sans-serif, large and perfectly legible, each value rendered exactly once next to its matching dimension line.
Lighting/mood: neutral studio light, pure white background, minimal soft contact shadow, globe off or softly neutral so materials remain fully legible.
Constraints: the only text or numbers anywhere are exactly "30 cm", "25 cm" and "17 cm"; NEVER use the diameter symbol; no product name, material label, voltage, G9, title, caption, unit variation, extra measurement, erroneous 120 cm value, person, logo, watermark, badge, price, discount or urgency.
Avoid: diameter symbol, letter D or H, "300 mm", "250 mm", "170 mm", "120 cm", pale wood, missing side view, extra arrows, room decor, CGI product redesign.
```

## Mode de génération

Génération image-to-image avec l'outil `imagegen` intégré, un appel distinct par livrable. Chaque décor réel est fourni comme base locale temporaire et les photos fournisseur sont fournies séparément comme verrous produit. Les finales sont enregistrées dans ce dossier, puis contrôlées une par une à 1254 × 1254 px et par hash avant livraison.
