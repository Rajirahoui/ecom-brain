# Épingle 55 — ampoules G9 incluses v1

> Image générée le 2026-09-16 avec l'outil `imagegen` intégré, puis corrigée par éditions ciblées. Sortie finale : `ampoules-g9-incluses.png`.

## Références produit

- `Niches/luminaires/refs/ae-1005007029906536/variantes/01.jpg` — géométrie, proportions et orientation fournisseur ; ignorer les cotes et le texte.
- `Niches/luminaires/assets/carrousels/epingle-55-v1/01-cover-fond-blanc.png` — finition dorée, platine ronde, tubes dépolis et niveau de rendu studio.

Les références servent uniquement de verrous produit. La série `epingle-55-v1` n'a pas été modifiée.

## Prompt de génération

```text
Use case: product-mockup
Asset type: square French ecommerce product-carousel slide
Input images: Image 1 is the authoritative geometry reference for the wall sconce orientation and proportions (ignore all measurement lines and text); Image 2 is the reference for the matte plated-gold finish, clean studio rendering, round backplate, and frosted glass tubes.
Primary request: Create a premium studio product image showing exactly one Épingle 55 wall sconce on the left and exactly two tiny G9 capsule bulbs on the right, with the exact French label below the bulbs.
Scene/backdrop: pure white seamless background (#FFFFFF), neutral studio light, no room, no furniture, no exterior, no horizon.
Subject — sconce: one complete wall sconce in a subtle three-quarter view, approximately 55 cm tall and 10 cm wide in real proportions. Round matte plated-gold wall plate at the bottom. One single thin gold rod bends into one continuous hairpin/U shape in front of the plate and makes two parallel vertical branches rising upward at different heights. The shorter frosted glass tube is on the left and the taller frosted glass tube is on the right; both point upward and each gold socket sits directly under its glass tube. Each frosted glass tube is approximately 7 cm tall and 3 cm wide. Preserve the distinctive minimal silhouette. Do not duplicate or deform the sconce.
Subject — bulbs: on the right, exactly two separate small unlit G9 capsule bulbs standing upright side by side, each approximately 4.5 cm tall and 1.5 cm wide. Each bulb is a narrow clear-glass capsule with exactly two parallel metal pins emerging from the bottom, visibly separated by 9 mm. No screw base, no bayonet base, no large pear bulb, no opaque globe. Their small scale must be credible relative to the 55 cm sconce, and a wide clean area of negative space must clearly separate bulbs from sconce.
Composition/framing: square 1:1. Entire sconce visible on the left with generous margins. Two small bulbs grouped on the right around mid-height, clearly isolated. Label centered under the two bulbs, one line only, with letter height about 8% of canvas height.
Lighting/mood: neutral high-end catalog studio light, clean soft contact shadows only, bulbs switched off, frosted tubes not glowing.
Color palette: pure white, matte warm gold, frosted white glass, clear bulb glass, dark ink-brown text.
Text (verbatim): “Ampoules G9 incluses”
Typography: exact text once only, crisp French serif with strong serifs, regular weight, dark ink-brown, no frame, no banner, no shadow.
Constraints: no people, no hands, no faces, no logo, no brand, no price, no dimensions, no arrows, no other words or numbers, no watermark. The G9 bases must unmistakably show only two pins each. Render the label exactly with all letters.
```

## Tentative rejetée — orientation opposée

```text
Change only the orientation of the frosted glass tube on the shorter upper branch of the gold sconce. Keep its gold socket below the frosted glass so this tube points upward. Keep the frosted tube on the longer lower branch pointing downward. Preserve the single complete sconce, round matte-gold plate, one continuous hairpin rod, pure white background, exactly two unlit G9 capsules with two visible pins each, their scale and spacing, and the label. Do not add or remove any object.
```

Cette tentative a été rejetée : forcer un tube vers le haut et l'autre vers le bas a déformé la liaison tige–douille et ne correspond pas à la variante dorée vendue.

## Correction produit finale — remplacement 1:1

```text
Use case: compositing
Asset type: square French ecommerce product-carousel slide
Input images: Image 1 is the base composition to edit; Image 2 is the authoritative exact product reference.
Primary request: Replace ONLY the deformed gold wall sconce on the left side of Image 1 with the exact complete Épingle 55 sconce from Image 2. Preserve the product geometry from Image 2 exactly: round gold wall plate at the BOTTOM; one continuous slim gold rod forming a clean U/hairpin curve in front of the plate; two straight parallel branches rising upward; shorter frosted cylinder on the left and taller frosted cylinder on the right; both frosted tubes point UP and each has its gold socket/collar directly underneath; no impossible connection, no detached collar, no bent or extra rod. Keep the exact gold finish, proportions, silhouette, and part count from Image 2. Scale the complete product proportionally and place it on the left with generous margins, without cropping.
Critical invariants from Image 1: keep the pure white background; keep exactly two small unlit G9 capsule bulbs on the right, each with exactly two visible pins; keep their scale, positions, spacing, and clean separation from the sconce; keep the exact one-line label under them unchanged.
Text (verbatim, preserve exactly once): “Ampoules G9 incluses”
Constraints: no other change. Exactly one sconce, two tubes, one plate, one hairpin rod, and two G9 bulbs. No people, hands, faces, room, furniture, exterior, logo, brand, price, measurements, arrows, extra text, numbers, or watermark.
```

## Correction finale — libellé sans compte

```text
Replace only the existing label “Deux ampoules G9 incluses” with the exact shorter label “Ampoules G9 incluses”. Remove the word “Deux” completely. Keep the new label on one line, centered beneath the two bulbs, in the same crisp strong-serif regular typeface and dark ink-brown color.

Preserve the entire image unchanged: exactly one complete gold Épingle 55 sconce on the left; upper frosted tube pointing up with its gold socket below the glass; lower frosted tube pointing down with its gold socket above the glass; round matte-gold plate and single hairpin rod; exactly two small unlit G9 capsule bulbs on the right, each with exactly two visible pins; pure white background and neutral studio lighting.

Text (verbatim): “Ampoules G9 incluses”
No word “Deux”. No other text, number, person, hand, face, decor, room, exterior, logo, brand, price, measurement, arrow or watermark.
```

## Mode de génération

Un appel `imagegen` en génération avec les deux références locales, suivi d'éditions image-to-image. La tentative d'orientation opposée a été rejetée après QC parce qu'elle déformait le produit. La passe finale remplace l'applique par la géométrie 1:1 de la cover validée, tout en conservant les deux G9 et le libellé révisé. Le fichier final est la dernière version contrôlée visuellement et conservée nativement en PNG `1254 × 1254 px`.
