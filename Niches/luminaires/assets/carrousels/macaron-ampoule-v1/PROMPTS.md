# Prompts reproductibles — Macaron, ampoule E27 incluse

## Génération retenue

- date : 2026-09-16 ;
- moteur : skill `imagegen`, outil intégré ;
- mode : génération avec deux références produit locales ;
- rendu retenu : `ampoule-e27-incluse.png` ;
- dimensions natives : 1254 × 1254 px ;
- deux retouches ciblées ont été faites avec le même outil : uniformisation du fond blanc, puis agrandissement du libellé ;
- aucune retouche bitmap, surcouche typographique ni recadrage après génération.

## Références jointes

1. `Niches/luminaires/assets/carrousels/macaron-v1/packshot-moutarde-et-rose.png` — verrou principal de silhouette, couleurs, matière et câble ;
2. `Niches/luminaires/refs/ae-1005005422092584/variantes/04.jpg` — verrou fournisseur des proportions 18 × 24 cm.

Référence vérifiée avant génération mais non jointe : `Niches/luminaires/refs/ae-1005005422092584/description/05.jpg`, qui montre la douille sans ampoule.

## Prompt final

```text
Use case: product-mockup
Asset type: additional square product-carousel image for Estrora, French market.
Primary request: Create one polished square studio product image showing the exact Macaron pendant from the references on the left and one separate E27 bulb on the right.

Input images:
- Image 1 is the approved product lock. Preserve the Macaron pendant exactly: one complete front-facing pendant, thin straight black textile cable reaching the top edge; matte mustard-yellow upper shell shaped as a cylinder with a softly rounded bottom; one thin light-colored intermediate disc slightly wider than the upper shell; matte powder-pink lower shell shaped as a flared bowl, open downward, with a pale interior. Do not redesign or simplify it.
- Image 2 is the supplier scale lock: this exact mustard-and-pink model is 18 cm wide and 24 cm high.

Scene/backdrop: pure white (#FFFFFF) seamless studio background, neutral studio light, no floor line, no room, no furniture, no exterior, no décor.
Composition/framing:
- Square 1:1.
- Left: exactly one full Macaron pendant, front-facing, with cable continuing to the top frame edge.
- Right: exactly one unlit clear-glass E27 filament bulb standing alone, clearly separated from the pendant by generous white negative space.
- The bulb must be approximately half the visible height of the 24 cm pendant body, matching an approximately 11 cm E27 bulb.
- The E27 screw base must face downward and be unmistakable: clearly visible continuous helical metal screw threads. Never two pins, never bayonet lugs.
- Below the bulb only, place exactly one text line at roughly 8% of the total image height.

Style/medium: premium photorealistic catalog product photography, restrained and honest, crisp edges, realistic matte finishes.
Lighting/mood: neutral soft studio lighting; bulb switched off; no glow.
Color palette: mustard yellow, powder pink, pale off-white disc, black cable, clear glass, silver metal screw base, dark ink-brown text.
Materials/textures: upper and lower shells matte, never glossy; clear bulb glass with visible filament; metal threaded E27 screw base sharply legible.
Text (verbatim): "Ampoule E27 incluse"
Typography: French accents exactly as written; regular serif with distinct bracketed serifs, ink brown; one line only; centered beneath the bulb; no numeral anywhere.
Constraints: exactly one pendant and exactly one bulb; all of both objects visible; bulb separated from pendant; no overlap; no dimensions; no arrows; no logos; no brand names; no price; no count; no other text; no watermark; no person, hand, face, man or woman.
Avoid: duplicate pendant, duplicate bulb, lit bulb, opaque bulb, pin base, bayonet base, hidden or smooth lamp base, shiny lamp shells, décor, room, furniture, outdoor scene, shadows heavier than subtle studio grounding.
```

## Retouche 1 — fond blanc uniforme

```text
Use case: precise-object-edit
Primary request: Change ONLY the background to a completely flat, uniform, featureless pure white RGB #FFFFFF background, edge to edge.
Preserve exactly the composition, scale, position, spacing, Macaron pendant, unlit clear filament E27 bulb and the text "Ampoule E27 incluse".
Remove the faint warm/gray studio tint and any background gradient. Keep no décor, floor line, logo, watermark, person or additional text.
```

## Retouche 2 — libellé lisible en vignette

```text
Use case: precise-object-edit
Primary request: Change ONLY the size of the existing text label.
Keep the exact text, letter for letter: "Ampoule E27 incluse".
Keep it on one line, centered beneath the bulb, in the same dark ink-brown serif with strong bracketed serifs.
Enlarge the label substantially toward the requested 8% line height while retaining safe margins.
Preserve the exact white background, composition, product positions, scale, colors, lighting and spacing. Do not alter the Macaron pendant or the unlit clear filament E27 screw bulb. Add nothing else.
```

## Résultat et QC

La troisième passe a été retenue. Le pas de vis E27 est lisible, le filament est apparent, l’ampoule est éteinte et séparée du luminaire. Le libellé est plus lisible en vignette. Le texte final a été vérifié visuellement puis par OCR.
