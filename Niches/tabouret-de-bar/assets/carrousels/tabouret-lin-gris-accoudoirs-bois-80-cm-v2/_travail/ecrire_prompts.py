# Écrit les prompts du carrousel v2 du tabouret de bar en tissu aspect lin gris à accoudoirs, pieds en hêtre, assise fixe à 80 cm,
# lot de 2 (Temu 603746419486250), décor D27. Fait sur le PC le 21-11.
# Même structure que ../../tabouret-chenille-terracotta-65-cm-lot-4-v2/_travail/ecrire_prompts.py (PC, 18-11), issue du transparent
# à pieds noirs, du cannage et du gris (Mac) : seuls le bloc produit (PRODUIT, DOS, FINI), la matière de l'image 4, le décor et les
# références changent. Les images 1 et 12 sont adaptées à une table haute (pas d'îlot), comme le pliant noir 80 cm (D4, PC).
#
# Références : galerie/01 (fournisseur, deux tabourets de trois-quarts sur fond blanc) ; trois photos clients du coloris
# « gris foncé » (le seul de la fiche) : avis n° 1 (001-1, trois-quarts avant, recadrée sans le filigrane de l'appareil),
# avis n° 2 (002-1, de côté, et 002-2, trois-quarts ARRIÈRE). Vraie vue de dos (002-2) : les images 9 et 10 restent des vues de dos.
# Image 12 : vrai avis n° 5 (5 étoiles, gris foncé) « très bonne qualité identique à la photo » : carte d'avis sur 12-fond-avis.
#
# Décor D27 « Table haute de salle à manger », 2e usage en carrousel (1er : pliant noir à dossier 60 cm, table en chêne clair vue de
# face, affiche terracotta, lanterne boule en papier, olivier, vase de branches sèches et deux livres ; une copie du velours gris à
# accoudoirs l'a aussi pris : table en noyer, affiche vert sauge, pichet d'anémones, bol en bois). Ici, pour s'en distinguer :
# appareil de biais (30 degrés à GAUCHE de l'axe de la table, qui fuit vers la droite), table en chêne fumé, affiche bleu nuit et
# gris, suspension en papier plissé en dôme, ficus lyrata dans un panier en jonc, cruche blanche avec de l'eucalyptus et bougeoir en
# laiton sur la table, lumière venant de la droite.
# Hauteur de la table : 106 cm, assise fixe 80 cm + 26 cm, dans le plan conseillé de la fiche (104 à 109 cm).
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached images ONLY as product reference; ignore everything around the stool in them, only the stool matters. "
        "Image 1 = supplier picture of two identical stools in three-quarter front view on white: the exact shape of the tub shell, "
        "the armrests, the seat cushion, the beech legs with their black sockets and the square black footrest. "
        "Image 2 = real customer photo of the same stool, three-quarter front view: its TRUE medium grey color, the thick seat "
        "cushion, the light beech legs and the square black footrest frame. "
        "Image 3 = real customer photo of the same stool seen from the side: the profile of the shell and of the armrests.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (
    " Image 4 = real customer photo of the SAME model seen from behind, three-quarter rear view: use it for the back only.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the pictures, do not redesign it:
- bar stool with a TUB-SHAPED upholstered SHELL in a MEDIUM GREY linen-look fabric: a neutral mid grey, finely heathered, with a visible fine woven texture, matte, like images 2 and 3. Not light grey, not charcoal, not beige, not blue;
- the shell is ONE smooth, thick, padded piece with softly rounded edges: a rounded backrest that curves around on both sides and slopes gently down into two low padded ARMRESTS, which end at the front with rounded, slightly flared ends; its outside is plain and smooth, with only fine seams along its rounded top edge;
- inside the shell, a separate THICK padded SEAT CUSHION, about 39 cm wide and 37 cm deep, in the same grey fabric, with softly rounded corners and a neat seam along its edge; it rests on the flat bottom of the shell, whose grey rim shows just below the cushion at the front;
- four straight round legs in LIGHT NATURAL BEECH wood, tapering slightly toward the floor and splayed outward; at the top of each leg, a short BLACK metal socket where the leg meets the underside of the shell; small non-slip pads under the feet;
- a SQUARE FOOTREST FRAME of slim round MATTE BLACK metal tube with rounded corners, fixed to the inner side of the four legs, about 27 cm above the floor.
Seat height 80 cm, total height 100 cm: the top of the backrest is about 20 cm above the seat. Footprint about 55 × 48 cm.
No swivel, no gas lift, no central column, no chrome, no gold, no buttons, no tufting, no quilting, no stitched squares, no contrasting piping, no label, no tag, no logo, nothing that is not in the pictures."""
DOS = ("SEEN FROM BEHIND (image 4): the convex, rounded back of the tub shell in the same medium grey fabric, smooth and plain, with a "
       "fine seam along its top edge where the inner and outer fabric meet and two vertical seams, one near each side, running down "
       "the back; the outer sides of the armrests curving forward; under the shell, the four beech legs with their black sockets and "
       "the square black footrest frame.")
FINI = ("Real photograph look: matte grey linen-look woven fabric with a fine heathered weave and soft folds of the padding (no sheen, "
        "not velvet, not leather); smooth light beech wood with a faint natural grain and a soft satin finish; matte black metal. "
        "Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
SOCKET = ("a French type E socket: a square white plate with a round recessed face, exactly TWO round holes side by side in its middle "
          "and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock; nothing between the two holes, nothing below them "
          "at 6 o'clock, no metal clips on the sides, no slot, no rectangular pins: not a German, British or American socket")
DECOR = f"""THE ROOM (decor D27, "Table haute de salle à manger")
Dining area with a solid wood high bar table in the middle of the room, a jute rug, a white wall with one framed abstract print, a paper pendant lamp above, oak floor.
In detail: a calm dining corner, no kitchen in sight. In the middle of the room, a solid SMOKED OAK high bar table, about 106 cm high: a thick rectangular top about 5 cm thick, in a warm dark brown-grey smoked oak with visible grain, on four straight square legs of the same wood. It stands on a large flat-woven natural jute rug. Behind it, about two metres back: a plain warm-white plastered wall with a plain white skirting board; on the wall, one large framed abstract print in a thin black frame, with soft curved shapes in deep navy blue, soft grey and cream only (no figure, no face, no letters). A large white PLEATED paper pendant lamp shaped like a wide flat dome (not a round lantern) hangs above the table. In the back corner, a tall fiddle-leaf fig in a woven seagrass basket stands on the floor. Light oak wide-plank floor. On the table top, two objects only: a matte white ceramic jug holding a few eucalyptus branches near its LEFT end, and a small brass candle holder with an unlit white candle near its RIGHT end. One white French wall socket (round, with two round holes, European style) low on the wall, just above the skirting board: {SOCKET}. No food anywhere: no fruit, no bread, no bowl of food.
Soft natural daylight from an off-frame source on the RIGHT, soft shadows of the stools on the rug and the floor. The grey fabric and the light beech legs of the stools stand out clearly against the dark smoked oak and the white wall."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-table-haute-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools, and no other stool in the image, standing side by side along the long side of the smoked oak high table, about one stool-width apart, both in a three-quarter front view, so the front of the tub shells, the armrests and the thick seat cushions face the camera.
- The camera is NOT facing the table: it stands about 30 degrees to the LEFT of the table's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6. The long side of the table recedes gently toward the RIGHT of the image, toward the back corner with the fiddle-leaf fig.
- Both stools fully visible from the top of the backrest down to the four feet, nothing cropped. Together they fill about 60% of the image width (NOT more) and about 65% of its height, centered.
- The top edge of the table sits about one third down from the top of the image; the pleated paper pendant hangs above it, the framed print on the wall behind. The jute rug and the oak floor fill the lower quarter.
- The seats are about 26 cm below the table top, like real bar stools at a 106 cm high table: the table top is clearly higher than the seats, and the top of each backrest stays just under the table edge.
- PROPORTIONS like image 1: TALL stools, the legs are long: the height from the floor to the seat is about one and a half times the width of the shell.
- The French wall socket low on the wall is in focus enough to read: {SOCKET}.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the curve of the shell from the backrest into the left armrest, the seat cushion, two legs on that side and the square footrest.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole front of the shell, both armrests and the seat cushion are visible.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat cushion is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the shell, of the seat cushion, of the footrest frame and of the two front legs reads clearly.
- SMALL in the frame: about 45% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the backrest at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-tissu'] = """Use the 2 attached images ONLY as material reference: real customer photos of the stool. Image 1 = close-up of the seat cushion and of the armrest: the fabric, its fine woven texture and its true color. Image 2 = the same stool, three-quarter view. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this grey fabric on the edge of the seat cushion.

COMPOSITION
- The fabric fills the whole frame, edge to edge. No whole stool, no wood, no metal, no object.
- The softly rounded front EDGE of the thick seat cushion crosses the frame in a gentle curve, from the lower left to the right edge, about one third from the bottom, with its neat seam running along it: above it, the flat top of the cushion; below it, its padded side, turning away into soft shadow.
- Macro lens, shallow depth of field: the edge and the seam are sharp, the far top of the cushion melts into blur. Soft directional light from the upper left, grazing the fabric so the weave reads.

THE MATERIAL
- Matte linen-look upholstery fabric, NOT velvet, NOT leather, NOT bouclé, NO sheen. Exact color of the customer photos: a neutral medium grey, finely heathered (lighter and darker grey threads mixed). Not light grey, not charcoal, not blue, not beige.
- Fine, slightly irregular weave visible up close, small slubs, a few tiny fibers catching the light.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: the tub shell seen from the side, its backrest rising at the left and the top of the left armrest sloping gently down toward the front; the thick seat cushion seen edge-on inside it; only TWO legs, the front one on the RIGHT and the rear one on the LEFT, each with its black socket at the top, splayed outward toward the floor (the two far legs hidden exactly behind them); the footrest frame seen edge-on as a thin horizontal black bar between the two legs, about one third of the way up.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the tub shell, its armrests and the seat cushion.

COMPOSITION
- Seamless pure white background. Close crop: only the shell with its backrest and armrests and the thick seat cushion, plus the very top of the beech legs with their black sockets at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right armrest and the right part of the shell go OUT of frame on the right (about one fifth of the shell's width is cut off); the left armrest is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat cushion about 75% from the top.
- Three-quarter front view, turned about 25 degrees to the left; camera a little above the seat, looking slightly down into the shell. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the heathered weave, the rounded edges of the shell and the seam along the cushion.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical: the front of the shell, the two armrests and the seat cushion facing the camera, the two front legs splayed symmetrically, the front bar of the square footrest horizontal.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the convex back of the tub shell, the outer sides of the armrests curving forward at each side.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view like image 4: the rounded back of the tub shell with its seams, one armrest curving forward, the seat cushion just visible beyond it.
- The stool is BIG and cut by the frame: the left side of the shell goes out of frame on the LEFT edge; the bottom of the image cuts a little under the shell, showing only the top of the beech legs with their black sockets. The right side of the shell is fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp heathered weave and seams.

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
T['12-fond-avis'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1. It will be the background of a customer review card placed in the CENTER afterwards, so the center must stay calm and empty.

COMPOSITION
- Same room as the first image: the smoked oak high table on the jute rug, the white plastered wall, the pleated paper pendant, the oak floor.
- Exactly TWO identical bar stools in front of the high table, FAR APART: one near the LEFT edge, one near the RIGHT edge, each fully visible from the top of the backrest down to the four feet, nothing cropped.
- Each stool turned about 30 degrees toward the center.
- The CENTER of the image, the middle 40% of the width, shows only the front of the smoked oak table, its top edge, the white wall above it and the rug below: no stool, no part of a stool, and no object on the table there.
- Camera a little above seat height, facing the table, 35 mm lens, f/5.6. The top edge of the table sits about one third down from the top of the image. Rug and floor in the lower quarter.
- The seats are about 26 cm below the table top; the top of each backrest stays just under the table edge.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
