"""Écrit les prompts de l'image 1 des copies du groupe 8 (n° 76 à 84), PC, 18-11.

Brief : ../_brief-agent-copies-v2.md (Mac). Chaque prompt reprend le prompt 01 de l'original (références et bloc PRODUIT inchangés)
et ne remplace que la COMPOSITION et le DÉCOR (décor attribué par ../_copies-v2.tsv). Pour chaque décor, l'angle et les objets
diffèrent des images 1 qui l'ont déjà utilisé (table d'attribution de la bibliothèque des décors).

Usage : python -I -X utf8 copies_groupe8_prompts.py <dossier de travail>
  écrit <dossier>/<copie>/prompts/01-copie.txt et copie les références de l'original dans <dossier>/<copie>/refs/.
"""
import shutil
import sys
from pathlib import Path

CARR = Path(__file__).resolve().parent.parent
SOCKET = ("a French type E socket: a square white plate with a round recessed face, exactly TWO round holes side by side in its middle "
          "and ONE short round metal earth pin sticking out ABOVE them at 12 o'clock; nothing between the two holes, nothing below them "
          "at 6 o'clock, no metal clips on the sides, no slot, no rectangular pins: not a German, British or American socket")
NOFOOD = "No food anywhere: no fruit, no bread, no bowl of food."

ORIG = {
    'tabouret-pliant-noir-haut-dossier-77-cm': ('01-ilot-deux-tabourets', 'folding bar chairs, both UNFOLDED', 'chair',
        "The seats are about 28 cm below the worktop, like real bar chairs at a 105 cm bar-height island: the worktop is clearly higher than the seats, and the top of the tall backrests rises about 15 cm above the worktop.", 105),
    'tabouret-osier-tresse-bois-lin-67-cm': ('01-ilot-deux-tabourets', 'bar stools', 'stool',
        "The seats are about 28 cm below the worktop, like real counter stools at a 95 cm island; the tops of the backrest posts reach about the level of the worktop edge.", 95),
    'tabouret-exterieur-resine-tressee-acacia-100-cm': ('01-ilot-deux-tabourets', 'bar stools', 'stool',
        "The seats are about 27 cm below the worktop, like real bar stools at a 102 cm bar-height island; the top of each backrest slat stays just under the worktop edge.", 102),
    'tabouret-pliant-noir-80-cm': ('01-table-haute-deux-tabourets', 'folding backless bar stools, both UNFOLDED', 'stool',
        "The seats are about 27 cm below the worktop, like real bar stools at a 107 cm bar-height island: the worktop is clearly higher than the seats. PROPORTIONS like photo 1: TALL, SLENDER stools.", 107),
}

# copie : (original, décor, meuble, angle, décor détaillé)
COPIES = {
    'tabouret-pliant-noir-haut-dossier-77-cm--c-pliante': ('tabouret-pliant-noir-haut-dossier-77-cm', 'D6', 'island',
        "The camera faces the island almost squarely, turned only about 15 degrees from its LEFT end, a little above seat height, about 3 m away, 35 mm lens, f/5.6; the dark wood waterfall end of the island shows on the RIGHT of the image.",
        """THE KITCHEN (decor D6, "Bois foncé et suspensions bois")
Dark-wood kitchen, an island with a dark wood waterfall worktop dropping to the floor on one side, four small wood-and-white pendant lamps in a row, beige tiled backsplash, light stone floor tiles.
In detail: a kitchen island about {h} cm high, its front clad in warm MEDIUM walnut with a fine vertical grain, clearly LIGHTER and warmer than the matte black {objp}, topped with a thick walnut worktop that turns down at its RIGHT end and drops to the floor as a solid waterfall panel. Behind it: tall walnut cabinets with slim brass handles and a backsplash of small glossy cream-beige tiles. Four small wood-and-white pendant lamps hang in a row above the island, switched on, giving a soft warm glow. Large pale limestone floor tiles. On the worktop, two objects at most: a tall white ceramic vase with a few stems of dried pampas grass at the LEFT, and a neat stack of two folded natural linen napkins at the RIGHT. One white French wall socket (round, with two round holes, European style) on the waterfall end panel, just under the worktop: {socket}. {nofood}
Soft daylight from an off-frame source on the left plus the warm glow of the pendants; soft shadows of the {objp} on the pale floor, against which the black {objp} stand out clearly."""),
    'tabouret-pliant-noir-haut-dossier-77-cm--exterieur': ('tabouret-pliant-noir-haut-dossier-77-cm', 'D7', 'table',
        "The camera stands about 25 degrees to the RIGHT of the table's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6; the table recedes gently toward the LEFT of the image.",
        """THE ROOM (decor D7, "Carreaux ciment")
Kitchen with a black, white and grey geometric cement-tile floor, a solid wood bar table on black metal legs, patterned tile backsplash behind, a few plants, neutral daylight.
In detail: a long high bar table in solid PALE ASH wood, a thick top about {h} cm high, standing on two black steel A-shaped trestle legs, in front of a wall of plain white lower cabinets with a white worktop; above them a backsplash of patterned cement tiles in soft green and white with a small diamond motif. The floor: matte cement tiles in black, white and grey forming bold interlocking HEXAGONS, clearly patterned. A tall snake plant in a white pot on the floor at the left end of the table. On the table top, two objects at most: a small round cactus in a terracotta pot at the LEFT and a stoneware carafe of water at the RIGHT. One white French wall socket (round, with two round holes, European style) low on the wall, just above the skirting, on the right: {socket}. {nofood}
Neutral soft daylight from an off-frame source on the left, soft shadows of the {objp} on the tiles."""),
    'tabouret-osier-tresse-bois-lin-67-cm--c-bois': ('tabouret-osier-tresse-bois-lin-67-cm', 'D8', 'island',
        "The camera stands about 25 degrees to the LEFT of the island's front axis, at seat height, about 3 m away, 40 mm lens, f/5.6; the island recedes gently toward the right of the image, and its rounded LEFT end shows on the left.",
        """THE KITCHEN (decor D8, "Enduit arrondi et zellige vert")
Kitchen island with rounded corners finished in warm white plaster and a walnut worktop, bottle-green zellige backsplash behind, oak parquet floor, soft side light.
In detail: a kitchen island about {h} cm high with softly ROUNDED corners, its front and ends finished in smooth warm white plaster with a soft hand-troweled texture, topped with a solid walnut worktop. Behind it, low warm white cabinets and a backsplash of glossy BOTTLE-GREEN zellige tiles with their irregular handmade sheen, up to an open walnut shelf with a few cream ceramics. Warm oak parquet in wide planks. On the worktop, two objects at most: an empty stoneware bowl in sand beige at the LEFT and a single olive branch in a clear glass bottle at the RIGHT. One white French wall socket (round, with two round holes, European style) on the rounded white plaster end of the island, just under the worktop: {socket}. {nofood}
Soft side light from an off-frame source on the left, gentle shadows of the {objp} on the parquet; the light oak and cream {objp} stand out against the green zellige behind."""),
    'tabouret-osier-tresse-bois-lin-67-cm--c-osier': ('tabouret-osier-tresse-bois-lin-67-cm', 'D9', 'island',
        "The camera faces the island almost squarely, turned only about 15 degrees from its RIGHT end, at seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE KITCHEN (decor D9, "Chêne vieilli et mosaïque anthracite")
Kitchen island in rough aged oak with a grey concrete worktop, anthracite mosaic backsplash and anthracite cabinets behind, natural oak floor, a vase of white flowers.
In detail: a kitchen island about {h} cm high, its front made of wide planks of rough, weathered, aged oak with visible saw marks, in a soft grey-brown, topped with a thick smooth grey concrete worktop. Behind it: matte anthracite lower cabinets and a backsplash of small anthracite mosaic tiles. Natural oak floor in wide planks. On the worktop, two objects at most: a stoneware vase of white flowers (white anemones) at the LEFT and a small black stoneware jug at the RIGHT. One white French wall socket (round, with two round holes, European style) on the anthracite mosaic backsplash just above the back worktop: {socket}. {nofood}
Soft daylight from an off-frame source on the left; the pale oak and cream {objp} stand out clearly against the dark anthracite background."""),
    'tabouret-osier-tresse-bois-lin-67-cm--scandinave': ('tabouret-osier-tresse-bois-lin-67-cm', 'D10', 'island',
        "The camera stands about 30 degrees to the LEFT of the island's front axis, at seat height, about 3 m away, 40 mm lens, f/5.6; the island recedes toward the right of the image.",
        """THE KITCHEN (decor D10, "Zellige vert d'eau")
Kitchen island clad in pale aqua-green zellige tiles with a light travertine worktop, light oak cabinets behind, beige floor tiles, a ceramic vase with olive branches, warm raking light.
In detail: a kitchen island about {h} cm high, its front and ends clad in small glossy PALE AQUA-GREEN zellige tiles with their handmade irregular sheen, topped with a light honed travertine worktop. Behind it: light oak flat-front cabinets and a plain warm white wall. Large beige stone floor tiles. On the worktop, two objects at most: a matte cream ceramic vase with a few olive branches at the LEFT and a folded natural linen tea towel at the RIGHT. One white French wall socket (round, with two round holes, European style) on the plain wall just above the back worktop: {socket}. {nofood}
Warm raking light from an off-frame source on the left, long soft shadows of the {objp} on the beige floor; the light oak and cream {objp} read clearly against the aqua zellige."""),
    'tabouret-exterieur-resine-tressee-acacia-100-cm--c-exterieur': ('tabouret-exterieur-resine-tressee-acacia-100-cm', 'D11', 'island',
        "The camera stands about 25 degrees to the LEFT of the island's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the right of the image.",
        """THE KITCHEN (decor D11, "Blanc lumineux")
Minimal white kitchen island with a white worktop, white wall, light oak floor, a glass carafe of water on the worktop, crisp side daylight with clear shadows.
In detail: a bright, minimal white kitchen. A matte white handle-less island about {h} cm high (a raised bar-height island) with a thin white worktop that overhangs a little; behind it, about two metres back, a plain white wall with a plain white skirting board and, at the far right, part of a tall column of matte white handle-less cabinets. Light oak floor in long straight planks. On the worktop, two objects at most: a clear glass carafe of water on a small round oak tray at the LEFT and a small green fern in a plain white pot at the RIGHT. One white French wall socket (round, with two round holes, European style) on the white wall just above the skirting, on the left: {socket}. {nofood}
Crisp daylight from an off-frame source on the LEFT, casting clear diagonal shadows of the {objp} across the floor toward the right. The black wicker frames and the honey acacia stand out sharply against the white."""),
    'tabouret-exterieur-resine-tressee-acacia-100-cm--noir-et-bois': ('tabouret-exterieur-resine-tressee-acacia-100-cm', 'D12', 'island',
        "The camera faces the island almost squarely, turned only about 15 degrees from its RIGHT end, a little above seat height, about 3 m away, 35 mm lens, f/5.6; the three globe pendants hang at the top of the image.",
        """THE KITCHEN (decor D12, "Blanc et trois globes")
Handle-less white kitchen with oak tall cabinets, a light oak island with a white worktop, three pleated white globe pendants above the island, pale oak floor, soft even light.
In detail: a light oak island about {h} cm high (a raised bar-height island), its front in smooth pale oak veneer with a fine straight grain, clearly paler than the honey acacia seats, topped with a white worktop. Above it hang three pleated white paper globe pendants in a row. Behind: matte white handle-less lower cabinets and two tall pale oak cabinet columns. Pale oak floor. On the worktop, two objects at most: a large empty white ceramic bowl at the LEFT and a small rosemary plant in a white pot at the RIGHT. One white French wall socket (round, with two round holes, European style) on the white wall just above the back worktop: {socket}. {nofood}
Soft even daylight from an off-frame source on the left; the black wicker frames stand out crisply against the pale oak and white."""),
    'tabouret-pliant-noir-80-cm--exterieur': ('tabouret-pliant-noir-80-cm', 'D13', 'island',
        "The camera stands about 25 degrees to the RIGHT of the island's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the LEFT of the image.",
        """THE KITCHEN (decor D13, "Chêne clair et chevrons")
Light oak kitchen island with a thick white worktop, herringbone oak parquet, wooden bowls and a small olive tree on the worktop, soft diffused light.
In detail: a light oak kitchen island about {h} cm high (a raised bar-height island), its front in pale oak planks, topped with a thick white quartz worktop. Behind it: a warm white wall with plain white lower cabinets. Light oak parquet laid in a HERRINGBONE pattern. On the worktop, two objects at most: two stacked turned wooden bowls, empty, at the LEFT and a small olive tree in a plain white pot at the RIGHT. One white French wall socket (round, with two round holes, European style) on the wall just above the back worktop: {socket}. {nofood}
Soft diffused daylight from an off-frame source on the left; the matte black {objp} stand out sharply against the pale oak and the white worktop."""),
    'tabouret-pliant-noir-80-cm--plastique': ('tabouret-pliant-noir-80-cm', 'D14', 'island',
        "The camera stands about 25 degrees to the LEFT of the island's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the right of the image.",
        """THE KITCHEN (decor D14, "Noir mat et noyer")
Kitchen with matte black handle-less cabinets, a walnut-veneer island with a slim black worktop, a warm strip light under the wall cabinets, mid-oak floor, evening light.
In detail: a walnut-veneer kitchen island about {h} cm high (a raised bar-height island), its front in warm MEDIUM walnut with a clear grain, clearly lighter than the black {objp}, topped with a slim matte black worktop. Behind it: matte black handle-less lower and wall cabinets with a warm LED strip light under the wall cabinets glowing on a plain warm white backsplash. Mid-tone oak floor. On the worktop, two objects at most: a sand-colored ceramic vase with a few dried grasses at the LEFT and an empty matte white ceramic bowl at the RIGHT. One white French wall socket (round, with two round holes, European style) on the lit backsplash just above the back worktop: {socket}. {nofood}
Warm evening light from an off-frame source on the left plus the warm glow of the strip light; the black {objp} stand out against the walnut front and the warm floor."""),
}


def composer(copie: str) -> str:
    orig, decor, meuble, angle, deco = COPIES[copie]
    nom, objs, obj, hauteur, h = ORIG[orig]
    src = (CARR / f'{orig}-v2' / 'prompts' / f'{nom}.txt').read_text(encoding='utf-8')
    tete = src[:src.index('COMPOSITION\n')]
    queue = src[src.index('THE PRODUCT'):]
    objp = objs.split(',')[0].replace('folding backless ', '').replace('folding ', '')
    devant = 'island' if meuble == 'island' else 'high bar table'
    compo = f"""COMPOSITION
- Exactly TWO identical {objs}, and no other {obj} in the image, standing side by side along the front of the {devant}, about one {obj}-width apart, both in a three-quarter front view, like photo 1.
- {angle}
- Both fully visible from the top down to the feet, nothing cropped. Together they fill about 60% of the image width (NOT more), centered.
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
