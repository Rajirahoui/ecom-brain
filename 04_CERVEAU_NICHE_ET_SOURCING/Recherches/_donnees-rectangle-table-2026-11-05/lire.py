# Lecture des pages Google (SEMrush US) : ouverte / jouable / dure, et sites nichés.
import json,re,sys
G=re.compile(r'(^|\.)(amazon|walmart|target|homedepot|lowes|wayfair|ikea|etsy|ebay|pinterest|youtube|bedbathandbeyond|bestbuy|overstock|costco|kohls|macys|jcpenney|samsclub|nytimes|reddit|quora|wikipedia|birchlane|allmodern|jossandmain|perigold|houzz|temu|aliexpress|foter|cct|staples|officedepot|uline|webstaurantstore|sears|instagram|facebook|tiktok|wikihow|thespruce|bobvila|hgtv|apartmenttherapy|architecturaldigest|bhg|marthastewart|realsimple|goodhousekeeping|forbes|cnn|businessinsider|usatoday|nbcnews|homesandgardens|livingetc|elledecor|housebeautiful|veranda|countryliving|dwell|zillow|redfin|realtor)\.(com|org|net|co\.uk)$')
M=re.compile(r'(^|\.)(arhaus|cb2|crateandbarrel|westelm|potterybarn|rh|bassettfurniture|ashleyfurniture|article|frontgate|mcgeeandco|onekingslane|polywood|ethanallen|roomstogo|havertys|livingspaces|zgallerie|anthropologie|serenaandlily|castlery|burrow|joybird|lulu|ballarddesigns|williams-sonoma|thuma|floyd|interiordefine|room-and-board|roomandboard|lovesac|sauder|southshore|hooker|hookerfurniture|universal|stanley|bernhardt|vanguard|kincaid|lazboy|la-z-boy|ralphlauren|kohler|cosco|lifetime|flashfurniture|tribesigns|vevor|zinus|safavieh|uttermost|hekman|aico|amishfurniture)\.(com|net|co)$')
d=json.load(open(sys.argv[1]))
out={}
for k,v in d.items():
    org=v['org'][:10]
    def typ(o): return 'G' if G.search(o['d']) else ('M' if M.search(o['d']) else 'N')
    opt5=[o for o in org[:5] if typ(o)!='G' and 'rectang' in o['u'].lower()]
    lect='dure' if len(opt5)>=3 else ('jouable' if len(opt5)==2 else 'ouverte')
    nich=[(o['pos'],o['d'],o.get('tr'),o.get('rd'),o.get('as')) for o in org if typ(o)=='N']
    out[k]=dict(lect=lect,opt5=len(opt5),tot=(v.get('sum') or {}).get('total_volume'),top=[o['d'] for o in org[:6]],nich=nich,big=sum(1 for o in org if typ(o)=='G'),marques=sum(1 for o in org if typ(o)=='M'))
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False)
from collections import Counter
print(Counter(x['lect'] for x in out.values()))
for k,x in out.items(): print(f"{x['lect']:8} {k:42} G{x['big']} M{x['marques']} | {', '.join(x['top'])} | nichés: {', '.join(f'{n[1]}({n[2]})' for n in x['nich'][:4])}")
