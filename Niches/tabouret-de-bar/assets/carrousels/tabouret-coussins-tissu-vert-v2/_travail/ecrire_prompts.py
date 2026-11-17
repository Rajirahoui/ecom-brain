# Écrit les prompts du carrousel v2 du tabouret tissu vert à coussins (Temu 601101558970824), décor D3.
# Même gabarit que ../tabouret-velours-pivotant-noir-v2/prompts/ : seul le bloc produit, la matière et le décor changent.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference. Photo 1 = exact shape of the bar stool from the supplier, shown from the "
        "front, the side, the rear side and the back (ignore the small labels in it). Photo 2 = real customer photo of the same stool: it "
        "shows the TRUE color. Photo 3 = real customer photo: the stitching of the backrest and of the seat.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (" Photo 4 = real customer photo of the SAME model seen from behind: use it for the back.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- bar stool upholstered in a MATTE deep green fabric: dark forest green with a slight teal tone, exactly like photo 2. Matte woven fabric with a fine soft texture. Not velvet, not leather, not shiny;
- a wide, rounded, bean-shaped padded backrest, slightly curved around the back, made of two stacked padded layers joined by a piped edge; on its front, a raised horizontal lumbar cushion in the center, with stitched channels, exactly as in photos 1 and 3;
- the backrest is held by ONE slim matte black tubular metal frame: seen from the side, a single black bar curving up from under the rear of the seat to the middle of the backrest; seen from behind, an upside-down U loop;
- a thick seat made of TWO stacked padded cushions with rounded corners and piping around each layer; the top cushion has a topstitched inner square panel;
- matte black metal underneath: one gas-lift column, a black height lever under the seat on the right, a round black footrest ring around the column, a round flat black disc base.
No armrests, no label, no tag, no logo, no buttons, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4): the outer back of the backrest is smooth green fabric with the piped edge of the two layers; the black "
       "tubular frame forms an upside-down U loop rising from under the seat to the middle of the backrest; the two stacked seat cushions "
       "stick out on both sides; under the seat, the black column, the lever, the footrest ring and the disc base.")
FINI = ("Real photograph look: true matte woven fabric with fine texture and soft folds at the seams, crisp piping and stitching, matte "
        "black metal with soft highlights. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the base.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE KITCHEN (decor D3, "Bois cannelé miel")
Kitchen island with a fluted honey-oak front and a thick white quartz worktop, a warm beige plastered wall behind with a low oak shelf, two wooden cutting boards leaning against the wall, wide oak floorboards with a plain skirting board, one white French wall socket (round, with two round holes, European style) on the side of the island. On the island worktop, only two objects: a sand-colored stoneware vase with a few dried olive branches and a small glass carafe of water. No food anywhere.
Warm afternoon light from an off-frame source on the left, soft long shadows of the stools on the floor."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools standing side by side in front of a kitchen island, about one stool-width apart, both in a slight three-quarter front view, turned a little to the left.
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
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the black bar of the frame from the side, the two stacked seat cushions, the lever, the footrest ring and the base.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole front of the backrest with its lumbar cushion is visible.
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
T['04-macro-tissu'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the stool. Look at its fabric: matte deep green with a slight teal tone, a fine woven texture with a soft, slightly brushed feel. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this fabric alone.

COMPOSITION
- The fabric fills the whole frame, edge to edge. No stool, no metal, no background, no object.
- Upper part: flat padded fabric, slightly out of focus. One soft rounded fold crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; its ridge catches the light, the hollow under it falls into soft shadow. Along the ridge, a neat line of stitching runs next to a piped seam.
- Macro lens, shallow depth of field: the ridge and the stitching are sharp, the top melts into blur. Soft directional light from the upper left.

THE MATERIAL
- Matte woven upholstery fabric, NOT velvet, NOT leather, NOT bouclé, NO sheen. Exact color of the customer photos: deep green with a slight teal tone. Not blue, not grey, not olive.
- Fine regular weave visible up close, a few tiny fibers catching the light.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- In this side view: the curved backrest seen edge-on with its two padded layers, the single black bar of the frame curving from under the seat up to the backrest, the two stacked seat cushions seen from the side, the black lever under the seat, the black column, the footrest ring seen edge-on, the disc base seen from the side.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the backrest with its lumbar cushion and the seat.

COMPOSITION
- Seamless pure white background. Close crop: only the backrest and the seat, plus the very top of the black column at the bottom edge.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the piping, the stitched channels of the lumbar cushion and the topstitched square of the seat.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical, the whole front of the backrest with its lumbar cushion facing the camera.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the outer back of the backrest and the black U loop of the frame.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view: the outer back of the backrest, the black U loop of the frame, with part of the seat cushions visible beyond.
- The stool is BIG and cut by the frame: the left part of the backrest goes out of frame on the LEFT edge; the bottom of the image cuts just under the seat, showing only the top of the column. The right end of the backrest is fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp fabric texture and piping.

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
- The CENTER of the image, about 40% of the width, shows only the fluted honey-oak island front and the floor: no stool, no object there.
- Camera at seat height, facing the island, 35 mm lens, f/5.6. Top edge of the worktop about one third from the top. Floor in the lower quarter.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
