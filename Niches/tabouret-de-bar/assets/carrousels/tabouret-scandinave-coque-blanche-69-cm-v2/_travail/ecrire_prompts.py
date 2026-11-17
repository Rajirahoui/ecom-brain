# Écrit les prompts du carrousel v2 du tabouret scandinave à coque blanche, pieds en hêtre, assise fixe à 69 cm (Temu 603735682040120), décor D22.
# Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py : seuls le bloc produit (PRODUIT, DOS, FINI),
# la matière de l'image 4, le décor et les références changent. Les mots propres au gris dans les cadrages
# (« six squares », « rolled edge », colonne, levier, socle chromés) sont remplacés par leur équivalent pour cette coque moulée
# sur quatre pieds en hêtre écartés, avec un anneau chromé. Repris des autres modèles du lot : le profil strict renforcé du rouge,
# la coupe à droite renforcée de l'image 7 et le placement des tabourets de l'image 12 du scandinave bois et simili blanc,
# la prise française détaillée du métal noir.
# D22 a un îlot (arrondi, en enduit beige à la chaux) : composition du gabarit. Hauteur d'îlot 95 cm (assise fixe 69 cm + 26 cm).
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference. Photo 1 = exact shape of the bar stool from the supplier, almost frontal "
        "view on white. Photo 2 = real customer photo of the same stool from the front: the TRUE colors (white shell, white cushion, black "
        "bracket, light natural beech legs, chrome ring) and the black cross bracket with its four black sockets under the seat. Photo 3 = "
        "real customer photo of the same stool in three-quarter view: the side of the shell, the cushion lying in the seat with its rolled "
        "edge, and the chrome ring fixed inside the splayed legs.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (" Photo 4 = real customer photo of the SAME model seen from behind (three-quarter rear view): use it for the back.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- Scandinavian bar stool with ONE moulded WHITE SHELL in one piece: a clean pure white with a smooth satin-matte surface and a soft sheen (not glossy lacquer, not cream, not grey), thin walls with a neat rounded edge;
- the shell shape: a medium-high backrest, a little wider at the top, with a softly curved top edge and rounded corners, gently curved to hug the back and leaning back slightly; its sides sweep down and forward into the seat in one continuous piece; the seat is a wide shallow bucket whose front edge rolls down slightly;
- a THIN padded seat cushion in smooth WHITE faux leather lies in the seat part of the shell: a rounded shape that follows the shell, with a thin rolled welt edge all around, a smooth top with no quilting and no buttons; the same white as the shell, at most a hair warmer; not cream, not beige;
- under the shell: a flat BLACK metal cross-shaped mounting bracket with FOUR short black cylindrical sockets, one at the top of each leg; each wooden leg plugs into its black socket;
- FOUR long ROUND wooden legs in light natural BEECH: a pale warm honey tone, matte, with a fine visible grain; slightly tapered toward the floor and widely splayed outward in every direction, so the feet stand wider apart than the seat; small round floor caps. No stretchers, no X brace between the legs;
- ONE round polished CHROME tube ring as footrest, fixed to the inner side of the four legs by small screws, about 30 cm above the floor (a little less than half the seat height).
Seat height 69 cm, total height 91 cm: the top of the backrest is about 22 cm above the seat.
No armrests, no swivel, no gas lift, no central column, no metal legs, no label, no tag, no logo, no piping in another color, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4): the outer back of the shell is plain smooth white, one piece, with no seam, no hole, no handle and no "
       "visible screw, curving around toward the sides; the cushion is hidden by the shell; below the shell, the black cross bracket with "
       "its four black sockets, the four splayed beech legs and the chrome ring.")
FINI = ("Real photograph look: smooth satin-matte white moulded shell with soft grey shading along its curves, smooth white faux leather "
        "cushion with a fine natural grain and a soft sheen, matte black metal bracket, matte natural beech with fine visible grain, polished "
        "chrome with clean reflections. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp. The white shell and cushion keep soft grey shading so they never melt into the white background."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE KITCHEN (decor D22, "Enduit beige et rotin")
Kitchen with a rounded island finished in beige lime plaster and a matching worktop, three woven rattan pendants above it, plastered walls, large beige floor tiles, warm afternoon light.
In detail: in front, a long kitchen island, about 95 cm high, whose two short ends are fully ROUNDED; its front and sides are finished in smooth warm beige lime plaster with a soft cloudy, hand-troweled matte texture, topped with a matching beige plaster worktop with a softly rounded edge. Above the island, three woven rattan pendant lamps hang in a row. Behind it, along the back wall: low flat-front kitchen cabinets in light oak with no visible appliance, a plastered backsplash, and one open light oak shelf holding a few cream ceramics; the walls are plastered in a lighter warm beige. On the island worktop, two objects at most: a rough beige stoneware vase with a few dried grasses at the LEFT end of the worktop, and one empty light wooden bowl at the RIGHT end. Large-format matte beige floor tiles, a plain beige skirting along the back wall. One white French wall socket (round, with two round holes, European style) set in the plaster on the rounded side of the island, just under the worktop: a French type E socket, a round recessed face with exactly TWO round holes side by side and ONE small round earth pin above them; no pin below the holes, no metal clips on the sides, no slot, no rectangular pins, not a German, British or American socket. No food anywhere.
Warm afternoon light from an off-frame source on the left, soft long shadows of the stools on the floor."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools standing side by side in front of the rounded plaster island, about one stool-width apart, both in a slight three-quarter front view, turned a little to the left.
- Both stools fully visible from the top of the backrest down to the feet of the four legs, nothing cropped. Together they fill about 60% of the image width (NOT more) and about 65% of its height, centered: clear space on both sides of the pair, where the plaster front of the island and its rounded end stay visible.
- Camera at seat height, facing the island front, about 3 m away, 35 mm lens, f/5.6. The top edge of the plaster worktop sits about one third down from the top of the image, the three rattan pendants above it. The floor fills the lower quarter.
- The seats are about 26 cm below the worktop, like real stools at a 95 cm kitchen island; the top of each backrest stays just below the level of the worktop.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the side of the shell sweeping from the backrest into the seat, the black bracket, the splayed beech legs and the chrome ring.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole inside of the shell and the cushion are visible.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the shell, of the seat and of the two front feet reads clearly.
- SMALL in the frame: about 45% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the backrest at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-coussin'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the stool. Photo 1 gives the TRUE color: the cushion is a clean soft white, like the white shell around it. Photo 2 shows the cushion up close: smooth white faux leather with a fine natural grain, a thin rolled welt edge all around, lying in the smooth white shell. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this cushion edge alone.

COMPOSITION
- The materials fill the whole frame, edge to edge. No whole stool, no wood, no metal, no background, no object.
- Upper part: the padded top of the cushion, slightly out of focus. The rolled welt edge of the cushion crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; the padding swells softly above it, the hollow along the welt falls into soft shadow. Below the welt, a narrow band of the smooth satin-matte white shell in which the cushion lies.
- Macro lens, shallow depth of field: the welt edge is sharp, the top melts into blur. Soft directional light from the upper left.

THE MATERIAL
- Smooth faux leather, NOT fabric, NOT velvet, NOT patent, NOT glossy plastic. Exact color: clean soft white, with soft grey shading in the hollows. Not cream, not beige, not grey overall.
- Fine natural pebbled grain visible up close, a soft satin sheen on the swells. The shell below is smooth and even, without grain.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: we see only TWO legs, one front leg splaying down to the RIGHT and one rear leg splaying down to the LEFT (the two far legs are hidden exactly behind them), so the legs form a tall narrow inverted V. We do NOT see into the shell: only the smooth plain outer side of the shell, an L-shaped curve, from the rolled front edge of the seat on the right, along the low side, up to the top of the backrest on the left, which leans back slightly; the thin cushion shows only as a thin white line on top of the seat. Below the seat: the black bracket and the black sockets at the top of the legs; the chrome ring seen edge-on as a thin horizontal bar between the two legs.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the shell with its backrest and the seat with its cushion.

COMPOSITION
- Seamless pure white background. Close crop: only the shell and the cushion, plus the black bracket and the very top of the beech legs at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right side of the backrest and the right end of the seat go OUT of frame on the right (about one fifth of the shell's width is cut off); its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the rolled welt edge and the soft puffiness of the cushion, the fine grain of the white faux leather, the smooth curve of the shell and its soft grey shading.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical, the whole inside of the shell and the cushion facing the camera, the four splayed legs symmetrical.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the plain outer back of the shell.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view: the plain outer back of the shell and its rounded edge, with part of the seat visible beyond, and the black bracket with the black sockets under the seat.
- The stool is BIG and cut by the frame: the left part of the backrest goes out of frame on the LEFT edge; the bottom of the image cuts a little under the seat, showing only the black sockets and the top of the beech legs. The right end of the backrest is fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Smooth satin shell with soft grey shading, crisp wood grain.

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
- Exactly TWO identical bar stools in front of the rounded plaster island, FAR APART: the left stool entirely inside the LEFT 30% of the image, the right stool entirely inside the RIGHT 30% of the image, both fully visible, nothing cropped. The stools are smaller in the frame, about 55% of the image height.
- Each stool turned about 30 degrees toward the center.
- The CENTER of the image, the middle 40% of the width, shows only the plaster front of the island, its worktop edge, the oak cabinets and plastered wall behind, the rattan pendants above and the floor: no stool, no part of a stool, and no object on the worktop there.
- Camera at seat height, facing the island, about 3.5 m away, 28 mm lens, f/5.6. Top edge of the worktop about one third from the top. Floor in the lower quarter.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
