"""Écrit les 11 prompts d'un carrousel v2 « Le Tabouret de Bar » depuis une configuration JSON. PC, 21-11.

Pourquoi : 269 fiches attendent leur carrousel. Les scripts ecrire_prompts.py écrits modèle par modèle (lin gris, cannage, résine,
bambou, simili bleu, bordeaux, simili noir, velours mix, tressé bleu, pétale vert) ont tous la même structure. Celui-ci la reprend une
fois pour toutes. Seuls changent, dans la configuration : le produit, les références, le décor, les objets, la prise, la lumière et
les cadrages particuliers.

Usage :
  python -I -X utf8 carrousel_v2.py prompts <dossier v2>       écrit prompts/*.txt depuis <dossier v2>/_travail/config.json
  python -I -X utf8 carrousel_v2.py file <dossier v2>          ajoute la ligne de génération à la file Codex (FILE, ci-dessous)

Configuration (_travail/config.json) :
  objet, objets          "bar stool", "bar stools" (ou "bar chair", "bar chairs")
  refs3                  texte « Use the 3 attached images… » (images 1, 2, 3 = refs/1-*, 2-*, 3-*)
  ref4                   phrase sur l'image 4 (vraie vue de dos) ou null
  produit                bloc « THE PRODUCT… » complet
  dos                    bloc « SEEN FROM BEHIND… » ou null
  fini                   ligne « Real photograph look… »
  haut, bas              "backrest" / "seat" ; "feet" / "base" (pour « du haut du dossier jusqu'aux pieds »)
  face01                 ce qui fait face à l'appareil sur l'image 1, ex. "so the stitched backrests and the seats face the camera"
  decor                  "D1" … "D27" ; h = hauteur du plan (cm) ; ecart = assise → plan (cm)
  angle01                "LEFT" ou "RIGHT" (l'image 12 prend l'autre côté) ; degres01 (25 par défaut) ; hauteur01 ("at seat height"…)
  largeur01              part de la largeur pour la paire, ex. 55
  dossier_plan           phrase sur le haut du dossier par rapport au plan, ex. "the top of each backrest stays just under the worktop edge"
  objets_plan            [objet à GAUCHE, objet à DROITE]
  prise                  emplacement de la prise, ex. "on the walnut END panel of the island at the LEFT, just under the worktop"
  lumiere                "LEFT" ou "RIGHT" ; contraste : phrase finale du décor
  vues                   dict facultatif : textes ajoutés aux images 02, 06, 08 (clé "02-gauche", "02-droite", "06", "08")
  img7                   "07-gros-plan-dossier-assise" ou "07-gros-plan-assise"
  img9, img10            "09-dos" / "10-gros-plan-dos" (dos réel) ; sinon "09-trois-quarts-droite" / "09-vue-plongeante" et
                         "10-gros-plan-pieds" / "10-gros-plan-pied" ; vue10 : texte du gros plan des pieds si besoin
  img12                  "12-situation" ou "12-fond-avis"
  macro                  {"nom": "04-macro-…", "refs": ["refs/6-…", "refs/2-…"], "texte": "prompt complet"}
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

CARR = Path(__file__).resolve().parent.parent
FILE = Path(r"C:/Users/redle/AppData/Local/Temp/claude/0b7b92acb4967c66/a33f419e-6b19-4260-9b95-5e4b9ba6d881/scratchpad/file-v2.txt")

SOCKET = ("a French type E socket: a square white plate with a round recessed face, exactly TWO round holes side by side in its middle "
          "and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock; nothing between the two holes, nothing below them "
          "at 6 o'clock, no metal clips on the sides, no slot, no rectangular pins: not a German, British or American socket")
SOCK = "One white French wall socket (round, with two round holes, European style)"

# Décors : nom, ligne de la bibliothèque, détail (« {h} » = hauteur du plan), meuble ("island", "counter", "table", "peninsula").
DECORS = {
    "D1": ("Cuisine sauge", "Kitchen with matte sage-green lower cabinets and no wall cabinets, one long solid oak open shelf with cream ceramics, white zellige backsplash, a sage-green island with a thick oak worktop, light oak wide-plank floor, soft frontal daylight.",
           "a kitchen island about {h} cm high, its front in matte SAGE GREEN flat panels, topped with a thick solid oak worktop. Behind it: matte sage-green lower cabinets with slim brass knobs and no wall cabinets, a glossy white zellige backsplash, and one long solid oak open shelf holding a few cream ceramics. Light oak wide-plank floor.", "island"),
    "D2": ("Tasseaux noyer et travertin", "Kitchen island clad in vertical walnut slats with a thick honed travertine worktop, beige limewash plaster wall, large beige stone floor tiles, low raking sunlight casting long shadows across the floor.",
           "a kitchen island about {h} cm high, its front clad in vertical WALNUT slats, topped with a thick honed beige travertine worktop. Behind it: a beige limewash plaster wall with a soft cloudy texture and low plastered cabinets with a travertine top. Large beige stone floor tiles with a plain skirting board.", "island"),
    "D3": ("Bois cannelé miel", "Kitchen island with a fluted honey-oak front and a white quartz worktop, warm beige plastered wall behind, two wooden cutting boards leaning on the wall, wide oak floorboards, warm afternoon light.",
           "a kitchen island about {h} cm high, its front made of vertical FLUTED honey-oak panels, topped with a white quartz worktop. Behind it: a warm beige plastered wall and low beige cabinets with a white quartz top, two wooden cutting boards leaning against the wall on the back worktop. Wide oak floorboards.", "island"),
    "D4": ("Coin bar bohème", "Small breakfast corner: a light pine high bar table against a white wall, an arched niche with shelves of ceramics and books, a woven rattan pendant above, light oak floor.",
           "a small breakfast corner. A long high table in light PINE, a thick top about {h} cm high on two pine trestle legs, set against a white wall. In the wall, an ARCHED niche with two shelves holding a few cream ceramics and a few books with plain linen spines, no text. A woven rattan pendant lamp hangs above the table. Light oak floor.", "table"),
    "D5": ("Noyer et plan blanc", "Ordinary family kitchen with walnut-veneer cabinets and slim brass handles, a walnut peninsula with a thin white worktop, large light-grey floor tiles, neutral daylight, a fridge partly visible on the side.",
           "along the back wall, walnut-veneer lower cabinets with slim brass bar handles and a thin white worktop, a plain white wall above them; in front, a walnut-veneer peninsula about {h} cm high with a thin white worktop, joined to the back cabinets on one side. A plain white fridge with no logo and nothing stuck on it is partly visible at one edge. Large light-grey floor tiles with a plain skirting board.", "peninsula"),
    "D6": ("Bois foncé et suspensions bois", "Dark-wood kitchen, an island with a dark wood waterfall worktop dropping to the floor on one side, four small wood-and-white pendant lamps in a row, beige tiled backsplash, light stone floor tiles.",
           "a dark smoked-oak kitchen island about {h} cm high, its worktop in the same dark wood folding down to the floor at one end in a waterfall. Four small pendant lamps with wooden caps and white shades hang in a row above it. Behind it: dark smoked-oak lower cabinets and a warm beige tiled backsplash of small rectangular tiles. Light beige stone floor tiles.", "island"),
    "D7": ("Carreaux ciment", "Kitchen with a black, white and grey geometric cement-tile floor, a solid wood bar table on black metal legs, patterned tile backsplash behind, a few plants, neutral daylight.",
           "a solid oak bar table about {h} cm high on black metal legs, set along the wall. Behind it: a backsplash of patterned grey and white cement tiles, a plain white wall above with one oak shelf. The floor: geometric CEMENT TILES in black, white and grey.", "table"),
    "D8": ("Enduit arrondi et zellige vert", "Kitchen island with rounded corners finished in warm white plaster and a walnut worktop, bottle-green zellige backsplash behind, oak parquet floor, soft side light.",
           "a kitchen island about {h} cm high with softly ROUNDED corners, finished in warm WHITE plaster with a soft hand-troweled texture, topped with a thick walnut worktop. Behind it: low warm white cabinets with a walnut top and a glossy BOTTLE-GREEN zellige backsplash. Oak parquet floor in long boards.", "island"),
    "D9": ("Chêne vieilli et mosaïque anthracite", "Kitchen island in rough aged oak with a grey concrete worktop, anthracite mosaic backsplash and anthracite cabinets behind, natural oak floor.",
           "a kitchen island about {h} cm high, its front in rough AGED OAK planks weathered to a pale grey-beige, topped with a thick grey concrete worktop. Behind it: matte ANTHRACITE lower cabinets and a backsplash of small anthracite mosaic tiles. Natural oak floor.", "island"),
    "D10": ("Zellige vert d'eau", "Kitchen island clad in pale aqua-green zellige tiles with a light travertine worktop, light oak cabinets behind, beige floor tiles, warm raking light.",
            "a kitchen island about {h} cm high, its front clad in glossy pale AQUA-GREEN zellige tiles with slightly uneven surfaces, topped with a light travertine worktop. Behind it: light oak flat cabinets with a light travertine top and a cream wall. Large beige floor tiles.", "island"),
    "D11": ("Blanc lumineux", "Minimal white kitchen island with a white worktop, white wall, light oak floor, crisp side daylight with clear shadows.",
            "a minimal matte WHITE kitchen island about {h} cm high with a thin white worktop. Behind it: a plain white wall and low white handle-less cabinets with a white worktop. Light oak floor in long planks.", "island"),
    "D12": ("Blanc et trois globes", "Handle-less white kitchen with oak tall cabinets, a light oak island with a white worktop, three pleated white globe pendants above the island, pale oak floor, soft even light.",
            "a light oak kitchen island about {h} cm high with a thick white worktop. Three pleated white paper globe pendants hang in a row above it. Behind it: matte white handle-less lower cabinets and tall light oak cabinets. Pale oak floor.", "island"),
    "D13": ("Chêne clair et chevrons", "Light oak kitchen island with a thick white worktop, herringbone oak parquet, soft diffused light.",
            "a light oak kitchen island about {h} cm high, its front in flat light oak panels, topped with a thick white worktop. Behind it: white lower cabinets and a plain white wall with one light oak open shelf holding two cream ceramics. Light oak parquet laid in a HERRINGBONE pattern.", "island"),
    "D14": ("Noir mat et noyer", "Kitchen with matte black handle-less cabinets, a walnut-veneer island with a slim black worktop, a warm strip light under the wall cabinets, mid-oak floor, evening light.",
            "a walnut-veneer kitchen island about {h} cm high with a slim matte black worktop. Behind it: matte BLACK handle-less lower and wall cabinets, a warm LED strip light glowing under the wall cabinets onto a black worktop. Mid-oak floor in long planks.", "island"),
    "D15": ("Taupe et cave à vin", "Kitchen with taupe-grey cabinets, a grey island with a thick stone worktop, a built-in glass-front cabinet filled with jars and glasses, light oak floor, soft daylight.",
            "a kitchen island about {h} cm high, its front in smooth matte warm grey, topped with a thick light grey honed stone worktop. Behind it, along the back wall: matte taupe-grey flat cabinets with slim black handles, and a tall built-in cabinet with glass doors and soft inner light, its shelves holding empty glass jars and rows of glasses. Light oak floor in long planks.", "island"),
    "D16": ("Îlot bleu ciel cannelé et marbre", "Kitchen island with a pale sky-blue fluted front and a white veined marble worktop, cream shaker cabinets behind, honey oak floor.",
            "a kitchen island about {h} cm high, its front made of vertical FLUTED panels painted a soft pale sky blue, topped with a thick white marble worktop with soft grey veins. Behind it, along the back wall: cream shaker-style cabinets with small round brass knobs, a cream wall above. Honey oak floor in long planks.", "island"),
    "D17": ("Terrazzo", "Kitchen island clad in light terrazzo with small terracotta, black and grey chips, white walls and white cabinets, natural oak floor, bright neutral light.",
            "a kitchen island about {h} cm high, its front and worktop clad in light cream TERRAZZO with small scattered chips of terracotta, black and grey. Behind it: matte white handle-less lower cabinets with a white worktop and a plain white wall. Natural oak floor in long planks.", "island"),
    "D18": ("Marbre noir veiné", "White kitchen island with a black marble worktop with fine gold veins, matching black marble backsplash, white cabinets, light floor, soft directional light.",
            "a matte white kitchen island about {h} cm high, topped with a thick polished BLACK marble worktop with fine gold veins. Behind it, along the back wall: matte white lower cabinets with a black marble worktop and a matching black marble backsplash with fine gold veins, plain white wall above. Pale limestone floor tiles.", "island"),
    "D19": ("Brique et bleu nuit", "Kitchen with a red-brick wall, midnight-blue lower cabinets, a solid oak worktop, black tap, light grey stone floor tiles, warm side light.",
            "a kitchen island about {h} cm high, its front painted deep MIDNIGHT BLUE, topped with a thick solid oak worktop. Behind it: a wall of old red brick with pale mortar joints, midnight-blue lower cabinets with a solid oak worktop and a black gooseneck tap. Light grey stone floor tiles.", "island"),
    "D20": ("Bleu nuit et marbre blanc", "Kitchen island painted deep navy blue with a thick white marble worktop, white wall cabinets, dark herringbone parquet.",
            "a kitchen island about {h} cm high, its front painted deep NAVY BLUE, topped with a thick white marble worktop with soft grey veins. Behind it: white lower and wall cabinets and a white marble backsplash. Walnut parquet laid in a HERRINGBONE pattern.", "island"),
    "D21": ("Vert forêt laqué", "Kitchen with deep forest-green cabinets, a light marble backsplash, a slatted oak island front with a pale stone worktop, warm oak floor, soft evening light.",
            "a kitchen island about {h} cm high, its front clad in vertical warm OAK SLATS, topped with a pale honed stone worktop. Behind it: glossy deep FOREST-GREEN lacquered lower cabinets and a light white marble backsplash with soft grey veins. Warm oak floor in long planks.", "island"),
    "D22": ("Enduit beige et rotin", "Kitchen with a rounded island finished in beige lime plaster and a matching worktop, three woven rattan pendants above it, plastered walls, large beige floor tiles, warm afternoon light.",
            "a kitchen island about {h} cm high with softly ROUNDED ends, finished in warm BEIGE lime plaster with a soft hand-troweled texture, with a matching plaster worktop. Three woven rattan dome pendants hang in a row above it. Behind it: plastered beige walls and low plastered cabinets with a beige worktop. Large beige stone floor tiles.", "island"),
    "D23": ("Poutres et blanc chaulé", "Whitewashed kitchen under exposed dark wooden ceiling beams, white cabinets, a wooden island, two woven fibre pendants, terracotta floor tiles, Mediterranean warm light.",
            "a kitchen island about {h} cm high, its front in vertical boards painted with WHITE LIMEWASH, topped with a thick warm oak worktop. Above, exposed dark wooden ceiling beams and two woven natural fibre pendants. Behind it: whitewashed walls with a soft limewash texture and plain white lower cabinets with an oak worktop. Square terracotta floor tiles.", "island"),
    "D24": ("Pierre grise brute", "Kitchen island in rough textured grey stone with a matching worktop, a vertical oak slat wall behind, pale stone floor, soft cool daylight.",
            "a kitchen island about {h} cm high, its front and worktop in rough textured mid GREY stone with natural pits and a matte finish. Behind it: a wall of vertical warm oak slats and low pale stone cabinets with a stone top. Pale grey stone floor tiles.", "island"),
    "D25": ("Damier beige", "Kitchen with a cream and beige checkerboard floor, a plastered counter in warm off-white, dark wood shelves with ceramics, soft warm light.",
            "a kitchen island counter about {h} cm high, finished in smooth warm OFF-WHITE plaster with a matching plaster worktop. Behind it: a warm off-white plastered wall with two open DARK WOOD shelves holding a few cream and white ceramics. The floor: large CHECKERBOARD tiles in cream and soft beige, laid on the diagonal.", "counter"),
    "D26": ("Travertin et bois du soir", "Warm wood kitchen with a travertine worktop and travertine backsplash, a walnut island, low golden evening light from the side.",
            "a solid walnut kitchen island about {h} cm high, its front made of vertical walnut slats in a warm honey-brown, topped with a thick honey-beige travertine worktop with its natural small pores. Behind it, along the back wall: warm oak cabinets with flat doors and slim brass pulls, a travertine back worktop and a travertine backsplash. Large pale travertine floor tiles.", "island"),
    "D27": ("Table haute de salle à manger", "Dining area with a solid wood high bar table in the middle of the room, a jute rug, a white wall with one framed abstract print, a paper pendant lamp above, oak floor.",
            "a calm dining corner, no kitchen in sight. In the middle of the room, a solid wood high bar table about {h} cm high, with a thick rectangular top on four straight square legs, standing on a large flat-woven natural jute rug. Behind it: a plain warm-white plastered wall with a plain white skirting board and one large framed abstract print in a thin black frame (soft curved shapes, no figure, no face, no letters). A paper pendant lamp hangs above the table. Light oak wide-plank floor.", "table"),
}
MEUBLE = {"island": ("kitchen island", "island", "worktop"), "counter": ("plastered counter", "counter", "worktop"),
          "table": ("high table", "table", "table top"), "peninsula": ("peninsula", "peninsula", "worktop")}

STUDIO = """- Seamless pure white studio background, no floor line, no props, no decor.
- Large soft studio light from the front left. Only a soft, diffuse contact shadow under the {bas}.
- 85 mm lens, f/11, everything sharp."""


def autre(cote: str) -> str:
    return "RIGHT" if cote == "LEFT" else "LEFT"


def ecrire(dossier: Path) -> list[str]:
    c = json.loads((dossier / "_travail/config.json").read_text(encoding="utf-8"))
    o, os_, haut, bas = c["objet"], c["objets"], c["haut"], c["bas"]
    nom_d, ligne_d, detail_d, meuble = DECORS[c["decor"]]
    meuble = c.get("meuble", meuble)
    m_long, m_court, plan = MEUBLE[meuble]
    h, ecart = c["h"], c["ecart"]
    cote1, deg1 = c["angle01"], c.get("degres01", 25)
    cote12 = autre(cote1)
    REF3, FINI = c["refs3"], c["fini"]
    REF4 = (REF3.replace("the 3 attached", "the 4 attached") + " " + c["ref4"]) if c.get("ref4") else None
    PRODUIT, DOS = c["produit"], c.get("dos")
    vues = c.get("vues", {})
    st = STUDIO.format(bas=bas)
    regles = "RULES\nNo text, no numbers, no logo, no watermark, no person.\n" + FINI
    dehors = ("RULES\nInterior only. No window showing the outside, no glazed door, no balcony, no garden, no street, no sky. "
              "Any window in frame is covered by an opaque sheer or a lowered blind. Daylight enters as an off-frame source only. "
              "No exterior reflected anywhere.\nNo human or human-like figure in any frame, poster or object. No animal. "
              "No wine, beer or spirits bottle. No food on plates.\nNo text, no logo, no watermark, no person.\n" + FINI)
    g, d_ = c["objets_plan"]
    article = "the" if meuble != "table" else "the"
    decor = (f'THE {"ROOM" if meuble == "table" else "KITCHEN"} (decor {c["decor"]}, "{nom_d}")\n{ligne_d}\n'
             f'In detail: {detail_d.format(h=h)} {c.get("decor_plus", "")}'.rstrip()
             + f' On the {plan}, two objects only: {g} near its LEFT end and {d_} near its RIGHT end. '
             f'{SOCK} {c["prise"]}: {SOCKET}. No food anywhere: no fruit, no bread, no bowl of food.\n'
             f'Soft daylight from an off-frame source on the {c["lumiere"]}, soft shadows of the {os_} on the floor. {c["contraste"]}')
    T = {}
    T["01-ilot-deux-tabourets" if meuble != "table" else "01-table-haute-deux-tabourets"] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, for the first image of an e-commerce product page.

COMPOSITION
- Exactly TWO {c.get("deux01", "identical " + os_)}, and no other {o} in the image, standing side by side along the front of the {m_long}, about one {o}-width apart, both in a three-quarter front view, {c["face01"]}.
- The camera is NOT facing the {m_court}: it stands about {deg1} degrees to the {cote1} of the {m_court}'s front axis, {c.get("hauteur01", "at seat height")}, about 3 m away, 35 mm lens, f/5.6. The {m_court} recedes gently toward the {cote12} of the image.
- Both fully visible from the top of the {haut} down to the {bas}, nothing cropped. Together they fill about {c.get("largeur01", 55)}% of the image width (NOT more) and about 60% of its height, centered.
- The top edge of the {plan} sits about one third down from the top of the image. The floor fills the lower quarter.
- The seats are about {ecart} cm below the {plan}, like real {os_} at a {h} cm {m_court}; {c["dossier_plan"]}.
- The French wall socket is in focus enough to read: {SOCKET}.

{decor}

{PRODUIT}

{dehors}"""
    T["02-fond-blanc-deux-angles"] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly TWO {c.get("deux02", "identical " + os_)} on a seamless white studio background, shown from TWO DIFFERENT ANGLES, side by side with a clear gap:
  - LEFT: turned about 40 degrees to the right, three-quarter view: we see its front and its left side{vues.get("02-gauche", "")}.
  - RIGHT: almost facing the camera, turned about 10 degrees to the left{vues.get("02-droite", "")}.
- Same scale and seat height. Both fully visible, nothing cropped; together about 75% of the image width and about 75% of its height; white margins all around.
- Camera slightly above seat height, looking very slightly down, so the top of each seat is visible. 70 mm lens, f/11.
- Large soft studio light from the front left. Only soft contact shadows under the {bas}.

{PRODUIT}

{regles}"""
    T["03-cotes-base"] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1. It will be the base of a dimensions chart: measurement lines are drawn afterwards, so leave generous empty space around the product.

COMPOSITION
- Exactly ONE {c.get("un03", o)} on a seamless pure white background, no props{c.get("plus03", "")}.
- Almost frontal: turned only about 15 degrees to the right, so its full width reads clearly.
- SMALL in the frame: about 40% of the image width and 70% of the image height. Its axis at about 42% of the width. Top at about 15% from the top; bottom of the {bas} at about 85% from the top. Wide empty white band on the right.
- Camera at seat height, level, 85 mm lens, f/11. Soft studio light, soft contact shadow only.

{PRODUIT}

{regles}"""
    T[c["macro"]["nom"]] = c["macro"]["texte"]
    un = c.get("un", o)
    T["06-profil"] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE {un} in PURE SIDE PROFILE, seen exactly from its left side at 90 degrees: {"the backrest on the LEFT of the image, the front of the seat on the RIGHT" if haut == "backrest" else "the front of the seat on the RIGHT"}.
- STRICT 90-degree side view, like a technical side elevation{vues.get("06", "")}.
- Not a three-quarter view: the camera is exactly perpendicular to the side.
- Centered, fully visible, filling about 75% of the image height. Wide white margins left and right.
- Camera at seat height, perfectly level.
{st}

{PRODUIT}

{regles}"""
    if c["img7"] == "07-gros-plan-dossier-assise":
        quoi7, top7 = "the backrest and the seat", "Top of the backrest about 12% from the top; front edge of the seat about 72% from the top."
    else:
        quoi7, top7 = "the seat", "Top of the seat about 20% from the top; the bottom of the image cuts the legs about 20 cm under the seat."
    T[c["img7"]] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the TOP of the {un}: {quoi7}.

COMPOSITION
- Seamless pure white background. Close crop: only {quoi7}, plus the top of the {c.get("dessous", "legs")} at the bottom edge.
- BIG, to the RIGHT of center, and CUT by the RIGHT edge of the image (about one fifth of the width goes out of frame); the left side is fully visible with white space on the left.
- {top7}
- Three-quarter front view, turned about 25 degrees to the left; camera a little above the seat, looking slightly down onto it. 100 mm lens, f/8. Soft studio light. Crisp material detail.

{PRODUIT}

{regles}"""
    T["08-face"] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE {un}, PERFECTLY FRONTAL, symmetrical{vues.get("08", "")}.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{st}

{PRODUIT}

{regles}"""
    if c["img9"] == "09-dos":
        T["09-dos"] = f"""{REF4}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE {un} seen PERFECTLY FROM BEHIND, symmetrical, like image 4.
- Centered, fully visible, filling about 75% of the image height.
- Camera at seat height, level.
{st}

{PRODUIT}

{DOS}

{regles}"""
    elif c["img9"] == "09-vue-plongeante":
        T["09-vue-plongeante"] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE {un} in a three-quarter front view seen FROM ABOVE: the camera is about 40 cm above the seat and looks down at about 35 degrees, so the whole top of the seat is clearly visible.
- Centered, fully visible, filling about 75% of the image height.
{st}

{PRODUIT}

{regles}"""
    else:
        T["09-trois-quarts-droite"] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE {un} in THREE-QUARTER FRONT view from the OTHER side: turned about 35 degrees to the RIGHT, so we see its front and its LEFT side.
- Slightly left of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down, so the top of the seat is visible.
{st}

{PRODUIT}

{regles}"""
    if c["img10"] == "10-gros-plan-dos":
        T["10-gros-plan-dos"] = f"""{REF4}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the BACK of the {un}.

COMPOSITION
- Close crop, three-quarter rear view like image 4.
- BIG and cut by the frame: the left side goes out of frame on the LEFT edge; the bottom of the image cuts a little under the seat. The right side is fully visible with white space on the right.
- Top about 12% from the top. Camera a little above the seat, looking slightly down. 100 mm lens, f/8.
- Seamless pure white background, large soft studio light. Crisp material detail.

{PRODUIT}

{DOS}

{regles}"""
    else:
        T[c["img10"]] = f"""{REF3}

Create ONE ultra-realistic close-up studio photograph, square 1:1, of the LOWER PART of the {un}.

COMPOSITION
- Close crop, three-quarter view: {c["vue10"]}
- BIG and cut by the frame: the top of the image cuts just under the seat; the LEFT edge cuts the far side. The {bas} stand at the bottom with a little white space under them.
- Camera low. 100 mm lens, f/8. Seamless pure white background, large soft studio light.

{PRODUIT}

{regles}"""
    T["11-trois-quarts-avant"] = f"""{REF3}

Create ONE ultra-realistic studio packshot, square 1:1.

COMPOSITION
- Exactly ONE {un} in THREE-QUARTER FRONT view: turned about 35 degrees to the LEFT, so we see its front and its RIGHT side.
- Slightly right of center, fully visible, filling about 75% of the image height.
- Camera a little above seat height, looking very slightly down.
{st}

{PRODUIT}

{regles}"""
    if c["img12"] == "12-situation":
        T["12-situation"] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1, the second lifestyle image of an e-commerce product page. Same room and same {os_} as the first image, another framing.

COMPOSITION
- This time the camera stands about 35 degrees to the {cote12} of the {m_court}'s front axis, a little above seat height, 35 mm lens, f/4: the {m_court} recedes toward the {cote1} of the image.
- ONE {o} in a three-quarter view, close to the camera, against the {m_court}, its seat under the edge of the {plan}; {c.get("second12", "a second identical " + o)} further along the SAME {m_court}, smaller in the image. Both fully visible from the top of the {haut} down to the {bas}, nothing cropped.
- The front {o} fills about 35% of the image width and about 60% of its height; it is sharp, the far end blurs softly.
- The seats are about {ecart} cm below the {plan}.
- No text, no card, no label anywhere: a plain lifestyle photograph.

{decor}

{PRODUIT}

{dehors}"""
    else:
        T["12-fond-avis"] = f"""{REF3}

Create ONE ultra-realistic interior photograph, square 1:1. It will be the background of a customer review card placed in the CENTER afterwards, so the center must stay calm and empty.

COMPOSITION
- Same room as the first image.
- Exactly TWO {os_} in front of the {m_court}, FAR APART: one near the LEFT edge, one near the RIGHT edge, each fully visible, nothing cropped, each turned about 30 degrees toward the center.
- The CENTER of the image, the middle 40% of the width, shows only the front of the {m_court}, its top edge and the wall above: no {o}, no part of a {o}, and no object there.
- Camera a little above seat height, facing the {m_court}, 35 mm lens, f/5.6. Top edge of the {plan} about one third down.
- The seats are about {ecart} cm below the {plan}.

{decor}

{PRODUIT}

{dehors}"""
    P = dossier / "prompts"
    P.mkdir(exist_ok=True)
    for k, v in T.items():
        (P / f"{k}.txt").write_text(v.strip() + "\n", encoding="utf-8")
    return list(T)


def main(argv: list[str]) -> None:
    cmd, dossier = argv[0], (CARR / argv[1]).resolve() if not Path(argv[1]).is_absolute() else Path(argv[1])
    noms = ecrire(dossier)
    if cmd == "prompts":
        print(len(noms), "prompts :", " ".join(noms))
    elif cmd == "file":
        c = json.loads((dossier / "_travail/config.json").read_text(encoding="utf-8"))
        ligne = f'{dossier.name}|{" ".join(noms)}|--refs {c["macro"]["nom"]}={",".join(c["macro"]["refs"])}'
        with open(FILE, "a", encoding="utf-8") as f:
            f.write(ligne + "\n")
        print("en file :", dossier.name)


if __name__ == "__main__":
    main(sys.argv[1:])
