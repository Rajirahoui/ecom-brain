import json,sys,time
from tt import TT
out=sys.argv[1]
F={'activeAds':{'min':15},'published':{'from':'2025-11-14'},'priceUsd':{'min':46},'shopTraffic':{'max':300000},'shopVisitorCountries':['US','GB','CA','AU','DE','FR','NL']}
n=0;cur=None
with TT() as t, open(out,'w') as f:
    for page in range(60):
        body={'limit':100,'filters':F,'sort':{'key':'active-ads','direction':'desc'}}
        if cur: body['cursor']=cur
        try: d=t.post('/api/v1/explorer/products/search',body)
        except Exception as e: print('ARRET',str(e)[:300],flush=True); break
        for it in d['items']: f.write(json.dumps(it)+'\n'); n+=1
        f.flush(); cur=d['pagination'].get('nextCursor')
        print(page,n,d['total'],flush=True)
        if not d['pagination'].get('hasMore') or not cur: break
print('FIN',n)
