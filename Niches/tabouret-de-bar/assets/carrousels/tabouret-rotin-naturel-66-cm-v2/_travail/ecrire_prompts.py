# Écrit les prompts du carrousel v2 du tabouret en rotin tressé naturel, assise fixe à 66 cm (Temu 604384222104195), décor D17.
# Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py : seuls le bloc produit (PRODUIT, DOS, FINI),
# la matière de l'image 4, le décor et les références changent. Les mots propres au gris dans les cadrages
# (« six squares », « rolled edge », colonne, levier, anneau, socle chromés) sont remplacés par leur équivalent pour ce
# tabouret à coque tressée sur quatre pieds en acier noir. Profil strict renforcé comme le rouge et le scandinave (image 6),
# coupe à droite de l'image 7 renforcée comme le scandinave.
# Image 4, essai 1 : rotin ambré et tacheté (canne naturelle), plus foncé que les photos de clients ; couleur et stries précisées.
# Fond 12 : 3 essais avec la consigne précisée, prise toujours ratée (marques en haut et en bas) : prise remplacée en PIL (_travail/prise_francaise.py).
# Image 1, essai 1 : prise ronde à griffes de terre en haut et en bas (allemande) ; consigne de prise précisée (type E, broche en haut).
# D17 a un îlot (terrazzo) : composition du gabarit. Hauteur d'îlot 95 cm : assise fixe 66 cm + 25 à 30 cm = plan de 91 à 96 cm.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference. Photo 1 = exact shape of the bar stool from the supplier (two identical "
        "stools), three-quarter front view. Photo 2 = real customer photo of the same stool seen from the side: the curve of the woven "
        "shell, the four slim black legs and the footrest frame. Photo 3 = real customer photo, seen from above: the TRUE color of the "
        "rattan and the exact weave of the backrest and of the seat.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (" Photo 4 = real customer photo of the SAME model seen from behind: use it for the back.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- bar stool with a ONE-PIECE woven rattan SHELL in a warm natural HONEY color: a golden straw tone like photo 3, slightly deeper than the supplier photo. Not dark brown, not orange, not white, not grey, not black;
- the shell is a single curved piece: a tall backrest, a little wider at the top, with softly rounded top corners and leaning back slightly, flows down through a rounded curve into a deep, slightly dipped seat. Open sides, NO armrests, NO cushion;
- the whole outline of the shell is a THICK RIM: a round rattan tube tightly wrapped with rattan strands;
- inside the rim, an OPEN weave of round rattan strands with gaps between them (you can see through it): on the backrest the strands form a HERRINGBONE / chevron pattern of V shapes pointing down, tied with small cross-wrapped bindings onto THREE vertical wrapped spines (one in the center, one on each side); on the seat, parallel curved strands run across the width, tied by rows of small cross-wrapped bindings;
- a frame in MATTE BLACK round steel tube: four slim straight legs, slightly splayed toward the floor, joined by a black seat frame just under the shell; a square footrest frame of four black bars links the four legs in their lower third; small black foot caps.
Fixed seat height 66 cm, total height 102 cm: the top of the backrest is about 36 cm above the seat. 42.5 cm wide.
No swivel, no central column, no gas lift, no chrome, no wood, no label, no tag, no sticker, no logo, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4): the back of the shell shows the same open herringbone weave seen from behind, with the three vertical "
       "wrapped spines and the cross-wrapped bindings, framed by the thick wrapped rim; through the gaps of the weave, glimpses of the seat; "
       "below the shell, the black seat frame, the four slim black legs and the square black footrest frame.")
FINI = ("Real photograph look: real woven rattan with a fine streaked fiber texture on each strand, tight spiral wrapping on the rim, "
        "crisp small shadows inside the open weave, matte black powder-coated steel. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE KITCHEN (decor D17, "Terrazzo")
A bright, light kitchen. In front: a kitchen island, about 95 cm high, whose front and sides are clad in light terrazzo: an off-white base with small scattered chips of terracotta, black and grey, with a soft honed finish, topped with a matching terrazzo worktop with a crisp square edge. Behind it, along the back wall: white flat-front handle-less kitchen cabinets with no visible appliance, and a plain white wall with one open light oak shelf holding a few cream ceramics. On the island worktop, two objects at most: a matte terracotta ceramic vase with a few green eucalyptus stems at the LEFT end of the worktop, and one empty small white ceramic bowl at the RIGHT end. Natural oak wide-plank floor with a plain white skirting board along the back wall. One white French wall socket (round, with two round holes, European style) set in the terrazzo on the side of the island, just under the worktop: a French type E socket, a round recessed face with exactly TWO round holes side by side and ONE small round metal earth pin sticking out of the TOP of the recess, above the holes; NO metal earth clips on the top and bottom edges of the recess (not a German Schuko socket), no slot, no rectangular pins, not a British or American socket. No food anywhere.
Bright neutral daylight from an off-frame source on the left, soft shadows of the stools and of their woven shells on the floor."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools standing side by side in front of the terrazzo island, about one stool-width apart, both in a slight three-quarter front view, turned a little to the left.
- Both stools fully visible from the top of the backrest down to the feet of the four legs, nothing cropped. Together they fill about 60% of the image width (NOT more) and about 65% of its height, centered: clear space on both sides of the pair, where the terrazzo front of the island and the white cabinets stay visible.
- Camera at seat height, facing the island front, about 3 m away, 35 mm lens, f/5.6. The top edge of the terrazzo worktop sits about one third down from the top of the image. The floor fills the lower quarter.
- The seats are about 29 cm below the worktop, like real stools at a 95 cm kitchen island; the top of each backrest rises a little above the worktop.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the curve of the woven shell from the side, the black legs, the side bar of the footrest frame.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole front of the backrest with its herringbone weave and the seat are visible.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the backrest and of the seat reads clearly.
- SMALL in the frame: about 45% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the backrest at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-rotin'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the stool. Photo 1 gives the TRUE color: a warm natural golden honey rattan. Photo 2 shows the rattan up close: the thick rim of the shell, a round tube tightly wrapped in a spiral with flat rattan strands, and the round strands of the weave looped around it. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this woven rattan alone.

COMPOSITION
- The woven rattan fills the whole frame, edge to edge. No whole stool, no metal, no object. Through the small gaps of the open weave, only a soft blurred warm off-white background.
- The thick wrapped rim crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom: its tight spiral wrapping is clearly visible. Above it, round rattan strands run up into the upper part in a herringbone pattern, each strand looped onto the rim and tied with a small cross-wrapped binding; the upper part is slightly out of focus.
- Macro lens, shallow depth of field: the rim, the wrapping and the bindings are sharp, the top melts into blur. Soft directional light from the upper left, small crisp shadows between the strands.

THE MATERIAL
- Woven rattan strands with a fine, EVEN streaked fiber texture: thin lengthwise streaks of a slightly darker straw tone along each strand, like photos 1 and 2. NO dark spots, NO speckles, NO blotches, NO bark marks. The wrapping strands are flat, the weave strands round. Matte to soft satin, NOT shiny plastic, NOT bamboo, NOT a wicker basket, NOT fabric.
- Exact color of photo 1: a LIGHT warm golden straw, a pale honey beige. Lighter and less saturated than amber: not amber, not caramel, not orange, not dark brown, not pale white.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: we see only ONE front leg and ONE rear leg (the far legs are hidden exactly behind them). The woven shell seen edge-on: an L shape whose backrest leans back slightly and curves down into the seat, outlined by the thick wrapped rim; the black seat frame under the shell; the two black legs slightly splayed; the side bar of the square footrest frame between them in their lower third.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the backrest and the seat of the woven shell.

COMPOSITION
- Seamless pure white background. Close crop: only the woven shell, backrest and seat, plus the very top of the black legs and the black seat frame at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right side of the backrest and the right end of the seat go OUT of frame on the right (about one fifth of the shell's width is cut off); its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the herringbone weave, the three wrapped spines, the cross-wrapped bindings and the spiral wrapping of the rim.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical, the whole front of the backrest with its herringbone weave and the seat facing the camera.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the back of the woven backrest.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view: the back of the woven backrest, its thick wrapped rim and its vertical spines, with part of the seat visible beyond.
- The stool is BIG and cut by the frame: the left part of the backrest goes out of frame on the LEFT edge; the bottom of the image cuts just under the seat, showing only the top of the black legs. The right side of the backrest is fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp rattan texture, bindings and wrapping.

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
- Exactly TWO identical bar stools in front of the terrazzo island, FAR APART: the left stool entirely inside the LEFT 30% of the image, the right stool entirely inside the RIGHT 30% of the image, both fully visible, nothing cropped. The stools are smaller in the frame, about 55% of the image height.
- Each stool turned about 30 degrees toward the center.
- The CENTER of the image, the middle 40% of the width, shows only the terrazzo front of the island, its worktop edge, the white cabinets behind and the floor: no stool, no part of a stool, no object there.
- Camera at seat height, facing the island, about 3.5 m away, 28 mm lens, f/5.6. Top edge of the terrazzo worktop about one third from the top. Floor in the lower quarter.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
