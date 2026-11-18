# Écrit les prompts du carrousel v2 du tabouret de bar rond en bois d'acacia, sans dossier, assise fixe à 75 cm,
# lot de 2 (Temu 604085990334732), décor D23.
# Copie du kit du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py) : même structure de prompts,
# seuls le bloc produit (PRODUIT, FINI ; pas de DOS), la matière de l'image 4, le décor et les références changent.
# Cas particuliers du brief (17-11), appliqués comme sur l'industriel noir et bois (../../tabouret-industriel-noir-bois-sans-dossier-v2/)
# et le métal noir empilable (../../tabouret-metal-noir-empilable-76-cm-lot-4-v2/), les deux autres tabourets sans dossier à quatre pieds :
# - pas de photo client utilisable (les 5 photos d'avis montrent une assise fendue et un pied fissuré, et viennent d'autres fiches) :
#   les trois références sont des photos du fournisseur (galerie/01, 04 et 06) ;
# - sans dossier : l'image 7 devient un gros plan de l'assise ;
# - pas de vue de dos réelle (ni client ni fournisseur), et ce piètement carré est le même sur ses quatre faces : les images 9 et 10
#   deviennent deux autres positions vues sur les vraies photos (9 = face légèrement plongeante sur le dessus de l'assise, angle de
#   galerie/04 et 05 ; 10 = gros plan des pieds et des deux niveaux de traverses, de trois-quarts, coupé à gauche, angle de galerie/06) ;
# - de face strict, ce piètement carré serait presque identique au profil : l'image 8 le montre de face « par un pied » (tourné de 45°) ;
# - hauteur fixe : voir guide_hauteurs.py.
# D23 a un îlot (« a wooden island ») : composition du gabarit. Îlot décrit à 104 cm pour une assise à 75 cm (29 cm d'écart).
# Pour que l'acacia miel ressorte, l'îlot est en bois foncé, du brun des poutres.
# Image 1 refaite (2e essai) : au 1er essai, la prise avait un point entre les trous et des marques en haut et en bas (type allemand) :
# une ligne de composition décrit la prise française, comme pour le fond de l'image 12 du métal noir.
# Image 10 refaite (2e essai) : au 1er, le pied avant gauche restait entier à 14 px du bord (pas de coupe à gauche).
# Image 12-situation refaite (2e essai) : au 1er, prise floue à trois points alignés, pas lisible comme française ;
# le 2e tabouret était sorti dans la pièce. Ligne de prise française et 2e tabouret contre l'îlot ajoutés.
# Image 12 = « situation » (décision du coordinateur, 18-11 : le seul avis possible ne se coupe pas sans retirer sa réserve sur les vis).
# Lancer « python3 ecrire_prompts.py --situation » : il écrit aussi 12-situation.txt. Le prompt 12-fond-avis.txt reste écrit mais ne sert pas.
import sys
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference; ignore everything around the stool in them. "
        "Photo 1 = exact shape of the bar stool from the supplier, almost frontal view: the round seat, the small apron under it, "
        "the four splayed square legs and the two levels of staggered stretchers. "
        "Photo 2 = supplier close-up of the round seat seen from above: the TRUE color of the acacia, its glued strips, its grain "
        "and its rounded edge. Photo 3 = supplier close-up of the lower part: the square legs, the staggered stretchers and the "
        "small silver bolt heads.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- BACKLESS bar stool made entirely of solid ACACIA WOOD: NO backrest, NO armrests, NO cushion, NO metal frame, NO gas lift, NO swivel, NO central column, NO footrest ring;
- the seat is a flat ROUND top, 30 cm across and about 2.5 cm thick, made of several glued strips of acacia (fine joint lines, a few short finger joints), with a softly rounded edge all around;
- just under the seat, a small square apron of four narrow wooden rails, set well back from the edge of the seat;
- FOUR straight legs of square-section acacia, fixed on the outside of the corners of the apron and clearly splayed outward toward the floor, so the feet stand wider apart (34 x 34 cm) than the seat; square-cut feet resting flat on the floor, no caps;
- square-section wooden stretchers, thinner than the legs, on all four sides and on TWO levels used as footrests: an upper level a little above mid-height, and a lower level low, about 15 to 20 cm from the floor. On each level the front and back stretchers sit slightly LOWER than the side stretchers (staggered), so they never meet at the same point. The upper stretchers are shorter than the lower ones because the legs splay;
- small round silver-grey bolt heads on the outer faces of the legs, where the stretchers and the apron are fixed;
- warm honey to medium-brown acacia with darker brown streaks and a lively visible grain, the same oiled wood everywhere, like photos 1 and 2: not light pine, not grey, not orange, not dark walnut, not painted, not varnished glossy.
The seat top is 75 cm from the floor. No label, no tag, no logo, no metal except the small bolt heads, nothing that is not in the photos."""
FINI = ("Real photograph look: solid oiled acacia with a natural lively grain, darker streaks and the soft satin sheen of oil, "
        "crisp square edges on the legs and stretchers. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE KITCHEN (decor D23, "Poutres et blanc chaulé")
Whitewashed kitchen under exposed dark wooden ceiling beams, white cabinets, a wooden island, two woven fibre pendants, terracotta floor tiles, Mediterranean warm light.
In front: a solid wooden kitchen island, its front facing the camera made of dark-stained oak planks, the same dark brown as the ceiling beams, topped with a thick dark oak worktop, about 104 cm high (a raised bar-height island), with a small overhang on the side facing the camera. Behind it, along the back wall: plain white cabinets with simple flat doors and small dark iron knobs, a pale limestone back worktop, and a whitewashed lime-plaster wall with a soft, slightly uneven texture; on the back worktop, only a wooden cutting board leaning against the wall and a short stack of cream ceramic bowls. Above, a low whitewashed ceiling crossed by exposed dark wooden beams. Two woven natural-fibre pendant lamps hang above the island. One white French wall socket (round, with two round holes, European style) on the whitewashed wall just above the back worktop: a French type E socket, a round recessed face with exactly TWO round holes side by side and a small round earth pin above them; no slot, no third hole, not a German, British or American socket. Square terracotta floor tiles, warm reddish-orange with thin pale joints, a plain white skirting board. On the island worktop, only two objects: a white ceramic jug with a few olive branches and a small glass carafe of water. No food anywhere: no fruit, no bread, no bowl of food.
Warm Mediterranean daylight from an off-frame source on the left, soft shadows of the stools on the terracotta floor. The honey acacia stools stand out clearly against the dark wood front of the island."""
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
- Camera a little above seat height, facing the island, 40 mm lens, f/5.6. The top edge of the island worktop sits about one third down from the top of the image; the two woven pendants and the dark ceiling beams show at the top. The terracotta floor fills the lower quarter.
- The seats are about 29 cm below the island worktop, like real bar stools at a 104 cm bar-height island: the worktop is clearly higher than the seats.
- The wall socket on the back wall is FRENCH: a square white plate with a round recessed face, exactly two round holes side by side and ONE small round earth pin sticking out ABOVE them, and nothing else: no dot or pin between the holes, no pin below the holes, no metal clips at the top, bottom or sides (that would be a German socket).

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical backless bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 45 degrees, seen by one of its corners: one leg points toward the camera, we see two sides of the frame with their staggered stretchers on two levels.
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
- FRONTAL: one side of the square frame faces the camera squarely, so the full width of the round seat and the two front legs with their two front stretchers read clearly; the back legs are seen between and behind them.
- SMALL in the frame: about 40% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the seat at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-bois'] = """Use the 2 attached photos ONLY as material reference: supplier photos of the stool's round acacia seat (photo 1: the whole seat from above, photo 2: closer, its grain and its rounded edge). Look at its surface: solid acacia made of glued strips, warm honey to medium brown with darker brown streaks, a lively grain, fine joint lines, a short finger joint, a softly rounded edge. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this wooden seat surface alone.

COMPOSITION
- The wooden surface fills almost the whole frame. No legs, no background, no object.
- The top of the round seat fills the upper two thirds, with the grain and one fine joint line between two strips running across it. Its curved, softly rounded front edge crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; below that edge, the rounded edge turns away into soft shadow; the very bottom corner fades into a soft neutral shadow.
- Macro lens, shallow depth of field: the edge and the grain near it are sharp, the far part of the seat top melts into blur. Soft directional light from the upper left, raking across the grain.

THE MATERIAL
- Solid oiled acacia, satin: NOT glossy varnish, NOT painted, NOT printed decor, NOT light pine, NOT grey, NOT orange. Exact colors of the photos: warm honey to medium brown, darker brown streaks, a few amber highlights, fine open grain you can feel.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE backless bar stool in PURE SIDE ELEVATION, seen exactly from one side at 90 degrees: one side of the square frame is perfectly parallel to the image, the two legs of that side cover the two legs behind them.
- In this side view: the round seat seen exactly edge-on as a thin flat slab with its rounded edge, the apron rail just under it, the two splayed square legs of this side and its two stretchers, an upper one and a lower one.
- The front and back stretchers run straight away from the camera, so they are HIDDEN behind the legs: nothing sticks out on the outer side of the legs, no stretcher end, no stub. The outer edges of the two legs are clean straight lines from the seat down to the feet.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the round acacia seat.

COMPOSITION
- Seamless pure white background. Close crop: the round seat with its rounded edge, the apron under it and the top third of the four square legs with their bolt heads, down to just above the upper stretchers at the bottom edge.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- The seat top seen as a wide ellipse, its back edge about 15% from the top; its front edge about 45% from the top.
- Frontal, turned very slightly to the left; camera above the seat, looking down at about 30 degrees. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the acacia grain, the glued strips, the rounded edge and the square-cut legs.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE backless bar stool seen FROM THE FRONT BY ONE OF ITS CORNERS, perfectly symmetrical: the stool is turned exactly 45 degrees, one leg points straight at the camera in the center, the two side legs are at equal distance left and right, the fourth leg is hidden behind the front one. We see two sides of the frame equally, with their staggered stretchers on two levels.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-vue-plongeante'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE backless bar stool seen from the FRONT and SLIGHTLY FROM ABOVE: the camera stands about 50 cm above the seat and about 1.5 m in front of the stool, looking down at about 25 degrees. The whole round top of the seat is visible as a wide ellipse, with its glued strips and its grain.
- One side of the square frame faces the camera squarely: the two front legs stand in front, the two back legs are seen between them, a little higher in the image and a little closer together.
- Each side of the frame has exactly TWO stretchers, an upper one and a lower one, no more. Between the two front legs we see the two front stretchers; between the back legs, a little higher in the image, the matching back stretchers. The side stretchers run from front to back, foreshortened, slightly higher than the front and back ones (staggered).
- Centered, fully visible from the seat to the four feet, filling about 75% of the image height.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['10-gros-plan-repose-pieds'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the LOWER PART of the bar stool: the legs, the two levels of footrest stretchers and the feet, like photo 3.

COMPOSITION
- Close crop, three-quarter view from the right: the stool is turned about 35 degrees to the right, we see one side and the front of the frame.
- The stool is BIG and cut by the frame: the top of the image cuts the legs just above the upper stretchers (no seat visible). The LEFT edge of the image cuts straight through the front-left leg: about half of that leg, and the ends of the stretchers that join it, are OUTSIDE the frame on the left. The right leg is fully visible down to its foot, with white space on the right.
- Visible: the square acacia legs with their grain, the square stretchers on two levels with their staggered heights, the small silver bolt heads on the outer faces of the legs, the square-cut feet resting on the white floor.
- Camera at the height of the lower stretchers, looking very slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp square edges and oiled wood grain.

{PRODUIT}

{REGLES}"""
T['11-trois-quarts-avant'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE backless bar stool in THREE-QUARTER FRONT view, the MIRROR of photo 1: in photo 1 the narrow side of the frame is seen on the LEFT; here it must be on the RIGHT.
- The stool is turned about 30 degrees to the LEFT: its front face is seen broadly, and its right side narrowly on the right.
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
- The CENTER of the image, about 40% of the width, shows only the plain dark wood front of the island, its worktop and the whitewashed wall and white cabinets behind: no stool and no object there. The two objects on the worktop stand at its far left and far right ends.
- Camera a little above seat height, facing the island, 35 mm lens, f/5.6. Top edge of the island worktop about one third from the top. Terracotta floor in the lower quarter.
- The seats are about 29 cm below the island worktop.
- The wall socket is FRENCH: a round white face with exactly two round holes side by side and ONE small round earth pin ABOVE them, and nothing else: no pin below the holes, no metal clips on the sides (that would be a German socket).

{DECOR}

{PRODUIT}

{DEHORS}"""
if '--situation' in sys.argv:
    # Image 12 de secours (brief § 3) : pas de carte, une 2e photo en situation sans aucun texte, mêmes décor et produit que l'image 1.
    T['12-situation'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, the second lifestyle image of an e-commerce product page. Same kitchen and same stools as the first image, another framing.

COMPOSITION
- ONE backless bar stool in a three-quarter view, standing close to the kitchen island, its seat just under the overhang of the worktop; a second identical stool further along the SAME island, also against it, smaller in the image. Both fully visible from the seat down to the feet, nothing cropped.
- The front stool fills about 40% of the image width and about 65% of its height, slightly left of center.
- Camera a little above seat height, at an angle of about 30 degrees to the island, 35 mm lens, f/4: the front stool is sharp, the end of the island blurs softly.
- The seats are about 29 cm below the island worktop.
- The wall socket on the back wall is FRENCH and in focus enough to read: a square white plate with a round recessed face, exactly two round holes side by side and ONE small round metal earth pin sticking out ABOVE them, and nothing else: no dot or pin between the holes, no pin below the holes, no metal clips at the top, bottom or sides (that would be a German socket).

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
