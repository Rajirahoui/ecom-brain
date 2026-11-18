# Écrit les prompts du carrousel v2 du tabouret de bar en bois à assise selle, réglable de 60 à 81 cm, à l'unité
# (Temu 601099666161500, coloris 【Brun】 = bois teinte noyer, pied noir), décor D24.
# Copie du kit du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py) : même structure de prompts,
# seuls le bloc produit (PRODUIT, FINI ; pas de DOS), la matière de l'image 4, le décor et les références changent.
# Cas particuliers du brief (17-11) appliqués ici, comme l'industriel carré et l'industriel noir et bois
# (../../tabouret-industriel-carre-sans-dossier-lot-4-v2/, ../../tabouret-industriel-noir-bois-sans-dossier-v2/) :
# - sans dossier : l'image 7 devient un gros plan de l'assise ;
# - pas de vue de dos réelle (ni client ni fournisseur) : les images 9 et 10 deviennent deux autres positions vues sur les vraies
#   photos (9 = trois-quarts plongeant, repose-pieds vers la GAUCHE, angle de la photo du client refs/3 ; 10 = gros plan du
#   repose-pieds, du vérin et du socle, coupé à gauche, détail de galerie/03) ; l'image 11 garde le sens de la photo 1
#   (repose-pieds vers la DROITE) : les deux trois-quarts ne se répètent pas ;
# - réglable : guide à deux panneaux, comme le gris ;
# - vendu à l'unité : l'image 1 montre quand même deux tabourets (gabarit).
# D24 a un îlot : composition du gabarit. Îlot de bar à 105 cm pour une assise vers 77 cm (28 cm d'écart) : c'est la hauteur où
# le fournisseur montre le tabouret (vérin sorti), pour que les proportions des photos restent justes.
# Leçons reprises du lot : prise française décrite en détail (broche de terre en haut, ni broche en bas ni griffes : pas allemande).
# Refaite (2e essai) : 01, sortie au 1er essai avec une prise allemande (un point en haut ET en bas) : la phrase PRISE dit
# maintenant que le bas de l'alvéole est vide (« exactly three features only »).
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference; ignore everything around the stool in them (walls, wooden counter, "
        "black wooden chair, tiles, floors, other stools). Photo 1 = supplier photo: the exact shape of the stool, three-quarter front "
        "view, and its walnut-brown color. Photo 2 = real customer photo of the same stool seen from its side, under a wooden counter: "
        "the seat seen edge-on, the lever, the D-shaped footrest, the column and the disc base (the warm light makes the seat look "
        "redder than it is). Photo 3 = real customer photo of the same stool seen from above: the TRUE walnut-brown color and the "
        "sculpted, dished top of the saddle seat.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- BACKLESS height-adjustable bar stool: NO backrest, NO armrests, NO cushion, NO fabric, NO leather, NO legs: one central column only;
- the seat is ONE solid wooden SADDLE seat, about 41.5 cm wide and 31.5 cm deep, about 4 cm thick. Seen from above it is a rounded rectangle with generously rounded corners. Its top is sculpted and gently dished, and along its FRONT long edge the top dips down in a soft wave in the middle, so the edge is thinner there (a tractor-seat dip), exactly like photos 1 and 3. The edge all around is a smooth rounded band of the same wood;
- the wood: a warm WALNUT-BROWN stain, a medium reddish brown with an amber warmth, fine straight darker grain lines, satin finish with soft highlights on the curves. Not light oak, not natural pine, not orange, not dark espresso, not black, not glossy;
- under the seat: a small black mounting plate, and on the right-hand side of the seat a short matte black height lever: a thin bent rod angled down and forward, ending in a black rubber grip;
- ONE slim round matte black gas-lift column; at about 40% of its height a black collar holds a D-shaped footrest in round matte black tube, a half-round loop that curves around the FRONT of the column;
- a wide, low, gently domed round matte black disc base, 41 cm across, about as wide as the seat, resting flat on the floor.
The seat height adjusts from 60 to 81 cm. No chrome, no gold, no label, no tag, no logo, no stitching, nothing that is not in the photos."""
FINI = ("Real photograph look: real solid wood with visible grain under a satin lacquer, soft highlights on the curves of the seat, "
        "matte black powder-coated steel with a soft satin sheen. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the disc base.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
PRISE = ("The wall socket on the oak slat wall is FRENCH (type E): a round recess with exactly two round holes side by side and ONE "
         "small round metal earth pin sticking out at the TOP edge of the recess. The BOTTOM edge of the recess is plain and empty: no "
         "second pin, no dot, no clip at the bottom, nothing on the sides. It is NOT a German Schuko socket (that one has two metal "
         "clips, top and bottom): exactly three features only, two holes and one pin at the top.")
DECOR = """THE KITCHEN (decor D24, "Pierre grise brute")
A calm, contemporary kitchen. In front: a monolithic kitchen island clad in rough, textured grey natural stone (split-face, slightly irregular, matte, light to medium grey with subtle warm flecks), with a matching thick grey stone worktop about 5 cm thick, about 105 cm high (a bar-height island), with a small overhang on the side facing the camera. Behind it: a full-height wall of vertical light oak slats (narrow slats with thin dark gaps), with one long floating oak shelf holding a few cream and grey stoneware bowls and a small stack of books. One white French wall socket (round, with two round holes, European style) on the oak slat wall, just above the level of the island worktop, near the right end of the island: a French type E socket, a round recessed face with exactly TWO round holes side by side and ONE small round earth pin above them; no pin below, no side clips, no slot, no third hole: not a German, British or American socket. Two matte black dome pendant lamps hang above the island. A tall olive tree in a large rough grey stone pot stands on the floor beside the island. Pale honed limestone floor in large square tiles, a plain skirting board along the slat wall. On the island worktop, only two objects: a tall matte white ceramic vase with a few green eucalyptus branches and an empty dark grey stoneware bowl. No food anywhere: no fruit, no bread, no bowl of food.
Soft cool daylight from an off-frame source on the left, gentle shadows of the stools on the stone floor. The walnut-brown wooden seats and the black bases stand out clearly against the grey stone of the island."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical backless bar stools standing side by side in front of the stone kitchen island, about one stool-width apart, both in a slight three-quarter front view, turned a little to the left. Only these two stools in the whole image.
- Both stools fully visible from the top of the seat down to the round disc base, nothing cropped. Together they span about 60% of the image width, centered.
- Camera a little above seat height, facing the island, 40 mm lens, f/5.6. The top edge of the island worktop sits about one third down from the top of the image. The stone floor fills the lower quarter.
- The seats are about 28 cm below the island worktop, like real bar stools at a 105 cm bar-height island: the worktop is clearly higher than the seats.
- {PRISE}

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical backless bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: three-quarter view, the same direction as photo 1: the front of the seat and the D-shaped footrest loop point toward the front RIGHT of the image; we see the front of the seat with its dip and the right-hand side of the stool, with the lever under the seat on the LEFT of the image.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole front long edge of the seat with its central dip, the footrest loop in front of the column.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the dished wooden top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under each base.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE backless bar stool on a seamless pure white background, no props.
- Almost frontal, the same direction as photo 1 but turned only about 15 degrees, so the full width of the seat and of the disc base reads clearly; the footrest loop in front of the column, slightly to the right; the lever under the seat on the left.
- SMALL in the frame: about 35% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the seat at about 15% from the top; bottom of the base at about 87% from the top. Wide empty white bands on the left and on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-bois'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the stool's wooden saddle seat. Photo 1 = the stool seen from above: the TRUE color of the wood, a warm walnut-brown stain, medium reddish brown with an amber warmth. Photo 2 = a close-up of the seat's wood: fine straight grain lines under a satin lacquer, and the rounded edge; it is lit by a strong lamp, so it looks more orange and shinier than it is: take the color from photo 1.

Create ONE ultra-realistic macro photograph, square 1:1, of this wooden seat surface alone.

COMPOSITION
- The wood fills almost the whole frame. No metal, no background, no object.
- The gently dished top of the saddle seat fills the upper two thirds. The rounded front edge of the seat, with its soft dip, crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; below that edge, the smooth rounded edge band turns away into soft shadow; the very bottom corner fades into a soft neutral shadow.
- Macro lens, shallow depth of field: the edge and the grain near it are sharp, the far part of the seat top melts into blur. Soft directional light from the upper left, a soft satin highlight running along the curve of the edge.

THE MATERIAL
- Solid wood with a walnut-brown stain under a satin lacquer: fine straight darker grain lines, a smooth flawless surface, no scratch, no dent, no crack. NOT light oak, NOT natural pine, NOT orange, NOT dark espresso, NOT painted, NOT a printed decor, NOT mirror-glossy.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE backless bar stool in PURE SIDE PROFILE, seen exactly from its right side at 90 degrees, the side of the lever, like photo 2: the FRONT of the seat on the RIGHT of the image, the back of the seat on the LEFT.
- In this side view: the wooden seat seen exactly edge-on as a thick slab with rounded ends, its top line dipping slightly toward the front; the lever angled down and to the right just under the seat; the straight black column; the D-shaped footrest seen from the side, sticking out to the RIGHT of the column as a short horizontal loop; the wide disc base seen from the side as a low, flat dome.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level: the top surface of the seat is NOT visible.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the wooden saddle seat.

COMPOSITION
- Seamless pure white background. Close crop: the saddle seat with its dished top and its rounded edge, the black mounting plate and the lever under it, and the top of the black column down to the bottom edge of the image.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- The seat top seen in perspective: its back edge about 15% from the top; its front edge, with its soft central dip, about 50% from the top.
- The front of the seat facing the camera, turned very slightly to the left; camera above the seat, looking down at about 30 degrees. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the walnut-brown grain, the sculpted hollow of the seat, the soft dip of the front edge and the smooth rounded edge band.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE backless bar stool, PERFECTLY FRONTAL: the front long edge of the seat, with its soft central dip, faces the camera squarely; the D-shaped footrest loop is centered in front of the column; the column and the disc base are centered; only the lever sticks out on one side.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-vue-plongeante'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE backless bar stool in THREE-QUARTER view FROM ABOVE, the same angle as photo 3 and the MIRROR of photo 1: the front of the seat and the D-shaped footrest loop point toward the front LEFT of the image, about 35 degrees off the camera axis; we see the front and the left-hand side of the stool; the lever, on the stool's right-hand side, is on the far side, mostly hidden under the seat.
- The camera stands about 50 cm above the seat and about 1.5 m away, looking down at about 30 degrees: the whole sculpted top of the saddle seat is visible, with its gentle hollow, the soft dip of its front edge and its walnut-brown grain.
- Below it: the black column, the footrest loop and the wide disc base seen from above as a broad ellipse.
- Centered, fully visible from the seat to the base, filling about 75% of the image height.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['10-gros-plan-repose-pieds'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the LOWER PART of the bar stool: the footrest, the gas-lift column and the disc base.

COMPOSITION
- Close crop, three-quarter view, the same direction as photo 1: the D-shaped footrest loop points toward the front RIGHT of the image, about 35 degrees off the camera axis.
- The stool is BIG and cut by the frame: the top of the image cuts the column about 20 cm above the footrest collar (no seat, no lever visible); the stool stands left of center, so the LEFT part of the disc base goes out of frame on the LEFT edge. The footrest loop is fully visible, with white space on the right.
- Visible: the black collar on the column, the round black tube of the footrest curving around the front, the slim black column with the small step where its inner tube enters the lower tube, the wide gently domed disc base resting flat on the white floor.
- Camera a little above the footrest, looking down at about 20 degrees, so the disc base reads as a wide ellipse. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp edges and satin black finish.

{PRODUIT}

{REGLES}"""
T['11-trois-quarts-avant'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE backless bar stool in THREE-QUARTER FRONT view, the same direction as photo 1: the front of the seat and the D-shaped footrest loop point toward the front RIGHT of the image, about 35 degrees off the camera axis; we see the front of the seat and the right-hand side of the stool, with the lever under the seat on the LEFT of the image.
- Slightly left of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down, so the dished top of the seat reads as a thin band.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['12-fond-avis'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1. It will be the background of a customer review card placed in the CENTER afterwards, so the center must stay calm and empty.

COMPOSITION
- Exactly TWO identical backless bar stools in front of the stone kitchen island, FAR APART: one near the LEFT edge, one near the RIGHT edge, both fully visible, nothing cropped.
- Each stool turned about 30 degrees toward the center.
- The CENTER of the image, about 40% of the width, shows only the rough grey stone front of the island, its stone worktop and the oak slat wall above: no stool and no object there. The two objects on the worktop stand at its far left and far right ends.
- Camera a little above seat height, facing the island, 35 mm lens, f/5.6. Top edge of the island worktop about one third from the top. Stone floor in the lower quarter.
- The seats are about 28 cm below the island worktop.
- {PRISE}

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
