import json, os, re, sys
sys.argv=['x','999999999','0']
exec(open('analyze.py').read().split("minv=int")[0].replace("for f in ['raw.json','raw2.json','raw-tb.json']:", "for f in ['raw.json','raw2.json','raw-tb.json','raw3a.json','raw3b.json']:"))
BAN=re.compile(r"\b(comment|recette|definition|définition|signification|heure|horoscope|film|série|serie|météo|meteo|pdf|excel|gratuit|en ligne|streaming|avis|wikipedia|occasion|leboncoin|femme|sexy|lingerie|vin|bière|biere|alcool|cbd|chicha|vape|médical|medical|douleur|orthopédique|incontinence|maillot|bikini|soutien|jeu de|dessin|coloriage|image|photo|fond d'écran|paroles|chanson|dimension|taille|mesure|norme|location|louer|réparation|reparation|notice|mode d'emploi|fabriquer|diy|tuto|plan|ville|paris|lyon|marseille|bordeaux|toulouse|lille|nantes|nice)\b",re.I)
BRAND=re.compile(r"\b(ikea|conforama|but|leroy|merlin|castorama|decathlon|lidl|aldi|action|gifi|samsonite|weber|smeg|rowenta|dyson|karcher|kärcher|nibelis|hesperide|maison du monde|maisons du monde|brico|depot|dépôt|redoute|amazon|cdiscount|kiabi|zara|darty|boulanger|fnac|carrefour|auchan|leclerc|intermarche|intermarché|jardiland|truffaut|botanic|gamm|cornilleau|chicco|bébé confort|cybex|yoyo|stokke|lego|playmobil|vtech|fisher|sophie|nike|adidas|puma|quechua|tefal|seb|moulinex|krups|delonghi|philips|bosch|makita|ryobi|dewalt|facom|stanley|parkside|einhell|husqvarna|stihl|intex|bestway|gre|ubbink|keter|hartman|emma|tediber|simmons|bultex|epeda|dunlopillo|sweeek|tikamoon|atmosphera|vertbaudet|kinderkraft|maxi cosi|britax|apple|samsung|xiaomi|garmin|casio|seiko|rolex|tissot|swatch|longchamp|vuitton|hermès|hermes|gucci|lacoste|eastpak|kipling|delsey|rimowa|staub|creuset|cristel|de buyer|opinel|laguiole)\b",re.I)
serped=set()
for f in ['serp.json','serp2.json','serp3.json']:
    if os.path.exists(f): serped|={k for k in json.load(open(f)) if not k.startswith('__')}
out=[]
for g,ks in groups.items():
    ks.sort(key=lambda k:-k['v']); h=ks[0]; cum=sum(k['v'] for k in ks); p=h['p']
    if cum<15000 or h['kd'] is None or h['kd']>30: continue
    if len(p.split())>4 or re.search(r"\d",p) or BAN.search(p) or BRAND.search(p): continue
    if h['i']==[1] or h['i']==[2]: continue
    tr=h['tr']
    if tr and max(tr)>0 and min(tr)/max(tr)<0.35: continue
    if p in serped: continue
    out.append((cum,p))
out.sort(reverse=True)
out=out[:int(os.environ.get('NCANDS','320'))]
open('cands3.txt','w').write('\n'.join(p for c,p in out)+'\n')
print('pool',len(pool),'cands',len(out))
