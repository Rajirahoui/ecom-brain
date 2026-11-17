# Écrit les prompts du carrousel v2 du tabouret velours noir à accoudoirs, assise fixe à 60 cm (Temu 605630802820401), décor D13.
# Même gabarit que ../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py : seuls le bloc produit (PRODUIT, DOS, FINI),
# la matière de l'image 4, le décor et les références changent. D13 a un îlot : images 1 et 12 reprennent la composition « îlot ».
# Les mots propres au gris dans les cadrages (six carrés, bord roulé, colonne, levier, anneau et socle chromés) sont remplacés
# par ceux de ce modèle : coque fauteuil matelassée en losanges, accoudoirs, quatre pieds noirs, cadre repose-pieds carré.
# Prise : 1er essai des images 1 et 12 = prise ronde à deux trous mais à clips de terre haut et bas (allemande) : consigne précisée.
# Vue de dos réelle : celle du fournisseur (galerie/11.jpg, coloris gris), recadrée sur le tabouret de gauche.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference. Photo 1 = exact shape and color of the bar stool from the supplier, "
        "two identical stools on white: on the left in three-quarter view, on the right seen from the front. Photo 2 = real customer "
        "photo of the SAME black model at a kitchen island, seen from the side: it shows the shape of the shell, of the armrests and of "
        "the four legs with the footrest frame from the side (its warm indoor light makes the black look slightly brown: the true color "
        "is the deep black of photo 1). Photo 3 = real customer photo, close front view: the TRUE black color, the diamond quilting of "
        "the backrest and armrests, and the plain smooth seat cushion.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (
        " Photo 4 = supplier photo of the SAME model seen from behind, in its GREY version: use it ONLY for the shape of the back, "
        "the seams and the legs; the color stays deep black.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- a bar stool shaped like a small TUB ARMCHAIR, upholstered in deep BLACK VELVET: a true black with a short dense pile and a soft sheen that turns dark grey where the light grazes it, like photos 1 and 3. Not grey, not navy, not brown, not leather;
- ONE upholstered shell in one piece: the backrest has a nearly straight top edge with softly rounded corners and leans back slightly; on each side the shell sweeps down and forward into a short, low, rounded ARMREST (about 12 cm above the seat) that ends at the front corner of the seat. The armrests are part of the padded shell: no tubes, no wooden or metal arms;
- the INSIDE of the backrest and the inside and top of both armrests are quilted in a small DIAMOND pattern: fine stitched lines crossing diagonally, small diamonds about 5 cm wide;
- the seat is a thick cushion (about 6 cm) with a PLAIN SMOOTH velvet top, NO quilting on the seat; the front of the shell under the seat is plain smooth velvet;
- the OUTSIDE of the backrest and of the armrests is plain smooth velvet, with no quilting;
- FOUR slim straight round matte BLACK metal legs, tapering toward the floor, slightly splayed, fixed under the seat; a SQUARE footrest frame of slim black round tube joins the four legs about one third of the way up; small black foot glides.
No swivel, no gas-lift column, no lever, no round base, no wood, no chrome, no gold, no label, no tag, no logo, no buttons, no piping in another color, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4, shape only, the color stays black): the outer back of the shell is one plain smooth black velvet "
       "panel, with NO diamond quilting on the outside, a fine stitched seam along its top edge and one vertical seam on each side "
       "where it meets the plain outer side of the armrest; the armrests curve forward on each side; under the shell, the four slim "
       "black legs with two small black bolt heads near the top of each leg, the square footrest frame and the black foot glides.")
FINI = ("Real photograph look: true black velvet with a short dense pile, a soft sheen and subtle dark-grey highlights where the pile "
        "catches the light, so the diamond quilting reads clearly (never a flat black silhouette), crisp stitch lines, matte black "
        "metal with soft highlights. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE KITCHEN (decor D13, "Chêne clair et chevrons")
A bright kitchen: a light oak kitchen island, about 90 cm high, with a thick white worktop (a solid white slab about 6 cm thick with square edges); the island front is clad in light oak panels with a fine vertical grain. Behind it, tall handle-less cabinets in the same light oak and a warm white wall with one light oak open shelf holding a few cream ceramics. Light oak HERRINGBONE parquet floor, a plain white skirting board along the back wall, one white French wall socket (round, with two round holes, European style) on the side of the island: a French type E socket, a round recessed face with exactly TWO round holes side by side and ONE small round metal earth pin sticking out of the TOP of the recess, above the holes; NO metal earth clips on the top and bottom edges of the recess (not a German Schuko socket), no slot, no rectangular pins, not a British or American socket. On the white worktop, only two objects: one empty turned wooden bowl and a small olive tree in a cream ceramic pot. No food anywhere.
Soft diffused daylight from an off-frame source on the left, soft shadows of the stools on the parquet. The black velvet of the stools stands out clearly against the light oak and the white."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools standing side by side in front of the kitchen island, about one stool-width apart, both in a slight three-quarter front view, turned a little to the left.
- Both stools fully visible from the top of the backrest down to the feet, nothing cropped. Together they fill about 60% of the image width and about 70% of its height, centered.
- Camera at seat height, facing the island front, 40 mm lens, f/5.6. The top edge of the worktop sits about one quarter down from the top of the image. The floor fills the lower quarter.
- The seats are about 30 cm below the worktop, like a real 90 cm kitchen island; the top of each backrest reaches about the height of the worktop.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the plain outer side of the shell and of the armrest, the four legs and the square footrest frame.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole quilted inside of the backrest, both armrests and the plain seat cushion are visible.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the backrest, of the armrests and of the seat reads clearly.
- SMALL in the frame: about 45% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the backrest at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-velours'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the black velvet stool. Look at its velvet: a deep black with a short dense pile, a soft sheen that turns dark grey where the light grazes it, and a small diamond quilting stitched into the backrest. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this velvet alone.

COMPOSITION
- The velvet fills the whole frame, edge to edge. No stool, no metal, no background, no object.
- Upper part: padded velvet of the quilted backrest, slightly out of focus. One stitched line of the diamond quilting crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom, and a second stitched line crosses it at an angle, forming the point of a diamond; the padding swells softly on each side of the lines, the hollow of each line falls into soft shadow, the neat row of stitches is visible inside it.
- Macro lens, shallow depth of field: the stitched lines are sharp, the top melts into blur. Soft directional light from the upper left, grazing the pile so its sheen shows.

THE MATERIAL
- Soft upholstery velvet with a short dense pile, NOT linen, NOT leather, NOT bouclé, NOT corduroy. Exact color: deep black, with dark-grey sheen on the swells. Not grey, not navy, not brown.
- Up close: the fine pile, a soft satin sheen on the swells, lighter where the pile catches the light, darkest in the hollow of the stitched lines.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: we see the plain smooth outer side of the shell and of the armrest; its outline rises from the rounded front of the seat on the right, along the low armrest, up to the rounded top of the backrest on the left, which leans back slightly. Below: the thick seat seen edge-on, two slim black legs seen from the side (front and back, slightly splayed; the far legs hidden behind them), the footrest frame seen edge-on as a thin horizontal bar between them, the black foot glides.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the quilted backrest, the armrests and the seat.

COMPOSITION
- Seamless pure white background. Close crop: only the shell (backrest, armrests) and the seat cushion, plus the very top of the black legs at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right armrest and the right end of the backrest and of the seat go OUT of frame on the right (about one fifth of the stool's width is cut off); its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the diamond stitch lines, the soft puffiness of each diamond, the velvet pile and the plain smooth seat cushion.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical: the whole quilted inside of the backrest, both armrests and the plain seat cushion facing the camera, the two front legs and the front bar of the footrest frame below.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the plain outer back of the shell.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view: the plain outer back of the shell with its top seam and its side seam, the plain outer side of one armrest, with part of the seat visible beyond.
- The stool is BIG and cut by the frame: the left part of the backrest goes out of frame on the LEFT edge; the bottom of the image cuts just under the seat, showing only the top of the legs. The right end of the backrest and the right armrest are fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp velvet pile and seams.

{PRODUIT}

{DOS}

{REGLES}"""
T['11-trois-quarts-avant'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in THREE-QUARTER FRONT view: turned about 35 degrees to the LEFT, so we see its front and its RIGHT side.
- Slightly right of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['12-fond-avis'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1. It will be the background of a customer review card placed in the CENTER afterwards, so the center must stay calm and empty.

COMPOSITION
- Exactly TWO identical bar stools in front of the kitchen island, FAR APART: one near the LEFT edge, one near the RIGHT edge, both fully visible, nothing cropped.
- Each stool turned about 30 degrees toward the center.
- The CENTER of the image, about 40% of the width, shows only the light oak island front, the edge of the white worktop and the parquet: no stool, no object there.
- Camera at seat height, facing the island, 35 mm lens, f/5.6. Top edge of the worktop about one third from the top. Floor in the lower quarter.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
