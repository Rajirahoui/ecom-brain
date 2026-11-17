# Écrit les prompts du carrousel v2 du tabouret industriel noir et bois vieilli, sans dossier, assise fixe à 71 cm
# (Temu 601099662939845, coloris « Couleur Du Grain De Bois Rétro »), décor D8.
# Copie du kit du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py) : même structure de prompts,
# seuls le bloc produit, la matière de l'image 4, le décor et les références changent.
# Cas particuliers du brief (17-11) appliqués ici :
# - sans dossier : l'image 7 devient un gros plan de l'assise ;
# - pas de vue de dos réelle, et un piètement carré symétrique n'a pas d'arrière distinct : les images 9 et 10 deviennent
#   deux autres positions (9 = vue de face légèrement plongeante sur le dessus de l'assise, 2e essai : le 1er, à 40°, avait
#   trois barreaux sur la face avant et des barreaux latéraux en moignons, _travail/09-vue-plongeante-essai1-rejete.png ; 10 = gros plan des repose-pieds et des
#   patins, de trois-quarts, coupé à gauche) ;
# - de face strict, ce piètement carré serait identique au profil : l'image 8 le montre de face « par un pied »
#   (tourné de 45°, symétrique), et l'image 11 est un trois-quarts plus fermé (environ 20°).
# D8 a un îlot : composition du gabarit, îlot à 98 cm pour une assise à 71 cm (25 à 30 cm d'écart).
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference; ignore everything around the stool in them (walls, floors, "
        "furniture, outdoors). Photo 1 = exact shape of the bar stool from the supplier, three-quarter front view. "
        "Photo 2 = real customer photo of the same stool in the same color: the TRUE color of the seat and of the black legs, "
        "the rungs seen from above. Photo 3 = real customer photo, closer: the true distressed wood-grain decor of the seat, "
        "its edge band, the square legs and the staggered rungs.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- BACKLESS industrial bar stool: NO backrest, NO armrests, NO cushion, NO gas lift, NO lever, NO swivel, NO central column;
- the seat is a flat ROUND top, 30 cm across and about 2.5 cm thick, with a straight square-cut edge. Rustic vintage wood-grain decor, like photos 2 and 3: a warm medium brown with amber-honey highlights and darker, almost black, distressed patches and streaks, fine grain lines; the edge band is the same brown decor with fine horizontal grain. Matte, not glossy, not light oak, not grey, not orange;
- under the seat, a small square frame of black steel with visible black screw heads, holding the tops of the four legs;
- FOUR straight legs in square-section matte black steel tube, slightly splayed outward toward the floor, so the feet stand wider than the seat;
- slim round black steel rungs on all four sides, on TWO levels used as footrests: an upper level at about mid-height and a lower level about a quarter of the way up from the floor. On each level the rungs of two neighbouring sides sit at slightly different heights (staggered), so they never meet at the same point. A small black screw head where each rung meets a leg;
- a small black plastic cap under each foot.
The seat top is 71 cm from the floor. No label, no tag, no logo, no chrome, no wood on the legs, nothing that is not in the photos."""
FINI = ("Real photograph look: true printed wood-grain decor with fine grain and distressed patina, matte black powder-coated "
        "steel with a soft satin sheen and crisp square edges. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE KITCHEN (decor D8, "Enduit arrondi et zellige vert")
A warm, lived-in kitchen. In front: a kitchen island with softly ROUNDED corners, its sides finished in smooth warm white lime plaster, topped with a thick walnut worktop, about 98 cm high, with a small overhang on the side facing the camera. Behind it, along the back wall: low warm white plaster cabinets with a walnut worktop, and above them a bottle-green zellige backsplash of small glossy handmade square tiles, slightly irregular, catching the light; higher up, one open walnut shelf holding a few cream stoneware bowls and a small brass jug; one small brass wall sconce. One white French wall socket (round, with two round holes, European style) on the zellige just above the back worktop: a French type E socket, a round recessed face with exactly TWO round holes side by side and a small round earth pin above them; no slot, no third hole, not a British or American socket. Two small opal-glass globe pendant lamps with brass fittings hang above the island. Warm oak parquet floor in long straight planks, a plain skirting board. On the island worktop, only two objects: a cream stoneware jug with a few olive branches and a small glass carafe of water. No food anywhere.
Soft warm daylight from an off-frame source on the left, soft shadows of the stools on the parquet. The black legs and the brown wooden seats stand out clearly against the white plaster of the island."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical backless bar stools standing side by side in front of the kitchen island, about one stool-width apart, both in a slight three-quarter view, turned a little to the left.
- Both stools fully visible from the top of the seat down to the four feet, nothing cropped. Together they fill about 60% of the image width and about 60% of its height, centered.
- Camera a little above seat height, facing the island, 40 mm lens, f/5.6. The top edge of the island worktop sits about one third down from the top of the image. The parquet fills the lower quarter.
- The seats are about 27 cm below the island worktop, like real bar stools at a 98 cm island: the worktop is clearly higher than the seats.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical backless bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 45 degrees, seen by one of its corners: one leg points toward the camera, we see two sides of the frame with their staggered rungs.
  - RIGHT stool: one side of the frame almost facing the camera, turned about 10 degrees to the left.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the round top of each seat is visible as an ellipse. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE backless bar stool on a seamless pure white background, no props.
- FRONTAL: one side of the square frame faces the camera squarely, so the full width of the round seat and the two front legs with their front rungs read clearly; the back legs are seen between and behind them.
- SMALL in the frame: about 40% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the seat at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-bois'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the stool's round seat. Look at its surface: a rustic vintage wood-grain decor, warm medium brown with amber-honey highlights and darker, almost black, distressed patches and streaks, fine grain lines, and an edge band of the same decor with fine horizontal grain. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this seat surface alone.

COMPOSITION
- The wooden surface fills almost the whole frame. No legs, no metal, no background, no object.
- The top of the round seat fills the upper two thirds. Its curved front edge crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; below that edge, the edge band of the seat in the same decor turns away into soft shadow; the very bottom corner fades into a soft neutral shadow.
- Macro lens, shallow depth of field: the edge and the grain near it are sharp, the far part of the seat top melts into blur. Soft directional light from the upper left, raking across the grain.

THE MATERIAL
- Printed wood-grain decor panel, matte, with fine embossed grain you can feel: NOT glossy, NOT varnished, NOT light oak, NOT grey, NOT orange. Exact colors of the customer photos: warm medium brown, amber-honey highlights, dark distressed patches and fine scratches like weathered reclaimed wood.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE backless bar stool in PURE SIDE ELEVATION, seen exactly from one side at 90 degrees: one side of the square frame is perfectly parallel to the image, the two legs of that side cover the two legs behind them.
- In this side view: the round seat seen exactly edge-on as a thin flat slab, the black frame under it, the two splayed square legs, the two rungs of this side, and the ends of the other rungs seen end-on.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the round wooden seat.

COMPOSITION
- Seamless pure white background. Close crop: the round seat, its edge band, the black frame under it and the top third of the four square legs with the screw heads, down to just above the upper rungs at the bottom edge.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- The seat top seen as a wide ellipse, its back edge about 15% from the top; its front edge about 45% from the top.
- Frontal, turned very slightly to the left; camera above the seat, looking down at about 30 degrees. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the distressed wood-grain decor, the square-cut edge band and the matte black steel.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE backless bar stool seen FROM THE FRONT BY ONE OF ITS CORNERS, perfectly symmetrical: the stool is turned exactly 45 degrees, one leg points straight at the camera in the center, the two side legs are at equal distance left and right, the fourth leg is hidden behind the front one. We see two sides of the frame equally, with their staggered rungs.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-vue-plongeante'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE backless bar stool seen from the FRONT and SLIGHTLY FROM ABOVE: the camera stands about 50 cm above the seat and about 1.5 m in front of the stool, looking down at about 25 degrees. The whole round top of the seat is visible as a wide ellipse with its distressed wood-grain decor.
- One side of the square frame faces the camera squarely: the two front legs stand in front, the two back legs are seen between them, a little higher in the image and a little closer together.
- Each side of the frame has exactly TWO rungs, an upper one and a lower one, no more. Between the front legs we see the two front rungs; just above each of them, between the back legs, the matching back rung. The side rungs run from front to back and are seen foreshortened, a little lower than the front rungs (staggered).
- Centered, fully visible from the seat to the four feet, filling about 75% of the image height.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['10-gros-plan-repose-pieds'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the LOWER PART of the bar stool: the legs, the two levels of footrest rungs and the feet.

COMPOSITION
- Close crop, three-quarter view from the right: the stool is turned about 35 degrees to the right, we see one side and the front of the frame.
- The stool is BIG and cut by the frame: the top of the image cuts the legs just above the upper rungs (no seat visible); the left legs go out of frame on the LEFT edge. The right leg is fully visible down to its foot, with white space on the right.
- Visible: the square matte black legs, the round rungs on two levels with their staggered heights and the small screw heads at each joint, the small black plastic caps under the feet resting on the white floor.
- Camera at the height of the lower rungs, level. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp edges on the square tubes and the satin black finish.

{PRODUIT}

{REGLES}"""
T['11-trois-quarts-avant'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE backless bar stool in THREE-QUARTER FRONT view: turned about 20 degrees to the LEFT, so we see one side of the frame broadly and the next side, on the right, narrowly.
- Slightly right of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down, so the round top of the seat reads as a thin ellipse.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['12-fond-avis'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1. It will be the background of a customer review card placed in the CENTER afterwards, so the center must stay calm and empty.

COMPOSITION
- Exactly TWO identical backless bar stools in front of the kitchen island, FAR APART: one near the LEFT edge, one near the RIGHT edge, both fully visible, nothing cropped.
- Each stool turned about 30 degrees toward the center.
- The CENTER of the image, about 40% of the width, shows only the plain white plaster front of the island, its walnut worktop and the green zellige wall behind: no stool and no object there. The two objects on the worktop stand at its far left and far right ends.
- Camera a little above seat height, facing the island, 35 mm lens, f/5.6. Top edge of the island worktop about one third from the top. Parquet in the lower quarter.
- The seats are about 27 cm below the island worktop.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
