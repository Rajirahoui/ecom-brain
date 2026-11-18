# Écrit les prompts du carrousel v2 du tabouret de bar transparent à pieds noirs, assise fixe à 65 cm (Temu 609855205152024), décor D7.
# Fait sur le PC le 18-11. Copie de ../../tabouret-transparent-pieds-chromes-66-cm-v2/_travail/ecrire_prompts.py (même vendeur, même
# coque), elle-même copie du cannage puis du gris : seuls le bloc produit, la matière de l'image 4, le décor, les références et les
# cadrages des images 9 et 10 changent. Ce modèle n'a ni renfort en X chromé ni anneau : un cadre plat noir sous l'assise, quatre pieds
# ronds effilés en métal noir mat, un repose-pieds rectangulaire à quatre barres décalées en hauteur (detail/04, galerie/07 et 08).
#
# Décor D7 « Carreaux ciment » : 2e usage (rotation reprise au plus ancien, _production-v2.md). Le 1er usage, le simili rouge
# (../../tabouret-simili-rouge-reglable-v2/), avait une table haute de 105 cm vue de face, une crédence à fleurs grises, un grand
# strelitzia en pot de terre cuite, une plante et une carafe sur la table. Ici, pour que les deux images 1 ne se ressemblent pas :
# assise fixe à 65 cm, donc un plan en chêne à hauteur de comptoir (92 cm) ; appareil de biais (30 degrés sur la gauche) ; carreaux
# ciment géométriques noir et blanc à motif d'étoiles ; crédence en zellige gris ; théière noire sur planche ronde et pothos retombant.
#
# Pas d'avis sur la fiche Temu (0 avis) : image 12 = 2e photo en situation, sans texte (12-situation), même cuisine, autre cadrage.
# Pas de vue de dos réelle chez le fournisseur (aucune photo de l'arrière) : pas de dos inventé, les images 9 et 10 montrent deux
# autres positions vues sur les vraies photos : 9 = trois-quarts vu d'en haut (angle de galerie/06 et detail/01), 10 = gros plan des
# pieds et du repose-pieds (galerie/07).
# Hauteur du plan : 92 cm, assise fixe 65 cm + 27 cm, dans le plan conseillé de la fiche (90 à 95 cm).
# Le haut du dossier (101,6 cm) dépasse le plan d'environ 10 cm.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference; ignore their rooms, walls, curtains and objects, and ignore any plain "
        "grey rectangle in a corner: only the stool matters. "
        "Photo 1 = supplier photo of two identical stools at a kitchen counter, three-quarter front view: the exact shape, and how CLEAR "
        "the shell really is (the counter and the floor are seen through it, sharp and with no tint). "
        "Photo 2 = supplier side view of the same stool on a plain background: the profile of the shell, the four tapered black legs and "
        "the two staggered bars of the footrest frame. "
        "Photo 3 = supplier close-up of the shell: crystal-clear plastic, its smooth rounded rim, a bolt with a small round spacer in the "
        "seat, and the black legs with their small joint under the seat.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- bar stool with a one-piece moulded SHELL in CRYSTAL-CLEAR, COLOURLESS transparent plastic, like photos 1 and 3: whatever is behind it is seen through it, sharp and undistorted. Not frosted, not milky white, not tinted: no smoky grey, no blue, no amber, no pink. The shell is only revealed by its edges (a thin bright line along its rim, a fine grey outline) and by a few soft natural highlights on its curves;
- the shell is a Scandinavian bucket shape: a medium-high backrest, a little wider at the top, with a softly rounded top edge and slightly flared sides, flowing in one continuous curve into a shallow dished seat; the front edge of the seat rolls down slightly; the shell is thin, about 4 mm, with a smooth rounded rim all around. No cushion, no holes, no handle, no pattern. A few small bolt heads with small round silver spacers show through the seat;
- under the seat, seen THROUGH the clear plastic: a flat MATTE BLACK metal mounting frame, with a short round black socket at each of its four corners;
- FOUR slim straight round legs in MATTE BLACK powder-coated metal, plugged into the four sockets, a little thicker at the top and TAPERING toward the floor, splaying slightly outward, so the feet stand a little wider apart than the seat; each leg has a small joint a few centimetres under the seat; small black end caps;
- a RECTANGULAR FOOTREST FRAME of four thin round matte black bars linking the four legs low down: the two side bars sit a little HIGHER than the front and back bars (staggered, like photo 2), the front bar about 17 cm above the floor.
Seat height 65 cm, total height 101.6 cm: the top of the backrest is about 37 cm above the seat. Seat 43 cm wide, 38 cm deep.
No armrests, no swivel, no gas lift, no central column, no X brace, no round ring, no cushion, no colour, no chrome, no gold, no wood, no label, no tag, no logo, nothing that is not in the photos."""
FINI = ("Real photograph look: perfectly clear colourless plastic, the background seen sharp through it, only a thin bright rim line "
        "and a few soft natural highlights where its curves catch the light (no invented reflections, no window reflection, no rainbow "
        "sheen, no tint, no frosting); matte black powder-coated metal with a soft satin sheen. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
SOCKET = ("a French type E socket: a square white plate with a round recessed face, exactly TWO round holes side by side in its middle "
          "and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock; nothing between the two holes, nothing below them "
          "at 6 o'clock, no metal clips on the sides, no slot, no rectangular pins: not a German, British or American socket")
DECOR = f"""THE KITCHEN (decor D7, "Carreaux ciment")
Kitchen with a black, white and grey geometric cement-tile floor, a solid wood bar table on black metal legs, patterned tile backsplash behind, a few plants, neutral daylight.
In detail: in front, a long counter-height table in SOLID OAK, a thick natural oak top about 92 cm high, standing on two slim BLACK metal rectangular leg frames, placed in front of the back wall. Behind it, along the back wall: plain matte white lower kitchen cabinets with thin black handles and a white quartz worktop, a backsplash of small glossy GREY zellige tiles, plain white wall above with one floating oak shelf holding a few white and black ceramics (two bowls, a small jug). The floor: CEMENT TILES in a black, white and grey geometric STAR pattern (eight-point stars and crosses), matte, clearly patterned, with a plain white skirting along the walls. A tall leafy green plant (a fiddle-leaf fig) in a plain matte black pot on the floor at the right end of the table. On the oak table top, two objects at most: a small black cast-iron teapot on a round oak board at the LEFT end, and a small trailing pothos in a white ceramic pot at the RIGHT end. One white French wall socket (round, with two round holes, European style) low on the white wall, just above the skirting, on the LEFT side of the image: {SOCKET}. No food anywhere: no fruit, no bread, no bowl of food.
Neutral soft daylight from an off-frame source on the left, soft shadows of the stools on the tiles. Through the clear shells of the stools, the cement-tile pattern and the oak table are seen sharp, with no tint."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere, not even in the clear plastic.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-table-haute-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools standing side by side along the front of the oak counter-height table, about one stool-width apart, both in a three-quarter front view, so the inside of each clear shell faces the camera.
- The camera is NOT facing the table: it stands about 30 degrees to the LEFT of the table's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6. The table front recedes gently toward the right of the image.
- Both stools fully visible from the top of the backrest down to the black feet, nothing cropped. Together they fill about 60% of the image width (NOT more) and about 70% of its height, centered.
- The top edge of the oak table sits about one third down from the top of the image, the grey zellige backsplash and the oak shelf with ceramics above it on the back wall. The cement-tile floor fills the lower quarter, its star pattern clearly visible, also THROUGH the clear seats.
- The seats are about 27 cm below the table top, like real stools at a 92 cm counter; the top of each clear backrest rises about 10 cm above the table edge, like photo 1.
- The French wall socket low on the wall, on the left, is in focus enough to read: {SOCKET}.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the side of the clear shell, two tapered black legs on that side and the footrest frame with its staggered bars.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole inside of the clear backrest and the seat are visible.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the seat, of the footrest frame and of the two front legs reads clearly.
- SMALL in the frame: about 45% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the backrest at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-coque'] = """Use the 2 attached photos ONLY as material reference. Photo 1 = supplier close-up of the front of the seat: crystal-clear colourless plastic with a smooth rounded rim, a bolt with a small round spacer, black legs seen through it. Photo 2 = supplier close-up of the whole shell. That is the exact material to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this clear plastic shell and its rim.

COMPOSITION
- The clear plastic fills the whole frame, edge to edge. No whole stool, no object.
- The smooth rounded RIM of the front of the seat crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom: its 4 mm thickness reads as a thin bright line with a fine grey edge on each side.
- Above the rim: the smooth clear surface of the seat with one small bolt head and its round silver spacer; seen THROUGH it, slightly out of focus, the top of one matte black leg in its black socket. Below the rim, plain soft white.
- Behind the plastic, a plain soft white to very pale grey studio background, so the clearness reads.
- Macro lens, shallow depth of field: the rim is sharp, the top melts into blur. Soft directional light from the upper left.

THE MATERIAL
- Crystal-clear, colourless, glossy smooth plastic. NOT frosted, NOT milky, NOT tinted (no blue, no grey smoke, no amber), no scratches, no bubbles, no rainbow sheen; only the soft natural highlights of its curves.
- Matte black powder-coated metal with a soft satin sheen.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT, like photo 2.
- STRICT 90-degree side view, like a technical side elevation: we see the clear shell from the side, an L shape whose backrest leans back slightly, its side outline crisp; the black mounting frame under the seat seen edge-on as a thin black bar; only TWO legs, the front leg splaying down to the RIGHT and the rear leg splaying down to the LEFT (the two far legs hidden exactly behind them); the footrest seen from the side as TWO thin horizontal black bars at two slightly different heights, low between the two legs; the black end caps.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the clear backrest and the clear seat.

COMPOSITION
- Seamless pure white background. Close crop: only the clear shell, plus the black mounting frame under the seat and the very top of the black legs at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right side of the backrest and of the seat go OUT of frame on the right (about one fifth of the shell's width is cut off); its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the rounded rim of the shell, the clearness of the plastic, the small bolt heads with their round spacers, and the black frame and leg sockets seen through the seat.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical: the whole inside of the clear backrest and the seat facing the camera, the two front legs splaying symmetrically with the two rear legs visible between them, the front bar of the footrest straight and horizontal, the back bar seen just above it through the gap.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-vue-plongeante'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in a THREE-QUARTER FRONT view seen FROM ABOVE: turned about 35 degrees to the RIGHT, so we see its front and its LEFT side, and the camera stands well above the seat, looking down at about 35 degrees.
- From this high angle the whole dished seat and the inside of the backrest read clearly; through the clear seat, the black mounting frame and the four leg sockets are seen from above; the four tapered legs and the rectangular footrest frame spread below.
- Slightly left of center, fully visible, filling about 75% of the image height.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['10-gros-plan-pieds'] = """Use the 3 attached photos ONLY as product reference; ignore their rooms, walls and objects, and ignore any plain grey rectangle in a corner. Photo 1 = supplier close-up of the legs: the four tapered matte black legs, the flat black mounting frame under the clear seat, and the rectangular footrest frame whose side bars sit a little higher than the front and back bars. Photo 2 = supplier photo of two whole stools, three-quarter view. Photo 3 = supplier side view of the same stool.

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the LEGS and the FOOTREST of the bar stool.

COMPOSITION
- Close crop in a three-quarter front view, like photo 1: the four tapered black legs splaying down to the floor and the rectangular footrest frame low between them, with its four thin black bars at two heights; the small black end caps on the floor.
- The stool is BIG and cut by the frame: the top edge of the image cuts just under the clear seat, showing only its front rim, the black mounting frame and the leg sockets; the bottom of the image shows the feet on the floor.
- Seamless pure white background, large soft studio light from the front left, soft contact shadows under the feet. 100 mm lens, f/8. Crisp metal.

THE PRODUCT, kept EXACTLY identical to the photos: matte black powder-coated round legs, a little thicker at the top and tapering toward the floor, each with a small joint a few centimetres under the seat; a rectangular footrest frame of four thin round matte black bars, the two side bars a little higher than the front and back bars, the front bar about 17 cm above the floor; small black end caps; above, the crystal-clear colourless plastic seat with its black mounting frame seen through it. No chrome, no round ring, no wood, no cross brace between the legs other than the footrest bars.

RULES
No text, no numbers, no logo, no watermark, no person.
Real photograph look: matte black powder-coated metal with a soft satin sheen; perfectly clear colourless plastic. Not a 3D render."""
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
- This time the camera stands about 35 degrees to the RIGHT of the table's front axis, a little above seat height, 35 mm lens, f/4: the oak table front recedes toward the LEFT of the image.
- ONE bar stool in a three-quarter view, close to the camera, standing against the oak table, its seat just under the edge of the table top; a second identical stool further along the SAME table, also against it, smaller in the image. Both fully visible from the top of the backrest down to the black feet, nothing cropped.
- The front stool fills about 40% of the image width and about 65% of its height, slightly right of center; the front stool is sharp, the far end of the table blurs softly. The fiddle-leaf fig in its black pot stands at the right edge, partly cut.
- Through the clear shell of the front stool, the black, white and grey star pattern of the cement tiles is clearly seen, sharp, with no tint.
- The seats are about 27 cm below the table top; the top of each clear backrest rises about 10 cm above the table edge.
- No text, no card, no label anywhere: a plain lifestyle photograph.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
