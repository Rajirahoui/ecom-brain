# Écrit les prompts du carrousel v2 du tabouret de bar en velours bleu roi à dossier tressé en demi-lune, assise ronde cerclée d'or,
# vérin, repose-pieds et socle dorés, hauteur réglable (assise de 56 à 77 cm), lot de 2 (Temu 604165178808964, coloris « BLU »),
# décor D3. PC, 21-11. Même dessin que le velours tressé crème doré du lot (../../tabouret-velours-tresse-creme-dore-v2/, Mac), autre
# fiche Temu ; structure de ../../tabouret-simili-bordeaux-pied-dore-reglable-v2/_travail/ecrire_prompts.py (PC, 21-11).
# ⛔ Pivot : la fiche Temu annonce « structure pivotante » et une rotation à 360° ; non montré, non écrit (règle de Raji).
#
# Références : 1 = galerie/14 (deux tabourets bleus sur fond blanc ; le 22-11, refs/1 contenait par erreur galerie/13, velours vert avec main et texte, gardée dans _travail/ref1-erreur-galerie13-vert.jpg : images 01 et 02 faites avec, sorties bleues et fidèles) ; 2 = photo client de l'avis n° 11, coloris BLU (dossier tressé et
# assise vus d'en haut : vraie couleur, bleu roi profond) ; 3 = galerie/02 (vérin doré et repose-pieds de près) ; 5 = galerie/05
# (cotes) ; 6 = recadrage de la photo client (velours de l'assise et cerclage doré).
# Pas de vraie vue de dos (aucune photo ne montre l'arrière du dossier tressé) : 9 = trois-quarts depuis l'autre côté, 10 = gros plan
# du vérin, du repose-pieds et du socle dorés. Avis : aucun en français (italien, espagnol, allemand ; le seul avis BLU utilisable dit
# « super ») : 12 = 2e photo en situation, sans texte.
#
# Décor D3 « Bois cannelé miel », déjà pris par l'original coussins vert, le tabouret extérieur résine tressée (îlot à 102 cm, bol noir
# et lavande) et des copies (simili rouge « cuir » ; simili gris « cuir » du 21-11 : 25 degrés à droite, bol blanc et monstera). Ici :
# appareil à 25 degrés à GAUCHE, un peu au-dessus de l'assise, théière blanche et petite fougère en pot, lumière venant de la droite.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
P.mkdir(exist_ok=True)
REF3 = ("Use the 3 attached images ONLY as product reference; ignore everything around the stool in them, only the stool matters. "
        "Image 1 = supplier picture of two of these stools on white: their exact shape, the braided half-moon backrest with its gold "
        "frame, the round seat, the gold column, footrest ring and base. "
        "Image 2 = real customer photo of the same stool seen from above: its TRUE deep royal blue velvet and the braid pattern. "
        "Image 3 = supplier close-up of the gold column and the gold footrest ring.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the pictures, do not redesign it:
- bar stool in soft VELVET of a deep ROYAL BLUE, a rich saturated cobalt blue like the customer photo (image 2). Not navy, not turquoise, not light blue, not purple;
- a low BACKREST curved in a HALF-MOON around the back of the seat, made of thick padded velvet bands BRAIDED together in a chunky woven pattern, exactly like images 1 and 2; along its top edge a thin polished GOLD tube, with two gold posts at its ends;
- a ROUND padded SEAT in the same royal blue velvet, with a thin GOLD ring running all around its edge;
- under the seat, a single polished GOLD gas-lift COLUMN with a small gold height-adjustment lever;
- a round GOLD FOOTREST RING around the column, about one third of the way up;
- a wide round GOLD base, slightly flared like a trumpet.
Height adjustable by gas lift: seat height from 56 to 77 cm, total height from 81 to 102 cm; seat about 40 cm across; base about 39 cm across.
No legs, no armrests, no buttons, no tufting, no piping in another color, no chrome, no wood, no label, no tag, no logo, nothing that is not in the pictures."""
FINI = ("Real photograph look: true velvet texture with a soft sheen and visible pile, lighter where the light grazes the braid; polished "
        "gold metal with warm soft reflections. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the base.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
SOCKET = ("a French type E socket: a square white plate with a round recessed face, exactly TWO round holes side by side in its middle "
          "and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock; nothing between the two holes, nothing below them "
          "at 6 o'clock, no metal clips on the sides, no slot, no rectangular pins: not a German, British or American socket")
DECOR = f"""THE KITCHEN (decor D3, "Bois cannelé miel")
Kitchen island with a fluted honey-oak front and a white quartz worktop, warm beige plastered wall behind, two wooden cutting boards leaning on the wall, wide oak floorboards, warm afternoon light.
In detail: a kitchen island about 92 cm high, its front made of vertical FLUTED honey-oak panels, topped with a white quartz worktop. Behind it: a warm beige plastered wall and low beige cabinets with a white quartz top, two wooden cutting boards leaning against the wall on the back worktop. Wide oak floorboards. On the island worktop, two objects only: a matte white ceramic teapot near its LEFT end and a small green fern in a white pot near its RIGHT end. One white French wall socket (round, with two round holes, European style) on the beige plastered wall just above the back worktop, on the right: {SOCKET}. No food anywhere: no fruit, no bread, no bowl of food.
Warm afternoon light from an off-frame source on the RIGHT, soft shadows of the stools on the floorboards. The royal blue velvet and the gold stand out richly against the honey oak and the white quartz."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No animal. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools, and no other stool in the image, standing side by side along the front of the fluted oak island, about one stool-width apart, both in a three-quarter front view, so the braided backrests, the round seats and the gold columns read clearly.
- The camera is NOT facing the island: it stands about 25 degrees to the LEFT of the island's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6. The island front recedes gently toward the RIGHT of the image.
- Both stools fully visible from the top of the backrest down to the gold base, nothing cropped. Together they fill about 55% of the image width (NOT more) and about 55% of its height, centered.
- The top edge of the worktop sits about one third down from the top of the image. The oak floor fills the lower quarter.
- The seats are set about 27 cm below the worktop; the braided backrests stay well under the worktop edge.
- The French wall socket is in focus enough to read: {SOCKET}.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see the curve of the braided backrest, the round seat with its gold ring, the gold lever, the column, the footrest ring and the base.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole braided half-moon backrest and the front of the round seat.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each round seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the bases.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE stool on a seamless pure white background, no props, at its LOWEST height.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the backrest, of the round seat and of the base reads clearly.
- SMALL in the frame: about 40% of the image width and 65% of the image height. Its axis at about 42% of the width. Top of the backrest at about 20% from the top; bottom of the base at about 85% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-velours'] = """Use the 2 attached images ONLY as material reference: real customer photos of the stool. Image 1 = close-up of the royal blue velvet seat and its gold ring. Image 2 = the braided backrest and the seat seen from above. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of the braided velvet backrest meeting the round seat.

COMPOSITION
- In the upper part of the frame, two or three thick padded velvet bands of the backrest BRAIDED over each other, their soft folds and the pile catching the light; in the lower part, the edge of the round seat with the thin polished gold ring running along it.
- Macro lens, shallow depth of field: the braid in the center is sharp, the far parts melt into blur. Soft directional light from the upper left, grazing the pile so it shows lighter and deeper shades of blue.

THE MATERIAL
- Soft velvet in deep ROYAL BLUE (saturated cobalt blue), visible pile with a soft sheen; polished gold metal. NOT navy, NOT turquoise, NOT leather.

RULES
No text, no logo, no watermark, no person, no hand, no animal, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: the braided backrest seen from the side, curving around the back of the seat, its gold top tube and post; the round seat edge-on with its gold ring; the gold lever under the seat; the straight gold column; the footrest ring seen edge-on as a thin horizontal gold bar; the base flat on the floor.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 70% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the stool: the braided backrest and the round seat.

COMPOSITION
- Seamless pure white background. Close crop: only the braided backrest with its gold top tube and posts and the round seat with its gold ring, plus the top of the gold column at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right end of the backrest and the right part of the seat go OUT of frame on the right (about one fifth of their width); the left side is fully visible with white space on the left.
- Top of the backrest about 15% from the top; front edge of the seat about 70% from the top.
- Three-quarter front view, turned about 25 degrees to the left; camera a little above the seat, looking slightly down onto it, so the braid and the round seat read. 100 mm lens, f/8. Soft studio light.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool, PERFECTLY FRONTAL, symmetrical: the whole braided half-moon backrest facing the camera, the round seat seen as a wide oval, the gold column, the footrest ring and the base.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-trois-quarts-droite'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE stool in THREE-QUARTER FRONT view from the OTHER side: turned about 35 degrees to the RIGHT, so we see its front and its LEFT side, the braid curving around.
- Slightly left of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down, so the top of the round seat is visible.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['10-gros-plan-pied'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the LOWER PART of the stool, like image 3: the gold column, the lever, the footrest ring and the base.

COMPOSITION
- Close crop, three-quarter view: the underside of the blue seat with its gold ring at the very top edge, the small gold lever, the polished gold column, the round gold footrest ring, the wide gold base on the floor.
- The stool is BIG and cut by the frame: the top of the image cuts the seat; the base sits at the bottom with a little white space under it.
- Camera at the height of the footrest ring. 100 mm lens, f/8. Seamless pure white background, large soft studio light, warm soft reflections in the gold.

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
- This time the camera stands about 35 degrees to the RIGHT of the island's front axis, a little above seat height, 35 mm lens, f/4: the fluted oak island front recedes toward the LEFT of the image.
- ONE stool in a three-quarter view, close to the camera, standing against the island, its seat under the edge of the quartz worktop; a second identical stool further along the SAME island, smaller in the image. Both fully visible from the top of the backrest down to the base, nothing cropped.
- The front stool fills about 35% of the image width and about 55% of its height, slightly right of center; the front stool is sharp, the far end of the island blurs softly.
- The seats are set about 27 cm below the worktop.
- No text, no card, no label anywhere: a plain lifestyle photograph.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
