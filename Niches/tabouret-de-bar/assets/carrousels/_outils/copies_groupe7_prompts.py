"""Écrit les prompts de l'image 1 des copies du groupe 7 (n° 66 à 75), PC, 18-11.

Brief : ../_brief-agent-copies-v2.md (Mac). Chaque prompt reprend le prompt 01 de l'original (références et bloc PRODUIT inchangés)
et ne remplace que la COMPOSITION et le DÉCOR (décor attribué par ../_copies-v2.tsv). Pour chaque décor, l'angle et les objets
diffèrent des images 1 qui l'ont déjà utilisé (table d'attribution de la bibliothèque des décors, et groupe 9 du PC).
Copie de copies_groupe9_prompts.py ; champ « haut » ajouté pour les tabourets sans dossier (pliant effet rotin).

Usage : python -I -X utf8 copies_groupe7_prompts.py <dossier de travail>
  écrit <dossier>/<copie>/prompts/01-copie.txt et copie les références de l'original dans <dossier>/<copie>/refs/.
"""
import shutil
import sys
from pathlib import Path

CARR = Path(__file__).resolve().parent.parent
SOCKET = ("a French type E socket: a square white plate with a round recessed face showing EXACTLY THREE FEATURES ONLY: two round holes "
          "side by side in its middle and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock, casting a tiny shadow. "
          "The rest of the round face is plain, smooth and empty: no screw or dot between the two holes, nothing at 3, 6 or 9 o'clock, "
          "no notch, no metal clips on the sides, no slot, no rectangular pins: not a German, British or American socket")
NOFOOD = "No food anywhere: no fruit, no bread, no bowl of food."
CLEAR = "Through the clear shells of the stools, the floor and the island front are seen sharp, with no tint."

# original : (prompt 01, objets, objet, hauteur, h, face tournée vers la caméra, haut du siège)
ORIG = {
    'tabouret-cannage-rotin-bois-66-cm': ('01-ilot-deux-tabourets', 'bar stools', 'stool',
        "The seats are about 27 cm below the worktop, like real stools at a 93 cm kitchen island; the top of each backrest reaches about the level of the worktop edge.", 93,
        'turned a little to the left, so the cane backrests face the camera', 'backrest'),
    'tabouret-pliant-effet-rotin-marron-80-cm': ('01-ilot-deux-tabourets', 'folding backless bar stools, both UNFOLDED', 'stool',
        "The seats are about 27 cm below the worktop, like real bar stools at a 107 cm bar-height island: the worktop is clearly higher than the seats.", 107,
        'turned a little to the left, so the X of their legs and their two footrest bars read clearly', 'seat'),
    'tabouret-pliant-noir-dossier-60-cm': ('01-table-haute-deux-tabourets', 'folding bar stools, both UNFOLDED and standing open', 'stool',
        "The seats are about 30 cm below the worktop, like real counter stools at a 90 cm counter: the worktop is clearly higher than the seats, and the top of each backrest stays just below the worktop.", 90,
        'turned a little to the left, like photo 1', 'backrest'),
    'tabouret-transparent-pieds-chromes-66-cm': ('01-ilot-deux-tabourets', 'bar stools', 'stool',
        "The seats are about 26 cm below the worktop, like real stools at a 92 cm kitchen island; the top of each clear backrest rises about 10 cm above the worktop edge, like photo 2.", 92,
        'so the inside of each clear shell faces the camera', 'backrest'),
}

# copie : (original, décor, meuble, angle, décor détaillé)
COPIES = {
    'tabouret-cannage-rotin-bois-66-cm--bois': ('tabouret-cannage-rotin-bois-66-cm', 'D22', 'island',
        "The camera stands about 35 degrees to the LEFT of the island's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes toward the right of the image, and its rounded LEFT end shows on the left.",
        """THE KITCHEN (decor D22, "Enduit beige et rotin")
Kitchen with a rounded island finished in beige lime plaster and a matching worktop, three woven rattan pendants above it, plastered walls, large beige floor tiles, warm afternoon light.
In detail: a kitchen island about {h} cm high with softly ROUNDED ends, finished in warm light BEIGE lime plaster with a soft hand-troweled texture, with a matching plaster worktop. Three woven rattan dome pendants hang in a row above it. Behind it: plastered beige walls and low plastered cabinets with a beige worktop. Large beige stone floor tiles. On the worktop, two objects at most: two slim brass candle holders with unlit cream candles at the LEFT and a small trailing string-of-pearls plant in a white ceramic pot at the RIGHT. One white French wall socket (round, with two round holes, European style) on the plaster of the island's rounded LEFT END, just under the worktop: {socket}. {nofood}
Warm afternoon light from an off-frame source on the right, soft shadows of the {objp} on the beige tiles. The walnut wood and the black frames of the {objp} stand out against the light beige plaster."""),
    'tabouret-cannage-rotin-bois-66-cm--c-osier': ('tabouret-cannage-rotin-bois-66-cm', 'D23', 'island',
        "The camera faces the island almost squarely, turned only about 10 degrees from its RIGHT end, a little above seat height, about 3 m away, 40 mm lens, f/5.6; the ceiling beams show at the top of the image.",
        """THE KITCHEN (decor D23, "Poutres et blanc chaulé")
Whitewashed kitchen under exposed dark wooden ceiling beams, white cabinets, a wooden island, two woven fibre pendants, terracotta floor tiles, Mediterranean warm light.
In detail: a kitchen island about {h} cm high, its front in soft white limewashed wood planks, topped with a thick reclaimed oak worktop. Above, exposed dark wooden ceiling beams and two woven natural fibre pendants. Behind it: whitewashed walls with a soft limewash texture, plain white lower cabinets with a white worktop. Square terracotta floor tiles. On the worktop, two objects at most: a speckled blue ceramic jug with a few stems of dried statice at the LEFT and a small round olive-wood board lying flat at the RIGHT. One white French wall socket (round, with two round holes, European style) on the whitewashed wall just above the back worktop, on the right: {socket}. {nofood}
Warm Mediterranean daylight from an off-frame source on the left, soft shadows of the {objp} on the terracotta tiles. The walnut wood and the cane of the {objp} stand out against the white island."""),
    'tabouret-cannage-rotin-bois-66-cm--c-rotin': ('tabouret-cannage-rotin-bois-66-cm', 'D24', 'island',
        "The camera stands about 30 degrees to the RIGHT of the island's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the LEFT of the image.",
        """THE KITCHEN (decor D24, "Pierre grise brute")
Kitchen island in rough textured grey stone with a matching worktop, a vertical oak slat wall behind, pale stone floor, soft cool daylight.
In detail: a kitchen island about {h} cm high, its front and worktop in rough textured mid-grey stone. Behind it: a wall of vertical pale oak slats above low grey stone cabinets with a matching worktop. Pale stone floor tiles. On the worktop, two objects at most: an empty low black stoneware bowl at the LEFT and a tall white ceramic vase with a single dried allium head at the RIGHT. One white French wall socket (round, with two round holes, European style) on the oak slat wall just above the back worktop, on the left: {socket}. {nofood}
Soft cool daylight from an off-frame source on the left, soft shadows of the {objp} on the pale floor. The warm walnut and natural cane of the {objp} stand out against the cool grey stone."""),
    'tabouret-pliant-effet-rotin-marron-80-cm--marron': ('tabouret-pliant-effet-rotin-marron-80-cm', 'D25', 'island',
        "The camera faces the island almost squarely, turned only about 15 degrees from its LEFT end, a little above seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE KITCHEN (decor D25, "Damier beige")
Kitchen with a cream and beige checkerboard floor, a plastered counter in warm off-white, dark wood shelves with ceramics, soft warm light.
In detail: a kitchen island about {h} cm high (a raised bar-height island), finished in smooth warm OFF-WHITE plaster with a matching plaster worktop. Behind it: a warm off-white plastered wall with low plastered cabinets and, above them, two open DARK WOOD shelves holding a few cream ceramics. The floor: large CHECKERBOARD tiles in cream and soft beige, laid straight. On the worktop, two objects at most: an empty ribbed cream ceramic jug at the LEFT and a small trailing ivy in a terracotta pot at the RIGHT. One white French wall socket (round, with two round holes, European style) on the plastered back wall just above the back worktop, on the left: {socket}. {nofood}
Soft warm light from an off-frame source on the left, soft shadows of the {objp} on the checkerboard. The dark brown woven seats and brown legs stand out clearly against the off-white plaster."""),
    'tabouret-pliant-effet-rotin-marron-80-cm--rotin': ('tabouret-pliant-effet-rotin-marron-80-cm', 'D27', 'table',
        "The camera faces the table almost squarely, turned only about 10 degrees from its RIGHT end, a little above seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE ROOM (decor D27, "Table haute de salle à manger")
Dining area with a solid wood high bar table in the middle of the room, a jute rug, a white wall with one framed abstract print, a paper pendant lamp above, oak floor.
In detail: a dining area, no kitchen. A long high bar table in PALE solid oak, a thick top about {h} cm high on four square oak legs, standing on a large natural jute rug. Behind it, about two metres back, a plain white wall with ONE framed abstract print in soft beige and terracotta shapes, no text, no letters. A round white paper pendant lamp hangs above the table. Light oak floor around the rug. On the table top, two objects at most: a round wooden tray with two empty white espresso cups at the LEFT and a tall clear cylindrical glass vase with a few green fern fronds at the RIGHT. One white French wall socket (round, with two round holes, European style) low on the white wall, just above the skirting board, on the RIGHT, clear of the {objp}: {socket}. {nofood}
Soft daylight from an off-frame source on the left, soft shadows of the {objp} on the jute rug. The dark brown {objp} stand out against the pale oak and the white wall."""),
    'tabouret-pliant-noir-dossier-60-cm--c-pliante': ('tabouret-pliant-noir-dossier-60-cm', 'D1', 'island',
        "The camera faces the island almost squarely, turned only about 15 degrees from its RIGHT end, at seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE KITCHEN (decor D1, "Cuisine sauge")
Kitchen with matte sage-green lower cabinets and no wall cabinets, one long solid oak open shelf with cream ceramics, white zellige backsplash, sage-green island with a thick oak worktop, light oak wide-plank floor, soft frontal daylight.
In detail: a kitchen island about {h} cm high, its front in matte SAGE GREEN, topped with a thick light oak worktop. Behind it: matte sage-green lower cabinets, a white zellige backsplash, and one long solid oak open shelf with a few cream ceramics; no wall cabinets. Light oak wide-plank floor. On the worktop, two objects at most: a cream ceramic vase with a few branches of pussy willow at the LEFT and a small round white marble tray, empty, at the RIGHT. One white French wall socket (round, with two round holes, European style) on the white zellige backsplash just above the back worktop, on the right: {socket}. {nofood}
Soft frontal daylight, soft shadows of the {objp} on the oak floor. The black {objp} stand out crisply against the sage green and the light oak."""),
    'tabouret-pliant-noir-dossier-60-cm--noir': ('tabouret-pliant-noir-dossier-60-cm', 'D2', 'island',
        "The camera stands about 30 degrees to the LEFT of the island's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the right of the image.",
        """THE KITCHEN (decor D2, "Tasseaux noyer et travertin")
Kitchen island clad in vertical walnut slats with a thick honed travertine worktop, beige limewash plaster wall, large beige stone floor tiles, low raking sunlight from the left casting long shadows across the floor.
In detail: a kitchen island about {h} cm high, its front clad in vertical warm MEDIUM walnut slats, clearly lighter and warmer than the black {objp}, topped with a thick honed travertine worktop. Behind it: a beige limewash plaster wall above a low run of beige plaster cabinets with a travertine worktop. Large beige stone floor tiles. On the worktop, two objects at most: an empty large round bowl in pale ash wood at the LEFT and a small round cactus in a white pot at the RIGHT. One white French wall socket (round, with two round holes, European style) on the limewash wall just above the back worktop, on the right: {socket}. {nofood}
Low raking sunlight from an off-frame source on the left casting long shadows of the {objp} across the beige floor; the black {objp} stand out against the warm walnut and travertine."""),
    'tabouret-transparent-pieds-chromes-66-cm--c-design': ('tabouret-transparent-pieds-chromes-66-cm', 'D3', 'island',
        "The camera faces the island almost squarely, turned only about 10 degrees from its RIGHT end, a little above seat height, about 3 m away, 40 mm lens, f/5.6; the white quartz waterfall end of the island shows on the RIGHT.",
        """THE KITCHEN (decor D3, "Bois cannelé miel")
Kitchen island with a fluted honey-oak front and a white quartz worktop, warm beige plastered wall behind, wide oak floorboards, warm afternoon light.
In detail: a kitchen island about {h} cm high, its front made of vertical FLUTED honey-oak panels, topped with a white quartz worktop that turns down at its RIGHT end as a white quartz waterfall panel. Behind it: a warm beige plastered wall above low plastered cabinets with a white worktop, two wooden cutting boards leaning against the wall. Wide oak floorboards. On the island worktop, two objects at most: a small white ceramic vase with a few white ranunculus at the LEFT and an empty large shallow olive-wood bowl at the RIGHT. One white French wall socket (round, with two round holes, European style) on the white quartz waterfall END panel at the RIGHT, just under the worktop: {socket}. {nofood}
Warm afternoon light from an off-frame source on the left, soft shadows of the {objp} on the floorboards; the chrome legs catch soft highlights. """ + CLEAR),
    'tabouret-transparent-pieds-chromes-66-cm--design': ('tabouret-transparent-pieds-chromes-66-cm', 'D4', 'table',
        "The camera stands about 25 degrees to the LEFT of the table's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6; the table recedes gently toward the right of the image.",
        """THE ROOM (decor D4, "Coin bar bohème")
Small breakfast corner: a light pine high bar table against a white wall, an arched niche with shelves of ceramics and books, a woven rattan pendant above, dried pampas in a vase, light oak floor.
In detail: a small breakfast corner. A long high bar table in light PINE, a thick top about {h} cm high on two pine trestle legs, set against a white wall. In the wall, an ARCHED niche with two shelves holding a few cream ceramics and a few books with plain linen spines, no text. A woven rattan pendant lamp hangs above the table. Light oak floor. On the table top, two objects at most: a cream ceramic vase with a few dried pampas plumes at the LEFT and a small succulent in a terracotta pot at the RIGHT. One white French wall socket (round, with two round holes, European style) on the white wall just above the table top, at its LEFT end: {socket}. {nofood}
Soft daylight from an off-frame source on the right, soft shadows of the {objp} on the oak floor; the chrome legs catch soft highlights. Through the clear shells of the stools, the floor and the pine table are seen sharp, with no tint."""),
    'tabouret-transparent-pieds-chromes-66-cm--design-italien': ('tabouret-transparent-pieds-chromes-66-cm', 'D5', 'island',
        "The camera stands about 20 degrees to the RIGHT of the peninsula's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6; the peninsula recedes gently toward the LEFT of the image, where it joins the back cabinets.",
        """THE KITCHEN (decor D5, "Noyer et plan blanc")
Ordinary family kitchen with walnut-veneer cabinets and slim brass handles, a walnut peninsula with a thin white worktop, large light-grey floor tiles, neutral daylight, a fridge partly visible on the side.
In detail: along the back wall, walnut-veneer lower cabinets with slim brass bar handles and a thin white worktop, a plain white wall above them; in front, a walnut-veneer peninsula about {h} cm high with a thin white worktop, joined to the back cabinets on the LEFT. A plain white fridge with no logo and nothing stuck on it is partly visible at the RIGHT edge. Large light-grey floor tiles with a plain skirting board. On the peninsula worktop, two objects at most: a small chrome stovetop espresso pot at the LEFT and a slim glass vase with a few white tulips at the RIGHT. One white French wall socket (round, with two round holes, European style) on the walnut END panel of the peninsula at the RIGHT, just under the worktop: {socket}. {nofood}
Neutral soft daylight from an off-frame source on the right, soft shadows of the {objp} on the grey tiles; the chrome legs catch soft highlights. Through the clear shells of the stools, the floor and the walnut front are seen sharp, with no tint."""),
}


def composer(copie: str) -> str:
    orig, decor, meuble, angle, deco = COPIES[copie]
    nom, objs, obj, hauteur, h, face, haut = ORIG[orig]
    src = (CARR / f'{orig}-v2' / 'prompts' / f'{nom}.txt').read_text(encoding='utf-8')
    tete = src[:src.index('COMPOSITION\n')]
    queue = src[src.index('THE PRODUCT'):]
    objp = objs.split(',')[0].replace('folding backless ', '').replace('folding ', '')
    devant = 'island' if meuble == 'island' else 'high bar table'
    compo = f"""COMPOSITION
- Exactly TWO identical {objs}, and no other {obj} in the image, standing side by side along the front of the {devant}, about one {obj}-width apart, both in a three-quarter front view, {face}.
- {angle}
- Both fully visible from the top of the {haut} down to the feet, nothing cropped. Together they fill about 60% of the image width (NOT more), centered.
- The top edge of the worktop sits about one third down from the top of the image. The floor fills the lower quarter.
- {hauteur}
- The French wall socket is in focus enough to read: {SOCKET}.

"""
    deco = deco.format(h=h, objp=objp, socket=SOCKET, nofood=NOFOOD)
    return tete + compo + deco + '\n\n' + queue


def main(dest: Path) -> None:
    for copie, (orig, *_r) in COPIES.items():
        d = dest / copie
        (d / 'prompts').mkdir(parents=True, exist_ok=True)
        (d / '_travail').mkdir(exist_ok=True)
        if not (d / 'refs').exists():
            shutil.copytree(CARR / f'{orig}-v2' / 'refs', d / 'refs')
        (d / 'prompts' / '01-copie.txt').write_text(composer(copie).strip() + '\n', encoding='utf-8')
        print(copie)


if __name__ == '__main__':
    main(Path(sys.argv[1]))
