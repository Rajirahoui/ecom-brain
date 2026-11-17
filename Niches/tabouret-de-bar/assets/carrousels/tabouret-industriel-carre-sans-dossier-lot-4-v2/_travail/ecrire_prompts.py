# Écrit les prompts du carrousel v2 du tabouret de bar industriel carré, sans dossier, assise fixe à 72 cm, lot de 4
# (Temu 603562541170348, coloris unique « Couleur » = brun rustique et noir), décor D21.
# Copie du kit du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py) : même structure de prompts,
# seuls le bloc produit (PRODUIT, FINI ; pas de DOS), la matière de l'image 4, le décor et les références changent.
# Cas particuliers du brief (17-11) appliqués ici, comme pour l'industriel noir et bois et le métal noir empilable
# (../../tabouret-industriel-noir-bois-sans-dossier-v2/, ../../tabouret-metal-noir-empilable-76-cm-lot-4-v2/) :
# - sans dossier : l'image 7 devient un gros plan de l'assise ;
# - pas de vue de dos réelle (ni client ni fournisseur), et ce piètement carré est le même sur ses quatre faces : les images 9 et 10
#   deviennent deux autres positions vues sur les vraies photos (9 = trois-quarts plongeant, côté étroit à GAUCHE, angle de la photo
#   du client refs/2 ; 10 = gros plan des pieds et du cadre repose-pieds, coupé à gauche, détail de galerie/03) ;
#   l'image 11 garde le sens de la photo 1 (côté étroit à DROITE) : les deux trois-quarts ne se répètent pas ;
# - de face strict, ce piètement carré serait identique au profil : l'image 8 le montre de face « par un pied » (tourné de 45°) ;
# - lot de 4 : l'image 1 montre quand même deux tabourets (gabarit) ;
# - cotes : la base de l'image 3 est un trois-quarts vu un peu d'en haut, comme la planche du fournisseur (galerie/02), pour que les
#   deux côtés de 30 cm de l'assise se lisent ; de face, la profondeur ne se lirait pas.
# D21 a un îlot : composition du gabarit, îlot rehaussé à 100 cm pour une assise à 72 cm (28 cm d'écart).
# Refaite (2e essai) : 08, sortie au 1er essai vue d'en haut (dessus de l'assise visible), trop proche de la 09 : la caméra est
# maintenant exigée exactement à hauteur du dessus de l'assise, assise vue par la tranche.
# Leçons reprises du lot : prise française décrite en détail (broche de terre en haut, ni broche en bas ni griffes : pas allemande),
# barreaux avant et arrière cachés derrière les pieds au profil, trois-quarts de 9 et 11 en miroir.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference; ignore everything around the stools in them (walls, wood panels, tiles, "
        "floors, sockets, furniture, other stools). Photo 1 = supplier photo of four identical stools from this set: the exact shape of "
        "ONE stool, three-quarter view from slightly above. Photo 2 = real customer photo of the same stool, seen from above: the TRUE "
        "color of the wood-grain seat and of the black frame. Photo 3 = real customer photo of three of these stools in a row: the seat "
        "edge, the frame seen from the side and the staggered footrest bars. The two customer photos are taken from above with a "
        "wide-angle phone lens, so the legs seem to narrow toward the floor: in reality they are straight, vertical and parallel.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- BACKLESS industrial bar stool: NO backrest, NO armrests, NO cushion, NO gas lift, NO lever, NO swivel, NO central column;
- the seat is a flat SQUARE board, 30 x 30 cm and about 2 cm thick, with slightly rounded corners and a straight square-cut edge, overhanging the metal frame by about 1 cm on every side. Rustic vintage wood-grain decor, like photos 1 and 2: a warm medium brown with darker smoky brown-grey distressed patches and fine dark grain lines; the edge band is a slightly lighter tan brown with fine horizontal grain lines. Matte, not glossy, not light oak, not grey, not orange, not red;
- just under the seat, a square apron frame of flat black steel bars, about 3 cm deep, joining the tops of the four legs, with a small round black bolt head on the legs at that level;
- FOUR STRAIGHT VERTICAL legs in slim square-section matte black steel tube, parallel, NOT splayed, NOT tapered: each foot stands exactly under a corner of the seat;
- ONE footrest bar on each of the four sides, in flat rectangular black steel tube, forming a square frame about 23 cm above the floor. On each leg, the two bars that meet it sit at slightly different heights (staggered by about one bar height), so they never meet at the same point; a small round bolt head where each bar meets a leg;
- plain square leg ends resting flat on the floor.
The seat top is 72 cm from the floor. No label, no tag, no logo, no chrome, no wood on the legs, nothing that is not in the photos."""
FINI = ("Real photograph look: true printed wood-grain decor with fine grain and soft distressed patina, matte black powder-coated "
        "steel with a soft satin sheen and crisp square edges. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
PRISE = ("The wall socket on the backsplash is FRENCH: a round white face with exactly two round holes side by side and ONE small "
         "round earth pin ABOVE them, and nothing else: no pin below the holes, no metal clips on the sides (that would be a German socket).")
DECOR = """THE KITCHEN (decor D21, "Vert forêt laqué")
A warm, lived-in kitchen. In front: a kitchen island whose front, facing the camera, is clad in light natural oak vertical slats (narrow slats with thin dark gaps), topped with a pale warm-beige stone worktop about 4 cm thick, about 100 cm high (a raised bar-height island), with a small overhang on the side facing the camera. Behind it, along the back wall: deep forest-green lacquered cabinets with a soft satin sheen and slim brass handles, low cabinets and tall cabinets, a pale stone back worktop and a light marble backsplash with soft grey veins; on the backsplash, one short open oak shelf holding a few cream stoneware bowls. One white French wall socket (round, with two round holes, European style) on the marble backsplash just above the back worktop: a French type E socket, a round recessed face with exactly TWO round holes side by side and ONE small round earth pin above them; no pin below, no side clips, no slot, no third hole: not a German, British or American socket. Two warm brass cone pendant lamps hang above the island. Warm oak floor in wide straight planks, a plain skirting board. On the island worktop, only two objects: a white ceramic vase with a few white tulips and a small brass candle holder with a cream candle. No food anywhere: no fruit, no bread, no bowl of food.
Soft warm evening light, low and golden, from an off-frame source on the left, soft shadows of the stools on the oak floor. The black legs and the brown wooden seats stand out clearly against the light oak slats of the island."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical backless bar stools standing side by side in front of the kitchen island, about one stool-width apart, both in a slight three-quarter view, turned a little to the left. Only these two stools in the whole image.
- Both stools fully visible from the top of the seat down to the four feet, nothing cropped. Together they fill about 60% of the image width and about 60% of its height, centered.
- Camera a little above seat height, facing the island, 40 mm lens, f/5.6. The top edge of the island worktop sits about one third down from the top of the image. The oak floor fills the lower quarter.
- The seats are about 28 cm below the island worktop, like real bar stools at a 100 cm bar-height island: the worktop is clearly higher than the seats.
- {PRISE}

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical backless bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 45 degrees, seen by one of its corners: one leg points toward the camera, we see two sides of the frame with their staggered footrest bars.
  - RIGHT stool: one side of the frame almost facing the camera, turned about 10 degrees to the left.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the square wood-grain top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE backless bar stool on a seamless pure white background, no props.
- Three-quarter view, like a classic dimensions drawing: the stool is turned about 30 degrees, so we see two sides of the frame, one broadly and one narrowly; the leg closest to the camera stands a little left of the stool's center.
- Camera a little above the seat, looking down about 15 degrees, so the square top of the seat reads as a flat parallelogram whose four corners and edges are all clearly visible; the legs stay vertical.
- SMALL in the frame: about 40% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the seat at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white bands on the left and on the right.
- 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-bois'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the stool's square seat (photo 1: the whole stool seen from above, photo 2: the seat alone). Look at its surface: a rustic vintage wood-grain decor, warm medium brown with darker smoky brown-grey distressed patches and fine dark grain lines, and a straight edge band of a slightly lighter tan brown with fine horizontal grain lines. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this seat surface alone.

COMPOSITION
- The wooden surface fills almost the whole frame. No legs, no metal, no background, no object.
- The flat top of the square seat fills the upper two thirds. One slightly rounded corner of the seat and its straight front edge cross the frame diagonally, from the lower left to the right edge, about one third from the bottom; below that edge, the edge band in the same decor turns away into soft shadow; the very bottom corner fades into a soft neutral shadow.
- Macro lens, shallow depth of field: the edge and the grain near it are sharp, the far part of the seat top melts into blur. Soft directional light from the upper left, raking across the grain.

THE MATERIAL
- Printed wood-grain decor panel, matte, with fine embossed grain you can feel: NOT glossy, NOT varnished, NOT light oak, NOT grey, NOT orange, NOT red. Exact colors of the customer photos: warm medium brown, darker smoky distressed patches and fine dark grain lines, like weathered reclaimed wood.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE backless bar stool in PURE SIDE ELEVATION, seen exactly from one side at 90 degrees: one side of the square frame is perfectly parallel to the image, the two legs of that side cover the two legs behind them.
- In this side view: the square seat seen exactly edge-on as a thin flat slab with its small overhang, the black apron bar just under it, the two straight vertical legs and the one footrest bar of this side between them.
- The front and back footrest bars run straight away from the camera, so they are HIDDEN behind the legs: nothing sticks out on the outer side of the legs, no bar end, no stub. The outer edges of the two legs are clean straight vertical lines from the seat down to the floor.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the square wooden seat.

COMPOSITION
- Seamless pure white background. Close crop: the square seat with its wood-grain top and its edge band, the black apron frame under it with the small bolt heads, and the tops of the four square legs, down to about the upper third of the legs at the bottom edge.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- The seat top seen in perspective, its back edge about 15% from the top; its front edge about 45% from the top.
- One side facing the camera, turned very slightly to the left; camera above the seat, looking down at about 30 degrees. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the distressed wood-grain decor, the slightly rounded corners, the square-cut edge band and the matte black steel.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE backless bar stool seen FROM THE FRONT BY ONE OF ITS CORNERS, perfectly symmetrical: the stool is turned exactly 45 degrees, one leg points straight at the camera in the center, the two side legs are at equal distance left and right, the fourth leg is hidden behind the front one. We see two sides of the frame equally, with their staggered footrest bars.
- Centered, fully visible, filling about 75% of the image height.
- Camera EXACTLY at the height of the seat top, perfectly level, NOT from above: the top surface of the seat is NOT visible at all, the square seat is seen exactly edge-on as a thin flat band with its two edge faces meeting at the front corner. The footrest bars are seen from their own height, almost as straight lines.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-vue-plongeante'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE backless bar stool in THREE-QUARTER view FROM ABOVE, the same angle as photo 2 and the MIRROR of photo 1: the NARROW side of the frame is on the LEFT and the broad side on the RIGHT; the leg closest to the camera stands left of the stool's center.
- The camera stands about 50 cm above the seat and about 1.5 m away, looking down at about 30 degrees: the whole square top of the seat is visible with its wood-grain decor and its four slightly rounded corners.
- Each side of the frame has exactly ONE footrest bar, no more; the bars of neighbouring sides are staggered. The four legs stay straight and parallel.
- Centered, fully visible from the seat to the four feet, filling about 75% of the image height.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['10-gros-plan-repose-pieds'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the LOWER PART of the bar stool: the legs, the square footrest frame and the feet.

COMPOSITION
- Close crop, three-quarter view from the right: the stool is turned about 35 degrees to the right, we see one side and the front of the frame.
- The stool is BIG and cut by the frame: the top of the image cuts the legs about 15 cm above the footrest bars (no seat visible); the left legs go out of frame on the LEFT edge. The right leg is fully visible down to its foot, with white space on the right.
- Visible: the straight square matte black legs, the flat rectangular footrest bars at their staggered heights with the small round bolt heads at each joint, the plain square leg ends resting on the white floor.
- Camera at the height of the footrest bars, level. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp square edges and satin black finish.

{PRODUIT}

{REGLES}"""
T['11-trois-quarts-avant'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE backless bar stool in THREE-QUARTER FRONT view, the same direction as the front stools of photo 1: turned about 30 degrees to the LEFT, its front face seen broadly on the LEFT part of the stool and its right side seen narrowly on the RIGHT part. The leg closest to the camera is the front-RIGHT leg, standing right of the stool's center.
- Slightly right of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down, so the square top of the seat reads as a thin band.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['12-fond-avis'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1. It will be the background of a customer review card placed in the CENTER afterwards, so the center must stay calm and empty.

COMPOSITION
- Exactly TWO identical backless bar stools in front of the kitchen island, FAR APART: one near the LEFT edge, one near the RIGHT edge, both fully visible, nothing cropped.
- Each stool turned about 30 degrees toward the center.
- The CENTER of the image, about 40% of the width, shows only the light oak slatted front of the island, its pale stone worktop and the green cabinets behind: no stool and no object there. The two objects on the worktop stand at its far left and far right ends.
- Camera a little above seat height, facing the island, 35 mm lens, f/5.6. Top edge of the island worktop about one third from the top. Oak floor in the lower quarter.
- The seats are about 28 cm below the island worktop.
- {PRISE}

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
