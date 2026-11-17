# Écrit les prompts du carrousel v2 du tabouret scandinave bois et simili cuir blanc (Temu 601099677866368), décor D10.
# Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py : seuls le bloc produit (PRODUIT, DOS, FINI),
# la matière de l'image 4, le décor et les références changent. Les mots propres au gris dans les cadrages
# (« six squares », « rolled edge », colonne, levier, anneau, socle chromés) sont remplacés par leur équivalent pour ce
# tabouret à quatre pieds en bois, assise et galette de dossier séparées. Profil strict renforcé comme le rouge (image 6).
# Image 7 : 2e essai, le 1er n'était pas coupé à droite (dossier entier à 30 px du bord) ; coupe à droite renforcée.
# D10 a un îlot (habillé de zellige vert d'eau, plan travertin) : composition du gabarit, hauteur d'îlot 90 cm (assise fixe 65 cm).
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference. Photo 1 = exact shape of the bar stool from the supplier, three-quarter "
        "front view. Photo 2 = real customer photo of the same stool, three-quarter front view from slightly above: the TRUE colors "
        "(white faux leather, light natural beech wood) and the shape of the seat, the legs and the stretchers. Photo 3 = real customer "
        "photo of the same stool seen from the side: the thickness of the seat, the rear legs rising behind the seat and leaning back "
        "to hold the backrest pad, and the open gap between the seat and the backrest.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (" Photo 4 = real customer photo of the SAME model seen from behind: use it for the back.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- Scandinavian bar stool with a solid wood frame in light natural BEECH: a pale warm honey tone, matte, with a fine visible wood grain, like photo 2. Not dark, not orange, not grey, not painted;
- the SEAT: one thick padded cushion upholstered in smooth WHITE faux leather, a clean soft white like photo 2 (not cream, not grey, not beige, not glossy); a rounded square slightly wider at the front, with soft puffy rounded edges, a smooth top with no quilting and no buttons; it rests on a wooden seat frame;
- the BACKREST: a SEPARATE padded pad in the same white faux leather, a wide rounded rectangle, wider than tall, softly curved to follow the back; an OPEN GAP between the seat and the backrest pad, where the two wooden rear uprights are visible;
- FOUR wooden legs with a square section and softened edges, the front legs slightly splayed toward the floor. The two REAR legs continue in one piece above the seat, lean back slightly and carry the backrest pad, fixed behind it; the front legs stop under the seat;
- four wooden stretchers in the lower third: the FRONT stretcher, the lowest one, is the footrest about 22 cm above the floor; the side stretchers and the rear stretcher sit a little higher;
- a few small round screw heads on the outer faces of the legs, at the joints.
Seat height 65 cm, total height 92 cm: the top of the backrest is about 27 cm above the seat.
No armrests, no metal frame, no chrome, no gas lift, no swivel, no central column, no label, no tag, no logo, no buttons, no piping in another color, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4): the back of the backrest pad is plain smooth white faux leather, with a stitched welt seam running all "
       "around its edge; the two wooden rear legs pass behind it and are fixed to it by one small round silver bolt each; below it, "
       "the back edge of the white seat, the wooden seat frame, the rear stretcher and the four legs.")
FINI = ("Real photograph look: smooth white faux leather with a fine natural grain and a soft satin sheen, gentle puffiness of the cushions, "
        "crisp seams, matte natural beech with fine visible grain. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp. The white faux leather keeps soft grey shading so it never melts into the white background."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE KITCHEN (decor D10, "Zellige vert d'eau")
A bright kitchen. In front: a kitchen island, about 90 cm high, whose front and sides are clad in pale aqua-green glossy zellige tiles (small handmade square tiles, slightly irregular, with gentle color variation and thin light grout lines), topped with a light travertine worktop with a softly rounded edge. Behind it, along the back wall: light oak flat-front kitchen cabinets with no visible appliance, and a plain warm white wall. On the island worktop, two objects at most: a cream ceramic vase with a few olive branches (green leaves only, no olives) at the LEFT end of the worktop, and one empty small stoneware bowl at the RIGHT end. Beige stone floor tiles, large format, with a plain skirting board along the back wall. One white French wall socket (round, with two round holes, European style) set in the zellige on the side of the island, just under the worktop. No food anywhere.
Warm raking daylight from an off-frame source on the left, soft long shadows of the stools on the floor."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools standing side by side in front of the zellige island, about one stool-width apart, both in a slight three-quarter front view, turned a little to the left.
- Both stools fully visible from the top of the backrest down to the feet of the four legs, nothing cropped. Together they fill about 60% of the image width (NOT more) and about 65% of its height, centered: clear space on both sides of the pair, where the zellige front of the island and the oak cabinets stay visible.
- Camera at seat height, facing the island front, about 3 m away, 35 mm lens, f/5.6. The top edge of the travertine worktop sits about one third down from the top of the image. The floor fills the lower quarter.
- The seats are about 25 cm below the worktop, like real stools at a 90 cm kitchen island; the top of each backrest reaches about the level of the worktop.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the side of the seat cushion, the rear leg rising to the backrest pad, the side stretcher and the front footrest stretcher.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole front of the backrest pad and the seat are visible.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the backrest and of the seat reads clearly.
- SMALL in the frame: about 45% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the backrest at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-simili'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the stool. Photo 1 gives the TRUE color: a clean soft white faux leather. Photo 2 shows the upholstery up close: smooth faux leather with a fine natural pebbled grain and a stitched welt seam along its edge (its light is warm, so it looks a little ivory: keep the white of photo 1). That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this faux leather alone.

COMPOSITION
- The faux leather fills the whole frame, edge to edge. No stool, no wood, no background, no object.
- Upper part: the padded surface of the cushion, slightly out of focus. One stitched welt seam (a thin piped edge with a neat row of stitches beside it) crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; the padding swells softly above it, the hollow along the seam falls into soft shadow.
- Macro lens, shallow depth of field: the seam and the stitches are sharp, the top melts into blur. Soft directional light from the upper left.

THE MATERIAL
- Smooth faux leather, NOT fabric, NOT velvet, NOT patent, NOT glossy plastic. Exact color of photo 1: clean soft white, with soft grey shading in the hollows. Not cream, not beige, not grey overall.
- Fine natural pebbled grain visible up close, a soft satin sheen on the swells.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: we see only ONE front leg and ONE rear leg (the far legs are hidden exactly behind them). The thick white seat seen edge-on; the backrest pad seen edge-on as a narrow curved band, on the left, above the seat; the rear leg rises from the floor, passes behind the seat and leans back slightly to hold the pad; the open gap between the seat and the pad; the side stretchers and the front footrest stretcher seen from the side.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the backrest pad and the seat.

COMPOSITION
- Seamless pure white background. Close crop: only the backrest pad, the two wooden rear uprights and the seat, plus the very top of the wooden legs and the seat frame at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right end of the backrest pad, the right rear upright and the right end of the seat go OUT of frame on the right (about one fifth of the stool's width is cut off); its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the seams, the soft puffiness of the cushions, the fine grain of the white faux leather and the grain of the beech.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical, the whole front of the backrest pad and the seat facing the camera.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the back of the backrest pad and the two rear legs that carry it.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view: the back of the backrest pad with its welt seam, the rear legs with their silver bolts, with part of the seat visible beyond.
- The stool is BIG and cut by the frame: the left part of the backrest pad goes out of frame on the LEFT edge; the bottom of the image cuts just under the seat, showing only the top of the legs. The right end of the backrest pad is fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp faux-leather grain, seams and wood grain.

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
- Exactly TWO identical bar stools in front of the zellige island, FAR APART: the left stool entirely inside the LEFT 30% of the image, the right stool entirely inside the RIGHT 30% of the image, both fully visible, nothing cropped. The stools are smaller in the frame, about 55% of the image height.
- Each stool turned about 30 degrees toward the center.
- The CENTER of the image, the middle 40% of the width, shows only the zellige front of the island, its travertine worktop edge, the oak cabinets behind and the floor: no stool, no part of a stool, no object there.
- Camera at seat height, facing the island, about 3.5 m away, 28 mm lens, f/5.6. Top edge of the travertine worktop about one third from the top. Floor in the lower quarter.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
