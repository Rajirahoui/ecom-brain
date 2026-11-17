# Écrit les prompts du carrousel v2 du tabouret coque tissu beige réglable (Temu 601099671624751), décor D14.
# Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py : seuls le bloc produit (PRODUIT, DOS, FINI),
# la matière de l'image 4, le décor et les références changent. Les mots propres au gris dans les cadrages
# (« six squares », « linen-look weave ») sont remplacés par leur équivalent pour cette coque coquillage à nervures verticales.
# D14 a un îlot : images 1 et 12 devant l'îlot en noyer, comme le vert (D3) ; image 1 nommée 01-ilot-deux-tabourets.
# Ligne PROPORTIONS ajoutée après les 4 premières images : la base des cotes (1er essai) avait une coque trop grosse pour sa colonne
# (assise à 54 % de la hauteur au lieu d'environ 70 % chez le fournisseur).
# Prise décrite plus précisément (broche de terre, pas de clips) après le 1er fond de l'image 12, qui montrait une prise Schuko.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference (ignore the rooms and objects around the stools). Photo 1 = exact shape "
        "of the bar stool from the supplier: two stools in beige, one seen from the front, one in three-quarter view. Photo 2 = real "
        "customer photo of the same stool in beige seen from the side: it shows the shape of the shell and the black metal parts from "
        "the side. Photo 3 = real customer photo, close-up: the TRUE color and the vertical stitched channels of the backrest and of the seat.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (" Photo 4 = real customer photo of the SAME model seen from behind, in BLACK: "
       "use it for the shape of the back only, our stool stays beige.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- bar stool upholstered in a soft MATTE suede-like fabric with a very short brushed nap (velvet touch), in a light warm BEIGE: a soft sand / oatmeal beige, like photos 1 and 3. Not white, not yellow, not grey, not caramel, not leather, not shiny;
- ONE continuous padded SHELL in one piece, shaped like a scallop shell: a tall rounded backrest, widest near its softly rounded top, narrowing at the waist just above the seat, then flaring out into a wide rounded seat with curved wings on both sides; the backrest leans back slightly and curves gently around the back;
- vertical CHANNEL QUILTING: about seven parallel vertical stitched channels on the front of the backrest, fanning very slightly toward the top, continuing down across the seat to its rounded front edge, with soft puffiness between the stitched lines;
- seen from the side, the shell is a thin padded curve: the seat dips slightly and its front edge rolls down;
- PROPORTIONS exactly like photo 1: the black base is tall and slim; from the floor to the top of the seat is about 70% of the total height, and the backrest rises only about 28 cm above the seat. The shell must NOT look oversized compared to the base;
- MATTE BLACK metal underneath: a short black height lever sticking out under the seat on one side, one slim matte black gas-lift column, a round black tubular footrest ring at about mid-height of the column, fixed to the column at its back and reaching forward under the front of the seat, a wide, flat, round matte black disc base with a small flared collar where the column enters it.
No armrests, no buttons, no piping in another color, no chrome, no gold, no label, no tag, no logo, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4 shows the shape, in black; ours is beige): the outer back of the shell is one smooth, plain, rounded "
       "surface of beige fabric with NO channels; a single thin vertical zip seam in the same beige runs down it, slightly right of the "
       "center, discreet; the back narrows toward the waist and the curved wings of the seat stick out on both sides below it; under the "
       "seat, the black column, the lever, the footrest ring and the disc base.")
FINI = ("Real photograph look: soft matte suede-like fabric with a fine brushed nap and soft puffiness between the channels, crisp "
        "stitched lines, matte black powder-coated metal with soft highlights. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the base.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE KITCHEN (decor D14, "Noir mat et noyer")
Kitchen with matte black handle-less cabinets, a walnut-veneer island with a slim black worktop, a warm strip light under the wall cabinets, mid-oak floor, evening light. The island front is smooth walnut veneer with a warm straight grain; its black worktop is thin, about 2 cm. Behind it, a run of matte black handle-less tall and wall cabinets, the warm LED strip glowing under the wall cabinets onto a plain dark backsplash. On the island worktop, only two objects: a tall sand-colored stoneware vase with a few dried branches and a small matte black ceramic carafe of water. Mid-oak floorboards with a plain black skirting board, one white French wall socket (round, with two round holes, European style) on the side of the island: French type, with a small round metal earth pin sticking out just above the two holes, NO metal side clips (not a German Schuko socket). No food anywhere.
Warm evening light: the glow of the under-cabinet strip and a soft warm light from an off-frame lamp on the left, soft shadows of the stools on the floor."""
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
- Both stools fully visible from the top of the backrest down to the round base, nothing cropped. Together they fill about 60% of the image width and about 70% of its height, centered.
- Camera at seat height, facing the island front, 40 mm lens, f/5.6. The top edge of the worktop sits about one quarter down from the top of the image. The floor fills the lower quarter.
- The seats are about 25 cm below the worktop, like a real 90 cm kitchen island.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the curve of the shell, the lever, the footrest ring and the base.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole front of the backrest with its vertical channels is visible.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under each base.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the backrest and of the seat reads clearly.
- SMALL in the frame: about 45% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the backrest at about 15% from the top; bottom of the base at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-tissu'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the stool in beige. Look at its fabric: a soft, matte, suede-like fabric with a very short brushed nap (velvet touch), light warm sand beige, quilted with parallel vertical stitched channels. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this fabric alone.

COMPOSITION
- The fabric fills the whole frame, edge to edge. No stool, no metal, no background, no object.
- Upper part: one padded channel of fabric, slightly out of focus. One deep stitched seam between two padded channels crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; the padding swells softly on each side of it, the hollow of the seam falls into soft shadow, the neat row of stitches is visible inside it.
- Macro lens, shallow depth of field: the seam and the stitching are sharp, the top melts into blur. Soft directional light from the upper left.

THE MATERIAL
- Soft matte suede-like upholstery fabric with a very short brushed nap, NOT shiny velvet, NOT leather, NOT linen, NOT bouclé. Exact color of the customer photos: light warm sand beige. Not white, not yellow, not grey, not caramel.
- Dense fine microfiber surface visible up close, the short nap catching the light softly, a few faint brush marks.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: we do NOT see the front of the backrest, so the channels are barely visible. In this side view: the shell seen edge-on as a thin padded curve, the backrest rising on the left and leaning back slightly, the seat dipping slightly with its front edge rolling down on the right; under it, the black lever, the black column, the footrest ring seen edge-on as a thin bar reaching forward, the disc base seen from the side as a flat cone.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the backrest and the seat with their vertical channels.

COMPOSITION
- Seamless pure white background. Close crop: only the backrest and the seat, plus the very top of the black column at the bottom edge.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the vertical stitched channels, the soft puffiness between them and the brushed suede-like nap.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical, the whole front of the backrest with its vertical channels facing the camera.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the plain smooth outer back of the shell.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view: the plain smooth outer back of the shell and its rounded top edge, with part of the seat visible beyond.
- The stool is BIG and cut by the frame: the left part of the backrest goes out of frame on the LEFT edge; the bottom of the image cuts just under the seat, showing only the top of the column. The right end of the backrest is fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp fabric texture and seams.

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
- The CENTER of the image, about 40% of the width, shows only the walnut island front, the edge of the black worktop, the black cabinets behind and the floor: no stool, no object there.
- Camera at seat height, facing the island, 35 mm lens, f/5.6. Top edge of the worktop about one third from the top. Floor in the lower quarter.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
