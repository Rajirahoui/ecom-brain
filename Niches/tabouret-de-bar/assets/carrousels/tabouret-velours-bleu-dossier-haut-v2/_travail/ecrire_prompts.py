# Écrit les prompts du carrousel v2 du tabouret velours bleu à dossier haut (Temu 601099676112099), décor D5.
# Copie du kit du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py) : même structure,
# seuls le bloc produit (PRODUIT, DOS, FINI), la matière de l'image 4, le décor et les références changent.
# D5 a une péninsule en noyer (îlot en retour) : les tabourets sont devant elle, comme devant un îlot.
# Image 12, 2e essai : au 1er, les assises des deux tabourets entraient dans le centre ; on les pousse dans les 30 % de chaque bord.
# Image 1, 2e essai : le 1er remplissait 85 % de la largeur ; on insiste sur 60 % et sur un recul de la caméra.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference. Photo 1 = exact shape of the bar stool from the supplier (a pair of the "
        "same stool), three-quarter front view. Photo 2 = real customer photo of the same stool seen from the side and slightly above: "
        "it shows the shape of the shell, its wing-like sides and the black metal parts. Photo 3 = real customer photo of the shell alone, "
        "from the front: the TRUE color and the stitched triangles of the backrest and of the seat (in photo 3 the shell rests on another "
        "chair: ignore its wooden legs).")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (" Photo 4 = real customer photo of the SAME model seen from behind (the blue "
        "stool on the left; ignore the other stool): use it for the back.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- bar stool upholstered in deep royal blue VELVET, between navy and royal blue, rich and saturated, like photos 1 and 3: short soft pile with a gentle sheen. Not black, not purple, not teal, not light blue, not grey;
- ONE continuous padded shell in a butterfly shape: a tall, wide backrest with a softly rounded top edge, slightly narrower at its waist; below the waist the sides of the shell flare out into two low wing-like side panels that curve forward along the seat, like armrests built into the shell; the backrest leans back slightly and flows into the seat in one piece, with no gap and no frame;
- the backrest and the seat are each quilted with straight stitched seams forming large triangles: one horizontal seam across the middle, and diagonal seams above and below it that make a row of alternating up and down triangles, a geometric diamond pattern, exactly as in photo 3;
- a wide padded seat (50 cm) with a softly curved front edge;
- MATTE BLACK metal underneath: a black plate under the seat, a short black height lever sticking out under the seat on its right side, one slim black gas-lift column, a black tubular footrest loop about 29 cm wide that sticks out in FRONT of the column at about one third of its height, fixed to the column by a collar, and a wide round flat black disc base.
No separate armrests, no chrome, no gold, no wooden legs, no label, no tag, no logo, no buttons, no piping in another color, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4): the outer back of the shell is plain smooth blue velvet with no quilting: one curved seam runs across "
       "near the top, following the top edge, and one vertical seam runs down the middle from that curve to the bottom of the shell; the "
       "wing-like sides flare out on each side; under the seat, the black plate, the black column, the lever, the black footrest loop and "
       "the black disc base.")
FINI = ("Real photograph look: true velvet with a short soft pile and a gentle sheen that changes with the light, soft puffiness in each "
        "stitched triangle, crisp seams, matte black metal with soft highlights. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the base.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE KITCHEN (decor D5, "Noyer et plan blanc")
An ordinary family kitchen: along the back wall, walnut-veneer lower cabinets with slim brass bar handles and a thin white worktop, a plain white wall above them with one white French wall socket (round, with two round holes, European style) just above the back worktop; in front, a walnut-veneer peninsula, about 90 cm high, with a thin white worktop, joined to the cabinets on one side. On the peninsula worktop, only two objects: a white ceramic vase with a few green eucalyptus stems and a glass carafe of water. A plain white fridge with no logo and nothing stuck on it is partly visible at the right edge. Large light-grey floor tiles with a plain skirting board. No food anywhere.
Neutral soft daylight from an off-frame source on the left, soft shadows of the stools on the floor."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools standing side by side in front of the walnut peninsula, about one stool-width apart, both in a slight three-quarter front view, turned a little to the left.
- Both stools fully visible from the top of the backrest down to the round base, nothing cropped. Together they fill about 60% of the image width (NOT more) and about 65% of its height, centered: clear space on both sides of the pair, where the walnut front of the peninsula, the back cabinets and the edge of the fridge stay visible.
- Camera at seat height, facing the peninsula front, about 3 m away, 35 mm lens, f/5.6. The top edge of the peninsula worktop sits about one third down from the top of the image. The floor fills the lower quarter.
- The seats are about 26 cm below the worktop, like real stools at a 90 cm kitchen peninsula; the top of the backrests rises a little above the worktop.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the wing-like side of the shell, the lever, the footrest loop and the base.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole front of the backrest with its stitched triangles is visible.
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
T['04-macro-velours'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the stool. Look at its velvet: deep royal blue, short soft pile, gentle sheen, quilted with stitched seams. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this velvet alone.

COMPOSITION
- The velvet fills the whole frame, edge to edge. No stool, no metal, no background, no object.
- Upper part: one padded triangle of velvet, slightly out of focus. One deep stitched seam between two padded triangles crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; the padding swells softly on each side of it, the hollow of the seam falls into soft shadow, its ridge catches the light.
- Macro lens, shallow depth of field: the seam and the pile along it are sharp, the top melts into blur. Soft directional light from the upper left.

THE MATERIAL
- Velvet, NOT leather, NOT bouclé, NOT linen. Exact color of the customer photos: deep royal blue, between navy and royal blue. Not black, not purple, not teal, not light blue.
- Fine short pile, light sheen changing with the direction of the pile across the padding.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- In this side view: the shell seen from the side, a soft curved L with the backrest leaning back slightly, the wing-like side panel of the shell facing us along the seat, the black plate under the seat, the black lever, the black column, the footrest loop seen from the side sticking out to the front, the disc base seen from the side.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the backrest and the seat with their stitched triangles.

COMPOSITION
- Seamless pure white background. Close crop: only the backrest and the seat, plus the very top of the black column at the bottom edge.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the stitched seams, the soft puffiness of each triangle and the velvet pile.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical, the whole front of the backrest with its stitched triangles facing the camera.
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
- Close crop, three-quarter rear view: the plain outer back of the backrest with its curved top seam and its vertical center seam, with part of the seat and one wing-like side visible beyond.
- The stool is BIG and cut by the frame: the left part of the backrest goes out of frame on the LEFT edge; the bottom of the image cuts just under the seat, showing only the top of the column. The right end of the backrest is fully visible with white space on the right.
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
- Exactly TWO identical bar stools in front of the walnut peninsula, FAR APART: the left stool entirely inside the LEFT 30% of the image, the right stool entirely inside the RIGHT 30% of the image, both fully visible, nothing cropped. The stools are smaller in the frame, about 55% of the image height.
- Each stool turned about 30 degrees toward the center.
- The CENTER of the image, the middle 40% of the width, shows only the walnut front of the peninsula, its white worktop edge, the back wall and the floor: no stool, no part of a stool, no object there.
- Camera at seat height, facing the peninsula, about 3.5 m away, 28 mm lens, f/5.6. Top edge of the peninsula worktop about one third from the top. Floor in the lower quarter.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
