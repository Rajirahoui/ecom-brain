# Écrit les prompts du carrousel v2 du tabouret simili cuir rouge réglable (Temu 601099625246036), décor D7.
# Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py : seuls le bloc produit (PRODUIT, DOS, FINI),
# la matière de l'image 4, le décor et les références changent. Les mots propres au gris dans les cadrages
# (« six squares », « linen-look weave ») sont remplacés par leur équivalent pour cette coque baquet à losanges.
# Image 6 : 2e essai, le 1er sortait de trois-quarts (on voyait l'intérieur du baquet) ; cadrage de profil strict renforcé.
# D7 n'a pas d'îlot : les tabourets sont devant la table de bar en bois massif sur pieds noirs.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference. Photo 1 = exact shape of the bar stool from the supplier, three-quarter "
        "front view. Photo 2 = real customer photo of the same stool in the same red: it shows the TRUE color and the shape of the bucket "
        "shell, the lever, the footrest ring and the base. Photo 3 = real customer photo, close-up: the diamond stitching of the backrest, "
        "the smooth seat and the grain of the faux leather (it is lit by warm sunlight, so take the color from photo 2).")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (" Photo 4 = real customer photo of the SAME model seen from behind, in BLACK: "
       "use it for the shape of the back only, our stool stays red.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- bar stool with a deep BUCKET seat upholstered in smooth faux leather in a TRUE bright RED, the red of photo 2, a classic diner red. Not orange, not coral, not burgundy, not pink, not glossy patent;
- ONE rounded bucket shell, like a small tub chair: a medium-low rounded backrest that wraps around and slopes down on both sides into low curved sides, flowing into the front of the seat in one continuous piece. Seen from the front, the shell is widest at the top and narrows toward the seat;
- ONLY the inner face of the backrest and of the sides is quilted with a DIAMOND pattern of thin stitched lines crossing diagonally, flat, with a slight padding between the lines, no buttons; the outer sides and the outer back of the shell are smooth and plain;
- a thick round padded seat cushion, smooth and NOT quilted, set inside the shell and outlined by a thin welted seam; the front edge of the seat is a smooth rounded band;
- polished CHROME metal underneath: a slim chrome height lever sticking out under the seat on one side, one chrome gas-lift column, a round chrome footrest ring around the column at about 40% of its height, a wide, gently domed round chrome disc base.
No separate armrests (the low sides belong to the shell), no legs, no label, no tag, no logo, no buttons, no piping in another color, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4 shows the shape, in black; ours is red): the outer back of the bucket shell is one smooth, plain, rounded "
       "surface of red faux leather, with no quilting, no seam down the middle and no handle; it curves around the sides and narrows slightly "
       "toward the bottom; its top edge is softly rounded; below it, the chrome column, the lever, the footrest ring and the disc base.")
FINI = ("Real photograph look: smooth faux leather with a fine natural grain and a soft satin sheen, crisp diamond stitching, "
        "polished chrome with clean reflections. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the base.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE ROOM (decor D7, "Carreaux ciment")
A kitchen with a black, white and grey geometric cement-tile floor. A solid oak bar table, a thick wooden top about 105 cm high on slim black metal legs, stands in front of a wall covered with a patterned cement-tile backsplash in soft grey and white; plain white wall above it. A few plants: one tall green plant in a plain terracotta pot on the floor at the side of the table. On the table top, two objects at most: a small potted green plant and a stoneware carafe of water. A plain white skirting board, one white French wall socket (round, with two round holes, European style) low on the wall. No food anywhere.
Neutral soft daylight from an off-frame source on the left, soft shadows of the stools on the floor."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-table-haute-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools standing side by side in front of the wooden bar table, about one stool-width apart, both in a slight three-quarter front view, turned a little to the left.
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
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the smooth outer side of the shell, the lever, the footrest ring and the base.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole inside of the bucket with its diamond stitching is visible.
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
T['04-macro-simili'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the stool. Photo 1 gives the TRUE color: a bright true red. Photo 2 shows the upholstery up close: smooth faux leather with a fine natural grain, quilted with thin stitched diamond lines (its warm sunlight makes it look darker: keep the color of photo 1). That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this faux leather alone.

COMPOSITION
- The faux leather fills the whole frame, edge to edge. No stool, no metal, no background, no object.
- Upper part: two padded diamond cells of the quilting, slightly out of focus. One stitched line of the diamond quilting crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; the padding swells softly on each side of it, the hollow of the stitched line falls into soft shadow, the neat row of stitches is visible inside it.
- Macro lens, shallow depth of field: the stitched line and the stitches are sharp, the top melts into blur. Soft directional light from the upper left.

THE MATERIAL
- Smooth faux leather, NOT velvet, NOT fabric, NOT patent, NOT glossy plastic. Exact color of photo 1: bright true red. Not orange, not burgundy, not pink.
- Fine natural pebbled grain visible up close, a soft satin sheen on the swells.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: we do NOT see into the bucket and NONE of the diamond stitching is visible. We see only the smooth plain outer side of the shell: its outline rises from the rounded front edge of the seat on the right, along the curved low side, up to the rounded top of the backrest on the left, which leans back slightly. Below: the thick seat seen edge-on, the chrome lever, the chrome column, the footrest ring seen edge-on as a thin horizontal bar, the domed disc base seen from the side as a flat cone.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the bucket shell with its diamond stitching and the seat.

COMPOSITION
- Seamless pure white background. Close crop: only the bucket shell and the seat, plus the very top of the chrome column at the bottom edge.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the diamond stitching, the slight padding between the stitched lines, the smooth seat and the grain of the faux leather.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical, the whole inside of the bucket with its diamond stitching facing the camera.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the plain smooth outer back of the bucket shell.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view: the plain smooth outer back of the bucket shell and its rounded top edge, with part of the seat visible beyond.
- The stool is BIG and cut by the frame: the left part of the shell goes out of frame on the LEFT edge; the bottom of the image cuts just under the seat, showing only the top of the column. The right end of the shell is fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp faux-leather grain and seams.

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
- Exactly TWO identical bar stools in front of the wooden bar table, FAR APART: one near the LEFT edge, one near the RIGHT edge, both fully visible, nothing cropped.
- Each stool turned about 30 degrees toward the center.
- The CENTER of the image, about 40% of the width, shows only the tiled wall, the wooden bar table and the floor: no stool, no object there.
- Camera at seat height, facing the table, 35 mm lens, f/5.6. Top edge of the table about one third from the top. Floor in the lower quarter.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
