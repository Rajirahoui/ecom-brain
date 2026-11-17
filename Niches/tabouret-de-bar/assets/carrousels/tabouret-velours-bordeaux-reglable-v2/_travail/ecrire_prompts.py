# Écrit les prompts du carrousel v2 du tabouret velours bordeaux réglable (Temu 601099667516774), décor D19.
# Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py : seuls le bloc produit (PRODUIT, DOS, FINI),
# la matière de l'image 4, le décor et les références changent. Les mots propres au gris dans les cadrages
# (« six squares », « linen-look weave », la ligne du profil) sont remplacés par leur équivalent pour cette coque baquet
# en velours capitonné en carrés.
# Images 1 et 12 : la prise sortait allemande (griffes de terre en haut et en bas) : consigne précisée (essai 2 de l'image 1),
# puis prise déplacée sur la brique au-dessus du plan du fond et ligne de composition ajoutée (essai 3 de l'image 1, essai 2 de l'image 12).
# D19 (brique et bleu nuit) n'a pas d'îlot écrit : on y place un îlot des mêmes façades bleu nuit à plan chêne massif,
# devant le mur de briques et la rangée de meubles bas ; les tabourets sont devant cet îlot (assise vers 62-65 cm, plan de 90 cm).
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference. Photo 1 = exact shape of the bar stool from the supplier, three-quarter "
        "front view. Photo 2 = real customer photo of the same stool in the same color, seen from the side in neutral daylight: it shows "
        "the shape of the bucket shell, the lever, the footrest ring and the base. Photo 3 = real customer photo, same color: the stitched "
        "grid of squares of the backrest and of the seat and the velvet (it is lit by warm sunlight, so it looks a little redder: the true "
        "color is between photo 2 and photo 3, like photo 1).")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (" Photo 4 = real customer photo of the SAME model in the SAME color seen "
       "from behind: use it for the back.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- bar stool upholstered in soft short-pile VELVET in a deep RASPBERRY-BURGUNDY: a wine red with a raspberry-pink cast, like photo 1; where the light grazes the pile it turns a lighter dusty raspberry, in the hollows a deep wine. Not bright red, not pale pink, not purple, not violet, not brown;
- ONE rounded BUCKET shell: a medium-low backrest with softly rounded top corners curves around and slopes down on both sides into low curved sides, flowing into the seat in one continuous piece, with no gap and no frame; the backrest leans back slightly; seen from the front, the shell is wider at the top than at the seat;
- the whole inner face of the shell is quilted in a regular GRID OF SQUARES made by straight stitched lines: about four columns and three rows of puffy squares on the backrest, continuing over the seat in about four columns and three rows; no buttons, no diamonds, no vertical channels;
- a thin piped edge in the same velvet runs all around the rim of the shell and along the front edge of the seat; the outer back and the outer sides of the shell are smooth plain velvet, not quilted;
- MATTE BLACK metal underneath: a small black mounting plate under the seat, a slim black height lever sticking out under the seat on one side, one matte black gas-lift column, a round matte black footrest ring around the column, set toward the front, at about one third of its height, a wide, gently domed round matte black disc base with a small ribbed black collar where the column meets it.
No armrests, no legs, no chrome, no gold, no label, no tag, no logo, no buttons, no piping in another color, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4, same model, same color): the outer back of the bucket shell is one smooth, plain, rounded surface of "
       "burgundy velvet, with no quilting, no seam down the middle and no handle; it curves around the sides and narrows slightly toward "
       "the seat; its top edge is softly rounded and finished by the thin piped edge; below it, the black mounting plate, the black "
       "column, the lever, the footrest ring and the disc base.")
FINI = ("Real photograph look: true soft velvet with a short dense pile and a gentle sheen that shifts with the light, soft puffiness in "
        "each square, crisp stitched lines, matte black powder-coated metal. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the base.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE ROOM (decor D19, "Brique et bleu nuit")
Kitchen with a red-brick wall, midnight-blue lower cabinets, a solid oak worktop, black tap, light grey stone floor tiles, warm side light.
In front: a kitchen island, about 90 cm high, its front and sides made of the same matte midnight-blue cabinet doors with slim black handles, topped with a thick solid oak worktop with a small overhang on the side facing the camera. Behind it, along the bare red-brick wall: the run of midnight-blue lower cabinets with the same oak worktop and a black tap; above them, only the brick wall and one oak open shelf with a few cream ceramics. On the island worktop, two objects at most: a stoneware carafe of water and a small potted green plant. Light grey stone floor tiles, a plain skirting board along the back cabinets, one white French wall socket (round, with two round holes, European style) on the brick wall just above the back worktop, to the right of the tap. No food anywhere.
Warm soft daylight from an off-frame source on the left, soft shadows of the stools on the floor."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
The wall socket is FRENCH: a round white face with a round recess; inside it, two round holes side by side and ONE small round metal earth PIN sticking out at the top centre, above the holes. Nothing at the bottom of the recess, no metal clips at the top and bottom edges, no dot between the holes (that would be a German socket).
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools standing side by side in front of the kitchen island, about one stool-width apart, both in a slight three-quarter front view, turned a little to the left.
- Both stools fully visible from the top of the backrest down to the round base, nothing cropped. Together they fill about 60% of the image width and about 70% of its height, centered.
- Camera at seat height, facing the island, 40 mm lens, f/5.6. The top edge of the island worktop sits about one quarter down from the top of the image. The floor fills the lower quarter.
- The seats are about 27 cm below the worktop, like at a real kitchen island.
- The wall socket above the back worktop is FRENCH: a round white face with exactly two round holes side by side and ONE small round earth pin ABOVE them, and nothing else: no pin below the holes, no metal clips at the top, bottom or sides (that would be a German socket).

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the smooth outer side of the shell, the lever, the footrest ring and the base.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole inside of the bucket with its grid of squares is visible.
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
T['04-macro-velours'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the stool. Look at its upholstery: a soft short-pile velvet in a deep raspberry-burgundy, quilted in squares by straight stitched lines. Photo 1 is lit by warm sunlight, so it looks a little redder; photo 2 is in neutral daylight, so it looks a little pinker: the true color is between the two. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this velvet alone.

COMPOSITION
- The velvet fills the whole frame, edge to edge. No stool, no metal, no background, no object.
- Upper part: one padded square of velvet, slightly out of focus. One deep stitched seam between two padded squares crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; the padding swells softly on each side of it, the hollow of the seam falls into soft shadow, the neat row of stitches is visible inside it.
- Macro lens, shallow depth of field: the seam and the stitching are sharp, the top melts into blur. Soft directional light from the upper left.

THE MATERIAL
- Soft short-pile VELVET upholstery, NOT linen, NOT leather, NOT bouclé, NOT corduroy. Exact color: deep raspberry-burgundy, a wine red with a raspberry-pink cast. Not bright red, not pale pink, not purple.
- Dense fine pile visible up close, with a soft sheen that shifts with the direction of the pile: a lighter dusty raspberry where the light grazes the swells, a deep wine in the hollow of the seam; a few tiny fibers catching the light.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: we do NOT see into the bucket and NONE of the squares of the backrest is visible. We see only the smooth plain outer side of the shell: its outline rises from the rounded front edge of the seat on the right, along the curved low side, up to the rounded top of the backrest on the left, which leans back slightly. Below: the black mounting plate, the black lever, the black column, the footrest ring seen edge-on as a thin horizontal bar, the domed disc base seen from the side as a flat cone.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the bucket shell and the seat with their grid of squares.

COMPOSITION
- Seamless pure white background. Close crop: only the bucket shell and the seat, plus the very top of the black column at the bottom edge.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the stitched lines, the soft puffiness of each square and the sheen of the velvet pile.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical, the whole inside of the bucket with its grid of squares facing the camera.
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
- Close crop, three-quarter rear view: the plain smooth outer back of the bucket shell and its piped top edge, with part of the seat visible beyond.
- The stool is BIG and cut by the frame: the left part of the shell goes out of frame on the LEFT edge; the bottom of the image cuts just under the seat, showing only the top of the column. The right end of the shell is fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp velvet pile and piped edge.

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
- The CENTER of the image, about 40% of the width, shows only the midnight-blue front of the island, the edge of its oak worktop, the brick wall and the floor: no stool, no object there.
- Camera at seat height, facing the island, 35 mm lens, f/5.6. Top edge of the island worktop about one third from the top. Floor in the lower quarter.
- The wall socket above the back worktop is FRENCH: a round white face with exactly two round holes side by side and ONE small round earth pin ABOVE them, and nothing else: no pin below the holes, no metal clips at the top, bottom or sides (that would be a German socket).

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
