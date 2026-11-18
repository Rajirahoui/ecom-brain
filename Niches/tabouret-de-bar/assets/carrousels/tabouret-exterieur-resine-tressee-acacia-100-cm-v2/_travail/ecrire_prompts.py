# Écrit les prompts du carrousel v2 du tabouret de bar d'extérieur en résine tressée noire et acacia, 100 cm (Temu 607013010521465), décor D3.
# Fait sur le PC le 18-11. Même structure que ../../tabouret-transparent-pieds-noirs-65-cm-v2/_travail/ecrire_prompts.py (PC), elle-même issue
# du transparent à pieds chromés, du cannage et du gris (Mac) : seuls le bloc produit, la matière de l'image 4, le décor et les références changent.
#
# Le fournisseur n'a aucune photo sur fond blanc : galerie/01, 02, 05, 06 sont des scènes (avec des personnes), galerie/04 une infographie
# (scène centrale + médaillons), galerie/07 un schéma coté. Références recadrées sans personne ni texte (voir README).
# Pas d'avis (0 avis) : image 12 = 2e photo en situation, sans texte (12-situation).
# Pas de vue de dos réelle : galerie/01 montre les tabourets de face, aucune photo ne montre l'arrière. Pas de dos inventé : 9 = trois-quarts
# vu d'en haut (lattes de l'assise, angle de galerie/04), 10 = gros plan des repose-pieds tressés et des patins réglables (médaillons de galerie/04).
# Hauteur d'assise NON donnée par le fournisseur : environ 75 cm sur son schéma (galerie/07, 100 cm au total), comme la fiche. Îlot à 102 cm
# (plan conseillé de la fiche : 100 à 105 cm).
#
# Décor D3 « Bois cannelé miel » : 2e usage. Le 1er, le tabouret tissu vert à coussins (../../tabouret-coussins-tissu-vert-v2/), avait l'îlot vu
# de face, un vase d'olivier séché et une carafe. Ici : îlot plus haut (102 cm), appareil de biais, d'autres objets (bol noir en grès,
# lavande en pot blanc), et une façade cannelée un peu plus pâle pour que l'acacia des assises ressorte.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference; ignore their rooms, gardens, bars and objects, only the stool matters. "
        "Photo 1 = supplier photo of the bar stool outdoors, three-quarter front view: the exact shape, the square legs wrapped in black "
        "woven resin, the square acacia seat, the single acacia backrest slat on the two rear posts, the footrest bars. "
        "Photo 2 = supplier photo of the same stool in warm light, front view: the true honey color of the acacia and the black weave. "
        "Photo 3 = supplier close-up of the seat: the acacia slats and the black woven apron around them.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- bar stool with FOUR straight SQUARE-section legs, each tightly wrapped in flat BLACK woven PE resin wicker (a fine regular weave, matte black with a soft sheen), like photos 1 and 2;
- a SQUARE seat, about 40 × 40 cm, made of five or six parallel slats of warm honey-brown ACACIA wood with a natural grain, oiled, with thin gaps between the slats, set in a thin black woven-wicker apron that runs around the four sides just under the seat;
- the two REAR legs continue straight up about 25 cm above the seat, and carry ONE horizontal flat ACACIA slat on top, as wide as the seat and about 8 cm high: that single slat is the whole backrest; nothing else between the posts;
- FOOTREST bars wrapped in the same black wicker link the four legs on all four sides, low, about 22 cm above the floor; the front and back bars sit slightly lower than the two side bars;
- small round black adjustable feet under the four legs; tiny brass-coloured screw heads at a few joints, like photo 1;
- seat about 75 cm from the floor, total height 100 cm, footprint about 40 × 44 cm.
No armrests, no cushion, no swivel, no gas lift, no chrome, no round tubes, no label, no tag, no logo, nothing that is not in the photos."""
FINI = ("Real photograph look: oiled acacia with a natural warm grain and slight tone variations from slat to slat, tight black woven resin "
        "wicker with a crisp weave and a soft sheen. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
SOCKET = ("a French type E socket: a square white plate with a round recessed face, exactly TWO round holes side by side in its middle "
          "and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock; nothing between the two holes, nothing below them "
          "at 6 o'clock, no metal clips on the sides, no slot, no rectangular pins: not a German, British or American socket")
DECOR = f"""THE KITCHEN (decor D3, "Bois cannelé miel")
Kitchen island with a fluted honey-oak front and a white quartz worktop, warm beige plastered wall behind, two wooden cutting boards leaning on the wall, wide oak floorboards, warm afternoon light.
In detail: in front, a kitchen island about 102 cm high (a raised bar-height island), its front and ends clad in vertical FLUTED oak in a pale honey tone, topped with a thick white quartz worktop with a small overhang on the side facing the camera. Behind it, a warm beige plastered wall with a low oak shelf and two wooden cutting boards leaning against the wall on the back worktop. Wide oak floorboards with a plain skirting board. On the island worktop, two objects at most: an empty matte black stoneware bowl at the LEFT, and a small lavender plant in a plain white pot at the RIGHT. One white French wall socket (round, with two round holes, European style) on the plastered wall just above the back worktop: {SOCKET}. No food anywhere: no fruit, no bread, no bowl of food.
Warm afternoon light from an off-frame source on the left, soft long shadows of the stools on the floor. The black wicker frames stand out clearly against the pale fluted oak; the acacia seats stay a warmer, deeper honey than the oak."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools standing side by side along the front of the fluted oak island, about one stool-width apart, both in a three-quarter front view, so the acacia seats and backrest slats face the camera.
- The camera is NOT facing the island: it stands about 30 degrees to the LEFT of the island's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6. The island front recedes gently toward the right of the image.
- Both stools fully visible from the top of the backrest slat down to the feet, nothing cropped. Together they fill about 60% of the image width (NOT more) and about 70% of its height, centered.
- The top edge of the white worktop sits about one third down from the top of the image; the beige plastered wall, the oak shelf and the cutting boards behind. The oak floor fills the lower quarter.
- The seats are about 27 cm below the worktop, like real bar stools at a 102 cm bar-height island; the top of each backrest slat stays just under the worktop edge.
- The French wall socket above the back worktop is in focus enough to read: {SOCKET}.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the acacia seat, the backrest slat on the two rear posts, the wicker footrest bars on two sides.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole seat front, the backrest slat and the front footrest bar.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the slats of each seat are visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the seat, of the backrest slat and of the front footrest bar reads clearly.
- SMALL in the frame: about 40% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the backrest slat at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-acacia-resine'] = """Use the 2 attached photos ONLY as material reference. Photo 1 = supplier close-up of the black woven resin wicker wrapped around the square steel frame. Photo 2 = supplier close-up of the seat: honey acacia slats framed by the black woven apron. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of the FRONT CORNER of the seat.

COMPOSITION
- The corner of the seat fills the frame: in the upper two thirds, the oiled honey-brown ACACIA slats run diagonally, with their natural grain and the thin gaps between them; along the lower part, the black woven resin apron wraps the edge of the seat and turns down at the corner into the top of a square wicker-wrapped leg.
- Macro lens, shallow depth of field: the corner is sharp, the far slats melt into blur. Soft directional light from the upper left, grazing the wood grain and the weave.

THE MATERIAL
- Oiled acacia: warm honey brown with darker streaks and slight tone variations from slat to slat, smooth, not glossy varnish, not pale pine, not dark walnut.
- Black PE resin wicker: flat strands tightly woven in a fine regular pattern, matte black with a soft sheen. Not natural rattan, not brown.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: the seat seen edge-on as a thin acacia slab with the black wicker apron under it; only TWO legs, the front one on the RIGHT and the rear one on the LEFT rising above the seat as the post that carries the backrest slat, seen end-on as a small acacia block on top (the two far legs hidden exactly behind them); the side footrest bar horizontal between the two legs, low; the small feet.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the backrest slat and the acacia seat.

COMPOSITION
- Seamless pure white background. Close crop: the backrest slat on its two black wicker posts, the square acacia seat with its slats and its black woven apron, and the top of the front legs at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right end of the backrest slat and the right side of the seat go OUT of frame on the right (about one fifth of the width is cut off); the left side is fully visible with white space on the left.
- Top of the backrest slat about 12% from the top; front edge of the seat about 75% from the top.
- Three-quarter front view, turned about 25 degrees to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the acacia grain, the gaps between the slats and the tight weave.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical, like photo 2: the backrest slat on its two rear posts above the seat, the front of the seat and its apron, the two front legs straight, the front footrest bar horizontal and the back one seen just behind it.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-vue-plongeante'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in a THREE-QUARTER FRONT view seen FROM ABOVE: turned about 35 degrees to the RIGHT, so we see its front and its LEFT side, and the camera stands well above the seat, looking down at about 35 degrees.
- From this high angle the whole square acacia seat reads clearly, its parallel slats and the black woven apron around them, the backrest slat behind; the four wicker legs and the footrest bars spread below.
- Slightly left of center, fully visible, filling about 75% of the image height.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['10-gros-plan-repose-pieds'] = """Use the 3 attached photos ONLY as product reference; ignore their gardens and objects. Photo 1 = supplier close-up of the footrest: black wicker-wrapped bars linking the square legs at two slightly different heights. Photo 2 = supplier photo of the whole stool outdoors. Photo 3 = supplier photo of the same stool in warm light.

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the LOWER PART of the bar stool: the footrest bars and the feet.

COMPOSITION
- Close crop, three-quarter front view from the right: the stool is turned about 35 degrees to the right.
- The stool is BIG and cut by the frame: the top of the image cuts the four legs well above the footrest bars (no seat visible). The LEFT edge of the image cuts straight through the front-left leg. The right legs are fully visible down to their feet, with white space on the right.
- Visible: the square legs and the footrest bars all wrapped in tight black woven resin, the front bar slightly lower than the side bar, two tiny brass-coloured screw heads at the joints, the small round black adjustable feet on the white floor.
- Camera at the height of the footrest bars, looking very slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp weave.

THE PRODUCT, kept EXACTLY identical to the photos: four straight square-section legs wrapped in flat black PE resin wicker, footrest bars wrapped the same way on all four sides about 22 cm above the floor, small round black adjustable feet. No chrome, no round tubes, no wood in this view.

RULES
No text, no numbers, no logo, no watermark, no person.
""" + FINI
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
- This time the camera stands about 35 degrees to the RIGHT of the island's front axis, a little above seat height, 35 mm lens, f/4: the island front recedes toward the LEFT of the image.
- ONE bar stool in a three-quarter view, close to the camera, standing against the fluted island front, its seat just under the overhang of the white worktop; a second identical stool further along the SAME island, also against it, smaller in the image. Both fully visible from the top of the backrest slat down to the feet, nothing cropped.
- The front stool fills about 40% of the image width and about 65% of its height, slightly right of center; the front stool is sharp, the far end of the island blurs softly.
- The seats are about 27 cm below the worktop; the top of each backrest slat stays just under the worktop edge.
- No text, no card, no label anywhere: a plain lifestyle photograph.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
