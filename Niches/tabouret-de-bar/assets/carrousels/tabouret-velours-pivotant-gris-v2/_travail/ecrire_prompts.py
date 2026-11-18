# Écrit les prompts du carrousel v2 du tabouret pivotant velours gris profond à accoudoirs (Temu 601100684549472, coloris
# « Gris profond »), décor D8.
# C'est le MÊME modèle que le pivotant velours noir (../../tabouret-velours-pivotant-noir-v2/, même fiche Temu) : même structure
# d'images, mêmes cotes, même guide (53 à 73 cm : îlot et bar, pas de table haute). Seuls le coloris et le décor changent.
# Structure des prompts : celle du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py), par la version du
# pivotant marron (../../tabouret-velours-pivotant-marron-v2/_travail/ecrire_prompts.py), même coque baquet à losanges.
#
# Dos : les prompts du noir (16-11) décrivaient un dos matelassé de losanges. La photo réelle de dos de ce coloris (avis n° 64,
# Gris profond, avis-photos/064-2.jpeg) et la galerie du fournisseur (galerie/09.jpg) montrent un extérieur de coque UNI, comme
# chez le marron (avis n° 8). Ici le dos est uni : on suit la photo réelle.
#
# Décor D8 « Enduit arrondi et zellige vert » : 2e usage. Le 1er (../../tabouret-industriel-noir-bois-sans-dossier-v2/) était
# cadré de face, avec cruche d'olivier et carafe sur l'îlot, deux globes opalins, étagère en noyer, applique en laiton, prise sur
# le zellige, lumière de gauche. Consigne du 18-11 (images 1 différentes) : ici caméra de biais (30 degrés sur la DROITE de l'axe
# de l'îlot, son bout arrondi visible à droite avec la prise française), hotte en enduit au lieu de l'étagère et des globes,
# vase de tulipes blanches et bougeoir en laiton sur le plan, lumière de droite.
# Hauteur de l'îlot : 90 cm (assise vers 62-65 cm, 25 à 28 cm d'écart), comme le noir.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference; ignore their rooms, floors and objects, only the stool matters. "
        "Photo 1 = supplier photo of this exact bar stool in grey, two of them: the left one in three-quarter view, the right one "
        "from the front. Use it for the exact shape; its grey is a little too light and too bluish, the TRUE color is the one of "
        "photos 2 and 3. Photo 2 = real customer photo of two of these stools in the same deep grey, from the front: the TRUE color, "
        "the diamond quilting of the backrest and armrests, the plain seat, the black metal. Photo 3 = real customer photo of the same "
        "deep grey stool, closer and from slightly above: the small stitched diamonds inside the backrest and on the armrests, the "
        "plain velvet seat cushion.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (
        " Photo 4 = real customer photo of the SAME deep grey model seen from behind: use it for the back.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- armchair-style swivel bar stool upholstered in DEEP GREY VELVET: a medium-dark neutral grey, like graphite, slightly cool, with a soft silvery sheen where the light grazes the pile; the seat cushion often reads one shade darker because of the direction of the pile, like photos 2 and 3. Not black, not light silver, not blue, not taupe or brownish, not leather;
- ONE padded bucket shell: a backrest with softly rounded top corners, slightly flared and leaning back a little, which curves forward on both sides into two low padded armrests, all in one piece around the seat; the armrests are part of the upholstered shell, there are no tubes and no metal arms; their top edge slopes gently down toward the front;
- the INSIDE of the backrest and the inside and top of both armrests are quilted with a small stitched diamond (losange) pattern of fine stitched lines, exactly as in photos 2 and 3; a thin seam runs along the top edge of the backrest and of the armrests;
- the seat is a thick cushion in smooth plain grey velvet, WITHOUT quilting; the outside of the shell (the back and the outer sides) is plain smooth grey velvet, without quilting;
- matte BLACK metal underneath: a small black mounting plate under the seat, a short black height lever sticking out under the seat on one side, one slim matte black gas-lift column, a round black tubular footrest ring around the column at about one third of its height, a wide round flat matte black disc base, slightly domed in the middle.
No chrome, no gold, no label, no tag, no logo, no buttons, no piping in another color, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4): the outer back of the shell is one plain smooth grey velvet panel, with no quilting, no frame and no "
       "handle, gently curved, a little wider at the top than at the bottom, with rounded corners and a thin seam along its top edge and "
       "down each side; the armrests curve forward on each side; under the seat, the black mounting plate, the black lever, the black "
       "column, the footrest ring and the black disc base.")
FINI = ("Real photograph look: true velvet with a short dense pile, a soft silvery sheen and subtle light-and-dark shading where the pile "
        "changes direction, crisp diamond quilting stitches with a soft puffiness in each diamond, matte black metal with soft highlights. "
        "Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the base.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
SOCKET = ("a French type E socket: a square white plate with a round recessed face showing EXACTLY THREE FEATURES ONLY: two round holes "
          "side by side in its middle and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock. The rest of the round "
          "face is plain, smooth and empty: no screw or dot between the two holes, nothing at 3, 6 or 9 o'clock, no notch, no metal clips "
          "on the sides, no slot, no rectangular pins: not a German, British or American socket")
# Essai 1 de l'image 1 (_travail/01-ilot-deux-tabourets-essai1-prise.png) : image juste, mais prise sans broche de terre visible,
# avec une vis entre les trous et deux petites marques en haut et en bas du bord (lisible comme une prise allemande). Phrase ajoutée :
PIN = ("The earth pin of the socket must be clearly visible: a small bright round metal pin at 12 o'clock inside the round face, "
       "sticking out toward the camera and casting a tiny shadow. Nothing else on the face: no center screw, no mark at 6 o'clock.")
DECOR = f"""THE KITCHEN (decor D8, "Enduit arrondi et zellige vert")
Kitchen island with rounded corners finished in warm white plaster and a walnut worktop, bottle-green zellige backsplash behind, oak parquet floor, soft side light.
In detail: in front, a kitchen island about 90 cm high, its sides finished in smooth warm white lime plaster with softly ROUNDED corners, topped with a thick walnut worktop with a small overhang. Behind it, along the back wall: low warm white plaster cabinets with a walnut worktop, a backsplash of bottle-green zellige, small glossy handmade square tiles, slightly irregular, catching the light; above the back worktop, a large rounded range hood finished in the same warm white plaster. No wall cabinets, no shelf, no pendant lamp. Warm honey oak parquet floor in long straight planks, a plain skirting board. On the island worktop, two objects only: a tall clear glass vase with a few white tulips, and a slim brass candlestick with an unlit white candle. One white French wall socket (round, with two round holes, European style) on the plaster of the island's rounded END, just under the worktop: {SOCKET}. No food anywhere: no fruit, no bread, no bowl of food.
Soft natural daylight from an off-frame source on the RIGHT, soft shadows of the stools on the parquet. The deep grey velvet of the stools stands out clearly against the warm white plaster of the island and the green zellige."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools standing side by side along the front of the plaster island, about one stool-width apart, both in a three-quarter front view, so the quilted inside of each shell faces the camera.
- The camera is NOT facing the island: it stands about 30 degrees to the RIGHT of the island's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6. The island front recedes gently toward the LEFT of the image, and its rounded RIGHT END (warm white plaster, with the French wall socket under the worktop) shows on the right side of the image.
- Both stools fully visible from the top of the backrest down to the round base, nothing cropped. Together they fill about 60% of the image width (NOT more) and about 70% of its height, centered.
- The top edge of the walnut worktop sits about one third down from the top of the image, the green zellige and the plaster hood above it on the back wall. The floor fills the lower quarter.
- The seats are about 25 cm below the worktop, like real stools at a 90 cm kitchen island; the armrests stay just under the worktop.
- The French wall socket on the rounded end is in focus enough to read: {SOCKET}.
- {PIN}

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the plain outer side of the shell and of the armrest, the lever, the footrest ring and the base.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole quilted inside of the backrest and both armrests are visible.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under each base.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props.
- Almost frontal: turned only about 15 degrees to the right, so the full width of the backrest, of the armrests and of the seat reads clearly.
- SMALL in the frame: about 45% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the backrest at about 15% from the top; bottom of the base at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-velours'] = """Use the 2 attached photos ONLY as material reference: real customer photos of the deep grey velvet stool. Look at its velvet: a medium-dark neutral grey, like graphite, with a short dense pile, a soft silvery sheen, slightly lighter or darker where the pile is brushed the other way, and its small stitched diamond quilting. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this velvet alone.

COMPOSITION
- The velvet fills the whole frame, edge to edge. No stool, no metal, no background, no object.
- Upper part: quilted velvet, slightly out of focus. One stitched quilting line crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; the padding swells softly on each side of it, the hollow of the stitched line falls into soft shadow, the neat row of stitches is visible inside it.
- Macro lens, shallow depth of field: the stitched line and the stitches are sharp, the top melts into blur. Soft directional light from the upper left, grazing the pile so its sheen shows.

THE MATERIAL
- Soft upholstery velvet with a short dense pile, NOT linen, NOT leather, NOT bouclé, NOT corduroy. Exact color: deep neutral grey, graphite, slightly cool. Not black, not light silver, not blue, not brownish.
- Up close: the fine pile, a soft silvery satin sheen on the swells, darker in the hollow of the stitched line.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- In this side view: the shell seen from the side, the backrest leaning back slightly, the plain outer side of the armrest as a padded curve sloping gently down from the backrest toward the front of the seat; the black lever, the black column, the footrest ring seen edge-on, the disc base seen from the side.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the quilted backrest, the armrests and the seat.

COMPOSITION
- Seamless pure white background. Close crop: only the backrest, the armrests and the seat, plus the very top of the black column at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right armrest and the right part of the backrest go OUT of frame on the right; its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top, with clear white space above it; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the diamond quilting stitches, the soft puffiness of each diamond, the velvet pile and its sheen.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical, the whole quilted inside of the backrest and both armrests facing the camera.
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
- Close crop, three-quarter rear view: the plain outer back of the shell and the outer side of the armrest on the visible side, with part of the seat visible beyond.
- The stool is BIG and cut by the frame: the left part of the backrest goes out of frame on the LEFT edge; the bottom of the image cuts just under the seat, showing only the top of the column. The right end of the backrest and its armrest are fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp velvet pile and seams.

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
- Exactly TWO identical bar stools in front of the plaster island, FAR APART: one near the LEFT edge, one near the RIGHT edge, both fully visible, nothing cropped.
- Each stool turned about 30 degrees toward the center.
- The CENTER of the image, about 40% of the width, shows only the smooth warm white plaster front of the island, the edge of the walnut worktop, the green zellige above it and the floor: no stool, no object there.
- Camera a little to the right of the island's front axis (about 15 degrees), at seat height, 35 mm lens, f/5.6: the island front recedes very slightly toward the left. Top edge of the worktop about one third from the top. Floor in the lower quarter.
- The two objects of the worktop (the vase of white tulips and the brass candlestick) stand near the two ENDS of the worktop, above the stools, not in the center.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
