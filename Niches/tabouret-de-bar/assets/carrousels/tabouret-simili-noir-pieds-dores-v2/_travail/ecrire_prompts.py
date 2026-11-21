# Écrit les prompts du carrousel v2 du tabouret de bar en simili cuir noir à dossier surpiqué, quatre pieds en métal doré et repose-pieds
# doré, assise fixe (environ 65 cm, estimée sur photo ; 100 cm au total), lot de 2 (Temu 604251329790160), décor D26. PC, 21-11.
# Structure de ../../tabouret-simili-bordeaux-pied-dore-reglable-v2/_travail/ecrire_prompts.py (PC, 21-11).
#
# Références (photos du fournisseur ; aucun avis sur la fiche) : 1 = galerie/09 recadrée sur le tabouret (encarts et texte
# « Stabil & Kratzfest » retirés) ; 2 = galerie/10 recadrée (deux tabourets, texte et pastille retirés) ; 3 et 6 = galerie/07
# recadrée sur le dossier surpiqué (texte et main retirés). Pas de vue de dos : 9 = trois-quarts depuis l'autre côté, 10 = gros plan
# des pieds dorés et du repose-pieds. Aucun avis : 12 = 2e photo en situation, sans texte.
#
# Décor D26 « Travertin et bois du soir », déjà pris par l'original pliant effet rotin et par des copies (gris accoudoirs
# « c-avec-accoudoir » ; rotin « beige » du 21-11 : 25 degrés à droite, cruche verte d'olivier et planche en noyer). Ici : appareil
# à 25 degrés à GAUCHE, un peu au-dessus de l'assise, vase blanc de palmes séchées et petit plateau en laiton avec un verre vide,
# lumière dorée venant de la droite.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
P.mkdir(exist_ok=True)
REF3 = ("Use the 3 attached images ONLY as product reference; ignore everything around the stool in them, only the stool matters. "
        "Image 1 = supplier picture of the stool alone in three-quarter view: its exact shape, the black backrest and seat, the four "
        "gold legs and the gold footrest frame. "
        "Image 2 = supplier picture of two of these stools: their proportions and colors. "
        "Image 3 = supplier close-up of the inside of the backrest: the exact stitched pattern.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the pictures, do not redesign it:
- bar stool upholstered in smooth BLACK faux leather (PU) with a soft satin sheen, like images 1 to 3. Not grey, not brown, not velvet, not fabric;
- a gently curved BUCKET BACKREST, a little wider at the top, with softly rounded top corners, its sides curving slightly forward; its INSIDE face has a STITCHED PATTERN: about six vertical channels side by side, and across the middle a row of pointed V-shaped stitch lines, like a row of pointed arches, exactly like image 3; its outside is plain;
- a thick padded SEAT cushion, almost square with rounded corners and a softly rounded front edge, smooth;
- FOUR slim round metal legs in shiny GOLD, tapering toward the floor and splayed slightly outward, with small floor caps;
- a SQUARE GOLD FOOTREST FRAME of slim tube joining the four legs, about one third of the way up.
Total height 100 cm, about 42 cm wide and 45 cm deep; fixed seat height (about 65 cm).
No armrests, no swivel, no gas lift, no central column, no wood, no chrome, no buttons, no piping in another color, no label, no tag, no logo, nothing that is not in the pictures."""
FINI = ("Real photograph look: smooth black faux leather with a fine grain, soft creases and crisp stitch lines; shiny gold metal with "
        "warm soft reflections. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
SOCKET = ("a French type E socket: a square white plate with a round recessed face, exactly TWO round holes side by side in its middle "
          "and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock; nothing between the two holes, nothing below them "
          "at 6 o'clock, no metal clips on the sides, no slot, no rectangular pins: not a German, British or American socket")
DECOR = f"""THE KITCHEN (decor D26, "Travertin et bois du soir")
Warm wood kitchen with a travertine worktop and travertine backsplash, a walnut island, low golden evening light from the side.
In detail: a solid walnut kitchen island about 92 cm high, its front made of vertical walnut slats in a warm medium honey-brown, topped with a thick honey-beige travertine worktop with its natural small pores. Behind it, along the back wall: warm oak cabinets with flat doors and slim brass pulls, a travertine back worktop and a travertine backsplash. Large pale travertine floor tiles with thin soft joints. On the island worktop, two objects only: a matte white ceramic vase with a few dried palm leaves near its LEFT end and a small round brass tray with one empty glass tumbler near its RIGHT end. One white French wall socket (round, with two round holes, European style) on the travertine backsplash just above the back worktop, on the left: {SOCKET}. No food anywhere: no fruit, no bread, no bowl of food.
Low golden evening light from an off-frame source on the RIGHT, raking across the room, long soft shadows of the stools on the travertine floor. The black faux leather and the gold legs stand out clearly against the honey walnut and the pale travertine."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools, and no other stool in the image, standing side by side along the front of the walnut island, about one stool-width apart, both in a three-quarter front view, so the stitched backrests, the seats and the gold legs read clearly.
- The camera is NOT facing the island: it stands about 25 degrees to the LEFT of the island's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6. The island front recedes gently toward the RIGHT of the image.
- Both stools fully visible from the top of the backrest down to the feet, nothing cropped. Together they fill about 55% of the image width (NOT more) and about 60% of its height, centered.
- The top edge of the worktop sits about one third down from the top of the image. The travertine floor fills the lower quarter.
- The seats are about 27 cm below the worktop, like real stools at a 92 cm kitchen island; the top of each backrest rises a little above the worktop edge.
- The French wall socket on the backsplash is in focus enough to read: {SOCKET}.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see the stitched inside of the backrest, the side of the seat, two gold legs on that side and the footrest frame.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole stitched backrest and the front of the seat.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the backrest, of the seat and of the footrest frame reads clearly.
- SMALL in the frame: about 40% of the image width and 70% of the image height. Its axis at about 42% of the width. Top of the backrest at about 15% from the top; bottom of the feet at about 85% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-surpiqures'] = """Use the 2 attached images ONLY as material reference: supplier pictures of the stool. Image 1 = close-up of the inside of the black backrest with its stitched pattern. Image 2 = the stool alone. That is the exact material and pattern to show.

Create ONE ultra-realistic macro photograph, square 1:1, of the stitched inside of the backrest.

COMPOSITION
- The inside face of the black backrest fills the frame: the vertical stitched channels and the row of pointed V-shaped stitch lines across them, seen slightly from the side so the padding between the seams reads in soft relief; the rounded top edge of the backrest crosses the top of the frame.
- Macro lens, shallow depth of field: the pointed stitch lines in the center are sharp, the edges melt into blur. Soft directional light from the upper left, a soft satin sheen on the padding.

THE MATERIAL
- Smooth black faux leather (PU), fine grain, soft satin sheen, crisp tone-on-tone stitching; NOT velvet, NOT fabric.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: the curved backrest rising from the back of the seat, the thick seat cushion edge-on, only TWO gold legs, the front one on the RIGHT and the rear one on the LEFT, slightly splayed (the far legs hidden exactly behind them); the footrest frame seen edge-on as a thin horizontal gold bar between them.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the stool: the stitched backrest and the seat.

COMPOSITION
- Seamless pure white background. Close crop: only the backrest and the seat, plus the top of the gold legs at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right part of the backrest and of the seat go OUT of frame on the right (about one fifth of their width); the left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 72% from the top.
- Three-quarter front view, turned about 25 degrees to the left; camera a little above the seat, looking slightly down onto it. 100 mm lens, f/8. Soft studio light. Crisp stitch lines.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool, PERFECTLY FRONTAL, symmetrical: the stitched backrest, the front of the seat, the two front gold legs splayed symmetrically and the front bar of the footrest horizontal.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-trois-quarts-droite'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool in THREE-QUARTER FRONT view from the OTHER side: turned about 35 degrees to the RIGHT, so we see its front and its LEFT side.
- Slightly left of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down, so the top of the seat is visible.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['10-gros-plan-pieds'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the LOWER PART of the stool: the gold legs and the gold footrest frame.

COMPOSITION
- Close crop, three-quarter view: the underside of the black seat at the very top edge, the four slim tapered gold legs, the square gold footrest frame, the small floor caps.
- The stool is BIG and cut by the frame: the top of the image cuts just under the seat; the LEFT edge cuts the far legs. The feet stand at the bottom with a little white space under them.
- Camera at the height of the footrest. 100 mm lens, f/8. Seamless pure white background, large soft studio light, warm soft reflections in the gold.

{PRODUIT}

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
- This time the camera stands about 35 degrees to the RIGHT of the island's front axis, a little above seat height, 35 mm lens, f/4: the walnut island front recedes toward the LEFT of the image.
- ONE stool in a three-quarter view, close to the camera, standing against the island, its seat under the edge of the travertine worktop; a second identical stool further along the SAME island, smaller in the image. Both fully visible from the top of the backrest down to the feet, nothing cropped.
- The front stool fills about 35% of the image width and about 60% of its height, slightly right of center; the front stool is sharp, the far end of the island blurs softly.
- The seats are about 27 cm below the worktop.
- No text, no card, no label anywhere: a plain lifestyle photograph.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
