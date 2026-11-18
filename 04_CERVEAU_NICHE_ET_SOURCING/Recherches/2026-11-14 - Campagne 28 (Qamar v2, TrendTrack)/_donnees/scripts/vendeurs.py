import json, sys, collections
from concurrent.futures import ThreadPoolExecutor
from pull import post
D=sys.argv[1]
Q={'bloque-disque alarme':'disc lock / bremsscheibenschloss / bloque disque / bloccadisco',
 'sac de frappe reflexe':'reflex bag / reflex boxing / boxsack reflex / sac de frappe',
 'lunchbox chauffante':'heated lunch box / heating lunchbox / lunch box chauffante / beheizte lunchbox',
 'couette sechage rapide':'quick dry duvet / quick drying doona / couette séchage / schnelltrocknende bettdecke',
 'planche inox':'stainless steel cutting board / planche à découper inox / edelstahl schneidebrett / titanium cutting board',
 'filet plafond voiture':'car ceiling cargo net / overhead storage net / filet plafond voiture',
 'kit bougies DIY':'kerzen gießen set / candle making kit / kit bougie',
 'kit compression voyage':'compression bag / vacuum travel bag / travelvac / sac compression',
 'air fryer verre':'glass air fryer / friteuse verre / heißluftfritteuse glas',
 'balance IA calories':'ai scale / calorie scale / smart food scale'}
def run(item):
    k,q=item; rows=[]; cur=None
    while len(rows)<100:
        b={'query':q,'minActiveAds':5,'sortBy':'active-ads','limit':50}
        if cur: b['cursor']=cur
        d,rem=post('/v1/products/query',b); rows+=d['data']; cur=d['pagination'].get('nextCursor')
        if not cur or not d['data']: break
    shops=collections.OrderedDict()
    for r in rows:
        s=r['shop']['domain']; acts={x['countryCode']:x['activeAds'] for x in r['ads'].get('activeByCountry') or []}
        if s not in shops: shops[s]={'titre':r['title'][:60],'actives':r['ads']['active'],'prix_usd':r['price'].get('amountUsd'),'publie':r['publishedAt'][:10],'pays':acts,'vente':r['ads'].get('sellingCountries'),'visites':r['shop'].get('monthlyVisits')}
    return k,{'query':q,'total':d['pagination']['total'],'vendeurs':shops},rem
out={}
with ThreadPoolExecutor(3) as ex:
    for k,v,rem in ex.map(run,Q.items()): out[k]=v; print(k,v['total'],len(v['vendeurs']),'credits',rem)
json.dump(out,open(D+'/vendeurs_par_produit.json','w'),ensure_ascii=False,indent=0)
EU={'FR','DE','NL','BE','IT','ES','AT','CH','IE','PT','LU'}
for k,v in out.items():
    print('\n##',k)
    for s,x in v['vendeurs'].items():
        eu={c:n for c,n in (x['pays'] or {}).items() if c in EU}
        ve=[c for c in (x['vente'] or []) if c in EU]
        if eu or ve: print(f"   {s[:30]:30} act{x['actives']:4} {x['titre'][:38]:38} EU_ads{eu} vente_EU{ve}")
