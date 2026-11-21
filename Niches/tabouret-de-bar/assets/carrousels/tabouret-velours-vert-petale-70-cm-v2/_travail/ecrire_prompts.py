# Écrit les prompts du carrousel v2 du tabouret de bar en velours vert foncé à dossier en pétales, assise ronde épaisse, quatre pieds
# en acier noir et repose-pieds noir à 24 cm, assise fixe à 70,5 cm, lot de 2 (Temu 603909410134930), décor D2. PC, 21-11.
# Structure de ../../tabouret-velours-accoudoirs-terracotta-gris-beige-lot-4-v2/_travail/ecrire_prompts.py (PC, 21-11).
#
# Références (photos du fournisseur ; aucun avis) : 1 = galerie/01 (deux tabourets sur fond blanc) ; 2 = galerie/02 (deux tabourets
# dans une cuisine) ; 3 = galerie/06 recadrée sur le tabouret de profil (encarts retirés) ; 4 = galerie/09 recadrée sur le tabouret
# vu de DOS (vraie vue arrière : les images 9 et 10 restent des vues de dos) ; 5 = galerie/05 (cotes) ; 6 = galerie/04 recadrée sur le
# velours (texte retiré). Aucun avis : 12 = 2e photo en situation, sans texte.
#
# Décor D2 « Tasseaux noyer et travertin », déjà pris par l'original velours tressé crème, le pliant noir à haut dossier et des copies
# (simili rouge « c-reglable » ; simili gris « c-avec-accoudoir » du 21-11 : 15 degrés depuis la gauche, vase crème de palmes et théière
# noire). Ici : assise à 70,5 cm, donc un îlot de bar à 97 cm ; appareil à 30 degrés à DROITE, un peu au-dessus de l'assise, vase en
# terre cuite de branches sèches et bol couleur sable vide, soleil rasant venant de la gauche.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
P.mkdir(exist_ok=True)
REF3 = ("Use the 3 attached images ONLY as product reference; ignore everything around the stools in them, only the stools matter. "
        "Image 1 = supplier picture of two of these stools on white: the exact shape of the petal backrest, the round seat, the four "
        "black legs and the square footrest. "
        "Image 2 = supplier picture of the same stools in a kitchen: their proportions and the true dark green color. "
        "Image 3 = supplier picture of the same stool seen from the side: the profile of the backrest and of the seat.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (
    " Image 4 = supplier picture of the SAME stool seen from behind: use it for the back only.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the pictures, do not redesign it:
- bar stool upholstered in soft VELVET of a deep DARK GREEN (a rich bottle green), like images 1 and 2. Not emerald-bright, not teal, not black, not olive;
- a PETAL BACKREST: a curved shell that wraps around the back and the sides of the seat; its inside is divided by vertical stitched channels into about six padded sections, each ending at the top in a rounded scallop, so the top edge is a row of rounded PETALS; its outside is smooth, with the same scalloped top edge;
- a ROUND, thick padded SEAT cushion (about 45 cm across, very plump), in the same green velvet, sitting inside the shell;
- FOUR slim round MATTE BLACK steel legs, tapering toward the floor and splayed outward, with small black adjustable foot pads;
- a SQUARE MATTE BLACK FOOTREST FRAME of slim tube joining the four legs, low, about 24 cm above the floor.
Seat height 70.5 cm, total height 97 cm, backrest about 52 cm wide.
No armrests, no swivel, no gas lift, no central column, no gold, no chrome, no wood, no buttons, no piping in another color, no label, no tag, no logo, nothing that is not in the pictures."""
DOS = ("SEEN FROM BEHIND (image 4): the smooth rounded back of the shell in the same dark green velvet, its top edge cut in a row of "
       "rounded petals, the edge of the round seat showing at the sides, the four black legs and the square black footrest.")
FINI = ("Real photograph look: soft velvet with a gentle sheen where the light grazes it and deeper green in the hollows of the "
        "channels; matte black powder-coated steel. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
SOCKET = ("a French type E socket: a square white plate with a round recessed face, exactly TWO round holes side by side in its middle "
          "and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock; nothing between the two holes, nothing below them "
          "at 6 o'clock, no metal clips on the sides, no slot, no rectangular pins: not a German, British or American socket")
DECOR = f"""THE KITCHEN (decor D2, "Tasseaux noyer et travertin")
Kitchen island clad in vertical walnut slats with a thick honed travertine worktop, beige limewash plaster wall, large beige stone floor tiles, low raking sunlight from the left casting long shadows across the floor.
In detail: a bar-height kitchen island about 97 cm high, its front clad in vertical WALNUT slats, topped with a thick honed beige travertine worktop. Behind it: a beige limewash plaster wall with a soft cloudy texture and low plastered cabinets with a travertine top. Large beige stone floor tiles with a plain skirting board. On the island worktop, two objects only: a terracotta vase with a few dried branches near its LEFT end and an empty matte sand-colored ceramic bowl near its RIGHT end. One white French wall socket (round, with two round holes, European style) on the limewash wall just above the back worktop, on the left: {SOCKET}. No food anywhere: no fruit, no bread, no bowl of food.
Low raking sunlight from an off-frame source on the LEFT, long soft shadows of the stools across the stone floor. The dark green velvet stands out rich against the warm walnut and the beige travertine."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools, and no other stool in the image, standing side by side along the front of the walnut island, about one stool-width apart, both in a three-quarter front view, so the petal backrests and the round seats face the camera.
- The camera is NOT facing the island: it stands about 30 degrees to the RIGHT of the island's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6. The island front recedes gently toward the LEFT of the image.
- Both stools fully visible from the top of the petals down to the four feet, nothing cropped. Together they fill about 55% of the image width (NOT more) and about 60% of its height, centered.
- The top edge of the worktop sits about one third down from the top of the image. The stone floor fills the lower quarter.
- The seats are about 27 cm below the worktop, like real stools at a 97 cm bar-height island; the top of the petals stays just under the worktop edge.
- The French wall socket is in focus enough to read: {SOCKET}.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see the inside of the petal backrest curving around, the round seat, two legs on that side and the footrest.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole row of petals and the front of the round seat.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each round seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the petal backrest, of the round seat and of the footrest frame reads clearly.
- SMALL in the frame: about 40% of the image width and 70% of the image height. Its axis at about 42% of the width. Top of the petals at about 15% from the top; bottom of the feet at about 85% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-velours'] = """Use the 2 attached images ONLY as material reference: supplier pictures of the stool. Image 1 = close-up of the dark green velvet. Image 2 = two stools on white. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of the top of the petal backrest.

COMPOSITION
- Two or three rounded PETALS of the backrest top fill the upper part of the frame, seen from the front and slightly above, with the stitched channels running down between them; below, the plump padding of the channels curving away into soft shadow.
- Macro lens, shallow depth of field: the scalloped edge of the central petal is sharp, the rest melts into blur. Soft directional light from the upper left, grazing the pile so it shows lighter and deeper greens.

THE MATERIAL
- Soft short-pile velvet in deep DARK GREEN (bottle green), gentle sheen, crisp tone-on-tone stitching in the channels; NOT leather, NOT linen, NOT bright emerald.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees, like image 3: the backrest on the LEFT of the image, the front of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: the shell rising from the back of the seat with its scalloped top, the thick round seat edge-on, only TWO black legs, the front one on the RIGHT and the rear one on the LEFT, splayed (the far legs hidden exactly behind them); the footrest frame seen edge-on as a thin horizontal black bar, low.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the stool: the petal backrest and the round seat.

COMPOSITION
- Seamless pure white background. Close crop: only the petal backrest and the round seat, plus the top of the black legs at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right part of the backrest and of the seat go OUT of frame on the right (about one fifth of their width); the left side is fully visible with white space on the left.
- Top of the petals about 12% from the top; front edge of the seat about 72% from the top.
- Three-quarter front view, turned about 25 degrees to the left; camera a little above the seat, looking slightly down into the shell. 100 mm lens, f/8. Soft studio light.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool, PERFECTLY FRONTAL, symmetrical: the row of petals and the channels facing the camera, the round seat, the two front legs splayed symmetrically, the front bar of the footrest horizontal.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool seen PERFECTLY FROM BEHIND, symmetrical: we face the smooth rounded back of the shell with its scalloped top edge.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the stool.

COMPOSITION
- Close crop, three-quarter rear view like image 4: the rounded back of the shell with its scalloped petal top, the side of the round seat beyond it.
- The stool is BIG and cut by the frame: the left side of the shell goes out of frame on the LEFT edge; the bottom of the image cuts a little under the seat, showing only the top of the black legs. The right side is fully visible with white space on the right.
- Top of the petals about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. The velvet pile reads.

{PRODUIT}

{DOS}

{REGLES}"""
T['11-trois-quarts-avant'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool in THREE-QUARTER FRONT view: turned about 35 degrees to the LEFT, so we see its front and its RIGHT side.
- Slightly right of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['12-situation'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, the second lifestyle image of an e-commerce product page. Same kitchen and same stools as the first image, another framing.

COMPOSITION
- This time the camera stands about 35 degrees to the LEFT of the island's front axis, a little above seat height, 35 mm lens, f/4: the walnut island front recedes toward the RIGHT of the image.
- ONE stool in a three-quarter view, close to the camera, standing against the island, its seat under the edge of the travertine worktop; a second identical stool further along the SAME island, smaller in the image. Both fully visible from the top of the petals down to the feet, nothing cropped.
- The front stool fills about 35% of the image width and about 60% of its height, slightly left of center; the front stool is sharp, the far end of the island blurs softly.
- The seats are about 27 cm below the worktop.
- No text, no card, no label anywhere: a plain lifestyle photograph.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
