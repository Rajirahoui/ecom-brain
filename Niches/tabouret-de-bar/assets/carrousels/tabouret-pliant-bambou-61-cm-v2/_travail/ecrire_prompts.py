# Écrit les prompts du carrousel v2 du tabouret de bar pliant en bambou, sans dossier, pieds croisés en X, assise ronde fixe à 61 cm,
# lot de 2 (Temu 606906374557235), décor D24. PC, 21-11, session principale. Structure de
# ../../tabouret-cannage-chenille-noire-v2/_travail/ecrire_prompts.py (PC, 21-11) et cadrages du pliant noir 80 cm (PC, 18-11) :
# sans dossier, image 7 = gros plan de l'assise ; pas de dos (le tabouret n'en a pas) : 9 = vue plongeante, 10 = gros plan des
# barreaux et du croisement ; aucun avis sur la fiche : 12 = 2e photo en situation, sans texte. Montré déplié partout.
#
# Références : 1 = tabouret seul sur un tapis (galerie, choisi par l'agent arrêté) ; 2 = deux tabourets sur fond blanc ;
# 3 = croisement des pieds et barreaux, recadré dans galerie/04 (encart « Thoughtful Functional Design », texte coupé) ;
# 5 = cotes (galerie/07) ; 6 = bord de l'assise, recadré dans galerie/04 (encart « Premium Quality Material », texte coupé).
#
# Décor D24 « Pierre grise brute », déjà pris par l'original bois assise selle (appareil un peu au-dessus de l'assise, face à
# l'îlot) et par des copies (velours bleu dossier haut ; pivotant gris « gris » : 15 degrés depuis la droite, monstera et cruche
# blanche sur planche ; groupe 3-4). Ici : appareil à 25 degrés à GAUCHE, à hauteur d'assise, bouteille en verre avec une branche
# d'olivier et deux bols mouchetés empilés, lumière venant de la droite.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
P.mkdir(exist_ok=True)
REF3 = ("Use the 3 attached images ONLY as product reference; ignore everything around the stool in them, only the stool matters. "
        "Image 1 = supplier picture of the stool alone, unfolded, on a rug: its exact shape, the round seat, the X-shaped legs, the "
        "slot in the legs and the round rungs. "
        "Image 2 = supplier picture of two of these stools on white: their proportions and the true honey bamboo color. "
        "Image 3 = supplier close-up of the crossing of the legs: the flat bamboo boards, the round dark pivot bolt and the round rungs.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the pictures, do not redesign it, shown UNFOLDED and standing:
- a backless FOLDING bar stool made entirely of natural BAMBOO, in a warm honey-yellow color with the fine pressed-strip pattern of bamboo visible (thin parallel strips, small darker node marks), satin finish, like images 1 to 3. Not dark wood, not white, not painted;
- a ROUND SEAT about 36 cm across and 1.5 cm thick, made of glued bamboo strips, with a softly rounded edge, resting on two flat bamboo rails;
- the legs are flat rectangular bamboo BOARDS forming an X on each side: on the left side two boards cross in an X, on the right side two boards cross in an X, each crossing held by a small round DARK pivot bolt; near the top of one board of each X, a long narrow SLOT cut through the board (a carrying handle);
- between the two legs on the front, THREE ROUND BAMBOO RUNGS one above the other, like a short ladder, used as footrests at three levels; a flat bamboo bar joins the feet near the floor at the front and at the back;
- small dark round bolt heads at the joints.
Seat height 61 cm, footprint about 30 × 28 cm. Delivered assembled.
No backrest, no armrests, no cushion, no fabric, no metal frame, no metal legs, no swivel, no gas lift, no label, no tag, no logo, nothing that is not in the pictures."""
FINI = ("Real photograph look: natural bamboo with fine strip lines, small node marks and a soft satin sheen, slightly rounded board "
        "edges, small dark bolt heads. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
SOCKET = ("a French type E socket: a square white plate with a round recessed face, exactly TWO round holes side by side in its middle "
          "and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock; nothing between the two holes, nothing below them "
          "at 6 o'clock, no metal clips on the sides, no slot, no rectangular pins: not a German, British or American socket")
DECOR = f"""THE KITCHEN (decor D24, "Pierre grise brute")
Kitchen island in rough textured grey stone with a matching worktop, a vertical oak slat wall behind, pale stone floor, soft cool daylight.
In detail: a kitchen island about 88 cm high, its front and worktop in rough textured mid GREY stone with natural pits and a matte finish. Behind it: a wall of vertical warm oak slats and low pale stone cabinets with a stone top. Pale grey stone floor tiles with thin joints. On the island worktop, two objects only: a tall clear glass bottle holding a single olive branch near its LEFT end and two empty speckled cream ceramic bowls stacked near its RIGHT end. One white French wall socket (round, with two round holes, European style) on the grey stone END of the island at the LEFT, just under the worktop: {SOCKET}. No food anywhere: no fruit, no bread, no bowl of food.
Soft cool daylight from an off-frame source on the RIGHT, soft shadows of the stools on the pale floor. The honey bamboo stands out warm against the grey stone."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical folding bamboo bar stools, unfolded, and no other stool in the image, standing side by side along the front of the grey stone island, about one stool-width apart, both in a three-quarter front view, so the round seats, the X-shaped legs and the round rungs read clearly.
- The camera is NOT facing the island: it stands about 25 degrees to the LEFT of the island's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6. The island front recedes gently toward the RIGHT of the image.
- Both stools fully visible from the seat down to the feet, nothing cropped. Together they fill about 55% of the image width (NOT more) and about 55% of its height, centered.
- The top edge of the worktop sits about one third down from the top of the image; the oak slat wall shows behind it. The pale stone floor fills the lower quarter.
- The seats are about 27 cm below the worktop, like real stools at an 88 cm kitchen island: the worktop is clearly higher than the seats.
- The French wall socket on the island end is in focus enough to read: {SOCKET}.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical stools, unfolded, on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see the X of the legs on its left side and the three round rungs at the front.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the round seat, the three rungs and the two front legs.
- Same scale and seat height. Both fully visible, nothing cropped; together about 70% of the image width and about 72% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each round seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE stool, unfolded, on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the round seat, of the three rungs and of the two front legs reads clearly.
- SMALL in the frame: about 35% of the image width and 70% of the image height. Its axis at about 42% of the width. Top of the seat at about 15% from the top; bottom of the feet at about 85% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-bambou'] = """Use the 2 attached images ONLY as material reference: supplier pictures of the stool. Image 1 = close-up of the edge of the round bamboo seat. Image 2 = two stools on white. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of the edge of the round bamboo seat.

COMPOSITION
- The softly rounded EDGE of the round seat crosses the frame in a gentle curve, from the lower left to the right edge, about one third from the bottom: above it, the flat top of the seat with its fine parallel bamboo strips and a few small node marks; below it, the rounded edge turning down into soft shadow, and the top of one flat bamboo leg board blurred under it.
- Macro lens, shallow depth of field: the edge and the strips near it are sharp, the far top of the seat melts into blur. Soft directional light from the upper left, grazing the surface so the strips read.

THE MATERIAL
- Natural pressed bamboo, warm honey-yellow, fine parallel strips with slight color variations and small darker node marks, satin sheen; NOT dark wood, NOT plastic.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool, unfolded, in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: we face the X formed by the two flat leg boards of that side, crossing at the pivot bolt, the round seat seen edge-on on top, the slot in the upper part of one board.
- STRICT 90-degree side view, like a technical side elevation: the far X hidden exactly behind the near one; the ends of the three round rungs seen as small circles on one board.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the stool: the round bamboo seat and the top of the legs.

COMPOSITION
- Seamless pure white background. Close crop: the round seat seen from slightly above, with its bamboo strips, and under it the top of the flat leg boards with the slot and the bolts.
- The seat is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image (about one fifth of it goes out of frame); the left edge of the seat is fully visible with white space on the left.
- Top of the seat about 20% from the top; the bottom of the image cuts the legs about 20 cm under the seat.
- Three-quarter front view, turned about 25 degrees to the left; camera a little above the seat, looking down onto it. 100 mm lens, f/8. Soft studio light.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool, unfolded, PERFECTLY FRONTAL, symmetrical: the round seat, the two front legs and the three round rungs horizontal between them.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-vue-plongeante'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool, unfolded, in a three-quarter front view seen FROM ABOVE: the camera is about 40 cm above the seat and looks down at about 35 degrees, so the whole round top of the seat with its bamboo strips is clearly visible, and the X legs and the three rungs recede downward.
- Centered, fully visible, filling about 75% of the image height.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['10-gros-plan-repose-pieds'] = """Use the 3 attached images ONLY as product reference; ignore everything around the stool in them, only the stool matters. Image 1 = supplier close-up of the crossing of the legs: the flat bamboo boards, the round dark pivot bolt and the round rungs. Image 2 = the stool alone, unfolded. Image 3 = two stools on white: the true honey bamboo color.

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the LOWER PART of the stool: the crossing of the legs and the round rungs, like image 1.

COMPOSITION
- Close crop, three-quarter view: two flat bamboo leg boards cross in an X at a small round dark pivot bolt; beside them, the three round bamboo rungs one above the other, like a short ladder; at the bottom, the flat bar joining the feet near the floor.
- The stool is BIG and cut by the frame: the top of the image cuts the legs under the seat; the LEFT edge cuts the far legs. The feet stand at the bottom with a little white space under them.
- Camera low, at the height of the middle rung. 100 mm lens, f/8. Seamless pure white background, large soft studio light.

THE PRODUCT
- Natural bamboo, warm honey-yellow, fine strips, satin sheen; flat rectangular leg boards; round dowel rungs; small dark bolt heads.

RULES
No text, no numbers, no logo, no watermark, no person.
""" + FINI
T['11-trois-quarts-avant'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool, unfolded, in THREE-QUARTER FRONT view: turned about 35 degrees to the LEFT, so we see its front with the three rungs and its RIGHT side with the X of the legs.
- Slightly right of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['12-situation'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, the second lifestyle image of an e-commerce product page. Same kitchen and same stools as the first image, another framing.

COMPOSITION
- This time the camera stands about 35 degrees to the RIGHT of the island's front axis, a little above seat height, 35 mm lens, f/4: the grey stone island front recedes toward the LEFT of the image.
- ONE stool, unfolded, in a three-quarter view, close to the camera, standing against the stone island, its seat under the edge of the worktop; a second identical stool further along the SAME island, smaller in the image. Both fully visible from the seat down to the feet, nothing cropped.
- The front stool fills about 35% of the image width and about 60% of its height, slightly right of center; the front stool is sharp, the far end of the island blurs softly. The oak slat wall shows behind.
- The seats are about 27 cm below the worktop.
- No text, no card, no label anywhere: a plain lifestyle photograph.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
