# Écrit les prompts du carrousel v2 du tabouret pivotant velours marron à accoudoirs (Temu 601101906944196), décor D9.
# Même gabarit que ../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py : seuls le bloc produit, la matière,
# le décor et les références changent. D9 a un îlot : images 1 et 12 en composition « îlot » (comme le vert D3 et le gris foncé D6).
# Les mots propres au gris dans les cadrages (« six squares », « chrome », « linen-look ») sont remplacés par ceux de ce modèle :
# coque baquet à losanges, accoudoirs pris dans la coque, métal noir.
# D9 d'origine : « a bowl of lemons » = nourriture, remplacé par une planche en bois (deux objets au plus, aucune nourriture).
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference. Photo 1 = supplier photo of this exact bar stool in brown, two of them: "
        "the left one in three-quarter view, the right one from the front. Use it for the exact shape; its brown is a little too reddish, "
        "the TRUE color is the one of photos 2 and 3. Photo 2 = real customer photo of the same stool in brown, three-quarter front view: "
        "the TRUE color, the diamond quilting of the backrest and armrests, the plain seat, the black metal. Photo 3 = real customer photo "
        "of the same brown stool seen from above: the quilting inside the backrest and on the armrests, the plain velvet seat cushion.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (
        " Photo 4 = real customer photo of the SAME brown model seen from behind: use it for the back.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- armchair-style swivel bar stool upholstered in BROWN VELVET: a warm medium chocolate brown (cocoa), a short dense pile with a soft sheen that turns a little lighter and golden where the light grazes it, like photos 2 and 3. Not reddish, not orange cinnamon, not black, not grey, not leather;
- ONE padded bucket shell: a backrest with softly rounded top corners, slightly flared and leaning back a little, which curves forward on both sides into two low padded armrests, all in one piece around the seat; the armrests are part of the upholstered shell, there are no tubes and no metal arms; their top edge slopes gently down toward the front;
- the INSIDE of the backrest and the inside and top of both armrests are quilted with a small stitched diamond (losange) pattern of fine stitched lines, exactly as in photos 2 and 3; a thin seam runs along the top edge of the backrest and of the armrests;
- the seat is a thick cushion in smooth plain brown velvet, WITHOUT quilting; the outside of the shell (the back and the outer sides) is plain smooth brown velvet, without quilting;
- matte BLACK metal underneath: a small black mounting plate under the seat, a short black height lever sticking out under the seat on one side, one slim matte black gas-lift column, a round black tubular footrest ring around the column at about one third of its height, a wide round flat matte black disc base, slightly domed in the middle.
No chrome, no gold, no label, no tag, no logo, no buttons, no piping in another color, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4): the outer back of the shell is one plain smooth brown velvet panel, with no quilting, no frame and no "
       "handle, gently curved, a little wider at the top than at the bottom, with rounded corners and a thin seam along its top edge; the "
       "armrests curve forward on each side; under the seat, the black mounting plate, the black lever, the black column, the footrest ring "
       "and the black disc base.")
FINI = ("Real photograph look: true velvet with a short dense pile, a soft sheen and subtle light-and-dark shading where the pile changes "
        "direction, crisp diamond quilting stitches with a soft puffiness in each diamond, matte black metal with soft highlights. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the base.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE KITCHEN (decor D9, "Chêne vieilli et mosaïque anthracite")
A kitchen island in rough aged oak, a pale weathered greyish oak with visible grain and saw marks, topped with a thick grey concrete worktop. Behind it, anthracite cabinets and an anthracite mosaic backsplash of small matte dark grey tiles. Natural oak floor, a plain skirting board along the back wall, one white French wall socket (round, with two round holes, European style) on the side of the island: a French type E socket, a round recessed face with exactly TWO round holes side by side and a small round earth pin sticking out above them; no slot, no third hole, no rectangular pins, not a British or American socket. On the concrete worktop, only two objects: a tall matte stoneware vase with a few white flowers and one round wooden board leaning against the backsplash. No food anywhere, no fruit, no bowl of fruit.
Soft natural daylight from an off-frame source on the left, soft shadows of the stools on the floor. The brown velvet of the stools catches the light and stands out clearly against the grey concrete, the pale aged oak and the dark anthracite background."""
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
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the plain outer side of the shell and of the armrest, the lever, the footrest ring and the base.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole quilted inside of the backrest and both armrests are visible.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under each base.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the backrest, of the armrests and of the seat reads clearly.
- SMALL in the frame: about 45% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the backrest at about 15% from the top; bottom of the base at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-velours'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the brown velvet stool. Look at its velvet: a warm medium chocolate brown with a short dense pile, a soft sheen, slightly lighter where the pile is brushed the other way, and its small stitched diamond quilting. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this velvet alone.

COMPOSITION
- The velvet fills the whole frame, edge to edge. No stool, no metal, no background, no object.
- Upper part: quilted velvet, slightly out of focus. One stitched quilting line crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; the padding swells softly on each side of it, the hollow of the stitched line falls into soft shadow, the neat row of stitches is visible inside it.
- Macro lens, shallow depth of field: the stitched line and the stitches are sharp, the top melts into blur. Soft directional light from the upper left, grazing the pile so its sheen shows.

THE MATERIAL
- Soft upholstery velvet with a short dense pile, NOT linen, NOT leather, NOT bouclé, NOT corduroy. Exact color: warm medium chocolate brown, cocoa. Not reddish, not orange, not black, not grey.
- Up close: the fine pile, a soft satin sheen on the swells, a little lighter and golden where the pile catches the light, darker in the hollow of the stitched line.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- In this side view: the shell seen from the side, the backrest leaning back slightly, the plain outer side of the armrest as a padded curve sloping gently down from the backrest toward the front of the seat; the black lever, the black column, the footrest ring seen edge-on, the disc base seen from the side.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the quilted backrest, the armrests and the seat.

COMPOSITION
- Seamless pure white background. Close crop: only the backrest, the armrests and the seat, plus the very top of the black column at the bottom edge.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the diamond quilting stitches, the soft puffiness of each diamond, the velvet pile and its sheen.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical, the whole quilted inside of the backrest and both armrests facing the camera.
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
- Close crop, three-quarter rear view: the plain outer back of the shell and the outer side of the armrest on the visible side, with part of the seat visible beyond.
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
- The CENTER of the image, about 40% of the width, shows only the aged oak island front, the edge of the concrete worktop and the floor: no stool, no object there.
- Camera at seat height, facing the island, 35 mm lens, f/5.6. Top edge of the worktop about one third from the top. Floor in the lower quarter.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
