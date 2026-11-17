# Écrit les prompts du carrousel v2 du tabouret simili cuir anthracite à dossier ajouré, réglable (Temu 601099678696130), décor D15.
# Copie de ../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py : seuls le bloc produit (PRODUIT, DOS, FINI),
# la matière de l'image 4, le décor et les références changent. Les mots propres au gris dans les cadrages
# (« six squares », « linen-look weave ») sont remplacés par leur équivalent pour cette coque baquet à nervures verticales et ouverture.
# Image 6 : cadrage de profil strict renforcé dès le 1er essai (leçon du rouge, coque baquet du même type).
# D15 a un îlot : composition du gabarit (tabourets devant l'îlot), pas d'adaptation.
# Image 9 : 2e essai, le 1er (_travail/09-dos-essai1-rejete.png) avait le levier du mauvais côté (à gauche vu de dos, comme vu de face).
# Image 1 : 2e essai. Le 1er (_travail/01-ilot-deux-tabourets-essai1-rejete.png) montrait une prise Schuko (clips en haut et en bas)
# et un îlot taupe : prise décrite avec sa broche de terre, îlot gris clair plus clair que les façades.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference. Photo 1 = supplier photo of the exact model in anthracite, two stools in a "
        "three-quarter front view: the exact shape of the bucket shell, the open cut-out, the vertical channels of the backrest, the black "
        "lever, column, footrest ring and disc base. Photo 2 = real customer photo of the same stool in the same anthracite: the TRUE color, "
        "the open cut-out and the black metal parts. Photo 3 = real customer photo, close-up: the vertical channel stitching of the backrest, "
        "the open cut-out, the smooth seat and the true matte anthracite.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (" Photo 4 = real customer photo of the SAME model in the same anthracite, seen "
       "from behind (the stool in the middle, three-quarter rear view): use it for the back.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- bar stool upholstered in MATTE faux leather (PU) in ANTHRACITE: a very dark charcoal grey, almost black, like photos 1, 2 and 3. Not brown, not light grey, not glossy, not patent;
- ONE rounded BUCKET shell: a rounded backrest whose curved sides wrap forward and slope down into the front corners of the seat, in one continuous piece. Seen from the front, the shell is widest at the top of the backrest and narrows toward the seat;
- an OPEN horizontal oval cut-out, a real see-through gap, between the bottom edge of the backrest and the back of the seat: we can see through it;
- ONLY the inner face of the backrest is channelled: VERTICAL stitched lines divide it into about six soft vertical flutes; the curved sides, the outer back and the seat are smooth; thin topstitched seams outline the edges of the shell;
- a padded, smooth, NOT channelled seat cushion; its front edge is a smooth rounded band with a thin topstitched seam;
- MATTE BLACK metal underneath, no chrome at all: a short black height lever sticking out under the seat on one side, one slim matte black gas-lift column, a round black tubular footrest ring around the column at about half its height, a wide, flat, round matte black disc base.
No armrests, no legs, no chrome, no label, no tag, no logo, no buttons, no piping in another color, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4): the outer back of the bucket shell is one smooth, plain, rounded surface of anthracite faux leather, "
       "with no channels, no seam down the middle and no handle; a thin topstitched seam runs along its rounded top edge; it curves around "
       "both sides and down to the seat. Under the lower edge of the backrest, the narrow open gap of the cut-out and the rear edge of the "
       "padded seat. Below: the black lever, the black column, the black footrest ring and the black disc base.")
FINI = ("Real photograph look: matte faux leather with a fine, subtle natural grain and a very soft low sheen, crisp vertical channel "
        "stitching and topstitched seams, matte black powder-coated metal. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the base.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE ROOM (decor D15, "Taupe et cave à vin")
A kitchen with matte taupe-grey cabinets with slim handles, a PALE GREY kitchen island, clearly lighter than the taupe cabinets, with a thick light stone worktop, about 90 cm high. On the back wall, a built-in tall glass-front cabinet with a few glass jars and drinking glasses on its shelves, no bottles at all. Light oak wide-plank floor. On the island worktop, two objects at most: a small potted green plant and a stoneware carafe of water. A plain skirting board, one white French wall socket (round, with two round holes, European style) low on the wall: a French type E socket, a round recessed face with exactly TWO round holes side by side and ONE small round metal earth pin sticking out of the recess just above them; NO metal clips at the top and bottom of the recess (not a German Schuko socket), no slot, no third hole, no rectangular pins, not a British or American socket. No food anywhere.
Soft daylight from an off-frame source on the left, soft shadows of the stools on the floor."""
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
- Both stools fully visible from the top of the backrest down to the round base, nothing cropped. Together they fill about 60% of the image width and about 70% of its height, centered.
- Camera at seat height, facing the island front, 40 mm lens, f/5.6. The top edge of the worktop sits about one quarter down from the top of the image. The floor fills the lower quarter.
- The seats are about 26 cm below the worktop, like a real 90 cm kitchen island; the top of each low backrest stays just under the edge of the worktop.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the smooth outer side of the shell, the lever, the footrest ring and the base.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole inside of the bucket with its vertical channels and the open cut-out is visible.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under each base.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the backrest and of the seat reads clearly.
- SMALL in the frame: about 45% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the backrest at about 15% from the top; bottom of the base at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-simili'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the stool. Photo 1 gives the TRUE color: anthracite, a very dark charcoal grey, almost black. Photo 2 shows the upholstery up close: matte faux leather with a fine subtle grain, with soft vertical flutes separated by stitched channel lines. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this faux leather alone.

COMPOSITION
- The faux leather fills the whole frame, edge to edge. No stool, no metal, no background, no object.
- Upper part: two soft padded flutes of the channel stitching, slightly out of focus. One stitched channel line between two flutes crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; the padding swells softly on each side of it, the hollow of the stitched line falls into soft shadow, the neat row of stitches is visible inside it.
- Macro lens, shallow depth of field: the stitched line and the stitches are sharp, the top melts into blur. Soft directional light from the upper left, so the dark material still reads clearly.

THE MATERIAL
- Matte faux leather (PU), NOT velvet, NOT fabric, NOT patent, NOT glossy plastic. Exact color of photo 1: anthracite, very dark charcoal grey, almost black. Not brown, not blue, not light grey.
- Fine subtle natural grain visible up close, a very soft low sheen on the swells.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: we do NOT see into the bucket and NONE of the vertical channels is visible. We see only the smooth plain outer side of the shell: its outline rises from the rounded front edge of the seat on the right, along the curved side, up to the rounded top of the backrest on the left, which leans back slightly. Below: the thick seat seen edge-on, the black lever, the black column, the footrest ring seen edge-on as a thin horizontal bar, the flat disc base seen from the side.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the bucket shell with its vertical channels, the open cut-out and the seat.

COMPOSITION
- Seamless pure white background. Close crop: only the bucket shell and the seat, plus the very top of the black column at the bottom edge.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the vertical channel stitching, the soft flutes, the topstitched seams, the open cut-out, the smooth seat and the fine grain of the faux leather.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical, the whole inside of the bucket with its vertical channels and the open cut-out facing the camera.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the plain smooth outer back of the bucket shell.
- The height lever is on the stool's own right-hand side: seen from the front it sticks out on the LEFT of the picture, so seen from behind, in this image, it sticks out under the seat on the RIGHT side of the image.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view: the plain smooth outer back of the bucket shell and its rounded top edge with its topstitched seam, with part of the seat visible beyond.
- The stool is BIG and cut by the frame: the left part of the shell goes out of frame on the LEFT edge; the bottom of the image cuts just under the seat, showing only the top of the column. The right end of the shell is fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp faux-leather grain and seams.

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
- The CENTER of the image, about 40% of the width, shows only the pale grey island front, the edge of the stone worktop, the taupe cabinets behind and the floor: no stool, no object there.
- Camera at seat height, facing the island, 35 mm lens, f/5.6. Top edge of the worktop about one third from the top. Floor in the lower quarter.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
