# Écrit les prompts du carrousel v2 du tabouret de bar en bois clair, dossier tressé en corde de papier et assise en lin,
# assise fixe à 67 cm, lot de 2 (Temu 606996266883677, coloris « Beige + Lin + Mousse-1 », le seul), décor D11.
# Copie du kit du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py), via le pliant noir à dossier
# (../../tabouret-pliant-noir-dossier-60-cm-v2/_travail/ecrire_prompts.py) : même structure de prompts,
# seuls le bloc produit (PRODUIT, DOS, FINI), la matière de l'image 4, le décor et les références changent.
# Cas particuliers du brief (17-11 et 18-11) appliqués ici :
# - aucune photo client (0 avis sur la fiche Temu) : les références produit viennent du fournisseur
#   (galerie/08 trois-quarts, galerie/10 profil, galerie/07 face) ;
# - vue de dos réelle chez le fournisseur (galerie/11, trois-quarts arrière) : 09 et 10 restent des vues de dos ;
# - avec dossier : l'image 7 garde le gros plan dossier + assise ;
# - aucun avis : l'image 12 devient « 12-situation » (2e photo en situation, sans texte) ;
# - D11 a déjà servi au velours vert (../../tabouret-velours-vert-coque-losanges-v2/) : texte de D11 gardé, composition changée
#   (caméra en biais depuis la droite avec le flanc de l'îlot visible, image 12 depuis la gauche, lumière de droite, parquet en point de Hongrie,
#   étagère en chêne avec céramiques blanches, colonne de rangement blanche à droite, carafe et un verre sur le plan).
#   Un seul verre au lieu de deux : deux objets au plus sur le plan (brief § 1.3).
# Refaite : 12-situation, sortie au 1er essai avec une prise lisible comme allemande (métal en haut ET en bas de l'alvéole, marque
# sur le côté) : une ligne de composition propre à l'image 12 décrit la prise pièce par pièce (moitié basse de l'alvéole lisse, vide).
# Refaite : 07-gros-plan-dossier-assise, sortie au 1er essai avec le dossier entier (seul le coussin touchait le bord droit) :
# coupe à droite renforcée comme le cannage (un cinquième du dossier hors champ).
# Îlot décrit à 95 cm : assise fixe à 67 cm + 28 cm (plan conseillé de la fiche : 92 à 97 cm).
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference; ignore everything around the stool in them, only the stool matters. "
        "Photo 1 = supplier photo: the exact shape of the bar stool, three-quarter front view, its front pointing toward the front "
        "right (we see its front and its left side). Photo 2 = supplier photo of the same stool in pure side profile: the rear posts "
        "leaning back slightly above the seat, the thick cushion, the wooden seat rail, the stretchers. Photo 3 = supplier photo, "
        "front view: the TRUE colors (light honey oak wood, pale straw paper cord, ivory cream cushion) and the woven pattern of "
        "the backrest.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (" Photo 4 = supplier photo of the SAME model seen from behind, "
        "three-quarter rear view: use it for the back.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- a solid wood counter stool with a low woven backrest. NO armrests, NO metal, NO chrome, NO swivel, NO central column, NO gas lift, NO round base;
- the frame is matte solid wood in a LIGHT natural oak tone: warm honey-blond, with a fine visible grain, exactly like photo 3. Not dark wood, not walnut, not grey, not white-washed;
- four straight SQUARE legs, slightly tapered toward the floor, with tiny floor glides. The two rear legs continue upward above the seat as the two backrest posts, leaning back slightly, with flat square tops;
- a box of FOUR straight square wooden stretchers, one on each side, all at the same height, about 23 cm above the floor; the front one is the footrest;
- under the seat, a plain wooden seat rail about 7 cm high runs all around, joining the tops of the four legs;
- the seat: a THICK square padded cushion, about 9 cm thick, 44 cm wide and 41 cm deep, upholstered in plain matte IVORY CREAM linen fabric (a very light warm off-white, lighter than the cord), with a thin piped welt along its lower edge; it sits on top of the seat rail, its edges slightly overhanging it. No buttons, no seams on top;
- the backrest: a rectangular panel about 31.5 cm tall, between the two rear posts, wrapped in twisted natural PAPER CORD (each strand a thin twisted rope), pale straw beige, matte. The cord makes a traditional rush-weave pattern in four triangular sections that meet in the middle: on the top and bottom sections the strands run VERTICALLY, on the left and right sections they run HORIZONTALLY and wrap around the posts; the sections meet along diagonal lines that form a flattened X, with a short horizontal line across the middle. The bare oak tops of the two posts stick out a little above the woven panel, and the bare posts show again just below the side wraps, down to the seat;
- seat height 67 cm, total height 98 cm.
No label, no tag, no logo, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4): the back of the backrest is woven the same way, the same pale straw paper cord in the same four-section "
       "rush pattern (vertical strands top and bottom, horizontal strands on the sides wrapping around the two posts, diagonal joins forming "
       "a flattened X); the bare oak tops of the two posts above it. Below the woven panel, the back of the ivory cream cushion and the plain "
       "oak rear seat rail. The two rear legs run straight down from the posts; the box of four stretchers at about 23 cm from the floor.")
FINI = ("Real photograph look: matte natural light oak with fine visible grain, twisted paper cord with crisp individual strands, "
        "soft fine linen weave on the cushion. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
PRISE = ("The wall socket on the white end panel of the island is FRENCH (type E): a white square plate with a round recess, exactly two "
         "round holes side by side and ONE small round metal earth pin sticking out at the TOP edge of the recess. The BOTTOM edge of the "
         "recess is plain and empty: no second pin, no dot, no clip at the bottom, nothing on the sides. It is NOT a German Schuko socket "
         "(that one has two metal clips, top and bottom): exactly three features only, two holes and one pin at the top. "
         "Think of a clock face: the earth pin is a short metal cylinder standing out of the recess at 12 o'clock; at 6 o'clock, 3 o'clock "
         "and 9 o'clock there is nothing at all.")
DECOR = """THE KITCHEN (decor D11, "Blanc lumineux")
Minimal white kitchen island with a white worktop, white wall, light oak floor, a glass carafe of water and a glass on the worktop, crisp side daylight with clear shadows.
In detail: a bright, minimal white kitchen. A matte white handle-less kitchen island, about 95 cm high, with a thin white worktop that overhangs a little and plain white end panels; its long front side runs behind the stools. One white French wall socket (round, with two round holes, European style) is set in the end panel of the island nearest the camera, a little below the worktop. Behind the island, about two metres back: a plain white wall with a plain white skirting board; on it, one long floating shelf in light oak holding three plain white ceramic vases of different heights; at the far end of the wall, part of a tall column of matte white handle-less cabinets. Light oak floor laid in a HERRINGBONE pattern. On the worktop, only two objects, side by side: a clear glass carafe of water and one clear drinking glass. No food anywhere: no fruit, no bread, no bowl of food.
Crisp daylight from an off-frame source on the RIGHT, casting clear, slightly diagonal shadows of the stools across the floor toward the left. The light oak stools stand out against the white island front."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools standing side by side in front of the long side of the white island, about one stool-width apart, their backs toward the island, both in a three-quarter front view: their fronts point toward the front RIGHT of the image, like photo 1 (we see their fronts and their left sides). Only these two stools in the whole image.
- Both stools fully visible from the top of the backrest posts down to the feet of the four legs, nothing cropped. Together they span about 60% of the image width, centered.
- Camera at seat height, placed off to the RIGHT, looking at the island front at an angle of about 30 degrees, so the island runs slightly in perspective from the right foreground toward the left, and its white RIGHT end panel, with the socket, shows on the right of the image. 40 mm lens, f/5.6. The top edge of the worktop sits about one quarter down from the top of the image. The herringbone floor fills the lower quarter.
- The seats are about 28 cm below the worktop, like real counter stools at a 95 cm island; the tops of the backrest posts reach about the level of the worktop edge.
- {PRISE}

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: three-quarter view, the same direction as photo 1: its front points toward the front RIGHT of the image, about 40 degrees off the camera axis; we see the front of the seat, its left side, the seat rail, the legs and the stretchers.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole woven backrest with its flattened X pattern, the front of the cushion, the front stretcher straight across between the front legs.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width; white margins all around, the stools about 75% of the image height.
- Camera slightly above seat height, looking very slightly down, so the top of each cushion is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props.
- FRONTAL, like a front elevation and like photo 3: the woven backrest and the front of the cushion face the camera squarely, turned at most 5 degrees, so the full width of the backrest, of the cushion and of the front legs reads clearly as straight horizontal lines; the front stretcher straight across between the front legs. NOT a three-quarter view.
- SMALL in the frame, with a lot of white around it: about 35% of the image width and only 70% of the image height. Its axis at about 45% of the width. Top of the backrest posts at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white bands on the left and on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-tressage'] = """Use the 2 attached photos ONLY as material reference: supplier photos of the stool's backrest. Look at it: a panel wrapped in twisted natural paper cord, pale straw beige and matte, each strand a thin twisted rope, woven in a rush pattern where sections of vertical strands meet sections of horizontal strands along diagonal lines; the light oak post at the side. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this woven cord alone.

COMPOSITION
- The woven cord fills the whole frame, edge to edge. No cushion, no background, no object.
- Upper part: a field of parallel VERTICAL strands of twisted cord, slightly out of focus. One diagonal join, where these vertical strands meet a section of HORIZONTAL strands, crosses the frame from the lower left to the right edge, about one third from the bottom; below the join, the horizontal strands run across, each twisted strand clearly visible, the small step of the join falling into soft shadow.
- Macro lens, shallow depth of field: the join and the strands near it are sharp, the top melts into blur. Soft directional light from the upper left, picking out the twist of each strand.

THE MATERIAL
- Twisted natural paper cord (Danish cord look), matte, pale straw beige, the exact color of the photos. NOT plastic, NOT shiny, NOT rattan cane with holes, NOT dark brown, NOT grey, NOT white.
- Each strand a tight twist of two plies, slight natural irregularities, a few tiny fibers catching the light.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural texture. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees, exactly like photo 2: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- In this side view: the woven backrest seen edge-on, rising from the rear post and leaning back slightly; the thick cushion seen from the side with its piped lower edge, perfectly level; the oak seat rail under it; the rear leg on the left and the front leg on the right, straight, with the side stretcher between them about 23 cm above the floor; the far-side legs hide exactly behind the near ones.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level: the top surface of the cushion is NOT visible.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the woven backrest and the seat cushion.

COMPOSITION
- Seamless pure white background. Close crop: only the woven backrest with its two posts, the ivory cream cushion and the oak seat rail, plus the very top of the legs at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right post, the right end of the woven backrest and the right side of the cushion go OUT of frame on the right (about one fifth of the backrest's width is cut off); its left side and left post are fully visible with white space on the left.
- Top of the backrest posts about 12% from the top; front edge of the cushion about 70% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the twisted strands of the paper cord and the rush-weave pattern, the soft puffiness of the cushion, its piped welt and the oak grain.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical, exactly like photo 3: the whole woven backrest with its flattened X pattern facing the camera, the front of the cushion, the front seat rail, the two front legs and the front stretcher straight across between them.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the back of the woven backrest between the two posts, the rear seat rail and the two rear legs with the rear stretcher between them.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view like photo 4: the back of the woven backrest with the cord wrapping around the right post, the bare tops of the posts, the back of the ivory cream cushion beyond, and the oak rear seat rail.
- The stool is BIG and cut by the frame: the left part of the backrest goes out of frame on the LEFT edge; the bottom of the image cuts just under the seat rail, showing only the top of the legs. The right end of the backrest and its post are fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp twisted strands of cord and oak grain.

{PRODUIT}

{DOS}

{REGLES}"""
T['11-trois-quarts-avant'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in THREE-QUARTER FRONT view, the MIRROR of photo 1: its front points toward the front LEFT of the image, about 35 degrees off the camera axis, so we see its front and its RIGHT side, the side stretcher and the front stretcher.
- Slightly right of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down, so the top of the cushion is visible.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['12-situation'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, the second lifestyle image of an e-commerce product page. Same kitchen and same stools as the first image, another framing. No text anywhere.

COMPOSITION
- ONE bar stool in a three-quarter front view, the MIRROR of photo 1: its front points toward the front LEFT, so we see its front and its RIGHT side; it stands with its back to the island near the island's LEFT end, big and sharp in the foreground. A second identical stool stands further along the SAME island front, to the right, smaller in the image, softly out of focus. Both fully visible from the top of the backrest posts down to the feet, nothing cropped.
- The front stool fills about 40% of the image width and about 65% of its height, slightly left of center.
- Camera placed off to the LEFT this time, a little above seat height, looking slightly down at an angle of about 35 degrees to the island front, so the island runs in perspective toward the right and its white LEFT end panel, with the socket, shows at the left edge. 35 mm lens, f/4: the front stool is sharp, the far part of the island blurs softly. The glass carafe and the glass stand on the worktop, behind and between the stools.
- The seats are about 28 cm below the worktop; the tops of the backrest posts reach about the level of the worktop edge.
- {PRISE}
- The French wall socket on the island end panel stays upright and clearly readable: a square white plate, a round recessed face, exactly TWO round holes side by side in its middle and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock. Nothing between the two holes. The whole LOWER half of the recess is smooth plain white plastic: no metal, no clip, no dot, no screw at 6 o'clock, nothing at 3 or 9 o'clock.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
