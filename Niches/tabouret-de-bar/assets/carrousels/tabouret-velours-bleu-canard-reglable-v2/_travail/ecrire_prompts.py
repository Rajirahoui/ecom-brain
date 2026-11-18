# Écrit les prompts du carrousel v2 du tabouret de bar velours bleu canard réglable (Temu 609508654999146), décor D5.
# Fait sur le PC le 18-11. Même structure que ../../tabouret-chenille-terracotta-65-cm-lot-4-v2/_travail/ecrire_prompts.py (PC),
# elle-même issue du transparent, du cannage et du gris (Mac) ; le pied (vérin, manette, anneau, socle disque) reprend le bloc
# du velours bordeaux réglable (../../tabouret-velours-bordeaux-reglable-v2/_travail/ecrire_prompts.py, Mac).
#
# Pas d'avis et pas de photo client (0 avis). Le fournisseur n'a que des rendus : deux tabourets sur fond blanc (galerie/01, 05),
# une planche de cotes (galerie/04) et des scènes avec des personnes (galerie/02, 03, detail/05, 06).
# Vue de dos réelle : le tabouret de droite de galerie/02, vu de trois-quarts arrière (dos du dossier lisse) ; recadré sans les
# personnes (un bout de jambe reste au bord gauche : le prompt dit de l'ignorer). Les images 9 et 10 restent des vues de dos.
# Image 12 = 2e photo en situation, sans texte (12-situation).
# ⛔ Pivot 360° annoncé par le fournisseur : jamais repris (règle de Raji).
#
# Décor D5 « Noyer et plan blanc » : 2e usage. Le 1er, le velours bleu à dossier haut (../../tabouret-velours-bleu-dossier-haut-v2/),
# avait la péninsule vue de face, un vase d'eucalyptus et une carafe, le frigo à DROITE. Ici : appareil de biais (30 degrés sur la
# gauche), frigo à GAUCHE, d'autres objets (plateau rond en noyer avec une cruche blanche, romarin en pot de terre cuite).
# Réglable de 60 à 82 cm : péninsule à 90 cm, assises vers 62-65 cm (le vérin est réglé bas).
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached images ONLY as product reference; ignore everything else, only the stool matters. "
        "Image 1 = supplier picture of two identical stools on white: the exact shape and the TRUE duck-blue (teal) color. "
        "Image 2 = supplier picture of the same pair from slightly different angles. "
        "Image 3 = supplier close-up of the backrest and the seat: the vertical channel stitching of the backrest and the soft velvet.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (
    " Image 4 = supplier picture of the SAME model seen from behind, three-quarter rear view, in a kitchen (ignore the kitchen and "
    "the bit of a person's leg at the left edge): use it for the back only.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the pictures, do not redesign it:
- bar stool upholstered in soft short-pile VELVET in a deep DUCK BLUE (teal): a blue-green like image 1, a little lighter where the light grazes the pile, deeper in the hollows. Not navy, not turquoise, not emerald green, not grey;
- a rounded BACKREST shaped like a half-moon: its top edge is one smooth continuous arc, its sides curve forward and wrap around the back of the seat; its front face is marked with THREE straight VERTICAL stitched channels (four soft vertical panels), from the top edge down to the seat; its outer back is plain smooth velvet;
- a separate thick padded SEAT cushion, about 43 cm wide and 40 cm deep, with a softly rounded front and straight padded sides, set in front of the backrest, with a fine seam along its edge;
- MATTE BLACK metal underneath: a small black mounting plate under the seat, a slim black height lever sticking out under the seat on one side, one matte black gas-lift column, a ROUND matte black FOOTREST RING set toward the front of the column and fixed to it by two short arms, a wide, gently domed round matte black DISC BASE about 38.5 cm across.
Seat height adjustable from 60 to 82 cm, total height 84 to 106 cm, backrest about 26 cm high.
No legs, no armrests, no chrome, no gold, no buttons, no quilting squares, no piping in another color, no label, no tag, no logo, nothing that is not in the pictures."""
DOS = ("SEEN FROM BEHIND (image 4): the outer back of the half-moon backrest is one smooth, plain, rounded surface of duck-blue velvet, "
       "with no stitching, no seam down the middle and no handle; its sides curve around the seat; below it, the back of the seat "
       "cushion, the black mounting plate, the black column, the lever, the footrest ring and the black disc base.")
FINI = ("Real photograph look: true soft velvet with a short dense pile and a gentle sheen that shifts with the light, soft puffiness "
        "between the stitched channels, matte black powder-coated metal. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the base.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
SOCKET = ("a French type E socket: a square white plate with a round recessed face, exactly TWO round holes side by side in its middle "
          "and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock; nothing between the two holes, nothing below them "
          "at 6 o'clock, no metal clips on the sides, no slot, no rectangular pins: not a German, British or American socket")
DECOR = f"""THE KITCHEN (decor D5, "Noyer et plan blanc")
Ordinary family kitchen with walnut-veneer cabinets and slim brass handles, a walnut peninsula with a thin white worktop, large light-grey floor tiles, neutral daylight, a fridge partly visible on the side.
In detail: along the back wall, walnut-veneer lower cabinets with slim brass bar handles and a thin white worktop, a plain white wall above them; in front, a walnut-veneer peninsula, about 90 cm high, with a thin white worktop that overhangs a little on the side facing the camera, joined to the back cabinets on the RIGHT. A plain white fridge with no logo and nothing stuck on it is partly visible at the LEFT edge. On the peninsula worktop, two objects at most: a round walnut tray holding a white ceramic jug at the LEFT, and a small rosemary plant in a plain terracotta pot at the RIGHT. Large light-grey floor tiles with a plain skirting board. One white French wall socket (round, with two round holes, European style) on the plain white wall just above the back worktop: {SOCKET}. No food anywhere: no fruit, no bread, no bowl of food.
Neutral soft daylight from an off-frame source on the left, soft shadows of the stools on the floor. The duck-blue velvet stands out clearly against the warm walnut."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools standing side by side along the front of the walnut peninsula, about one stool-width apart, both in a three-quarter front view, so the stitched front of each backrest faces the camera.
- The camera is NOT facing the peninsula: it stands about 30 degrees to the LEFT of its front axis, at seat height, about 3 m away, 35 mm lens, f/5.6. The peninsula front recedes gently toward the right of the image, toward the back cabinets.
- Both stools fully visible from the top of the backrest down to the round base, nothing cropped. Together they fill about 60% of the image width (NOT more) and about 70% of its height, centered.
- The top edge of the peninsula worktop sits about one third down from the top of the image; the back cabinets, their brass handles and the white wall with the French socket behind. The floor fills the lower quarter.
- The gas lifts are set low: the seats are about 27 cm below the worktop, like at a real 90 cm kitchen peninsula; the top of each backrest stays just under the worktop edge.
- The French wall socket above the back worktop is in focus enough to read: {SOCKET}.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap, like image 1:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the side of the half-moon backrest wrapping around the seat, the lever, the footrest ring and the disc base.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole stitched front of the backrest and the seat are visible.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the bases.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props, the gas lift at its LOWEST position.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the backrest, of the seat and of the disc base reads clearly.
- SMALL in the frame: about 45% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the backrest at about 15% from the top; bottom of the base at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-velours'] = """Use the 2 attached images ONLY as material reference. Image 1 = supplier close-up of the backrest: duck-blue velvet with its vertical stitched channels. Image 2 = supplier close-up of the backrest and the seat. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this duck-blue velvet on the backrest.

COMPOSITION
- The velvet fills the whole frame, edge to edge. No whole stool, no object.
- One straight VERTICAL stitched channel line runs down the frame, a little left of center, the two soft padded panels on each side of it gently puffing out; at the bottom, the rounded edge of the seat cushion crosses the frame.
- Macro lens, shallow depth of field: the stitched line is sharp, the edges melt into blur. Soft directional light from the upper left, grazing the pile so the velvet shows its soft sheen and the direction of its pile.

THE MATERIAL
- Soft short-pile VELVET in deep DUCK BLUE (teal): blue-green, lighter where the light grazes the pile, deeper in the hollows. Not navy, not turquoise, not emerald, not grey. Crisp straight stitching in matching thread.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: the seat cushion seen edge-on as a thick blue slab; the backrest seen from its side as a curved blue shape rising behind the seat, leaning back slightly; under the seat, the black mounting plate and the lever; the black column straight down the middle; the footrest ring seen edge-on as a thin horizontal black bar sticking out toward the RIGHT (the front), at about one third of the column height; the domed black disc base seen edge-on.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the backrest and the seat.

COMPOSITION
- Seamless pure white background. Close crop: only the backrest, the seat cushion and, at the bottom edge, the black mounting plate, the lever and the top of the column.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right side of the backrest and of the seat go OUT of frame on the right (about one fifth of the width is cut off); the left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Three-quarter front view, turned about 25 degrees to the left, like image 3; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the vertical stitched channels, the velvet pile and the seam along the seat edge.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical: the stitched front of the half-moon backrest and the seat facing the camera, the column straight down the middle, the footrest ring seen as a flat ellipse in front of it, the disc base below; the lever sticks out on one side.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the smooth, plain, rounded back of the half-moon backrest.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view like image 4: the smooth rounded back of the backrest and the back of the seat cushion beyond it.
- The stool is BIG and cut by the frame: the left part of the backrest goes out of frame on the LEFT edge; the bottom of the image cuts a little under the seat, showing the black mounting plate, the lever and the top of the column. The right side of the backrest is fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp velvet pile.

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
- This time the camera stands about 35 degrees to the RIGHT of the peninsula's front axis, a little above seat height, 35 mm lens, f/4: the peninsula front recedes toward the LEFT of the image, toward the white fridge.
- ONE bar stool in a three-quarter view, close to the camera, standing against the peninsula, its seat just under the overhang of the white worktop; a second identical stool further along the SAME peninsula, also against it, smaller in the image. No other stool. Both fully visible from the top of the backrest down to the base, nothing cropped.
- The front stool fills about 40% of the image width and about 65% of its height, slightly right of center; the front stool is sharp, the far end of the peninsula blurs softly.
- The seats are about 27 cm below the worktop; the top of each backrest stays just under the worktop edge.
- No text, no card, no label anywhere: a plain lifestyle photograph.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
