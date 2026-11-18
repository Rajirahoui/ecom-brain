# Écrit les prompts du carrousel v2 du tabouret de bar cannage et bois teinte noyer, assise fixe à 66 cm (Temu 605638771992879), décor D25.
# Copie de ../../tabouret-scandinave-coque-blanche-69-cm-v2/_travail/ecrire_prompts.py, elle-même copie du gris
# (../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py) : seuls le bloc produit (PRODUIT, DOS, FINI),
# la matière de l'image 4, le décor et les références changent. Les mots propres aux autres modèles dans les cadrages
# (coque, coussin, anneau chromé, pieds en hêtre) sont remplacés par leur équivalent pour ce tabouret : dossier en cannage
# dans un cadre en noyer, tenu par deux tiges noires, assise rembourrée beige, piètement en contreplaqué cintré, cadre repose-pieds noir.
# D25 a un comptoir (enduit blanc cassé) : composition du gabarit, les tabourets devant le comptoir.
# Fond 12, essai 2 : prise décrite plus précisément et coussin « fin » rappelé (l'essai 1 avait une prise ambiguë et des coussins épais).
# Hauteur du comptoir 93 cm : assise fixe 66 cm + 27 cm, au milieu du plan conseillé de la fiche (90 à 96 cm).
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference; ignore their rooms, walls and objects, only the stool matters. "
        "Photo 1 = exact shape of the bar stool from the supplier: two identical stools in three-quarter front view. "
        "Photo 2 = real customer photo of the same stool at home, in three-quarter view: the TRUE colors (walnut wood, natural cane, "
        "beige seat, black metal), the bent plywood legs and the black footrest frame. Photo 3 = supplier close-up of the backrest: "
        "the rattan cane webbing inside its walnut frame, the thin light cane binding strip around the webbing, and the two black rods "
        "glimpsed through the cane.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (
    " Photo 4 = real supplier photo of the SAME model seen from behind, three-quarter rear view: use it for the back only. "
    "Its wood looks lighter there because of the light: keep the walnut color of photos 1 to 3.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- retro mid-century bar stool in WALNUT-stained bent plywood, natural rattan cane, beige faux leather and matte black metal;
- the BACKREST: a horizontal panel shaped like a rounded rectangle with large rounded corners (a wide stadium shape, about 39 cm wide and 21 cm high, much wider than tall), gently curved to hug the back. A walnut-stained wood frame about 3 cm wide runs all around; along its inner edge, a thin light natural cane binding strip; inside, a panel of natural RATTAN CANE webbing: the classic open octagonal weave (French cannage), pale honey straw color, with small regular round holes in a tight grid; through the open cane, the two black rods behind it show faintly;
- the backrest is held ONLY by TWO thin round matte BLACK metal rods, about 14 cm apart: they come out from under the rear edge of the seat, rise through an open gap of about 10 cm between the seat and the backrest, spreading very slightly wider toward the seat, and continue up behind the backrest. Nothing else joins the backrest to the seat;
- the SEAT: a padded cushion about 4 cm thick in smooth BEIGE faux leather (a light warm beige, almost cream, plain, no seams on top, no buttons), a rounded-square shape with softly rounded edges, very slightly dished; it sits on a thin walnut-stained plywood seat board whose edge shows as a thin wooden band all around, just under the cushion;
- the BASE: FOUR flat legs in walnut-stained bent plywood, with a flat rectangular section about 4 cm wide, a fine straight grain and softly rounded edges. On each side, the front leg and the rear leg are ONE continuous bent plywood piece: a short horizontal rail under the seat that curves down at both ends with a rounded shoulder into the two legs, like an upside-down U. The legs splay outward toward the floor: the feet stand wider apart than the seat (48 cm across the front, 46 cm deep);
- the FOOTREST: a flat SQUARE frame of thin round matte BLACK metal rods, fixed to the inner sides of the four legs, about 22 cm above the floor;
- small black floor glides under the four feet.
Seat height 66 cm, total height 96 cm: the top of the backrest is about 30 cm above the seat.
No armrests, no swivel, no gas lift, no central column, no chrome, no padding on the backrest, no buttons, no label, no tag, no logo, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4): the back of the backrest is smooth walnut wood veneer with a horizontal grain, following the curve "
       "of the backrest, with a rounded-rectangle opening in its center through which the back of the cane webbing shows; the two thin "
       "black rods rise up the back of the backrest, converging slightly, and join in one rounded bend just below its top edge, like a "
       "narrow upside-down U fixed to the wood; at the bottom they bend forward under the rear edge of the seat. Below: the walnut seat "
       "board under the beige cushion, the four bent plywood legs and the square black footrest frame.")
FINI = ("Real photograph look: warm walnut-stained wood with a fine straight grain and a soft satin finish, crisp natural cane weave "
        "with real depth and light passing through its open holes, smooth beige faux leather with a fine grain and a soft sheen, matte "
        "black metal. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE KITCHEN (decor D25, "Damier beige")
Kitchen with a cream and beige checkerboard floor, a plastered counter in warm off-white, dark wood shelves with ceramics, soft warm light.
In detail: in front, a long kitchen counter, about 93 cm high, its front and ends finished in smooth warm off-white plaster with a soft hand-troweled matte texture, topped with a matching off-white plaster worktop with a softly rounded edge that overhangs a little. Behind it, along the back wall: low flat-front cabinets painted warm off-white with no visible appliance, a plastered backsplash, and two open shelves in DARK stained wood (deep brown, almost espresso) holding a few cream, sand and pale grey ceramics: stacked bowls, a jug, plates standing on edge. The walls are plastered in a slightly lighter warm off-white. The floor: large square matte tiles laid in a CHECKERBOARD of cream and warm beige, the squares clearly alternating, with a plain off-white skirting along the walls. On the counter worktop, two objects at most: a cream ceramic jug holding a few branches of dried eucalyptus at the LEFT end, and one empty dark wood bowl at the RIGHT end. One white French wall socket (round, with two round holes, European style) set in the plaster front of the counter near its LEFT end, just under the worktop: a French type E socket, a round recessed face with exactly TWO round holes side by side and ONE small round earth pin above them; no pin below the holes, no metal clips on the sides, no slot, no rectangular pins, not a German, British or American socket. No food anywhere.
Soft warm light from an off-frame source on the left, soft shadows of the stools on the checkerboard floor."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools standing side by side in front of the plastered counter, about one stool-width apart, both in a slight three-quarter front view, turned a little to the left, so the cane backrests face the camera.
- Both stools fully visible from the top of the backrest down to the feet of the four legs, nothing cropped. Together they fill about 60% of the image width (NOT more) and about 65% of its height, centered: clear space on both sides of the pair, where the plaster front of the counter stays visible.
- Camera at seat height, facing the counter front, about 3 m away, 35 mm lens, f/5.6. The top edge of the plaster worktop sits about one third down from the top of the image, the dark wood shelves with ceramics above it on the back wall. The checkerboard floor fills the lower quarter.
- The seats are about 27 cm below the worktop, like real stools at a 93 cm kitchen counter; the top of each backrest reaches about the level of the worktop edge.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the backrest and its two black rods, the side of the seat with its walnut board, the bent plywood side piece with its two splayed legs, and the black footrest frame.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole cane backrest in its walnut frame and the beige seat are visible.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the backrest, of the seat and of the two front feet reads clearly.
- SMALL in the frame: about 45% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the backrest at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-cannage'] = """Use the 2 attached photos ONLY as material reference. Photo 1 = supplier close-up of the backrest: natural rattan cane webbing, the classic open octagonal weave, pale honey straw color, set in a walnut-stained wood frame with a thin light cane binding strip along its edge. Photo 2 = real customer photo of the same stool: the true tones of the cane and of the walnut wood. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this cane webbing and the edge of its frame.

COMPOSITION
- The materials fill the whole frame, edge to edge. No whole stool, no metal, no background, no object.
- Upper part: the open cane webbing, slightly out of focus: the strands woven in four directions (vertical, horizontal and two diagonals) leave small regular octagonal holes. The edge of the walnut frame crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom: the thin light cane binding strip that holds the webbing runs along it, slightly raised, with soft shadow in the groove beside it; below it, a band of walnut-stained wood with a fine straight grain.
- Through the open holes of the cane, only soft warm shadow.
- Macro lens, shallow depth of field: the binding strip and the nearest strands are sharp, the top melts into blur. Soft directional light from the upper left.

THE MATERIAL
- Natural rattan cane: flat glossy-matte strands with a fine fibrous texture and slight natural variations of tone, pale honey straw. Not plastic, not paper, not wicker basket weave, not dark amber.
- Walnut-stained wood: warm mid brown with darker grain lines, soft satin finish. Not light oak, not black.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: we see only ONE bent plywood side piece, an upside-down U: the front leg splaying down to the RIGHT and the rear leg splaying down to the LEFT (the two far legs are hidden exactly behind them). We do NOT see the face of the cane: the backrest is seen edge-on, as a thin curved walnut board on the LEFT, leaning back slightly, with a black rod running from under the rear edge of the seat up along its back; the seat cushion and its walnut board seen edge-on; the black footrest frame seen edge-on as a thin horizontal bar between the two legs, about one third of the seat height above the floor.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the cane backrest in its walnut frame, the two black rods and the beige seat.

COMPOSITION
- Seamless pure white background. Close crop: only the backrest, the rods and the seat, plus the very top of the bent plywood legs at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right end of the backrest and the right side of the seat go OUT of frame on the right (about one fifth of the backrest's width is cut off); its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the octagonal cane weave, the light binding strip, the walnut grain of the frame and the smooth beige faux leather of the cushion.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical: the whole cane backrest in its walnut frame facing the camera, the two black rods symmetrical, the front of the beige seat, the two front legs splaying symmetrically with the two rear legs visible between them, the square black footrest frame.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the walnut back of the backrest with its central opening and the black rods.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view: the walnut back of the backrest with its central opening showing the back of the cane, the black rods running up its back, with part of the beige seat visible beyond.
- The stool is BIG and cut by the frame: the left part of the backrest goes out of frame on the LEFT edge; the bottom of the image cuts a little under the seat, showing only the top of the bent plywood legs. The right end of the backrest is fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp wood grain and cane weave.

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
- Exactly TWO identical bar stools in front of the plastered counter, FAR APART: the left stool entirely inside the LEFT 30% of the image, the right stool entirely inside the RIGHT 30% of the image, both fully visible, nothing cropped. The stools are smaller in the frame, about 55% of the image height.
- Each stool turned about 30 degrees toward the center.
- The CENTER of the image, the middle 40% of the width, shows only the plaster front of the counter, its worktop edge, the off-white cabinets and the dark wood shelves behind, and the checkerboard floor: no stool, no part of a stool, and no object on the worktop there.
- The French wall socket stays on the plaster front of the counter, upright, just under the worktop, next to the left stool, clearly readable: a square white plate, a round recessed face, exactly TWO round holes side by side in its middle and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock; nothing between the two holes, nothing at 6 o'clock, no clips on the sides.
- The seat cushions are THIN, about 4 cm, with softly rounded edges, like photo 1: not thick, not puffy.
- Camera at seat height, facing the counter, about 3.5 m away, 28 mm lens, f/5.6. Top edge of the worktop about one third from the top. Floor in the lower quarter.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
