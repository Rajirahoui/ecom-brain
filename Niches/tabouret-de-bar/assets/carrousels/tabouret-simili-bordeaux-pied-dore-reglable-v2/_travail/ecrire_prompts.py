# Écrit les prompts du carrousel v2 du tabouret de bar réglable en simili cuir bordeaux, dossier enveloppant à oreilles, pied central,
# repose-pieds et socle dorés, lot de 2 (Temu 609305449307373), décor D1. PC, 21-11, session principale.
# Structure de ../../tabouret-cannage-chenille-noire-v2/_travail/ecrire_prompts.py (PC, 21-11).
# ⛔ Pivot : la fiche Temu annonce « siège rotatif à 360° » ; non montré, non écrit (règle de Raji : pas de pivot sans son accord).
#
# Références (photos du fournisseur ; aucun avis sur la fiche) : 1 = galerie/06 recadrée (tabouret seul de trois-quarts, texte
# « Edles Design » coupé) ; 2 = galerie/03 recadrée (deux tabourets devant un comptoir, texte du bas coupé) ; 3 = galerie/08 recadrée
# (pied, manette, repose-pieds et socle, poids et texte coupés) ; 6 = galerie/07 recadrée sur le dossier et l'assise (main coupée).
# Pas de vue de dos : 9 = trois-quarts depuis l'autre côté, 10 = gros plan du pied doré, du repose-pieds et du socle.
# Aucun avis : 12 = 2e photo en situation, sans texte. Hauteur réglable (vérin à manette visible sur les photos).
#
# Décor D1 « Cuisine sauge », déjà pris par l'original transparent pieds chromés et par des copies (simili rouge « c-confortable » ;
# rotin « c-rotin » du 21-11 : 10 degrés depuis la gauche, cruche de cosmos et romarin). Ici : appareil à 25 degrés à DROITE, à hauteur
# d'assise, bol blanc vide et carafe d'eau en verre, lumière venant de la gauche.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
P.mkdir(exist_ok=True)
REF3 = ("Use the 3 attached images ONLY as product reference; ignore everything around the stool in them, only the stool matters. "
        "Image 1 = supplier picture of the stool alone in three-quarter view: its exact shape, the curved winged backrest, the seat, "
        "the gold column, the gold footrest ring and the gold round base. "
        "Image 2 = supplier picture of two of these stools in front of a counter: their proportions and the true burgundy color. "
        "Image 3 = supplier close-up of the lower part: the gold column, the small gold lever, the gold footrest ring and the base.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the pictures, do not redesign it:
- bar stool upholstered in smooth BURGUNDY faux leather (PU): a deep wine red with a soft satin sheen, like images 1 and 2. Not bright red, not pink, not brown, not velvet, not fabric;
- a curved, enveloping BACKREST in one padded piece: low and narrow where it rises from the back of the seat, it widens upward into two rounded WINGS that flare outward at the top corners, so seen from the front its outline is like a wide rounded cup; open gaps at the sides between the backrest and the seat;
- a thick padded SEAT cushion, almost square with rounded corners and a softly rounded front edge, in the same burgundy faux leather, smooth, with no stitching pattern;
- under the seat, a single round central COLUMN in polished GOLD metal, with a small gold height-adjustment lever under the seat on one side;
- a round GOLD FOOTREST RING around the column, about one third of the way up;
- a large round, slightly domed GOLD BASE about 45 cm across.
Height adjustable by gas lift: total height from about 85 to 110 cm; backrest about 50 cm wide; seat about 43 cm deep.
No legs, no armrests, no buttons, no tufting, no stitched squares, no piping in another color, no chrome, no wood, no label, no tag, no logo, nothing that is not in the pictures."""
FINI = ("Real photograph look: smooth burgundy faux leather with a fine grain and soft creases where it bends, polished gold metal with "
        "warm soft reflections. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the base.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
SOCKET = ("a French type E socket: a square white plate with a round recessed face, exactly TWO round holes side by side in its middle "
          "and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock; nothing between the two holes, nothing below them "
          "at 6 o'clock, no metal clips on the sides, no slot, no rectangular pins: not a German, British or American socket")
DECOR = f"""THE KITCHEN (decor D1, "Cuisine sauge")
Kitchen with matte sage-green lower cabinets and no wall cabinets, one long solid oak open shelf with cream ceramics, white zellige backsplash, a sage-green island with a thick oak worktop, light oak wide-plank floor, soft frontal daylight.
In detail: a kitchen island about 92 cm high, its front in matte SAGE GREEN flat panels, topped with a thick solid oak worktop. Behind it: matte sage-green lower cabinets with slim brass knobs and no wall cabinets, a glossy white zellige backsplash, and one long solid oak open shelf holding a few cream ceramics. Light oak wide-plank floor. On the island worktop, two objects only: an empty white ceramic bowl near its LEFT end and a clear glass carafe of water near its RIGHT end. One white French wall socket (round, with two round holes, European style) on the white zellige backsplash just above the back worktop, on the right: {SOCKET}. No food anywhere: no fruit, no bread, no bowl of food.
Soft daylight from an off-frame source on the LEFT, soft shadows of the stools on the oak floor. The burgundy and gold stools stand out richly against the sage green."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools, and no other stool in the image, standing side by side along the front of the sage-green island, about one stool-width apart, both in a three-quarter front view, so the winged backrests, the seats and the gold columns read clearly.
- The camera is NOT facing the island: it stands about 25 degrees to the RIGHT of the island's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6. The island front recedes gently toward the LEFT of the image.
- Both stools fully visible from the top of the backrest down to the gold base, nothing cropped. Together they fill about 55% of the image width (NOT more) and about 60% of its height, centered.
- The top edge of the worktop sits about one third down from the top of the image; the oak shelf with its ceramics shows on the wall behind. The oak floor fills the lower quarter.
- The seats are set about 27 cm below the worktop; the top of each backrest wing stays just under the worktop edge.
- The French wall socket on the backsplash is in focus enough to read: {SOCKET}.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see the curve of the winged backrest, the side of the seat, the gold lever, the gold column, the footrest ring and the base.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole cup-shaped backrest and the front of the seat.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the bases.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE stool on a seamless pure white background, no props, at its LOWEST height.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the backrest, of the seat and of the base reads clearly.
- SMALL in the frame: about 40% of the image width and 70% of the image height. Its axis at about 42% of the width. Top of the backrest at about 15% from the top; bottom of the base at about 85% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-simili'] = """Use the 2 attached images ONLY as material reference: supplier pictures of the stool. Image 1 = close-up of the backrest and the seat in burgundy faux leather. Image 2 = the stool alone. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of the place where the curved backrest meets the seat.

COMPOSITION
- The inner curve of one backrest wing fills the upper left of the frame, sweeping down toward the seat; the softly rounded back edge of the padded seat cushion crosses the lower part of the frame. Smooth burgundy faux leather everywhere, its fine grain readable.
- Macro lens, shallow depth of field: the curve where the backrest meets the seat is sharp, the far edges melt into blur. Soft directional light from the upper left, a soft satin sheen on the curves.

THE MATERIAL
- Burgundy faux leather (PU), deep wine red, fine grain, soft satin sheen, gentle creases where it bends; NOT velvet, NOT fabric, NOT bright red.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: the curved backrest rising from the back of the seat, the thick seat cushion edge-on, the gold lever under the seat, the straight gold column, the footrest ring seen edge-on as a thin horizontal gold bar, the domed base flat on the floor.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the stool: the winged backrest and the seat.

COMPOSITION
- Seamless pure white background. Close crop: only the backrest and the seat, plus the top of the gold column and the lever at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right wing of the backrest and the right part of the seat go OUT of frame on the right (about one fifth of their width); the left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 72% from the top.
- Three-quarter front view, turned about 25 degrees to the left; camera a little above the seat, looking slightly down onto it. 100 mm lens, f/8. Soft studio light.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool, PERFECTLY FRONTAL, symmetrical: the cup-shaped backrest with its two wings, the front of the seat, the gold column, the footrest ring and the round base.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-trois-quarts-droite'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool in THREE-QUARTER FRONT view from the OTHER side: turned about 35 degrees to the RIGHT, so we see its front and its LEFT side.
- Slightly left of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down, so the top of the seat is visible.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['10-gros-plan-pied'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the LOWER PART of the stool, like image 3: the gold column, the lever, the footrest ring and the base.

COMPOSITION
- Close crop, three-quarter view: the underside of the burgundy seat at the very top edge, the small gold lever, the polished gold column, the round gold footrest ring, the large domed gold base on the floor.
- The stool is BIG and cut by the frame: the top of the image cuts the seat; the base sits at the bottom with a little white space under it.
- Camera at the height of the footrest ring. 100 mm lens, f/8. Seamless pure white background, large soft studio light, warm soft reflections in the gold.

{PRODUIT}

{REGLES}"""
T['11-trois-quarts-avant'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool in THREE-QUARTER FRONT view: turned about 35 degrees to the LEFT, so we see its front and its RIGHT side.
- Slightly right of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['12-situation'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, the second lifestyle image of an e-commerce product page. Same kitchen and same stools as the first image, another framing.

COMPOSITION
- This time the camera stands about 35 degrees to the LEFT of the island's front axis, a little above seat height, 35 mm lens, f/4: the sage-green island front recedes toward the RIGHT of the image.
- ONE stool in a three-quarter view, close to the camera, standing against the island, its seat under the edge of the oak worktop; a second identical stool further along the SAME island, smaller in the image. Both fully visible from the top of the backrest down to the base, nothing cropped.
- The front stool fills about 35% of the image width and about 60% of its height, slightly left of center; the front stool is sharp, the far end of the island blurs softly.
- The seats are set about 27 cm below the worktop.
- No text, no card, no label anywhere: a plain lifestyle photograph.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
