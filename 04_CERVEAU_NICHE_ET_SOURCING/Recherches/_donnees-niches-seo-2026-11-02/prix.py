import json, re, statistics, subprocess, sys, time
doms=sys.argv[1:]
UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0 Safari/537.36'
def get(u):
    r=subprocess.run(['curl','-sL','--max-time','25','-A',UA,'-w','\n%{http_code}',u],capture_output=True,text=True)
    body,_,code=r.stdout.rpartition('\n'); return code,body
for d in doms:
    code,body=get(f'https://{d}/products.json?limit=250')
    prices=[]
    if code=='200' and body.lstrip().startswith('{'):
        try:
            for p in json.loads(body).get('products',[]):
                ps=[float(v['price']) for v in p.get('variants',[]) if v.get('price')]
                if ps: prices.append(min(ps))
            src='shopify'
        except Exception as e: src='shopify-err'
    else:
        c2,h=get(f'https://{d}/')
        prices=[float(x.replace(' ','').replace(' ','').replace(',','.')) for x in re.findall(r'(\d{1,3}(?:[  ]?\d{3})*,\d{2})\s?(?:€|&euro;)',h)]
        src=f'html({c2})'
    prices=[p for p in prices if p>0]
    if prices:
        q=statistics.quantiles(prices,n=4) if len(prices)>=4 else [min(prices),statistics.median(prices),max(prices)]
        print(f"{d}: {src} n={len(prices)} médiane {statistics.median(prices):.0f} € | Q1 {q[0]:.0f} · Q3 {q[2]:.0f} | min {min(prices):.0f} max {max(prices):.0f}",flush=True)
    else: print(f"{d}: {src} aucun prix",flush=True)
    time.sleep(60 if src.startswith('shopify') else 5)
