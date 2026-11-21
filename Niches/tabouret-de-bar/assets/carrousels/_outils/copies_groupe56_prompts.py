"""Écrit les prompts de l'image 1 des copies des groupes 5 et 6 (n° 43 à 65, sauf 44 et 51 faites par le Mac le 18-11), PC, 21-11.

Brief : ../_brief-agent-copies-v2.md. Chaque prompt reprend le prompt 01 de l'original (en-tête des références et bloc PRODUIT
inchangés) et ne remplace que la COMPOSITION et le DÉCOR (décor attribué par ../_copies-v2.tsv). Pour chaque décor, l'angle et
les objets diffèrent des images 1 qui l'ont déjà utilisé (table d'attribution de la bibliothèque des décors, scripts des groupes
3-4, 7, 8 et 9). Prise décrite avec la formule renforcée du groupe 9 (« EXACTLY THREE FEATURES ONLY »).

Usage : python -I -X utf8 copies_groupe56_prompts.py <dossier de travail> [<copie> ...]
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
SOCKET_COURT = "One white French wall socket (round, with two round holes, European style)"

# original : (prompt 01, objets, objet, hauteur, h, orientation, haut, bas)
ORIG = {
    'tabouret-rotin-naturel-66-cm': ('01-ilot-deux-tabourets', 'bar stools', 'stool',
        "The seats are about 29 cm below the worktop, like real stools at a 95 cm kitchen island; the top of each backrest rises a little above the worktop.", 95,
        'so the open weave inside each rattan shell faces the camera', 'backrest', 'feet of the four legs'),
    'tabouret-simili-gris-chrome-accoudoirs': ('01-ilot-deux-tabourets', 'bar stools', 'stool',
        "The seats are about 25 cm below the worktop, like at a real 90 cm kitchen island; the armrests stay just under the worktop.", 90,
        'so the six stitched squares of each backrest face the camera', 'backrest', 'round chrome base'),
    'tabouret-velours-bordeaux-reglable': ('01-ilot-deux-tabourets', 'bar stools', 'stool',
        "The seats are about 27 cm below the worktop, like at a real 90 cm kitchen island; the top of each backrest stays just under the worktop edge.", 90,
        'so the inside of each velvet bucket shell faces the camera', 'backrest', 'round base'),
    'tabouret-simili-cuir-marron': ('01-ilot-deux-tabourets', 'bar stools', 'stool',
        "The seats are about 25 cm below the worktop, like at a real 90 cm kitchen island; the top of each backrest rises just a little above the worktop.", 90,
        'so the diamond-tufted inside of each backrest faces the camera', 'backrest', 'feet of the four legs'),
    'tabouret-industriel-carre-sans-dossier-lot-4': ('01-ilot-deux-tabourets', 'backless bar stools', 'stool',
        "The seats are about 28 cm below the island worktop, like real bar stools at a 100 cm bar-height island: the worktop is clearly higher than the seats.", 100,
        'like photo 1', 'seat', 'four feet'),
    'tabouret-scandinave-coque-blanche-69-cm': ('01-ilot-deux-tabourets', 'bar stools', 'stool',
        "The seats are about 26 cm below the worktop, like real stools at a 95 cm kitchen island; the top of each backrest stays just below the level of the worktop.", 95,
        'so the inside of each white shell faces the camera', 'backrest', 'feet of the four legs'),
    'tabouret-acacia-rond-75-cm': ('01-ilot-deux-tabourets', 'backless bar stools', 'stool',
        "The seats are about 29 cm below the island worktop, like real bar stools at a 104 cm bar-height island: the worktop is clearly higher than the seats.", 104,
        'like photo 1', 'seat', 'four feet'),
    'tabouret-bois-assise-selle-reglable': ('01-ilot-deux-tabourets', 'backless bar stools', 'stool',
        "The seats are about 28 cm below the island worktop, like real bar stools at a 105 cm bar-height island: the worktop is clearly higher than the seats.", 105,
        'like photo 1', 'seat', 'round disc base'),
}

# copie : (original, décor, meuble, angle, décor détaillé)
COPIES = {
    'tabouret-rotin-naturel-66-cm--beige': ('tabouret-rotin-naturel-66-cm', 'D26', 'island',
        "The camera stands about 25 degrees to the RIGHT of the island's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the LEFT of the image.",
        """THE KITCHEN (decor D26, "Travertin et bois du soir")
Warm wood kitchen with a travertine worktop and travertine backsplash, a walnut island, low golden evening light from the side.
In detail: a solid walnut kitchen island about {h} cm high, its front made of vertical walnut slats in a deep warm brown, clearly DARKER than the honey rattan of the {objp}, topped with a thick honey-beige travertine worktop with its natural small pores. Behind it, along the back wall: warm oak cabinets with flat doors and slim brass pulls, a travertine back worktop and a travertine backsplash. Large pale travertine floor tiles with thin soft joints. On the island worktop, two objects at most: a dark green glazed ceramic jug with a few olive branches at the LEFT and an empty round walnut serving board at the RIGHT. {sock} on the travertine backsplash just above the back worktop, on the right: {socket}. {nofood}
Low golden evening light from an off-frame source on the right, raking across the room, long soft shadows of the {objp} on the travertine floor. The honey rattan glows warm against the dark walnut slats."""),
    'tabouret-rotin-naturel-66-cm--c-rotin': ('tabouret-rotin-naturel-66-cm', 'D1', 'island',
        "The camera faces the island almost squarely, turned only about 10 degrees from its LEFT end, a little above seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE KITCHEN (decor D1, "Cuisine sauge")
Kitchen with matte sage-green lower cabinets and no wall cabinets, one long solid oak open shelf with cream ceramics, white zellige backsplash, a sage-green island with a thick oak worktop, light oak wide-plank floor, soft frontal daylight.
In detail: a kitchen island about {h} cm high, its front in matte SAGE GREEN, topped with a thick solid oak worktop. Behind it: matte sage-green lower cabinets with no wall cabinets, a white glossy zellige backsplash, and one long solid oak open shelf holding a few cream ceramics. Light oak wide-plank floor. On the island worktop, two objects at most: a white ceramic jug with a few stems of white cosmos at the LEFT and a small rosemary plant in a terracotta pot at the RIGHT. {sock} on the sage-green END panel of the island at the LEFT, just under the worktop: {socket}. {nofood}
Soft frontal daylight from an off-frame source on the left, soft shadows of the {objp} on the oak floor. The honey rattan stands out warm against the sage green."""),
    'tabouret-simili-gris-chrome-accoudoirs--c-avec-accoudoir': ('tabouret-simili-gris-chrome-accoudoirs', 'D2', 'island',
        "The camera faces the island almost squarely, turned only about 15 degrees from its LEFT end, at seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE KITCHEN (decor D2, "Tasseaux noyer et travertin")
Kitchen island clad in vertical walnut slats with a thick honed travertine worktop, beige limewash plaster wall, large beige stone floor tiles, low raking sunlight from the left casting long shadows across the floor.
In detail: a kitchen island about {h} cm high, its front clad in vertical WALNUT slats, topped with a thick honed beige travertine worktop. Behind it: a beige limewash plaster wall with soft cloudy texture and low plastered cabinets with a travertine top. Large beige stone floor tiles with a plain skirting board. On the island worktop, two objects at most: a tall cream ceramic vase with a few dried palm leaves at the LEFT and a small matte black ceramic teapot at the RIGHT. {sock} on the walnut END panel of the island at the RIGHT, just under the worktop: {socket}. {nofood}
Low raking light from an off-frame source on the left, long soft shadows of the {objp} across the stone floor; the chrome bases catch soft highlights. The cool slate-grey faux leather stands out clearly against the warm walnut and travertine."""),
    'tabouret-simili-gris-chrome-accoudoirs--cuir': ('tabouret-simili-gris-chrome-accoudoirs', 'D3', 'island',
        "The camera stands about 25 degrees to the RIGHT of the island's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the LEFT of the image.",
        """THE KITCHEN (decor D3, "Bois cannelé miel")
Kitchen island with a fluted honey-oak front and a white quartz worktop, warm beige plastered wall behind, two wooden cutting boards leaning on the wall, wide oak floorboards, warm afternoon light.
In detail: a kitchen island about {h} cm high, its front made of vertical FLUTED honey-oak panels, topped with a white quartz worktop. Behind it: a warm beige plastered wall and low beige cabinets with a white quartz top, two wooden cutting boards leaning against the wall on the back worktop. Wide oak floorboards. On the island worktop, two objects at most: an empty white ceramic bowl at the LEFT and a slim glass bottle vase with a single green monstera leaf at the RIGHT. {sock} on the beige plastered wall just above the back worktop, on the left: {socket}. {nofood}
Warm afternoon light from an off-frame source on the right, soft shadows of the {objp} on the floorboards; the chrome bases catch soft highlights. The cool slate-grey faux leather stands out clearly against the honey oak."""),
    'tabouret-simili-gris-chrome-accoudoirs--design-italien': ('tabouret-simili-gris-chrome-accoudoirs', 'D4', 'table',
        "The camera faces the table almost squarely, turned only about 15 degrees from its RIGHT end, at seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE ROOM (decor D4, "Coin bar bohème")
Small breakfast corner: a light pine high bar table against a white wall, an arched niche with shelves of ceramics and books, a woven rattan pendant above, light oak floor.
In detail: a small breakfast corner. A long high bar table in light PINE, a thick top about {h} cm high on two pine trestle legs, set against a white wall. In the wall, an ARCHED niche with two shelves holding a few cream ceramics and a few books with plain linen spines, no text. A woven rattan pendant lamp hangs above the table. Light oak floor. On the table top, two objects at most: a small white ceramic jug with a few sprigs of eucalyptus at the LEFT and an empty round black ceramic tray at the RIGHT. {sock} on the white wall just above the table top, at its RIGHT end: {socket}. {nofood}
Soft daylight from an off-frame source on the left, soft shadows of the {objp} on the oak floor; the chrome bases catch soft highlights. The cool slate-grey faux leather stands out clearly against the pale pine and the white wall."""),
    'tabouret-velours-bordeaux-reglable--c-velours': ('tabouret-velours-bordeaux-reglable', 'D5', 'island',
        "The camera faces the peninsula almost squarely, turned only about 15 degrees from its LEFT end, a little above seat height, about 3 m away, 40 mm lens, f/5.6; the peninsula joins the back cabinets on the RIGHT.",
        """THE KITCHEN (decor D5, "Noyer et plan blanc")
Ordinary family kitchen with walnut-veneer cabinets and slim brass handles, a walnut peninsula with a thin white worktop, large light-grey floor tiles, neutral daylight, a fridge partly visible on the side.
In detail: along the back wall, walnut-veneer lower cabinets with slim brass bar handles and a thin white worktop, a plain white wall above them; in front, a walnut-veneer peninsula about {h} cm high with a thin white worktop, joined to the back cabinets on the RIGHT. A plain white fridge with no logo and nothing stuck on it is partly visible at the far LEFT edge. Large light-grey floor tiles with a plain skirting board. On the peninsula worktop, two objects at most: a white ceramic utensil pot holding three wooden spoons at the LEFT and a small green fern in a white pot at the RIGHT. {sock} on the walnut END panel of the peninsula at the LEFT, just under the worktop: {socket}. {nofood}
Neutral soft daylight from an off-frame source on the left, soft shadows of the {objp} on the grey tiles. The raspberry-burgundy velvet stands out rich against the walnut and the white worktop."""),
    'tabouret-velours-bordeaux-reglable--cuisine': ('tabouret-velours-bordeaux-reglable', 'D6', 'island',
        "The camera faces the island almost squarely, turned only about 10 degrees from its LEFT end, at seat height, about 3 m away, 40 mm lens, f/5.6; the waterfall end of the worktop drops to the floor on the RIGHT.",
        """THE KITCHEN (decor D6, "Bois foncé et suspensions bois")
Dark-wood kitchen, an island with a dark wood waterfall worktop dropping to the floor on one side, four small wood-and-white pendant lamps in a row, beige tiled backsplash, light stone floor tiles.
In detail: a dark smoked-oak kitchen island about {h} cm high, its worktop in the same dark wood folding down to the floor at its RIGHT end in a waterfall. Four small pendant lamps with wooden caps and white shades hang in a row above it. Behind it: dark smoked-oak lower cabinets and a warm beige tiled backsplash of small rectangular tiles. Light beige stone floor tiles. On the island worktop, two objects at most: an empty pale stone mortar at the LEFT and a clear glass vase with a few white ranunculus at the RIGHT. {sock} on the beige tiled backsplash just above the back worktop, on the left: {socket}. {nofood}
Warm soft daylight from an off-frame source on the left, grazing the velvet; soft shadows of the {objp} on the light stone floor. The raspberry-burgundy velvet stands out against the light stone floor and the beige backsplash."""),
    'tabouret-simili-cuir-marron--65-cm': ('tabouret-simili-cuir-marron', 'D8', 'island',
        "The camera stands about 20 degrees to the RIGHT of the island's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the LEFT of the image.",
        """THE KITCHEN (decor D8, "Enduit arrondi et zellige vert")
Kitchen island with rounded corners finished in warm white plaster and a walnut worktop, bottle-green zellige backsplash behind, oak parquet floor, soft side light.
In detail: a kitchen island about {h} cm high with softly ROUNDED corners, finished in warm WHITE plaster with a soft hand-troweled texture, topped with a thick walnut worktop. Behind it: low warm white cabinets with a walnut top and a glossy BOTTLE-GREEN zellige backsplash. Oak parquet floor in long boards. On the island worktop, two objects at most: a white ceramic vase with a few branches of dried eucalyptus at the LEFT and a small round oak board with an empty white ceramic cup at the RIGHT. {sock} on the white plaster END of the island at the LEFT, just under the worktop: {socket}. {nofood}
Soft side light from an off-frame source on the left, soft shadows of the {objp} on the parquet. The cognac faux leather stands out warm against the white plaster and the bottle-green zellige."""),
    'tabouret-simili-cuir-marron--c-cuir': ('tabouret-simili-cuir-marron', 'D9', 'island',
        "The camera faces the island almost squarely, turned only about 15 degrees from its RIGHT end, a little above seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE KITCHEN (decor D9, "Chêne vieilli et mosaïque anthracite")
Kitchen island in rough aged oak with a grey concrete worktop, anthracite mosaic backsplash and anthracite cabinets behind, natural oak floor.
In detail: a kitchen island about {h} cm high, its front in rough AGED OAK planks weathered to a pale grey-beige, clearly paler than the cognac of the {objp}, topped with a thick grey concrete worktop. Behind it: matte ANTHRACITE lower cabinets and a backsplash of small anthracite mosaic tiles. Natural oak floor. On the island worktop, two objects at most: a large white ceramic vase with a few dried white hydrangea heads at the LEFT and a small black cast-iron teapot at the RIGHT. {sock} on the anthracite mosaic backsplash just above the back worktop, on the right: {socket}. {nofood}
Soft daylight from an off-frame source on the right, soft shadows of the {objp} on the oak floor. The cognac faux leather stands out warm against the anthracite and the grey concrete."""),
    'tabouret-simili-cuir-marron--c-cuisine': ('tabouret-simili-cuir-marron', 'D10', 'island',
        "The camera stands about 30 degrees to the LEFT of the island's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the right of the image.",
        """THE KITCHEN (decor D10, "Zellige vert d'eau")
Kitchen island clad in pale aqua-green zellige tiles with a light travertine worktop, light oak cabinets behind, beige floor tiles, warm raking light.
In detail: a kitchen island about {h} cm high, its front clad in glossy pale AQUA-GREEN zellige tiles with slightly uneven surfaces, topped with a light travertine worktop. Behind it: light oak flat cabinets with a light travertine top and a cream wall. Large beige floor tiles. On the island worktop, two objects at most: a sand-colored ceramic jug with a few stems of dried lavender at the LEFT and a small thyme plant in a terracotta pot at the RIGHT. {sock} on the zellige END of the island at the LEFT, just under the worktop: {socket}. {nofood}
Warm raking light from an off-frame source on the right, soft shadows of the {objp} on the beige tiles. The cognac faux leather stands out warm against the pale aqua-green zellige."""),
    'tabouret-simili-cuir-marron--vintage': ('tabouret-simili-cuir-marron', 'D11', 'island',
        "The camera stands about 25 degrees to the RIGHT of the island's front axis, a little ABOVE seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the LEFT of the image.",
        """THE KITCHEN (decor D11, "Blanc lumineux")
Minimal white kitchen island with a white worktop, white wall, light oak floor, crisp side daylight with clear shadows.
In detail: a minimal matte WHITE kitchen island about {h} cm high with a thin white worktop. Behind it: a plain white wall and low white handle-less cabinets with a white worktop. Light oak floor in long planks. On the island worktop, two objects at most: a clear glass carafe of water with one glass at the LEFT and a small white ceramic vase with a single green eucalyptus stem at the RIGHT. {sock} on the white END panel of the island at the RIGHT, just under the worktop: {socket}. {nofood}
Crisp side daylight from an off-frame source on the left, clear shadows of the {objp} on the oak floor. The cognac faux leather stands out strongly against all the white."""),
    'tabouret-industriel-carre-sans-dossier-lot-4--metal': ('tabouret-industriel-carre-sans-dossier-lot-4', 'D12', 'island',
        "The camera stands about 20 degrees to the LEFT of the island's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the right of the image.",
        """THE KITCHEN (decor D12, "Blanc et trois globes")
Handle-less white kitchen with oak tall cabinets, a light oak island with a white worktop, three pleated white globe pendants above the island, pale oak floor, soft even light.
In detail: a light oak kitchen island about {h} cm high with a thick white worktop. Three pleated white paper globe pendants hang in a row above it. Behind it: matte white handle-less lower cabinets and tall light oak cabinets on the right. Pale oak floor. On the island worktop, two objects at most: a matte black ceramic vase with a few white tulips at the LEFT and an empty oak cutting board at the RIGHT. {sock} on the light oak END panel of the island at the RIGHT, just under the worktop: {socket}. {nofood}
Soft even daylight from an off-frame source on the left, soft shadows of the {objp} on the pale oak floor. The black metal frames and the smoky brown seats stand out clearly against the light oak and the white."""),
    'tabouret-industriel-carre-sans-dossier-lot-4--noir-et-bois': ('tabouret-industriel-carre-sans-dossier-lot-4', 'D13', 'island',
        "The camera faces the island almost squarely, turned only about 15 degrees from its LEFT end, at seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE KITCHEN (decor D13, "Chêne clair et chevrons")
Light oak kitchen island with a thick white worktop, herringbone oak parquet, soft diffused light.
In detail: a light oak kitchen island about {h} cm high, its front in flat light oak panels, topped with a thick white worktop. Behind it: white lower cabinets and a plain white wall with one light oak open shelf holding two cream ceramics. Light oak parquet laid in a HERRINGBONE pattern. On the island worktop, two objects at most: a white ceramic pitcher with a few green fern fronds at the LEFT and a small succulent in a grey concrete planter at the RIGHT. {sock} on the light oak END panel of the island at the LEFT, just under the worktop: {socket}. {nofood}
Soft diffused daylight from an off-frame source on the right, soft shadows of the {objp} on the herringbone parquet. The black metal frames and the smoky brown seats stand out clearly against the light oak."""),
    'tabouret-scandinave-coque-blanche-69-cm--blanc-et-bois': ('tabouret-scandinave-coque-blanche-69-cm', 'D14', 'island',
        "The camera stands about 25 degrees to the RIGHT of the island's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the LEFT of the image.",
        """THE KITCHEN (decor D14, "Noir mat et noyer")
Kitchen with matte black handle-less cabinets, a walnut-veneer island with a slim black worktop, a warm strip light under the wall cabinets, mid-oak floor, evening light.
In detail: a walnut-veneer kitchen island about {h} cm high with a slim matte black worktop. Behind it: matte BLACK handle-less lower and wall cabinets, a warm LED strip light glowing under the wall cabinets onto a black worktop. Mid-oak floor in long planks. On the island worktop, two objects at most: a white ceramic vase with a few white anemones at the LEFT and a small brass tray holding an empty white espresso cup at the RIGHT. {sock} on the walnut END panel of the island at the LEFT, just under the worktop: {socket}. {nofood}
Warm evening light from an off-frame source on the left, soft shadows of the {objp} on the oak floor. The white shells glow clearly against the matte black and the walnut."""),
    'tabouret-scandinave-coque-blanche-69-cm--c-cuisine': ('tabouret-scandinave-coque-blanche-69-cm', 'D15', 'island',
        "The camera stands about 30 degrees to the RIGHT of the island's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the LEFT of the image; the glass-front cabinet shows on the LEFT of the back wall.",
        """THE KITCHEN (decor D15, "Taupe et cave à vin")
Kitchen with taupe-grey cabinets, a grey island with a thick stone worktop, a built-in glass-front cabinet filled with jars and glasses, light oak floor, soft daylight.
In detail: a kitchen island about {h} cm high, its front in smooth matte MID warm grey, clearly darker than the white shells of the {objp}, topped with a thick light grey honed stone worktop. Behind it, along the back wall: matte taupe-grey flat cabinets with slim black handles, and on the LEFT a tall built-in cabinet with glass doors and soft inner light, its shelves holding empty glass jars and rows of glasses. Light oak floor in long planks. On the island worktop, two objects at most: an empty matte taupe ceramic bowl at the LEFT and a clear glass bottle vase with a few sprigs of white gypsophila at the RIGHT. {sock} on the grey END panel of the island at the RIGHT, just under the worktop: {socket}. {nofood}
Soft daylight from an off-frame source on the right, soft shadows of the {objp} on the oak floor. The white shells stand out clearly against the taupe and the warm grey."""),
    'tabouret-scandinave-coque-blanche-69-cm--c-scandinave': ('tabouret-scandinave-coque-blanche-69-cm', 'D16', 'island',
        "The camera stands about 25 degrees to the LEFT of the island's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the right of the image.",
        """THE KITCHEN (decor D16, "Îlot bleu ciel cannelé et marbre")
Kitchen island with a pale sky-blue fluted front and a white veined marble worktop, cream shaker cabinets behind, honey oak floor.
In detail: a kitchen island about {h} cm high, its front made of vertical FLUTED panels painted a soft sky blue, topped with a thick white marble worktop with soft grey veins. Behind it, along the back wall: cream shaker-style cabinets with small round brass knobs, a cream wall above. Honey oak floor in long planks. On the island worktop, two objects at most: a white ceramic jug with a few stems of white blossom at the LEFT and a small stack of two closed books with plain linen covers, no text, at the RIGHT. {sock} on the cream wall just above the back worktop, on the left: {socket}. {nofood}
Soft daylight from an off-frame source on the right, soft shadows of the {objp} on the oak floor. The white shells and the light wooden legs stand out clearly against the sky-blue fluted front."""),
    'tabouret-acacia-rond-75-cm--cuisine': ('tabouret-acacia-rond-75-cm', 'D17', 'island',
        "The camera stands about 25 degrees to the RIGHT of the island's front axis, a little ABOVE seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the LEFT of the image.",
        """THE KITCHEN (decor D17, "Terrazzo")
Kitchen island clad in light terrazzo with small terracotta, black and grey chips, white walls and white cabinets, natural oak floor, bright neutral light.
In detail: a kitchen island about {h} cm high, its front and worktop clad in light cream TERRAZZO with small scattered chips of terracotta, black and grey. Behind it: matte white handle-less lower cabinets with a white worktop and a plain white wall. Natural oak floor in long planks. On the worktop, two objects at most: a tall green glass bottle vase with a single monstera leaf at the LEFT and an empty small white ceramic bowl at the RIGHT. {sock} on the plain white wall just above the back worktop, on the right: {socket}. {nofood}
Bright neutral daylight from an off-frame source on the left, soft shadows of the {objp} on the oak floor. The warm acacia stands out clearly against the light terrazzo and the white."""),
    'tabouret-acacia-rond-75-cm--exterieur': ('tabouret-acacia-rond-75-cm', 'D18', 'island',
        "The camera faces the island almost squarely, turned only about 10 degrees from its LEFT end, at seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE KITCHEN (decor D18, "Marbre noir veiné")
White kitchen island with a black marble worktop with fine gold veins, matching black marble backsplash, white cabinets, light floor, soft directional light.
In detail: a matte white kitchen island about {h} cm high, topped with a thick polished BLACK marble worktop with fine gold veins. Behind it, along the back wall: matte white lower cabinets with a black marble worktop and a matching black marble backsplash with fine gold veins, plain white wall above. Pale limestone floor tiles. On the worktop, two objects at most: a white ceramic jug with a few olive branches at the LEFT and an empty small black marble mortar at the RIGHT. {sock} on the black marble backsplash just above the back worktop, on the left: {socket}. {nofood}
Soft directional daylight from an off-frame source on the right, soft shadows of the {objp} on the pale floor. The warm honey acacia stands out clearly against the white island and the black marble."""),
    'tabouret-acacia-rond-75-cm--sans-dossier': ('tabouret-acacia-rond-75-cm', 'D19', 'island',
        "The camera faces the island almost squarely, turned only about 15 degrees from its RIGHT end, a little above seat height, about 3 m away, 40 mm lens, f/5.6.",
        """THE KITCHEN (decor D19, "Brique et bleu nuit")
Kitchen with a red-brick wall, midnight-blue lower cabinets, a solid oak worktop, black tap, light grey stone floor tiles, warm side light.
In detail: a kitchen island about {h} cm high, its front painted deep MIDNIGHT BLUE, topped with a thick solid oak worktop. Behind it: a wall of old red brick with pale mortar joints, midnight-blue lower cabinets with a solid oak worktop and a black gooseneck tap. Light grey stone floor tiles. On the island worktop, two objects at most: a grey stoneware crock holding three wooden spoons at the LEFT and a small green fern in a terracotta pot at the RIGHT. {sock} on the midnight-blue END panel of the island at the LEFT, just under the worktop: {socket}. {nofood}
Warm side light from an off-frame source on the right, soft shadows of the {objp} on the grey floor. The warm honey acacia stands out clearly against the midnight blue."""),
    'tabouret-bois-assise-selle-reglable--bois-et-metal': ('tabouret-bois-assise-selle-reglable', 'D20', 'island',
        "The camera stands about 25 degrees to the LEFT of the island's front axis, a little above seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the right of the image.",
        """THE KITCHEN (decor D20, "Bleu nuit et marbre blanc")
Kitchen island painted deep navy blue with a thick white marble worktop, white wall cabinets, dark herringbone parquet, a vase of white flowers.
In detail: a kitchen island about {h} cm high, its front painted deep NAVY BLUE, topped with a thick white marble worktop with soft grey veins. Behind it: white lower and wall cabinets and a white marble backsplash. Walnut parquet laid in a HERRINGBONE pattern, a little lighter than usual so the black bases stay readable. On the worktop, two objects at most: a clear glass vase with a few white roses at the LEFT and an empty matte black ceramic bowl at the RIGHT. {sock} on the navy-blue END panel of the island at the LEFT, just under the worktop: {socket}. {nofood}
Soft daylight from an off-frame source on the right, soft shadows of the {objp} on the parquet. The walnut-brown saddle seats stand out warm against the navy blue and the white marble."""),
    'tabouret-bois-assise-selle-reglable--noir-et-bois': ('tabouret-bois-assise-selle-reglable', 'D21', 'island',
        "The camera stands about 25 degrees to the RIGHT of the island's front axis, at seat height, about 3 m away, 35 mm lens, f/5.6; the island recedes gently toward the LEFT of the image.",
        """THE KITCHEN (decor D21, "Vert forêt laqué")
Kitchen with deep forest-green cabinets, a light marble backsplash, a slatted oak island front with a pale stone worktop, warm oak floor, soft evening light.
In detail: a kitchen island about {h} cm high, its front clad in vertical PALE natural oak slats, clearly lighter than the walnut-brown seats of the {objp}, topped with a pale honed stone worktop. Behind it: glossy deep FOREST-GREEN lacquered lower cabinets and a light white marble backsplash with soft grey veins. Warm oak floor in long planks. On the island worktop, two objects at most: a white ceramic vase with a few branches of white blossom at the LEFT and a slim brass candlestick with an unlit white candle at the RIGHT. {sock} on the oak END panel of the island at the RIGHT, just under the worktop: {socket}. {nofood}
Soft warm evening light from an off-frame source on the left, soft shadows of the {objp} on the oak floor. The walnut-brown seats and black bases stand out clearly against the forest green and the pale oak."""),
}


def composer(copie: str) -> str:
    orig, decor, meuble, angle, deco = COPIES[copie]
    nom, objs, obj, hauteur, h, face, haut, bas = ORIG[orig]
    src = (CARR / f'{orig}-v2' / 'prompts' / f'{nom}.txt').read_text(encoding='utf-8')
    tete = src[:src.index('COMPOSITION\n')]
    queue = src[src.index('THE PRODUCT'):]
    objp = objs.split(',')[0].replace('backless ', '')
    if meuble == 'island':
        devant, plan = 'island', 'worktop'
    else:
        devant, plan = 'high bar table', 'table top'
        hauteur = hauteur.replace('kitchen island', 'high bar table').replace('worktop', 'table top')
    compo = f"""COMPOSITION
- Exactly TWO identical {objs}, and no other {obj} in the image, standing side by side along the front of the {devant}, about one {obj}-width apart, both in a three-quarter front view, {face}.
- {angle}
- Both fully visible from the top of the {haut} down to the {bas}, nothing cropped. Together they fill about 60% of the image width (NOT more), centered.
- The top edge of the {plan} sits about one third down from the top of the image. The floor fills the lower quarter.
- {hauteur}
- The French wall socket is in focus enough to read: {SOCKET}.

"""
    deco = deco.format(h=h, objp=objp, socket=SOCKET, nofood=NOFOOD, sock=SOCKET_COURT)
    return tete + compo + deco + '\n\n' + queue


def main(dest: Path, choix: list[str]) -> None:
    for copie, (orig, *_r) in COPIES.items():
        if choix and copie not in choix:
            continue
        d = dest / copie
        (d / 'prompts').mkdir(parents=True, exist_ok=True)
        (d / '_travail').mkdir(exist_ok=True)
        if not (d / 'refs').exists():
            shutil.copytree(CARR / f'{orig}-v2' / 'refs', d / 'refs')
        (d / 'prompts' / '01-copie.txt').write_text(composer(copie).strip() + '\n', encoding='utf-8')
        print(copie)


if __name__ == '__main__':
    main(Path(sys.argv[1]), sys.argv[2:])
