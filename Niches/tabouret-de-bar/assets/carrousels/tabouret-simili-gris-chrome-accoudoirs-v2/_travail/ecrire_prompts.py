# Écrit les prompts du carrousel v2 du tabouret simili cuir gris chromé à accoudoirs (Temu 605581544943010), décor D18.
# Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py : seuls le bloc produit (PRODUIT, DOS, FINI),
# la matière de l'image 4, le décor et les références changent. D18 a un îlot : les images 1 et 12 reprennent la composition
# « îlot » (comme D6, ../../tabouret-velours-gris-accoudoirs-v2/). Les mots propres au gris clair dans les cadrages
# (« linen-look weave ») sont remplacés par ceux de ce modèle (simili cuir, accoudoirs chromés).
# 18-11 : le 1er fond de l'image 12 avait une prise allemande (griffes de terre en haut et en bas) ; la phrase de la prise est renforcée.
# 2e fond : encore des griffes en haut et en bas, et la prise au centre ; 3e essai : « rien en bas », prise près du tabouret de gauche.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference. Photo 1 = exact shape and color of the bar stool from the supplier: "
        "two identical grey stools in three-quarter front view. Photo 2 = real customer photo of the SAME model in its BLACK version, "
        "seen from the front left: use it ONLY for the shape of the armrests, of the shell and of the chrome parts, NOT for the color. "
        "Photo 3 = real customer photo of the GREY version, close-up of the front bend of an armrest beside the side of the seat: "
        "the TRUE grey of the faux leather, the grey armrest sleeve and the polished chrome.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (" Photo 4 = real customer photo of the SAME model seen from behind, in BLACK: "
       "use it for the shape of the back only, our stool stays grey.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- bar stool upholstered in smooth FAUX LEATHER (PU) in a medium-dark neutral GREY, the cool slate grey of photo 1 and photo 3, with a fine pebbled grain and a soft satin sheen. Not black, not white, not blue, not brown, not fabric, not velvet;
- ONE padded shell: an almost rectangular backrest with softly rounded top corners, leaning back slightly, curving down at its base into the seat in one piece; a thin welted seam in the same grey runs along all its edges;
- the front of the backrest is divided into SIX square cushions, three columns and two rows, separated by stitched seams; the seat is a thick cushion divided into NINE square cushions, three columns and three rows, with a plain grey side band all around;
- TWO ARMRESTS, one on each side, each made of one bent polished CHROME tube: a vertical post rises at the front corner of the seat from under it, bends at a rounded elbow and runs back horizontally at arm height alongside the backrest, ending beside it with a short polished chrome end cap. ONLY the horizontal arm is wrapped in a padded sleeve of the same grey faux leather, with a stitched seam; the elbow, the vertical post and the end cap are bare polished chrome;
- polished CHROME metal underneath: a slim chrome height lever sticking out under the seat on one side, one chrome gas-lift column, a round chrome tubular footrest ring around the column at about one third of its height, a wide round flat polished chrome disc base with a small domed centre.
No label, no tag, no logo, no buttons, no piping in another color, no black parts except the shadow under the seat, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4, the black version of the same model: take only the shape, our stool is grey): the outer back of the "
       "shell is one plain smooth grey faux-leather panel from the top of the backrest down to the seat, with no squares, no frame and "
       "no handle, outlined by the welted seam; on each side, the grey-sleeved armrest runs along the side of the backrest and ends with "
       "its short chrome end cap; under the seat, the chrome lever, the chrome column, the footrest ring and the chrome disc base.")
FINI = ("Real photograph look: true smooth faux leather with a fine pebbled grain, a soft satin sheen on the swells and soft puffiness "
        "in each square, crisp stitched seams, polished chrome with clean reflections. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the base.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE KITCHEN (decor D18, "Marbre noir veiné")
A bright white kitchen: a white kitchen island with flat matte white cabinet doors, topped by a thick black marble worktop with fine gold veins; behind it, white wall cabinets and a matching black marble backsplash with the same fine gold veins. Light pale oak wide-plank floor, a plain white skirting board, one white French wall socket (round, with two round holes, European style) on the side of the island: a French type E socket, a round recessed face with exactly TWO round holes side by side and ONE small round metal earth pin sticking out of the face ABOVE the two holes. Inside the round recess there are exactly three features: one pin at the TOP and two holes in the middle, NOTHING at the bottom. It is NOT a German Schuko socket: no metal earth clips at the top and bottom edges of the round recess, no slot, no third hole, no rectangular pins, not a British or American socket. On the island worktop, only two objects: a white ceramic vase with a few green olive branches and a small round wooden board standing upright against the backsplash. No food anywhere.
Soft directional daylight from an off-frame source on the left, soft shadows of the stools on the floor. The grey faux leather and the chrome of the stools stand out clearly against the white island front."""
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
T['04-macro-simili'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the GREY version of the stool. Photo 1 gives the TRUE color: a medium-dark neutral slate grey faux leather, on the armrest sleeve and on the side of the seat. Photo 2 shows the same grey faux leather up close, on the armrest sleeve: a fine natural pebbled grain and a neat stitched seam. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this faux leather alone.

COMPOSITION
- The faux leather fills the whole frame, edge to edge. No stool, no metal, no background, no object.
- Upper part: one padded square of the quilting, slightly out of focus. One deep stitched seam between two padded squares crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; the padding swells softly on each side of it, the hollow of the seam falls into soft shadow, the neat row of stitches is visible inside it.
- Macro lens, shallow depth of field: the seam and the stitches are sharp, the top melts into blur. Soft directional light from the upper left.

THE MATERIAL
- Smooth faux leather, NOT velvet, NOT fabric, NOT patent, NOT glossy plastic. Exact color of photo 1: medium-dark neutral slate grey. Not black, not blue, not brown, not light grey.
- Fine natural pebbled grain visible up close, a soft satin sheen on the swells.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- In this side view: the shell seen edge-on, an L shape with the backrest leaning back slightly; the armrest seen from the side: the grey-sleeved horizontal arm running back alongside the backrest to its chrome end cap, the rounded chrome elbow and the vertical chrome post at the front of the seat; the chrome lever, the chrome column, the footrest ring seen edge-on, the disc base seen from the side.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool, the squares of the backrest are not visible.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the backrest and the seat with their squares, and the armrests.

COMPOSITION
- Seamless pure white background. Close crop: only the backrest, the armrests and the seat, plus the very top of the chrome column at the bottom edge.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the stitched seams, the soft puffiness of each square, the grain of the faux leather and the chrome of the armrests.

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
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the plain outer back of the shell, with the two armrests on each side.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view: the plain outer back of the shell and the grey-sleeved armrest on the visible side, with part of the seat visible beyond.
- The stool is BIG and cut by the frame: the left part of the backrest goes out of frame on the LEFT edge; the bottom of the image cuts just under the seat, showing only the top of the column. The right end of the backrest and its armrest are fully visible with white space on the right.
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
- Exactly TWO identical bar stools in front of the kitchen island, FAR APART: one near the LEFT edge, one near the RIGHT edge, both fully visible, nothing cropped.
- Each stool turned about 30 degrees toward the center.
- The CENTER of the image, about 40% of the width, shows only the white island front, the black marble worktop edge and the floor: no stool, no object there, no socket there. The French socket is low on the island front, near the LEFT stool, about 30 cm above the floor.
- Camera at seat height, facing the island, 35 mm lens, f/5.6. Top edge of the worktop about one third from the top. Floor in the lower quarter.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
