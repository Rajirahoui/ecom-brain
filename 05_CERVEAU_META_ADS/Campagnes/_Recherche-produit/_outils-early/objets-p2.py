# objets-p2 : extrait du vivier pool-meta-p2.json les boutiques dont le best-seller est un OBJET PHYSIQUE
# (mot d'objet dans le titre), hors boutiques deja citees dans les fichiers Early, et les classe :
# zone P2b d'abord (decollage TT recent), puis P2c, puis P2a ; a l'interieur, par nombre de pubs TT croissant
# (les petites boutiques sont plus souvent Early). Usage : python -I -X utf8 objets-p2.py [debut] [fin]
import json, re, sys
OBJ = re.compile(r"(?i)\b(toy|jouet|spielzeug|tool|outil|werkzeug|dog|chien|hund|cat|chat|katze|pet|puppy|kitten|kitchen|cuisine|lamp|lampe|light|led|gadget|organizer|organiser|holder|stand|mount|rack|hook|brush|brosse|cleaner|cleaning|mop|vacuum|bottle|cup|mug|bowl|tray|box|case|bag|pillow|cushion|mat|blanket|towel|car|auto|bike|vélo|garden|jardin|plant|bird|fish|aquarium|feeder|fountain|game|puzzle|kit|set|machine|device|printer|camera|speaker|charger|fan|heater|massager|scale|timer|clock|lock|gate|fence|trap|net|sprayer|scrubber|grinder|slicer|chopper|peeler|opener|knife|pan|pot|board|drawer|shelf|hanger|mirror|projector|drone|rc|remote|robot|magnetic|portable|electric|cordless|rechargeable|mini|smart)\b")
BAD = re.compile(r"(?i)\b(supplement|capsule|gummies|gummy|serum|cream|crème|oil|huile|shampoo|soap|skin|hair|teeth|whitening|vitamin|collagen|protein|tea|coffee|dress|shirt|hoodie|jacket|pants|leggings|bra|shoes|sneakers|boots|socks|ring|necklace|bracelet|earring|watch|perfume|parfum|candle|bougie|christmas|noël|halloween|custom|personalized|personnalis|photo|portrait|name|pain|douleur|relief|posture|orthopedic|therapy|thérapie|medical|médical|sleep apnea|hearing|glasses|lunettes)\b")
d = json.load(open('pool-meta-p2.json', encoding='utf-8'))
lot = open('../2026-11-04 - Early Market v2 (lot 2).md', encoding='utf-8').read().lower()
order = {'P2b_tt_recent': 0, 'P2c_tt_ancien_ou_inconnu': 1, 'P2a_tt_3a6mois': 2}
a = int(sys.argv[1]) if len(sys.argv) > 1 else 0; b = int(sys.argv[2]) if len(sys.argv) > 2 else a + 60
amin = int(sys.argv[3]) if len(sys.argv) > 3 else 10; pmax = int(sys.argv[4]) if len(sys.argv) > 4 else 10
zone = sys.argv[5] if len(sys.argv) > 5 else ''
keep = [x for x in d if OBJ.search(x['t'] or '') and not BAD.search(x['t'] or '') and x['d'].split('.')[0] not in lot
        and amin <= x['a'] <= 800 and x['p'] <= pmax and x['zone'].startswith(zone)]
keep.sort(key=lambda x: (order.get(x['zone'], 9), x['a']))
print(len(keep), 'boutiques objets non encore citees')
for i, x in enumerate(keep[a:b], a):
    print(f"{i:>4} {x['d'][:30]:30} {x['zone'][:3]} A{x['a']:>4} p{x['p']:>2} {str(x['pr'])[:7]:7} {x['pays'][:9]:9} | {x['t'][:58]}")
