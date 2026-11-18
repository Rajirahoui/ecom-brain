# Écrit les prompts du carrousel v2 du tabouret de bar pliant noir, sans dossier, assise fixe à 80 cm, lot de 2
# (Temu 608917560108173), décor D4.
# Copie du kit du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py), par le pliant effet rotin
# (../../tabouret-pliant-effet-rotin-marron-80-cm-v2/_travail/ecrire_prompts.py), l'autre tabouret pliant à pieds en X sans
# dossier, de 80 cm : même structure de prompts ; seuls le bloc produit (PRODUIT, FINI ; pas de DOS), la matière de l'image 4,
# le décor et les références changent, plus les cadrages d'un tabouret PLIANT à pieds en X.
# Cas particuliers du brief (17-11) et des précisions du 18-11 :
# - pas de photo client (7 avis, aucune photo) : les trois références sont des photos du fournisseur, coloris noir
#   (galerie/06 tabouret de gauche, galerie/07 vue de face nettoyée de ses cotes, galerie/12 dessous de l'assise) ;
#   les photos du coloris blanc (galerie/01 à 05) ne sont jamais jointes ;
# - tabouret pliant : toujours montré DÉPLIÉ ; le mécanisme (deux cadres en U croisés en X, rivet de pivot au croisement,
#   trois traverses, charnières sous l'assise, goupille de sécurité à anneau) est décrit d'après galerie/06, 07, 08 et 12 ;
# - sans dossier : l'image 7 devient un gros plan de l'assise ;
# - pas de vue de dos réelle, et ce tabouret n'a pas de dos : les images 9 et 10 deviennent deux autres positions vues sur
#   les vraies photos (9 = de face, légèrement plongeante, dessus de l'assise et poignée visibles, angle de galerie/07, 09 et 10 ;
#   10 = gros plan du dessous de l'assise, charnières et goupille, coupé à gauche, angle de galerie/12) ;
# - hauteur fixe : voir guide_hauteurs.py ;
# - image 3 : vue de côté (et non de face) : la seule cote d'assise non contestée, 33 cm, se lit dans l'axe de la poignée,
#   c'est-à-dire de côté (voir cotes.py) ;
# - image 12 : vrai avis n° 2 (5 étoiles) sur le décor D4, voir carte_avis.py.
# D4 n'a pas d'îlot : comme le gris, les tabourets sont devant la table haute en pin. D4 a déjà servi au gris
# (../../tabouret-tissu-lin-gris-clair-v2/) : texte de la bibliothèque gardé mot pour mot, mais composition changée
# (précision du 18-11) : caméra de biais (environ 25°) au lieu d'en face, lumière du matin venue de la droite, pampas dans un
# grand vase posé au sol au bout de la table, et sur le plateau un pichet en grès et un petit plateau rond en bois (vide) au lieu
# du vase de pampas. Table décrite à 107 cm pour une assise à 80 cm (27 cm d'écart).
# Lancer : python3 ecrire_prompts.py
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference; ignore everything around the stool in them. "
        "Photo 1 = exact shape of the folding bar stool from the supplier, three-quarter view: the black resin seat with its "
        "carry-handle slot, the slim black steel legs crossing in two X with their small silver pivot rivets, the crossbars and "
        "the black foot caps. "
        "Photo 2 = the same stool seen from the front, on its handle side: the legs of each side seen edge-on, coming down almost "
        "vertically under the seat and splaying outward below the crossing, and the three straight crossbars across the width. "
        "Photo 3 = supplier close-up under the seat: the TRUE matte black color and the fine crackled embossed texture of the "
        "resin rim, the flat black steel hinge brackets with small silver rivets, and the silver split-ring safety pin.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- FOLDING BACKLESS bar stool, always shown fully UNFOLDED and standing on its four feet: NO backrest, NO armrests, NO cushion, NO swivel, NO gas lift, NO central column, NO round footrest ring, NO wood;
- the seat is a nearly ROUND flat disc of moulded black resin, about 33 x 29 cm and 3 cm thick, with a softly rounded rim; the edge opposite the handle is very slightly flattened; near one edge, an oblong carry-handle slot goes right through the seat, like photos 1 and 2. The whole top and the rim are covered with a fine embossed texture of thin irregular raised veins, like crackled leather or tree bark, matte black, like photo 3. NOT woven, NOT rattan, NOT wood grain, NOT smooth, NOT glossy, NOT grey;
- the frame is made of SLIM round steel tubes, about 1.8 cm thick (thin compared with the seat), matte black. Two U-shaped frames cross each other like scissors: seen from the side, the legs form a TALL NARROW X, crossing a little above mid-height, about 50 cm above the floor, where a small silver pivot rivet joins them on each side. This is the folding mechanism: keep the X and the two pivot rivets exactly like the photos;
- seen from the front (the handle side, photo 2), the legs of each side are seen edge-on: they come down almost vertically, close under the edge of the seat, to the crossing, then splay outward to the feet;
- THREE straight horizontal crossbars of the same black tube run across the width of the stool: one just under the crossings, and two lower down, about 20 to 25 cm above the floor, one joining the two front legs and one joining the two back legs, used as footrests;
- under the seat, the tops of the legs are fixed to flat black steel hinge brackets with small silver rivets, and a small shiny silver split-ring safety pin hangs just under the edge of the seat, like photo 3: it locks the stool open;
- four small black rubber caps on the feet;
- seat top 80 cm from the floor.
No label, no tag, no logo, nothing that is not in the photos."""
FINI = ("Real photograph look: matte black moulded resin seat with a fine crackled embossed texture catching soft charcoal "
        "highlights, slim matte black steel tubes with thin soft highlights, small silver rivets and a shiny silver ring pin. "
        "Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE ROOM (decor D4, "Coin bar bohème")
Small breakfast corner: a light pine high bar table against a white wall, an arched niche with shelves of ceramics and books, a woven rattan pendant above, dried pampas in a vase, light oak floor.
The light pine high bar table, about 107 cm high, a solid rectangular top on four square legs, stands with its long side against a white plastered wall. In the wall, an arched niche with two wooden shelves holding a few cream ceramics and a short stack of books. A woven rattan pendant lamp hangs above the table. The dried pampas grass stands in a tall cream stoneware floor vase placed ON THE FLOOR at one end of the table, not on the table. On the table top, only two objects: a cream stoneware pitcher and a small round wooden tray, empty. Light oak wide-plank floor with a plain white skirting board; one white French wall socket (round, with two round holes, European style) low on the wall, just above the skirting board. No food anywhere.
Soft morning daylight from an off-frame source on the RIGHT, soft shadows of the stools on the floor. The black stools stand out clearly against the white wall, the light pine and the light oak floor."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI
PRISE = ("- The wall socket is a FRENCH socket, seen from the front: a square white plate with a round recessed white "
         "face; inside it, exactly two round holes side by side on a horizontal line, and ONE single small round metal earth pin sticking "
         "out at the TOP of the round face (12 o'clock). The bottom of the round face (6 o'clock) is EMPTY: no pin, no clip, no dot. "
         "No dot between the holes, no clips at the sides. A German Schuko socket (metal earth clips at the top AND the bottom) is WRONG. "
         "Read it like a tiny face: two round eyes (the holes) and one dot on the forehead (the pin), and NOTHING under the eyes.")

T = {}
T['01-table-haute-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical folding backless bar stools, both UNFOLDED, standing side by side in front of the long side of the high pine table, about one stool-width apart, both in a three-quarter view, so the X of their legs, the pivot rivets and the crossbars read clearly.
- Both stools fully visible from the top of the seat down to the four feet, nothing cropped. Together they fill about 60% of the image width, centered.
- The camera does NOT face the wall squarely: it looks at the table at an angle of about 25 degrees, from the right, so the wall and the table recede slightly toward the left. The arched niche is in the wall behind the LEFT part of the table; the rattan pendant hangs above the table, its top cut by the top edge of the image; the tall floor vase of pampas stands at the LEFT end of the table, partly visible; the pitcher and the wooden tray sit on the right half of the table top.
- Camera a little above seat height, 40 mm lens, f/5.6. The top edge of the table sits about one third down from the top of the image. The light oak floor fills the lower quarter.
- The seats are about 27 cm below the table top, like real bar stools at a 107 cm high table: the table top is clearly higher than the seats.
{PRISE}

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical folding backless bar stools, both UNFOLDED, on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: three-quarter view like photo 1: the tall X of the legs on one side reads clearly with its pivot rivet, the crossbars run toward the back, the handle slot is at the far side of the seat.
  - RIGHT stool: seen from the front, on its handle side, like photo 2, turned about 10 degrees to the left: the legs of each side seen almost edge-on and the three crossbars running across the stool.
- Same scale and seat height. Both fully visible, nothing cropped; together about 70% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the textured top of each seat is visible as a thin ellipse. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE folding backless bar stool, UNFOLDED, on a seamless pure white background, no props.
- SIDE VIEW: the stool is seen from its side, turned only about 10 degrees, so the tall X of the near legs with its silver pivot rivet reads clearly; the seat is seen almost edge-on, as a very thin ellipse; its handle slot is at the RIGHT end of the seat; the crossbars run away from the camera.
- SMALL in the frame: about 40% of the image width and 70% of the image height. Its axis at about 42% of the width. Top of the seat at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-resine'] = """Use the 2 attached photos ONLY as material reference: supplier close-ups of the stool's black resin seat (photo 1: the textured rim of the seat; photo 2: the same seat from below). Look at its surface: moulded matte black resin with a fine irregular embossed texture: thin raised veins and small flat patches between them, like crackled leather or tree bark, covering the top and the softly rounded rim. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this seat surface alone.

COMPOSITION
- The seat surface fills almost the whole frame. No legs, no metal, no background, no object.
- The textured top fills the upper two thirds. Its softly rounded edge crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; below that edge, the rounded rim turns down, with the same crackled texture, then turns away into soft shadow; the very bottom corner fades into a soft neutral shadow.
- Macro lens, shallow depth of field: the edge and the texture near it are sharp, the far part of the seat melts into blur. Soft directional light from the upper left, raking across the surface so every raised vein catches a tiny charcoal highlight.

THE MATERIAL
- Moulded resin, matte: NOT woven, NOT rattan, NOT wood, NOT fabric, NOT real leather stitching, NOT glossy plastic, NOT grey. Exact color of the photos: deep matte black, with soft charcoal highlights on the raised veins only.

RULES
No text, no logo, no watermark, no person, no hand, no object, no water drops.
Real photograph look, crisp embossed relief. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding backless bar stool, UNFOLDED, in PURE SIDE ELEVATION, seen exactly from one side at 90 degrees: the plane of the X legs is perfectly parallel to the image, the two legs on the far side are hidden exactly behind the two near ones.
- In this side view: the seat seen exactly edge-on as a thin flat slab on top, about 3 cm thick, with its rounded textured rim; just under it, the flat hinge brackets; below them, the two near legs form a tall narrow X, crossing at the small silver pivot rivet a little above mid-height, about 50 cm above the floor; the three crossbars run straight away from the camera, so they are seen END-ON as small round tube ends: one just under the crossing, two low on the legs, about 20 to 25 cm above the floor; the legs go on down to the black foot caps.
- Nothing else sticks out: no crossbar seen lengthwise, no extra leg, no stub. The X is symmetrical: its two feet stand at equal distance from the axis of the seat.
- PROPORTIONS like photo 1: a TALL, SLENDER stool. The height from the floor to the top of the seat is about 2.4 times the length of the seat seen from the side. Under the seat the two legs start a little closer together than the ends of the seat; on the floor the two feet stand only about one and a half seat-lengths apart, not wider.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the folding bar stool: the black resin seat.

COMPOSITION
- Seamless pure white background. Close crop: the seat with its textured top, its rounded rim and its oblong carry-handle slot, the silver ring pin just under its edge, and the top part of the slim black legs fixed under it, going out of the bottom edge.
- Just under the seat the slim legs come down almost vertically, close to the edge of the seat, nearly parallel. They cross much lower, about 28 cm under the seat, OUTSIDE this close-up: no crossing and no rivet of the X in this image, only the straight upper parts of the legs.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- The seat top seen as a wide ellipse, its back edge about 15% from the top, its front edge about 45% from the top; the carry-handle slot near the far edge of the seat.
- Turned very slightly to the left; camera above the seat, looking down at about 30 degrees. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the crackled embossed texture, the rounded rim and the smooth matte black tubes.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding backless bar stool, UNFOLDED, seen STRICTLY FROM THE FRONT on its handle side, perfectly symmetrical, like photo 2: the legs of each side seen edge-on come down almost vertically close under the edge of the seat to the pivot rivets, then splay outward symmetrically to the four black caps; the three crossbars run straight across the image, parallel to its bottom edge.
- Camera slightly above seat height, level, so the top of the seat reads as a thin ellipse with the handle slot near its front edge.
- Centered, fully visible, filling about 75% of the image height.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-vue-plongeante'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding backless bar stool, UNFOLDED, seen from the FRONT and SLIGHTLY FROM ABOVE: the camera stands about 50 cm above the seat and about 1.5 m in front of the stool, looking down at about 25 degrees. The whole textured top of the seat is visible as a wide ellipse, with its carry-handle slot near the FAR edge of the seat.
- The stool is turned about 25 degrees to the right: the X of the legs on its left side shows narrowly with its pivot rivet, and the crossbars run across it in perspective.
- Centered, fully visible from the seat to the four feet, filling about 75% of the image height.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['10-gros-plan-dessous'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the UNDERSIDE of the seat and the top of the legs, the locking side of the folding stool, like photo 3.

COMPOSITION
- Close crop, low three-quarter view: the camera is just below seat height and looks slightly up at the underside of the seat.
- The rounded textured rim of the seat runs across the upper part of the image. Under it: the flat black steel hinge brackets with small silver rivets, the small shiny silver split-ring safety pin hanging under the edge of the seat, and the upper parts of the slim black legs going down out of the BOTTOM edge of the image, two of them leaning toward each other toward the crossing below.
- The stool is BIG and cut by the frame: the LEFT part of the seat and one leg go out of the frame on the LEFT edge. The right end of the seat is fully visible, with white space on the right.
- Seamless pure white background, large soft studio light. 100 mm lens, f/8. Crisp crackled texture on the rim, crisp rivets and ring pin.

{PRODUIT}

{REGLES}"""
T['11-trois-quarts-avant'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding backless bar stool, UNFOLDED, in THREE-QUARTER view, the MIRROR of photo 1: the stool is turned the other way than in photo 1.
- The stool is turned about 30 degrees to the LEFT: the X of the legs on its right side reads clearly with its pivot rivet, and the crossbars are seen in perspective.
- Slightly right of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down, so the textured top of the seat reads as a thin ellipse.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['12-fond-avis'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1. It will be the background of a customer review card placed in the CENTER afterwards, so the center must stay calm and empty.

COMPOSITION
- Exactly TWO identical folding backless bar stools, both UNFOLDED, in front of the long side of the high pine table, FAR APART: one near the LEFT edge, one near the RIGHT edge, both fully visible from the seat to the four feet, nothing cropped.
- Each stool turned about 30 degrees toward the center, so the X of its legs reads.
- The camera looks at the table at an angle of about 20 degrees, from the LEFT this time, so the wall and the table recede slightly toward the right.
- The CENTER of the image, about 40% of the width, shows only the plain white plastered wall, the empty middle of the pine table top and the light oak floor: no stool, no object, no niche, no socket there.
- The arched niche is in the wall in the upper RIGHT part of the image, behind the right stool; the rattan pendant hangs in the upper LEFT part; the pitcher and the wooden tray sit on the table top above the right stool; the floor vase of pampas stands at the far left, behind the left stool, partly cut by the left edge.
- Camera at seat height, 35 mm lens, f/5.6. Top edge of the table about one third from the top. Floor in the lower quarter.
- The seats are about 27 cm below the table top.
{PRISE}

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
