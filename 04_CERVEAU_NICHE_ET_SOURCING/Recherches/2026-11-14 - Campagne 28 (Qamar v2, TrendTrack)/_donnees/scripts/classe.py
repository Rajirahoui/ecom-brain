import json, sys, re
D=sys.argv[1]
cr={o['id']:o for o in json.load(open(D+'/crible.json'))}
for c in json.load(open(D+'/compteurs.json')): cr[c['id']].update(lp=c['lp'],a_lp=c['actives'],a30=c['actives_30j'],i_lp=c['inactives'])
# exclusions manuelles (gate halal, sante, marque, saisonnier Noel, doublon), relues titre par titre le 14/11
MAN={'amarascrubs':'mode femme/medical','sundayandstone':'bijou religieux','asuno':'cosmetique','airofit':'sante','pepticool':'peptides injectables','rayofi':'EMS minceur','naturiqfit':'EMS sante','nerviashop':'gelules','supercalm':'gelules','furstay':'complement','petcura':'complement','twoplusfertility':'fertilite','trubrain':'complement','moov-sports':'ingere','nourial':'sante','alignextechnology':'allegation medicale','advero':'orthopedie','drinkloadedrush':'ingere','octipa':'intime','mivourr':'intime','brivori':'intime','ceralyne':'cosmetique','glowdip':'cosmetique','hootch':'alcool','rextus':'bijou religieux','ouro-us':'or homme','alhajastore':'bijou femme','borealluxe':'mode femme','blossella':'mode femme/contrefacon','shoploma':'mode femme','quebecelle':'mode femme','avalaclothing':'mode','alexandraaustralia':'mode femme','wearphysique':'couple','customlove':'bijou','shokz':'marque','jackery':'marque','xtool':'marque','hypershell':'marque','scootngo':'marque/prix','ovrperformance':'marque/prix','etalon-vert':'calendrier Noel','sandandfire':'calendrier Noel','deliciousfood':'calendrier Noel ingere','stendigcalendars':'design sous licence','contempee':'deco Noel','tryfullforce':'V8 US non duplicable','relooped':'numerique','zilkee':'logiciel','221btactical':'tactique/arme','nestworks':'prix','aisloutdoor':'service','duune':'doublon niche plaid','stitchandhue':'doublon niche plaid','breathelio':'sante','thehealthyhome':'sante','markandfinch':'mode','comforthikeshoes':'mode','pawbau':'personnalise chien','goatzy':'betail','reeflexstore':'accessoire photo marque','avaofnorway':'marque','speakon':'logiciel','mysilvery':'allegation antibacterienne','einhornstaub':'a verifier'}
keep=[]; man=[]
for o in cr.values():
    if o['kill'] or 'a30' not in o: continue
    hit=[v for k,v in MAN.items() if k in o['domaine']]
    if hit: o['kill']=['manuel:'+hit[0]]; man.append(o); continue
    keep.append(o)
json.dump(list(cr.values()),open(D+'/crible.json','w'),ensure_ascii=False,indent=0)
print('exclus a la main',len(man),'restent',len(keep))
def note(o):
    s=0
    s+= 3 if o['a30']>=100 else 2 if o['a30']>=40 else 1 if o['a30']>=15 else 0
    r=o['a_lp']/max(1,o['i_lp']); s+= 3 if r>=2 else 2 if r>=1 else 1 if r>=0.33 else 0
    t=o['tendance4s']; s+= 2 if (t or 0)>=1.2 else 1 if (t or 0)>=0.95 else 0
    s+= 2 if o['methode']!='hors-grille' else 0
    return s
for o in keep: o['score_tri']=note(o)
keep.sort(key=lambda o:(-o['score_tri'],-o['a30']))
json.dump(keep,open(D+'/classement.json','w'),ensure_ascii=False,indent=0)
for o in keep[:110]:
    print(f"{o['score_tri']:2} {o['methode'][:5]:5} act{o['a_lp']:4} >1m{o['a30']:4} in{o['i_lp']:5} t{o['tendance4s']} {o['prix_eur']:7}€ v{o['visites']:>6} j{o['age_j']:3} {o['pays_shop']} {o['domaine'][:24]:24} {o['titre'][:42]}")
