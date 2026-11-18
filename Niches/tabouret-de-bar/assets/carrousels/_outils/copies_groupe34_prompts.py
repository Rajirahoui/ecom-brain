"""Écrit les prompts de l'image 1 des 7 copies restantes des groupes 3 et 4 (n° 23, 27, 28, 37, 38, 41, 42), PC, 18-11.

Le Mac a fait les autres copies de ces groupes le matin puis s'est arrêté ; Raji a confié le reste au PC (18-11, 18 h).
Brief : ../_brief-agent-copies-v2.md (Mac). Chaque prompt reprend le prompt 01 de l'original (références et bloc PRODUIT inchangés)
et ne remplace que la COMPOSITION et le DÉCOR (décor attribué par ../_copies-v2.tsv). Pour chaque décor, l'angle et les objets
diffèrent des images 1 qui l'ont déjà utilisé (table d'attribution de la bibliothèque des décors, groupes 7 et 9 du PC).
Copie de copies_groupe7_prompts.py, avec d'emblée la phrase anti-Schuko qui a corrigé les essais 2 des groupes 7 et 9.

Usage : python -I -X utf8 copies_groupe34_prompts.py <dossier de travail>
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
SCHUKO = ("The round face of the socket has NO notch, slot or keyway at the bottom, NO second pin, NO symbol, and NO metal earthing clips "
          "at its left and right edges: those make a German Schuko socket, which is forbidden here. Only the two holes and the round metal "
          "earth pin sticking out at the top.")
NOFOOD = "No food anywhere: no fruit, no bread, no bowl of food."

# original : (prompt 01, objets, objet, hauteur, h, face tournée vers la caméra, haut du siège)
ORIG = {
    'tabouret-industriel-noir-bois-sans-dossier': ('01-ilot-deux-tabourets', 'backless bar stools', 'stool',
        "The seats are about 27 cm below the worktop, like real bar stools at a 98 cm high bar: the worktop is clearly higher than the seats.", 98,
        'turned a little to the left, like photo 1', 'seat'),
    'tabouret-bois-simili-blanc-scandinave': ('01-ilot-deux-tabourets', 'bar stools', 'stool',
        "The seats are about 25 cm below the worktop, like real stools at a 90 cm kitchen island; the top of each backrest reaches about the level of the worktop.", 90,
        'turned a little to the left, like photo 1', 'backrest'),
    'tabouret-coque-tissu-beige': ('01-ilot-deux-tabourets', 'bar stools', 'stool',
        "The seats are about 25 cm below the worktop, like at a real 90 cm kitchen island.", 90,
        'turned a little to the left, like photo 1', 'backrest'),
    'tabouret-simili-noir-dossier-ajoure': ('01-ilot-deux-tabourets', 'bar stools', 'stool',
        "The seats are about 26 cm below the worktop, like at a real 90 cm kitchen island; the top of each low backrest stays just under the edge of the worktop.", 90,
        'turned a little to the left, like photo 1', 'backrest'),
    'tabouret-metal-noir-empilable-76-cm-lot-4': ('01-ilot-deux-tabourets', 'backless bar stools', 'stool',
        "The seats are about 28 cm below the worktop, like real bar stools at a 104 cm bar-height island: the worktop is clearly higher than the seats. They stand on the floor, NOT stacked.", 104,
        'turned a little to the left, like photo 1', 'seat'),
}

# copie : (original, décor, meuble, angle, décor détaillé)
COPIES = {
    'tabouret-industriel-noir-bois-sans-dossier--noir': ('tabouret-industriel-noir-bois-sans-dossier', 'D4', 'table',
        "The camera faces the table almost squarely, turned only about 10 degrees from its RIGHT end, a little above seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE ROOM (decor D4, "Coin bar bohème")
Small breakfast corner: a light pine high bar table against a white wall, an arched niche with shelves of ceramics and books, a woven rattan pendant above, dried pampas in a vase, light oak floor.
In detail: a small breakfast corner. A long high bar table in light PINE, a thick top about {h} cm high on four square pine legs, set against a white wall. In the wall, an ARCHED niche with two shelves holding a few cream ceramics and a few books with plain linen spines, no text. A woven rattan pendant lamp hangs above the table, and a tall cream vase of dried pampas stands on the floor at the left end of the table. Light oak floor. On the table top, two objects at most: a white ceramic jug with a few sprigs of dried lavender at the LEFT and an empty small round woven basket at the RIGHT. One white French wall socket (round, with two round holes, European style) on the white wall just above the table top, at its RIGHT end: {socket}. {nofood}
Soft daylight from an off-frame source on the left, soft shadows of the {objp} on the oak floor. The black metal and dark wood of the {objp} stand out against the pale pine and the white wall."""),
    'tabouret-bois-simili-blanc-scandinave--65-cm': ('tabouret-bois-simili-blanc-scandinave', 'D8', 'island',
        "The camera faces the island almost squarely, turned only about 15 degrees from its RIGHT end, a little above seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE KITCHEN (decor D8, "Enduit arrondi et zellige vert")
Kitchen island with rounded corners finished in warm white plaster and a walnut worktop, bottle-green zellige backsplash behind, oak parquet floor, soft side light.
In detail: a kitchen island about {h} cm high with softly ROUNDED corners, its front and ends finished in smooth warm white plaster with a soft hand-troweled texture, topped with a solid walnut worktop. Behind it: low warm white plaster cabinets with a walnut worktop and a backsplash of glossy BOTTLE-GREEN zellige tiles with their irregular handmade sheen. Warm oak parquet in long straight planks. On the island worktop, two objects at most: a matte black stoneware pitcher with a few white anemones at the LEFT and an empty small woven rattan tray at the RIGHT. One white French wall socket (round, with two round holes, European style) on the green zellige backsplash just above the back worktop, on the right: {socket}. {nofood}
Soft side light from an off-frame source on the left, soft shadows of the {objp} on the parquet. The white faux leather and light beech of the {objp} stand out against the green zellige behind."""),
    'tabouret-bois-simili-blanc-scandinave--blanc-et-bois': ('tabouret-bois-simili-blanc-scandinave', 'D9', 'island',
        "The camera stands about 30 degrees to the LEFT of the island's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the right of the image, and its LEFT END shows on the left.",
        """THE KITCHEN (decor D9, "Chêne vieilli et mosaïque anthracite")
Kitchen island in rough aged oak with a grey concrete worktop, anthracite mosaic backsplash and anthracite cabinets behind, natural oak floor, a vase of white flowers.
In detail: a kitchen island about {h} cm high, its front and ends made of wide planks of rough, weathered, aged oak with visible saw marks, in a soft grey-brown, topped with a thick smooth grey concrete worktop. Behind it: matte anthracite lower cabinets and a backsplash of small anthracite mosaic tiles. Natural oak floor in wide planks. On the worktop, two objects at most: a large clear glass bottle vase with a single green monstera leaf at the LEFT and an empty small white ceramic bowl at the RIGHT. One white French wall socket (round, with two round holes, European style) on the aged oak LEFT END of the island, just under the worktop: {socket}. {nofood}
Soft daylight from an off-frame source on the right; the white faux leather and light beech of the {objp} stand out clearly against the dark anthracite background."""),
    'tabouret-coque-tissu-beige--tissu': ('tabouret-coque-tissu-beige', 'D20', 'island',
        "The camera stands about 30 degrees to the RIGHT of the island's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the LEFT of the image.",
        """THE KITCHEN (decor D20, "Bleu nuit et marbre blanc")
Kitchen island painted deep navy blue with a thick white marble worktop, white wall cabinets, dark herringbone parquet.
In detail: a kitchen island about {h} cm high, its front painted deep NAVY BLUE, topped with a thick white marble worktop with soft grey veins. Behind it: white lower and wall cabinets and a white marble backsplash. Dark walnut parquet laid in a HERRINGBONE pattern. On the worktop, two objects at most: a tall clear glass vase with a few branches of white blossom at the LEFT and an empty matte black ceramic bowl at the RIGHT. One white French wall socket (round, with two round holes, European style) on the white marble backsplash just above the back worktop, on the left: {socket}. {nofood}
Soft daylight from an off-frame source on the right, soft shadows of the {objp} on the parquet. The beige fabric of the {objp} stands out warm and clear in front of the navy-blue island."""),
    'tabouret-simili-noir-dossier-ajoure--c-noire': ('tabouret-simili-noir-dossier-ajoure', 'D21', 'island',
        "The camera faces the island almost squarely, turned only about 15 degrees from its RIGHT end, at seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE KITCHEN (decor D21, "Vert forêt laqué")
Kitchen with deep forest-green cabinets, a light marble backsplash, a slatted oak island front with a pale stone worktop, warm oak floor, soft evening light.
In detail: a kitchen island about {h} cm high, its front clad in vertical light warm OAK SLATS, topped with a pale honed stone worktop. Behind it: glossy deep FOREST-GREEN lacquered lower cabinets and a light white marble backsplash with soft grey veins. Warm oak floor in long planks. On the worktop, two objects at most: a pale grey ceramic vase with a few stems of white hydrangea at the LEFT and an empty small round marble board at the RIGHT. One white French wall socket (round, with two round holes, European style) on the plain oak RIGHT END panel of the island, just under the worktop: {socket}. {nofood}
Soft warm evening light from an off-frame source on the left, soft shadows of the {objp} on the oak floor. The black faux leather of the {objp} stands out crisply against the light oak slats."""),
    'tabouret-metal-noir-empilable-76-cm-lot-4--noir': ('tabouret-metal-noir-empilable-76-cm-lot-4', 'D24', 'island',
        "The camera faces the island almost squarely, turned only about 10 degrees from its LEFT end, a little above seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE KITCHEN (decor D24, "Pierre grise brute")
Kitchen island in rough textured grey stone with a matching worktop, a vertical oak slat wall behind, pale stone floor, soft cool daylight.
In detail: a kitchen island about {h} cm high (a raised bar-height island), its front and worktop in rough textured LIGHT warm-grey stone, clearly paler than the black {objp}. Behind it: a wall of vertical warm oak slats above low pale stone cabinets. Pale stone floor tiles. On the worktop, two objects at most: a matte terracotta vase with a few dried pampas stems at the LEFT and two wooden chopping boards stacked flat at the RIGHT. One white French wall socket (round, with two round holes, European style) on the stone LEFT END of the island, just under the worktop: {socket}. {nofood}
Soft cool daylight from an off-frame source on the right, soft shadows of the {objp} on the pale floor. The glossy black metal of the {objp} stands out sharply against the pale stone."""),
    'tabouret-metal-noir-empilable-76-cm-lot-4--professionnel': ('tabouret-metal-noir-empilable-76-cm-lot-4', 'D25', 'island',
        "The camera stands about 20 degrees to the RIGHT of the counter's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6; the counter recedes gently toward the LEFT of the image.",
        """THE KITCHEN (decor D25, "Damier beige")
Kitchen with a cream and beige checkerboard floor, a plastered counter in warm off-white, dark wood shelves with ceramics, soft warm light.
In detail: a kitchen island counter about {h} cm high (a raised bar-height counter), finished in smooth warm OFF-WHITE plaster with a matching plaster worktop. Behind it: a warm off-white plastered wall with low plastered cabinets and, above them, two open DARK WOOD shelves holding a few cream ceramics. The floor: large CHECKERBOARD tiles in cream and soft beige, laid on the diagonal. On the worktop, two objects at most: a sculptural white ceramic vase with a single dried protea at the LEFT and a small stack of two cream stoneware bowls, empty, at the RIGHT. One white French wall socket (round, with two round holes, European style) on the plastered back wall just above the back worktop, on the right: {socket}. {nofood}
Soft warm light from an off-frame source on the left, soft shadows of the {objp} on the checkerboard. The glossy black metal of the {objp} stands out sharply against the off-white plaster."""),
}


def composer(copie: str) -> str:
    orig, decor, meuble, angle, deco = COPIES[copie]
    nom, objs, obj, hauteur, h, face, haut = ORIG[orig]
    src = (CARR / f'{orig}-v2' / 'prompts' / f'{nom}.txt').read_text(encoding='utf-8')
    tete = src[:src.index('COMPOSITION\n')]
    queue = src[src.index('THE PRODUCT'):]
    objp = objs.split(',')[0].replace('backless ', '')
    devant = 'island' if meuble == 'island' else 'high bar table'
    compo = f"""COMPOSITION
- Exactly TWO identical {objs}, and no other {obj} in the image, standing side by side along the front of the {devant}, about one {obj}-width apart, both in a three-quarter front view, {face}.
- {angle}
- Both fully visible from the top of the {haut} down to the feet, nothing cropped. Together they fill about 60% of the image width (NOT more), centered.
- The top edge of the worktop sits about one third down from the top of the image. The floor fills the lower quarter.
- {hauteur}
- The French wall socket is in focus enough to read: {SOCKET}.
- {SCHUKO}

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
