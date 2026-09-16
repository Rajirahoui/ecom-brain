# Colonne 183 — carrousel v1, reprise du 2026-09-13

> `01-cover-fond-blanc.png` est conservée sans modification. Les slides 02 à 10 ont été régénérées le 2026-09-13 avec l’outil `imagegen` intégré, à partir de vraies photographies d’intérieurs et de verrous produit issus des photos fournisseur AliExpress `1005009580354246`. Recherche : [RECHERCHE-DECORS.md](./RECHERCHE-DECORS.md). Brouillon uniquement ; rien n’est branché sur Shopify.

## Livrables

1. `01-cover-fond-blanc.png` — packshot intégral noir sur fond blanc pur, conservé de la première passe, sans texte.
2. `02-parisien-noyer-bouclette-noir.png` — salon parisien noyer et bouclette, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#1-paris-feutré--noyer-bouclette-et-lin-sable)
3. `03-seventies-okoume-tabac-noir.png` — coin lecture seventies parisien, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#2-seventies-parisien--okoumé-chrome-et-laine-tabac)
4. `04-campagne-bievres-chaux-chene-noir.png` — salon de campagne biévroise, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#3-campagne-biévroise--chaux-claire-et-poutres-de-chêne)
5. `05-saint-tropez-zellige-bois-noir.png` — salon contemporain de Saint-Tropez, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#4-saint-tropez-contemporain--bois-blanchi-zellige-brun-et-pierre-claire)
6. `06-art-deco-ternes-loupe-travertin-noir.png` — salon Art déco aux Ternes, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#5-art-déco-aux-ternes--loupe-de-noyer-travertin-et-vert-profond)
7. `07-rive-gauche-mineral-noyer-noir.png` — salon minéral rive gauche, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#6-rive-gauche-monacale--enduit-taloché-travertin-et-noyer-américain)
8. `08-provence-mid-century-pierre-noir.png` — villa mid-century provençale, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#7-provence-mid-century--pierre-ocre-rainurée-et-frisette-sombre)
9. `09-art-nouveau-bleu-nuit-noir.png` — salon Art nouveau parisien bleu nuit, sans texte. [Recherche décor](./RECHERCHE-DECORS.md#8-art-nouveau-parisien--crème-velours-bleu-nuit-et-verre)
10. `10-dimensions.png` — packshot coté avec uniquement `183 cm`, `25 cm` et `3,5 cm`, sans symbole de diamètre.

## Verrou produit commun

- Référence 1 : `01-cover-fond-blanc.png`, packshot déjà validé, utilisé comme verrou propre de silhouette et de gamme.
- Références 2 à 4 : `02.jpg`, `04.jpg` et `06.jpg` du dossier fournisseur. Elles verrouillent la tête orientable, le col de cygne, la tige, la base, les proportions et la finition noire. Leur texte allemand, leurs décors, télécommandes, personnages et infographies sont systématiquement ignorés.
- Référence 5 des slides 02 à 09 : la photo d’intérieur réelle correspondante, téléchargée temporairement depuis l’URL consignée dans `RECHERCHE-DECORS.md`. Elle verrouille l’architecture, les matières et la logique lumineuse, sans être publiée ni reproduite à l’identique.
- Produit exact : un seul lampadaire noir de 183 cm ; base circulaire plate et fine ; tige verticale droite ; petit sommet sphérique ; col de cygne court ; tête plate ovale orientable, bord noir fin et diffuseur blanc inférieur, orientée vers le haut.
- Finition unique : noir. Puissance unique : 32 W. La télécommande n’apparaît jamais.
- Cotes affichées : hauteur totale `183 cm`, largeur de base `25 cm`, épaisseur de base `3,5 cm`, telles que gravées sur la planche fournisseur. Aucun symbole de diamètre.
- Exactement un lampadaire par image. Aucune personne, main ou silhouette. Aucun autre lampadaire.
- Zéro texte sur les slides 01 à 09. Zéro logo, watermark, marque, avis, note, prix, remise, urgence ou texte allemand sur toute la série.

## Direction des prompts

- Format carré 1:1 natif, 1254 × 1254 px, photographie éditoriale photoréaliste.
- Huit familles architecturales distinctes et françaises, chacune ancrée dans une photographie d’intérieur réellement construite et photographiée.
- Le décor réel est la base : volumes, matériaux, ouvertures et source de lumière restent cohérents. Le cadrage, le mobilier secondaire et les objets sont recomposés pour ne pas reproduire la photographie source.
- Le produit reste entier et contrôlable à l’échelle de 183 cm ; base hors circulation ; tête vers une surface de plafond réellement présente.
- Les prompts sont exécutés séparément afin d’éviter les contaminations de décor et les doublons de composition.

## Prompts finaux exacts

### 01 — Cover fond blanc, conservée

Ce prompt appartient à la première passe. Il est conservé pour reproductibilité mais n’a pas été relancé lors de la reprise.

```text
Use case: product-mockup
Asset type: square Shopify product-gallery cover
Input images: Images 1-6 are the six real supplier photographs of the same lamp. Use all of them only as a strict product-geometry lock. Ignore and remove every supplier room, person, hand, remote control, cable emphasis, inset, German text, graphic, logo and layout.
Primary request: Create a clean photorealistic full-length studio packshot of exactly one black Colonne 183 floor lamp on a pure white seamless background.
Subject: preserve the exact supplier product: thin flat round black base, straight thin vertical black pole, small spherical finial visible at the top, short rounded gooseneck emerging beside the finial, and a thin flat orientable oval head close to the pole with a narrow black rim and white lower diffuser, aimed upward. Height-to-base and height-to-head proportions must match the supplier photographs. The lamp is black only. No remote control.
Composition/framing: square 1:1, final intent 1254 × 1254 px; entire lamp fully visible from base to head with comfortable white margins; centered; head shown in a clear three-quarter view; product occupies about 82 percent of canvas height.
Lighting/mood: neutral soft studio light; lamp switched off so the exact silhouette and black finish remain legible; only a very faint natural grounding shadow.
Color palette: pure white #FFFFFF and supplier black #151515.
Constraints: exactly one lamp; preserve geometry and proportions over all styling; no text, dimensions, logo, brand, watermark, label, review, rating, price, discount, urgency, furniture, room, person, hand, silhouette, remote control or extra object.
Avoid: arched floor lamp, long cantilever arm, double-head lamp, reading-light branch, torchiere bowl, circular ring head, thick pole, tall base, tripod, cropped product, heavy shadow, gray background, CGI.
```

### 02 — Paris noyer et bouclette

[Recherche décor](./RECHERCHE-DECORS.md#1-paris-feutré--noyer-bouclette-et-lin-sable)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is the already approved clean product lock. Images 2-4 are real supplier locks for the full silhouette, gooseneck, oval head, base, proportions and black finish. Image 5 is the real built-and-photographed AD interior reference and is the architectural base.
Primary request: Recompose the real interior into an original editorial square photograph while preserving its architecture, materials, window position and lighting logic, then install exactly ONE locked black Colonne 183 floor lamp naturally behind the left end of the sofa.
Scene/backdrop: Paris salon derived from Image 5: full walnut wall panels with thin battens, white recessed cornice, cream boucle curved sofa, walnut-framed cream lounge chair, pale rounded coffee table and sand linen curtains. Simplify and change the crop; remove recognizable artworks and the original lamp.
Product lock: exact 183 cm black torchiere from Images 1-4: thin flat round base, straight vertical stem, short curved gooseneck, thin flat oval adjustable head angled upward. Never redraw, thicken or reproportion it. No remote control, cable, hand or person.
Composition/framing: square 1:1, final intent 1254 × 1254 px; architectural three-quarter view; full lamp visible at truthful 183 cm scale, base protected behind the sofa arm, head below the cornice.
Lighting/mood: late-afternoon daylight visibly enters from the French window on the left around 4200 K; lamp emits a restrained 2700 K upward wash onto the cornice with physically plausible shadows.
Constraints: exactly one lamp, black only, no other floor lamp, no people, no text, no logo, no watermark, no brand, no review, no rating, no price, no urgency. Preserve the source room's material realism but do not reproduce the photograph exactly.
Avoid: remote control, two lamps, arched floor lamp, fabric shade, dome head, downward light, floating base, invented light source, CGI, generic beige AI room.
```

### 03 — Seventies okoumé et tabac

[Recherche décor](./RECHERCHE-DECORS.md#2-seventies-parisien--okoumé-chrome-et-laine-tabac)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is the approved clean product lock. Images 2-4 are real supplier locks for exact black geometry and proportions. Image 5 is a real photographed Paris interior and must remain the architectural and lighting base.
Primary request: Recompose Image 5 into an original compact 1970s Paris reading corner and add exactly ONE locked black Colonne 183 floor lamp to the left of the low swivel chair.
Scene/backdrop: preserve the ivory matte walls and high angled ceiling line, straight-strip oak parquet, okoume-framed opening, tobacco wool swivel chair on a black disc base, champagne-metal modular cabinet and pale travertine coffee table. Change accessory placement and crop; remove the existing sculptural light and identifiable art.
Product lock: exact 183 cm black floor lamp from Images 1-4, with a thin flat round base, straight vertical stem, short gooseneck and very thin flat oval adjustable uplight head. No redesign or altered scale.
Composition/framing: square 1:1, 1254 × 1254 intent; editorial eye-level view, full lamp clearly visible and correctly scaled beside the chair, base on the parquet outside the walking path.
Lighting/mood: warm late-afternoon natural light from off-frame left around 3800 K, plus a restrained 2700 K upward pool from the lamp on the high ivory ceiling; source and shadow direction must be coherent.
Constraints: exactly one black lamp; no remote, cable prominence, hands, silhouettes or people; no text, logo, watermark, review, rating, price or urgency; no other floor lamp.
Avoid: generic Japandi, invented room, arched lamp, drum shade, round globe head, oversized lamp, duplicated product, CGI.
```

### 04 — Campagne biévroise

[Recherche décor](./RECHERCHE-DECORS.md#3-campagne-biévroise--chaux-claire-et-poutres-de-chêne)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is the approved product lock. Images 2-4 are real supplier locks for silhouette, head articulation, thin base and black finish. Image 5 is a real photographed renovated house in Bievres and is the architectural base.
Primary request: Recompose the real room into an original editorial French-country salon and install exactly ONE locked black Colonne 183 floor lamp behind the right return of the sofa.
Scene/backdrop: pale velvety limewash walls, massive sanded and revarnished oak beams, solid-oak floor in varied plank widths, off-white linen sectional, brown Scandinavian sideboard and one restrained dark coffee table. Keep the right-side window as the daylight source. Remove the original pendant, tapestry, recognizable artworks and clutter.
Product lock: exact 183 cm black torchiere from Images 1-4: thin flat round base, straight stem, short curved gooseneck, thin flat oval adjustable head aimed upward. Preserve every proportion.
Composition/framing: square 1:1, 1254 × 1254 intent; calm eye-level architectural view; the complete lamp is visible at realistic scale, its base protected behind the sofa and its head between beams without touching them.
Lighting/mood: overcast morning daylight visibly enters from the right window around 4800 K; lamp at 2700 K casts a soft upward wash between two beams, with natural shadows and truthful textures.
Constraints: exactly one lamp, black only; no remote control, visible cable, person, hand, silhouette, text, logo, watermark, brand, review, price or urgency; no copied artwork.
Avoid: fake rustic clutter, chalet, Mediterranean arches, generic beige AI styling, thick base, bent main stem, dome shade, second lamp, CGI.
```

### 05 — Saint-Tropez, zellige et bois blanchi

[Recherche décor](./RECHERCHE-DECORS.md#4-saint-tropez-contemporain--bois-blanchi-zellige-brun-et-pierre-claire)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is the approved clean product lock. Images 2-4 are real supplier locks for exact geometry, articulation, proportions and black finish. Image 5 is a real built-and-photographed Saint-Tropez villa interior and must anchor the architecture and daylight.
Primary request: Recompose Image 5 into an original editorial salon and install exactly ONE locked black Colonne 183 floor lamp between the left sofa and the side glazing.
Scene/backdrop: keep the whitewashed timber roof structure, pale walls, brown zellige chimney panel, limestone floor, off-white linen sofas, honey-toned cane chairs and geometric wool rug. Simplify the room and alter furniture arrangement/crop; remove existing lighting, recognizable art and decorative copies.
Product lock: exact 183 cm black torchiere from Images 1-4: thin flat round base, straight vertical stem, short curved gooseneck and thin flat oval adjustable uplight head. No redesign, no gold, no other color.
Composition/framing: square 1:1, 1254 × 1254 intent; balanced architectural view with one sofa and a cane chair, full lamp visible at credible scale, base on limestone outside the rug and protected by the sofa.
Lighting/mood: bright Mediterranean daylight visibly enters from the lateral glazing around 5000 K; lamp emits a subtle 4000 K upward wash onto the whitewashed timber, with coherent soft shadows.
Constraints: exactly one black lamp; no remote, people, hands, silhouettes, text, logo, watermark, review, rating, price or urgency; original recomposition, not an exact copy.
Avoid: resort clichés, arches, turquoise sea, second lamp, arched floor lamp, fabric shade, dome head, thick stem, invented light, CGI.
```

### 06 — Art déco aux Ternes

[Recherche décor](./RECHERCHE-DECORS.md#5-art-déco-aux-ternes--loupe-de-noyer-travertin-et-vert-profond)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is the approved clean product lock. Images 2-4 are real supplier locks for the lamp's exact full silhouette and black finish. Image 5 is a real photographed Art Deco Paris apartment and is the material and lighting base.
Primary request: Recompose Image 5 into an original refined Art Deco salon and add exactly ONE locked black Colonne 183 floor lamp behind the left end of a mustard velvet sofa.
Scene/backdrop: stepped white ceiling cornices, one dark Macassar-ebony and Verde Alpi marble portal, matte burl-walnut built-in shelves, geometric travertine fireplace, pale oak parquet, mustard velvet sofa and one cognac wood-and-leather chair. Change composition and artwork; remove the original ceiling light and identifiable objects.
Product lock: exact 183 cm black torchiere from Images 1-4, thin flat circular base, straight stem, short gooseneck, thin flat oval adjustable head angled upward. Preserve real proportions and black finish.
Composition/framing: square 1:1, 1254 × 1254 intent; frontal three-quarter editorial photograph, complete lamp legible against the darker cabinetry, base behind the sofa and outside the circulation.
Lighting/mood: side daylight from a visible or clearly implied right window around 4300 K; lamp at 2700 K casts a controlled upward wash over the stepped cornice.
Constraints: exactly one lamp; no other floor lamp, remote, cable prominence, person, text, logo, watermark, review, rating, price or urgency; no copied artwork.
Avoid: casino gold, maximalist clutter, green lamp body, oversized head, bent main stem, dome shade, multiple lamps, CGI.
```

### 07 — Rive gauche minérale

[Recherche décor](./RECHERCHE-DECORS.md#6-rive-gauche-monacale--enduit-taloché-travertin-et-noyer-américain)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is the approved clean product lock. Images 2-4 are real supplier references that override all other images for exact lamp geometry and black finish. Image 5 is a real photographed Studio Razavi interior and must anchor volumes, materials and daylight.
Primary request: Recompose Image 5 into an original quiet Rive Gauche salon and install exactly ONE locked black Colonne 183 floor lamp behind the left sofa.
Scene/backdrop: continuous hand-troweled off-white plaster walls and ceiling with softly rounded transitions, travertine doorway surrounds, recessed American-walnut library, pale parquet, sculptural ivory boucle sofas and a low raw-wood coffee table. Simplify accessories, change crop and arrangement, and remove the original brass globe lamp and recognizable objects.
Product lock: exact 183 cm black floor lamp from Images 1-4: thin flat round base, straight stem, short curved gooseneck and thin flat oval upward-facing head. Maintain every product proportion.
Composition/framing: square 1:1, 1254 × 1254 intent; calm architectural eye-level view, full lamp visible in the left wall bay at truthful scale, base behind sofa, head safely below ceiling.
Lighting/mood: soft cross-daylight from the left window and open passages around 4800 K; lamp at low 4000 K produces a restrained upward wash whose source and shadow are physically clear.
Constraints: exactly one black lamp; no remote, visible cable, people, text, logo, watermark, review, rating, price or urgency; no duplicate light fixture.
Avoid: generic Japandi, repeated walnut-panel scene, arched lamp, globe shade, thick base, oversized head, invented halo, CGI.
```

### 08 — Provence mid-century

[Recherche décor](./RECHERCHE-DECORS.md#7-provence-mid-century--pierre-ocre-rainurée-et-frisette-sombre)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is the approved clean product lock. Images 2-4 are real supplier locks for exact geometry and black finish. Image 5 is the real photographed Villa Noel near Avignon and is the architectural and daylight base.
Primary request: Recompose Image 5 into an original editorial mid-century Provence salon and install exactly ONE locked black Colonne 183 floor lamp behind and to the right of a dusty-rose high-back chair.
Scene/backdrop: retain the broad horizontal dark timber soffit, grooved ochre-stone fireplace wall, warm-gray large floor tiles and floor-to-ceiling glazing on two sides. Use a dusty-rose high-back chair and one low glass-and-black-metal table; remove the existing sculptural black seating, red-and-white lamp, recognizable art and objects. Change camera crop and furniture arrangement.
Product lock: exact 183 cm black torchiere from Images 1-4: thin flat round base, straight vertical stem, short curved gooseneck and thin flat oval adjustable uplight head. Preserve proportions and finish.
Composition/framing: square 1:1, 1254 × 1254 intent; architectural three-quarter view; full lamp visible at truthful scale against an ochre-stone bay, base protected behind the chair.
Lighting/mood: clear daylight visibly enters through both glazed walls around 5200 K; lamp at subtle 4000 K throws an upward wash onto the timber soffit with coherent shadows.
Constraints: exactly one black lamp; no other floor lamp, person, hand, remote, text, logo, watermark, review, rating, price or urgency; original recomposition.
Avoid: copying source furniture, whimsical sculpture, thick column, bent stem, arched lamp, cone shade, dome head, second lamp, CGI.
```

### 09 — Art nouveau bleu nuit

[Recherche décor](./RECHERCHE-DECORS.md#8-art-nouveau-parisien--crème-velours-bleu-nuit-et-verre)

```text
Use case: compositing
Asset type: square Shopify lifestyle product-gallery image
Input images: Image 1 is the approved clean product lock. Images 2-4 are real supplier locks for exact product silhouette and black finish. Image 5 is a real photographed Paris Art Nouveau apartment and must anchor the room architecture, materials and light.
Primary request: Recompose Image 5 into an original patrimonial Paris salon and add exactly ONE locked black Colonne 183 floor lamp behind the right end of a midnight-blue velvet sofa.
Scene/backdrop: keep warm-cream walls with shallow moldings and cornice, restored parquet, two tall French windows with ecru linen curtains, curved midnight-blue velvet sofa, two walnut-and-cream boucle armchairs, a low smoked-glass table and a restrained antique blue rug. Remove the source floor lamp, wavy mirror, branches and recognizable artworks; change the crop and arrangement.
Product lock: exact 183 cm black torchiere from Images 1-4: thin flat circular base, straight vertical stem, short curved gooseneck and thin flat oval adjustable uplight head. Never redesign.
Composition/framing: square 1:1, 1254 × 1254 intent; balanced eye-level editorial view; complete lamp readable against the right curtain/wall, base behind sofa, head aimed at the cornice.
Lighting/mood: golden late-afternoon daylight visibly enters through the two French windows around 4000 K; lamp at 2700 K creates a soft upward wash on the molding, physically coherent.
Constraints: exactly one black lamp; no other lamp, remote, visible cable, person, text, logo, watermark, review, rating, price or urgency; not an exact copy of source.
Avoid: generic beige room, modern white box, arched lamp, fabric shade, round head, thick stem, multiple lamps, invented light source, CGI.
```

### 10 — Dimensions

```text
Use case: infographic-diagram
Asset type: square Shopify product dimensions slide
Input images: Image 1 is the approved clean full-product lock. Images 2-4 are real supplier locks and override everything for the exact black lamp geometry, head articulation, base and proportions. Ignore all German text, remote controls, people, rooms and supplier layout.
Primary request: Create a clean photorealistic studio dimensions packshot of exactly ONE complete black Colonne 183 floor lamp on a pure white background, using the same exact product geometry as the references.
Subject: thin flat round black base, straight vertical black stem, short curved gooseneck, thin flat oval adjustable head angled slightly upward. No remote control and no power cord visible.
Composition/framing: square 1:1, final intent 1254 × 1254 px; centered complete front three-quarter silhouette with generous white margins. Add only three thin dark-gray dimension lines with arrowheads: one vertical overall-height line beside the full lamp; one horizontal line across the widest outside edges of the round base; one short vertical line indicating the base thickness.
Text (verbatim): "183 cm" beside the full-height line; "25 cm" below the base-width line; "3,5 cm" beside the base-thickness line.
Typography: clean dark-gray sans-serif, large and perfectly legible, each label rendered exactly once.
Lighting/mood: neutral studio light, pure white background, minimal soft contact shadow.
Constraints: the only text or numbers anywhere are exactly "183 cm", "25 cm", and "3,5 cm"; never use the diameter symbol; no title, units in inches, weight, wattage, temperatures, rotations, percentages, German words, icons, remote, people, logo, watermark, badge, price, discount or urgency.
Avoid: diameter symbol, extra measurement, duplicate label, comma changed to period, gray background, room decor, cropped product, redesigned head, thick stem, arched main body, CGI.
```

## Mode de génération

Génération image-to-image avec l’outil `imagegen` intégré. Chaque lifestyle a reçu cinq références : la cover propre, trois photos fournisseur et une photo d’intérieur réelle. La slide 10 a reçu la cover et les trois photos fournisseur. Tous les fichiers finaux sont les sorties natives carrées de 1254 × 1254 px.
