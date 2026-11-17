# Écrit les prompts du carrousel v2 du tabouret de bar industriel empilable en métal noir, sans dossier, assise fixe à 76 cm,
# lot de 4 (Temu 603976200220155), décor D16.
# Copie du kit du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py) : même structure de prompts,
# seuls le bloc produit (PRODUIT, FINI ; pas de DOS), la matière de l'image 4, le décor et les références changent.
# Cas particuliers du brief (17-11) appliqués ici, comme pour l'industriel noir et bois (../../tabouret-industriel-noir-bois-sans-dossier-v2/) :
# - sans dossier : l'image 7 devient un gros plan de l'assise ;
# - pas de vue de dos réelle (ni client ni fournisseur), et ce piètement carré est le même sur ses quatre faces : les images 9 et 10
#   deviennent deux autres positions vues sur les vraies photos (9 = trois-quarts plongeant tourné à droite, angle de galerie/01 et de
#   l'avis n° 5 ; 10 = gros plan des pieds, des barreaux et des patins, coupé à gauche, angle de galerie/03 et detail/03) ;
# - de face strict, ce piètement carré serait identique au profil : l'image 8 le montre de face « par un pied » (tourné de 45°) ;
# - lot de 4 : l'image 1 montre quand même deux tabourets (gabarit).
# Refaites (2e essai) : 11, sortie au 1er essai dans le même sens que la 9 (côté étroit à gauche, comme la photo 1) : le prompt
# demande maintenant le miroir de la photo 1 ; 06, au 1er essai des bouts de barreaux dépassaient à l'extérieur des pieds ;
# 12 (fond), au 1er essai la prise avait une broche de terre en haut ET en bas et des griffes sur les côtés (allemande) :
# une ligne de composition précise la prise française.
# D16 a un îlot : composition du gabarit, îlot rehaussé à 104 cm pour une assise à 76 cm (28 cm d'écart).
# Décor D16 de la bibliothèque : le bol de pommes rouges est retiré (aucune nourriture), remplacé par une cruche à branches et une carafe d'eau.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference; ignore everything around the stool in them (walls, wallpaper, floors, "
        "rugs, furniture, other stools). Photo 1 = exact shape of the bar stool from the supplier, three-quarter view from slightly above. "
        "Photo 2 = real customer photo of the same stool: its TRUE glossy black color and reflections, the square seat with its handle slot, "
        "the splayed legs and the rungs. Photo 3 = real customer close-up of one corner of the seat: the rolled edge, the short skirt, "
        "the folded leg fixed outside the corner, the gloss of the black paint.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- BACKLESS stackable industrial bar stool made entirely of GLOSSY BLACK painted steel: NO backrest, NO armrests, NO cushion, NO wood, NO chrome, NO swivel, NO central column, NO gas lift;
- the seat is a flat SQUARE pressed-steel top, 31 x 31 cm, with softly rounded corners, a rolled rounded edge all around, a thin recessed line running parallel to the edge just inside it, and a short vertical skirt about 4 cm deep under the edge. One small rounded-rectangle HANDLE SLOT is cut through the seat, in the middle, a little toward the back edge;
- FOUR straight legs made of folded steel sheet, tapered, with a crisp vertical crease along the outer corner, fixed on the outside of the four corners of the skirt and clearly splayed outward toward the floor, so the feet stand wider apart (43 x 43 cm) than the seat;
- a thin X brace of two slim rods crossing just under the seat, barely visible;
- ONE slim round black steel rung on each of the four sides, used as footrests about 31 cm from the floor; the rungs of two neighbouring sides sit at slightly different heights (staggered), so they never meet at the same point;
- a small round stamped hole near the bottom of each leg, and a small black plastic cap under each foot.
The seat top is 76 cm from the floor. No label, no tag, no logo, no other color, nothing that is not in the photos."""
FINI = ("Real photograph look: deep glossy black painted steel with crisp specular highlights and soft reflections of white light only "
        "(never a window or an exterior reflected), the fine texture of real paint, crisp folded edges. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE KITCHEN (decor D16, "Îlot bleu ciel cannelé et marbre")
A bright, lived-in kitchen. In front: a kitchen island whose front, facing the camera, is clad in pale sky-blue fluted panels (narrow vertical rounded flutes, matte paint), topped with a white marble worktop with soft grey veins, about 104 cm high (a raised bar-height island), with a small overhang on the side facing the camera. Behind it, along the back wall: cream shaker cabinets with framed doors and slim brass knobs, a white marble back worktop and a white marble backsplash with soft grey veins; on the back worktop, only a wooden cutting board leaning against the backsplash; one small brass wall sconce. One white French wall socket (round, with two round holes, European style) on the marble backsplash just above the back worktop: a French type E socket, a round recessed face with exactly TWO round holes side by side and a small round earth pin above them; no slot, no third hole, not a German, British or American socket. Two small cream ceramic dome pendant lamps with brass fittings hang above the island. Honey oak floor in wide straight planks, a plain cream skirting board. On the island worktop, only two objects: a white ceramic jug with a few green eucalyptus branches and a small glass carafe of water. No food anywhere: no fruit, no apples, no bowl.
Soft daylight from an off-frame source on the left, soft shadows of the stools on the oak floor. The glossy black stools stand out clearly against the pale blue fluted island."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere, not even in the glossy black metal.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical backless bar stools standing side by side in front of the kitchen island, about one stool-width apart, both in a slight three-quarter view, turned a little to the left. They stand on the floor, NOT stacked.
- Both stools fully visible from the top of the seat down to the four feet, nothing cropped. Together they fill about 60% of the image width and about 60% of its height, centered.
- Camera a little above seat height, facing the island, 40 mm lens, f/5.6. The top edge of the island worktop sits about one third down from the top of the image. The oak floor fills the lower quarter.
- The seats are about 28 cm below the island worktop, like real bar stools at a 104 cm bar-height island: the worktop is clearly higher than the seats.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical backless bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap, NOT stacked:
  - LEFT stool: turned about 45 degrees, seen by one of its corners: one leg points toward the camera, we see two sides of the frame with their staggered rungs.
  - RIGHT stool: one side of the frame almost facing the camera, turned about 10 degrees to the left.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the square top of each seat and its handle slot are visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE backless bar stool on a seamless pure white background, no props.
- FRONTAL: one side of the square frame faces the camera squarely, so the full width of the seat and the two front legs with the front rung read clearly; the back legs are seen between and behind them.
- SMALL in the frame: about 40% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the seat at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-metal'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the stool (photo 1: whole stools, photo 2: close-up of one corner of the seat). Look at its material: deep glossy black painted steel, a pressed square seat with a rolled rounded edge and a short skirt, crisp white highlights along the curves. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this metal surface alone.

COMPOSITION
- The glossy black steel fills almost the whole frame. No legs, no background, no object.
- The flat top of the seat fills the upper two thirds, with a thin recessed line running parallel to its edge. The rolled rounded edge of the seat crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom, catching a long crisp white highlight; below the edge, the short vertical skirt turns away into soft shadow; the very bottom corner fades into a soft neutral shadow.
- Macro lens, shallow depth of field: the rolled edge and its highlight are sharp, the far part of the seat top melts into blur. Soft studio light from the upper left; the reflections show only soft white light.

THE MATERIAL
- Glossy black painted steel, smooth, with the very fine orange-peel texture of real baked paint visible up close: NOT matte, NOT grey, NOT chrome, NOT brushed, NO rust, NO scratch, NO dent.
- Reflections: only soft white studio light, never a window, a room or an exterior.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE backless bar stool in PURE SIDE ELEVATION, seen exactly from one side at 90 degrees: one side of the square frame is perfectly parallel to the image, the two legs of that side cover the two legs behind them.
- In this side view: the square seat seen exactly edge-on as a thin flat slab with its rolled edge and short skirt, the two splayed folded legs and the one rung of this side between them.
- The front and back rungs run straight away from the camera, so they are HIDDEN behind the legs: nothing sticks out on the outer side of the legs, no rung end, no knob, no stub. The outer edges of the two legs are clean straight lines from the seat down to the feet.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the square steel seat.

COMPOSITION
- Seamless pure white background. Close crop: the square seat with its handle slot, its rolled edge and short skirt, the tops of the four folded legs fixed outside its corners, down to about the upper third of the legs at the bottom edge.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- The seat top seen in perspective, its back edge about 15% from the top; its front edge about 45% from the top.
- One side facing the camera, turned very slightly to the left; camera above the seat, looking down at about 30 degrees. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the glossy black paint, the rolled edge, the recessed line, the handle slot and the creases of the folded legs.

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
- Exactly ONE backless bar stool in THREE-QUARTER view FROM ABOVE, like photo 1 but turned the other way: turned about 30 degrees to the RIGHT, so we see its front and its LEFT side.
- The camera stands about 50 cm above the seat and about 1.5 m away, looking down at about 30 degrees: the whole square top of the seat is visible, with its rolled edge, its recessed line and its handle slot.
- Each side of the frame has exactly ONE rung, no more; the rungs of neighbouring sides are staggered.
- Centered, fully visible from the seat to the four feet, filling about 75% of the image height.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['10-gros-plan-pieds'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the LOWER PART of the bar stool: the legs, the footrest rungs and the feet.

COMPOSITION
- Close crop, three-quarter view from the right: the stool is turned about 35 degrees to the right, we see one side and the front of the frame.
- The stool is BIG and cut by the frame: the top of the image cuts the legs about 15 cm above the rungs (no seat visible); the left legs go out of frame on the LEFT edge. The right leg is fully visible down to its foot, with white space on the right.
- Visible: the tapered folded black legs with their crease, the slim round rungs at their staggered heights, the small round stamped hole near the bottom of each leg, the small black plastic caps under the feet resting on the white floor.
- Camera at the height of the rungs, level. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp edges and glossy black paint.

{PRODUIT}

{REGLES}"""
T['11-trois-quarts-avant'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE backless bar stool in THREE-QUARTER FRONT view, the MIRROR of photo 1: in photo 1 the narrow side of the frame is on the LEFT; here it must be on the RIGHT.
- The stool is turned about 30 degrees to the LEFT: its front face is seen broadly on the LEFT part of the stool, and its right side is seen narrowly on the RIGHT part of the stool. The leg closest to the camera is the front-RIGHT leg, standing right of the stool's center; the far back-left leg is hidden or barely visible behind the front-left leg.
- Slightly right of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down, so the square top of the seat reads as a thin band.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['12-fond-avis'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1. It will be the background of a customer review card placed in the CENTER afterwards, so the center must stay calm and empty.

COMPOSITION
- Exactly TWO identical backless bar stools in front of the kitchen island, FAR APART: one near the LEFT edge, one near the RIGHT edge, both fully visible, nothing cropped, NOT stacked.
- Each stool turned about 30 degrees toward the center.
- The CENTER of the image, about 40% of the width, shows only the plain pale blue fluted front of the island, its marble worktop and the cream cabinets behind: no stool and no object there. The two objects on the worktop stand at its far left and far right ends.
- Camera a little above seat height, facing the island, 35 mm lens, f/5.6. Top edge of the island worktop about one third from the top. Oak floor in the lower quarter.
- The seats are about 28 cm below the island worktop.
- The wall socket on the backsplash is FRENCH: a round white face with exactly two round holes side by side and ONE small round earth pin ABOVE them, and nothing else: no pin below the holes, no metal clips on the sides (that would be a German socket).

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
