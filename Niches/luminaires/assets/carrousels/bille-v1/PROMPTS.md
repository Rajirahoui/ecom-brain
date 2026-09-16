# Bille — carrousel v1

> Série à générer le 2026-09-10 avec l'outil `imagegen` intégré, à partir des six photos fournisseur AliExpress `1005006977136178`. Recherche préalable : [RECHERCHE-DECORS.md](./RECHERCHE-DECORS.md). Brouillon uniquement ; aucun branchement Shopify.

## Livrables

1. `01-cover-fond-blanc.png` — un seul produit sur blanc pur, sans texte ni décor.
2. `02-chevet-parisien-noyer-chaud.png` — chevet parisien feutré noyer et fibre, lumière chaude. [Recherche décor](./RECHERCHE-DECORS.md#1-chevet-parisien-feutré--noyer-fibre-et-laque-brune)
3. `03-chambre-japandi-rose-poudre.png` — chambre japandi pastel, béton ciré et chêne clair. [Recherche décor](./RECHERCHE-DECORS.md#2-chambre-japandi-pastel--béton-ciré-bois-clair-et-rose-poudré)
4. `04-bureau-integre-bleu-ardoise.png` — bureau intégré bleu dans une chambre parisienne compacte. [Recherche décor](./RECHERCHE-DECORS.md#3-bureau-intégré-bleu--petit-espace-parisien-multifonction)
5. `05-bureau-seventies-inox-ambre.png` — bureau seventies inox, miroir fumé et noyer. [Recherche décor](./RECHERCHE-DECORS.md#4-bureau-seventies-aixois--inox-miroir-et-béton-ciré)
6. `06-chevet-mediterraneen-ocre.png` — chambre méditerranéenne parisienne, jonc de mer et ocre. [Recherche décor](./RECHERCHE-DECORS.md#5-chambre-méditerranéenne-parisienne--jonc-de-mer-ocre-et-noyer)
7. `07-etagere-neo-folklore-cobalt.png` — étagère néo-folklore 2026, cobalt et terre cuite. [Recherche décor](./RECHERCHE-DECORS.md#6-étagère-néo-folklore-2026--terre-cuite-cobalt-et-bois-peint)
8. `08-niche-minerale-travertin.png` — niche minérale parisienne, travertin et noyer. [Recherche décor](./RECHERCHE-DECORS.md#7-niche-minérale-calme--travertin-enduit-taloché-et-noyer-américain)
9. `09-chambre-cocooning-vert-sauge.png` — chambre cocooning vert sauge, chêne blond. [Recherche décor](./RECHERCHE-DECORS.md#8-chambre-cocooning-vert-sauge--papier-peint-texturé-et-chêne)
10. `10-dimensions.png` — packshot coté ; unique inscription `8,5 cm`.

## Verrou produit commun

- Produit vendu : petite veilleuse USB tactile **filaire, sans batterie**.
- Géométrie : cylindre compact à diffuseur laiteux translucide, diamètre réel 8,5 cm ; dôme supérieur très légèrement bombé ; bouton tactile circulaire gris centré au sommet avec petit symbole d'alimentation ; diffuseur aux côtés verticaux et coins très légèrement adoucis ; embase basse blanc cassé séparée par un fin joint ; petit port USB latéral.
- Proportions : conserver exactement le rapport diamètre/hauteur et la hauteur relative de l'embase visibles sur les six photos fournisseur. Ne jamais transformer le produit en lampe champignon, globe, bougie, enceinte, humidificateur ou lampe rechargeable.
- Finition autorisée : diffuseur blanc laiteux et embase blanc cassé uniquement. Aucun autre coloris de corps n'est sourcé.
- Valeurs sourcées : `8,5 cm`, `5 V`, `0–5 W`. Seule `8,5 cm` est affichée, exclusivement sur la slide 10.
- La variante est `Plug-in (no battery)` : ne jamais afficher ni suggérer d'autonomie, de recharge sans fil ou d'usage sans câble.
- Les références fournisseur sont polluées : n'en conserver que la géométrie. Supprimer toute main, personne, manche rose, texte anglais, livre lisible, infographie, nombre et mise en page.
- Exactement une veilleuse dans chaque image. Aucune personne, main, silhouette, visage, photographie de personne, portrait ou reflet humain.
- Aucun texte sur les slides 01 à 09. Aucun logo, filigrane, marque, avis, note, prix, remise, compteur ou urgence sur aucune slide.

## Références produit jointes

Le moteur intégré accepte cinq références maximum. Les six fichiers suivants ont donc été réunis sans retouche dans une planche de contact temporaire, jointe à chaque génération comme `Image 1`. Les vues `01.jpg`, `04.jpg`, `05.jpg` et `06.jpg` ont aussi été jointes séparément comme `Images 2-5` pour agrandir la silhouette, les modes lumineux, le port USB et le bouton tactile. La planche temporaire n'est pas un livrable. Les six sources restent des verrous produit, jamais des décors à reproduire :

- `../../products/ae-1005006977136178/01.jpg`
- `../../products/ae-1005006977136178/02.jpg`
- `../../products/ae-1005006977136178/03.jpg`
- `../../products/ae-1005006977136178/04.jpg`
- `../../products/ae-1005006977136178/05.jpg`
- `../../products/ae-1005006977136178/06.jpg`

## Direction des prompts

- Use case : `product-mockup` pour les slides studio ; `compositing` pour les huit décors.
- Format carré 1:1 ; intention finale 1254 × 1254 px ; photographie éditoriale photoréaliste, textures réelles, pas de rendu CGI.
- Régime varié : huit familles architecturales et chromatiques distinctes, recomposées depuis [RECHERCHE-DECORS.md](./RECHERCHE-DECORS.md).
- Le produit reste petit et crédible : diamètre réel 8,5 cm par rapport au chevet, au bureau, à l'étagère et aux objets proches.
- Dans les scènes sombres, garder assez de lumière d'appoint pour lire l'embase, le bouton supérieur et les bords du diffuseur ; aucune surexposition blanche qui efface la forme.
- Le câble USB blanc est discret mais physiquement plausible dans les scènes où le port latéral est visible. Ne jamais montrer la lampe fonctionnant loin de toute alimentation comme un modèle rechargeable.
- Aucun intérieur source n'est reproduit ; seules ses matières, associations chromatiques, implantation et logique d'éclairage sont transposées.

## Prompts finaux exacts

### 01 — Cover fond blanc

```text
Use case: product-mockup
Asset type: square Shopify product-gallery cover
Input images: Images 1-6 are the six real supplier photos of the same Bille USB touch night light. Use all six only as a strict geometry and finish lock. Ignore and remove every supplier hand, person, pink sleeve, room, book, English phrase, infographic and number.
Primary request: Create a clean photorealistic studio packshot of EXACTLY ONE Bille night light on a pure white seamless background, isolated with no furniture and no decor. Show the real product switched on at a soft neutral-warm level while preserving visible edges and the milky diffuser shape.
Subject: the exact compact cylindrical night light from the supplier photos, real 8.5 cm diameter scale, translucent milky-white diffuser with nearly vertical sides and softly eased edges, subtly domed top, small circular gray touch control centered on top, low warm-white base separated by a fine seam, small side USB port and a short discreet white USB cable exiting naturally toward the rear edge. Preserve the supplier diameter-to-height ratio and base height exactly.
Composition/framing: square 1:1, final intent 1254 × 1254 px; eye-level slight three-quarter product view so the top control and side base are legible; centered, complete silhouette, product occupies about 68 percent of canvas height, generous white padding.
Lighting/mood: high-end softbox product photography, neutral fill with a gentle internal warm glow; pure white #FFFFFF background, very light natural contact shadow only, crisp product edges without blown highlights.
Constraints: EXACTLY ONE product; wired USB plug-in model with no battery; identical geometry and off-white finish to the supplier references; no text anywhere; no logo, brand, watermark, label, review, rating, price, discount, urgency, extra object, furniture or decor; no people, hands, silhouettes, faces, portraits or human reflections.
Avoid: mushroom lamp, globe lamp, candle, speaker, humidifier, rechargeable or cordless appearance, brass or wood base, changed proportions, oversized base, flat button, missing USB port, heavy shadow, gray background, clipped product, CGI, supplier text.
```

### 02 — Chevet parisien feutré

[Recherche décor](./RECHERCHE-DECORS.md#1-chevet-parisien-feutré--noyer-fibre-et-laque-brune)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-6 are strict product locks for the exact Bille USB touch night light. Use only its geometry, proportions, milky diffuser, centered top touch control, low off-white base and side USB port. Do not reproduce supplier rooms, hands, people, English text, books, infographics or layouts.
Primary request: Create an original photorealistic editorial photograph of a sophisticated but believable Paris bedroom at blue hour, with EXACTLY ONE Bille night light on a small bedside table at hand height.
Scene/backdrop: matte-satin tobacco-brown wall, old smoked-oak parquet, low bed with an angular natural-fiber headboard and plain ecru linen. Use a compact cylindrical bedside table wrapped in banana-fiber weave and one restrained dark-red travertine detail.
Subject/placement: one exact Bille lamp centered on the bedside table, less than 30 cm from the mattress edge, real 8.5 cm diameter scale. The discreet white USB cable exits the real side port and runs behind the table. Keep clear air around the lamp.
Composition/framing: square 1:1, final intent 1254 × 1254 px; intimate eye-level three-quarter bedside vignette, lamp in the foreground lower third, enough bed and parquet visible to establish the room; no copied source composition.
Lighting/mood: blue-hour window ambience around 5200 K, very low room exposure, lamp glow around 2700 K as the main warm point, controlled reflections on the brown wall, visible diffuser edges and base.
Color palette/materials: tobacco #6A4938, smoked oak #4A3025, ecru #E8DECF, dark red travertine #8A5146, tactile woven fiber and natural linen.
Product lock: preserve exact supplier diameter-to-height ratio, subtly domed top, circular gray touch control centered on top, vertical milky sides, low off-white base and fine seam. Wired USB plug-in model, no battery.
Constraints: EXACTLY ONE lamp; no other lamp; no people, hands, silhouettes, faces, portraits, framed human photos or human reflections; no text, logo, watermark, review, rating, price, discount or urgency.
Avoid: hotel suite, gold luxury, generic beige room, excessive props, bedside pendant, mushroom lamp, cordless appearance, oversized product, blown-out diffuser, CGI.
```

### 03 — Chambre japandi rose poudré

[Recherche décor](./RECHERCHE-DECORS.md#2-chambre-japandi-pastel--béton-ciré-bois-clair-et-rose-poudré)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-6 are strict geometry and finish locks for one Bille USB touch night light. Remove and ignore every supplier hand, person, pink sleeve, English phrase, number, infographic and room.
Primary request: Create an original photorealistic editorial photograph of a calm Japandi-influenced bedroom in a Paris apartment, with EXACTLY ONE Bille night light on a mineral bedside plinth.
Scene/backdrop: very pale powder-pink mineral wall, off-white ceiling and beams, warm-gray polished concrete floor, low pale-oak bed, plain ecru linen, one tiny unfilled travertine vase with no flowers.
Subject/placement: one exact Bille lamp slightly toward the bed on a monolithic warm-gray waxed-concrete bedside plinth, real 8.5 cm diameter scale. A discreet white USB cable runs from the side port toward the wall.
Composition/framing: square 1:1, final intent 1254 × 1254 px; low eye-level three-quarter view, clean asymmetric composition, lamp crisp and dominant but small relative to the bed, no copied source layout.
Lighting/mood: diffuse overcast morning from the side around 4200 K; lamp softly lit around 3000 K; natural filmic contrast, matte surfaces, visible diffuser contour.
Color palette/materials: powder pink #D9B9B1, warm white #F2EEE7, waxed gray #AAA39A, pale oak #C8A67A, linen and subtle concrete texture.
Product lock: exact compact cylinder, supplier diameter-to-height ratio, milky translucent diffuser, gently domed top, centered circular gray touch control, low off-white base and real side USB port. Plug-in with no battery.
Constraints: EXACTLY ONE lamp; no people, hands, silhouettes, faces, portraits, framed photos or human reflections; no text, logo, watermark, review, rating, price, discount or urgency.
Avoid: Scandinavian showroom, generic beige Japandi, clutter, plants, flowers, cordless lamp, mushroom silhouette, opaque shade, exaggerated scale, CGI.
```

### 04 — Bureau intégré bleu ardoise

[Recherche décor](./RECHERCHE-DECORS.md#3-bureau-intégré-bleu--petit-espace-parisien-multifonction)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-6 are the only product references and strictly lock the exact Bille lamp geometry and off-white finish. Ignore all supplier people, hands, clothing, English text, numbers and graphic layouts.
Primary request: Create an original photorealistic editorial image of a compact built-in desk inside a French bedroom, with EXACTLY ONE Bille USB touch light placed at the back corner within hand reach.
Scene/backdrop: matte slate-blue built-in wall niche and handleless cabinetry, adjacent chalk-white wall, medium-oak parquet, shallow floating desk integrated into the joinery.
Furniture/materials: curved-wood compact chair, blue-gray wool desk mat, one closed blank notebook and one unbranded pencil, no screen and no readable paper.
Subject/placement: one exact Bille lamp at the rear corner of the desk, real 8.5 cm diameter scale. Its white USB cable exits the side port and passes cleanly through a small cable grommet. The lamp remains visibly wired.
Composition/framing: square 1:1, final intent 1254 × 1254 px; frontal architectural three-quarter view showing the niche, desk and a narrow hint of bed; lamp at a visual intersection, never oversized.
Lighting/mood: neutral mid-afternoon side light around 4000 K, subtle lamp glow around 3000 K, soft real shadows and lightly lived-in editorial texture.
Color palette/materials: slate blue #526779, chalk #F1EEE8, oak #B98E62, blue-gray wool #7C8790.
Product lock: exact compact cylindrical milky diffuser, supplier proportions, softly domed top, centered circular gray touch control, low off-white base, side USB port. Plug-in no-battery model.
Constraints: EXACTLY ONE lamp and no other luminaire in frame; no people, hands, silhouettes, faces, portraits, human photographs or reflections; no text, logo, watermark, review, rating, price, discount or urgency.
Avoid: corporate office, gaming setup, large desk lamp, LED strip, cordless appearance, product enlarged beyond 8.5 cm scale, clutter, CGI.
```

### 05 — Bureau seventies inox et ambre

[Recherche décor](./RECHERCHE-DECORS.md#4-bureau-seventies-aixois--inox-miroir-et-béton-ciré)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-6 strictly lock the exact Bille USB touch lamp. Preserve only its real geometry, proportions, centered top control, milky diffuser, low off-white base and USB port. Eliminate every supplier hand, person, pink sleeve, English phrase, number, infographic and room.
Primary request: Create an original high-end but believable seventies-revisited home-office photograph in an Aix-en-Provence apartment, with EXACTLY ONE Bille lamp on a low brushed-stainless-steel return beside a compact walnut desk.
Scene/backdrop: one smoked-mirror wall with fine joints, one sand-colored plaster wall, warm-gray waxed-concrete floor. Add a compact walnut desk and one tubular-chrome chair with burnt-orange upholstery; no branded electronics.
Subject/placement: one exact Bille lamp on the stainless-steel return at hand height, real 8.5 cm diameter scale, white USB cable following the rear edge to a hidden power source.
Composition/framing: square 1:1, final intent 1254 × 1254 px; diagonal editorial three-quarter view unlike previous scenes, controlled depth, lamp sharp near center-left, mirror reflects architecture only and never duplicates the lamp.
Lighting/mood: late autumn afternoon around 3600 K plus Bille at 2700 K, soft amber reflection on brushed steel and smoked mirror, visible product edges, fine film grain.
Color palette/materials: smoked mirror #6E6863, stainless #B8BEC1, walnut #624634, burnt orange #C76A3C, sand #C9B49B.
Product lock: exact supplier compact cylinder and diameter-to-height ratio, milky translucent sides, subtly domed top, centered circular gray touch control, low off-white base and real side USB port; wired plug-in, no battery.
Constraints: EXACTLY ONE physical lamp and no reflected duplicate; no other lamp; no people, hands, silhouettes, faces, portraits, human photographs or reflections; no text, logo, watermark, rating, price, discount or urgency.
Avoid: retro pastiche, disco, chrome overload, casino Art Deco, multiple reflected lamps, cordless appearance, mushroom lamp, altered base, oversized product, CGI.
```

### 06 — Chevet méditerranéen ocre

[Recherche décor](./RECHERCHE-DECORS.md#5-chambre-méditerranéenne-parisienne--jonc-de-mer-ocre-et-noyer)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-6 are strict locks for the exact Bille USB touch night light. Do not reuse supplier staging, people, hands, books, clothing, English text, numbers or graphics.
Primary request: Create an original photorealistic editorial bedroom in a small Paris apartment with restrained Mediterranean influences, showing EXACTLY ONE Bille lamp on a shallow walnut bedside shelf.
Scene/backdrop: matte dusty-ochre wall with a fine tone-on-tone wave relief, dark-oak parquet, woven seagrass headboard, plain ecru linen curtain and bedding, one sculpted wood handle detail.
Subject/placement: one exact Bille lamp alone on the wall-mounted walnut bedside shelf at hand height, real 8.5 cm diameter scale. Keep the product unobstructed. The discreet white USB cable exits its side port and drops behind the headboard panel.
Composition/framing: square 1:1, final intent 1254 × 1254 px; close side-on bedside crop with a different camera angle from slides 02 and 03, shelf crossing the lower third, enough headboard and parquet to establish the room.
Lighting/mood: softened sunset through linen around 3200 K; lamp glow 2700 K, warm but not overexposed, truthful shadows and textile grain.
Color palette/materials: dusty ochre #C78669, walnut #5B3B2D, seagrass #B79A6E, ecru #E8DDCA.
Product lock: preserve exact compact cylinder, supplier diameter-to-height ratio, milky diffuser, subtly domed top, centered gray circular touch control, low off-white base, side USB port. Plug-in no-battery product.
Constraints: EXACTLY ONE lamp; no other luminaire; no people, hands, silhouettes, faces, portraits, photos or human reflections; no flowers; no text, logo, watermark, review, rating, price, discount or urgency.
Avoid: coastal blue, hotel resort, arches, rattan overload, cordless lamp, mushroom shape, giant night light, hidden button, CGI.
```

### 07 — Étagère néo-folklore cobalt

[Recherche décor](./RECHERCHE-DECORS.md#6-étagère-néo-folklore-2026--terre-cuite-cobalt-et-bois-peint)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-6 strictly lock the real Bille lamp shape, scale, finish and construction. Ignore and remove all supplier persons, hands, sleeves, books, English text, numbers, icons, infographics and room layouts.
Primary request: Create an original photorealistic editorial photograph of a colorful 2026 neo-folklore reading corner in a French family apartment, with EXACTLY ONE Bille night light placed in a generous low bookshelf niche at hand height.
Scene/backdrop: ivory limewashed wall, matte terracotta small-tile floor with light grout, low shelving in muted cobalt-painted pine, one terracotta-colored inner niche.
Furniture/objects: two restrained abstract handcrafted objects only, one in unglazed ceramic and one simple painted-wood geometric form; no human or animal motifs, no readable books.
Subject/placement: one exact Bille lamp centered with generous space in the largest shelf compartment, real 8.5 cm diameter scale; the white USB cable disappears through the cabinet back from the real side port.
Composition/framing: square 1:1, final intent 1254 × 1254 px; straight-on low architectural view, shelf grid creates rhythm, lamp is the single luminous object and remains easy to reach.
Lighting/mood: clear late morning around 4300 K; lamp set to a natural soft glow around 3500 K; crisp but gentle daylight, realistic matte materials.
Color palette/materials: ivory #EFE7D8, muted cobalt #355B75, terracotta #B76549, straw yellow #D5B55A.
Product lock: exact supplier compact cylinder, milky translucent diffuser, real diameter-to-height ratio, subtly domed top, centered circular gray touch control, low off-white base, side USB port; wired model, no battery.
Constraints: EXACTLY ONE lamp; no other lamp; no people, hands, silhouettes, faces, portraits, figurines, human photos or reflections; no text, logo, watermark, review, rating, price, discount or urgency.
Avoid: themed folk costume, cultural symbols, maximalist clutter, nursery clichés, rainbow palette, cordless lamp, toy-like product, altered geometry, CGI.
```

Le premier rendu ne montrait ni port ni câble et a été rejeté. Correctif final exact appliqué au rendu initial :

```text
Use case: precise-object-edit
Asset type: corrected square Shopify lifestyle product-gallery image
Input images: Image 1 is the edit target. Image 2 is a contact sheet of all six real supplier photos. Images 3-4 are enlarged supplier views showing the real side USB port and cable.
Primary request: Keep Image 1 unchanged, including the exact room, cobalt shelving, terracotta niche, objects, lighting, camera angle, crop, and the single Bille lamp. Change only the lamp's wired power detail: add the real small side USB port low on the off-white base and a thin white USB cable visibly plugged into it, then route the cable naturally toward a tiny opening in the back of the shelf. The cable must be visible for at least 12 cm of its run so the product clearly reads as plug-in, not cordless.
Product invariants: preserve the exact Bille lamp geometry, proportions, size, milky diffuser, domed top, centered gray touch control, low off-white base, warm glow and placement from Image 1.
Constraints: EXACTLY ONE lamp, no reflected copy; no people, hands, silhouettes, faces, portraits or human reflections; no text, logo, watermark, price, rating or urgency.
Avoid: cordless appearance, USB port floating on diffuser, cable emerging from the wrong place, second cable, second lamp, changes to decor, CGI.
```

### 08 — Niche minérale travertin

[Recherche décor](./RECHERCHE-DECORS.md#7-niche-minérale-calme--travertin-enduit-taloché-et-noyer-américain)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-6 are strict product references for the same Bille USB touch night light. Preserve only the true product and remove every supplier hand, person, clothing, English phrase, number, infographic, book cover and staging.
Primary request: Create an original photorealistic editorial vignette of a calm built-in wall niche in a contemporary Paris apartment, with EXACTLY ONE Bille lamp on a thick integrated shelf.
Scene/backdrop: hand-troweled warm-string plaster across wall and ceiling, ivory travertine niche frame, American-walnut back panel, pale-oak floor glimpsed below.
Furniture/objects: thick walnut shelf, one closed blank book with no readable marks and one small matte-black abstract ceramic pebble, leaving most of the niche empty.
Subject/placement: one exact Bille lamp on the left third of the shelf, real 8.5 cm diameter scale, almost frontal, surrounded by negative space. Its discreet white USB cable exits the side port and disappears through a small rear opening.
Composition/framing: square 1:1, final intent 1254 × 1254 px; precise frontal architectural crop, vertical niche frame visible, product dominant through contrast rather than scale.
Lighting/mood: very diffuse morning daylight around 4000 K, lamp warm-white around 3000 K, slight soft reflection on travertine, restrained shadows and real stone pores.
Color palette/materials: string #C8BCAA, travertine #D8C8AF, walnut #6B4B36, matte black #242321.
Product lock: exact compact supplier cylinder, real proportions, translucent milky diffuser, softly domed top, centered circular gray touch control, low off-white base and side USB port. USB plug-in, no battery.
Constraints: EXACTLY ONE lamp; no other light fixture; no people, hands, silhouettes, faces, portraits, photographs or human reflections; no text, logo, watermark, rating, price, discount or urgency.
Avoid: beige showroom, luxury hotel, oversized niche, ornate stone, multiple ceramics, cordless appearance, mushroom lamp, blown diffuser, CGI.
```

### 09 — Chambre cocooning vert sauge

[Recherche décor](./RECHERCHE-DECORS.md#8-chambre-cocooning-vert-sauge--papier-peint-texturé-et-chêne)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Images 1-6 strictly lock the exact geometry, off-white finish and scale of one Bille USB touch lamp. Ignore all supplier rooms, people, hands, sleeves, English wording, numbers and graphics.
Primary request: Create an original photorealistic editorial photograph of a contemporary cocooning bedroom in a French home on a rainy early evening, with EXACTLY ONE Bille lamp on a blond-oak bedside cabinet.
Scene/backdrop: sage-green textile-textured wallpaper without figurative pattern, blond-oak or natural-cork floor, ecru boucle headboard, plain forest-green wool blanket.
Furniture/objects: compact blond-oak one-drawer bedside cabinet and one small stoneware catchall, no flowers, no framed pictures.
Subject/placement: one exact Bille lamp near the inner edge of the bedside cabinet within hand reach, real 8.5 cm diameter scale. White USB cable exits the side port and runs discreetly behind the cabinet.
Composition/framing: square 1:1, final intent 1254 × 1254 px; quiet close three-quarter view from slightly above mattress height, lamp crisp in the foreground, rainy window glow visible only as soft off-frame direction.
Lighting/mood: cool rainy ambient light around 5000 K against lamp glow at 2700 K, comfortable but not sentimental, realistic wool, wallpaper and oak grain, diffuser shape fully readable.
Color palette/materials: sage #8E9A82, blond oak #C6A675, ecru #E5DDD0, forest green #455847.
Product lock: exact supplier compact cylinder, diameter-to-height ratio, milky translucent diffuser, gently domed top, centered circular gray touch control, low off-white base, side USB port; wired no-battery model.
Constraints: EXACTLY ONE lamp; no other luminaire; no people, hands, silhouettes, faces, portraits, human photos or reflections; no text, logo, watermark, review, rating, price, discount or urgency.
Avoid: rustic cabin, cottagecore, children's nursery, generic beige room, candles, cordless lamp, hidden cable when port is visible, oversized product, CGI.
```

### 10 — Dimensions

```text
Use case: infographic-diagram
Asset type: square Shopify product-gallery dimensions slide
Input images: Images 1-6 are strict geometry and finish locks for the exact Bille USB touch night light. Ignore and remove all supplier hands, people, clothing, English text, numbers, infographics, books and room staging.
Primary request: Create a clean photorealistic studio dimensions packshot of EXACTLY ONE Bille lamp, switched off so its true milky-white diffuser geometry and low off-white base remain fully visible. Add one simple horizontal dimension line spanning the product's real diameter at its widest point.
Scene/backdrop: seamless very light warm-white studio background with no furniture, decor or extra object.
Subject: exact compact cylindrical supplier product, real 8.5 cm diameter, translucent milky diffuser, subtly domed top, circular gray touch control centered on top, low off-white base separated by a fine seam, small side USB port; preserve exact supplier diameter-to-height ratio and base height.
Composition/framing: square 1:1, final intent 1254 × 1254 px; straight-on slight high angle so top control and full silhouette are visible; product centered and large with generous margins; one thin dark-gray horizontal dimension line with modest end ticks.
Text (verbatim): "8,5 cm"
Typography: render exactly once in a clean medium-weight sans serif, dark gray, large and legible on mobile; place directly above the horizontal dimension line. Use the French decimal comma. No other letters, words, numbers or symbols.
Lighting/mood: neutral soft studio photography, even illumination, tiny natural contact shadow, accurate off-white material and crisp silhouette.
Constraints: EXACTLY ONE product and EXACTLY ONE text label reading "8,5 cm"; no vertical dimension, no height, no repeated value, no diameter symbol, no 5 V, no wattage, no autonomy, no mode labels; wired USB plug-in model with no battery; no people, hands, silhouettes, faces, portraits or reflections; no logo, brand, watermark, review, rating, price, discount or urgency.
Avoid: 8.5CM, 8.5 cm, 8,5CM, Ø, arrows suggesting another measurement, three-axis diagram, exploded view, cordless battery claim, mushroom lamp, altered proportions, CGI.
```

## QC obligatoire avant livraison

- Ouvrir les dix PNG en grand et comparer le produit aux six références.
- Vérifier exactement un exemplaire dans chaque image et aucun reflet qui crée un second exemplaire.
- Vérifier l'absence totale de personne, main, silhouette, portrait, reflet humain et femme.
- Vérifier l'absence de texte sur 01 à 09 ; sur 10, seul `8,5 cm` apparaît exactement une fois.
- Vérifier que le câble/port USB et le caractère filaire ne contredisent jamais la variante sans batterie.
- Vérifier format carré, dimensions 1254 × 1254, dix noms attendus et unicité des hashes.
