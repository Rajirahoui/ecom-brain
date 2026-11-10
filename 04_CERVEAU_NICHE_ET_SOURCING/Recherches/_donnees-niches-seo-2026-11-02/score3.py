import json, os, re, math, sys
sys.argv=['x','999999999','0']
exec(open('analyze.py').read().split("minv=int")[0].replace("for f in ['raw.json','raw2.json','raw-tb.json']:", "for f in ['raw.json','raw2.json','raw-tb.json','raw3a.json','raw3b.json']:"))
BIG=set("""amazon.fr amazon.com cdiscount.com leroymerlin.fr castorama.fr ikea.com conforama.fr but.fr maisonsdumonde.com laredoute.fr laredoute.com decathlon.fr manomano.fr fnac.com darty.com boulanger.com carrefour.fr auchan.fr e.leclerc leclerc.fr bricodepot.fr bricomarche.com intermarche.com lidl.fr aliexpress.com aliexpress.fr temu.com ebay.fr leboncoin.fr idealo.fr ledenicheur.fr wikipedia.org youtube.com facebook.com pinterest.fr pinterest.com reddit.com galerieslafayette.com vertbaudet.fr jardiland.com truffaut.com gammvert.fr botanic.com intersport.fr go-sport.com zalando.fr etsy.com rakuten.com fr.shopping.rakuten.com westwing.fr home24.fr gifi.fr centrakor.com action.com norauto.fr feuvert.fr rueducommerce.fr cultura.com joueclub.fr king-jouet.com picwictoys.com toysrus.fr oxybul.com auchan.com bricoman.fr mrbricolage.fr weldom.fr point.p cedeo.fr tecnomat.fr leroymerlin.com but.com alinea.com camif.fr habitat.fr miliboo.com sklum.com vente-unique.com beliani.fr sweeek.fr tikamoon.com atmosphera.com maisonsdumonde.fr animalis.com maxizoo.fr zooplus.fr zoomalia.com wanimo.com ouest-france.fr leparisien.fr marieclaire.fr elle.fr gqmagazine.fr 60millions-mag.com quechoisir.org lesnumeriques.com frandroid.com""".split())
serp={}
for f in ['serp.json','serp2.json','serp3.json']:
    if not os.path.exists(f): continue
    d=json.load(open(f))
    for k,v in d.items():
        if k.startswith('__sum__'): continue
        if isinstance(v,list): serp[k]={'sum':d.get('__sum__'+k),'org':v}
        else: serp[k]=v
rows=[]
for p,s in serp.items():
    ks=groups.get(norm(p),[])
    if not ks: continue
    ks.sort(key=lambda k:-k['v']); h=ks[0]; cum=sum(k['v'] for k in ks)
    org=s['org'] or []
    big=[o for o in org if o['d'] in BIG or any(o['d'].endswith('.'+b) for b in BIG)]
    indie=[o for o in org if o not in big]
    weak=[o for o in indie if (o.get('rd') or 0)<=5]
    toks=[t for t in norm(p).split() if len(t)>3]
    niche=[o for o in indie if any(t in o['d'].replace('-','') for t in toks)]
    tr=h['tr']; ratio=round(min(tr)/max(tr),2) if tr and max(tr)>0 else None
    tot=(s.get('sum') or {}).get('total_volume')
    score=math.log10(max(cum,1))*10 + (30-(h['kd'] or 30))*0.8 + len(indie)*2 + len(weak)*1.5 + len(niche)*2 + ((ratio or 0.5)-0.5)*10
    rows.append(dict(p=p,cum=cum,v=h['v'],kd=h['kd'],cpc=h['cpc'],intent=h['i'],ratio=ratio,variants_total=tot,indie=len(indie),weak=len(weak),niche=len(niche),score=round(score,1),top=[f"{o['d']}({o.get('tr') or 0}/{o.get('rd') if o.get('rd') is not None else '-'})" for o in org]))
rows.sort(key=lambda r:-r['score'])
json.dump(rows,open('score3.json','w'),ensure_ascii=False,indent=0)
with open('score3.txt','w') as f:
    for r in rows:
        f.write(f"{r['score']:>5} | {r['p']} | cum {r['cum']} | tête {r['v']} KD {r['kd']} | cpc {r['cpc']} | creux/pic {r['ratio']} | variantes {r['variants_total']} | indép {r['indie']} faibles {r['weak']} niche {r['niche']}\n      {' · '.join(r['top'])}\n")
print('scored',len(rows))
