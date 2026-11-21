# Écrit les prompts du carrousel v2 du tabouret de bar d'extérieur à accoudoirs en résine HDPE grise aspect bois (style Adirondack,
# assise à 62 cm à l'avant, 119 cm au total, vendu à l'unité ; Temu 604152545526486), décor D23. PC, 21-11, session principale.
# Structure de ../../tabouret-cannage-chenille-noire-v2/_travail/ecrire_prompts.py (PC, 21-11) : seuls le bloc produit, la matière de
# l'image 4, le décor, les références et les cadrages changent.
#
# Références (choisies par l'agent arrêté le 21-11, revues) : photos du fournisseur seulement, aucun avis sur la fiche.
# 1 = tabouret seul de trois-quarts sur fond blanc ; 2 = en situation devant un comptoir ; 3 = gros plan de l'assise et des
# accoudoirs ; 4 = vraie vue de trois-quarts ARRIÈRE (les images 9 et 10 restent des vues de dos) ; 5 = cotes ; 6 = lattes du dossier.
# Image 12 : aucun avis : 2e photo en situation, sans texte (consigne de Raji du 17-11).
#
# Décor D23 « Poutres et blanc chaulé », déjà pris par l'original acacia rond (appareil un peu au-dessus de l'assise, face à l'îlot,
# suspensions tressées, carreaux de terre cuite) et par des copies (velours bleu dossier haut ; pivotant gris « c-pivotante » : 30 degrés
# à gauche, vase vert et serviettes en lin). Ici : appareil à 25 degrés à DROITE, à hauteur d'assise, îlot chaulé blanc à plan en
# chêne, cruche en grès avec du romarin et planche ronde en olivier, lumière venant de la gauche. Toujours en intérieur (pas de dehors).
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
P.mkdir(exist_ok=True)
REF3 = ("Use the 3 attached images ONLY as product reference; ignore everything around the stool in them, only the stool matters. "
        "Image 1 = supplier picture of the stool alone in three-quarter front view on white: its exact shape, the fan-shaped slatted "
        "backrest, the wide flat armrests, the slatted seat, the legs, the lower rails and the front footrest plank. "
        "Image 2 = supplier picture of the same stool in a room, three-quarter view: its proportions and its true grey color. "
        "Image 3 = supplier close-up of the seat and the armrests: the faux-wood grain of the grey resin and the screws.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (
    " Image 4 = supplier picture of the SAME stool seen from behind, three-quarter rear view: use it for the back only.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the pictures, do not redesign it:
- a tall ADIRONDACK-style bar chair made entirely of solid HDPE resin boards in a medium neutral GREY, with a fine embossed faux-wood grain, matte, like images 1 to 3. Not brown, not white, not black, not blue, not real wood;
- a tall FAN-SHAPED BACKREST of five vertical flat slats side by side with narrow gaps, the middle slat the tallest, their tops cut so together they form a gentle ARCH with rounded ends; two horizontal rails behind the slats hold them, one near the top and one lower down; the backrest leans back;
- two WIDE FLAT ARMRESTS, broad boards with rounded front ends, resting on the tops of the two front legs and joined to the backrest at the back;
- a wide SLATTED SEAT of flat boards, tilted slightly toward the back (the front edge is higher than the back), with a thick front apron board under its front edge;
- four square legs: the two FRONT legs straight and vertical, running up to support the armrests; the two rear legs set behind, slightly angled;
- lower RAILS of the same grey boards joining the legs on the sides and at the back, about one fifth of the way up, and at the front a wide flat FOOTREST plank, slightly curved, about 55 cm long, on the same level;
- small round stainless steel screw heads visible on the armrests, the legs and the seat apron.
Seat height 62 cm at the front, 55 cm at the back; total height 119 cm; footprint about 70 cm wide and 85 cm deep. One chair.
No cushion, no fabric, no metal frame, no swivel, no gas lift, no central column, no chrome, no wheels, no label, no tag, no logo, nothing that is not in the pictures."""
DOS = ("SEEN FROM BEHIND (image 4): the back of the five fan-shaped slats with the two horizontal rails across them, the rounded arch "
       "of their tops, the backs of the two wide armrests, the rear legs and the rear lower rail, the same grey faux-wood resin and a few "
       "stainless screw heads where the rails meet the slats.")
FINI = ("Real photograph look: matte grey HDPE resin boards with a fine embossed faux-wood grain, slightly rounded edges, tiny stainless "
        "screw heads; no shine, not painted wood. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four legs.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
SOCKET = ("a French type E socket: a square white plate with a round recessed face, exactly TWO round holes side by side in its middle "
          "and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock; nothing between the two holes, nothing below them "
          "at 6 o'clock, no metal clips on the sides, no slot, no rectangular pins: not a German, British or American socket")
DECOR = f"""THE KITCHEN (decor D23, "Poutres et blanc chaulé")
Whitewashed kitchen under exposed dark wooden ceiling beams, white cabinets, a wooden island, two woven fibre pendants, terracotta floor tiles, Mediterranean warm light.
In detail: a kitchen island about 90 cm high, its front in vertical boards painted with WHITE LIMEWASH (a soft chalky white with a faint wood texture showing through), topped with a thick warm oak worktop. Above, exposed dark wooden ceiling beams and two woven natural fibre pendants. Behind it: whitewashed walls with a soft limewash texture, plain white lower cabinets with an oak worktop, a small arched niche with two cream ceramics. Square terracotta floor tiles. On the island worktop, two objects only: a brown stoneware jug holding a few rosemary branches near its LEFT end and an empty round olive-wood board near its RIGHT end. One white French wall socket (round, with two round holes, European style) on the whitewashed END panel of the island at the RIGHT, just under the worktop: {SOCKET}. No food anywhere: no fruit, no bread, no bowl of food.
Warm Mediterranean daylight from an off-frame source on the LEFT, soft shadows of the chairs on the terracotta tiles. The grey resin chairs stand out clearly against the white limewash and the warm terracotta."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no terrace, no pool, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical tall Adirondack bar chairs, and no other chair or stool in the image, standing side by side along the front of the whitewashed island, about half a chair-width apart, both in a three-quarter front view, so the slatted seats, the wide armrests and the fan backrests face the camera.
- The camera is NOT facing the island: it stands about 25 degrees to the RIGHT of the island's front axis, at seat height, about 3.5 m away, 35 mm lens, f/5.6. The island front recedes gently toward the LEFT of the image.
- Both chairs fully visible from the top of the backrest down to the feet, nothing cropped. Together they fill about 60% of the image width (NOT more) and about 70% of its height, centered.
- The top edge of the worktop sits about 45% down from the top of the image; the dark beams and the fibre pendants show at the top. The terracotta tiles fill the lower quarter.
- The front of each seat is about 28 cm below the worktop, like real bar chairs at a 90 cm island; the armrests stay a little below the worktop edge and the tall fan backrests rise well above it.
- The French wall socket on the island end panel is in focus enough to read: {SOCKET}.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical chairs on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT chair: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the fan backrest, the left armrest on its front leg, the slatted seat, the lower rails and the front footrest plank.
  - RIGHT chair: almost facing the camera, turned about 10 degrees to the left: the whole fan backrest, both armrests and the seat are visible.
- Same scale and seat height. Both fully visible, nothing cropped; together about 80% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the legs.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE chair on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the backrest, of the armrests, of the seat and of the front footrest plank reads clearly.
- SMALL in the frame: about 45% of the image width and 72% of the image height. Its axis at about 45% of the width. Top of the backrest at about 12% from the top; bottom of the legs at about 86% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-resine'] = """Use the 2 attached images ONLY as material reference: supplier close-ups of the chair. Image 1 = the grey slats of the backrest. Image 2 = the seat and the armrests with their screws. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of the front end of one armrest.

COMPOSITION
- The rounded FRONT END of a wide flat armrest board fills the upper two thirds of the frame, seen from slightly above and in front: its flat top with the embossed faux-wood grain running lengthwise, its softly rounded edge, two small round stainless steel screw heads near the end.
- Below it, the top of the front leg board that supports it; in the lower third, slightly out of focus, the front edge of the slatted seat.
- Macro lens, shallow depth of field: the end of the armrest and the screws are sharp, the seat melts into soft blur. Soft directional light from the upper left, grazing the surface so the grain reads.

THE MATERIAL
- Solid HDPE resin board, medium neutral grey, matte, with a fine embossed faux-wood grain and slightly irregular streaks; NOT painted wood, NOT plastic shine, NOT metal.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE chair in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: the fan backrest seen edge-on, leaning back; the left armrest as a long flat board on top of the straight front leg; the slatted seat tilted slightly toward the back; only the two left legs, the vertical front one on the RIGHT and the rear one on the LEFT (the two far legs hidden exactly behind them); the side lower rail between them, low, and the front footrest plank seen end-on at the front.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the chair.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the chair: the fan backrest, the armrests and the slatted seat.

COMPOSITION
- Seamless pure white background. Close crop: only the backrest, the two armrests and the seat with its front apron, plus the top of the front legs at the bottom edge.
- The chair is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right armrest and the right part of the backrest go OUT of frame on the right (about one fifth of the width is cut off); the left armrest is fully visible with white space on the left.
- Top of the backrest about 8% from the top; front edge of the seat about 78% from the top.
- Three-quarter front view, turned about 25 degrees to the left; camera a little above the seat, looking slightly down onto the slats. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the faux-wood grain, the rounded slat tops and the screws.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE chair, PERFECTLY FRONTAL, symmetrical: the fan backrest, both armrests and the seat facing the camera, the two vertical front legs and the front footrest plank horizontal.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE chair seen PERFECTLY FROM BEHIND, symmetrical: we face the back of the five fan slats and their two horizontal rails, the backs of the armrests at each side, the rear legs and the rear lower rail.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the chair.

COMPOSITION
- Close crop, three-quarter rear view like image 4: the back of the fan slats with the two horizontal rails and their screws, the back of one armrest, the arched tops of the slats.
- The chair is BIG and cut by the frame: the left side of the backrest goes out of frame on the LEFT edge; the bottom of the image cuts just under the seat. The right side is fully visible with white space on the right.
- Top of the backrest about 8% from the top. Camera at the height of the armrests, looking very slightly up. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp faux-wood grain.

{PRODUIT}

{DOS}

{REGLES}"""
T['11-trois-quarts-avant'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE chair in THREE-QUARTER FRONT view: turned about 35 degrees to the LEFT, so we see its front and its RIGHT side.
- Slightly right of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['12-situation'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, the second lifestyle image of an e-commerce product page. Same kitchen and same chairs as the first image, another framing.

COMPOSITION
- This time the camera stands about 35 degrees to the LEFT of the island's front axis, at seat height, 35 mm lens, f/4: the whitewashed island front recedes toward the RIGHT of the image.
- ONE chair in a three-quarter view, close to the camera, standing against the island, the front of its seat under the edge of the oak worktop; a second identical chair further along the SAME island, also against it, smaller in the image. Both fully visible from the top of the backrest down to the feet, nothing cropped.
- The front chair fills about 40% of the image width and about 70% of its height, slightly left of center; the front chair is sharp, the far end of the island blurs softly. A dark ceiling beam crosses the top of the image.
- The armrests stay a little below the worktop edge; the tall fan backrests rise above it.
- No text, no card, no label anywhere: a plain lifestyle photograph.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
