# Écrit les prompts du carrousel v2 du tabouret de bar pliant noir à petit dossier, assise fixe à 60 cm, lot de 2
# (Temu 603446023411305, coloris Noir), décor D27.
# Copie du kit du gris (../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py) : même structure de prompts,
# seuls le bloc produit (PRODUIT, DOS, FINI), la matière de l'image 4, le décor et les références changent.
# Cas particuliers du brief (17-11 et 18-11) appliqués ici :
# - aucune photo client (2 avis, notes seules, sans photo) : les trois références produit viennent du fournisseur
#   (galerie/01 recadrée sur le tabouret ouvert, galerie/02 recadrée sous le plan, galerie/09) ;
# - vue de dos réelle chez le fournisseur (galerie/04, trois-quarts arrière, recadrée sous le titre) : 09 et 10 restent des vues de dos ;
# - avec dossier : l'image 7 garde le gros plan dossier + assise ;
# - aucun avis avec texte : l'image 12 devient « 12-situation » (2e photo en situation, sans texte) ;
# - tabouret pliant (précision du 18-11) : toujours DÉPLIÉ ; le mécanisme (deux cadres en U croisés en X, boulons de pivot,
#   charnières de l'assise à l'arrière, tringle sous l'arrière de l'assise, clips sous l'avant, barre repose-pieds entre les
#   pieds avant) est décrit d'après galerie/01, 02, 04, 05 et 09.
# D27 n'a pas d'îlot : comme D4 pour le gris, les tabourets sont devant la table haute en bois, ici à 90 cm (assise fixe à 60 cm,
# 25 à 30 cm d'écart, plan de 85 à 90 cm comme la fiche).
# Refaite : 01, sortie au 1er essai avec une prise allemande (une broche en haut ET un point en bas, marques sur les côtés) :
# la phrase PRISE dit en plus que le bas de l'alvéole est vierge et qu'il n'y a aucun clip sur les côtés. Le 2e essai a encore
# donné la prise allemande : le 3e ajoute l'image du cadran (broche à midi, rien à 6 h, 3 h et 9 h).
# Refaite : 03-cotes-base, sortie au 1er essai de trois-quarts (environ 35°) et à 85 % de la hauteur : le cadrage demande
# maintenant une vue de face stricte (5° au plus), petite dans le cadre.
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference; ignore everything around the stool in them (walls, wooden slats, "
        "kitchen, floor, light, the other stool). Photo 1 = supplier photo: the exact shape of the folding stool, unfolded, "
        "three-quarter front view, its front pointing toward the front right. Photo 2 = supplier photo of the same model, two stools: "
        "the right one is seen almost from the side and shows how the two leg frames cross in an X, the pivot bolts and the "
        "footrest bar. Photo 3 = supplier close-up of the backrest and the seat: the TRUE black wood-grain finish of the boards, "
        "how the backrest board sits on the bent top of the frame, the black clips under the front of the seat and the thin rod "
        "under its rear edge.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (" Photo 4 = supplier photo of the SAME model seen from behind, "
        "three-quarter rear view: use it for the back.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- a FOLDING bar stool with a small backrest, always shown UNFOLDED, standing open and ready to sit on, never folded. NO armrests, NO cushion, NO upholstery, NO central column, NO gas lift, NO round base;
- the frame is made of slim round matte BLACK steel tubes, about 2.5 cm across, and is two frames hinged together, exactly like photos 1 and 2:
  1) the BACK frame: one long tube bent into a tall inverted U. Its top is a short horizontal bar with rounded corners that carries the backrest; its two uprights lean back slightly above the seat, pass just behind the two rear corners of the seat and continue in a straight line down and FORWARD to the two FRONT feet;
  2) the FRONT frame: a shorter inverted-U tube whose rounded top runs just under the FRONT edge of the seat; its two legs run down and BACKWARD to the two REAR feet;
  - seen from the side, the two frames form a tall X: they cross about 20 cm below the seat, held by one small round pivot bolt on each side;
  - ONE thin straight horizontal footrest bar joins the two FRONT feet (the lower ends of the back frame), about 15 cm above the floor; small black plastic caps on the four feet;
- the seat: a flat SQUARE board, 32 x 32 cm, about 2 cm thick, with slightly rounded corners, level. At the back it is hinged to the two uprights by small black brackets just under its rear corners, with a thin black rod across under its rear edge; at the front it rests on the top of the front frame through two small black clips;
- the backrest: a small flat horizontal RECTANGULAR board, 26 cm wide and about 10 cm tall, with rounded corners, fixed on the FRONT of the top bar of the back frame, its top edge a little above the bar;
- both boards have the same finish: matte BLACK with fine, wavy, light silver-grey wood-grain lines (an open-grain ash look), exactly like photo 3. Not brown, not natural wood, not grey, not glossy;
- seat height 60 cm, total height 87 cm, 37 cm wide and 45 cm deep at the floor.
No chrome, no gold, no label, no tag, no logo, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4): the back of the backrest board, the same black with light grey grain, sits just in front of the "
       "top bar of the frame, so from behind the bent black bar crosses the back of the board; on the bar, two small silver screw heads, "
       "and below the bar in the middle, a small black metal tab with one screw. Under the rear edge of the seat, the thin black rod "
       "between the two uprights and the small black hinge brackets. Below, the X of the legs with its pivot bolts and, at the far side, "
       "the footrest bar between the front feet.")
FINI = ("Real photograph look: matte black powder-coated steel tubes with soft satin highlights along their curves, black boards with "
        "a fine light silver-grey wood grain. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
PRISE = ("The wall socket low on the white wall is FRENCH (type E): a white square plate with a round recess, exactly two round holes "
         "side by side and ONE small round metal earth pin sticking out at the TOP edge of the recess. The BOTTOM edge of the recess is "
         "plain and empty: no second pin, no dot, no clip at the bottom, nothing on the sides. It is NOT a German Schuko socket (that one "
         "has two metal clips, top and bottom): exactly three features only, two holes and one pin at the top. Below the two holes "
         "the white recess is completely blank: no dot, no hole, no screw, no mark of any kind; no metal clip on the left or right edge. "
         "Think of a clock face: the earth pin is a short metal cylinder standing out of the recess at 12 o'clock; at 6 o'clock, 3 o'clock "
         "and 9 o'clock there is nothing at all.")
DECOR = """THE ROOM (decor D27, "Table haute de salle à manger")
Dining area with a solid wood high bar table in the middle of the room, a jute rug, a white wall with one framed abstract print, a paper pendant lamp above, oak floor.
A calm dining corner, no kitchen in sight. In the middle of the room: a solid light oak high table at counter height, about 90 cm high, with a thick rectangular oak top about 4 cm thick and four sturdy square solid oak legs, its long side facing the camera. It stands on a large flat-woven natural jute rug. Behind it, about two metres back: a plain warm-white plastered wall with a plain white skirting board; on the wall, one large framed abstract print in a thin oak frame, with soft beige, sand and terracotta shapes only (no figure, no face, no letters); one white French wall socket (round, with two round holes, European style) low on the wall, just above the skirting board. A large round white paper lantern pendant lamp hangs above the table. A tall green olive tree in a plain cream ceramic pot stands on the floor near the wall. Light oak wide-plank floor. On the table top, only two objects: a matte cream stoneware vase with a few dried branches and a small stack of two books. No food anywhere: no fruit, no bread, no bowl of food.
Soft warm daylight from an off-frame source on the left, soft shadows of the stools on the rug and the floor. The black stools stand out clearly against the light oak, the jute and the white wall."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-table-haute-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical folding bar stools, both UNFOLDED and standing open, side by side in front of the high oak table, about one stool-width apart, both in a slight three-quarter front view, turned a little to the left. Only these two stools in the whole image.
- Both stools fully visible from the top of the backrest down to the four feet, nothing cropped. Together they span about 60% of the image width, centered.
- Camera at seat height, facing the table, 40 mm lens, f/5.6. The top edge of the table sits about one third down from the top of the image. The floor fills the lower quarter.
- The seats are about 30 cm below the table top, like real counter stools at a 90 cm table: the table top is clearly higher than the seats, and the top of each backrest stays just below the table top.
- {PRISE}

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical folding bar stools, both UNFOLDED and standing open, on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: three-quarter view, the same direction as photo 1: its front points toward the front RIGHT of the image, about 40 degrees off the camera axis; we see the front of the seat, the X of the legs on its side with the pivot bolt, and the footrest bar.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole front of the backrest board and of the seat, the rounded top of the front frame under the seat, the footrest bar straight across between the front feet.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE folding bar stool, UNFOLDED and standing open, on a seamless pure white background, no props.
- FRONTAL, like a front elevation: the backrest board and the front edge of the seat face the camera squarely, turned at most 5 degrees, so the full width of the backrest board, of the seat and of the front feet reads clearly as straight horizontal lines; the footrest bar straight across between the front feet. NOT a three-quarter view.
- SMALL in the frame, with a lot of white around it: about 35% of the image width and only 70% of the image height. Its axis at about 45% of the width. Top of the backrest at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white bands on the left and on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-veinage'] = """Use the 2 attached photos ONLY as material reference: supplier close-ups of the stool's seat and backrest boards. Look at their finish: a matte black board with fine, wavy, light silver-grey wood-grain lines, an open-grain ash look (the grey lines are the pores of the grain, lighter than the black). That is the exact material and color to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this board alone.

COMPOSITION
- The board fills almost the whole frame. No metal, no background, no object.
- The flat top of the square seat board fills the upper two thirds, its grain lines running across. Its softly rounded front edge crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom; below that edge, the 2 cm thick edge band turns away into soft shadow; the very bottom corner fades into a soft neutral shadow.
- Macro lens, shallow depth of field: the edge and the grain near it are sharp, the far part of the board melts into blur. Soft directional light from the upper left, a soft satin highlight running along the rounded edge.

THE MATERIAL
- A black wood-grain board: deep matte black with fine, wavy, slightly broken light silver-grey grain lines that catch the light; a smooth flawless surface, no scratch, no chip. NOT brown, NOT natural wood color, NOT grey overall, NOT glossy, NOT marble, NOT stone.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look, natural grain. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding bar stool, UNFOLDED and standing open, in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- In this side view the frame draws a tall X, like the right stool of photo 2 seen fully from the side: the long back tube rises from the front foot at the bottom RIGHT, runs up and back in a straight line past the rear edge of the seat and ends at the top LEFT, where it carries the backrest board seen edge-on, leaning back slightly. The shorter front tube runs from just under the front edge of the seat (right) down and back to the rear foot at the bottom LEFT. The two tubes cross about 20 cm below the seat, at one small round pivot bolt. The seat is a thin flat board seen edge-on, perfectly level. The footrest bar is seen end-on as a small round dot on the front leg, about 15 cm above the floor. Two feet with black caps rest on the floor; the far-side tubes hide exactly behind the near ones.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level: the top surface of the seat is NOT visible.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the folding bar stool: the backrest and the seat.

COMPOSITION
- Seamless pure white background. Close crop, like photo 3: the backrest board on the bent top of the frame, the two uprights, the seat board with its black clips underneath, and the upper part of the legs down to the bottom edge of the image.
- The stool is to the RIGHT of center and cut by the RIGHT edge of the image; its left side is fully visible with white space on the left.
- Top of the backrest about 12% from the top; front edge of the seat about 70% from the top.
- Three-quarter front view, the same angle as photo 3; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the light grey wood grain of both boards, their rounded corners, the bent tube at the top of the frame and the satin black steel.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding bar stool, UNFOLDED and standing open, PERFECTLY FRONTAL, symmetrical: the backrest board and the front edge of the seat face the camera squarely; the rounded top of the front frame runs just under the front edge of the seat; the legs spread symmetrically to the four feet; the footrest bar runs straight across between the two front feet.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding bar stool, UNFOLDED and standing open, seen PERFECTLY FROM BEHIND, symmetrical: we face the back of the backrest board with the bent top bar of the frame crossing it, and the rear edge of the seat.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the folding bar stool.

COMPOSITION
- Close crop, three-quarter rear view like photo 4: the back of the backrest board with the bent top bar of the frame crossing it, its two small silver screw heads and the small black tab with one screw; the two uprights; the rear edge of the seat with the thin black rod and the small hinge brackets under it, and part of the seat top beyond.
- The stool is BIG and cut by the frame: the left part of the backrest goes out of frame on the LEFT edge; the bottom of the image cuts about 15 cm under the seat, showing only the top of the legs. The right end of the backrest is fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp wood grain and satin black steel.

{PRODUIT}

{DOS}

{REGLES}"""
T['11-trois-quarts-avant'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE folding bar stool, UNFOLDED and standing open, in THREE-QUARTER FRONT view, the MIRROR of photo 1: its front points toward the front LEFT of the image, about 35 degrees off the camera axis, so we see its front and its right side, with the X of the legs, the pivot bolt and the footrest bar.
- Slightly right of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['12-situation'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, the second lifestyle image of an e-commerce product page. Same room and same stools as the first image, another framing. No text anywhere.

COMPOSITION
- ONE folding bar stool, UNFOLDED and standing open, in a three-quarter front view, standing close to the long side of the high oak table; a second identical stool, also unfolded, further along the SAME table, also against it, smaller in the image. Both fully visible from the top of the backrest down to the feet, nothing cropped.
- The front stool fills about 40% of the image width and about 65% of its height, slightly left of center.
- Camera a little above seat height, at an angle of about 30 degrees to the table, 35 mm lens, f/4: the front stool is sharp, the far end of the table blurs softly.
- The seats are about 30 cm below the table top; the top of each backrest stays just below the table top.
- {PRISE}

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
