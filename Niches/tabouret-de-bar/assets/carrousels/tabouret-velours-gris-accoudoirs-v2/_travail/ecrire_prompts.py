# Écrit les prompts du carrousel v2 du tabouret velours gris foncé à accoudoirs (Temu 601099657628589), décor D6.
# Même gabarit que ../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py : seuls le bloc produit, la matière,
# le décor et les références changent. D6 a un îlot : images 1 et 12 reprennent la composition « îlot » du vert (D3).
# Les mots « chrome », « lin », « carrés » des lignes de composition sont remplacés par ceux de ce modèle (métal noir, velours, accoudoirs).
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference. Photo 1 = exact shape and color of the bar stool from the supplier, "
        "three-quarter front view: grey velvet with two armrests. Photo 2 = real customer photo of the SAME model in its black "
        "faux-leather version, seen from the side: use it ONLY for the shape of the armrests, of the shell and of the metal parts seen "
        "from the side, NOT for the color or the material. Photo 3 = real customer photo of the grey velvet version, tilted, under cool "
        "indoor light: it shows the velvet sheen, the squares of the seat and the velvet-wrapped armrest; its light makes the grey look "
        "slightly bluish, the true color is the neutral charcoal grey of photo 1.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (
        " Photo 4 = real customer photo of the SAME model seen from behind, at a table: the LEFT and RIGHT stools are the grey velvet "
        "version (the middle one is another version): use them for the back.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- bar stool upholstered in DARK GREY VELVET: a neutral charcoal grey (anthracite), a soft short pile with a gentle sheen that turns a little lighter where the light grazes it, like photo 1. Not black, not blue, not brown, not light grey, not leather;
- ONE padded shell: an almost rectangular backrest with softly rounded top corners, leaning back slightly, curving down at its base into the seat and wrapping under it in one piece;
- the front of the backrest is divided into SIX square cushions, three columns and two rows, separated by stitched seams; the seat is a thick cushion divided into NINE square cushions, three columns and three rows;
- TWO ARMRESTS, one on each side, each made of one bent tube: a vertical post rises at the front corner of the seat from under it, bends at a rounded elbow and runs back horizontally at arm height alongside the backrest, ending a few centimetres behind it with a small black end cap. The horizontal arm, the elbow and the top of the post are wrapped in a padded sleeve of the same grey velvet; the lower part of the post is bare matte black metal;
- matte BLACK metal underneath: a short black height lever sticking out under the seat on one side, one slim matte black gas-lift column, a round black tubular footrest ring around the column at about one third of its height, a wide round flat matte black disc base, slightly domed in the middle.
No chrome, no gold, no label, no tag, no logo, no buttons, no piping in another color, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4, the grey velvet stools on the left and right): the outer back of the shell is one plain smooth grey "
       "velvet panel from the top of the backrest down to below the seat, with no squares, no frame and no handle; on each side, the "
       "rear end of the velvet-wrapped armrest sticks out a few centimetres behind the backrest at about mid-height, with a small black "
       "end cap; under the seat, the black lever, the black column, the footrest ring and the black disc base.")
FINI = ("Real photograph look: true velvet with a short dense pile, a soft sheen and subtle light-and-dark shading where the pile changes "
        "direction, soft puffiness in each square, crisp stitched seams, matte black metal with soft highlights. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the base.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE KITCHEN (decor D6, "Bois foncé et suspensions bois")
A dark-wood kitchen: a kitchen island with a thick dark walnut-stained wood worktop that turns down at its RIGHT end and drops to the floor as a solid dark wood waterfall panel; the island front is clad in the same warm dark wood. Behind it, dark wood cabinets and a backsplash of small matte beige tiles. Four small wood-and-white pendant lamps (white shades with a turned wooden top) hang in a row above the island. Light beige stone floor tiles, a plain skirting board along the back wall, one white French wall socket (round, with two round holes, European style) on the side of the island: a French type E socket, a round recessed face with exactly TWO round holes side by side and a small round earth pin sticking out above them; no slot, no third hole, no rectangular pins, not a British or American socket. On the island worktop, only two objects: a cream stoneware vase with a few green eucalyptus branches and a small glass carafe of water. No food anywhere.
Soft natural daylight from an off-frame source on the left, soft shadows of the stools on the floor. The grey velvet of the stools catches the light and stands out clearly against the warm brown wood."""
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
- The seats are about 25 cm below the worktop, like a real 90 cm kitchen island; the armrests stay just under the worktop.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the side of the shell, the armrest from the side, the lever, the footrest ring and the base.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole front of the backrest with its six squares and both armrests are visible.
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
T['04-macro-velours'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the grey velvet stool. Look at its velvet: a neutral charcoal grey with a short dense pile, a soft sheen and lighter crushed streaks where the pile is brushed the other way. That is the exact material and color to show (the cool light of photo 1 makes it look bluish: the true color is a neutral charcoal grey).

Create ONE ultra-realistic macro photograph, square 1:1, of this velvet alone.

COMPOSITION
- The velvet fills the whole frame, edge to edge. No stool, no metal, no background, no object.
- Upper part: one padded square of velvet, slightly out of focus. One deep stitched seam between two padded squares crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; the padding swells softly on each side of it, the hollow of the seam falls into soft shadow, the neat row of stitches is visible inside it.
- Macro lens, shallow depth of field: the seam and the stitching are sharp, the top melts into blur. Soft directional light from the upper left, grazing the pile so its sheen shows.

THE MATERIAL
- Soft upholstery velvet with a short dense pile, NOT linen, NOT leather, NOT bouclé, NOT corduroy. Exact color: neutral charcoal grey, anthracite. Not blue, not black, not brown, not light grey.
- Up close: the fine pile, a soft satin sheen on the swells, a little lighter where the pile catches the light, darker in the hollow of the seam.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- In this side view: the shell seen edge-on, an L shape with the backrest leaning back slightly; the armrest seen from the side: the velvet-wrapped horizontal arm running back to just behind the backrest, the rounded elbow and the vertical post at the front of the seat; the black lever, the black column, the footrest ring seen edge-on, the disc base seen from the side.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the backrest and the seat with their squares, and the armrests.

COMPOSITION
- Seamless pure white background. Close crop: only the backrest, the armrests and the seat, plus the very top of the black column at the bottom edge.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the stitched seams, the soft puffiness of each square, the velvet pile and its sheen.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical, the whole front of the backrest with its six squares and both armrests facing the camera.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the plain outer back of the shell, with the rear ends of the two armrests sticking out on each side.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view: the plain outer back of the shell and the velvet-wrapped armrest on the visible side, with part of the seat visible beyond.
- The stool is BIG and cut by the frame: the left part of the backrest goes out of frame on the LEFT edge; the bottom of the image cuts just under the seat, showing only the top of the column. The right end of the backrest and its armrest are fully visible with white space on the right.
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
- The CENTER of the image, about 40% of the width, shows only the dark wood island front and the floor: no stool, no object there.
- Camera at seat height, facing the island, 35 mm lens, f/5.6. Top edge of the worktop about one third from the top. Floor in the lower quarter.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
