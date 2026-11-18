"""Écrit les prompts de l'image 1 des copies du groupe 9 (n° 85 à 95), PC, 18-11.

Brief : ../_brief-agent-copies-v2.md (Mac). Chaque prompt reprend le prompt 01 de l'original (références et bloc PRODUIT inchangés)
et ne remplace que la COMPOSITION et le DÉCOR (décor attribué par ../_copies-v2.tsv). Pour chaque décor, l'angle et les objets
diffèrent des images 1 qui l'ont déjà utilisé (table d'attribution de la bibliothèque des décors).
Copie de copies_groupe8_prompts.py ; prise décrite avec la formule renforcée du pivotant gris (« EXACTLY THREE FEATURES ONLY »).

Usage : python -I -X utf8 copies_groupe9_prompts.py <dossier de travail>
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

# original : (prompt 01, objets, objet, hauteur, h, face tournée vers la caméra)
ORIG = {
    'tabouret-velours-bleu-canard-reglable': ('01-ilot-deux-tabourets', 'bar stools', 'stool',
        "The gas lifts are set low: the seats are about 27 cm below the worktop, like at a real 90 cm kitchen island; the top of each backrest stays just under the worktop edge.", 90,
        'so the stitched front of each backrest faces the camera'),
    'tabouret-chenille-terracotta-65-cm-lot-4': ('01-ilot-deux-tabourets', 'bar stools', 'stool',
        "The seats are about 27 cm below the worktop, like real stools at a 92 cm kitchen island; the top of each backrest band stays just under the worktop edge.", 92,
        'so the round seats and the front of the backrest bands face the camera'),
    'tabouret-transparent-pieds-noirs-65-cm': ('01-table-haute-deux-tabourets', 'bar stools', 'stool',
        "The seats are about 27 cm below the worktop, like real stools at a 92 cm kitchen island; the top of each clear backrest rises about 10 cm above the worktop edge, like photo 1.", 92,
        'so the inside of each clear shell faces the camera'),
    'tabouret-velours-pivotant-gris': ('01-ilot-deux-tabourets', 'bar stools', 'stool',
        "The seats are about 25 cm below the worktop, like real stools at a 90 cm kitchen island; the armrests stay just under the worktop.", 90,
        'so the quilted inside of each shell faces the camera'),
}

# copie : (original, décor, meuble, angle, décor détaillé)
COPIES = {
    'tabouret-velours-bleu-canard-reglable--c-velours': ('tabouret-velours-bleu-canard-reglable', 'D15', 'island',
        "The camera faces the island almost squarely, turned only about 15 degrees from its LEFT end, at seat height, about 3 m away, 40 mm lens, f/5.6; the glass-front cabinet shows on the RIGHT of the back wall.",
        """THE KITCHEN (decor D15, "Taupe et cave à vin")
Kitchen with taupe-grey cabinets, a pale grey island with a thick stone worktop, a built-in glass-front cabinet filled with jars and glasses, light oak floor, soft daylight.
In detail: a kitchen island about {h} cm high, its front in smooth matte PALE GREY, topped with a thick light grey honed stone worktop. Behind it, along the back wall: matte taupe-grey flat cabinets with slim black handles, and on the RIGHT a tall built-in cabinet with glass doors and soft inner light, its shelves holding empty glass jars and rows of stemmed glasses. Light oak floor in long planks. On the worktop, two objects at most: two empty stemmed wine glasses on a small round white marble tray at the LEFT, and a slim grey ceramic vase with a single eucalyptus branch at the RIGHT. One white French wall socket (round, with two round holes, European style) on the pale grey END panel of the island at the LEFT, just under the worktop: {socket}. {nofood}
Soft daylight from an off-frame source on the left, soft shadows of the {objp} on the oak floor. The duck-blue velvet stands out clearly against the pale grey and taupe."""),
    'tabouret-velours-bleu-canard-reglable--velours': ('tabouret-velours-bleu-canard-reglable', 'D16', 'island',
        "The camera faces the island almost squarely, turned only about 15 degrees from its RIGHT end, a little above seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE KITCHEN (decor D16, "Îlot bleu ciel cannelé et marbre")
Kitchen island with a pale sky-blue fluted front and a white veined marble worktop, cream shaker cabinets behind, honey oak floor.
In detail: a kitchen island about {h} cm high, its front made of vertical FLUTED panels painted a very PALE, soft sky blue (almost powder blue), clearly paler and lighter than the deep duck-blue velvet of the {objp}, topped with a thick white marble worktop with soft grey veins. Behind it, along the back wall: cream shaker-style cabinets with small round brass knobs, a cream wall above. Honey oak floor in long planks. On the worktop, two objects at most: an empty low cream ceramic bowl at the LEFT and a slim brass candlestick with an unlit white candle at the RIGHT. One white French wall socket (round, with two round holes, European style) on the cream wall just above the back worktop, on the right: {socket}. {nofood}
Soft daylight from an off-frame source on the right, soft shadows of the {objp} on the oak floor. The deep duck-blue velvet reads strong and saturated against the pale fluted blue and the white marble."""),
    'tabouret-chenille-terracotta-65-cm-lot-4--65-cm': ('tabouret-chenille-terracotta-65-cm-lot-4', 'D17', 'island',
        "The camera faces the island almost squarely, turned only about 15 degrees from its LEFT end, at seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE KITCHEN (decor D17, "Terrazzo")
Kitchen island clad in light terrazzo with small terracotta, black and grey chips, white walls and white cabinets, natural oak floor, bright neutral light.
In detail: a kitchen island about {h} cm high, its front and worktop clad in light cream TERRAZZO with small scattered chips of terracotta, black and grey. Behind it: matte white handle-less lower cabinets with a white worktop and a plain white wall. Natural oak floor in long planks. On the worktop, two objects at most: a small matte black ceramic jug at the LEFT and a white ceramic vase with a few stems of dried bunny-tail grass at the RIGHT. One white French wall socket (round, with two round holes, European style) on the plain white wall just above the back worktop, on the left: {socket}. {nofood}
Bright neutral daylight from an off-frame source on the right, soft shadows of the {objp} on the oak floor. The terracotta chenille echoes the terracotta chips of the terrazzo and stands out warm against the white."""),
    'tabouret-chenille-terracotta-65-cm-lot-4--c-terracotta': ('tabouret-chenille-terracotta-65-cm-lot-4', 'D18', 'island',
        "The camera stands about 20 degrees to the RIGHT of the island's front axis, a little ABOVE seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the LEFT of the image.",
        """THE KITCHEN (decor D18, "Marbre noir veiné")
White kitchen island with a black marble worktop with fine gold veins, matching black marble backsplash, white cabinets, light floor, soft directional light.
In detail: a matte white kitchen island about {h} cm high, topped with a thick polished BLACK marble worktop with fine gold veins. Behind it, along the back wall: matte white lower cabinets with a black marble worktop and a matching black marble backsplash with fine gold veins, plain white wall above. Pale limestone floor tiles. On the worktop, two objects at most: a matte sand-beige ceramic vase with a few dried pampas stems at the LEFT and a small white orchid in a plain white pot at the RIGHT. One white French wall socket (round, with two round holes, European style) on the black marble backsplash just above the back worktop: {socket}. {nofood}
Soft directional daylight from an off-frame source on the left, soft shadows of the {objp} on the pale floor. The terracotta chenille glows warm against the white island and the black marble."""),
    'tabouret-chenille-terracotta-65-cm-lot-4--cuisine': ('tabouret-chenille-terracotta-65-cm-lot-4', 'D19', 'island',
        "The camera stands about 20 degrees to the LEFT of the island's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the right of the image.",
        """THE KITCHEN (decor D19, "Brique et bleu nuit")
Kitchen with a red-brick wall, midnight-blue lower cabinets, a solid oak worktop, black tap, light grey stone floor tiles, warm side light.
In detail: a kitchen island about {h} cm high, its front painted deep MIDNIGHT BLUE, topped with a thick solid oak worktop. Behind it: a wall of old red brick with pale mortar joints, midnight-blue lower cabinets with a solid oak worktop and a black gooseneck tap. Light grey stone floor tiles. On the island worktop, two objects at most: a white enamel jug with a few eucalyptus stems at the LEFT and a small brass tray holding two empty glass tumblers at the RIGHT. One white French wall socket (round, with two round holes, European style) on the midnight-blue END panel of the island at the RIGHT, just under the worktop: {socket}. {nofood}
Warm side light from an off-frame source on the left, soft shadows of the {objp} on the grey floor. The terracotta chenille stands out warm and clear in front of the midnight-blue island."""),
    'tabouret-transparent-pieds-noirs-65-cm--65-cm': ('tabouret-transparent-pieds-noirs-65-cm', 'D20', 'island',
        "The camera faces the island almost squarely, turned only about 15 degrees from its RIGHT end, at seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE KITCHEN (decor D20, "Bleu nuit et marbre blanc")
Kitchen island painted deep navy blue with a thick white marble worktop, white wall cabinets, dark herringbone parquet.
In detail: a kitchen island about {h} cm high, its front painted deep NAVY BLUE, topped with a thick white marble worktop with soft grey veins. Behind it: white lower and wall cabinets, a white marble backsplash. Dark walnut parquet laid in a HERRINGBONE pattern. On the worktop, two objects at most: a large white ceramic jug with a few dried eucalyptus stems at the LEFT and a small round brass tray with a white ceramic teapot at the RIGHT. One white French wall socket (round, with two round holes, European style) on the navy-blue END panel of the island at the RIGHT, just under the worktop: {socket}. {nofood}
Soft daylight from an off-frame source on the left, soft shadows of the {objp} on the parquet. """ + CLEAR),
    'tabouret-transparent-pieds-noirs-65-cm--c-65-cm': ('tabouret-transparent-pieds-noirs-65-cm', 'D21', 'island',
        "The camera faces the island almost squarely, turned only about 10 degrees from its LEFT end, a little above seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE KITCHEN (decor D21, "Vert forêt laqué")
Kitchen with deep forest-green cabinets, a light marble backsplash, a slatted oak island front with a pale stone worktop, warm oak floor, soft evening light.
In detail: a kitchen island about {h} cm high, its front clad in vertical warm OAK SLATS, topped with a pale honed stone worktop. Behind it: glossy deep FOREST-GREEN lacquered lower cabinets and a light white marble backsplash with soft grey veins. Warm oak floor in long planks. On the worktop, two objects at most: an empty white ceramic bowl at the LEFT and a slim smoked-glass bottle vase with a few stems of dried lavender at the RIGHT. One white French wall socket (round, with two round holes, European style) on the plain oak END panel of the island at the LEFT, just under the worktop: {socket}. {nofood}
Soft warm evening light from an off-frame source on the right, soft shadows of the {objp} on the oak floor. """ + CLEAR),
    'tabouret-transparent-pieds-noirs-65-cm--c-cuisine': ('tabouret-transparent-pieds-noirs-65-cm', 'D22', 'island',
        "The camera stands about 30 degrees to the RIGHT of the island's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the LEFT of the image.",
        """THE KITCHEN (decor D22, "Enduit beige et rotin")
Kitchen with a rounded island finished in beige lime plaster and a matching worktop, three woven rattan pendants above it, plastered walls, large beige floor tiles, warm afternoon light.
In detail: a kitchen island about {h} cm high with softly ROUNDED ends, finished in warm BEIGE lime plaster with a soft hand-troweled texture, with a matching plaster worktop. Three woven rattan dome pendants hang in a row above it. Behind it: plastered beige walls and low plastered cabinets with a beige worktop. Large beige stone floor tiles. On the worktop, two objects at most: an empty round woven rattan basket at the LEFT and a white ceramic vase with a few cotton stems at the RIGHT. One white French wall socket (round, with two round holes, European style) on the plastered back wall just above the back worktop, on the right: {socket}. {nofood}
Warm afternoon light from an off-frame source on the left, long soft shadows of the {objp} on the beige tiles. """ + CLEAR),
    'tabouret-velours-pivotant-gris--c-pivotante': ('tabouret-velours-pivotant-gris', 'D23', 'island',
        "The camera stands about 30 degrees to the LEFT of the island's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the right of the image, and its plain wooden LEFT end shows on the left.",
        """THE KITCHEN (decor D23, "Poutres et blanc chaulé")
Whitewashed kitchen under exposed dark wooden ceiling beams, white cabinets, a wooden island, two woven fibre pendants, terracotta floor tiles, Mediterranean warm light.
In detail: a solid wood kitchen island about {h} cm high, its front in warm natural oak planks, topped with a thick oak worktop. Above, exposed dark wooden ceiling beams and two woven natural fibre pendants. Behind it: whitewashed walls with a soft limewash texture and plain white lower cabinets. Square terracotta floor tiles. On the worktop, two objects at most: a tall green glass vase with a few eucalyptus branches at the LEFT and a small stack of two folded white linen napkins at the RIGHT. One white French wall socket (round, with two round holes, European style) on the plain oak LEFT END panel of the island, just under the worktop: {socket}. {nofood}
Warm Mediterranean daylight from an off-frame source on the right, soft shadows of the {objp} on the terracotta tiles. The deep grey velvet stands out clearly against the warm oak and the white walls."""),
    'tabouret-velours-pivotant-gris--gris': ('tabouret-velours-pivotant-gris', 'D24', 'island',
        "The camera faces the island almost squarely, turned only about 15 degrees from its RIGHT end, at seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE KITCHEN (decor D24, "Pierre grise brute")
Kitchen island in rough textured grey stone with a matching worktop, a vertical oak slat wall behind, pale stone floor, soft cool daylight.
In detail: a kitchen island about {h} cm high, its front and worktop in rough textured LIGHT warm-grey stone, clearly paler than the deep grey velvet of the {objp}. Behind it: a wall of vertical warm oak slats and low pale stone cabinets. Pale stone floor tiles. On the worktop, two objects at most: a large clear glass vase with two green monstera leaves at the LEFT and a small white ceramic jug on a round oak board at the RIGHT. One white French wall socket (round, with two round holes, European style) on the stone END of the island at the RIGHT, just under the worktop: {socket}. {nofood}
Soft cool daylight from an off-frame source on the left, soft shadows of the {objp} on the pale floor. The deep grey velvet and black metal read clearly against the pale stone and the warm oak slats."""),
    'tabouret-velours-pivotant-gris--moderne': ('tabouret-velours-pivotant-gris', 'D25', 'island',
        "The camera stands about 30 degrees to the LEFT of the counter's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6; the counter recedes gently toward the right of the image.",
        """THE KITCHEN (decor D25, "Damier beige")
Kitchen with a cream and beige checkerboard floor, a plastered counter in warm off-white, dark wood shelves with ceramics, soft warm light.
In detail: a kitchen island counter about {h} cm high, finished in smooth warm OFF-WHITE plaster with a matching plaster worktop. Behind it: a warm off-white plastered wall with two open DARK WOOD shelves holding a few cream and white ceramics (bowls, a jug). The floor: large CHECKERBOARD tiles in cream and soft beige, laid on the diagonal. On the worktop, two objects at most: a matte black ceramic vase with a few white cosmos flowers at the LEFT and an empty small round rattan tray at the RIGHT. One white French wall socket (round, with two round holes, European style) on the plastered RIGHT END of the counter, just under the worktop: {socket}. {nofood}
Soft warm light from an off-frame source on the right, soft shadows of the {objp} on the checkerboard. The deep grey velvet stands out clearly against the warm off-white plaster."""),
}


def composer(copie: str) -> str:
    orig, decor, meuble, angle, deco = COPIES[copie]
    nom, objs, obj, hauteur, h, face = ORIG[orig]
    src = (CARR / f'{orig}-v2' / 'prompts' / f'{nom}.txt').read_text(encoding='utf-8')
    tete = src[:src.index('COMPOSITION\n')]
    queue = src[src.index('THE PRODUCT'):]
    objp = objs.split(',')[0]
    devant = 'island' if meuble == 'island' else 'high bar table'
    compo = f"""COMPOSITION
- Exactly TWO identical {objs}, and no other {obj} in the image, standing side by side along the front of the {devant}, about one {obj}-width apart, both in a three-quarter front view, {face}.
- {angle}
- Both fully visible from the top of the backrest down to the feet, nothing cropped. Together they fill about 60% of the image width (NOT more), centered.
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
