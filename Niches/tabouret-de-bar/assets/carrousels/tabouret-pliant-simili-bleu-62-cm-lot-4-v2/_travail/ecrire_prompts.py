# Écrit les prompts du carrousel v2 du tabouret de bar PLIANT à dossier, simili cuir bleu, structure en tube de métal blanc, assise
# fixe à 62 cm, lot de 4 (Temu 609603144261114, coloris bleu), décor D25. PC, 21-11, session principale.
# Structure de ../../tabouret-cannage-chenille-noire-v2/_travail/ecrire_prompts.py (PC, 21-11) ; type le plus proche du lot : le pliant
# noir à dossier 60 cm (Mac, 18-11). Montré déplié partout, pieds croisés vérifiés image par image.
#
# Références (photos du fournisseur du coloris BLEU ; les 4 avis portent sur le gris et le beige, notes seules ou « sehr gut ») :
# 1 = galerie/09 recadrée à gauche des encarts (tabouret seul de trois-quarts sur fond blanc) ; 2 = galerie/08 (quatre tabourets
# bleus devant un comptoir) ; 3 = galerie/10 recadrée sur le tabouret (vue de face, sans les cotes) ; 5 = galerie/10 (cotes) ;
# 6 = encart « Padded Seat » de galerie/09 (bord de l'assise et cerclage blanc).
# Pas de vraie vue de dos : les images 9 et 10 deviennent deux autres positions (trois-quarts vers la droite, gros plan des pieds
# croisés et du repose-pieds). Aucun avis utilisable : image 12 = 2e photo en situation, sans texte (consigne de Raji du 17-11).
#
# Décor D25 « Damier beige », déjà pris par l'original cannage rotin et bois (appareil de face) et par des copies (velours bleu
# dossier haut ; pivotant gris « moderne » : 30 degrés à gauche, vase noir de cosmos et plateau en rotin ; groupe 3-4). Ici :
# appareil à 25 degrés à DROITE, à hauteur d'assise, cruche crème de lavande séchée et petit olivier en pot de terre cuite,
# lumière venant de la gauche.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
P.mkdir(exist_ok=True)
REF3 = ("Use the 3 attached images ONLY as product reference; ignore everything around the stool in them, only the stool matters. "
        "Image 1 = supplier picture of the stool alone, unfolded, in three-quarter view on white: its exact shape, the white tube frame, "
        "the crossed legs, the round blue seat and the blue backrest. "
        "Image 2 = supplier picture of four of these stools in front of a counter: their proportions and the true blue color. "
        "Image 3 = supplier picture of the same stool seen from the front.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the pictures, do not redesign it, shown UNFOLDED and standing:
- a FOLDING bar stool with a frame of round GLOSSY WHITE metal tube;
- a ROUND padded SEAT upholstered in ROYAL BLUE faux leather with a fine grain, a medium saturated blue like images 1 and 2 (not navy, not turquoise, not grey), held in a thin WHITE metal ring that runs all around its edge;
- a small padded BACKREST, a horizontal rounded rectangle with fully rounded corners, in the same royal blue faux leather, set high on TWO slim white tubes that rise from the rear of the seat; a clear open gap between the seat and the backrest;
- the legs CROSS like scissors under the seat: seen from the side, each pair of white tubes forms an X, joined at the crossing by a small white rivet; the two front legs splay forward and the two rear legs splay backward;
- a slim white FOOTREST bar between the two front legs, low, about one fifth of the way up, and a white bar between the two rear legs;
- small BLACK rubber caps under the four feet.
Seat height 62 cm, total height 90 cm: the top of the backrest is about 28 cm above the seat. Footprint about 37 × 27 cm.
No armrests, no swivel, no gas lift, no central column, no wood, no chrome, no gold, no buttons, no stitched pattern, no label, no tag, no logo, nothing that is not in the pictures."""
FINI = ("Real photograph look: smooth royal blue faux leather with a fine grain and a soft satin sheen, glossy white powder-coated "
        "metal tube, black rubber caps. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet. The white tubes keep a soft grey shading so they read against the white background.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
SOCKET = ("a French type E socket: a square white plate with a round recessed face, exactly TWO round holes side by side in its middle "
          "and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock; nothing between the two holes, nothing below them "
          "at 6 o'clock, no metal clips on the sides, no slot, no rectangular pins: not a German, British or American socket")
DECOR = f"""THE KITCHEN (decor D25, "Damier beige")
Kitchen with a cream and beige checkerboard floor, a plastered counter in warm off-white, dark wood shelves with ceramics, soft warm light.
In detail: a kitchen island counter about 88 cm high, finished in smooth warm OFF-WHITE plaster with a matching plaster worktop. Behind it: a warm off-white plastered wall with two open DARK WOOD shelves holding a few cream and white ceramics (bowls, a jug). The floor: large CHECKERBOARD tiles in cream and soft beige, laid on the diagonal. On the worktop, two objects only: a cream ceramic jug with a few stems of dried lavender near its LEFT end and a small olive tree in a terracotta pot near its RIGHT end. One white French wall socket (round, with two round holes, European style) on the plastered END of the counter at the RIGHT, just under the worktop: {SOCKET}. No food anywhere: no fruit, no bread, no bowl of food.
Soft warm light from an off-frame source on the LEFT, soft shadows of the stools on the checkerboard. The royal blue seats and backrests stand out clearly against the warm off-white plaster and the beige floor."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical folding bar stools, unfolded, and no other stool in the image, standing side by side along the front of the plastered counter, about one stool-width apart, both in a three-quarter front view, so the round blue seats, the blue backrests and the crossed white legs read clearly.
- The camera is NOT facing the counter: it stands about 25 degrees to the RIGHT of the counter's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6. The counter front recedes gently toward the LEFT of the image.
- Both stools fully visible from the top of the backrest down to the feet, nothing cropped. Together they fill about 55% of the image width (NOT more) and about 60% of its height, centered.
- The top edge of the worktop sits about one third down from the top of the image; the dark wood shelves show on the wall behind. The checkerboard floor fills the lower quarter.
- The seats are about 26 cm below the worktop, like real stools at an 88 cm counter; the top of each backrest reaches about the level of the worktop edge.
- The French wall socket on the counter end is in focus enough to read: {SOCKET}.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical stools, unfolded, on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see the crossed legs forming an X on its left side, the round seat and the backrest on its two tubes.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the round blue seat, the blue backrest and the front footrest bar.
- Same scale and seat height. Both fully visible, nothing cropped; together about 70% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each round seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE stool, unfolded, on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the backrest, of the round seat, of the footrest bar and of the two front legs reads clearly.
- SMALL in the frame: about 35% of the image width and 72% of the image height. Its axis at about 42% of the width. Top of the backrest at about 13% from the top; bottom of the feet at about 85% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-simili'] = """Use the 2 attached images ONLY as material reference: supplier pictures of the stool. Image 1 = close-up of the edge of the round blue seat in its white metal ring. Image 2 = the stool alone. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of the edge of the round padded seat.

COMPOSITION
- The softly rounded EDGE of the round blue seat crosses the frame in a gentle curve, from the lower left to the right edge, about one third from the bottom, with the thin glossy WHITE metal ring running all along it: above, the padded top of the seat in royal blue faux leather with its fine grain; below the ring, the top of one white tube leg blurred.
- Macro lens, shallow depth of field: the edge, the ring and the grain near it are sharp, the far top of the seat melts into blur. Soft directional light from the upper left, a soft sheen on the faux leather.

THE MATERIAL
- Royal blue faux leather (PU), medium saturated blue, fine pebbled grain, soft satin sheen; NOT navy, NOT fabric, NOT velvet. Glossy white powder-coated metal.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool, unfolded, in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: the round seat and the backrest seen edge-on; the two left tubes crossing in a clear X under the seat, joined by a rivet (the right tubes hidden exactly behind them); the two backrest tubes rising from the rear of the seat.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the stool: the blue backrest and the round blue seat.

COMPOSITION
- Seamless pure white background. Close crop: only the backrest on its two white tubes and the round seat in its white ring, plus the top of the crossed legs at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right part of the seat and of the backrest go OUT of frame on the right (about one fifth of their width); the left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 72% from the top.
- Three-quarter front view, turned about 25 degrees to the left; camera a little above the seat, looking slightly down onto it. 100 mm lens, f/8. Soft studio light.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool, unfolded, PERFECTLY FRONTAL, symmetrical, like image 3: the blue backrest above the round seat, the two front legs and the footrest bar horizontal.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-trois-quarts-droite'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool, unfolded, in THREE-QUARTER FRONT view from the OTHER side: turned about 35 degrees to the RIGHT, so we see its front and its LEFT side with the X of the crossed legs.
- Slightly left of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down, so the top of the round seat is visible.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['10-gros-plan-pieds'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the LOWER PART of the stool: the crossed white legs and the footrest.

COMPOSITION
- Close crop, three-quarter view: the white tubes crossing in an X with the small white rivet at the crossing, the low white footrest bar between the front legs, the black rubber caps under the feet.
- The stool is BIG and cut by the frame: the top of the image cuts just under the seat; the LEFT edge cuts the far legs. The feet stand at the bottom with a little white space under them.
- Camera low, at the height of the footrest. 100 mm lens, f/8. Seamless pure white background, large soft studio light.

{PRODUIT}

{REGLES}"""
T['11-trois-quarts-avant'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool, unfolded, in THREE-QUARTER FRONT view: turned about 35 degrees to the LEFT, so we see its front and its RIGHT side.
- Slightly right of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['12-situation'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, the second lifestyle image of an e-commerce product page. Same kitchen and same stools as the first image, another framing.

COMPOSITION
- This time the camera stands about 35 degrees to the LEFT of the counter's front axis, a little above seat height, 35 mm lens, f/4: the plastered counter front recedes toward the RIGHT of the image.
- ONE stool, unfolded, in a three-quarter view, close to the camera, standing against the counter, its seat under the edge of the worktop; a second identical stool further along the SAME counter, smaller in the image. Both fully visible from the top of the backrest down to the feet, nothing cropped.
- The front stool fills about 35% of the image width and about 60% of its height, slightly left of center; the front stool is sharp, the far end of the counter blurs softly. The checkerboard floor fills the lower part.
- The seats are about 26 cm below the worktop.
- No text, no card, no label anywhere: a plain lifestyle photograph.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
