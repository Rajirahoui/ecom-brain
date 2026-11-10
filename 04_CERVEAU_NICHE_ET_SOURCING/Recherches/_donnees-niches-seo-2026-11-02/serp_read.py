import json,sys,re
BIG=re.compile(r'amazon|ikea|leroymerlin|conforama|maisonsdumonde|\bbut\.fr|cdiscount|manomano|laredoute|castorama|alinea|gifi|centrakor|home24|westwing|vente-unique|pinterest|leboncoin|idealo|fnac|darty|auchan|carrefour|lidl|action\.com|bricodepot|temu|aliexpress|ebay|rueducommerce|youtube|wikipedia')
d=json.load(open(sys.argv[1]))
for k,v in d.items():
    org=v['org'][:10]
    big=sum(1 for o in org if BIG.search(o['d']))
    weak=sum(1 for o in org if (o.get('rd') or 0)<=5)
    small=[o['d'].replace('www.','') for o in org if not BIG.search(o['d'])]
    print(f"{k} | grands {big} | pages <=5 domaines {weak} | {', '.join(small[:6])}")
