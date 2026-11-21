# Écrit les prompts du carrousel v2 du tabouret de bar à dossier en cannage de rotin et assise en chenille noire, structure en métal
# noir, assise fixe (environ 60 cm, estimée sur photo), lot de 2 (Temu 609503017822342), décor D22. Fait sur le PC le 21-11, dans la
# session principale (Raji : pas d'agents). Structure de ../../tabouret-lin-gris-accoudoirs-bois-80-cm-v2/_travail/ecrire_prompts.py
# (PC, 21-11), elle-même issue du chenille terracotta, du transparent à pieds noirs, du cannage et du gris : seuls le bloc produit,
# la matière de l'image 4, le décor, les références et l'image 12 changent.
#
# Références : photos du fournisseur seulement (fiche sans avis ni photo client). 1 = galerie, tabouret seul de trois-quarts sur fond
# blanc ; 2 = galerie, tabouret seul dans une pièce sombre ; 3 = detail, gros plan du dossier et du coussin ; 4 = galerie, deux
# tabourets vus de DOS devant un îlot (vraie vue arrière : les images 9 et 10 restent des vues de dos) ; 6 = detail, cannage de près.
# Image 12 : aucun avis sur la fiche Temu (0 récupéré) : 2e photo en situation, sans texte (consigne de Raji du 17-11).
#
# Décor D22 « Enduit beige et rotin », déjà pris par l'original scandinave coque blanche (appareil de face, à hauteur d'assise, pampas
# et planche) et par deux copies (gris clair ; transparent pieds noirs « c-cuisine » : appareil à 30 degrés à droite, corbeille en
# rotin et vase de coton). Ici : appareil à 25 degrés à GAUCHE, un peu au-dessus de l'assise, cruche noire avec des branches d'olivier
# et petit bol en travertin, lumière de l'après-midi venant de la droite.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
P.mkdir(exist_ok=True)
REF3 = ("Use the 3 attached images ONLY as product reference; ignore everything around the stool in them, only the stool matters. "
        "Image 1 = supplier picture of the stool alone in three-quarter front view on white: the exact shape of the black metal frame, "
        "the legs, the square footrest, the thick black seat cushion and the cane backrest. "
        "Image 2 = supplier picture of the same stool in a room, three-quarter view: its proportions and the true colors. "
        "Image 3 = supplier close-up of the cane backrest and of the black chenille cushion: the cane weave, the flat black frame "
        "around it and the soft nubby texture of the cushion.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (
    " Image 4 = supplier picture of two of these stools seen FROM BEHIND in front of a kitchen island: use it for the back only.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the pictures, do not redesign it:
- bar stool with a slim frame of round MATTE BLACK metal tube: four straight legs, slightly splayed outward toward the floor, small round black caps under the feet;
- a SQUARE FOOTREST FRAME of the same black tube joining the four legs, about one quarter of the way up from the floor, plus a slim square black frame just under the seat;
- a THICK, square SEAT CUSHION with softly rounded corners and rounded edges, about 8 cm thick, upholstered in BLACK CHENILLE: a deep soft black with a fine nubby, slightly bouclé texture, matte, plump and soft like images 1 and 3. Not velvet, not leather, not grey;
- a RECTANGULAR BACKREST panel, wider than tall, with softly rounded corners, set above the rear of the seat with a clear gap between the panel and the cushion, leaning back very slightly and gently curved to follow the back: a FLAT MATTE BLACK frame band about 3 cm wide all around, and inside it a natural RATTAN CANE webbing in a warm honey-beige straw color, the classic open octagonal cane weave, see-through;
- the backrest is held by TWO slim black tubes that rise from the two rear corners of the seat frame and curve slightly inward to fix onto the back of the frame of the panel;
- seat height about 60 cm, total height 96.5 cm: the top of the backrest is about 36 cm above the seat.
No armrests, no swivel, no gas lift, no central column, no chrome, no gold, no wood legs, no buttons, no tufting, no piping in another color, no label, no tag, no logo, nothing that is not in the pictures."""
DOS = ("SEEN FROM BEHIND (image 4): the back of the rectangular backrest, its flat black frame and the see-through honey-beige cane "
       "webbing (the same open octagonal weave seen from the back), the two slim black tubes rising from the rear corners of the seat "
       "frame and curving inward to the back of the panel, the rear edge of the thick black chenille cushion, the four black legs and "
       "the square black footrest.")
FINI = ("Real photograph look: soft matte black chenille with a fine nubby texture and soft creases in the padding (no sheen, not velvet, "
        "not leather); natural rattan cane with slight irregularities in the strands; matte black powder-coated metal. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
SOCKET = ("a French type E socket: a square white plate with a round recessed face, exactly TWO round holes side by side in its middle "
          "and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock; nothing between the two holes, nothing below them "
          "at 6 o'clock, no metal clips on the sides, no slot, no rectangular pins: not a German, British or American socket")
DECOR = f"""THE KITCHEN (decor D22, "Enduit beige et rotin")
Kitchen with a rounded island finished in beige lime plaster and a matching worktop, three woven rattan pendants above it, plastered walls, large beige floor tiles, warm afternoon light.
In detail: a kitchen island about 88 cm high with softly ROUNDED ends, finished in warm BEIGE lime plaster with a soft hand-troweled texture, with a matching plaster worktop. Three woven rattan dome pendants hang in a row above it. Behind it: plastered beige walls and low plastered cabinets with a beige worktop, a short open oak shelf with two cream ceramics. Large beige stone floor tiles with thin joints. On the island worktop, two objects only: a matte BLACK ceramic jug with a few olive branches near its LEFT end and an empty small travertine bowl near its RIGHT end. One white French wall socket (round, with two round holes, European style) on the plastered back wall just above the back worktop, on the right: {SOCKET}. No food anywhere: no fruit, no bread, no bowl of food.
Warm afternoon light from an off-frame source on the RIGHT, long soft shadows of the stools on the beige tiles. The black frames, the black chenille and the honey cane of the stools stand out clearly against the warm beige plaster."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools, and no other stool in the image, standing side by side along the front of the rounded plaster island, about one stool-width apart, both in a three-quarter front view, so the thick black cushions and the front of the cane backrests face the camera.
- The camera is NOT facing the island: it stands about 25 degrees to the LEFT of the island's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6. The island front recedes gently toward the RIGHT of the image, toward its rounded end.
- Both stools fully visible from the top of the backrest down to the four feet, nothing cropped. Together they fill about 60% of the image width (NOT more) and about 65% of its height, centered.
- The top edge of the worktop sits about one third down from the top of the image; the three rattan pendants hang above it. The beige tiles fill the lower quarter.
- The seats are about 28 cm below the worktop, like real stools at an 88 cm kitchen island; the top of each cane backrest rises a little above the worktop edge.
- The French wall socket on the back wall is in focus enough to read: {SOCKET}.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the thick cushion, the cane backrest and its black support tubes, two legs on that side and the square footrest.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole cane backrest and the front of the cushion are visible.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat cushion is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the backrest, of the seat cushion, of the footrest frame and of the two front legs reads clearly.
- SMALL in the frame: about 45% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the backrest at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-cannage-chenille'] = """Use the 2 attached images ONLY as material reference: supplier close-ups of the stool. Image 1 = the cane webbing in its flat black frame. Image 2 = the cane backrest above the thick black chenille seat cushion. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of the lower corner of the cane backrest above the seat cushion.

COMPOSITION
- The LOWER LEFT CORNER of the backrest fills the upper two thirds of the frame: the flat matte black frame band runs along the left and along the bottom of the panel, with its softly rounded corner; inside it, the honey-beige rattan cane webbing in its open octagonal weave, sharp, each strand readable.
- In the lower third, slightly out of focus, the top of the thick black chenille seat cushion with its soft nubby texture and rounded edge.
- Macro lens, shallow depth of field: the cane and the frame corner are sharp, the cushion melts into soft blur. Soft directional light from the upper left, grazing the cane so the weave casts tiny shadows.

THE MATERIALS
- Natural rattan cane, warm honey-beige straw color, slightly irregular strands, a faint natural sheen; matte black powder-coated metal frame.
- Black chenille: deep soft black, fine nubby texture, matte, NOT velvet, NOT leather.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: the thick seat cushion seen edge-on; the cane backrest seen edge-on as a thin black frame leaning back very slightly, with its black support tube rising from the rear corner of the seat; only TWO legs, the front one on the RIGHT and the rear one on the LEFT, slightly splayed (the two far legs hidden exactly behind them); the footrest frame seen edge-on as a thin horizontal black bar between the two legs, about one quarter of the way up.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the cane backrest and the seat cushion.

COMPOSITION
- Seamless pure white background. Close crop: only the cane backrest with its black frame and support tubes and the thick black chenille seat cushion, plus the very top of the black legs at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right part of the backrest and of the cushion go OUT of frame on the right (about one fifth of their width is cut off); the left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat cushion about 75% from the top.
- Three-quarter front view, turned about 25 degrees to the left; camera a little above the seat, looking slightly down onto the cushion. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the cane weave, the flat black frame band and the nubby chenille.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical: the cane backrest and the front of the seat cushion facing the camera, the two front legs splayed symmetrically, the front bar of the square footrest horizontal.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the back of the cane backrest, the two black support tubes rising from the rear corners of the seat, the rear edge of the cushion.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view like image 4: the back of the cane backrest with its flat black frame, the two black support tubes curving up to it, the rear of the thick black cushion beyond.
- The stool is BIG and cut by the frame: the left side of the backrest and of the cushion goes out of frame on the LEFT edge; the bottom of the image cuts just under the seat, showing only the top of the black legs. The right side is fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp cane weave and chenille texture.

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
- This time the camera stands about 35 degrees to the RIGHT of the island's front axis, a little above seat height, 35 mm lens, f/4: the plaster island front recedes toward the LEFT of the image.
- ONE bar stool in a three-quarter view, close to the camera, standing against the plaster island, its seat under the edge of the worktop; a second identical stool further along the SAME island, also against it, smaller in the image. Both fully visible from the top of the backrest down to the black feet, nothing cropped.
- The front stool fills about 40% of the image width and about 65% of its height, slightly right of center; the front stool is sharp, the far end of the island blurs softly. One rattan pendant hangs at the top of the image.
- The seats are about 28 cm below the worktop; the top of each cane backrest rises a little above the worktop edge.
- No text, no card, no label anywhere: a plain lifestyle photograph.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
