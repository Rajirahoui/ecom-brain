import json, sys, collections
from concurrent.futures import ThreadPoolExecutor
from pull import post
D=sys.argv[1]
K={ # produit: {pays: mot-cle local}
 'balance IA calories':{'FR':'balance calories','DE':'Kalorien Waage','NL':'calorie weegschaal','IT':'bilancia calorie','ES':'báscula calorías'},
 'bloque-disque alarme':{'FR':'bloque disque','DE':'Bremsscheibenschloss','NL':'schijfremslot','IT':'bloccadisco','ES':'candado de disco'},
 'sac de frappe reflexe':{'FR':'sac de frappe','DE':'Boxsack','NL':'bokszak','IT':'sacco da boxe','ES':'saco de boxeo'},
 'lunchbox chauffante':{'FR':'lunch box chauffante','DE':'elektrische Lunchbox','NL':'verwarmde lunchbox','IT':'lunch box elettrica','ES':'fiambrera eléctrica'},
 'couette lavable sechage rapide':{'FR':'couette lavable','DE':'Bettdecke waschbar','NL':'dekbed wasbaar','IT':'piumino lavabile','ES':'edredón lavable'},
 'oreiller cervical':{'FR':'oreiller cervical','DE':'Nackenkissen','NL':'nekkussen','IT':'cuscino cervicale','ES':'almohada cervical'},
 'air fryer verre':{'FR':'air fryer verre','DE':'Heißluftfritteuse Glas','NL':'airfryer glas','IT':'friggitrice ad aria vetro','ES':'freidora de aire de cristal'},
 'filet plafond voiture':{'FR':'filet plafond voiture','DE':'Gepäcknetz Autodach','NL':'bagagenet auto','IT':'rete portaoggetti auto','ES':'red techo coche'},
 'nid chat tresse':{'FR':'nid chat','DE':'Katzennest','NL':'kattennest','IT':'cuccia gatto','ES':'cama gato'},
 'kit bougies enfants':{'FR':'kit bougie','DE':'Kerzen gießen','NL':'kaarsen maken','IT':'kit candele','ES':'kit velas'},
 'planche inox':{'FR':'planche à découper inox','DE':'Edelstahl Schneidebrett','NL':'rvs snijplank','IT':'tagliere acciaio','ES':'tabla de cortar acero'},
 'coussin gel':{'FR':'coussin gel','DE':'Gelkissen','NL':'gelkussen','IT':'cuscino in gel','ES':'cojín de gel'},
 'chaussons confort':{'FR':'chaussons','DE':'Hausschuhe','NL':'pantoffels','IT':'pantofole','ES':'zapatillas de casa'},
 'kit compression voyage':{'FR':'sac sous vide voyage','DE':'Vakuumbeutel Reise','NL':'vacuümzak reis','IT':'sacchetti sottovuoto viaggio','ES':'bolsas de vacío viaje'},
 'balle aimant moustique':{'FR':'piège moustique','DE':'Mückenfalle','NL':'muggenval','IT':'trappola zanzare','ES':'trampa mosquitos'},
}
jobs=[(p,c,k) for p,m in K.items() for c,k in m.items()]
def run(j):
    p,c,k=j
    d,rem=post('/v1/ads/query',{'search':[k],'searchType':'adCopy','status':'active','adCountries':{'include':[c]},'limit':50,'sortBy':'longestRunning'})
    adv=collections.defaultdict(lambda:{'ads':0,'max_j':0,'page':''})
    for a in d['data']:
        dom=(a['content'].get('landingPageDomain') or a['advertiser']['name'] or '?').replace('www.','')
        x=adv[dom]; x['ads']+=1; x['max_j']=max(x['max_j'],a.get('daysRunning') or 0); x['page']=a['advertiser']['name']; x['live']=a['advertiser'].get('liveAdsCount')
    return {'produit':p,'pays':c,'mot':k,'total':d['pagination']['total'],'annonceurs':dict(adv),'rem':rem}
with ThreadPoolExecutor(4) as ex: res=list(ex.map(run,jobs))
json.dump(res,open(D+'/scan_eu.json','w'),ensure_ascii=False,indent=0)
print('credits restants',min(int(r['rem']) for r in res))
for r in res:
    inst=[f"{d}({v['ads']},{v['max_j']}j)" for d,v in sorted(r['annonceurs'].items(),key=lambda x:-x[1]['max_j']) if v['max_j']>=30][:6]
    print(f"{r['produit'][:24]:24} {r['pays']} tot{r['total']:5} annonceurs{len(r['annonceurs']):3} installes>30j: {' '.join(inst)}")
