# Écrit les prompts du carrousel v2 du tabouret de bar en chenille terracotta, assise fixe à 65 cm, lot de 4 (Temu 609759910563068), décor D6.
# Fait sur le PC le 18-11. Même structure que ../../tabouret-transparent-pieds-noirs-65-cm-v2/_travail/ecrire_prompts.py (PC),
# elle-même copie du transparent à pieds chromés puis du cannage et du gris (Mac) : seuls le bloc produit (PRODUIT, DOS, FINI),
# la matière de l'image 4, le décor et les références changent.
#
# Le fournisseur n'a que des rendus 3D sur fond blanc (galerie/01 à 06, detail/ = les mêmes fichiers) et aucune photo client.
# Vue de dos réelle chez le fournisseur : galerie/04, trois-quarts arrière (on voit le dos du bandeau et les deux montants noirs
# fixés derrière) : les images 9 et 10 restent des vues de dos.
# Pas d'avis sur la fiche Temu (0 avis) : image 12 = 2e photo en situation, sans texte (12-situation), même cuisine, autre cadrage.
# Lot de 4 : l'image 1 montre deux tabourets (gabarit), sans autre tabouret dans l'image.
#
# Décor D6 « Bois foncé et suspensions bois » : 2e usage (rotation reprise au plus ancien, _production-v2.md). Le 1er usage, le
# velours gris à accoudoirs (../../tabouret-velours-gris-accoudoirs-v2/), avait l'îlot vu de face, la retombée en bois à DROITE,
# un vase d'eucalyptus et une carafe. Ici : appareil de biais (30 degrés sur la droite), retombée à GAUCHE, d'autres objets (un bol
# noir en grès et un petit olivier dans un pot en terre cuite, qui reprend la couleur du tissu).
# Hauteur de l'îlot : 92 cm, assise fixe 65 cm + 27 cm, dans le plan conseillé de la fiche (90 à 95 cm).
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached images ONLY as product reference; ignore everything else, only the stool matters. "
        "Image 1 = supplier picture of four identical stools in three-quarter front view on white: the exact shape. "
        "Image 2 = supplier picture of one stool seen from the front: the round seat, the curved backrest band and the black frame. "
        "Image 3 = supplier close-up of the seat and the backrest: the TRUE terracotta color and the nubby chenille texture.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (
    " Image 4 = supplier picture of the SAME model seen from behind, three-quarter rear view: use it for the back only.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the pictures, do not redesign it:
- bar stool with a ROUND padded SEAT about 40 cm across and 5 cm thick, with straight sides and softly rounded edges, upholstered in a textured TERRACOTTA CHENILLE: a warm burnt orange-red, a soft nubby woven texture with tiny irregular loops, matte, like image 3. Not velvet, not leather, not smooth, not brown, not bright orange, not pink;
- a separate BACKREST: one wide padded horizontal BAND, about as wide as the seat and about 15 cm high, curved to follow the back, its two ends fully rounded like a pill, upholstered in the same terracotta chenille; it floats above the rear of the seat, with an open gap of about 15 cm between the seat and the band;
- the FRAME in slim round MATTE BLACK metal tube: four straight legs, slightly splayed toward the floor; the two REAR legs continue straight up past the seat as two thin black uprights, which hold the backrest band from behind (fixed to its back face, their tops just under its top edge); under the seat, a thin black metal plate with a small cross brace;
- a SQUARE FOOTREST FRAME of four thin round matte black bars linking the four legs, low, about a quarter of the seat height above the floor;
- small black end caps under the four legs.
Seat height 65 cm, total height 93 cm: the top of the backrest band is about 28 cm above the seat. Footprint about 46 × 47 cm.
No armrests, no swivel, no gas lift, no central column, no wood, no chrome, no gold, no buttons, no piping, no stitching pattern, no label, no tag, no logo, nothing that is not in the pictures."""
DOS = ("SEEN FROM BEHIND (image 4): the back face of the curved backrest band, in the same terracotta chenille, convex, with its rounded "
       "ends; the two thin black uprights run straight up the back of the band, fixed to it, and continue down as the two rear legs; "
       "under the seat, the thin black plate with its cross brace; the four black legs, the square black footrest frame and the black "
       "end caps.")
FINI = ("Real photograph look: soft, matte, nubby terracotta chenille with a visible woven texture and gentle light catching its loops "
        "(no shine, no sheen like velvet); matte black powder-coated metal with a soft satin sheen. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
SOCKET = ("a French type E socket: a square white plate with a round recessed face, exactly TWO round holes side by side in its middle "
          "and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock; nothing between the two holes, nothing below them "
          "at 6 o'clock, no metal clips on the sides, no slot, no rectangular pins: not a German, British or American socket")
DECOR = f"""THE KITCHEN (decor D6, "Bois foncé et suspensions bois")
Dark-wood kitchen, an island with a dark wood waterfall worktop dropping to the floor on one side, four small wood-and-white pendant lamps in a row, beige tiled backsplash, light stone floor tiles.
In detail: in front, a kitchen island about 92 cm high, its front clad in warm dark walnut-stained wood with fine vertical grain, topped with a thick dark walnut-stained wood worktop that turns down at its LEFT end and drops to the floor as a solid dark wood waterfall panel. Behind it, along the back wall: tall dark walnut-stained wood cabinets with flat doors and slim black handles, and a backsplash of small matte BEIGE tiles. Four small wood-and-white pendant lamps (white glass shades with a turned wooden top) hang in a row above the island. Large light beige stone floor tiles, a plain skirting board along the back wall. On the island worktop, two objects at most: a matte black stoneware bowl, empty, at the LEFT, and a small olive tree in a plain terracotta pot at the RIGHT. One white French wall socket (round, with two round holes, European style) on the dark wood waterfall panel at the LEFT end of the island, just under the worktop: {SOCKET}. No food anywhere: no fruit, no bread, no bowl of food.
Soft natural daylight from an off-frame source on the right, soft shadows of the stools on the floor. The terracotta chenille of the stools stands out warm and clear against the dark walnut wood."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools, and no other stool in the image, standing side by side along the front of the dark wood island, about one stool-width apart, both in a three-quarter front view, so the round seats and the front of the backrest bands face the camera.
- The camera is NOT facing the island: it stands about 30 degrees to the RIGHT of the island's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6. The island front recedes gently toward the LEFT of the image, toward its waterfall end, where the French wall socket sits on the dark wood panel just under the worktop.
- Both stools fully visible from the top of the backrest band down to the black feet, nothing cropped. Together they fill about 60% of the image width (NOT more) and about 65% of its height, centered.
- The top edge of the island worktop sits about one third down from the top of the image; the four pendant lamps hang above it, the dark cabinets and the beige tiles behind. The stone floor fills the lower quarter.
- The seats are about 27 cm below the worktop, like real stools at a 92 cm kitchen island; the top of each backrest band stays just under the worktop edge.
- The French wall socket is in focus enough to read: {SOCKET}.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the round seat, the curved band, one rear upright rising behind the seat, two legs on that side and the square footrest.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole front of the backrest band and the round seat are visible.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the seat, of the backrest band, of the footrest frame and of the two front legs reads clearly.
- SMALL in the frame: about 45% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the backrest band at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-chenille'] = """Use the 2 attached images ONLY as material reference. Image 1 = supplier close-up of the seat: the terracotta chenille, its nubby woven texture and its true color. Image 2 = supplier close-up of the seat and the backrest band. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this terracotta chenille on the edge of the round seat.

COMPOSITION
- The fabric fills the whole frame, edge to edge. No whole stool, no object.
- The softly rounded EDGE of the round seat crosses the frame in a gentle curve, from the lower left to the right edge, about one third from the bottom: above it, the flat top of the seat; below it, its straight padded side, turning away into soft shadow.
- Macro lens, shallow depth of field: the edge is sharp, the far top of the seat melts into blur. Soft directional light from the upper left, grazing the fabric so every tiny loop and the woven texture read.

THE MATERIAL
- Textured terracotta CHENILLE: warm burnt orange-red, matte, soft nubby woven texture with tiny irregular loops and slight tone variations from one loop to the next. Not velvet (no sheen), not leather, not smooth felt; not brown, not bright orange, not pink.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: the round seat seen edge-on as a thick terracotta slab; the backrest band seen from its end, a rounded terracotta shape above the rear of the seat with the open gap below it; only TWO legs, the front one on the RIGHT, the rear one on the LEFT continuing straight up behind the seat as the thin black upright that holds the band (the two far legs hidden exactly behind them); the footrest seen edge-on as a thin horizontal black bar, low between the two legs; the black end caps.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the backrest band and the round seat.

COMPOSITION
- Seamless pure white background. Close crop: only the backrest band, the two black uprights below it and the round seat, plus the very top of the black legs at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right end of the backrest band and the right side of the seat go OUT of frame on the right (about one fifth of the seat's width is cut off); the left end of the band is fully visible with white space on the left.
- Top of the backrest band about 12% from the top; front edge of the seat about 75% from the top.
- Three-quarter front view, turned about 25 degrees to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light, like image 3.
- Crisp detail on the chenille texture, the rounded end of the band and the round edge of the seat.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical, like image 2: the front of the backrest band and the round seat facing the camera, the two black uprights seen in the gap between band and seat, the front legs straight, the front bar of the footrest horizontal.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the convex back of the backrest band and the two black uprights running up it.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view like image 4: the back of the curved backrest band with the two black uprights fixed to it, the round seat beyond it.
- The stool is BIG and cut by the frame: the left end of the band goes out of frame on the LEFT edge; the bottom of the image cuts a little under the seat, showing only the top of the black legs. The right end of the band is fully visible with white space on the right.
- Top of the band about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp chenille texture and black metal.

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
T['12-situation'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, the second lifestyle image of an e-commerce product page. Same kitchen and same stools as the first image, another framing.

COMPOSITION
- This time the camera stands about 35 degrees to the LEFT of the island's front axis, a little above seat height, 35 mm lens, f/4: the island front recedes toward the RIGHT of the image, and the dark wood waterfall end of the island shows on the LEFT, with the French wall socket on it just under the worktop.
- ONE bar stool in a three-quarter view, close to the camera, standing against the island front, its seat just under the overhang of the worktop; a second identical stool further along the SAME island, also against it, smaller in the image. No other stool. Both fully visible from the top of the backrest band down to the black feet, nothing cropped.
- The front stool fills about 40% of the image width and about 60% of its height, slightly left of center; the front stool is sharp, the far end of the island blurs softly. Two of the pendant lamps show at the top.
- The seats are about 27 cm below the worktop; the top of each backrest band stays just under the worktop edge.
- No text, no card, no label anywhere: a plain lifestyle photograph.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
