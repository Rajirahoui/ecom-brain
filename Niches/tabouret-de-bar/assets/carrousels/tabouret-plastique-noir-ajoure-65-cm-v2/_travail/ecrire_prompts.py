# Écrit les prompts du carrousel v2 du tabouret plastique noir à dossier ajouré 65 cm (Temu 601099685252829), décor D12.
# Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py : seuls le bloc produit (PRODUIT, DOS, FINI),
# la matière de l'image 4, le décor et les références changent. Les mots propres au gris dans les cadrages
# (« six squares », colonne, socle rond, levier) sont remplacés par leur équivalent pour cette coque ajourée sur quatre pieds.
# D12 a un îlot : les tabourets sont devant l'îlot en chêne clair à plan blanc (îlot de 90 cm, assise fixe à 64,5 cm).
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference. Photo 1 = exact shape of the bar stool from the supplier, three-quarter "
        "front view. Photo 2 = real customer photo of the same stool in the same black: it shows the TRUE color, the shape of the shell, "
        "the four tapered legs and the square footrest. Photo 3 = real customer photo seen from the side and above: the solid seat, "
        "the lattice wrapping around the sides and the matte black plastic (it is lit by dim indoor light, so take the color from photo 2).")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (" Photo 4 = real customer photo of the SAME model seen from behind, in GREY: "
       "use it for the shape of the back only, our stool stays matte black.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- bar stool with ONE moulded shell in MATTE BLACK polypropylene plastic: a deep true black with a soft satin-matte finish, like photos 1 and 2. Not glossy, not grey, not brown, not upholstered, no cushion;
- the shell is ONE continuous piece, like a small tub: a wide SOLID seat, smooth and slightly dished, with a softly rounded front edge that curves down; from the back of the seat a LOW backrest rises, leans back slightly and wraps around both sides, sloping down toward the front of the seat;
- the backrest and the sides are OPEN-WORK: a regular DIAMOND LATTICE of thin crossing diagonal plastic bars with diamond-shaped openings you can see through, framed by a solid rounded rim along the top edge and a narrow solid band where the shell meets the seat. The seat itself has NO holes;
- underneath: small black metal fixings under the seat, FOUR slim round matte black metal legs, tapered toward the floor and slightly splayed, with small black foot caps; a SQUARE matte black metal tube footrest with rounded corners links the four legs about a quarter of the way up from the floor.
No armrests, no cushion, no upholstery, no chrome, no gas lift, no swivel, no lever, no central column, no round base, no wood, no label, no logo, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4 shows the shape, in grey; ours is matte black): the outer back of the shell is the same open diamond "
       "lattice seen from outside, framed by the solid rounded rim on top and a solid curved band at the bottom; through the diamond "
       "openings you see the inside of the shell and the seat; no handle, no label. Under the seat, the black metal fixings of the four "
       "tapered black legs and the square black footrest.")
FINI = ("Real photograph look: matte moulded polypropylene with a very fine satin texture and soft highlights along the curves, "
        "clean crisp edges on every diamond opening, matte black powder-coated metal legs. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE KITCHEN (decor D12, "Blanc et trois globes")
A handle-less white kitchen: flat matte white cabinet fronts with no handles, a column of tall light oak cabinets on the back wall, a light oak kitchen island with a thin white worktop, about 90 cm high, its front clad in light oak. Three pleated white globe pendant lamps hang in a row above the island. Pale oak floor. On the island worktop, only two objects: a white ceramic vase with a few green olive branches and a small glass carafe of water. A plain white skirting board, one white French wall socket (round, with two round holes, European style) low on the white side panel at the end of the island: a French type E socket, a round recessed face with exactly TWO round holes side by side and a small round earth pin above them; no slot, no third hole, no rectangular pins, not a British or American socket. No food anywhere.
Soft even daylight from an off-frame source on the left, soft shadows of the stools on the floor. The matte black stools stand out clearly against the light oak and the white."""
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
- Both stools fully visible from the top rim of the backrest down to the feet of the four legs, nothing cropped. Together they fill about 60% of the image width and about 70% of its height, centered.
- Camera at seat height, facing the island front, 40 mm lens, f/5.6. The top edge of the worktop sits about one quarter down from the top of the image. The floor fills the lower quarter.
- The seats are about 25 cm below the worktop, like a real 90 cm kitchen island; the top rim of each low backrest stays just under the worktop.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the lattice wrapping around the side of the shell, the four legs and the square footrest.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole inside of the lattice backrest and the solid seat are visible.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the shell, of the seat and of the legs reads clearly.
- SMALL in the frame: about 45% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the backrest at about 15% from the top; feet of the legs at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-plastique'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the stool. Look at its shell: matte black moulded polypropylene, a smooth solid seat and a diamond lattice of thin plastic bars. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this material alone.

COMPOSITION
- The plastic fills the whole frame, edge to edge. No legs, no metal, no room, no object.
- Upper part: the diamond lattice of the backrest, a few rows of thin crossing bars with diamond openings, slightly out of focus; through the openings only a soft, plain, blurred light warm grey, nothing recognizable.
- The narrow solid curved band where the lattice wall meets the seat crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; below it, the smooth solid seat surface. The moulded curve between them falls into soft shadow.
- Macro lens, shallow depth of field: the curved band and the nearest diamond openings are sharp, the top melts into blur. Soft directional light from the upper left draws a soft highlight along the curve.

THE MATERIAL
- Matte moulded polypropylene, NOT glossy, NOT rubber, NOT metal, NOT leather, NO fabric. Exact color of the customer photos: deep true black with a soft satin-matte finish. Not grey, not brown.
- Very fine satin texture visible up close, crisp clean edges on each diamond opening, no scratches, no dust.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- In this side view: the shell seen from the side, a low L shape with the backrest leaning back slightly and the lattice side sloping down toward the front; the solid seat line; the two legs of this side, splayed (one toward the front, one toward the back); the square footrest seen edge-on as one straight bar between them.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the lattice backrest and the seat.

COMPOSITION
- Seamless pure white background. Close crop: only the shell, backrest and seat, plus the very top of the legs at the bottom edge.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the diamond openings, the solid rounded rim and the smooth satin-matte seat.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical, the whole inside of the lattice backrest and the front of the seat facing the camera.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the outer lattice back of the shell.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view: the outer lattice back of the shell and its solid rim, with part of the seat visible beyond.
- The stool is BIG and cut by the frame: the left part of the backrest goes out of frame on the LEFT edge; the bottom of the image cuts just under the seat, showing only the top of the legs and their metal fixings. The right end of the backrest is fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp edges on the diamond openings.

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
- The CENTER of the image, about 40% of the width, shows only the light oak island front, the edge of the white worktop and the floor: no stool, no object there.
- Camera at seat height, facing the island, 35 mm lens, f/5.6. Top edge of the worktop about one third from the top. Floor in the lower quarter.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
