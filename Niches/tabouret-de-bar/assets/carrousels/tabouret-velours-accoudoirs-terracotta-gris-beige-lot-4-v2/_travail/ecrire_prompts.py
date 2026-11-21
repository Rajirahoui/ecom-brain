# Écrit les prompts du carrousel v2 du lot de 4 tabourets de bar en velours à demi-accoudoirs, coloris mélangés (2 terracotta,
# 1 gris foncé, 1 beige), pieds fuselés en métal noir, assise fixe à 65 cm (Temu 609759910532581), décor D4. PC, 21-11.
# Structure de ../../tabouret-cannage-chenille-noire-v2/_travail/ecrire_prompts.py (PC, 21-11).
#
# Coloris : le lot mélange trois teintes. Pour les montrer toutes : image 1 = terracotta + gris foncé ; image 2 = beige + gris foncé ;
# image 3 = beige (comme les cotes du fournisseur) ; images 4, 6, 7, 8, 11 = terracotta (2 exemplaires sur 4) ; images 9 et 10 = gris
# foncé (la vraie vue de dos du fournisseur est grise) ; image 12 = terracotta + beige.
# Références (rendus du fournisseur ; aucun avis) : 1 = galerie/02 (les quatre sur fond blanc) ; 2 = galerie/03 (gris de face) ;
# 3 = galerie/06 (terracotta de près) ; 4 = galerie/04 (gris de trois-quarts ARRIÈRE : vraie vue de dos) ; 5 = galerie/05 (cotes,
# beige) ; 6 = galerie/06 (velours). Aucun avis : 12 = 2e photo en situation, sans texte.
#
# Décor D4 « Coin bar bohème », déjà pris par le gris clair (original), le pliant noir 80 cm (table en pin à 107 cm, plateau en rotin
# et tasses, pothos, de biais) et des copies (transparent « design » : 25 degrés à gauche, pampas et succulente ; simili gris
# « design-italien » du 21-11 : 15 degrés depuis la droite, cruche d'eucalyptus et plateau noir). Ici : assise à 65 cm, donc une table
# en pin à hauteur de comptoir (92 cm), appareil à 30 degrés à DROITE, cruche mouchetée d'herbes séchées et deux livres à couverture
# de lin, lumière venant de la gauche.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
P.mkdir(exist_ok=True)
REF3 = ("Use the 3 attached images ONLY as product reference; ignore everything around the stools in them, only the stools matter. "
        "Image 1 = supplier picture of the four stools of the set on white: the exact shape of the velvet shell with its half "
        "armrests, the seat cushion, the black tapered legs and the square footrest, and the three colors: terracotta, dark grey, beige. "
        "Image 2 = supplier picture of the dark grey stool seen from the front. "
        "Image 3 = supplier close-up of a terracotta stool: the velvet, the seat cushion and the rounded edge of the shell.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (
    " Image 4 = supplier picture of the dark grey stool seen from behind, three-quarter rear view: use it for the back only.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the pictures, do not redesign it:
- bar stool with a padded BUCKET SHELL upholstered in soft short-pile VELVET: a backrest of medium height, a little wider at the top with softly rounded corners, curving around on both sides and sloping down into low HALF ARMRESTS that end at the front of the seat; its outside is smooth, with a fine seam along the edges;
- a separate padded SEAT CUSHION, almost rectangular with rounded corners, in the same velvet, sitting inside the shell;
- FOUR slim round MATTE BLACK metal legs, tapering toward the floor and splayed outward;
- a SQUARE MATTE BLACK FOOTREST FRAME of slim tube joining the four legs, about one third of the way up.
Seat height 65 cm, total height 92 cm, footprint about 44 × 46 cm.
The set has three velvet colors: TERRACOTTA (a warm dusty orange-pink), DARK GREY (a deep charcoal grey) and BEIGE (a warm light cream). Each stool is in ONE color only.
No swivel, no gas lift, no central column, no wood, no gold, no chrome, no buttons, no tufting, no piping in another color, no label, no tag, no logo, nothing that is not in the pictures."""
DOS = ("SEEN FROM BEHIND (image 4): the smooth rounded back of the velvet shell, a little wider at the top, with a fine seam along its "
       "top edge, the outer sides of the half armrests curving forward, the four black legs and the square black footrest.")
FINI = ("Real photograph look: soft short-pile velvet with a gentle sheen where the light grazes it and slightly darker hollows, "
        "matte black powder-coated metal. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
SOCKET = ("a French type E socket: a square white plate with a round recessed face, exactly TWO round holes side by side in its middle "
          "and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock; nothing between the two holes, nothing below them "
          "at 6 o'clock, no metal clips on the sides, no slot, no rectangular pins: not a German, British or American socket")
DECOR = f"""THE ROOM (decor D4, "Coin bar bohème")
Small breakfast corner: a light pine high bar table against a white wall, an arched niche with shelves of ceramics and books, a woven rattan pendant above, light oak floor.
In detail: a small breakfast corner. A long counter-height table in light PINE, a thick top about 92 cm high on two pine trestle legs, set against a white wall. In the wall, an ARCHED niche with two shelves holding a few cream ceramics and a few books with plain linen spines, no text. A woven rattan pendant lamp hangs above the table. Light oak floor. On the table top, two objects only: a speckled cream ceramic jug with a few stems of dried bunny-tail grass near its LEFT end and two closed books with plain linen covers, no text, stacked near its RIGHT end. One white French wall socket (round, with two round holes, European style) on the white wall just above the table top, at its LEFT end: {SOCKET}. No food anywhere: no fruit, no bread, no bowl of food.
Soft daylight from an off-frame source on the LEFT, soft shadows of the stools on the oak floor. The velvet colors stand out warm against the white wall and the pale pine."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-table-haute-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO stools of the set, and no other stool in the image: on the LEFT a TERRACOTTA velvet stool, on the RIGHT a DARK GREY velvet stool, standing side by side along the front of the pine table, about one stool-width apart, both in a three-quarter front view, so the velvet shells, the half armrests and the seat cushions face the camera.
- The camera is NOT facing the table: it stands about 30 degrees to the RIGHT of the table's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6. The table recedes gently toward the LEFT of the image.
- Both stools fully visible from the top of the backrest down to the four feet, nothing cropped. Together they fill about 55% of the image width (NOT more) and about 60% of its height, centered.
- The top edge of the table sits about one third down from the top of the image; the arched niche and the rattan pendant show above it. The oak floor fills the lower quarter.
- The seats are about 27 cm below the table top, like real stools at a 92 cm counter-height table; the top of each backrest stays just under the table edge.
- The French wall socket is in focus enough to read: {SOCKET}.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO stools of the set on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT: the BEIGE velvet stool, turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the curve of the shell into the left half armrest, the seat cushion, the legs and the footrest.
  - RIGHT: the DARK GREY velvet stool, almost facing the camera, turned about 10 degrees to the left: the whole front of the shell, both half armrests and the seat cushion.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat cushion is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE BEIGE velvet stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the shell, of the seat cushion, of the footrest frame and of the two front legs reads clearly.
- SMALL in the frame: about 40% of the image width and 70% of the image height. Its axis at about 42% of the width. Top of the backrest at about 15% from the top; bottom of the feet at about 85% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-velours'] = """Use the 2 attached images ONLY as material reference: supplier pictures of the stools. Image 1 = close-up of a terracotta velvet stool. Image 2 = the four stools of the set. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of the terracotta velvet on the edge of the seat cushion.

COMPOSITION
- The softly rounded FRONT EDGE of the terracotta seat cushion crosses the frame in a gentle curve, from the lower left to the right edge, about one third from the bottom, with its fine seam; above it, the flat top of the cushion; on the right, the inside of the half armrest rising out of focus.
- Macro lens, shallow depth of field: the edge and the seam are sharp, the rest melts into blur. Soft directional light from the upper left, grazing the pile so it shows lighter and darker shades.

THE MATERIAL
- Soft short-pile velvet in TERRACOTTA, a warm dusty orange-pink; lighter where the light grazes the pile, deeper in the hollows. NOT leather, NOT linen, NOT bright orange, NOT red.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE TERRACOTTA velvet stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: the shell seen from the side, the backrest rising at the left and the half armrest sloping down toward the front; the seat cushion edge-on; only TWO black legs, the front one on the RIGHT and the rear one on the LEFT, splayed (the far legs hidden exactly behind them); the footrest frame seen edge-on as a thin horizontal black bar between them.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of a TERRACOTTA velvet stool: the shell, its half armrests and the seat cushion.

COMPOSITION
- Seamless pure white background. Close crop: only the shell with its backrest and half armrests and the seat cushion, plus the top of the black legs at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right half armrest and the right part of the shell go OUT of frame on the right (about one fifth of the width); the left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat cushion about 72% from the top.
- Three-quarter front view, turned about 25 degrees to the left; camera a little above the seat, looking slightly down into the shell. 100 mm lens, f/8. Soft studio light.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE TERRACOTTA velvet stool, PERFECTLY FRONTAL, symmetrical: the front of the shell, both half armrests and the seat cushion facing the camera, the two front legs splayed symmetrically, the front bar of the footrest horizontal.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE DARK GREY velvet stool seen PERFECTLY FROM BEHIND, symmetrical: we face the smooth rounded back of the shell, the outer sides of the half armrests at each side.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of a DARK GREY velvet stool.

COMPOSITION
- Close crop, three-quarter rear view like image 4: the rounded back of the shell with its seam, one half armrest curving forward, the seat cushion just visible beyond it.
- The stool is BIG and cut by the frame: the left side of the shell goes out of frame on the LEFT edge; the bottom of the image cuts a little under the shell, showing only the top of the black legs. The right side is fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. The velvet pile reads.

{PRODUIT}

{DOS}

{REGLES}"""
T['11-trois-quarts-avant'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE TERRACOTTA velvet stool in THREE-QUARTER FRONT view: turned about 35 degrees to the LEFT, so we see its front and its RIGHT side.
- Slightly right of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['12-situation'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, the second lifestyle image of an e-commerce product page. Same room as the first image, another framing.

COMPOSITION
- This time the camera stands about 35 degrees to the LEFT of the table's front axis, a little above seat height, 35 mm lens, f/4: the pine table recedes toward the RIGHT of the image.
- ONE TERRACOTTA velvet stool in a three-quarter view, close to the camera, standing against the pine table, its seat under the edge of the table top; a BEIGE velvet stool further along the SAME table, smaller in the image. Both fully visible from the top of the backrest down to the feet, nothing cropped.
- The front stool fills about 35% of the image width and about 60% of its height, slightly left of center; the front stool is sharp, the far end of the table blurs softly.
- The seats are about 27 cm below the table top.
- No text, no card, no label anywhere: a plain lifestyle photograph.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
