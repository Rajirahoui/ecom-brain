# Écrit les prompts du carrousel v2 du tabouret de bar transparent à pieds chromés, assise fixe à 66 cm (Temu 603524406589858), décor D1.
# Copie de ../../tabouret-cannage-rotin-bois-66-cm-v2/_travail/ecrire_prompts.py, elle-même copie du gris
# (../../tabouret-tissu-lin-gris-clair-v2/_travail/ecrire_prompts.py) : seuls le bloc produit (PRODUIT, DOS, FINI),
# la matière de l'image 4, le décor et les références changent. Les mots propres aux autres modèles dans les cadrages
# (cannage, coussin, contreplaqué, cadre noir) sont remplacés par leur équivalent pour ce tabouret : coque en plastique
# transparent incolore, renfort en X chromé sous l'assise, quatre pieds chromés, anneau repose-pieds chromé, patins noirs.
#
# Décor D1 « Cuisine sauge » : texte de la bibliothèque gardé. Il a déjà servi au pivotant velours noir
# (../../tabouret-velours-pivotant-noir-v2/, caméra de face, cruche d'eucalyptus et planche à découper sur le plan).
# Consigne du 18-11 : varier la composition pour que les deux images 1 ne se ressemblent pas. Ici : caméra de biais
# (30 degrés sur la gauche de l'îlot, le flanc gauche de l'îlot visible avec la prise française), et d'autres objets
# (vase blanc côtelé à branches d'olivier, carafe d'eau en verre sur un petit plateau rond en chêne).
#
# Pas d'avis sur la fiche Temu (0 avis) : image 12 = 2e photo en situation, sans texte (12-situation), même cuisine,
# autre cadrage (caméra de biais par la DROITE, un tabouret proche, le second plus loin le long de l'îlot).
# Vue de dos réelle chez le fournisseur (detail/14.jpg) : les images 9 et 10 restent des vues de dos.
# Image 3 (base des cotes), essai 1 : vue à 45 degrés (un pied devant au milieu), largeur d'assise illisible : « presque de face » précisé.
# Image 7, essai 1 : coque entière, haut du dossier collé au bord (2 %) : coupe à droite décrite deux fois, marge du haut rappelée.
# Image 7, essai 2 : coupe à droite et marge justes, mais renfort en « + » (un bras vers le milieu du bord avant, sans pied) : X diagonal précisé.
# Hauteur de l'îlot : 92 cm, assise fixe 66 cm + 26 cm, dans le plan conseillé de la fiche (90 à 96 cm).
# Le haut du dossier (102 cm) dépasse le plan d'environ 10 cm, comme sur les photos du fournisseur (galerie/01, 03).
from pathlib import Path
P = Path(__file__).resolve().parent.parent / 'prompts'
REF3 = ("Use the 3 attached photos ONLY as product reference; ignore their rooms, walls, curtains and objects, only the stool matters. "
        "Photo 1 = exact shape of the bar stool from the supplier, three-quarter front view on white. "
        "Photo 2 = supplier photo of the same stool standing in a room: it shows how CLEAR the shell really is: the wall, its moulding "
        "and the floor are seen through the backrest and the seat, sharp and with no tint. "
        "Photo 3 = supplier close-up under the seat: the polished chrome X brace bolted to the clear shell (four bolts with small round "
        "spacers), the tops of the chrome legs and the chrome footrest ring.")
REF4 = REF3.replace("the 3 attached", "the 4 attached") + (
    " Photo 4 = real supplier photo of the SAME model seen from behind: use it for the back only.")
PRODUIT = """THE PRODUCT, kept EXACTLY identical to the photos, do not redesign it:
- bar stool with a one-piece moulded SHELL in CRYSTAL-CLEAR, COLOURLESS transparent plastic, like photos 1 and 2: whatever is behind it is seen through it, sharp and undistorted. Not frosted, not milky white, not tinted: no smoky grey, no blue, no amber, no pink. The shell is only revealed by its edges (a thin bright line along its rim, a fine grey outline) and by a few soft natural highlights on its curves;
- the shell is a Scandinavian bucket shape: a medium-high backrest, a little wider at the top, with a softly rounded top edge and slightly flared sides, flowing in one continuous curve into a shallow dished seat; the front edge of the seat rolls down slightly; the shell is thin, about 4 mm, with a smooth rounded rim all around. No cushion, no holes, no handle, no pattern;
- under the seat, seen THROUGH the clear plastic: a flat polished CHROME X brace (two flat bars crossing in the center, each running diagonally from one leg to the opposite leg), fixed to the shell by four small bolts with small round spacers;
- FOUR slim straight round legs in mirror-polished CHROME, fixed at the four ends of the X brace, splaying slightly outward toward the floor, so the feet stand a little wider apart than the seat; each leg has a short upper socket and a small joint a few centimetres under the seat;
- ONE thin ROUND chrome FOOTREST RING fixed on the inner side of the four legs, low, about 21.5 cm above the floor (a third of the seat height);
- small black rubber feet under the four legs.
Seat height 66 cm, total height 102 cm: the top of the backrest is about 36 cm above the seat.
No armrests, no swivel, no gas lift, no central column, no cushion, no colour, no black or gold metal, no label, no tag, no logo, nothing that is not in the photos."""
DOS = ("SEEN FROM BEHIND (photo 4): the smooth convex outer back of the clear shell, its rim curving softly outward on both sides at "
       "seat level; through the clear backrest, the seat and the front of the shell are seen faintly; under the seat, the chrome X brace "
       "with its four bolts and small round spacers; the four chrome legs, the round chrome footrest ring and the black feet.")
FINI = ("Real photograph look: perfectly clear colourless plastic, the background seen sharp through it, only a thin bright rim line "
        "and a few soft natural highlights where its curves catch the light (no invented reflections, no window-shaped or rectangular glare, "
        "no rainbow sheen, no tint, no frosting); mirror-polished chrome with clean neutral reflections. Not a 3D render.")
STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the four feet.
- 85 mm lens, f/11, everything sharp."""
REGLES = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
# Essai 1 de l'image 1 (_travail/01-ilot-deux-tabourets-essai1-rejete.png) : prise avec broche en haut, mais aussi un point entre
# les trous, un en bas et une encoche à droite (lisible comme une prise allemande). Phrase durcie : « exactly three features only ».
SOCKET = ("a French type E socket: a square white plate with a round recessed face showing EXACTLY THREE FEATURES ONLY: two round holes "
          "side by side in its middle and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock. The rest of the round "
          "face is plain, smooth and empty: no screw or dot between the two holes, nothing at 3, 6 or 9 o'clock, no notch, no metal clips "
          "on the sides, no slot, no rectangular pins: not a German, British or American socket")
DECOR = f"""THE KITCHEN (decor D1, "Cuisine sauge")
Kitchen with matte sage-green lower cabinets and no wall cabinets, one long solid oak open shelf with cream ceramics, white zellige backsplash, sage-green island with a thick oak worktop, light oak wide-plank floor, soft frontal daylight.
In detail: in front, a kitchen island about 92 cm high, its front and its ends made of matte sage-green flat panels, topped with a thick solid oak worktop with a small overhang. Behind it, along the back wall: matte sage-green lower cabinets with a plain oak worktop, a backsplash of glossy white zellige tiles, and above it one long solid oak open shelf holding a few cream ceramics (bowls, a jug, small vases). No wall cabinets. Light oak wide-plank floor with a plain white skirting board. On the island worktop, two objects only: a white ribbed ceramic vase with a few olive branches, and a glass carafe of water on a small round oak tray. One white French wall socket (round, with two round holes, European style) on the sage-green END panel of the island, just under the worktop: {SOCKET}. No food anywhere: no fruit, no bread, no bowl of food.
Soft frontal daylight from an off-frame source, gentle shadows of the stools on the floor. Through the clear shells of the stools, the sage-green panels of the island and the oak floor are seen sharp, with no tint."""
DEHORS = """RULES
Interior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. No exterior reflected anywhere, not even in the clear plastic or in the chrome.
No human or human-like figure in any frame, poster or object. No wine, beer or spirits bottle. No food on plates.
No text, no logo, no watermark, no person.
""" + FINI

T = {}
T['01-ilot-deux-tabourets'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO identical bar stools standing side by side along the front of the sage-green island, about one stool-width apart, both in a three-quarter front view, so the inside of each clear shell faces the camera.
- The camera is NOT facing the island: it stands about 30 degrees to the LEFT of the island's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6. The island front recedes gently toward the right of the image, and its LEFT END panel (sage green, with the French wall socket under the worktop) shows on the left side of the image.
- Both stools fully visible from the top of the backrest down to the black feet, nothing cropped. Together they fill about 60% of the image width (NOT more) and about 70% of its height, centered.
- The top edge of the oak worktop sits about one third down from the top of the image, the oak shelf with cream ceramics above it on the back wall. The floor fills the lower quarter.
- The seats are about 26 cm below the worktop, like real stools at a 92 cm kitchen island; the top of each clear backrest rises about 10 cm above the worktop edge, like photo 2.
- The French wall socket on the end panel is in focus enough to read: {SOCKET}.

{DECOR}

{PRODUIT}

{DEHORS}"""
T['02-fond-blanc-deux-angles'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO identical bar stools on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT stool: turned about 40 degrees to the right, three-quarter view: we see its front and its left side, the side of the clear shell, the chrome X brace through the seat, two splayed legs on that side and the round footrest ring.
  - RIGHT stool: almost facing the camera, turned about 10 degrees to the left: the whole inside of the clear backrest and the seat are visible.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the feet.

{PRODUIT}

{REGLES}"""
T['03-cotes-base'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE bar stool on a seamless pure white background, no props.
- Almost frontal: the stool FACES the camera, turned only about 15 degrees to the right, so the full width of the seat, of the round footrest ring and of the two front legs reads clearly.
- The front rim of the seat runs almost horizontally across the image; the two FRONT legs stand on the left and on the right of the image, the two rear legs between them, slightly behind. It is NOT a 45-degree three-quarter view: no single leg stands in the middle at the front.
- SMALL in the frame: about 45% of the image width and 70% of the image height. Its axis at about 45% of the width. Top of the backrest at about 15% from the top; bottom of the feet at about 87% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{REGLES}"""
T['04-macro-coque'] = """Use the 2 attached photos ONLY as material reference. Photo 1 = supplier close-up of the backrest: crystal-clear colourless plastic with a smooth rounded rim. Photo 2 = supplier close-up under the seat: the polished chrome X brace and the bolts with their small round spacers seen through the clear seat. That is the exact material to show.

Create ONE ultra-realistic macro photograph, square 1:1, of this clear plastic shell and its rim.

COMPOSITION
- The clear plastic fills the whole frame, edge to edge. No whole stool, no legs, no object.
- The smooth rounded RIM of the shell crosses the frame diagonally, from the lower left to the right edge, about one third from the bottom: its 4 mm thickness reads as a thin bright line with a fine grey edge on each side.
- Above the rim: the smooth clear surface of the seat; seen THROUGH it, slightly out of focus, a polished chrome bar of the X brace and one bolt with its small round spacer. Below the rim, plain soft white.
- Behind the plastic, a plain soft white to very pale grey studio background, so the clearness reads.
- Macro lens, shallow depth of field: the rim is sharp, the top melts into blur. Soft directional light from the upper left.

THE MATERIAL
- Crystal-clear, colourless, glossy smooth plastic. NOT frosted, NOT milky, NOT tinted (no blue, no grey smoke, no amber), no scratches, no bubbles, no rainbow sheen; only the soft natural highlights of its curves.
- Mirror-polished chrome with clean neutral reflections.

RULES
No text, no logo, no watermark, no person, no hand, no object.
Real photograph look. Not a 3D render."""
T['06-profil'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: the backrest on the LEFT of the image, the front edge of the seat on the RIGHT.
- STRICT 90-degree side view, like a technical side elevation: we see the clear shell from the side, an L shape whose backrest leans back slightly, its side outline crisp; only TWO legs, the front leg splaying down to the RIGHT and the rear leg splaying down to the LEFT (the two far legs hidden exactly behind them); the chrome X brace under the seat seen edge-on as a thin bar; the round footrest ring seen edge-on as a thin horizontal chrome bar between the two legs, about one third of the seat height above the floor; the black feet.
- Not a three-quarter view: the camera is exactly perpendicular to the side of the stool.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['07-gros-plan-dossier-assise'] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the bar stool: the clear backrest and the clear seat.

COMPOSITION
- Seamless pure white background. Close crop: only the clear shell, plus the chrome X brace under the seat and the very top of the chrome legs at the bottom edge.
- The stool is BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image: the right side of the backrest and of the seat go OUT of frame on the right (about one fifth of the shell's width is cut off); its left side is fully visible with white space on the left.
- The right edge of the image passes THROUGH the shell: the right rim of the backrest, the right rim of the seat and the two right legs are NOT in the picture. The shell must touch and cross the right border of the image from top to bottom of the seat. It is not a full view of the shell.
- Top of the backrest about 12% from the top, with clear white space above it; front edge of the seat about 75% from the top.
- Almost frontal, turned very slightly to the left; camera a little above the seat, looking slightly down. 100 mm lens, f/8. Soft studio light.
- Crisp detail on the rounded rim of the shell, the clearness of the plastic, and the chrome X brace with its bolts seen through the seat.
- Seen from slightly above through the clear seat, the chrome brace reads as a DIAGONAL X: its four arms run from the center to the tops of the four legs, which stand at the four CORNERS under the seat (front-left, front-right, back-left, back-right). No arm points straight to the middle of the front edge; there is no leg and no cap in the middle of the front edge.

{PRODUIT}

{REGLES}"""
T['08-face'] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool, PERFECTLY FRONTAL, symmetrical: the whole inside of the clear backrest and the seat facing the camera, the two front legs splaying symmetrically with the two rear legs visible between them, the round footrest ring seen as a flat ellipse.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{REGLES}"""
T['09-dos'] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE bar stool seen PERFECTLY FROM BEHIND, symmetrical: we face the convex outer back of the clear shell.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{STUDIO}

{PRODUIT}

{DOS}

{REGLES}"""
T['10-gros-plan-dos'] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the bar stool.

COMPOSITION
- Close crop, three-quarter rear view: the convex outer back of the clear backrest and its rounded rim, with the seat visible through it and beyond.
- The stool is BIG and cut by the frame: the left part of the backrest goes out of frame on the LEFT edge; the bottom of the image cuts a little under the seat, showing the chrome X brace and only the top of the chrome legs. The right end of the backrest is fully visible with white space on the right.
- Top of the backrest about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp rim, clear plastic and chrome.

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
T['12-situation'] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, the second lifestyle image of an e-commerce product page. Same kitchen and same stools as the first image, another framing.

COMPOSITION
- This time the camera stands about 35 degrees to the RIGHT of the island's front axis, a little above seat height, 35 mm lens, f/4: the island front recedes toward the LEFT of the image.
- ONE bar stool in a three-quarter view, close to the camera, standing against the island front, its seat just under the overhang of the oak worktop; a second identical stool further along the SAME island, also against it, smaller in the image. Both fully visible from the top of the backrest down to the black feet, nothing cropped.
- The front stool fills about 40% of the image width and about 65% of its height, slightly right of center; the front stool is sharp, the far end of the island blurs softly.
- Through the clear shell of the front stool, the sage-green panels of the island are clearly seen, sharp, with no tint.
- The seats are about 26 cm below the worktop; the top of each clear backrest rises about 10 cm above the worktop edge.
- No text, no card, no label anywhere: a plain lifestyle photograph.

{DECOR}

{PRODUIT}

{DEHORS}"""
for k, v in T.items():
    (P / f'{k}.txt').write_text(v.strip() + '\n', encoding='utf-8')
print(len(T), 'prompts')
