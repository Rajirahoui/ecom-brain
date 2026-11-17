# Écrit les prompts du carrousel v2 du tabouret tissu gris clair réglable (Temu 601099657140716), décor D4.
# Même gabarit que ../../tabouret-coussins-tissu-vert-v2/_travail/ecrire_prompts.py : seuls le bloc produit, la matière et le décor changent.
# D4 n'a pas d'îlot : les tabourets sont devant la table haute en pin du coin bar.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference. Photo 1 = exact shape of the bar stool from the supplier, three-quarter "
        "front view. Photo 2 = real customer photo of the same stool seen from the side: it shows the shape of the shell and the metal "
        "parts from the side. Photo 3 = real customer photo: the TRUE color and the stitched squares of the backrest and of the seat.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (" Photo 4 = real customer photo of the SAME model seen from behind: use it for the back.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- bar stool upholstered in a MATTE light grey linen-look fabric: soft warm light grey, a fine woven texture with small slubs, like photos 1 and 3. Not velvet, not leather, not shiny, not blue;
- ONE continuous padded shell: a tall, almost rectangular backrest with softly rounded top corners flows down into the seat in one piece, with no gap and no frame between them; the backrest leans back slightly;
- the front of the backrest is divided into SIX square cushions, three columns and two rows, separated by deep stitched seams; the seat is divided the same way into square cushions, three columns and two rows;
- a soft rolled edge runs all around the shell;
- polished CHROME metal underneath: a small black mounting plate under the seat, a slim chrome height lever sticking out under the seat on one side, one chrome gas-lift column, a round chrome footrest ring around the column at about one third of its height, a round flat chrome disc base.
No armrests, no label, no tag, no logo, no buttons, no piping in another color, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4): the outer back of the backrest is plain smooth grey fabric, with no squares, no frame and no handle, "
       "framed by the rolled edge; below it, the back of the seat; under the seat, the black mounting plate, the chrome column, the lever, "
       "the footrest ring and the disc base.")
FINI = ("Real photograph look: true matte linen-look fabric with fine texture and soft puffiness in each square, crisp stitched seams, "
        "polished chrome with clean reflections. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the base.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE ROOM (decor D4, "Coin bar bohème")
A small breakfast corner: a light pine high bar table, about 105 cm high, standing against a white plastered wall; in the wall, an arched niche with wooden shelves holding a few cream ceramics and a short stack of books; a woven rattan pendant lamp hangs above the table; on the table top, only one object: a tall stoneware vase with dried pampas grass. Light oak wide-plank floor with a plain white skirting board, one white French wall socket (round, with two round holes, European style) low on the wall. No food anywhere.
Soft warm daylight from an off-frame source on the left, soft shadows of the stools on the floor."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-table-haute-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools standing side by side in front of the high bar table, about one stool-width apart, both in a slight three-quarter front view, turned a little to the left.
- Both stools fully visible from the top of the backrest down to the round base, nothing cropped. Together they fill about 60% of the image width and about 70% of its height, centered.
- Camera at seat height, facing the table, 40 mm lens, f/5.6. The top edge of the table sits about one quarter down from the top of the image. The floor fills the lower quarter.
- The seats are about 28 cm below the table top, like a real high bar table.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the side of the shell, the lever, the footrest ring and the base.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole front of the backrest with its six squares is visible.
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
T['04-macro-tissu'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the stool. Look at its fabric: matte light grey linen-look weave, fine and slightly irregular, with small slubs. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this fabric alone.

COMPOSITION
- The fabric fills the whole frame, edge to edge. No stool, no metal, no background, no object.
- Upper part: one padded square of fabric, slightly out of focus. One deep stitched seam between two padded squares crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; the padding swells softly on each side of it, the hollow of the seam falls into soft shadow, the neat row of stitches is visible inside it.
- Macro lens, shallow depth of field: the seam and the stitching are sharp, the top melts into blur. Soft directional light from the upper left.

THE MATERIAL
- Matte linen-look upholstery fabric, NOT velvet, NOT leather, NOT bouclé, NO sheen. Exact color of the customer photos: soft warm light grey. Not blue, not beige, not dark grey.
- Fine irregular weave visible up close, small slubs, a few tiny fibers catching the light.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- In this side view: the shell seen edge-on, an L shape with the backrest leaning back slightly, the rolled edge, the black mounting plate under the seat, the chrome lever, the chrome column, the footrest ring seen edge-on, the disc base seen from the side.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the backrest and the seat with their squares.

COMPOSITION
- Seamless pure white background. Close crop: only the backrest and the seat, plus the very top of the chrome column at the bottom edge.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the stitched seams, the soft puffiness of each square and the linen-look weave.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical, the whole front of the backrest with its six squares facing the camera.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the plain outer back of the backrest.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view: the plain outer back of the backrest and its rolled edge, with part of the seat visible beyond.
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
- Exactly TWO identical bar stools in front of the high bar table, FAR APART: one near the LEFT edge, one near the RIGHT edge, both fully visible, nothing cropped.
- Each stool turned about 30 degrees toward the center.
- The CENTER of the image, about 40% of the width, shows only the white wall, the lower part of the arched niche, the pine table and the floor: no stool, no object there.
- Camera at seat height, facing the table, 35 mm lens, f/5.6. Top edge of the table about one third from the top. Floor in the lower quarter.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
