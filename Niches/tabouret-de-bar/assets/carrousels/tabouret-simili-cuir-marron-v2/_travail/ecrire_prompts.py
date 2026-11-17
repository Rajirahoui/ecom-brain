# Écrit les prompts du carrousel v2 du tabouret simili cuir marron cognac capitonné, pivotant, 4 pieds, assise fixe à 66,5 cm
# (Temu 601102599222829), décor D20.
# Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py : seuls le bloc produit (PRODUIT, DOS, FINI),
# la matière de l'image 4, le décor et les références changent. Les mots propres au gris dans les cadrages
# (« six squares », colonne, socle rond, levier) sont remplacés par leur équivalent pour ce baquet capitonné sur quatre pieds.
# Profil strict renforcé comme dans ../../tabouret-simili-rouge-reglable-v2/ (1er essai de trois-quarts chez lui) ;
# prise française décrite en détail comme dans ../../tabouret-metal-noir-empilable-76-cm-lot-4-v2/ (prise allemande refusée chez lui).
# D20 a un îlot : les tabourets sont devant l'îlot bleu nuit à plan marbre blanc (îlot de 90 cm, assise fixe à 66,5 cm).
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference. Photo 1 = exact shape of the bar stool from the supplier, slight "
        "three-quarter front view on white. Photo 2 = real customer photo of the same stool in the same cognac brown, seen from the side: "
        "the curved bucket backrest, the thick box seat and the black legs. Photo 3 = real customer photo, close: the diamond button "
        "tufting, the piped edges and the stitching (warm indoor light makes it look a little more orange than it is: take the color "
        "from photos 1 and 2).")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (" Photo 4 = real supplier photo of the SAME model seen from behind: "
       "use it for the back.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- bar stool upholstered in vintage COGNAC brown faux leather (PU): a warm caramel tan-brown with a subtle distressed pull-up effect, soft lighter and darker mottled streaks, a soft low sheen, like photos 1 and 2. Not orange-red, not dark chocolate, not black, not velvet, not fabric;
- a curved BUCKET backrest: its top edge is almost straight with softly rounded corners; its sides wrap slightly forward and sweep down in a concave curve to the back corners of the seat; a thin self-colored piped welt runs along the top and side edges;
- the inner face of the backrest has DIAMOND BUTTON TUFTING: about 13 round covered buttons in four staggered rows (3, 4, 3, 3), joined by fine stitched diagonal lines that form diamonds, each diamond softly puffed; below the lowest buttons a short plain band runs down to the seat;
- a thick separate BOX SEAT cushion, about 9 cm thick, square with softly rounded front corners, a flat top and straight vertical sides, with tonal topstitching along its top and bottom edges;
- underneath: a small black metal square swivel frame under the seat (the seat turns 360 degrees), then FOUR straight SQUARE-section matte black steel legs, slightly splayed outward, with small black floor pads; a ROUND matte black steel tube footrest ring is bolted to the inside of the four legs, about one third of the way up from the floor.
No armrests, no chrome, no gas lift, no central column, no round base, no lever, no wood, no nailhead trim, no label, no logo, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4): the outer back of the backrest is plain smooth cognac faux leather with the same vintage mottling, "
       "no buttons, no stitched diamonds, no handle; it is gently curved and framed by the thin piped welt along the top and the sides; "
       "it comes down over the back of the seat cushion. Under it, the black square swivel frame, the four splayed square black legs and "
       "the round black footrest ring.")
FINI = ("Real photograph look: true faux leather with a fine natural grain and a soft low sheen, softly puffed diamonds between the "
        "buttons, crisp tonal stitching, matte black powder-coated steel. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE KITCHEN (decor D20, "Bleu nuit et marbre blanc")
A kitchen island painted deep navy blue (matte painted cabinet doors on its front and sides), about 90 cm high, with a thick white marble worktop with soft grey veins and square edges. Behind it, white wall cabinets and a plain white wall. Dark herringbone oak parquet floor, a plain white skirting board. On the island worktop, only two objects: a white ceramic vase of white flowers and a small glass carafe of water. One white French wall socket (round, with two round holes, European style) low on the white wall at the end of the island: a French type E socket, a round recessed face with exactly TWO round holes side by side and ONE small round earth pin sticking out ABOVE them; the lower half of the round face is plain and smooth: no pin, no clip, no screw, no dot below the holes, no metal clips on the sides, no slot, no rectangular pins, not a German (Schuko), British or American socket. No food anywhere.
Soft warm daylight from an off-frame source on the left, soft shadows of the stools on the parquet. The cognac stools stand out clearly against the navy blue island."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools standing side by side in front of the kitchen island, about one stool-width apart, both in a slight three-quarter front view, turned a little to the left.
- Both stools fully visible from the top of the backrest down to the feet of the four legs, nothing cropped. Together they fill about 60% of the image width and about 70% of its height, centered.
- Camera at seat height, facing the island front, 40 mm lens, f/5.6. The top edge of the worktop sits about one quarter down from the top of the image. The floor fills the lower quarter.
- The seats are about 25 cm below the worktop, like a real 90 cm kitchen island; the top of each backrest rises just a little above the worktop.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the curved side of the bucket backrest, the thick seat, the four legs and the footrest ring.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole tufted inner face of the backrest with its buttons is visible.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the backrest, of the seat and of the legs reads clearly.
- SMALL in the frame: about 45% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the backrest at about 15% from the top; feet of the legs at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-simili'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the stool. Photo 1 gives the TRUE color: a warm cognac caramel brown. Photo 2 shows the faux leather of the seat up close: smooth faux leather with a fine natural grain, a subtle vintage pull-up mottling and tonal topstitching (its warm indoor light makes it look a little more orange: keep the color of photo 1). That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this faux leather alone.

COMPOSITION
- The faux leather fills the whole frame, edge to edge. No stool, no metal, no background, no object.
- Upper part: two softly puffed diamonds of the button tufting, with one round covered button between them, slightly out of focus. One stitched diagonal line of the tufting crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; the padding swells softly on each side of it, the hollow of the stitched line falls into soft shadow, the neat row of tonal stitches is visible inside it.
- Macro lens, shallow depth of field: the stitched line and the stitches are sharp, the top melts into blur. Soft directional light from the upper left.

THE MATERIAL
- Smooth faux leather (PU), NOT velvet, NOT fabric, NOT patent, NOT glossy plastic. Exact color of photo 1: warm cognac caramel brown. Not orange-red, not dark chocolate, not black.
- Fine natural grain visible up close, soft lighter and darker mottled streaks of a vintage pull-up finish, a soft low sheen on the swells.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: we do NOT see into the bucket and NONE of the buttons is visible. We see only the smooth plain outer side of the backrest with its piped edge: its outline rises from the back of the seat, sweeps up in a concave curve to the top of the backrest on the left, which leans back slightly. Below: the thick box seat seen edge-on, the black swivel frame under it, the two legs of this side, splayed (one toward the front, one toward the back), the footrest ring seen edge-on as one thin horizontal bar between them.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the tufted backrest and the seat.

COMPOSITION
- Seamless pure white background. Close crop: only the backrest and the seat, plus the very top of the legs at the bottom edge.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the covered buttons, the stitched diamonds, the piped edge and the topstitching of the thick seat.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical, the whole tufted inner face of the backrest and the front of the thick seat facing the camera.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the plain outer back of the backrest.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view: the plain outer back of the backrest and its piped edge, with part of the seat visible beyond.
- The stool is BIG and cut by the frame: the left part of the backrest goes out of frame on the LEFT edge; the bottom of the image cuts just under the seat, showing only the black swivel frame and the top of the legs. The right end of the backrest is fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp faux leather grain and piped edge.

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
- Exactly TWO identical bar stools in front of the kitchen island, FAR APART: one near the LEFT edge, one near the RIGHT edge, both fully visible, nothing cropped.
- Each stool turned about 30 degrees toward the center.
- The CENTER of the image, about 40% of the width, shows only the navy blue island front, the edge of the white marble worktop and the parquet: no stool, no object there.
- The wall socket is FRENCH and upright: its two round holes sit side by side HORIZONTALLY (one left, one right) at mid-height of the round face, and the single small round earth pin sticks out ABOVE them, centered; nothing below them, nothing on the sides.
- Camera at seat height, facing the island, 35 mm lens, f/5.6. Top edge of the worktop about one third from the top. Floor in the lower quarter.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
