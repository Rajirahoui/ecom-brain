# Écrit les prompts du carrousel v2 du tabouret de bar pliant noir à haut dossier, assise fixe à 77 cm, hauteur totale 120 cm,
# lot de 2 (Temu 604195763654611), décor D2.
# Copie du kit du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py), par le pliant effet rotin
# (../../tabouret-pliant-effet-rotin-marron-80-cm-v2/_travail/ecrire_prompts.py) pour le pliage, et le cannage
# (../../tabouret-cannage-rotin-bois-66-cm-v2/) pour le dos pris sur une photo du fournisseur : même structure de prompts ;
# seuls le bloc produit (PRODUIT, DOS, FINI), la matière de l'image 4, le décor et les références changent.
# Cas particuliers du brief (17-11) et des précisions du 18-11 :
# - pas de photo client (3 avis, aucun avec photo) : les références sont des photos du fournisseur (galerie/07, 04, 08, 05) ;
# - tabouret pliant : toujours montré DÉPLIÉ ; le mécanisme (long tube continu du dossier au pied avant, pied arrière articulé
#   juste au-dessus de l'arrière de l'assise, petite entretoise plate rivetée, arceau repose-pieds en U) est décrit d'après
#   galerie/02, 04, 05, 07 et 08 ;
# - vue de dos réelle : oui, du fournisseur (galerie/05, trois-quarts arrière ; galerie/09 montre le même dos, plié) :
#   les images 9 et 10 restent des vues de dos (photo 4 jointe) ;
# - hauteur fixe (77 cm) : voir guide_hauteurs.py ;
# - avis : n° 3 de avis.json, « Tabourets de très bonne qualité. » : l'image 12 garde la carte (12-fond-avis + carte_avis.py).
# Décor D2 « Tasseaux noyer et travertin » : déjà servi au crème (rotation repartie, consigne du 18-11). Texte de la bibliothèque
# gardé mot pour mot ; composition changée pour que les deux images 1 ne se ressemblent pas : caméra de biais (îlot en diagonale,
# bout de l'îlot visible à droite) au lieu de face, noyer plus clair (miel) pour que le noir ressorte, autres objets sur le plan
# (un pichet en céramique crème vide et un pot de terre cuite avec un pothos, au lieu de la carafe, du vase d'olivier et de la planche).
# Îlot décrit à 105 cm pour une assise à 77 cm (28 cm d'écart) ; le haut du dossier (120 cm) dépasse le plan d'environ 15 cm.
# Lancer : python3 ecrire_prompts.py
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference; ignore everything around the chair in them. "
        "Photo 1 = exact shape of the folding bar chair from the supplier, three-quarter front view: the tall black resin backrest "
        "with its carry-handle slot, the dished black seat, the slim black steel tubes, the U-shaped footrest loop at the front. "
        "Photo 2 = the same chair seen from the side: the long tube that runs from the backrest down to the front foot, the rear leg "
        "hinged on it just above the back of the seat, which together form a tall narrow A, and the footrest loop sticking out at the front. "
        "Photo 3 = closer view of the same chair: the TRUE matte black of the resin and of the tubes, the seat, the small flat steel "
        "brace with its silver rivets at the side of the seat, and the side of the backrest.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (
    " Photo 4 = real photo of the SAME model seen from behind, three-quarter rear view: use it for the back of the backrest "
    "(hollow moulded back with its rim, the handle slot and the recessed pockets) and for the frame seen from behind.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- a tall FOLDING bar chair with a TALL BACKREST, always shown fully UNFOLDED, standing open on its four feet, ready to sit on, never folded. NO armrests, NO cushion, NO upholstery, NO swivel, NO gas lift, NO central column, NO round base, NO wood, NO chrome;
- everything is matte BLACK: black moulded resin seat and backrest, black steel tubes, like photos 1 and 3;
- the seat: one moulded black resin seat, 39 x 39 cm, square with rounded corners, gently dished, its front edge rolled down and rounded; at the back it rises in two soft mounds with a small rounded notch in the middle of its back edge;
- the backrest: a wide black resin panel at the top of the frame, about as wide as the seat and about 25 cm tall, gently curved around the sitter, with rounded top corners and a thick rounded rim; one oblong carry-handle slot is cut right through it near the top centre. Its lower edge sits about 15 cm above the seat: open gap between the seat and the backrest. It is fixed on the two tubes by small silver rivets on each side;
- the frame: slim round matte black steel tubes, about 2 cm thick. On each side ONE long straight tube runs from inside the backrest, past the side of the seat, down to the FRONT foot: the backrest upright and the front leg are one continuous tube, leaning back as it rises. The two REAR legs are hinged on these long tubes a little above the back edge of the seat and splay BACKWARD to the floor: seen from the side, the frame is a tall narrow A, like photo 2. On each side, a short flat steel brace with small silver rivets links the rear leg to the side of the seat. This is the folding mechanism: keep the hinges, the braces and the rivets exactly like photos 2 and 3;
- footrest: a U-shaped loop of the same black tube, fixed on the two front legs about 28 cm above the floor and sticking out forward; just under it, a thin straight cross bar between the two front legs. Between the two rear legs, one thin straight cross bar, low. Small black caps on the four feet;
- seat height 77 cm, total height 120 cm.
No label, no tag, no logo, no text, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4): the back of the backrest is the hollow moulded back of the black resin panel: a thick raised rim all "
       "around, the carry-handle slot through it near the top, and below it a symmetrical row of FOUR deep recessed vertical oblong pockets, "
       "all the same size and evenly spaced, each with two small horizontal stiffening ribs inside; small silver rivets on each side where the panel holds the two tubes. Below it: the two long tubes going down past "
       "the back corners of the seat; the rear legs, hinged on them just above the seat, splay toward the camera down to the floor, with "
       "their low cross bar; the back edge of the seat with its small notch; further away, the front legs and the U-shaped footrest loop.")
FINI = ("Real photograph look: matte black moulded resin with a fine pebbled grain that catches tiny highlights, slim matte black "
        "powder-coated steel tubes with soft satin highlights, small silver rivets. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE KITCHEN (decor D2, "Tasseaux noyer et travertin")
Kitchen island clad in vertical walnut slats with a thick honed travertine worktop, beige limewash plaster wall, large beige stone floor tiles, low raking sunlight from the left casting long shadows across the floor.
In detail: the island front and its end panel are made of narrow vertical walnut slats in a warm medium honey-brown, clearly LIGHTER than the black chairs; the thick honed travertine worktop, warm beige with small natural pores and soft veins, about 105 cm high (a raised bar-height island), overhangs a little on the side facing the camera. Behind the island, a beige limewash plaster wall with soft cloudy brush marks and a plain beige skirting board; nothing hangs on the wall. One white French wall socket (round, with two round holes, European style) low on the plaster wall, just above the skirting board. On the worktop, only two objects: a large handmade cream ceramic jug, empty, and a small terracotta pot with a green trailing pothos plant. Large square beige stone floor tiles with thin joints. No food anywhere.
Low raking sunlight enters from an off-frame source on the left: warm patches of light and long soft shadows of the chairs across the stone floor. The black chairs stand out clearly against the honey walnut slats and the beige floor."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI
# PRISE durcie après le 1er essai de l'image 1 (prise allemande : broche en haut, marque en bas et point au centre).
PRISE = ("- The wall socket on the plaster wall is the classic FRENCH socket used in France and Belgium (type E), seen straight on and "
         "clearly readable: a square white plate with a round recessed white face; inside it, exactly two round holes side by side on a "
         "horizontal line, and ABOVE them ONE single short round metal earth PIN that sticks OUT toward the viewer (12 o'clock). "
         "Below the two holes the round face is a smooth, unbroken white bowl: nothing at 6 o'clock, no pin, no clip, no dot, no slot. "
         "Nothing between the two holes. No metal clips at the sides or at the bottom: clips are German Schuko, and a German socket is WRONG. "
         "Read it like a tiny face: two round eyes (the holes), one dot on the forehead (the pin), and NOTHING under the eyes.")

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical folding bar chairs, both UNFOLDED, standing side by side in front of the long side of the kitchen island, about one chair-width apart, both facing the camera in a slight three-quarter view, turned a little to the left, so their tall backrests, their seats, the A of their legs and their footrest loops read clearly.
- Both chairs fully visible from the top of the backrest down to the four feet, nothing cropped. Together they fill about 60% of the image width and about 75% of its height, centered.
- The camera stands to the front RIGHT of the island, at about 25 degrees to its long side, a little above seat height, 40 mm lens, f/5.6: the island runs slightly diagonally from the right toward the left background, and its right END, also clad in walnut slats, shows on the right of the image. The top edge of the worktop sits about one third down from the top of the image; the plaster wall shows above it. The stone floor fills the lower quarter.
- The seats are about 28 cm below the worktop, like real bar chairs at a 105 cm island: the worktop is clearly higher than the seats, and the top of the backrests rises about 15 cm above the worktop.
{PRISE}

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical folding bar chairs, both UNFOLDED, on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT chair: turned about 40 degrees to the right, three-quarter view like photo 1: we see its front and its left side, the tall narrow A of the long tube and the rear leg, the brace and rivets at the side of the seat, the footrest loop.
  - RIGHT chair: almost facing the camera, turned about 10 degrees to the left: the whole front of the backrest with its handle slot, the dished seat and the U-shaped footrest loop at the front.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE folding bar chair, UNFOLDED, on a seamless pure white background, no props.
- Almost FRONTAL: turned only about 10 degrees to the right, like the supplier's dimension photo: the front edge of the seat runs almost HORIZONTALLY across the image and the backrest is seen almost from the front, so the full width of the backrest and of the seat reads clearly. The two long tubes look almost vertical. (2nd try: the 1st base was turned about 30 degrees, its seat edge slanted.)
- SMALL in the frame: about 72% of the image height. Its axis at about 40% of the width. Top of the backrest at about 13% from the top; bottom of the feet at about 86% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-resine'] = """Use the 2 attached photos ONLY as material reference: supplier photos of the chair (photo 1: close view of the backrest and the seat in sunlight; photo 2: the seat and its side). Look at the resin: matte BLACK moulded plastic with a fine pebbled grain, like fine sand or orange peel, that catches tiny dull highlights in the light. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this resin surface alone.

COMPOSITION
- The resin surface fills the whole frame, edge to edge. No tube, no rivet, no background, no object.
- Upper part: the flat top of the seat, slightly out of focus. Its thick rounded front edge crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; the edge rolls down and away into soft shadow below it.
- Macro lens, shallow depth of field: the rounded edge and the grain on it are sharp, the top melts into blur. Soft directional light from the upper left, grazing the surface so the fine grain reads clearly and a soft highlight runs along the rounded edge.

THE MATERIAL
- HARD, rigid moulded black polypropylene, like the top of a folding plastic table or a garden chair: a fine, even, uniform stipple moulded into the plastic, all the bumps the same size, with NO creases, NO wrinkles, NO cracks, NO lines, NO pores. It must NOT look like leather, NOT like skin, NOT soft. NOT glossy plastic, NOT fabric, NOT wood, NOT metal, NOT grey. Deep black, with only soft dull highlights.
- The edge is a crisp, regular moulded radius, perfectly smooth in shape, like an injection-moulded part.

RULES
No text, no logo, no watermark, no person, no hand, no object, no water drops.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding bar chair, UNFOLDED, in PURE SIDE PROFILE, seen exactly from one side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT. The tubes on the far side are hidden exactly behind the near ones.
- In this side view, like photo 2: the backrest seen edge-on at the top as a thin curved panel, leaning back; the long tube going from it straight down and FORWARD to the front foot at the lower right; the rear leg hinged on that tube a little above the back of the seat and going down and BACKWARD to the rear foot at the lower left: a tall narrow A; the seat seen edge-on, level, between them, with the small brace and its rivets at its side; the U-shaped footrest loop seen from the side as a short horizontal bar sticking out forward from the front leg, about 28 cm above the floor; the low cross bars seen end-on.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the folding bar chair: the backrest and the seat.

COMPOSITION
- Seamless pure white background. Close crop: only the backrest, the open gap under it and the seat, plus the top of the legs at the bottom edge.
- The chair is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the carry-handle slot, the rounded rim of the backrest, the dished seat with its notch at the back, the silver rivets at the sides and the fine grain of the resin.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding bar chair, UNFOLDED, PERFECTLY FRONTAL, symmetrical: the whole front of the backrest with its handle slot facing the camera, the two long tubes going straight down to the front feet, the U-shaped footrest loop and the cross bar under it at the front, the rear legs further back between them.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding bar chair, UNFOLDED, seen PERFECTLY FROM BEHIND, symmetrical: we face the hollow moulded back of the backrest.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the folding bar chair.

COMPOSITION
- Close crop, three-quarter rear view like photo 4: the hollow moulded back of the backrest with its rim, its handle slot and its recessed pockets, the hinge of the rear leg on the long tube, and part of the seat visible beyond.
- The chair is BIG and cut by the frame: the left part of the backrest goes out of frame on the LEFT edge; the bottom of the image cuts just under the seat. The right end of the backrest is fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp resin grain, ribs and rivets.

{PRODUIT}

{DOS}

{REGLES}"""
T['11-trois-quarts-avant'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding bar chair, UNFOLDED, in THREE-QUARTER FRONT view, the MIRROR of photo 1: turned about 35 degrees to the LEFT, so we see its front and its RIGHT side, with the A of the long tube and the rear leg, the brace and its rivets.
- Slightly right of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['12-fond-avis'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1. It will be the background of a customer review card placed in the CENTER afterwards, so the center must stay calm and empty.

COMPOSITION
- Exactly TWO identical folding bar chairs, both UNFOLDED, in front of the kitchen island, FAR APART: one near the LEFT edge, one near the RIGHT edge, both fully visible from the top of the backrest down to the four feet, nothing cropped.
- Each chair turned about 30 degrees toward the center.
- The CENTER of the image, about 40% of the width, shows only the walnut slats of the island, the travertine worktop, the plaster wall and the floor: no chair there. The jug and the plant stand on the worktop near the right end, behind the right chair.
- Camera a little above seat height, slightly to the LEFT of the island, at about 15 degrees to its long side, 35 mm lens, f/5.6. Top edge of the worktop about one third from the top. Floor in the lower quarter.
- The seats are about 28 cm below the worktop; the top of the backrests rises a little above it.
- (2nd try: the 1st background had a German socket, with a mark at the top, one in the middle and one at the bottom.) The French socket is low on the plaster wall to the right of the island, seen straight on: ONLY two holes and ONE pin above them.
{PRISE}

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
