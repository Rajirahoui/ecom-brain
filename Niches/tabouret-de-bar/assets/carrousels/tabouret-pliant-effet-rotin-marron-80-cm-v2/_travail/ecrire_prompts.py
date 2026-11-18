# Écrit les prompts du carrousel v2 du tabouret de bar pliant effet rotin marron, sans dossier, assise fixe à 80 cm,
# lot de 2 (Temu 603357506816352), décor D26.
# Copie du kit du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py), par l'acacia
# (../../tabouret-acacia-rond-75-cm-v2/_travail/ecrire_prompts.py), l'autre tabouret rond sans dossier, sans dos réel et sans avis :
# même structure de prompts ; seuls le bloc produit (PRODUIT, FINI ; pas de DOS), la matière de l'image 4, le décor et les
# références changent, plus les cadrages d'un tabouret PLIANT à pieds en X.
# Cas particuliers du brief (17-11) et des précisions du 18-11 :
# - pas de photo client (un seul avis, une note sans texte ni photo) : les trois références sont des photos du fournisseur
#   (galerie/08, les deux tabourets recadrés chacun seul, et galerie/06 pour l'assise) ;
# - tabouret pliant : toujours montré DÉPLIÉ ; le mécanisme (pieds croisés en X, rivet de pivot au croisement, deux barres
#   repose-pieds, coude des pieds sous les barres) est décrit d'après galerie/03, 04 et 08 ;
# - sans dossier : l'image 7 devient un gros plan de l'assise ;
# - pas de vue de dos réelle, et ce tabouret n'a pas de dos (aucune photo n'en désigne un) : les images 9 et 10 deviennent deux
#   autres positions vues sur les vraies photos (9 = de face, légèrement plongeante, dessus de l'assise visible, angle de
#   galerie/04 et 08 ; 10 = gros plan du croisement des pieds, des deux repose-pieds et des embouts, de trois-quarts, coupé à gauche) ;
# - hauteur fixe : voir guide_hauteurs.py ;
# - image 12 = « situation » : aucun avis avec texte (avis.json : un seul avis, 5 étoiles, sans texte).
# D26 a un îlot (« a walnut island ») : composition du gabarit. Îlot décrit à 107 cm pour une assise à 80 cm (27 cm d'écart).
# Pour que les tabourets marron foncé ressortent, la façade de l'îlot est en noyer miel, nettement plus clair, et le sol en
# travertin pâle.
# Lancer : python3 ecrire_prompts.py
import sys
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference; ignore everything around the stool in them. "
        "Photo 1 = exact shape of the folding bar stool from the supplier, three-quarter view: the round woven seat, "
        "the slim brown steel legs crossing in an X with the small silver pivot rivets, the two footrest bars, the small bend "
        "of the legs at the bars and the black foot caps. "
        "Photo 2 = supplier close-up of the seat: the TRUE color of the dark brown resin, its woven rattan-effect relief, "
        "the curved carry-handle slot through the seat and the ribbed edge. "
        "Photo 3 = the same stool from another angle, closer to a front view: the two footrest bars at two heights and the "
        "legs splaying outward to the floor.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- FOLDING BACKLESS bar stool, always shown fully UNFOLDED and standing on its four feet: NO backrest, NO armrests, NO cushion, NO swivel, NO gas lift, NO central column, NO round footrest ring, NO wood;
- the seat is a flat ROUND disc, about 30 cm across and about 3 cm thick, in moulded dark chocolate-brown resin: its top has a woven RATTAN-EFFECT basket-weave relief (flat strands woven over and under in a staggered pattern), its rim all around is wrapped in short vertical bands, each about 1 cm wide and set side by side like rattan binding wound around the rim, perpendicular to the edge, and near one edge a curved carry-handle slot goes right through the seat, like photo 2;
- the legs are SLIM round steel tubes, only about 1.5 cm thick (thin compared with the 30 cm seat), lacquered dark metallic brown with a soft bronze sheen, like photos 1 and 3. Four legs in two pairs. Seen from the side, the two pairs CROSS IN A TALL X: on each side, one leg runs from under the back of the seat down to the front, the other from under the front of the seat down to the back, and they cross a little above mid-height, about 50 cm above the floor, where a small silver pivot rivet joins them. This is the folding mechanism: keep the X and the two pivot rivets exactly like the photos;
- the top of each leg is fixed under the seat near its edge; the seat sits flat on top of the X;
- in each pair, the two legs are joined by ONE straight horizontal footrest bar of the same brown tube: TWO footrest bars in total, both running across the width of the stool, about 20 and 25 cm above the floor, one slightly higher than the other. At each footrest bar the legs bend slightly (a small kink) and their lower part splays outward to the floor, so the four feet stand wider apart than the seat;
- four small black rubber caps on the feet;
- seat top 80 cm from the floor, footprint 32.5 x 29 cm.
No label, no tag, no logo, nothing that is not in the photos."""
FINI = ("Real photograph look: moulded resin seat with a crisp woven rattan-effect relief and a soft satin sheen, slim steel "
        "tubes with a smooth dark metallic-brown lacquer catching thin highlights, small black rubber caps. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
DECOR = """THE KITCHEN (decor D26, "Travertin et bois du soir")
Warm wood kitchen with a travertine worktop and travertine backsplash, a walnut island, low golden evening light from the side, ceramic bowls and a linen towel.
In front: a solid walnut kitchen island, its front facing the camera made of vertical walnut slats in a warm medium honey-brown, clearly LIGHTER than the dark chocolate-brown stools, topped with a thick honey-beige travertine worktop with its natural small pores and soft veins, about 107 cm high (a raised bar-height island), with a small overhang on the side facing the camera. Behind it, along the back wall: warm oak cabinets with flat doors and slim brass pulls, a travertine back worktop and a travertine backsplash up to the oak wall cabinets; on the back worktop, only a short stack of handmade cream ceramic bowls and a wooden cutting board leaning against the backsplash. One white French wall socket (round, with two round holes, European style) on the travertine backsplash just above the back worktop: a French type E socket, a square white plate with a round recessed face, exactly TWO round holes side by side and a small round earth pin above them; no slot, no third hole, nothing below the holes, not a German, British or American socket. Large pale travertine floor tiles, warm cream with thin soft joints. On the island worktop, only two objects: a large handmade ceramic bowl, empty, and a folded natural linen towel. No food anywhere: no fruit, no bread, no bowl of food.
Low golden evening light from an off-frame source on the left side, raking across the room: warm long soft shadows of the stools on the travertine floor, a warm glow on the walnut and the travertine. The dark brown stools stand out clearly against the lighter honey walnut front of the island and the pale travertine floor."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI
PRISE = ("- The wall socket on the backsplash is a FRENCH socket, seen from the front: a square white plate with a round recessed white "
         "face; inside it, exactly two round holes side by side on a horizontal line, and ONE single small round metal earth pin sticking "
         "out at the TOP of the round face (12 o'clock). The bottom of the round face (6 o'clock) is EMPTY: no pin, no clip, no dot. "
         "No dot between the holes, no clips at the sides. A German Schuko socket (metal earth clips at the top AND the bottom) is WRONG. "
         "Read it like a tiny face: two round eyes (the holes) and one dot on the forehead (the pin), and NOTHING under the eyes.")

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical folding backless bar stools, both UNFOLDED, standing side by side in front of the kitchen island, about one stool-width apart, both in a slight three-quarter view, turned a little to the left, so the X of their legs and their two footrest bars read clearly.
- Both stools fully visible from the top of the seat down to the four feet, nothing cropped. Together they fill about 60% of the image width, centered.
- Camera a little above seat height, facing the island, 40 mm lens, f/5.6. The top edge of the island worktop sits about one third down from the top of the image; the travertine backsplash and the oak wall cabinets show at the top. The pale travertine floor fills the lower quarter.
- The seats are about 27 cm below the island worktop, like real bar stools at a 107 cm bar-height island: the worktop is clearly higher than the seats.
{PRISE}

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical folding backless bar stools, both UNFOLDED, on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 45 degrees, in three-quarter view: the tall X of the legs on one side reads clearly with its pivot rivet, and the two footrest bars run toward the back.
  - RIGHT stool: almost from the front, turned about 10 degrees to the left: the two footrest bars run across the stool at two heights and the legs splay outward below them.
- Same scale and seat height. Both fully visible, nothing cropped; together about 70% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the woven top of each seat is visible as a thin ellipse. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE folding backless bar stool, UNFOLDED, on a seamless pure white background, no props.
- FRONTAL: the stool is seen squarely from the front: the two footrest bars run straight across the image, parallel to its bottom edge, one slightly higher than the other; the four legs are seen side by side, the X of each side seen edge-on; below the bars the legs splay outward symmetrically to the four black caps.
- SMALL in the frame: about 35% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the seat at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-rotin'] = """Use the 2 attached photos ONLY as material reference: supplier close-ups of the stool's round seat (photo 1: the woven top, the carry-handle slot and the ribbed edge; photo 2: closer, the woven strands). Look at its surface: moulded resin with a woven rattan-effect relief, flat strands about 1 cm wide woven over and under in a staggered basket-weave, each strand with fine lengthwise grooves like real rattan, dark chocolate brown with slightly lighter brown on the raised strands; the rim of the seat is wrapped in short vertical bands, about 1 cm wide, side by side, each band running from the top surface down over the rim, perpendicular to the edge, separated by small grooves, like rattan binding wound around it. That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this seat surface alone.

COMPOSITION
- The seat surface fills almost the whole frame. No legs, no background, no object.
- The woven top fills the upper two thirds, its strands running across it. Its curved front edge crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; below that edge, the rim turns down: it shows the short vertical bands wound around it, each band PERPENDICULAR to the edge, like the lower part of photo 1, NOT smooth, NOT lines running along the edge; then it turns away into soft shadow; the very bottom corner fades into a soft neutral shadow.
- Macro lens, shallow depth of field: the edge and the weave near it are sharp, the far part of the seat melts into blur. Soft directional light from the upper left, raking across the weave so every strand casts a tiny shadow.

THE MATERIAL
- Moulded resin with a rattan-effect weave, satin: NOT natural light rattan, NOT wicker, NOT wood, NOT fabric, NOT glossy plastic, NOT black. Exact colors of the photos: dark chocolate brown, a slightly lighter warm brown on the tops of the strands, darker in the gaps.

RULES
No text, no logo, no watermark, no person, no hand, no object, no water drops.
Real photograph look, crisp woven relief. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding backless bar stool, UNFOLDED, in PURE SIDE ELEVATION, seen exactly from one side at 90 degrees: the plane of the X legs is perfectly parallel to the image, the two legs on the far side are hidden exactly behind the two near ones.
- In this side view: the round seat seen exactly edge-on as a thin flat slab on top, with its ribbed edge; below it, the two near legs form a tall X, crossing at the small silver pivot rivet a little above mid-height; the two footrest bars run straight away from the camera, so they are seen END-ON as two small round tube ends on the legs, at about 20 and 25 cm from the floor; the legs go on down to the black foot caps.
- Nothing else sticks out: no footrest bar seen lengthwise, no extra leg, no stub. The X is symmetrical: its two feet stand at equal distance from the axis of the seat.
- PROPORTIONS like photo 1: a TALL, SLENDER stool. The height from the floor to the top of the seat is about 2.7 times the diameter of the seat. The X is NARROW: under the seat the two legs start about half a seat-width apart, and on the floor the two feet stand only about one seat-width apart (29 cm), not wider.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the folding bar stool: the round woven seat.

COMPOSITION
- Seamless pure white background. Close crop: the round seat with its woven rattan-effect top, its ribbed edge and its curved carry-handle slot, and the top part of the slim brown legs fixed under it, going out of the bottom edge.
- Just under the seat the slim legs come down almost vertically, close to the edge of the seat, nearly parallel. They cross much lower, about 28 cm under the seat, OUTSIDE this close-up: no crossing and no rivet in this image, only the straight upper parts of the legs.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- The seat top seen as a wide ellipse, its back edge about 15% from the top, its front edge about 45% from the top; the carry-handle slot near the far edge of the seat.
- Turned very slightly to the left; camera above the seat, looking down at about 30 degrees. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the woven strands, the ribbed edge and the smooth brown lacquer of the tubes.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding backless bar stool, UNFOLDED, seen STRICTLY FROM THE FRONT, perfectly symmetrical: the two footrest bars run straight across the image, parallel to its bottom edge, one slightly higher than the other; the four legs are seen side by side, the X of each side seen edge-on; below the bars the legs splay outward symmetrically to the four black caps.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-vue-plongeante'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding backless bar stool, UNFOLDED, seen from the FRONT and SLIGHTLY FROM ABOVE: the camera stands about 50 cm above the seat and about 1.5 m in front of the stool, looking down at about 25 degrees. The whole round woven top of the seat is visible as a wide ellipse, with its basket-weave relief and its carry-handle slot near the far edge.
- The stool is turned about 15 degrees to the right: the two footrest bars run across it at two heights, and the X of the legs on its left side shows narrowly with its pivot rivet.
- Centered, fully visible from the seat to the four feet, filling about 75% of the image height.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['10-gros-plan-repose-pieds'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the LOWER PART of the folding bar stool: the X crossing of the legs, the two footrest bars and the feet.

COMPOSITION
- Close crop, three-quarter view from the right: the stool is turned about 35 degrees to the right.
- The stool is BIG and cut by the frame: the top of the image cuts the legs a little above the silver pivot rivets of the X (no seat visible). The LEFT edge of the image cuts straight through the front-left leg: part of that leg, and the end of the footrest bar that joins it, are OUTSIDE the frame on the left. The right legs are fully visible down to their black caps, with white space on the right.
- Visible: the slim brown steel legs crossing in an X, a small silver pivot rivet at a crossing, the two straight footrest bars at two heights, the small bend of the legs at the bars, the black rubber caps on the white floor.
- Camera at the height of the footrest bars, looking very slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp tube edges, smooth dark metallic-brown lacquer with thin highlights.

{PRODUIT}

{REGLES}"""
T['11-trois-quarts-avant'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding backless bar stool, UNFOLDED, in THREE-QUARTER FRONT view, the MIRROR of photo 1: the stool is turned the other way than in photo 1.
- The stool is turned about 30 degrees to the LEFT: the two footrest bars are seen in perspective, and the X of the legs on its right side reads clearly with its pivot rivet.
- Slightly right of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down, so the woven top of the seat reads as a thin ellipse.
{STUDIO}

{PRODUIT}

{REGLES}"""
# Image 12 (brief § 3) : pas d'avis utilisable, pas de carte : une 2e photo en situation sans aucun texte, mêmes décor et produit que l'image 1.
T['12-situation'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, the second lifestyle image of an e-commerce product page. Same kitchen and same stools as the first image, another framing.

COMPOSITION
- ONE folding backless bar stool, UNFOLDED, in a three-quarter view, standing close to the kitchen island, its seat just under the overhang of the worktop; a second identical stool further along the SAME island, ALSO right against its walnut front, under the same worktop overhang, smaller in the image. The island runs on past the second stool to the right edge of the image: the second stool is NOT beyond the end of the island and NOT standing in the middle of the room. Both fully visible from the seat down to the feet, nothing cropped.
- The front stool fills about 30% of the image width and about 65% of its height, slightly left of center.
- Camera a little above seat height, at an angle of about 30 degrees to the island, 35 mm lens, f/4: the front stool is sharp, the end of the island blurs softly.
- The seats are about 27 cm below the island worktop.
{PRISE}

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
