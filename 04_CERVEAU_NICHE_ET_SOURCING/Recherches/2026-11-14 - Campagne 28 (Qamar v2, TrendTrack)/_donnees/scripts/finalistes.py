import json, sys, os, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pull import post, key
D=sys.argv[1]; os.makedirs(D+'/finalistes',exist_ok=True)
cl=json.load(open(D+'/classement.json'))
DOM=['qalzy','trylockt','boxflex','exploreressentials','yakkagoods','kangakargo','getkant','mongrosmatou','vittasa','die-kerzen','ohmyswiss','sleepclub','ventyfan','chefsolutions']
pick=[o for o in cl if any(d in o['domaine'] for d in DOM) and not ('ohmyswiss' in o['domaine'] and 'Couette' not in o['titre']) and not ('yakka' in o['domaine'] and 'Lunch' not in o['titre'])]
def get(path):
    req=urllib.request.Request('https://api.trendtrack.io'+path, headers={'Authorization':'Bearer '+key})
    with urllib.request.urlopen(req,timeout=120) as r: return json.load(r), r.headers.get('x-credits-remaining')
def dump(o):
    pid=urllib.request.quote(o['id'],safe='')
    d,rem=get(f'/v1/products/{pid}/ads?status=active&limit=50')
    keep=[{'j':a['daysRunning'],'pays':a['audience']['targetedCountries'],'lp':a['content']['landingPageUrl'],'body':(a['content']['body'] or '')[:1500],'media':a['media']['type'],'reach':a['metrics']['reach'],'page':a['advertiser']['name']} for a in d['data']]
    fn=D+'/finalistes/'+o['domaine'].replace('.','_')+'.json'
    json.dump({'produit':o,'ads_recentes':keep,'total':d['pagination']['total']},open(fn,'w'),ensure_ascii=False,indent=0)
    return o['domaine'],len(keep),rem
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(dump,pick): print(r)
# re-mesure c27 + kit compression : compteurs par domaine
rem={}
for dom in ['somnilys.com','soya-paris.com','mychillow.fr','cervizen-shop.com','ydeko.com','tryrhona.com','aerpack.com']:
    r={}
    for k,extra in [('actives',{'status':'active'}),('actives_30j',{'status':'active','minDaysRunning':30}),('inactives',{'status':'inactive'})]:
        d,c=post('/v1/ads/query',{'landingPages':[dom],'limit':1,**extra}); r[k]=d['pagination']['total']
    rem[dom]=r; print(dom,r,c)
json.dump(rem,open(D+'/remesure.json','w'),indent=0)
