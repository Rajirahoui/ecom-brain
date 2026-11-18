# Écrit les prompts du carrousel v2 du tabouret de bar pliant noir, sans dossier, assise fixe à 80 cm (Temu 608917560108173), décor D4.
# Fait sur le PC le 18-11. Copie de ../../tabouret-pliant-effet-rotin-marron-80-cm-v2/_travail/ecrire_prompts.py (Mac), même famille
# (tabouret pliant à pieds croisés en X, assise ronde avec poignée, 80 cm) : les cadrages des images 6 à 11 sont repris, couleurs et
# matière changées (résine noire granitée au lieu de l'effet rotin marron, tubes noirs mats). Changent aussi : le bloc produit,
# l'image 4, le décor, les références et l'image 12.
# - Références : refs/1 = galerie/06 (tabouret de gauche recadré), refs/2 = galerie/07 (vue de face, cote rouge effacée),
#   refs/3 = galerie/09 (vraie photo en extérieur sur une terrasse, tabouret de droite recadré : vraie couleur et vraie texture).
# - Pas de vue de dos (tabouret sans dossier, aucune photo n'en désigne un) : 9 = vue plongeante de face, 10 = gros plan du croisement
#   des pieds et des repose-pieds, comme le pliant marron.
# - Image 12 = carte d'avis : un vrai avis en français avec texte existe (n° 2 de avis.json), voir carte_avis.py.
# - Décor D4 « Coin bar bohème », 2e usage (rotation reprise au plus ancien). Le 1er, le gris clair (../../tabouret-tissu-lin-gris-clair-v2/),
#   avait la table haute en pin vue de face, une niche arrondie, une suspension en rotin et un vase de pampa. Ici : appareil de biais,
#   table haute en pin à 107 cm (assise fixe à 80 cm, 27 cm d'écart), plateau en rotin avec deux tasses vides et petit pothos en pot
#   de terre cuite à la place du vase de pampa.
import sys
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference; ignore everything around the stool in them. "
        "Photo 1 = exact shape of the folding bar stool from the supplier, three-quarter view on white: the round black seat with its "
        "carry-handle slot, the slim black steel legs crossing in an X with the small pivot rivets, the footrest bars and the black foot caps. "
        "Photo 2 = the same stool from the front: the footrest bars at different heights and the legs splaying outward to the floor. "
        "Photo 3 = real photo of the same stool outdoors on a wooden deck, from the side: its TRUE matte black color and texture in "
        "daylight, and the tall X of the legs.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- FOLDING BACKLESS bar stool, always shown fully UNFOLDED and standing on its four feet: NO backrest, NO armrests, NO cushion, NO swivel, NO gas lift, NO central column, NO round footrest ring, NO wood;
- the seat is a flat, almost ROUND disc, about 33 cm front to back and 29 cm wide, about 3 cm thick, in moulded MATTE BLACK resin: its top has a fine PEBBLED, slightly leathery texture (not woven, not smooth plastic), its rim is smooth and softly rounded all around, and near its back edge an OBLONG carry-handle slot goes right through the seat, like photos 1 and 2;
- the legs are SLIM round steel tubes, only about 1.6 cm thick (thin compared with the seat), powder-coated MATTE BLACK. Four legs in two pairs. Seen from the side, the two pairs CROSS IN A TALL X: on each side, one leg runs from under the back of the seat down to the front, the other from under the front of the seat down to the back, and they cross a little above mid-height, where a small pivot rivet joins them. This is the folding mechanism: keep the X and the two pivot rivets exactly like the photos;
- the top of each leg is fixed under the seat near its edge with small black metal brackets; a small silver metal safety ring pin hangs under the seat;
- in each pair, the two legs are joined by straight horizontal footrest bars of the same black tube, set at different heights in the lower half of the stool, like photo 2; below the bars the legs splay slightly outward to the floor, so the four feet stand a little wider apart than the seat;
- four small black rubber caps on the feet;
- seat top 80 cm from the floor.
No label, no tag, no logo, nothing that is not in the photos."""
FINI = ("Real photograph look: moulded matte black resin seat with a fine pebbled texture and a soft satin sheen on its rounded rim, "
        "slim steel tubes in matte black powder coat catching soft highlights, small black rubber caps. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
SOCKET = ("a French type E socket: a square white plate with a round recessed face, exactly TWO round holes side by side in its middle "
          "and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock; nothing between the two holes, nothing below them "
          "at 6 o'clock, no metal clips on the sides, no slot, no rectangular pins: not a German, British or American socket")
DECOR = f"""THE ROOM (decor D4, "Coin bar bohème")
A small breakfast corner: a light pine high bar table, standing against a white plastered wall; in the wall, an arched niche with wooden shelves holding a few cream ceramics and a short stack of books; a woven rattan pendant lamp hangs above the table.
In detail: the table is a solid light PINE high bar table, about 107 cm high, a thick pine top on four straight square pine legs, standing against the white plastered wall. In the wall beside it, an arched niche with two wooden shelves holding a few cream ceramics and a short stack of books. A woven rattan pendant lamp hangs above the table. On the table top, two objects at most: a round rattan tray holding two empty cream ceramic cups at the LEFT, and a small trailing pothos in a plain terracotta pot at the RIGHT. Light oak wide-plank floor with a plain white skirting board. One white French wall socket (round, with two round holes, European style) low on the white wall, just above the skirting: {SOCKET}. No food anywhere: no fruit, no bread, no bowl of food.
Soft warm daylight from an off-frame source on the left, soft shadows of the stools on the floor. The matte black stools stand out clearly against the light pine and the white wall."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-table-haute-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical folding backless bar stools, both UNFOLDED, standing side by side along the front of the pine high bar table, about one stool-width apart, both in a three-quarter view, so the X of their legs and their footrest bars read clearly.
- The camera is NOT facing the table: it stands about 30 degrees to the RIGHT of the table's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6. The table recedes gently toward the LEFT of the image, toward the arched niche.
- Both stools fully visible from the top of the seat down to the four feet, nothing cropped. Together they fill about 55% of the image width, centered.
- The top edge of the table sits about one third down from the top of the image; the rattan pendant lamp above it. The oak floor fills the lower quarter.
- The seats are about 27 cm below the table top, like real bar stools at a 107 cm high bar table: the table top is clearly higher than the seats.
- PROPORTIONS like photo 1: TALL, SLENDER stools: the height from the floor to the top of the seat is about 2.5 times the width of the seat.
- The French wall socket low on the wall is in focus enough to read: {SOCKET}.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical folding backless bar stools, both UNFOLDED, on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 45 degrees, in three-quarter view, like photo 1: the tall X of the legs on one side reads clearly with its pivot rivet.
  - RIGHT stool: almost from the front, turned about 10 degrees to the left, like photo 2: the footrest bars run across the stool and the legs splay outward below them.
- Same scale and seat height. Both fully visible, nothing cropped; together about 70% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible as a thin ellipse with its handle slot. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE folding backless bar stool, UNFOLDED, on a seamless pure white background, no props.
- FRONTAL, like photo 2: the footrest bars run straight across the image, parallel to its bottom edge; the four legs are seen side by side, the X of each side seen edge-on; below the bars the legs splay outward symmetrically to the four black caps.
- SMALL in the frame: about 35% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the seat at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-resine'] = """Use the 2 attached photos ONLY as material reference: photo 1 = supplier close-up of the stool's seat: matte black moulded resin with a fine pebbled, slightly leathery texture, a smooth softly rounded rim and an oblong carry-handle slot; photo 2 = the whole stool from the front. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this seat surface alone.

COMPOSITION
- The seat surface fills almost the whole frame. No legs, no background, no object.
- The pebbled top fills the upper two thirds. On the right, part of the oblong carry-handle slot cuts through the seat, its inner edges smooth and rounded. The curved edge of the seat crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; below that edge, the smooth rounded rim turns down into soft shadow.
- Macro lens, shallow depth of field: the edge, the slot and the texture near them are sharp, the far part of the seat melts into blur. Soft directional light from the upper left, raking across the surface so the fine pebbled grain casts tiny shadows.

THE MATERIAL
- Moulded matte BLACK resin with a fine pebbled grain, a soft satin sheen on the rounded rim. NOT woven, NOT rattan, NOT wood, NOT fabric, NOT glossy plastic, NOT grey, NOT brown.

RULES
No text, no logo, no watermark, no person, no hand, no object, no water drops.
Real photograph look, crisp fine grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding backless bar stool, UNFOLDED, in PURE SIDE ELEVATION, seen exactly from one side at 90 degrees: the plane of the X legs is perfectly parallel to the image, the two legs on the far side are hidden exactly behind the two near ones.
- In this side view: the round seat seen exactly edge-on as a thin flat slab on top, with its smooth rounded rim; below it, the two near legs form a tall X, crossing at the small pivot rivet a little above mid-height; the footrest bars run straight away from the camera, so they are seen END-ON as two small round tube ends on the legs, low on the legs; the legs go on down to the black foot caps.
- Nothing else sticks out: no footrest bar seen lengthwise, no extra leg, no stub. The X is symmetrical: its two feet stand at equal distance from the axis of the seat.
- PROPORTIONS like photo 1: a TALL, SLENDER stool. The height from the floor to the top of the seat is about 2.5 times the width of the seat. The X is NARROW: under the seat the two legs start about half a seat-width apart, and on the floor the two feet stand only about one seat-width apart, not wider.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the folding bar stool: the round black seat.

COMPOSITION
- Seamless pure white background. Close crop: the round seat with its finely pebbled black top, its smooth rounded rim and its oblong carry-handle slot, and the top part of the slim black legs fixed under it, going out of the bottom edge.
- Just under the seat the slim legs come down almost vertically, close to the edge of the seat, nearly parallel. They cross much lower, about 28 cm under the seat, OUTSIDE this close-up: no crossing and no rivet in this image, only the straight upper parts of the legs.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- The seat top seen as a wide ellipse, its back edge about 15% from the top, its front edge about 45% from the top; the carry-handle slot near the far edge of the seat.
- Turned very slightly to the left; camera above the seat, looking down at about 30 degrees. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the pebbled texture of the resin, the rounded rim, the handle slot and the matte black tubes.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding backless bar stool, UNFOLDED, seen STRICTLY FROM THE FRONT, perfectly symmetrical: the footrest bars run straight across the image, parallel to its bottom edge, at different heights; the four legs are seen side by side, the X of each side seen edge-on; below the bars the legs splay outward symmetrically to the four black caps.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-vue-plongeante'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding backless bar stool, UNFOLDED, seen from the FRONT and SLIGHTLY FROM ABOVE: the camera stands about 50 cm above the seat and about 1.5 m in front of the stool, looking down at about 25 degrees. The whole round top of the seat is visible as a wide ellipse, with its fine pebbled texture and its oblong carry-handle slot near the far edge.
- The stool is turned about 15 degrees to the right: the footrest bars run across it at two heights, and the X of the legs on its left side shows narrowly with its pivot rivet.
- Centered, fully visible from the seat to the four feet, filling about 75% of the image height.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['10-gros-plan-repose-pieds'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the LOWER PART of the folding bar stool: the X crossing of the legs, the footrest bars and the feet.

COMPOSITION
- Close crop, three-quarter view from the right: the stool is turned about 35 degrees to the right.
- The stool is BIG and cut by the frame: the top of the image cuts the legs a little above the pivot rivets of the X (no seat visible). The LEFT edge of the image cuts straight through the front-left leg: part of that leg, and the end of the footrest bar that joins it, are OUTSIDE the frame on the left. The right legs are fully visible down to their black caps, with white space on the right.
- Visible: the slim black steel legs crossing in an X, a small pivot rivet at a crossing, the two straight footrest bars at two heights, the small bend of the legs at the bars, the black rubber caps on the white floor.
- Camera at the height of the footrest bars, looking very slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp tube edges, matte black powder-coated steel with soft highlights.

{PRODUIT}

{REGLES}"""
T['11-trois-quarts-avant'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding backless bar stool, UNFOLDED, in THREE-QUARTER FRONT view, the MIRROR of photo 1: the stool is turned the other way than in photo 1.
- The stool is turned about 30 degrees to the LEFT: the footrest bars are seen in perspective, and the X of the legs on its right side reads clearly with its pivot rivet.
- Slightly right of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down, so the top of the seat reads as a thin ellipse.
{STUDIO}

{PRODUIT}

{REGLES}"""
# Image 12 : carte d'avis (vrai avis n° 2), posée au centre par carte_avis.py sur ce fond.
T['12-fond-avis'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1. It will be the background of a customer review card placed in the CENTER afterwards, so the center must stay calm and empty.

COMPOSITION
- Same room as the first image: the pine high bar table against the white plastered wall, the arched niche, the rattan pendant lamp, the oak floor.
- TWO identical folding backless bar stools, UNFOLDED: one at the LEFT edge of the image, one at the RIGHT edge, each fully visible from the top of the seat down to the four feet, each turned about 30 degrees toward the center.
- The CENTER of the image, the middle 40% of the width, shows only the front of the pine table, its top edge, the white wall above it and the oak floor below: no stool, no part of a stool, and no object on the table there.
- Camera a little above seat height, facing the table, 35 mm lens, f/5.6. The top edge of the table sits about one third down from the top of the image.
- The seats are about 27 cm below the table top.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
