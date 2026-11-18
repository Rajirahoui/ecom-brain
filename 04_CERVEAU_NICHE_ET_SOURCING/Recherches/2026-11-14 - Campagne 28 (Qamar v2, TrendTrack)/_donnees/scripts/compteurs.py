import json, sys, re
from concurrent.futures import ThreadPoolExecutor
from pull import post
D=sys.argv[1]
s=[o for o in json.load(open(D+'/crible.json')) if not o['kill']]
def lp(u): return re.sub(r'^https?://(www\.)?','',u.split('?')[0])
def count(o):
    L=lp(o['url']); r={'id':o['id'],'lp':L}
    for k,extra in [('actives',{'status':'active'}),('actives_30j',{'status':'active','minDaysRunning':30}),('inactives',{'status':'inactive'})]:
        d,_=post('/v1/ads/query',{'landingPages':[L],'limit':1,**extra}); r[k]=d['pagination']['total']
    return r
with ThreadPoolExecutor(4) as ex: res=list(ex.map(count,s))
json.dump(res,open(D+'/compteurs.json','w'),indent=0)
d,rem=post('/v1/ads/query',{'landingPages':['x.invalid'],'limit':1})
print(len(res),'credits restants',rem)
