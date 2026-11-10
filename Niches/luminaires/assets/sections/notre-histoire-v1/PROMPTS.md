# Prompt reproductible — Notre histoire, Silex 30

## Génération retenue

- date : 2026-09-16 ;
- moteur : skill `imagegen`, outil intégré ;
- mode : génération avec une référence produit locale ;
- rendu retenu : `histoire-silex-30-lumiere-rasante.png` ;
- dimensions natives : 1619 × 971 px ;
- livraison : recadrage horizontal imperceptible de 1 px, puis redimensionnement Lanczos à 2000 × 1200 px ;
- aucune retouche de contenu, aucun compositing bitmap et aucune surcouche typographique après génération.

## Référence jointe

1. `Niches/luminaires/assets/carrousels/silex-30-v1/01-cover-fond-blanc.png` — verrou principal de la géométrie, des proportions, du travertin, du noyer et de la sphère opale.

Les séries `Niches/luminaires/assets/carrousels/silex-30-v1/` et `Niches/luminaires/assets/sections/silex-30-rendu-et-installation-v1/` ont été vérifiées avant génération. La scène retenue évite leurs escaliers, couloirs, chambres, salon haussmannien, entrées voûtée et bleu-noir, ainsi que les décors de projection déjà utilisés.

## Prompt final

```text
Use case: compositing
Asset type: landscape editorial image for the Estrora “Notre histoire” Shopify page, final intent 2000 × 1200 px (5:3 landscape).
Input images: Image 1 is the approved product lock for the real Silex 30 wall sconce. Preserve its identity exactly: one larger beige porous travertine disk behind, one smaller dark-walnut disk overlapping on the left/front, and one opal luminous sphere at their junction. Preserve the exact proportions, overlap, material colors, grain, visible travertine cavities and finish. Do not redesign it.

Primary request: Create a photorealistic, quietly inhabited French residential interior that visually proves this idea: the room comes alive through the light that grazes its materials. Install EXACTLY ONE Silex 30 wall sconce at eye level, switched on. Its warm grazing light must skim across the mineral wall so the plaster grain is highly legible, the travertine cavities cast their own tiny directional micro-shadows, and the dark walnut catches a warm natural reflection.

Scene/backdrop: one broad interior wall finished in pale warm mineral plaster with authentic hand-applied texture. Beneath and slightly away from the sconce, a low restrained walnut console or bench, one small matte ceramic object, and one modest leafy plant in a plain pot. The room feels calm, dressed and lived in, but sparse enough that the light and materials remain the subject. Interior only.

Composition/framing: true 5:3 landscape composition. Eye-level editorial interior photograph. Place the complete sconce on the right third, at realistic 30 cm scale, with a generous uninterrupted calm expanse of textured wall across the left half for future page copy. The sconce is fully visible, not cropped. Furniture stays low and subordinate. Avoid symmetry and avoid centering the product.

Lighting/mood: end of day indoors, no daylight opening visible. The opal sphere emits restrained warm artificial light around 2700 K; soft low-contrast shadows and gentle falloff. The light travels laterally across the wall, visibly grazing the plaster and revealing the travertine pores rather than creating a flat circular glow. Warm, intimate, credible exposure; no blown highlights.

Style/medium: premium photorealistic editorial interior photography, real camera perspective, natural material imperfections, subtle photographic grain, believable shadows and depth; never an illustration or visibly CGI render.
Color palette: pale mineral ivory, beige travertine, dark natural walnut, warm amber light, muted green plant.
Materials/textures: porous beige travertine with irregular cavities, dark walnut with fine horizontal grain, hand-troweled mineral plaster, matte ceramic, natural wood.

Constraints: EXACTLY ONE wall sconce; no second fixture of any kind; no ceiling light, table lamp, floor lamp, candles or visible bulbs elsewhere. No window, exterior view, balcony, sky, doorway to outside or reflected exterior. No person, hand, woman, man, face or silhouette. No text, letters, numbers, logo, brand, watermark, review, rating, price, discount or urgency. No chrome, brass, gold metal, pale oak, marble disk or altered product geometry. The room must be dressed, never empty.
Avoid: staircase, corridor, bedroom, bed, fireplace, Haussmannian mouldings, vaulted entrance, blue-black theatrical entrance, fluted wall, travertine staircase, multiple sconces, luxury showroom, hotel lobby, copied existing carousel décor, flat frontal lighting, oversized product, warped circles, synthetic CGI smoothness.
```

## Mise au format final

La génération native était déjà au ratio 5:3 à moins de 0,1 %. Un pixel a été retiré sur le bord droit avant agrandissement, afin de conserver le ratio exact sans déformer les disques du produit.

```bash
ffmpeg -i SOURCE.png \
  -vf 'crop=1618:971:0:0,scale=2000:1200:flags=lanczos' \
  -frames:v 1 histoire-silex-30-lumiere-rasante.png
```

## Résultat et QC

La première génération a été retenue. Le produit reste conforme au packshot, la matière est révélée par une lumière rasante chaude et la moitié gauche forme une zone calme utilisable pour la copy de la page.

SHA-256 final : `9f2b5e2ac8796efd5a25c4cfbc8e2d7cce8e7523816c01471daeb24266c70ff6`.
