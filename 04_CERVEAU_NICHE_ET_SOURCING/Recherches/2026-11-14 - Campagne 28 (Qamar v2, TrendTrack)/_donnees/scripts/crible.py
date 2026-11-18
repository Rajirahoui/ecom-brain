import json, re, sys, datetime as dt
D=sys.argv[1]
rows=[json.loads(l) for l in open(D+'/produits_large.jsonl')]
TODAY=dt.date(2026,11,14); EURUSD=1.16
EU={'FR','DE','NL','BE','IT','ES','AT','CH','IE','PT','SE','DK','NO','FI','PL','CZ','LU'}
BAN={
 'cosmetique_sante':r'serum|cream|creme|crème|skin|hair|shampoo|collagen|supplement|capsule|gumm|vitamin|probiotic|powder|protein|detox|acne|wrinkle|whiten|toothpaste|deodorant|perfume|parfum|makeup|lash|brow|nail|lipstick|balm|lotion|cosmet|beauty|face mask|patch|weight|slim|fat burn|pain|relief|therap|neuropath|sciatica|arthrit|nebuli|hearing|apnea|snor|red light|tens unit|glucose|blood|menopaus|hormon|libido|testosteron|haar|haut|creme|peau|cheveu|anti-age|anti-aging|massag|posture|orthop|kniebandage|einlagen|insole|compression sock|bunion|hallux|plantar|varic',
 'ingere':r'\btea\b|coffee|drink|snack|chocolate|honey|candy|sauce|spice|tee\b|kaffee|food|matcha|juice|elixir|tincture|drops\b|kraut',
 'mode_femme_bijou':r'\bdress|\bbra\b|bras\b|legging|lingerie|women|woman|damen|femme|skirt|bikini|swim|shapewear|heels|handbag|purse|necklace|bracelet|\bring\b|rings\b|earring|jewel|pendant|kleid|blouse|corset|girdle|tummy',
 'chien':r'\bdog|\bhund|chien|puppy|canine|\bk9\b',
 'religieux_intime':r'abaya|qamis|hijab|vibrat|\bsex|intimate|erotic',
}
def flags(r):
    t=(r['title']+' '+(r.get('description') or '')[:400]).lower()
    return [k for k,p in BAN.items() if re.search(p,t)]
out=[]
for r in rows:
    pub=dt.date.fromisoformat(r['publishedAt'][:10]); age=(TODAY-pub).days
    v=r['shop'].get('monthlyVisits') or 0
    h=[w['activeAds'] or 0 for w in r.get('weeklyHistory') or []]
    l4=sum(h[-4:])/max(1,len(h[-4:])); p4=sum(h[-8:-4])/max(1,len(h[-8:-4]))
    trend=round(l4/p4,2) if p4 else None
    a=r['ads']['active'] or 0; tot=r['ads']['total'] or 0; inact=max(0,tot-a)
    if pub>=dt.date(2026,8,14) and v<20000: m='Early'
    elif dt.date(2026,3,14)<=pub<=dt.date(2026,7,14) and 10000<=v<=50000: m='Proof'
    else: m='hors-grille'
    pe=round((r['price'].get('amountUsd') or 0)/EURUSD,2)
    acts={x['countryCode']:x['activeAds'] for x in r['ads'].get('activeByCountry') or []}
    sell=r['ads'].get('sellingCountries') or []
    eu_vides=sorted(EU-set(sell)-set(acts))
    f=flags(r)
    kill=[]
    if f: kill.append('gate:'+'+'.join(f))
    if r['price'].get('isSubscription'): kill.append('abonnement')
    if pe<40: kill.append('prix<40')
    if a<45 or (a<60 and not (trend and trend>=1.1)): kill.append('ads<60')
    if trend is not None and trend<0.8: kill.append('declin')
    if h and max(h)>=3*max(1,h[-1]) : kill.append('pic-puis-chute')
    out.append(dict(id=r['id'],titre=r['title'],url=r['url'],domaine=r['shop']['domain'],pays_shop=r['shop'].get('countryCode'),
        methode=m,age_j=age,publie=str(pub),visites=v,nb_produits=r['shop'].get('productsCount'),prix_eur=pe,
        compare_eur=round((r['price'].get('compareAtAmount') or 0)*pe/(r['price'].get('amount') or 1),2) if r['price'].get('compareAtAmount') else None,
        actives=a,inactives=inact,ratio=round(a/inact,2) if inact else None,lances30j=r['ads'].get('launched30d'),
        annonceurs=r['ads'].get('advertisersCount'),tendance4s=trend,courbe=h,pays_actifs=acts,pays_vente=sell,eu_vides=eu_vides,
        spend_eu=(r.get('euMetrics') or {}).get('spendUsd'),avis=r['reviews'],kill=kill))
json.dump(out,open(D+'/crible.json','w'),ensure_ascii=False,indent=0)
import collections
print('total',len(out)); c=collections.Counter(k.split(':')[0] for o in out for k in o['kill']); print(c)
s=[o for o in out if not o['kill']]
print('survivants',len(s), collections.Counter(o['methode'] for o in s))
for o in sorted(s,key=lambda o:(o['methode']=='hors-grille',-o['actives'])):
    print(f"{o['methode'][:5]:5} {o['actives']:4}/{o['inactives']:<4} t{o['tendance4s']} {o['prix_eur']:6}€ v{o['visites']:>6} j{o['age_j']:3} {o['domaine'][:28]:28} {o['titre'][:45]}")
